---
name: tutorial-voice-captions
description: Convierte las grabaciones de pantalla de un tutorial de Santorini en escenas narradas — voz en off, transcripción con tiempos por palabra, subtítulos dinámicos palabra a palabra con palabras clave resaltadas, celular con la grabación, indicador de toques, zooms y rótulo "PASO N" — compuestas en HyperFrames, una escena por sección. Úsala para tutoriales de la tienda ("cómo hacer tu pedido contraentrega", "cómo usar el kit paso a paso"), cápsulas por paso o demos narradas.
---

# Voz, subtítulos y escenas del tutorial

## En Santorini Estudio

- Marca en `studio/src/marca/marca.json` (fondo ciruela `#1c0b16`, acento rosa `#fe82c5`, Montserrat y Urbanist) y reglas en la skill `estilo-santorini`. La plantilla de escena ya usa esos colores (`--acento`, `--acento-claro`).
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. El guion del tutorial solo explica pasos que el sitio ofrece hoy. Los textos de las insignias de la plantilla son ejemplos que Santorini aprueba o se borran.
- **Contenido sensible (cosmética íntima, Colombia):** solo las afirmaciones de la ficha del producto; nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; si el tutorial enseña a usar un producto, incluye las precauciones (prueba en zona pequeña, no en mucosas ni piel irritada); nada de desnudez ni zonas íntimas explícitas en imagen; sin chats ni datos de clientas. Detalle en `estilo-santorini`.
- El material de Santorini (grabaciones, voz, transcripciones) no sale de su computador. Al servicio de voz con IA, si se usa, solo va el texto del guion aprobado, nunca capturas ni chats de clientes.
- Flujo: guion (`video-director`, `guiones-ugc-maestro`) → **esta skill** → montaje (`video-assembly`) → `scripts/master.sh` (−14 LUFS). Si el tutorial cabe en una plantilla, `Plantilla-TutorialPasos` (`mm-plantillas`) hace lo mismo con Remotion y sin instalar HyperFrames.
- Requiere ffmpeg/ffprobe, Node 20+ y, para renderizar, `hyperframes` + `gsap` en la carpeta de trabajo (ver `kinetic-type`; no se instalan desde el repo). Si no están, usa `Plantilla-TutorialPasos`.

Scripts: [captions.py](scripts/captions.py) (alinea guion ↔ transcripción) y [gen.mjs](scripts/gen.mjs) (una composición HyperFrames por sección). Plantilla de escena: [scene-template.html](assets/scene-template.html). Ejemplo de `spec.json`: [spec.example.json](references/spec.example.json) (estructura de ejemplo; los clips y pasos reales los confirma Santorini). Ambos scripts leen un `video.config.json` (ver `video-director/assets/video.config.example.json`) y trabajan dentro de `trabajo/<pieza>/`.

Las grabaciones de pantalla (`<out>/rec/<clip>/<clip>.mp4`, y opcionalmente `taps.json` con los toques) salen de la grabación manual del recorrido o, si se tiene, de una herramienta de captura con Playwright (**no viene en este repo**; sin ella no habrá indicador de toques y el resto funciona igual).

Estructura en `<out>/tutorial/`: `guion.json`, `spec.json`, `vo/sNN.wav` (voz), `vo/tNN.json` (palabras con tiempo), `vo/captions.json` (generado), `clips/` (gancho y cierre ya renderizados, opcional).

## 1. Guion → `guion.json`

```json
{ "texts": ["¿Quieres pedir tu kit y pagar al recibirlo? Te muestro cómo hacerlo...", "Pides, te llega y pagas contraentrega. Santorini."],
  "key": ["kit", "pagar", "recibirlo", "contraentrega"] }
```
`texts[i]` = narración EXACTA de la sección i (la misma que se graba o se manda a la voz). `key` = palabras que se pintan de rosa de marca. Puntos suspensivos `...` = pausa natural. Tuteo, frases cortas, sin precios ni plazos inventados.

## 2. Voz en off

