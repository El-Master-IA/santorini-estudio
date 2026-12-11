---
name: reels-formulas-virales
description: Sistema de ganchos y guiones de video corto (Reels, TikTok, Shorts) para marcas personales, creadores y marcas de LATAM. Combina 5 fórmulas de guion validadas con ingeniería inversa de creadores top de IA (34 videos transcritos), un sistema de decisión de 3 palancas basado en evidencia (alcance ≠ vínculo ≠ venta, medido sobre 95M de observaciones), un banco de 375 ganchos clasificados en 15 familias, Y la producción del lead magnet prometido en el mismo turno (PDF dark luxury, pack de prompts, checklist) con su estrategia de entrega. Usa esta skill SIEMPRE que se pidan guiones de reels, hooks, ganchos, videos de IA, contenido para marca personal, guiones de tutorial, lead magnets, o cuando haya que elegir con qué gancho abrir cualquier pieza de video — incluso si solo se dice "hazme un reel", "dame ganchos para esto" o "cómo abro este video".
---

# Reels y Ganchos — Sistema de Fórmulas Virales

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono y edición en la skill `estilo-santorini`. Santorini (santorinitienda.com, @santorini.tienda) es una tienda colombiana de cosmética y cuidado personal para mujeres: Kits, Íntimo, Corporal, Premium (equipos Nu Skin ageLOC) y productos de la marca aliada Piel de Oro. Declara pago contraentrega, envío a toda Colombia, cuotas con ADDI o PSE, kits con regalo, asesoría por WhatsApp y entrega en 2 a 5 días hábiles. Tono cercano, femenino, directo y de alta energía comercial; tuteo colombiano.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Los números «hiperespecíficos» que piden las fórmulas salen de datos reales de la marca o de la ficha del producto; si no hay, se usa una situación concreta sin cifra. Los lead magnets (guías, checklists) los aprueba Santorini antes de publicarse. El monto de envío gratis cambia por temporada y no se cita.
- **Contenido sensible (cosmética íntima, Colombia).** Todo reel de esta skill respeta: (a) solo las afirmaciones que trae la ficha del producto; (b) nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; (c) los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; (d) si el reel enseña a usar el producto, incluye las precauciones (prueba en zona pequeña, no en mucosas ni en piel irritada); (e) nada de desnudez ni de zonas íntimas explícitas en imagen: producto, manos, piernas, axilas o ilustración, por las políticas de Meta y TikTok; (f) no se inventan precios, descuentos, cifras, testimonios ni clientas. Las fórmulas con «números específicos» o «resultado + plazo» se adaptan a lo que dice la ficha, no a una promesa.
- El material de Santorini no sale de su computador.
- Flujo con el repo: **brief → guion con una fórmula F1-F5 (esta skill) → animar con `master-motion` o `mm-plantillas` → render**. Un reel del Kit La Segura (producto, manos, piernas o axilas) encaja en F4 (experimento) o F3 (opinión); un tutorial de rutina corporal o de cómo escoger tu kit, en F1; la serie «paga al recibir» (el pedido llega, lo abres, pagas), en F5.
- Ganchos del banco: úsalos con `ganchos-y-retencion`, que incluye `references/ganchos-santorini.md` con ganchos ya pensados para Santorini. Las cifras y los casos de los ejemplos de esta skill son ilustrativos.
- Automatización de comentarios → DM (ManyChat, Botcake y similares): **es opcional; requiere una herramienta de pago conectada. Si no está, el CTA es «escríbenos por WhatsApp» con el enlace que Santorini apruebe**.
- Los PDF con marca usan `scripts/generar_pdf_marca.py` (requiere `reportlab`, no incluido; si no está, entrega el contenido en Markdown).

Sistema de guiones basado en ingeniería inversa real (34 videos transcritos de 5 referentes top de IA, métricas de 180 posts) **más** un sistema de decisión de ganchos construido sobre evidencia académica y datos de plataforma.

## PASO -1 — CONFIGURA LA MARCA (una sola vez)

Antes del primer guion, pide (o lee del contexto) estos datos y úsalos en todo lo que sigue. Si faltan, pregunta; no inventes.

