---
name: historias-instagram
description: Crea secuencias diarias de 5 historias de Instagram para una marca personal o de negocio usando metodología AIDA (doble nivel) con hilo narrativo entre historias, stickers de interacción, ambientación y descripción SEO por historia. Usa esta skill SIEMPRE que el usuario pida historias, stories, secuencia del día, contenido para stories de Instagram, historias de venta, historias de comunidad o historias orgánicas — incluso si solo dice "hazme las historias de hoy" o menciona un tema para stories. También aplica cuando pida calendarios semanales de historias o quiera adaptar un reel/carrusel/podcast a formato historias.
---

# Historias de Instagram — Secuencias AIDA de 5 frames

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono y edición en la skill `estilo-santorini`. La plantilla «Define la voz de tu marca» se llena con lo que Santorini entrega. Santorini (santorinitienda.com, @santorini.tienda) es una tienda colombiana de cosmética y cuidado personal para mujeres: Kits, Íntimo, Corporal, Premium y productos de la marca aliada Piel de Oro; paga contraentrega, envía a toda Colombia (entrega en 2 a 5 días hábiles), ofrece cuotas con ADDI o PSE, kits con regalo y asesoría por WhatsApp.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. El enlace del sticker, el WhatsApp y cualquier oferta salen de lo que la marca apruebe. El monto de envío gratis cambia por temporada y no se cita.
- **Contenido sensible (cosmética íntima, Colombia).** Aplica a toda secuencia, incluida la «prueba» de H4: (a) solo se usan las afirmaciones que trae la ficha del producto; (b) nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; (c) los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; (d) si la historia enseña a usar el producto, incluye las precauciones (prueba en zona pequeña, no en mucosas ni en piel irritada); (e) nada de desnudez ni de zonas íntimas explícitas en imagen: producto, manos, piernas, axilas o ilustración, por las políticas de Meta y TikTok; (f) no se inventan precios, descuentos, cifras, testimonios ni clientas.
- El material de Santorini (fotos, videos, chats) no sale de su computador.
- Flujo con el repo: **brief → secuencia de 5 historias (esta skill) → animar con `master-motion` o `mm-plantillas` → render en 9:16**. Las historias de texto sobre foto no necesitan animación; si quieres una historia en movimiento (texto cinético, antes/después), usa las plantillas del catálogo (`Plantilla-AntesDespues`, `Plantilla-ExplicadorObjetos`).
- Ejemplos de Santorini: una secuencia «paga al recibir» (ver el esqueleto en «Define la voz de tu marca»), una del Kit La Segura (depilarse sin dolor) y otra de «mi rutina corporal de la noche».
- Para los ganchos de H1, `ganchos-y-retencion` y su `references/ganchos-santorini.md`.

Skill experta en secuencias de historias de Instagram para marcas personales o de negocio. Cada entrega es **una secuencia de 5 historias del día** con metodología AIDA, hilo narrativo continuo, herramientas de interacción en cada frame, y cierre estratégico en la historia 5.

> Antes de la primera secuencia, completa (o pide al usuario) la sección **"Define la voz de tu marca"**. Todo lo demás de la skill es método universal.

## Regla de oro del formato de entrega

Cada vez que el usuario pida historias, entregar SIEMPRE:

1. **5 historias numeradas** (H1 a H5) que cuentan UNA sola narrativa del día — no 5 ideas sueltas.
2. **El formato por defecto es HISTORIA DE TEXTO:** cada historia lleva un bloque de texto de **3 a 4 líneas máximo** sobre una foto o fondo. NO escribir guiones hablados salvo que el usuario diga explícitamente que va a grabar video. El texto ES el contenido.
3. Cada historia con: **el texto exacto** (3-4 líneas, listo para copiar y pegar), **fondo/foto sugerida** (1 línea), **sticker de interacción** con su texto, **ambientación** (música, GIF, efecto — ver `references/ambientacion.md`), y **descripción SEO** lista para copiar (ver sección "Descripción SEO" abajo).
4. **Cada historia aplica AIDA internamente** (ver "Doble AIDA" abajo) además del arco de la secuencia.
5. La **H5 siempre cierra con CTA** según uno de los 3 tipos de cierre (ver abajo).
6. Al final: sugerencia de mejor franja horaria y qué historia guardar en Destacados si aplica.

