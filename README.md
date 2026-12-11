# Santorini Estudio

El estudio de video de **Santorini** dentro de Claude Code. Junta el director de motion y las plantillas
de Master Motion con un editor de grabaciones, con la marca de Santorini y las reglas aprendidas de su material.

Corre en el computador de Santorini donde se instala. El material de Santorini no sale de ese equipo.

## Comandos

| Comando | Para qué |
|---|---|
| `/santorini-doctor` | Revisa que el equipo tenga todo; dice qué instalar |
| `/mm-catalogo` | Muestra las plantillas y presets |
| `/mm-plantilla` | Hace un video con una plantilla y tu contenido |
| `/master-motion` | Dirige una pieza a medida: brief → guion → voz → storyboard → animática → animación → crítico |
| `/mm-render` | Render y master de una pieza aprobada |
| `/replicar <url>` | Convierte la edición de un Reel o TikTok en plantilla propia |
| `/editar-crudo` | _Próximo (F4):_ edita grabaciones crudas con cortes, subtítulos y marca |
| `/podcast` | _Próximo (F5):_ corte largo y clips verticales del podcast |
| `/video-producto` | _Próximo (F6):_ producto + descripción + referente → video |

## Presets

La tabla la genera `node scripts/catalogo.mjs`; el catálogo visual está en `catalogo/index.html`.

Las miniaturas y los videos de ejemplo del catálogo (`catalogo/miniaturas/` y `catalogo/videos/`) todavía no están
generados con la marca de Santorini: la página muestra un recuadro «sin vista previa» donde faltan. Se generan en el
computador con `node scripts/catalogo.mjs --miniaturas --videos` (también acepta ids de plantillas o presets).

<!-- catalogo:presets -->
| Grupo | Presets |
|---|---|
| Tipografía | MaskTitle · CharCascade · WordRotator · MarkerHighlight · ScrambleResolve · StretchRepeater · VariableAxisType · TextOnPath · TextWarp · TextTunnel · MarqueeRows · BlurStack · TypeSandwich |
| Datos | LineDraw · CountUp · MapTrace · BarRace · UnitGrid |
| Retención y captions | LowerThird · KaraokeCaption · WordWindowCaption · PunchIn · SpeedLines · ImpactFrame · ChipCaption · Pill |
| Forma, cámara y 3D | CameraRig · Parallax · DepthCards · LogoSting · BlenderLayer · ShapeMorph · GooeyMerge · IsoScene · CutoutObject |
| Transiciones | SplitReveal · Whip · ZoomThrough · MaskWipe · NoiseBlocks · ClockWipe · LightLeak |
| Texturas y estilos | GlitchHit · LottieLayer · Look · BoilLine · RisoLayer · BayerDither · PaperTear · SliceDisplace · GradientFlow |
| Renders de servidor | DeviceOrbit · ClayRebote · Datamosh |
| Interfaz y producto | Cursor · ScreenFrame · BentoGrid · CardMorph · CardCarousel · BeforeAfter · SplitStack |
| Anotación | Trazo · Circulo · Recuadro · Flecha · Subrayado · Tachado · Callout · Nodo · AnilloPunteado · Llave · DatoCallout · PasoTracker · Lupa |
<!-- /catalogo:presets -->

## Skills de contenido

Skills de guion, ganchos, estrategia, copy y video de pantalla. Cada una trae su sección «En Santorini Estudio» (marca,
reglas de no inventar datos, flujo hacia `master-motion` / `mm-plantillas`). Origen y licencias: `CREDITOS.md`.

**Narrativa y storyboard (video de pantalla)**

| Skill | Para qué |
|---|---|
| `video-director` | Entrada del video de pantalla de la tienda: reel de 15/30 s o tutorial; arma el guion con tiempos y el orden de trabajo |
| `kinetic-type` | Tipografía cinética al ritmo de la música y cierre con el logo (HTML + GSAP; HyperFrames opcional) |
| `tutorial-voice-captions` | Tutorial narrado: voz, tiempos por palabra, subtítulos dinámicos y escenas por paso |
| `video-assembly` | Montaje final con ffmpeg: música, efectos de `studio/public/sfx-db`, −14 LUFS y cápsulas |