| Campo | Placeholder | Ejemplo ficticio |
|---|---|---|
| Nombre / marca | `[Tu marca]` | "Santorini" |
| Handle | `[@tu_handle]` | @santorini.tienda |
| Nicho | `[tu nicho]` | cosmética y cuidado personal para mujeres (Kits, Íntimo, Corporal, Premium) |
| Avatar | `[tu avatar]` | mujer colombiana que quiere cuidar su piel y su cuerpo, comprar con confianza (pago al recibir) y que le asesoren por WhatsApp |
| Casos reales propios | `[tus casos]` | solo los que Santorini entregue y autorice; nunca inventados |
| Herramienta de automatización de DMs (opcional) | `[tu herramienta]` | la que ya use la marca; si no hay, el CTA es «escríbenos por WhatsApp» |
| Firma de captions | `[tus 1-2 emojis]` | los que apruebe Santorini |
| Frase de cierre de marca | `[tu frase]` | la que Santorini apruebe |

## PASO 0 — LA PREGUNTA QUE VA ANTES DEL GANCHO

**Nunca escribas un gancho sin haber decidido qué palanca mueves.** Están medidas y son casi ortogonales — en el caso emocional, opuestas.

Liadeli, Sotgiu & Verlegh (*Journal of Marketing* 2023, meta-análisis de 95.295.208 observaciones):
- Contenido **emocional** → engagement 0,266 · **ventas −0,073**
- Contenido **informativo** → ventas **0,580** · engagement no significativo

| Palanca | Busca | Métrica | Familias de gancho | Fórmula de guion |
|---|---|---|---|---|
| **ALCANCE** | Que gente nueva vea | sends per reach | 2, 7, 8, 14, 15 | F3, F4 |
| **VÍNCULO** | Que sigan y confíen | comentarios largos, DMs | 3, 6, 9, 10 | F3, F5 |
| **VENTA** | Que compren | CPA, ROAS | 1, 4, 5, 11, 12, 13 | F1, F2 |

Si no puedes nombrar la métrica con la que vas a juzgar la pieza, no la produzcas.

**La única salida al trade-off** (Akpinar & Berger, *JMR* 2017): apelación emocional donde **la marca es parte necesaria de la historia**. Prueba práctica: si la historia funciona igual sin tu producto, viralizaste el contenido de otro.

## DEFINE LA VOZ DE TU MARCA

La voz es innegociable una vez definida: todos los guiones, captions y lead magnets la respetan. Completa esta plantilla:

```
VOZ:         [registro en 1 línea: ej. autoridad serena / cercana y divertida / técnica y directa]
SÍ DICE:     [2-4 muletillas o expresiones propias, regionalismos incluidos]
NUNCA DICE:  [lo que rompe la voz: ej. hype de gurú, euforia gritada, groserías]
AVATAR:      [a quién le habla y en qué unidad traduce todo beneficio: plata, tiempo, clientes...]
CREDENCIAL:  [por qué le creen: ¿enseña la herramienta o demuestra el resultado?]
VALORES:     [temas personales que aparecen y con qué frecuencia máxima; ej. fe, familia — sutil, 1 vez por secuencia, nunca como argumento de venta]
DURACIÓN:    tutoriales [75-100s] · opinión/personalidad [20-40s]
MEZCLA:      ~[70]% tutorial-valor / ~[30]% personalidad-opinión
```

**Ejemplo ficticio** (consultora de IA para negocios, Ciudad de México):
- **Voz**: autoridad serena, cero hype de gurú. "Va, te explico" y "sin rollo" caben; la euforia gritada no.
- **Avatar**: emprendedor LATAM 25-40 que quiere facturar, no curioso de tecnología. Todo beneficio se traduce a plata, tiempo o clientes.
- **Credencial**: no enseña la herramienta — demuestra el negocio. Ancla siempre que puede a casos reales propios (sus negocios, sus clientes).
- **Valores**: en positivo, sutil, máximo 1 vez por secuencia. Nunca como argumento de venta.

**Regla de mezcla (aplica a cualquier voz):** los mayores virales de TODOS los referentes analizados fueron de emoción/opinión, no tutoriales. **El tutorial convierte; la personalidad alcanza** — que es exactamente lo que predice la tabla de palancas.

## EL BANCO DE GANCHOS

`references/banco-de-ganchos.md` — **375 ganchos textuales en 15 familias**, cada uno con su palanca, sus elementos de Hormozi, el nivel de conciencia al que sirve y una variante en registro opuesto.

`references/sistema-de-ganchos.md` — el sistema completo: los 5 niveles de Schwartz, el generador combinatorio de Hormozi, la regla de rotación, los mitos desarmados, el protocolo de testeo y la tabla de aplicación por tipo de marca.