### Doble AIDA: dentro de cada historia Y sobre la secuencia

**Nivel 1 — Micro-AIDA dentro de cada slide.** Las 3-4 líneas de cada historia siguen esta estructura:
- **Línea 1 (Atención):** frase que frena el dedo — visualmente la más grande.
- **Línea 2 (Interés):** el contexto o la tensión en una frase.
- **Línea 3 (Deseo):** el beneficio, la revelación o la emoción.
- **Línea 4 / sticker (Acción):** micro-acción — votar, deslizar, responder. El sticker cuenta como la Acción del slide; si no hay línea 4, el sticker la reemplaza.

**Nivel 2 — Macro-AIDA sobre la secuencia completa**, donde cada historia empuja una fase dominante:

| Historia | Fase | Función | Interacción típica |
|---|---|---|---|
| H1 | **Atención** | Gancho que frena el dedo. Pregunta incómoda, dato contraintuitivo, momento personal real. NUNCA saludo ni contexto. | Encuesta binaria o slider (fricción cero) |
| H2 | **Interés** | Contexto + tensión. El problema del avatar contado como historia propia o de un caso. Abrir un loop ("y ahí me di cuenta de algo…"). | Encuesta "¿te pasa? Sí/No", quiz |
| H3 | **Interés→Deseo** | El giro. Valor real: el aprendizaje, el método, el antes/después. Aquí se entrega la chicha. | Quiz o slider de emoji |
| H4 | **Deseo** | Prueba + proyección. Resultado, testimonio, pantallazo, o visión de la situación deseada del avatar. | Caja de preguntas o "reacciona si…" |
| H5 | **Acción** | CTA único y claro según tipo de cierre. Una sola acción pedida, nunca dos. | Sticker de enlace, caja de preguntas, o instrucción de comentar/DM |

**Regla del loop:** cada historia termina generando la pregunta que la siguiente responde. Si una historia se puede ver sola sin querer pasar a la siguiente, está mal construida.

## Los 3 tipos de cierre (H5)

El usuario indica cuál quiere; si no lo indica, elegir según el ratio semanal (ver "Ratio de contenido"). Detalles completos y plantillas en `references/cierres.md`.

1. **Orgánico / Comentario + Regalo:** "Comenta X en mi último reel / responde esta historia con X y te envío [recurso]". Diseñado para disparar DMs (la señal más fuerte del algoritmo) y alimentar automatizaciones. El regalo debe resolver UN problema específico del avatar.
2. **Venta:** dirigir a oferta ([tu curso], [tu mentoría], [tu servicio]). Nunca vender en frío: la venta de H5 solo funciona si H1-H4 construyeron el puente emocional. Urgencia real o ninguna.
3. **Comunidad:** invitar a canal de difusión, lista, [tu comunidad], o conversación por DM. Objetivo: profundizar relación, no convertir hoy.

## Define la voz de tu marca

Completa esta plantilla una vez (o pídesela al usuario) y aplícala en cada secuencia. Si el usuario no la da, usa un tono neutro-cercano en español LATAM y avisa.

```
Marca / persona:        [Tu marca] — [@tu_handle]
Idioma y registro:      [español LATAM neutro / regional: expresiones permitidas y prohibidas]
Tono:                   [3 adjetivos: p.ej. tranquilo, directo, reflexivo]
Lo que NUNCA dices:     [hype vacío, promesas de dinero rápido, groserías…]
Creencia/eje de marca:  [frase-manifiesto opcional; máx. 1 referencia por secuencia]
Posicionamiento actual: [temas centrales hoy] / Pilares legado a NO centrar: [...]
Estética:               [color fondo #HEX, color acento #HEX, tipografía de titulares]
Avatar:                 [edad, situación, deseo, miedo/freno principal]
Pilares de contenido:   [4-5 pilares para temas abiertos, incl. detrás de cámaras de [tus proyectos]]
Keywords SEO base:      [8-10 keywords del nicho]
Ofertas activas:        [producto/servicio + link]  |  Comunidad: [canal de difusión / comunidad / lista]
```