**Guiones y ganchos**

| Skill | Para qué |
|---|---|
| `guiones-ugc-maestro` | Guiones de reels, TikToks y anuncios en video, con variantes de gancho y humanización |
| `ganchos-y-retencion` | Elegir el gancho según nivel de conciencia y objetivo; banco de 320 y ganchos para Santorini |
| `reels-formulas-virales` | Cinco fórmulas de guion corto, banco de ganchos, captions y lead magnets en PDF |
| `guiones-picantes-generico` | Guiones de opinión y newsjacking con postura calibrada |
| `analizar-reel-ugc` | Desmenuzar un reel ajeno (estructura, gancho, CTA) y adaptarlo a un guion propio |

**Estrategia y redes**

| Skill | Para qué |
|---|---|
| `estrategia-contenido` | Decidir público, ángulo, razón de compra, formato y cierre; armar una serie sin que suene repetida |
| `historias-instagram` | Secuencias de 5 historias con AIDA, stickers y cierre |
| `contenido-marca-master` | Ficha de identidad de la marca y qué skill usar según el pedido |

**Copy**

| Skill | Para qué |
|---|---|
| `ad-creative` | Textos y variantes de anuncios de pago con límites por plataforma (en inglés; MIT) |
| `content-humanizer` | Que un texto no suene escrito por IA (en inglés; MIT) |

## Estructura

```
estudio.config.json   modelo de Whisper, render, carpeta de trabajo
scripts/doctor.sh     revisión del entorno
scripts/humo.sh       prueba de render de 5 s
studio/               Remotion: marca de Santorini, kit de movimiento, presets, plantillas
kb/                   criterio de motion (anti-look-IA, tiempos, tipografía, sonido…)
skills/               director de motion, plantillas, estilo-santorini y skills de contenido
agents/               analista-referencias y critico-motion
referentes/santorini/ fichas medidas del material de Santorini y de la categoría
trabajo/              material del cliente y temporales (fuera de git)
estudio.local.json    ajustes de este computador: carpetas del Escritorio, Whisper (fuera de git)
```

En el computador del equipo, el material y las entregas van en `Escritorio\Santorini Estudio\` (01 Crudos … 05 Entregas).

## Instalar

Lo más fácil: pega en Claude Code el prompt de [PROMPT-INSTALACION.md](PROMPT-INSTALACION.md). Clona el estudio,
instala lo que falte, conecta el plugin y hace la prueba de render.

A mano:

```
/plugin marketplace add El-Master-IA/santorini-estudio
/plugin install santorini-estudio@santorini-estudio
```

Antes hay que clonar el estudio y sus programas: paso a paso en [INSTALAR.md](INSTALAR.md).

## Fases

| Fase | Entrega | Estado |
|---|---|---|
| F1 | Esqueleto, ejecución local, doctor | hecha |
| F2 | Marca de Santorini en el studio | hecha (faltan el ícono del plugin y las miniaturas y videos de ejemplo del catálogo, ver arriba) |
| F3 | Entrenamiento con videos publicados, crudos, referentes y podcast | espera material |
| F4 | `/editar-crudo` | pendiente |
| F5 | `/podcast` | pendiente |
| F6 | `/video-producto` | pendiente |
| F7 | Instalación en el equipo de Santorini | pendiente |

Origen y licencias: `UPSTREAM.md` y `CREDITOS.md`.

## Licencia y marca

El código es MIT (ver `LICENSE`). La marca de Santorini (logo de `studio/public/marca/`, `studio/src/marca/` y
el nombre) es de Santorini y **no** entra en la licencia MIT: no se usa fuera de piezas de Santorini. Lo mismo vale para
los nombres e imágenes de los productos y de la marca aliada Piel de Oro.
El material de Santorini (crudos, podcast, conversaciones) nunca se sube a este repositorio.
