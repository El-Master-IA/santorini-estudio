---
name: ganchos-y-retencion
description: >-
  Sistema transversal de ganchos, retención y contenido que conecta, aplicable a cualquier marca
  personal, empresa o cliente de agencia. Contiene las seis categorías reales de hook cruzadas de 14
  taxonomías, el marco de niveles de conciencia que decide cuál usar, las reglas de calibración con
  evidencia medida, la mecánica de retención según la documentación oficial de cada plataforma, los
  mitos verificados como falsos y un banco de 320 ganchos clasificados. Usa esta skill SIEMPRE que
  haya que escribir un gancho, abrir un video, diagnosticar por qué un creativo no retiene, elegir
  entre alcance y conversión, auditar un guion existente, o cuando alguien pida "hooks", "ganchos",
  "que enganche más", "por qué no retiene" o "hazlo más viral" — para cualquier marca. Es la capa de
  método: las skills de formato (guiones de reels, guiones-picantes-generico, guiones UGC, historias
  de Instagram) la consultan antes de escribir.
---

# Ganchos y retención — el método

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono en la skill `estilo-santorini`. Santorini (santorinitienda.com) es una tienda colombiana de cosmética y cuidado personal para mujeres: Kits, Íntimo, Corporal, Premium y productos de la marca aliada Piel de Oro; paga contraentrega, envía a toda Colombia, ofrece cuotas con ADDI o PSE y asesora por WhatsApp. El registro es **tuteo colombiano, cercano, femenino y directo**. Los ganchos ya vienen en tuteo.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Todo `[corchete]` del banco se reemplaza por un dato real de Santorini o se deja `[CONFIRMAR con Santorini]`. Las cifras y marcas de los ejemplos del banco son ficticias: nunca se copian a una pieza real. El monto de envío gratis cambia por temporada y no se cita.
- **Contenido sensible (cosmética íntima, Colombia).** Ningún gancho se sale de esto: (a) solo se usan las afirmaciones que trae la ficha del producto; (b) nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; (c) los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; (d) cuando el video enseña a usar el producto se incluyen las precauciones (prueba en zona pequeña, no en mucosas ni en piel irritada); (e) nada de desnudez ni de zonas íntimas explícitas en imagen: producto, manos, piernas, axilas o ilustración, por las políticas de Meta y TikTok; (f) no se inventan precios, descuentos, cifras, testimonios ni clientas. El gancho describe la situación (el dolor de depilarse, la desconfianza de comprar en línea), no un defecto de la persona.
- El material de Santorini no sale de su computador.
- Flujo con el repo: **ganchos (esta skill) → guion (`guiones-ugc-maestro`) → animar con `master-motion` o `mm-plantillas` → render**. En el video, el texto del gancho se anima con los presets de tipografía del estudio (`MaskTitle`, `CharCascade`).
- Banco específico de la marca: `references/ganchos-santorini.md` (20 ganchos de arranque para Santorini, sin cifras ni precios). El banco de 320 sigue siendo la referencia por niveles de conciencia.

Sistema construido sobre el cruce de **14 taxonomías de hooks** (Hormozi, Brendan Kane, Dan Koe, Justin Welsh, Cole & Bush, Caples, Ogilvy, Schwartz, MrBeast, Galloway, vidIQ y los referentes en español), la documentación oficial de Instagram, TikTok, YouTube y Meta, y la literatura académica de persuasión narrativa y vínculo parasocial.

**Banco de 320 ganchos listos:** `references/banco-320.md`

---

## REGLA CERO — la decisión que va antes de escribir

**No se elige el gancho. Se elige el nivel de conciencia, y el nivel decide el gancho.** (Eugene Schwartz, 1966. Hormozi construyó su taxonomía de 2025 encima de esto.)

| Nivel | Dónde está la persona | Categoría que sirve | Qué NO usar |
|---|---|---|---|
| **unaware** | No sabe que tiene el problema | Curiosidad · Historia · Contrarian | Oferta, precio, escasez |
| **problem** | Siente el dolor, no conoce la solución | Dolor nombrado · Callout | Detalles de producto |
| **solution** | Sabe que existe un tipo de solución | Promesa con plazo · Especificidad | Curiosidad vaga |
| **product** | Te conoce, duda entre opciones | Prueba · Defecto admitido | Educación básica |
| **most aware** | Ya quiere, falta el empujón | Oferta · Escasez · Plazo | **Curiosidad — tira la impresión** |

**Segunda pregunta, igual de obligatoria: ¿este creativo tiene que ALCANZAR o tiene que CERRAR?**
- **Alcanzar** → curiosidad, contrarian, historia. Acepta CTR alto con CPA feo: es el precio.
- **Cerrar** → callout, dolor nombrado, promesa con plazo, prueba, especificidad. **Nunca curiosidad.**

---

## LAS SEIS CATEGORÍAS (+2)