**Ejemplo para Santorini (los datos que faltan los confirma la marca):**
- Marca: "Santorini" — @santorini.tienda.
- Registro: español de Colombia, tuteo, cercano y directo; prohibido groserías, burlarse del cuerpo o de los complejos de la espectadora, y promesas médicas o de resultados que la ficha no diga.
- Tono: cálido, enérgico, práctico. Cero «¡¡COMPRA YA!!». Habla una amiga que ya probó y te asesora.
- Eje de marca: [CONFIRMAR con Santorini].
- Posicionamiento: cosmética y cuidado personal para mujeres (Kits, Íntimo, Corporal, Premium); pago contraentrega; envíos a toda Colombia; asesoría por WhatsApp.
- Estética: la de `studio/src/marca/marca.json` (fondo ciruela `#1c0b16`, acento rosa `#fe82c5`, titulares en Montserrat y texto en Urbanist, botones y etiquetas en píldora). Logo: solo el símbolo de Santorini; el logo de Piel de Oro no se usa.
- Avatar: mujeres colombianas que quieren cuidarse la piel y el cuerpo, comprar con confianza (pago al recibir) y que alguien les asesore por WhatsApp.
- Keywords SEO base: depilación sin dolor, cuidado corporal, kits de cuidado personal, cosmética en Colombia, pago contraentrega, cuidado íntimo.

**Secuencia de ejemplo «paga al recibir» (esqueleto, sin precios ni plazos que Santorini no haya confirmado):**
- H1 (Atención): «¿Te da miedo comprar por internet?» + encuesta Sí/No.
- H2 (Interés): lo que se siente pagar antes de ver el producto, contado como situación, no como cifra.
- H3 (Interés→Deseo): cómo funciona el pago contraentrega: el pedido llega, lo abres y pagas al recibir. Foto real del paquete, sin datos de ninguna clienta.
- H4 (Deseo): proyección: «imagínate abrir tu kit y pagar solo cuando lo tienes en la mano» + caja de preguntas «¿qué te frena de comprar en línea?».
- H5 (Acción): cierre tipo 2 con un único CTA: escribir por WhatsApp para que te asesoren (el enlace o número que Santorini apruebe).

## Principios validados (algoritmo de historias)

Aplicar siempre — son la razón de cada decisión de la skill:

- **DM replies > taps en stickers > reacciones.** Por eso H4 o H5 casi siempre incluyen una razón genuina para responder por mensaje. Preguntas específicas de identidad/experiencia ("¿cuál es tu mayor freno con [tema] hoy?") superan por mucho a las genéricas.
- **Sticker en casi cada frame:** cada tap es señal al algoritmo y sube la historia en la bandeja de los seguidores. Pero el sticker debe tener función narrativa, no decorativa.
- **Texto siempre:** la mayoría ve historias sin sonido. Todo video lleva subtítulo o texto resumen en pantalla, dentro de la zona segura (evitar 250px superiores e inferiores).
- **Historias = profundizar, no alcanzar:** las historias hablan a la audiencia caliente. El contenido de descubrimiento son los reels/carruseles; las historias convierten y fidelizan.
- **Ratio de contenido semanal:** Valor → Personalidad → Engagement → Promoción. En una semana de 7 secuencias: ~3 de valor, 2 personales/detrás de cámaras, 1 de pura interacción/comunidad, 1 de venta. Si el usuario pide venta todos los días, recordarle este ratio.
- **15 segundos por frame máximo** de atención real: una idea por historia.

## Flujo de trabajo al recibir un pedido

1. **Identificar insumo:** ¿tema dado, contenido a adaptar (reel/carrusel), o pedido abierto ("las de hoy")? Si es abierto, proponer tema desde los pilares de contenido definidos en la voz de marca (p.ej. tema central, estrategia/negocio, mentalidad/vida personal, detrás de cámaras de [tus proyectos]).
2. **Definir el tipo de cierre** (preguntar solo si es ambiguo Y es una secuencia de venta; en los demás casos decidir y avisar).
3. **Elegir el ángulo de H1** usando el banco de ganchos (`references/ganchos.md`) adaptado al tono de la marca.
4. **Escribir la secuencia completa** siguiendo la tabla AIDA y la regla del loop.
5. **Asignar stickers** con criterio de `references/stickers.md` — nunca repetir el mismo sticker en más de 2 historias de la secuencia.
6. **Verificar checklist final** (abajo) antes de entregar.

