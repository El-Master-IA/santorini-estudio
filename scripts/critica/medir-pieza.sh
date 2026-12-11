#!/usr/bin/env bash
# Mide un render propio del estudio: cortes, ráfagas y tiras (scripts/referentes/medir.py) más flujo óptico
# por zonas para sacar las curvas de velocidad reales de cada movimiento.
#
#   scripts/critica/medir-pieza.sh <render.mp4> [--genre anuncio|explainer|vsl|talking] [--nombre pieza]
#        [--referente <carpeta-o-medicion.json>] [--out carpeta] [--flujo auto|lk|farneback] [--estricto]
#
# Deja en studio/out/critica/<pieza>/: medicion.json, contactos.jpg, tiras/, estados/ y, con --referente,
# lado-a-lado.jpg. El detalle de qué mide y qué marca está en la cabecera de medir_pieza.py y en kb/10 §6.
#
# Corre en este equipo: necesita ffmpeg y python3 con NumPy y SciPy.
#
# --estricto sale 1 si hay warnings. Sin él sale 0: los hallazgos son estimaciones que confirma el agente
# critico-motion mirando las tiras.
set -euo pipefail
aqui=$(cd "$(dirname "$0")" && pwd)
raiz=$(cd "$aqui/../.." && pwd)
source "$aqui/../lib/config.sh"
mp4="" nombre="" out="" ref=""
extra=()
while [ $# -gt 0 ]; do
  case "$1" in
    --nombre) nombre="$2"; shift 2 ;;
    --out) out="$2"; shift 2 ;;
    --referente) ref="$2"; shift 2 ;;
    --genre | --flujo) extra+=("$1" "$2"); shift 2 ;;
    --estricto) extra+=("$1"); shift ;;
    -h | --help) sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    -*) echo "opción desconocida: $1" >&2; exit 2 ;;
    *) mp4="$1"; shift ;;
  esac
done
[ -f "$mp4" ] || { echo "uso: medir-pieza.sh <render.mp4> [--genre ...] [--nombre ...] [--referente ...]" >&2; exit 2; }
nombre=${nombre:-$(basename "${mp4%.*}")}
nombre=${nombre//[^A-Za-z0-9._-]/-}
out=${out:-$raiz/studio/out/critica/$nombre}
mkdir -p "$out"

py=""
for c in "$PY" python3 python; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c "import numpy, scipy" >/dev/null 2>&1; then py=$c; break; fi
done
[ -n "$py" ] || { echo "Falta python3 con NumPy y SciPy (BSD-3). Instálalos (/santorini-doctor)." >&2; exit 2; }
refarg=()
[ -n "$ref" ] && refarg=(--referente "$ref")
exec "$py" "$aqui/medir_pieza.py" "$mp4" --nombre "$nombre" --out "$out" "${refarg[@]}" "${extra[@]}"
