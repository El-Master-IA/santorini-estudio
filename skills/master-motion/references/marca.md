# Marca

La marca activa es la de **Santorini** y no se cambia: `studio/src/marca/marca.json` (colores, fuentes, radios,
logos y reglas) y `marca.ts` (carga de fuentes). Los valores salen de santorinitienda.com y de lo que entregó
Santorini y se anotan en `studio/src/marca/tokens-santorini.json`. Si Santorini manda un manual, se actualizan
`marca.json` y `tokens-santorini.json`.

Santorini es una tienda de cosmética y cuidado personal para mujeres en Colombia (kits, íntimo, corporal, premium y la
marca aliada Piel de Oro). Tono cercano, femenino, directo y de alta energía comercial.

- Fondo ciruela `#1c0b16`, superficie `#2a1422`, línea `#432036`, texto `#fff5fa`, texto suave `#c9a9bb`, sombra cálida
  `#12060d`.
- Acento rosa `#fe82c5`; fucsia profundo `#e0338a`; rosa claro `#ffb3dc` (brillos, solo en titulares grandes).
- Contraste: rosa sobre ciruela se lee bien a cualquier tamaño (8,2:1); texto blanco sobre fucsia solo de 24 px o más
  (4,2:1); sobre rosa, el texto va en ciruela `#241019`.
- Titulares en Montserrat 700-800, sin cursiva y sin MAYÚSCULAS forzadas; texto en Urbanist. Botones y etiquetas en
  píldora (radio completo); radios 12 / 20 / 32.
- Logo: solo `studio/public/marca/simbolo-santorini.png` (S blanca en círculo rosa, 400 px, fondo transparente; clave
  `marca.logos.simbolo`). No se usa a más de 400 px de alto: para piezas grandes se pide a Santorini el vector. No hay
  wordmark: el nombre se escribe «Santorini» en Montserrat junto al símbolo. No se redibuja, no se recolorea y no se
  genera con IA. El logo de Piel de Oro (marca aliada) no se usa.
- La luz de marca es el rosa. Nada de degradados morado-azul genéricos ni glow neón.
- Las reglas de edición medidas en su material (ritmo, subtítulos, zoom, sonido) y la regla de contenido sensible
  (cosmética íntima) están en la skill `estilo-santorini`.

Si el manual llega o cambia: actualiza `tokens-santorini.json` y `marca.json` y corre `node scripts/lint-motion.mjs`
(F-01 avisa si una fuente quedó sin cargar).
