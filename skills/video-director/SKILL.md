---
name: video-director
description: >-
  Punto de entrada para producir un video de pantalla de Santorini (recorrer santorinitienda.com, un
  pedido o un flujo digital): reel promocional de 15/30 s o tutorial narrado con subtítulos, o
  ambos. Pregunta si va en celular, computador o los dos. Úsala cuando pidan "un video de la tienda",
  "cómo hacer tu pedido contraentrega en video", "tutorial de la web", "reel del Kit La Segura". Arma el guion con tiempos musicales, el video.config.json y el orden de trabajo, y reparte a
  las otras skills (kinetic-type, tutorial-voice-captions, video-assembly) o a las plantillas del
  estudio.
---

# Director del video de pantalla

## En Santorini Estudio

- Marca en `studio/src/marca/marca.json` (colores, Montserrat y Urbanist, símbolo de `studio/public/marca/`); reglas de edición y tono en la skill `estilo-santorini`.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Un guion de tienda solo muestra lo que el sitio tiene activo hoy y lo que Santorini aprobó.
- El material de Santorini (grabaciones de pantalla, capturas, voz) se queda en su computador, en `trabajo/` o `studio/public/clientes/` (fuera de git). No se sube a servicios externos.
- Flujo con el repo: este guion es el brief. Para animar, usa las skills hermanas de abajo; para algo que cabe en una plantilla, `mm-plantillas` (`Plantilla-TutorialPasos`, `Plantilla-ShowcaseDispositivo`, `Plantilla-SaasUiCristal`); para una pieza a medida, `master-motion`. Al terminar: `scripts/master.sh` (−14 LUFS) y `node scripts/verify.mjs`.
- Pieza típica de Santorini: «Cómo hacer tu pedido contraentrega», «Reel del Kit La Segura», «Recorrido por la tienda: Kits, Íntimo, Corporal y Premium». Los pasos reales del recorrido los confirma Santorini antes de grabar.
- **Contenido sensible (cosmética íntima, Colombia):** solo las afirmaciones de la ficha del producto; nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; si el video enseña a usar el producto, incluye las precauciones (prueba en zona pequeña, no en mucosas ni piel irritada); nada de desnudez ni zonas íntimas explícitas en imagen (producto, manos, piernas, axilas o ilustración); no se inventan precios, descuentos, cifras, testimonios ni clientas. Detalle en `estilo-santorini`.

Pipeline (cada caja es opcional si no tiene el programa instalado; se dice abajo qué usar en su lugar):

```
sitio o app abierto ─▶ capturas / grabación de pantalla ─▶ acto 1: celular o computador con la pantalla ─┐
                                                      └▶ tutorial-voice-captions (voz + subtítulos) ──┤
kinetic-type (acto 2: tipografía + acto 3: logo y cierre) ─────────────────────────────────────────────┤
                                                       video-assembly (música + efectos) ◀──────────────┘ ─▶ MP4 final
```

Ejemplos del guion: [guion-reel.example.md](references/guion-reel.example.md) y [guion-tutorial.example.md](references/guion-tutorial.example.md). Son plantillas con campos por confirmar, no datos reales.

## 1. Antes de nada: preguntar lo que falte (una sola tanda)

- **Qué se muestra** y dónde corre: la tienda pública (santorinitienda.com) u otra pantalla. Si hay que entrar con una cuenta, la contraseña la escribe Santorini en su equipo; **nunca en el chat ni en el config**.
- **Tipo**: reel (15 s, 30 s o ambos), tutorial (~2 min + cápsulas por paso), o los dos.
- **Dispositivo**: celular (compras desde el móvil), computador, o los dos (ver «Celular, computador o ambos»).
- **Pantallas protagonistas** (máx. 5 para el reel) y **qué NO mostrar** (datos de clientes, chats de WhatsApp, pedidos reales).
- **Marca**: ya está en `marca.json`; no se pide ni se cambia el logo.
- **Textos del cierre** (envíos nacionales, cómo cotizar por WhatsApp, CTA). Precios y promociones solo si Santorini los entrega por escrito.
- **Música**: la que entregue Santorini (con licencia de uso en redes) o una generada si hay herramienta (opcional). Los efectos salen de `studio/public/sfx-db` (`node scripts/sfx-db/buscar.mjs whoosh`). Anotar BPM.

## 2. Crear la carpeta de trabajo

Dentro de `trabajo/<pieza>/` (ya está fuera de git):

1. Copiar [video.config.example.json](assets/video.config.example.json) a `trabajo/<pieza>/video.config.json` y llenarlo.
2. Escribir `trabajo/<pieza>/GUION.md` con las tablas de abajo.

Los scripts de las skills hermanas esperan la carpeta de trabajo como argumento (`<out>`); usa `trabajo/<pieza>`.

## 3. Guion del reel (estructura que funciona)