**Reglas de uso del banco:**
1. **Saca 10, nunca 1**, y de al menos 3 familias distintas.
2. **La variante no es decoración.** El efecto del gancho se invierte según el registro dominante del feed (Aubin Le Quéré & Matias 2025, 8.977 tests A/B): en un feed vago gana el concreto, en uno concreto gana el vago. **Nunca copies el gancho del que está ganando en tu nicho.**
3. **Rota y espera que mueran.** 50–53% de los creativos mueren antes de 28 días (Motion, 578.750 creativos). Es habituación de la respuesta de orientación, no castigo del algoritmo.
4. **Ubica el nivel de conciencia antes de elegir.** Un gancho de nivel equivocado no falla por malo: falla por desubicado.

**El generador combinatorio de Hormozi** — incluye al menos DOS en cada gancho: Recency · Relevancy · Celebrity · Proximity · Conflict · Unusual · Ongoing.

**Y el apalancamiento que casi nadie usa:** la ecuación de valor es (Resultado × Probabilidad) ÷ (Demora × Esfuerzo). La mayoría escribe sobre el numerador; **el denominador convierte más** — "sin grabar un video más", "en 14 días, no en seis meses".

## LAS 5 FÓRMULAS DE GUION

Son estructuras de **retención**, no de gancho. El gancho sale del banco; la fórmula define qué pasa después. (Cada fórmula nació del análisis de un creador de contenido de IA con formato propio; se generalizó a un molde sin nombres propios.)

### F1 — TUTORIAL DENSO (referente 1 · palanca VENTA · 75-100s)
1. **Hook** (0-4s) — del banco, familia 1, 5, 9 o 13.
2. **Agitación con escena** (4-15s): el dolor en situación vívida y cercana al avatar (LATAM si aplica).
3. **Promesa minimizada**: "y esto se resuelve con [un archivo / dos pasos / una skill]".
4. **Cuerpo**: lista numerada de 3-6 ítems con nombre propio + **números hiperespecíficos** (la especificidad ES la credibilidad) + **auto-diálogo**: "Pero [tu nombre], ¿y si yo no sé nada de código?".
5. **Prueba propia**: "esto lo usamos en [tu negocio / cliente real] y [resultado]".
6. **CTA triple** (ver sistema abajo).

### F2 — KILL-SHOT CON PROMESA DE INGRESO (referente 2 · palanca VENTA · 33-60s)
- Hook de familia 2 o 12: "[Herramienta] acaba de reemplazar a [servicio caro]".
- Cuerpo: pasos ultrarrápidos SIN agitación, demo pura.
- Giro de simplificación: "normalmente serían 4 pasos, pero armé una skill donde es UNO".
- **La movida clave**: promesa de ingreso, no de ahorro — "esto se lo puedes cobrar a un cliente".
- Urgencia real y argumentada, nunca "estás muerto" gritado.

### F3 — OPINIÓN CRUDA / ANTI-HUMO (referente 3 · palanca ALCANCE + VÍNCULO · 20-40s)
- Sin edición pulida: selfie video, energía real, una sola idea.
- Hook de familia 3 u 8. **Se atacan PRÁCTICAS, nunca personas con nombre.** Postura 70/30.
- Cierre corto y seco: una pregunta a la comunidad. Sin CTA elaborado.

### F4 — EXPERIMENTO CON RESULTADO (referente 4 · palanca ALCANCE · 30-60s)
- Hook de familia 7: "¿Qué pasa cuando le pides a [IA] que [tarea sorprendente]? Lo probé y [resultado]".
- Los prompts REALES palabra por palabra en pantalla — se regala el 90% y se gatea el pack.
- Ideal para temas de interés masivo que amplían audiencia más allá del nicho.

### F5 — SERIE (referente 5 · palanca VÍNCULO)
- "[Tema] — Parte 1 de 5. Sígueme para no perderte las otras."
- Cada parte usa F1 o F2 por dentro.
- Se apoya en el **efecto Ovsiankina**: 67% de la gente retoma lo que dejó a medias (el Zeigarnik, en cambio, no se sostiene — dz = 0,15).

## RETENCIÓN — LO QUE PASA DESPUÉS DEL GANCHO

Hormozi: **Hook → Retain → Reward.** El gancho es el 20% del trabajo.

> *"People don't have short attention spans. They have higher standards. There's no such thing as too long, only too boring."*

