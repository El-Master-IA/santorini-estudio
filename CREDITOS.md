# Créditos e inspiración

Santorini Estudio deriva de Matius Estudio, que deriva de Bodega Estudio v0.1, que parte de Master Motion (MIT, Alexander Cast; ver `UPSTREAM.md`).

Master Motion es un proyecto de **Alexander Cast (El Master IA)**, construido con estructura, código, base de
conocimiento y método propios. El código del repositorio se publica bajo licencia MIT a su nombre (`LICENSE`).
Nos apoyamos en el trabajo de otras personas, y lo reconocemos aquí.

## Inspiración

- **Motion Architect**, de Enrique Rocha ([github.com/Hainrixz/motion-architect](https://github.com/Hainrixz/motion-architect), MIT).
  Fue el punto de partida del concepto: un agente de Claude Code que hace motion graphics con Remotion a partir de
  referencias y marca. Master Motion se reconstruyó con estructura propia. No conserva código, textos ni recursos
  de ese repositorio, salvo los efectos de sonido CC0 de terceros listados abajo.
- **16 referentes en video** analizados en `referentes/` (fichas con autor y enlace). De ellos se tomaron métodos y
  criterios, nunca piezas, textos ni código.
- **Educadores y fuentes de la base de conocimiento:** cada archivo de `kb/` lista sus fuentes, con URL y fecha.

## Herramientas que usa (no incluidas en el repositorio)

| Herramienta | Licencia | Nota |
|---|---|---|
| [Remotion](https://www.remotion.dev) | Remotion License | Gratis para personas y empresas de hasta 3 personas; las empresas más grandes necesitan una licencia de empresa. Quien use Master Motion debe cumplir esa licencia. **Si el equipo de Santorini supera las 3 personas, necesita la Company License de Remotion para usar este estudio** (remotion.pro). |
| [HyperFrames](https://github.com/heygen-com/hyperframes) (HeyGen) | Apache 2.0 | Segundo motor de render (HTML + GSAP) |
| [GSAP](https://gsap.com) | Licencia estándar de GSAP | Con HyperFrames |
| [Blender](https://www.blender.org) | GPL | Se usa como programa; las escenas y renders son propios. Opcional: las skills de video de pantalla funcionan sin él |
| [earshot](https://github.com/Leonxlnx/earshot) (Leon Lin) | MIT | Genera en código el banco de SFX de `studio/public/sfx-db` |
| [@kumoproductions/mcp-aftereffects](https://github.com/kumoproductions/mcp-aftereffects) | MIT | Puente opcional con After Effects |
| [lottie-web](https://github.com/airbnb/lottie-web) | MIT | Dependencia npm |
| [ReportLab](https://www.reportlab.com/opensource/) | BSD | Opcional: PDFs de marca de `skills/reels-formulas-virales/scripts/generar_pdf_marca.py`; no se instala desde el repositorio |
| Apify, ElevenLabs, ManyChat/Botcake y similares | Servicios de terceros | Opcionales y de pago, nombrados en algunas skills de contenido; el estudio funciona sin ellos y nada se conecta sin permiso de Santorini |
| [Caveat](https://fonts.google.com/specimen/Caveat) (Impallari Type) | OFL 1.1 | Letra manuscrita de las pieles marcador y tiza del kit de anotación (vía `@remotion/google-fonts`) |
| [NumPy](https://numpy.org) y [SciPy](https://scipy.org) | BSD-3-Clause | Flujo óptico de `scripts/critica/` (Lucas-Kanade propio); ya estaban instalados en este equipo |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) (Black Forest Labs) | Apache 2.0 | Generación con imagen de referencia |
| [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) (Peng Zheng y otros) | MIT | Quita el fondo en `scripts/assets/recortar.py` |
| [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 5.3 con datos `spa` y `eng` | Apache-2.0 | Cuenta las palabras en pantalla para el hold de lectura (L-01) en `scripts/critica/`; instalado en este equipo el 2026-11-10 |

## Material de terceros incluido

### Efectos de sonido

- `studio/public/sfx/{casino,impact,interface,ui}`: [Kenney](https://kenney.nl), CC0 (dominio público).
- `studio/public/sfx/keyboard`: *Keyboard Soundpack #1*, de unicae_games ([opengameart.org](https://opengameart.org)), CC0.
- `studio/public/sfx-db/`: sonidos renderizados con earshot, generados en código, del commit `4ac3d2a`.
  Licencia MIT, Copyright (c) 2026 Leon Lin:

```
MIT License

Copyright (c) 2026 Leon Lin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Skills de contenido (`skills/`)

- **Master Motion** (MIT, Alexander Cast; ver `UPSTREAM.md`): `video-director`, `video-assembly`, `kinetic-type` y
  `tutorial-voice-captions`, adaptadas a Santorini. No se incluyen los efectos de sonido originales de `video-assembly`
  (procedencia sin confirmar); se usa la base `studio/public/sfx-db`.
- **Skills de guion, ganchos y estrategia** (`guiones-ugc-maestro`, `ganchos-y-retencion`, `reels-formulas-virales`,
  `guiones-picantes-generico`, `analizar-reel-ugc`, `estrategia-contenido`, `historias-instagram`,
  `contenido-marca-master`): método propio del autor de Master Motion, que se publica con la misma licencia MIT del
  repositorio (`LICENSE`). Los ejemplos con datos de otras marcas se quitaron o se volvieron ficticios.
- **`content-humanizer` y `ad-creative`**: de Alireza Rezvani, licencia MIT
  ([github.com/alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills), carpetas
  `marketing-skill/skills/content-humanizer` y `.../ad-creative`; Copyright (c) 2025 Alireza Rezvani). El aviso de
  licencia está en `skills/content-humanizer/LICENSE.txt` y `skills/ad-creative/LICENSE.txt`.
- **No incluidas:** `copywriting` y `copy-editing`. No se pudo establecer su autoría ni su licencia (solo declaran
  `source: community`), así que no se redistribuyen.

### Fuentes incluidas en `skills/`

Todas bajo SIL Open Font License 1.1, con su aviso junto a los archivos:
- Bebas Neue (Copyright 2019 The Bebas Neue Project Authors, [github.com/dharmatype/Bebas-Neue](https://github.com/dharmatype/Bebas-Neue)) y
  DM Sans (Copyright 2014 The DM Sans Project Authors, [github.com/googlefonts/dm-fonts](https://github.com/googlefonts/dm-fonts)):
  `skills/reels-formulas-virales/assets/` (ver `OFL.txt` allí).
- Montserrat (Copyright 2011 The Montserrat Project Authors, [github.com/JulietaUla/Montserrat](https://github.com/JulietaUla/Montserrat)):
  `skills/kinetic-type/assets/montserrat-latin.woff2` (ver `OFL.txt` allí).

### Fuentes

Space Grotesk, Inter y JetBrains Mono, de Google Fonts (SIL Open Font License 1.1). Se cargan al renderizar con
`@remotion/google-fonts`; no están copiadas en el repositorio.

Montserrat y Urbanist, de Google Fonts (SIL Open Font License 1.1): son las fuentes de la marca de Santorini (títulos y texto). Se cargan igual,
con `@remotion/google-fonts`.

Instrument Serif (itálica), de Instrument, en Google Fonts (SIL Open Font License 1.1): la usa el preset
`TypeSandwich` para la palabra de acento. Se carga igual, con `@remotion/google-fonts`.

Anton, de Vernon Adams, en Google Fonts (SIL Open Font License 1.1): la usan las plantillas
`Plantilla-CollageImpacto`, `Plantilla-AntesDespues` y `Plantilla-ShowcaseDispositivo` para la condensada de impacto.
Playfair Display, de Claus Eggers Sørensen, en Google Fonts (SIL Open Font License 1.1): serif de las plantillas
`Plantilla-AntesDespues` y `Plantilla-ShowcaseDispositivo`. Ambas se cargan con `@remotion/google-fonts`.

| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) con modelos Whisper de OpenAI | MIT | Transcripción local (`scripts/voz/whisper_local.py`) |
