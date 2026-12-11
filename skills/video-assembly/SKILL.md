---
name: video-assembly
description: Montaje final con ffmpeg de un video de pantalla de Santorini — une el acto 1 (dispositivo) + tipografía + cierre, pone música y efectos de sonido (whoosh, glitch, shimmer, logo) en los golpes del guion, o arma un tutorial con ducking de la música bajo la voz, whoosh en cada corte, -14 LUFS y cápsulas por paso. Úsala para el paso final del reel o del tutorial, o para remezclar/reexportar uno ya hecho.
---

# Montaje final (ffmpeg)

## En Santorini Estudio

- Marca en `studio/src/marca/marca.json` y reglas en la skill `estilo-santorini`. Esta skill no toca la imagen: solo une los clips ya renderizados y mezcla el audio.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Si el montaje lleva textos, ya vienen aprobados desde el guion (`video-director`).
- El material de Santorini no sale de su computador: todo corre local con ffmpeg y las carpetas de `trabajo/`.
- Flujo: guion (`video-director`) → acto 1 (`Plantilla-ShowcaseDispositivo`, de `mm-plantillas`) + `kinetic-type` + `tutorial-voice-captions` → **esta skill** → entrega (`scripts/entregar.sh`). Si la pieza se hizo toda en Remotion, no hace falta: `scripts/master.sh` ya deja el audio en −14 LUFS.
- Los efectos de sonido vienen de `studio/public/sfx-db` (`node scripts/sfx-db/buscar.mjs whoosh`; licencias en `CREDITOS.md`). Esta skill no trae audios propios.

Scripts: [assemble-reel.sh](scripts/assemble-reel.sh) y [assemble-tutorial.sh](scripts/assemble-tutorial.sh). Requieren ffmpeg/ffprobe y Node (para leer el índice de efectos). Cada efecto se nombra con un id de la base (`earshot/glitch/chirp`), un rol (`whoosh.short`, `glitch`, `shimmer`, `hit`) o la ruta de un audio.

## Preparar el audio

```bash
mkdir -p trabajo/<pieza>/audio
```
- Reel: música en `trabajo/<pieza>/audio/music.wav` (WAV; si viene en MP3, `ffmpeg -i music.mp3 -ar 48000 music.wav`). Debe ser música que Santorini tenga derecho a usar en sus redes. Si se genera con una herramienta de música (opcional, no incluida), pedir BPM fijo, silencios y drops en los tiempos del guion.
- Tutorial: cama musical suave en `trabajo/<pieza>/audio/bed.wav` (se repite en bucle si es corta).

## Reel

```bash
bash skills/video-assembly/scripts/assemble-reel.sh trabajo/<pieza> 15 santorini-reel
bash skills/video-assembly/scripts/assemble-reel.sh trabajo/<pieza> 30 santorini-reel
```
1. Normaliza los tres actos a 1080×1920@30, concatena y recorta a la duración exacta; grano leve (`noise`) y `unsharp` para que no se vea «plástico». El acto 1 se espera en `trabajo/<pieza>/act1_<15|30>.mp4` (cámbialo con `ACT1=ruta`).
2. Mezcla música (0,85) + cada efecto normalizado (`loudnorm` −16) en su segundo, limitador y fundido de 0,9 s al final.
3. H.264 crf 17 (máx. 16 Mbps) + AAC 320k + `faststart` → `trabajo/<pieza>/final/santorini-reel-15.mp4`.

Efectos: por defecto los golpes del guion de ejemplo. Para otros tiempos: `SFX="whoosh.short:2.9 shimmer:5.0 earshot/logo_sting/soft_bloom:12.05" bash ...` (efecto:segundo; no uses rutas con `C:` porque los dos puntos separan el segundo). Regla: whoosh en cada vuelo de cámara, shimmer cuando sale el símbolo, glitch en cada cambio de plano del acto 2, golpe de logo cuando cae el logo.

## Tutorial

```bash
bash skills/video-assembly/scripts/assemble-tutorial.sh trabajo/<pieza> santorini-tutorial "00 01 02 03 04 05 06" \
  "categoria kit asesoria pedido envio"
```
- Concatena `hf/out/tut-*.mp4` sin recodificar, luego mezcla: cama a 0,32 con `sidechaincompress` disparado por la voz (baja cuando hablan), whoosh 0,18 s antes de cada corte (cámbialo con `WHOOSH=<id|rol|ruta>`), fundido final y `loudnorm` −14 LUFS (estándar de redes).
- Cápsulas: cada sección intermedia + la última (cierre) → `capsula-NN-nombre.mp4`, con la música arrancando en otro punto en cada una.

## Verificar antes de entregar

```bash
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact trabajo/<pieza>/final/santorini-reel-15.mp4
ffmpeg -i trabajo/<pieza>/final/santorini-reel-15.mp4 -af ebur128 -f null - 2>&1 | tail -12   # loudness integrado
ffmpeg -y -i trabajo/<pieza>/final/santorini-reel-15.mp4 -vf "fps=1,scale=216:384,tile=8x2" -frames:v 1 trabajo/<pieza>/final/sheet.jpg
```
Revisar la hoja con Read, confirmar duración, 1080×1920, 30 fps, h264 + aac. Antes de dar la pieza por buena, `node scripts/verify.mjs`. Decir qué no se pudo comprobar (por ejemplo, cómo suena en un celular).
