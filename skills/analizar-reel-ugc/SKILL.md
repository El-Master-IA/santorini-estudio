---
name: analizar-reel-ugc
description: >-
  Analiza reels, videos y anuncios UGC de Instagram a partir de su link, de la
  forma más económica posible, para una creadora/creador UGC, marca personal o
  agencia de creadores. Usa esta skill SIEMPRE que se pida: analizar/desmenuzar
  un reel o anuncio UGC, estudiar a un/a referente UGC o a una marca, evaluar el
  hook/retención/CTA y la autenticidad de un UGC (propio o ajeno), sacar ideas o
  ganchos, o adaptar la estructura a un guion UGC en la voz de la marca. Funciona
  pegando el link: obtiene copy + métricas (barato) y, solo si hace falta,
  transcripción con timestamps (opcional, vía Apify), y devuelve informe en chat + documento
  descargable + guion UGC listo para grabar en 3 capas. También sirve para
  análisis comparativo de varios referentes y para preparar pitches de
  colaboración con marcas.
---

# Analizar Reel/UGC · modo económico

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono en la skill `estilo-santorini`. El «Contexto de marca» de abajo se llena con lo que Santorini entrega; sus datos no se inventan (precios, promociones, cifras y testimonios los confirma Santorini; no se inventan nombres de clientas).
- El análisis de reels ajenos es **referencia de estructura, no copia**: se modela el ritmo, el gancho y el CTA, nunca el texto ni el material de otra cuenta. El material de Santorini no sale de su computador.
- **Obtener el reel (opcional):** los Niveles 1 y 2 usan actores de Apify, **que requieren una cuenta y herramienta conectada y tienen costo; si no está, pide a Santorini el video descargado o el texto y la transcripción, y analiza con `scripts/voz/transcribir.sh`** (faster-whisper local, gratis) **y los frames con ffmpeg**. El Paso 1 y el marco de análisis funcionan igual.
- Flujo con el repo: **analizar → ganchos y guion (`ganchos-y-retencion`, `guiones-ugc-maestro`) → animar con `master-motion` o `mm-plantillas` → render**.
- Ejemplo de uso para Santorini: analizar el reel de una marca de depiladores o de cuidado corporal para ver cómo abre (gancho de problema o de resultado a la vista), cómo demuestra el producto y qué CTA usa, y adaptar la estructura a un reel del Kit La Segura (depilador en gel + aclarador) con las afirmaciones de su ficha.
- **Contenido sensible (cosmética íntima, Colombia):** solo las afirmaciones de la ficha del producto; nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; si se enseña a usar el producto, van las precauciones (prueba en zona pequeña, no en mucosas ni piel irritada); nada de desnudez ni zonas íntimas explícitas en imagen (producto, manos, piernas, axilas o ilustración); no se inventan precios, descuentos, cifras, testimonios ni clientas. Detalle en `estilo-santorini`.

Convierte el link de un reel/anuncio UGC de Instagram en un análisis estratégico
accionable para **[Tu marca]** (creador/a UGC, marca personal o agencia).
Prioriza **el menor costo posible** si se usa Apify (opcional) manteniendo la funcionalidad.

## Contexto de marca (completar una vez y leer siempre)

Si el usuario no ha dado este contexto, pídelo en un solo mensaje o trabaja con
supuestos marcados como [suposición].

```
Quién es:              [Nombre / marca] ([@tu_handle]) — facetas: [p.ej. creadora UGC,
                       profesional de [tu nicho], empresaria, dueña de agencia]
Objetivo(s):           [p.ej. (1) crecer marca personal, (2) posicionarse como referente en [nicho]]
Ángulo único:          [la voz contraria o diferencial que la hace viralizable]
Autoridad verificable: [credenciales/experiencias reales que nadie más combina]
Pilares (3-5):         [p.ej. bienestar sin castigo, propósito, autoridad, estética, persona > producto]
Estética:              [colores #HEX, tipografías]
Para qué analiza:      [estudiar referentes por faceta, afinar su contenido, sacar ganchos,
                       adaptar a guion, preparar colaboraciones, captar creadores]
KPI #1:                [p.ej. comentarios — meta >[N] por reel; ratio de conversación > alcance]
Voz:                   [adjetivos, persona gramatical, variante de español, palabras prohibidas]
Cumplimiento:          [marcas/claims que NO se pueden nombrar en pauta o perfil, claims médicos, etc.]
Puertas del funnel:    [servicio 1:1, tienda/COD, colaboraciones UGC, agencia, comunidad…]
Referentes:            ver reference/referentes.md
```