Tres mecanismos de retención: **listas** (el número dice qué esperar), **pasos** (recompensa explícita), **historias** (quieren saber qué pasa después).

**La brecha de curiosidad necesita una pregunta reconocible, no un tema.** Y hay un bonus medido: el estado de curiosidad **mejora la codificación de todo lo que ocurre mientras dura** (Gruber et al., *Neuron* 2014), incluso de estímulos irrelevantes, con efecto a 24 horas. **Pon la marca DENTRO del loop abierto, no después de cerrarlo.**

## SISTEMA DE CTA Y GATING

Orden fijo del cierre (validado en los 5 referentes):
1. "No olvides seguirme" — **el follow se pide como condición, no como favor**.
2. "Compártelo con alguien que lo necesita."
3. **Comentario personalizado, NO palabra genérica**: "comenta QUÉ VENDES y te mando la guía adaptada". Genera comentarios largos (mejor señal que una keyword) + investigación de mercado gratis.
4. Cada CTA de comentario necesita su automatización en `[tu herramienta]` (opcional; si la marca no tiene una, el CTA es el WhatsApp de la marca) definida ANTES de publicar.

Dato de respaldo: el gating multiplica comentarios 40-100x (caso de referente analizado: 10-30 sin gating → 1.335 con gating).

**Y el dato que respalda por qué el CTA de interacción importa tanto:** la interactividad es el antecedente más fuerte del vínculo con un creador — β = 0,415, contra 0,195 de la autorrevelación y **no significativo** del atractivo físico (Aw & Chuah 2021, N=411). **Responder pesa más del doble que confesar.**

## CAPTION (entregar siempre)

1. Línea 1: CTA de gating ("Sígueme y comenta [X] y te mando [entregable] 👇").
2. Resumen del guion en 2-4 líneas (valor legible sin audio).
3. **3 preguntas tal como la gente las buscaría** — SEO de Instagram y Google, territorio virgen en español.
4. 4-5 hashtags: mezcla nicho ES + EN.
5. Firma emocional consistente (`[tus 1-2 emojis]`, sostenidos en TODOS los captions).

## FÁBRICA DE LEAD MAGNETS (OBLIGATORIO)

**Regla central: ningún guion con CTA de gating se entrega sin su lead magnet GENERADO en el formato prometido.** Prometer un entregable que no existe rompe la confianza — el activo más caro de la marca.

### Selección de formato
- "Guía" / "checklist" → **PDF con marca** (la skill `pdf` si está instalada, o `scripts/generar_pdf_marca.py`). 4-8 páginas máximo.
- "Pack de prompts" → PDF con marca O bloque de texto copiable (ambos si hay duda).
- "Plantilla" → el archivo en el formato real prometido (xlsx, docx, md).
- "Skill" / "herramienta" → archivo .skill o repo con instrucción de instalación.
- Guías que la IA debe poder leer → también versión .md con URL pública.

### Plantilla de marca para PDFs (paleta de Santorini por defecto)
**Usar SIEMPRE `scripts/generar_pdf_marca.py`** (clase `GeneradorPDFMarca`: `portada`, `seccion`, `parrafo`, `vineta`, `caja_dorada` (caja de acento), `bloque_prompt`, `cierre`). Fuentes en `assets/` (Bebas Neue y DM Sans, licencia OFL: ver `assets/OFL.txt`). No reinventar el diseño: la consistencia visual ES la marca.
- Configurable por parámetros: `handle`, `marca` (texto de portada), `autor`, `frase_cierre`, y `colores` (dict para sobreescribir la paleta).
- Paleta por defecto (la de Santorini, `studio/src/marca/marca.json`): fondo ciruela `#1c0b16`, acento rosa `#fe82c5` (y fucsia `#e0338a` de apoyo) solo en palabras clave y separadores. Si la marca tiene otra paleta, pásala en `colores`. Requiere la librería `reportlab` (`pip install reportlab`, no se instala desde el repo); si no está, entrega el contenido en Markdown o genera el PDF con la skill `pdf`.
- Bebas Neue (títulos) + DM Sans (cuerpo).
- Prompts copiables en `bloque_prompt`; tips clave en `caja_dorada` (caja de acento).
- **Verificación obligatoria**: convertir 1-2 páginas a imagen (`pdftoppm -png`) y revisarlas antes de entregar.
- Portada: título grande, subtítulo de beneficio, `[@tu_handle]` y el nombre de `[Tu marca]`.
- Cierre: página de siguiente paso (comunidad/curso + red social principal).