Formato 1080×1920, 30 fps. Referencia de estilo: dispositivo con la pantalla → vuelo por la interfaz → tipografía cinética al ritmo → logo final.

| Acto | 15 s | 30 s | Qué pasa | Con qué |
|---|---|---|---|---|
| 1 | 0–6 s | 0–13 s | El celular o el computador muestra la pantalla 1; la cámara entra y recorre las pantallas 2–5 | `Plantilla-ShowcaseDispositivo` (mm-plantillas). Opcional: escena 3D en Blender (no está en este repo; ver «Requiere») |
| 2 | 6–12 s | 13–27 s | Tipografía cinética al golpe de la música: beneficio + lista + frase de cierre | `kinetic-type`, o presets de `studio` (`MaskTitle`, `CharCascade`, `WordRotator`) |
| 3 | 12–15 s | 27–30 s | Símbolo de Santorini, datos clave, CTA | `kinetic-type` (outro) con `studio/public/marca/simbolo-santorini.png` (≤ 400 px) |

**Ritmo**: a 120 BPM el golpe cae cada 0,5 s → `frame = 1 + 30·t`. Silencios antes de cada drop y drops en los tiempos del guion. Todo corte, entrada de texto y efecto de sonido cae en un golpe. Si la música tiene otro BPM, mover los tiempos de los tres actos con el mismo pulso.

### Celular, computador o ambos

| Dispositivo | Capturas | Acto 1 | Formato natural |
|---|---|---|---|
| Celular | capturas con ventana de 393×852 | `Plantilla-ShowcaseDispositivo` en teléfono | 9:16 |
| Computador | capturas con ventana de 1512×982 | `Plantilla-ShowcaseDispositivo` en laptop, o `Plantilla-SaasUiCristal` | 16:9 (también 9:16) |
| Ambos | las dos | el computador primero (el recorrido completo) y corte en un golpe al celular («y desde tu celular») | el del canal |

`device` en el config fija el valor por defecto. Con «ambos», las dos capturas deben mostrar la misma pantalla para que el corte se entienda.

## 4. Guion del tutorial

Tabla `# | Sección | Narración | En pantalla`: sección 0 = gancho (≤ 8 s), una por paso, la última = cierre con el símbolo. Narración en segunda persona (tuteo), frases cortas, sin tecnicismos. Cada sección autocontenida (rótulo «PASO N» + cierre) para cortarla como cápsula de 20–30 s. Para ganchos usa `ganchos-y-retencion`; para el texto de voz, `guiones-ugc-maestro`.

## 5. Reglas de veracidad (no negociables)

- Solo se muestra lo que el sitio tiene **activo hoy en producción**. Funciones en construcción: fuera del guion y de las capturas.
- Nada de cifras, testimonios, «gratis», tiempos de entrega, precios o descuentos sin confirmación escrita de Santorini (anotar en el guion quién lo confirmó y cuándo).
- Datos de personas reales (clientas, pedidos, chats): reemplazados por ejemplos (`replaceText` del config) o desenfocados. Nunca el teléfono ni el WhatsApp de una clienta en pantalla.
- Formularios (cotización, contacto, pago) se **llenan pero nunca se envían** durante la grabación.

## 6. Orden de trabajo

1. Capturas o grabación del recorrido (revisar cada una a ojo antes de seguir). Con el grabador de pantalla del equipo (por ejemplo la barra de juegos de Windows, Win + G). Si hay Playwright instalado, se puede automatizar con el config, pero **el script de captura no viene en este repo**.
2. Reel: acto 1 con la plantilla del dispositivo, y el acto 2 y 3 con `kinetic-type`, en paralelo.
3. Tutorial: `tutorial-voice-captions` (voz, subtítulos, escenas) o `Plantilla-TutorialPasos` si no hay HyperFrames.
4. `video-assembly` para el montaje, o `scripts/master.sh` para dejar el audio a −14 LUFS.
5. Revisión final: hoja de contactos y verlo completo con audio. Decir qué no se verificó (p. ej. «no lo vi en un celular»).

## Requiere (todo opcional)

- Node 20+, ffmpeg/ffprobe y `hyperframes` + `gsap` (npm) para `kinetic-type` y `tutorial-voice-captions`. Comprobar con `ffmpeg -version` y `npx hyperframes --version` antes de prometer tiempos. Si falta HyperFrames, usa los presets de Remotion del estudio (`kb/traduccion-hyperframes.md` explica el equivalente).
- Blender (escena 3D del dispositivo): no está en este repo. Si no hay, usa `Plantilla-ShowcaseDispositivo`.
- Captura automática con Playwright y Chrome: el script no viene en este repo. Si no está, graba a mano.
- Voz generada con IA: requiere una herramienta de voz conectada (por ejemplo ElevenLabs). Si no está, graba la voz una persona de Santorini y transcríbela con `scripts/voz/transcribir.sh`.