1. **Brecha de curiosidad** — prometer que falta información. *"El problema de tu tienda no está en la tienda."*
2. **Callout de identidad** — nombrar a quién le hablas. *"Esto es para el que ya vendió, ya cobró y al final del mes no le quedó nada."*
3. **Dolor nombrado** — con hora y lugar. *"Son las once de la noche y todavía estás contestando '¿es contraentrega?' por WhatsApp."*
4. **Promesa con plazo y sin sacrificio** — *"Dame siete días y sales con un producto validado, sin renunciar al trabajo que tienes hoy."*
5. **Contrarian** — *"Nadie compra contraentrega porque confíe en ti. Compra porque no confía."*
6. **Especificidad numérica** — *"El CTR pasó de 0,7% a 2,4%. La foto era la misma."*
7. **Prueba / autoridad** (casi universal) — la que el espectador verifica solo. *"No me creas a mí. Abre la biblioteca de anuncios de Meta."*
8. **Historia / entrada en escena** (casi universal) — *"Eran las once y media de la noche y el cliente me escribió que no le había llegado el pedido. Tenía razón."*

**Toda lista de "100 hooks" es una de estas seis rellenada con sinónimos.** Lo que distingue a un practicante bueno no es cuántas conoce, sino cuál usa con quién.

---

## LAS CUATRO REGLAS DE CALIBRACIÓN

**1. Dolor concreto sí, miedo genérico no.** Caples lo midió con cupones en 1932: *"DO YOU MAKE THESE MISTAKES IN ENGLISH?"* ganó; *"ARE YOU AFRAID OF MAKING MISTAKES?"* perdió. **Si tu dolor no se puede filmar, no es dolor nombrado.**

**2. Curiosidad y contrarian ganan alcance y pierden compradores.** Caples —el único clásico con datos de conversión— puso la curiosidad última. Los modernos la ponen primera porque optimizan retención algorítmica, no venta.

**3. La precisión implausible es el mecanismo, no el número.** $847.300 funciona y "casi ochocientos mil" no. **Si redondeas, pierdes la categoría entera.**

**4. El sacrificio negado es el componente que casi todos omiten** y el que más levanta la conversión. Resultado + plazo + *"sin tener que [X]"*.

---

## EL 79% QUE NO ES EL GANCHO

**El gancho explica el 21% de la variación en conversión en ecommerce** (Meta Platforms + Universidad de Maryland, ~220.000 videos publicitarios; en automóvil es 0,66, en CPG 0,50). Optimizarlo al infinito tiene rendimientos decrecientes rápidos.

Lo que explica el resto:

- **Marca y mensaje en los primeros 5 segundos: 1,7x más intención de compra** (Meta + Toluna). Branding distribuido, no solo al final: 1,8x. **No retrases la marca.**
- **La historia apaga la contraargumentación: ρ = −.20** (meta-análisis de transporte narrativo, 76 artículos). No convence más — desactiva el modo defensa.
- **Narrativo r = .39 vs analítico r = .24** (meta-análisis, N = 54.715).
- Los tres ingredientes del transporte: **trama imaginable (ρ=.29), verosimilitud (ρ=.27), personaje identificable (ρ=.20)**. En la práctica: complicación antes del segundo 12, detalles no redondos, y que el protagonista sea un cliente, no la marca.
- **El defecto va al final y débil** (blemishing, Ein-Gar 2012). Al principio anula el efecto; grave, lo revierte.
- **Mostrar fracasos funciona en cuentas grandes, no en chicas** (Ye & Li 2025: efecto con 813.000 seguidores, nulo con 14.000). La cuenta chica ya se percibe cercana.

---

## LOS TRES DIAGNÓSTICOS

**Test ABT.** Lee el guion en voz alta. Si puedes unir las frases con *"y… y… y…"*, no tienes historia. Falta un **PERO** explícito antes del segundo 12.

**Test de blemishing.** ¿Dónde está el defecto? Antes del positivo → muévelo. Grave → cámbialo. No hay → agrega uno trivial.

**Test de homofilia.** En los primeros 5 segundos, ¿nombraste la situación del espectador o hablaste de ti? Si es lo segundo, perdiste el predictor más fuerte que tenías.

---

## MITOS QUE NO USAMOS (y hay que corregir si alguien los cita)

