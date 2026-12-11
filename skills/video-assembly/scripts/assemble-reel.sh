#!/usr/bin/env bash
# Montaje final del reel: une acto 1 (Blender) + acto 2 (tipografía) + cierre (outro)
# y mezcla la música con los efectos en los golpes del guion.
# Uso (desde la raíz del repo):
#   bash <skill>/scripts/assemble-reel.sh <out> 15|30 [nombre]
# Espera:
#   <out>/act1_<V>.mp4              (acto 1: Plantilla-ShowcaseDispositivo o una escena 3D)
#   <out>/hf/out/reel-k<V>.mp4      (kinetic-type)
#   <out>/hf/out/reel-outro.mp4     (kinetic-type)
#   <out>/audio/music.wav           (la música aprobada por Santorini)
#   SFX="efecto:segundo ..." opcional. «efecto» es un id de studio/public/sfx-db (node scripts/sfx-db/buscar.mjs),
#   un rol de esa base (whoosh.short, glitch, shimmer, hit) o la ruta de un audio. Si no se pasa, se usan los
#   golpes por defecto de abajo.
# Salida: <out>/final/<nombre>-reel-<V>.mp4 (H.264 + AAC 320k, faststart para Instagram).
set -euo pipefail

W="${1:?carpeta de trabajo, p. ej. tools/video}"
V="${2:?versión: 15 o 30}"
NAME="${3:-pieza}"
HF=$W/hf/out
A=$W/audio
OUT=$W/final
mkdir -p "$OUT"
ROOT="${SANTORINI_ESTUDIO_HOME:-$(cd "$(dirname "$0")/../../.." && { pwd -W 2>/dev/null || pwd; })}"

# sfx_file <id|rol|ruta>: devuelve la ruta del audio (busca en studio/public/sfx-db/index.json).
sfx_file() {
  if [ -f "$1" ]; then echo "$1"; return; fi
  node -e 'const d=require(process.argv[1]+"/studio/public/sfx-db/index.json");const q=process.argv[2];
    const s=d.sounds.find(x=>x.id===q)||d.sounds.find(x=>x.roles.includes(q));
    if(!s){process.exit(1)} console.log(process.argv[1]+"/studio/public/"+s.file)' "$ROOT" "$1"
}

ACT1=${ACT1:-$W/act1_$V.mp4}; ACT2=$HF/reel-k$V.mp4; DUR=$V
if [ -z "${SFX:-}" ]; then
  if [ "$V" = "15" ]; then
    SFX="whoosh.short:2.9 shimmer:5.0 glitch:6.0 earshot/glitch/chirp:8.0 glitch:10.0 earshot/logo_sting/soft_bloom:12.05"
  else
    SFX="whoosh.short:5.0 earshot/swipe/cloth:7.5 whoosh.short:9.0 earshot/swipe/cloth:10.5 shimmer:12.0 glitch:13.0 earshot/glitch/chirp:15.0 glitch:20.5 earshot/glitch/chirp:22.0 earshot/logo_sting/soft_bloom:27.05"
  fi
fi
OUTRO=$HF/reel-outro.mp4

# 1) Video: normaliza a 1080x1920@30 y concatena.
ffmpeg -v error -y -i "$ACT1" -i "$ACT2" -i "$OUTRO" -filter_complex \
  "[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p[a];\
   [1:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p[b];\
   [2:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p[c];\
   [a][b][c]concat=n=3:v=1:a=0,trim=duration=$DUR,\
   noise=alls=2:allf=t,unsharp=5:5:0.3[v]" \
  -map "[v]" -c:v libx264 -preset slow -crf 17 -maxrate 16M -bufsize 32M -profile:v high -pix_fmt yuv420p "$OUT/video_$V.mp4"

# 2) Audio: música + efectos con retardo, limitador y fundido final.
inputs=(-i "$A/music.wav")
filters="[0:a]atrim=0:$DUR,volume=0.85[m];"
mix="[m]"
i=1
for s in $SFX; do
  name=${s%%:*}; t=${s##*:}
  ms=$(awk "BEGIN{printf \"%d\", $t*1000}")
  inputs+=(-i "$(sfx_file "$name")")
  filters+="[$i:a]loudnorm=I=-16:TP=-2,volume=0.55,adelay=${ms}|${ms}[s$i];"
  mix+="[s$i]"
  i=$((i+1))
done
fade_st=$(awk "BEGIN{print $DUR-0.9}")
filters+="${mix}amix=inputs=$i:normalize=0,alimiter=limit=0.95,afade=t=out:st=$fade_st:d=0.9,atrim=0:$DUR[aout]"
ffmpeg -v error -y "${inputs[@]}" -filter_complex "$filters" -map "[aout]" -ar 48000 -c:a pcm_s16le "$OUT/audio_$V.wav"

# 3) Mux final (AAC 320k, faststart para Instagram).
ffmpeg -v error -y -i "$OUT/video_$V.mp4" -i "$OUT/audio_$V.wav" -c:v copy -c:a aac -b:a 320k \
  -movflags +faststart -shortest "$OUT/$NAME-reel-$V.mp4"
echo "$OUT/$NAME-reel-$V.mp4"