### Estructura estándar (4-8 páginas)
1. Portada · 2. Promesa en 2 líneas · 3. Requisitos · 4. Pasos numerados con prompts completos copiables · 5. Errores comunes (2-3, formato "si te pasa X, haz Y") · 6. CTA final al siguiente paso del funnel.

Nomenclatura: `guia-[tema]-[tu-marca].pdf`.

### Contenido
- Debe cumplir la promesa EXACTA del guion.
- Regalar valor real completo (el 90% se regala) — el negocio está en el siguiente paso.
- Números y pasos verificados.

## ESTRATEGIA DE ENTREGA (definir SIEMPRE junto al lead magnet)

**Opción A — Automatización comentario→DM (default con gating):** trigger exacto → DM inmediato con link + 1 pregunta de calificación → tags de segmentación (etapa / interés / experiencia) → re-engagement 24h si no abrió → dónde vive el archivo. Flujo probado ANTES de publicar.

**Opción B — Descargable en el sitio:** slug, H1 con la promesa, 3 bullets, formulario (nombre + email + 1 campo de segmentación), estética coherente con la marca. Para activos evergreen o captura de email.

**Opción C — Grupo de WhatsApp/comunidad:** el DM entrega link al grupo y el archivo se fija.

Criterio: gating en comentarios → A. Evergreen o email → B. Comunidad → C. Se combinan (A entrega, B captura después).

## REGLAS DE ORO

1. **Un video = una idea.** Si hay dos, son dos videos (o una serie F5).
2. **Números específicos siempre.** Dato no verificable = dato descartado.
3. **Nunca prometer ganancias ni resultados seguros** — en muchos países la publicidad obliga al anunciante (ej. Colombia, Ley 1480 de 2011; revisa la norma de protección al consumidor de tu país). "Se lo puedes cobrar a un cliente", no "vas a ganar". En cosmética, lo mismo: lo que dice la ficha del producto, no «te va a quitar todo».
4. **Nunca afirmar un atributo personal del espectador** — Meta rechaza esos creativos. "El mes se acaba antes que la plata", no "estás quebrado".
5. **Republicar ganadores**: si un guion superó 3x el promedio, regrabarlo con **hook variante** a las 3-4 semanas. Variante, no repetición: el reuso tal cual cae ~38% en mediana.
6. **Pineados = vitrina**: los 3 fijados son siempre los mayores virales vigentes.
7. **Al entregar un lote**: fórmula usada, palanca declarada, duración, palabra de gating y qué automatización de DMs requiere.

## MITOS QUE NO SE REPITEN EN ESTA SKILL

- **"Tienes 3 segundos, lo dice Instagram"** — no existe declaración oficial de Instagram sobre los 3 segundos en ranking orgánico. Es una métrica de Meta Ads que se contaminó al terreno orgánico.
- **"Hormozi dice que tienes 3 segundos"** — nunca fija un umbral de segundos. Su marco es *value per second*.
- **"La atención dura 8 segundos"** — inventado (informe de marketing de Microsoft 2015, fuente inverificable). El dato real: 47 segundos de media en pantalla (Gloria Mark) y 1,5 segundos de atención activa bastan para codificar memoria.
- **"Pattern interrupt"** — vocabulario de PNL. El fenómeno real es la respuesta de orientación (Lang 1990), y **no es lineal**: pasado cierto ritmo se sobrecarga y se pierde el mensaje.
- **"El storytelling vende más que el mensaje directo"** — no demostrado. Meta-análisis 2025 (77 comparaciones, N=24.380): IC 95% incluye el cero. Su ventaja es de distribución, no de conversión.
- **"La regla 80/20 de valor vs. venta"** — sin ningún respaldo revisado por pares.

## FORMATO DE ENTREGA

Por cada guion:
1. Título interno · fórmula (F1-F5) · **palanca declarada** · duración estimada.
2. Guion completo con marcas de tiempo + texto en pantalla sugerido.
3. **Los 3 ganchos alternativos** del banco (de familias distintas) para rotar.
4. Caption completo con SEO.
5. **Lead magnet YA GENERADO** en su formato final.
6. **Spec de entrega implementable** (automatización A, landing B o comunidad C).

En lotes de 5+: tabla resumen, mezcla de voz (ej. 70/30) verificada, palancas balanceadas, y un entregable por promesa distinta.