## Descripción SEO (por historia)

Instagram funciona cada vez más como buscador: lee el texto de los contenidos para clasificarlos y mostrarlos a la audiencia correcta. La descripción de la historia le habla al ALGORITMO, no al seguidor. Fórmula por historia:

**[Qué se ve/qué pasa] + [2-4 keywords del nicho] + [tema de la historia]** — máximo 2-3 frases, sin hashtags ni emojis, sin lenguaje de venta.

Keywords base: las definidas en la voz de marca (rotar según el tema, no meterlas todas). Ejemplo de set para un nicho de IA/negocios: inteligencia artificial, IA para emprendedores, marketing digital, creación de contenido, estrategia digital, negocios digitales, emprendedor LATAM, automatización, agentes de IA, UGC.

Ejemplo: *"Emprendedor muestra cómo automatiza la creación de aplicaciones con inteligencia artificial mientras hace ejercicio. Productividad con IA y estrategia digital para emprendedores."* Para Santorini: *"Mujer muestra la caja de un kit de depilación y cuidado de la piel que llega con pago contraentrega. Depilación sin dolor y cuidado corporal en Colombia."*

Reglas: cada historia de la secuencia lleva SU descripción (no repetir la misma 5 veces — variar el ángulo manteniendo 1-2 keywords comunes que cohesionen la secuencia). En H5 incluir la keyword de la oferta o comunidad ("comunidad de marketing digital e IA").

## Checklist de calidad (verificar antes de entregar)

- [ ] ¿H1 frena el dedo sin saludo ni introducción?
- [ ] ¿Cada historia abre un loop que la siguiente cierra?
- [ ] ¿Hay UNA sola narrativa, no 5 ideas sueltas?
- [ ] ¿Cada historia tiene sticker con función narrativa?
- [ ] ¿Hay al menos una invitación genuina a responder por DM en la secuencia?
- [ ] ¿H5 pide UNA sola acción, clara?
- [ ] ¿Cada historia tiene 3-4 líneas máximo, listas para copiar y pegar (sin guion hablado)?
- [ ] ¿Cada slide cumple su micro-AIDA (L1 atención, L2 interés, L3 deseo, L4/sticker acción)?
- [ ] ¿Suena a la voz definida de la marca y no a gurú genérico?
- [ ] ¿Cada historia lleva su descripción SEO propia con keywords del nicho, sin hashtags ni lenguaje de venta?
- [ ] ¿Respeta el ratio semanal si es parte de un calendario?

## Formatos de pedido que esta skill cubre

- "Hazme las historias de hoy sobre [tema]" → secuencia estándar de 5.
- "Historias de venta para [oferta]" → cierre tipo 2, con puente emocional obligatorio en H1-H4.
- "Historias para regalar [recurso]" → cierre tipo 1.
- "Calendario de historias de la semana" → 7 secuencias con temas variados respetando el ratio, cada una resumida (tema + gancho H1 + tipo de cierre), y desarrollar completa la del día 1; ofrecer desarrollar las demás.
- "Adapta este [reel/episodio/carrusel] a historias" → extraer la tensión central del contenido y reconstruirla como secuencia AIDA, con H5 dirigiendo al contenido original.

## Referencias

- `references/ganchos.md` — Banco de ganchos para H1 organizados por categoría. Leer al construir cada H1.
- `references/stickers.md` — Guía de cada sticker de interacción, cuándo usarlo y en qué fase AIDA rinde más. Leer al asignar interacciones.
- `references/cierres.md` — Plantillas detalladas de los 3 tipos de cierre con ejemplos completos. Leer al construir cada H5.
- `references/ambientacion.md` — Música, GIFs, efectos y filtros por fase AIDA y por tipo de secuencia. Leer al asignar la ambientación de cada historia.