| Mito | Realidad |
|---|---|
| "Tienes 3 segundos" | Nació como umbral de **facturación** de Facebook, no de atención. TikTok, con sus datos, dice **6 segundos** |
| "La atención dura 8 segundos" | Reporte de Microsoft Canadá 2015 sin fuente verificable. El dato real (Gloria Mark) es 47 segundos y es sobre multitarea, no video |
| "Los loops abiertos funcionan por el efecto Zeigarnik" | Metaanálisis 2025 sobre 59 publicaciones: **ratio 0,99, ninguna ventaja de memoria** |
| "Las historias liberan oxitocina" | El propio laboratorio de Zak excluyó los datos de oxitocina de su estudio de mayor N. **No decir "oxitocina" en una presentación** |
| "El 85% se ve sin sonido" | Digiday 2016, auto-reportado. Hoy: **88% de usuarios de TikTok dicen que el sonido es vital** |
| "Los subtítulos suben las vistas 80%" | El único experimento controlado midió **+7,32%** |
| "El loop perfecto multiplica vistas" | Cero fuentes primarias. YouTube declaró que su conteo de replays **no afecta la promoción** |
| "Tengo la cuenta quemada" | TikTok, textual: ni los seguidores ni el rendimiento previo son factores directos |
| "Videos más largos acumulan watch time" | Los recomendadores tienen *duration bias* y **lo corrigen**. En Reels el pico de alcance está en 30–60s |

---

## QUÉ MIDE CADA PLATAFORMA (según ellas)

- **Instagram** — orden textual del blog oficial para Reels: *compartir → ver completo → like → ir al audio*. Mosseri (ene. 2025): watch time, likes, sends; los sends pesan algo más para audiencia no conectada.
- **TikTok** — terminar un video largo es señal **fuerte**. Guía oficial: gancho en los primeros **6 segundos**, 5–10 palabras por segundo en texto, 3–5 creativos por grupo.
- **YouTube Shorts** — la métrica es *"Viewed vs. Swiped away"*. El umbral en segundos **no está documentado**.
- **Meta** — con Andromeda el sistema elige entre decenas de millones de candidatos. **Volumen y diversidad creativa importan más que antes.**
- **Benchmark honesto:** skip rate real de **60–65%** en 140.000 Reels de empresa. Los benchmarks públicos de hook rate no tienen dataset — construí los tuyos contra tu histórico.

---

## DEFINE LA VOZ DE TU MARCA

El método es el mismo para todos; lo que cambia es la voz. Antes de escribir ganchos para una marca, completa esta ficha (o extráela de la conversación). Si falta, pregunta lo mínimo.

| Campo | Qué definir |
|---|---|
| **Marca / handle** | [Tu marca] · [@tu_handle] |
| **Portavoz** | Quién habla a cámara y cuál es su credencial operativa real |
| **Audiencia(s)** | Una o dos (ej: marcas que contratan + creadoras). Si son dos, separar ganchos por audiencia |
| **Tono** | 3–5 rasgos (ej: sereno, directo, cálido, técnico) |
| **Registro / regionalismos** | Tuteo (Colombia), voseo, muletillas permitidas, palabras del país |
| **Traducción del beneficio** | A qué se traduce todo beneficio (plata, tiempo, clientes, salud del negocio…) |
| **Prohibido** | Tono, palabras o promesas que la marca nunca usa (hype, promesas médicas, retorno asegurado…) |
| **Anclaje de prueba** | Qué casos, capturas o datos propios puede mostrar la marca |

**Ejemplo ficticio 1 — [@tienda_sin_humo] (emprendedor de ecommerce):** autoridad serena, cero hype de gurú. Muletillas locales caben; la euforia gritada no. Todo beneficio se traduce a plata, tiempo o clientes. Anclar siempre que se pueda a un caso propio con captura real.

**Ejemplo ficticio 2 — [@luz_de_ventana_ugc] (creadora UGC + skincare):** creíble, cálida, profesional. Doble audiencia: marcas que contratan y creadoras que quieren vivir de esto. Nunca infantilizar. Cero promesas médicas sobre piel.

**Clientes / marcas sin ficha completa** — usar las plantillas genéricas del banco y rellenar los `[corchetes]` con datos reales del cliente. Nunca inventarlos.

---

## FLUJO DE TRABAJO

1. Voz de la marca definida (ficha de arriba).
2. Nivel de conciencia → categoría.
3. Alcance o conversión → filtra candidatos.
4. Abrir `references/banco-320.md`, filtrar por esas dos columnas.
5. Adaptar el gancho a un hecho real. **Sin hecho, no hay gancho.**
6. Verificar los tres diagnósticos sobre el guion completo.
7. Producir 3–5 ganchos distintos por creativo, no variaciones del mismo.
8. Revisar las advertencias de riesgo: cifras inventadas (normas de protección al consumidor de tu país — p.ej. Ley 1480 en Colombia), atributos personales del espectador (política de Meta), promesas de retorno económico.

## INTEGRACIÓN

- Guiones de reels / fórmulas virales → `reels-formulas-virales` (esta skill le da la capa de selección de gancho).
- Newsjacking / guiones polémicos → `guiones-picantes-generico`.
- Guiones UGC y de clientes → `guiones-ugc-maestro`.
- Historias de Instagram → `historias-instagram`.
- Qué decir antes de escribir (público, ángulo, serie) → `estrategia-contenido`.
- Pauta y umbrales: las cifras de pauta salen de la cuenta de Santorini; si hay una skill de anuncios instalada (por ejemplo `ad-creative`), úsala para especificaciones y validación de copys.