- **Con una persona del equipo de Santorini** (recomendado): grabar cada sección y guardarla como `vo/s00.wav`, `vo/s01.wav`… (WAV 48 kHz, mono o estéreo).
- **Con voz generada** (opcional; requiere un servicio de voz conectado, por ejemplo ElevenLabs; si no está, grabar a mano): elegir una voz masculina o femenina latina enérgica, generar una pista por sección con el mismo modelo y la misma voz, y escuchar al menos la 0 antes de generar el resto.

## 3. Tiempos por palabra → `vo/tNN.json`

Transcribir cada `sNN.wav` con el transcriptor del repo:

```bash
bash scripts/voz/transcribir.sh trabajo/<pieza>/tutorial/vo/s00.wav --sin-copia --out trabajo/<pieza>/tutorial/vo/w00.json
```
Deja `{ words: [{ word, start, end }] }` (faster-whisper, local). `captions.py` espera una lista `[{ "text": "¿Quieres", "start": 0, "end": 0.24 }, ...]`: convertirla así:

```bash
node -e 'const w=require("./trabajo/<pieza>/tutorial/vo/w00.json").words;require("fs").writeFileSync("trabajo/<pieza>/tutorial/vo/t00.json",JSON.stringify(w.map(x=>({text:x.word,start:x.start,end:x.end}))))'
```
(Cualquier otro ASR con marcas por palabra sirve, mientras entregue ese formato.) Luego:

```bash
python -I skills/tutorial-voice-captions/scripts/captions.py trabajo/<pieza>/video.config.json
```
Toma las palabras del guion (bien escritas) y los tiempos del ASR (aunque el ASR haya oído «Mateus» por «Santorini»); los tramos que no calzan se reparten de forma proporcional.

## 4. `spec.json` (una entrada por sección)

```json
{ "id": "03", "cap": 3, "vo": "s03", "num": "PASO 3", "title": "Personaliza", "titleSize": 120,
  "segs": [ { "clip": "personalizados", "from": 0, "dur": 3.3, "rate": 0.9 },
            { "clip": "personalizados", "from": 5.8, "rate": 1.0 } ],
  "zooms": [ { "t": 3.0, "x": 0.5, "y": 0.6, "s": 1.25, "d": 2.0 } ],
  "stores": { "s": 0.45, "e": 2.95 } }
```
- `segs`: tramos de la grabación `rec/<clip>/<clip>.mp4` desde `from` s, durando `dur` s en la escena, a velocidad `rate` (el último sin `dur` llena hasta el final). Cuando la voz nombra algo, se tiene que estar viendo.
- `zooms`: acercamientos (x, y en 0..1 de la pantalla, escala `s`, duración `d`) a lo que se nombra.
- `stores`: muestra las dos insignias de la plantilla (ejemplo: «Envío a toda Colombia» y «Pago contraentrega») entre `s` y `e` s. Edita o borra las insignias en la copia de la plantilla. `layout: "full"` = clip a pantalla completa sin celular (gancho y cierre). `noCaps: true` = sin subtítulos.
- Duración de la escena = 0,35 s + voz + 0,45 s.

## 5. Generar, revisar y renderizar

```bash
node skills/tutorial-voice-captions/scripts/gen.mjs --config trabajo/<pieza>/video.config.json   # todas; o: gen.mjs 03,04 --config ...
cd trabajo/<pieza>/hf
npx hyperframes lint tut-03 && npx hyperframes snapshot tut-03 --at 1,4,8 -o out/tut03
npx hyperframes render tut-03 -o out/tut-03.mp4 -f 30 -q high
```
Revisar snapshots con Read: subtítulo legible y sin tapar lo que se toca, indicador de toque sobre el botón correcto, zoom centrado. Después: `video-assembly` (tutorial completo + cápsulas).

Para cambiar textos de las insignias, colores o rótulos: copiar `scene-template.html` a `<out>/tutorial/scene-template.html` (gen.mjs usa esa copia si existe).