**Ejemplo para Santorini** (los datos reales los confirma la marca): "Santorini
(santorinitienda.com) — cosmética y cuidado personal para mujeres: kits, íntimo,
corporal y premium, con productos de la marca aliada Piel de Oro; envío a toda
Colombia, pago contraentrega y asesoría por WhatsApp. Ángulo único: [CONFIRMAR con
Santorini]. KPI #1: pedidos por WhatsApp y en la tienda. Voz: cercana, femenina,
directa y de alta energía comercial, tuteo, español de Colombia. Cumplimiento: solo
las afirmaciones de la ficha del producto; sin «elimina», «cura», «blanquea»,
«garantizado» ni «permanente»; sin precios ni descuentos sin confirmar."

## Regla de guiones (obligatoria)

**Todo guion se entrega SIEMPRE en 3 capas:** guion de voz, guion visual y guion
de actuación — más 3 variantes de hook (A/B/C). Detalle y ciencia de hooks en
`reference/guion-3capas-y-hooks.md`.

**Alineación con el sistema de guiones:** para escribir guiones, usa el sistema de
la skill `guiones-ugc-maestro` si está instalada (hook 10-14 palabras,
humanización LATAM, un solo CTA, re-enganches cada 5-7s, loop de rewatch). Si el
contenido es para un cliente y tienes una plataforma/MCP de gestión de contenido
con su ADN de marca/producto, consúltalo primero y respeta tono, avatar y ángulos;
si no existe, construye un ADN express antes de escribir.

## Regla de oro de costo

Gasta lo mínimo. Sigue este orden y **no escales de nivel sin avisar el costo**:

1. **Nivel 1 — Económico (~$0.005 USD/reel).** Por defecto SIEMPRE arranca aquí.
   Actor descargador → caption/copy, métricas (views, likes, comentarios,
   reproducciones, duración, autor) y link del video. Suficiente para analizar
   hook escrito, ángulo, oferta/CTA y rendimiento.

2. **Nivel 2 — Transcripción (~+$0.30 USD/reel).** Solo si el UGC es hablado
   (testimonio, voz en off, review en cámara) y el valor está en el audio.
   **Antes de correrlo avisa:** "Este UGC es hablado; para analizar el guion
   completo necesito transcribirlo, cuesta ~$0.30 USD. ¿Le doy?" y espera el OK.

3. **Análisis visual (frames).** Solo si lo piden explícitamente. Pide que suban
   el .mp4 al chat y extrae frames localmente con ffmpeg (gratis), no por Apify.

Si se procesan varios reels, recuerda el costo acumulado antes de correr el lote.
(Los precios son orientativos; verifica el precio actual del actor antes de lotes grandes.)

## Flujo de trabajo

### Paso 1 — Objetivo
Ten claro para qué es (si no lo dicen, pregúntalo en una línea):
- **Estudiar referente/marca** → replicar estructura, hooks, ángulos UGC.
- **Mejorar un UGC propio** → diagnosticar retención, autenticidad y conversión.
- **Sacar ideas/ganchos** → patrones para la parrilla de contenido.
- **Adaptar a guion UGC** → convertir la estructura en guion en la voz de la marca.
- **Preparar colaboración** → analizar la marca y proponer un UGC a la medida.

### Paso 2 — Nivel 1 (siempre)
- Actor: `seemuapps/instagram-video-downloader`
- Input: `{ "postUrls": ["<LINK_DEL_REEL>"], "saveFiles": false }`
- Devuelve: `caption`, `viewCount`, `playCount`, `likeCount`, `commentCount`,
  `videoDuration`, `authorUsername`, `authorFullName`, `authorIsVerified`,
  `thumbnailUrl`, `takenAt`, `productType`, `downloads[].videoUrl`.
- Llama con `call-actor` del servidor de Apify. Analiza según
  `reference/marco-analisis-ugc.md`.

### Paso 3 — ¿Escalar a Nivel 2?
SÍ si es hablado y el caption no explica el mensaje (testimonios, reviews,
tutoriales hablados). NO si el caption ya trae el copy o es UGC visual/musical.
Si SÍ: avisa el costo (~$0.30) y al confirmar llama:
- Actor: `truefetch/instagram-video-transcript`
- Input: `{ "video_url": "<LINK_DEL_REEL>", "translate": "spanish" }`
  (omite `translate` si ya está en español)
- Devuelve `transcript.text` y `transcript.segments[{start,end,text}]` (útil para
  leer ritmo y puntos de retención) + metadata.

### Paso 4 — Analizar
Aplica `reference/marco-analisis-ugc.md`. Calcula ratios con datos reales.

### Paso 5 — Entregar (3 salidas)
Genera SIEMPRE, salvo que pidan menos, las 3 salidas de `reference/plantillas.md`:
- **A. Informe en chat** (estructura fija, voz de la marca).
- **B. Documento descargable** (.docx con la skill `docx` si está disponible).
- **C. Guion listo para grabar** en 3 capas + 3 hooks, adaptado al ángulo único de la marca.

Antes de entregar, pasa el checklist de coherencia de `reference/plantillas.md`.
