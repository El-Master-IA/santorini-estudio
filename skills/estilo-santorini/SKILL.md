---
name: estilo-santorini
description: Reglas de edición y de motion de Santorini (ritmo, subtítulos, zoom, sonido, textos y lo que Santorini espera). Úsala en toda pieza o edición de Santorini Estudio, antes del brief y antes de entregar, y cuando Santorini rechace o corrija un video, para anotar la lección.
---

# Estilo Santorini

Lo que hace que un video "se vea de Santorini": cosmética y cuidado personal para mujeres (kits, íntimo, corporal,
premium y la marca aliada Piel de Oro), con tienda en Colombia, envío a todo el país y pago contraentrega. Tono
cercano, femenino, directo y de alta energía comercial: español de Colombia, tuteo, frases cortas. Se llena con
material real (fase F3): videos publicados que funcionaron, material del equipo, referentes de la categoría y
podcast. Cada regla dice de dónde salió.

## Fijo desde la marca
Valores de `studio/src/marca/marca.json` (tomados de santorinitienda.com y de lo que entregó Santorini):
- Fondo ciruela `#1c0b16`, superficie `#2a1422`, línea `#432036`, texto `#fff5fa`, texto suave `#c9a9bb`, sombra
  cálida `#12060d`.
- Acento rosa `#fe82c5`; fucsia profundo `#e0338a` (botones, formas y sombras de color); rosa claro `#ffb3dc` (brillos
  y destellos, solo en titulares grandes). La luz de marca es el rosa.
- Contraste: el rosa sobre ciruela se lee bien a cualquier tamaño (8,2:1). El texto blanco sobre fucsia solo de 24 px o
  más (4,2:1). Sobre rosa, el texto va en ciruela `#241019`.
- Titulares en Montserrat 700-800, sin cursiva y sin MAYÚSCULAS forzadas (se escriben como frase normal); texto en
  Urbanist. Botones y etiquetas en píldora (radio completo); radios 12 / 20 / 32.
- Logo: solo `studio/public/marca/simbolo-santorini.png` (S blanca en círculo rosa, 400 px, fondo transparente; clave
  `marca.logos.simbolo`). No se usa a más de 400 px de alto: para piezas grandes se pide a Santorini el vector. No hay
  wordmark: el nombre se escribe «Santorini» en Montserrat junto al símbolo. No se redibuja, no se recolorea y no se
  genera con IA. El logo de Piel de Oro (marca aliada) no se usa.
- Sin degradados morado-azul genéricos ni glow neón (`kb/10`). La luz de marca es el rosa.

## Medido en su material
_Pendiente de F3._ Aquí van los valores medidos explicados: duración de plano, velocidad de voz, margen antes de
cada corte, estilo y posición de subtítulos, zoom digital, grade, música y LUFS.
Fuente: fichas de `referentes/santorini/`.

## Lo que Santorini espera
_Se llena con cada entrega:_ `[fecha] pieza · qué pidió cambiar → regla que queda`.

## No negociable
- No se inventan precios, promociones, descuentos, cifras, testimonios ni nombres de clientas. Los precios y ofertas
  los confirma Santorini (el monto del envío gratis cambia por temporada: no se cita).
- No se muestran datos personales de clientas (nombres, teléfonos, direcciones, chats de WhatsApp) en pantalla.
- El material de Santorini no sale de su computador.
- Se aplica la regla de contenido sensible de abajo en toda pieza.

## Contenido sensible
Cosmética íntima y de cuidado corporal en Colombia, con políticas estrictas de Meta y TikTok:
1. Solo se usan las afirmaciones que trae la ficha del producto. Ejemplo del Kit La Segura: «Adiós vello en 60
   segundos, sin dolor ni tirones» y que el aclarador «ayuda a aclarar» con uso constante (progresivo, mínimo 3 meses).
2. Nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga.
3. Los antes y después son de clientas reales, con su autorización, y llevan «Los resultados pueden variar según cada
   piel y la constancia de uso».
4. Si el video enseña a usar el producto, incluye las precauciones de la ficha: prueba en una zona pequeña, no usar en
   mucosas ni sobre piel irritada.
5. Nada de desnudez ni de zonas íntimas explícitas en imagen: se muestra el producto, manos, piernas, axilas o
   ilustración.
6. No se inventan precios, descuentos, cifras, testimonios ni clientas.
Ante la duda, se deja `[CONFIRMAR con Santorini]` y se pregunta antes de producir.
