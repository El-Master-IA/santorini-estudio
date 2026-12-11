#!/usr/bin/env bash
# Prueba de humo: renderiza Santorini-Humo-vertical (5 s) en este equipo y la pasa por ffprobe.
#   bash scripts/humo.sh
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/lib/config.sh
salida=studio/out/humo/Santorini-Humo-vertical.mp4
inicio=$(date +%s)
(cd studio && npx remotion render src/index.ts Santorini-Humo-vertical out/humo/Santorini-Humo-vertical.mp4 --timeout="$(node -p "require('../estudio.config.json').render?.timeout_ms ?? 180000")" --log=error)
echo "render en $(( $(date +%s) - inicio )) s → $salida"
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of default=nw=1 "$salida"
