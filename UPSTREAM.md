# Origen

Santorini Estudio deriva de **Matius Estudio v0.1.0**, que deriva de **Bodega Estudio v0.1**, que a su vez parte de una
copia de **Master Motion** (MIT, a nombre de Alexander Cast; v0.2.1, commit `6505cae278d262fae0830345776b94bb61459613`,
2026-11-17). Cadena: Master Motion → Bodega Estudio v0.1 → Matius Estudio v0.1.0 → Santorini Estudio. Los estudios
intermedios son repositorios de otros clientes y no se enlazan aquí. No es un fork vivo: las mejoras de Master Motion se
traen a mano, revisando que no reintroduzcan rutas o marca de otros proyectos.

Qué se quitó de la copia de Master Motion (heredado de Bodega y Matius):
- Blender, After Effects, ComfyUI (`scripts/assets/`), ACE-Step (`scripts/musica/`), Pinterest, datamosh y la voz
  temporal con Kokoro: dependían del servidor de IA Master Tech y no se entregan a Santorini.
- Las demos, referentes, voces y marca de El Master IA, y la plantilla `glosario-hibrido`.
- El pipeline de videos de apps (skills `video-director`, `kinetic-type`, `video-assembly` y
  `tutorial-voice-captions`) se quitó de la copia porque dependía de Blender y de la grabación de apps y traía material
  de otro cliente. Después se reincorporó adaptado, sin Blender, sin demos ni material de terceros y con los efectos de
  sonido de `studio/public/sfx-db` en lugar de los audios originales (ver `skills/` y `CREDITOS.md`).
- El modo de ejecución remota por VPS (`scripts/host.sh`, `ops/` con Docker y la opción `--vps`): en Santorini Estudio
  todo corre en el computador de Santorini.

Qué se quitó de Matius Estudio al crear Santorini Estudio:
- La marca de Matius (colores, logos, fuentes, `tokens-matius.json`), sus referentes, su estilo de edición y los ejemplos
  de ropa y protecciones de motocross, BMX y kartismo en skills, plantillas y presets.
- Los videos y miniaturas del catálogo: se regeneran con la marca de Santorini
  (`node scripts/catalogo.mjs --miniaturas --videos`) y el ícono del plugin (`.claude-plugin/icon.png`).

Qué cambió:
- Todo corre en el equipo donde está instalado, sin servidor intermedio.
- Whisper corre con faster-whisper en el equipo (`scripts/voz/whisper_local.py`), en CPU si no hay GPU.
- La marca es la de Santorini (`studio/src/marca/`), tomada de santorinitienda.com.
- Las skills de guion, ganchos y anuncios llevan la regla de contenido sensible de cosmética íntima (solo afirmaciones de
  la ficha del producto, sin promesas médicas ni de resultados, antes y después de clientas reales con autorización y
  sin zonas íntimas explícitas en imagen).
- Se conservan las mismas plantillas, comandos, presets y skills de Matius Estudio.

Para traer un cambio de Master Motion: aplicar a mano archivo por archivo desde un clon de Master Motion (a partir del
commit `6505cae`); después `node scripts/verify.mjs` y
`git grep -n -i "servidor-casa\|/srv/data\|el master ia\|effix\|bodega\|matius"` sin resultados (salvo este archivo y
`CREDITOS.md`).
