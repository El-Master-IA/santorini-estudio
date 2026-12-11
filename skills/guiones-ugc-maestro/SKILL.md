---
name: guiones-ugc-maestro
description: Sistema maestro de creación de guiones y contenido de video disruptivo, humanizado y de alta conversión (UGC, reels, TikToks, ads), con integración opcional a una plataforma/MCP de gestión de contenido. Usa esta skill SIEMPRE que el usuario pida crear guiones de video, scripts UGC, contenido para clientes o marcas, reels, TikToks, anuncios en video, hooks, ideas de contenido, lotes de guiones para un producto, o subir/actualizar guiones en su tablero de contenido — incluso si solo dice "hazme 5 guiones para [producto]" o "necesito contenido para [cliente]". También aplica para auditar guiones existentes, generar variantes de hooks, o adaptar un guion a otra plataforma.
---

# Guiones UGC Maestro

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono y edición en la skill `estilo-santorini`. Santorini (santorinitienda.com, Instagram y TikTok @santorini.tienda) es una tienda colombiana de cosmética y cuidado personal para mujeres: Kits, Íntimo, Corporal, Premium (equipos Nu Skin ageLOC) y productos de la marca aliada Piel de Oro. Declara pago contraentrega (se paga al recibir), envío a toda Colombia, pago a cuotas con ADDI o PSE, kits con regalo, asesoría por WhatsApp y entrega en 2 a 5 días hábiles. Tono cercano, femenino, directo y de alta energía comercial; español de Colombia, tuteo.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Un dato sin confirmar se escribe `[CONFIRMAR con Santorini]`, nunca se rellena. El monto de envío gratis cambia por temporada: no se cita.
- **Contenido sensible (cosmética íntima, Colombia).** Aplica a todo guion de esta skill: (a) solo se usan las afirmaciones que trae la ficha del producto; (b) nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; (c) los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; (d) si el video enseña a usar el producto, se incluyen las precauciones de la ficha (prueba en zona pequeña, no en mucosas ni en piel irritada); (e) nada de desnudez ni de zonas íntimas explícitas en imagen: se muestra el producto, las manos, piernas, axilas o una ilustración, por las políticas de Meta y TikTok; (f) no se inventan precios, descuentos, cifras, testimonios ni clientas.
- El material de Santorini (fotos, videos, chats, listas de clientas) no sale de su computador. El ADN de marca se construye con lo que Santorini entrega, no con datos de otros clientes. Piel de Oro es marca aliada: su logo no se usa.
- Flujo con el repo: **brief → guion (esta skill) → animar con `master-motion` o `mm-plantillas` → render**. Para elegir qué decir antes de escribir, `estrategia-contenido`; para el gancho, `ganchos-y-retencion`.
- Ejemplos para Santorini: gancho «¿Y si depilarte no tuviera que doler?» (Kit La Segura: depilador Depilya en gel, que según su ficha quita el vello en 60 segundos sin dolor ni tirones, y despigmentante aclarador, que «ayuda a aclarar» con uso constante y de forma progresiva, mínimo 3 meses); reel del Kit La Segura (producto, manos, piernas o axilas, textura del gel, caja del kit); historia «paga al recibir» (el paquete llega, lo abres y pagas); rutina corporal con mantequilla corporal o aceite antiestrías. Siempre con «Los resultados pueden variar según cada piel y la constancia de uso» y sin precios ni promesas médicas.
- Si no hay plataforma o MCP de gestión de contenido (es lo normal en este repo), omite el Paso 6 y entrega en texto. Los scrapers de redes (Apify) son opcionales y de pago: **requieren una cuenta y herramienta conectadas; si no están, usa búsqueda web y los perfiles que Santorini señale**.

Sistema de creación de guiones de video que combina frameworks probados de retención/conversión con humanización anti-IA para LATAM, y que puede integrarse al flujo operativo de una plataforma de gestión de contenido (vía MCP o API) si el usuario tiene una. Si no la tiene, los guiones se entregan en texto con el mismo formato.

## Flujo de trabajo principal

### Paso 0 — Contexto antes de escribir
Nunca escribas un guion sin contexto del producto. En orden de prioridad:
1. **Plataforma/MCP de gestión de contenido (si existe)**: si el usuario tiene una herramienta conectada donde vive el ADN de marca/producto de sus clientes, consulta primero el cliente → el producto → el ADN de marca / ADN de producto. Si existe ADN, el guion DEBE respetar tono, avatar y ángulos definidos ahí. Si no hay plataforma, busca un documento de marca en la conversación o en los archivos del proyecto.
2. **Contexto de conversación**: brief del usuario, links, docs adjuntos.
3. **Si NO existe ADN de marca ni de producto → activar el Plan B (Paso 0.5)**. Nunca inventar el avatar ni el posicionamiento de la nada.
4. **Si falta información puntual** (plataforma, objetivo, duración), pregunta UNA sola vez con opciones concretas. No preguntes lo que ya está en el ADN de marca.

### Paso 0.5 — Plan B: construir el ADN aquí mismo (cuando no existe)
Flujo completo en `references/adn-express.md`. Resumen:
1. **Entrevista mínima viable**: hacer las 6 preguntas clave del cuestionario (producto/promesa, avatar, dolor principal, diferenciador, competidores conocidos, tono deseado). Máximo una ronda de preguntas, agrupadas.
2. **Investigación en tiempo real**: en paralelo o después de la entrevista, hacer scraping/búsqueda real de competidores y referentes:
   - Opcional, si hay un scraper de redes conectado (p.ej. Apify; si no está, usa búsqueda web) para perfiles de competidores: qué formatos usan, qué hooks repiten, frecuencia, qué posts tienen más engagement.
   - Búsqueda web para tendencias del nicho, ángulos de venta activos y lenguaje del avatar (comentarios, reseñas, foros).
3. **Síntesis del ADN Express**: avatar con escena específica, 3-5 dolores/deseos jerarquizados, propuesta de valor diferenciada, tono de voz, 5-8 ángulos de contenido, y gaps que la competencia no está cubriendo.
4. **Persistir**: si hay plataforma de gestión de contenido, proponer guardar el resultado como ADN de marca/producto (confirmar antes de crear). Si no, entregarlo como documento para que el usuario lo guarde.
5. Solo entonces pasar al Paso 1 y escribir guiones sobre ese ADN.

### Paso 0.6 — Modo guion entrante (el usuario trae guiones o estructuras ya listos)
Cuando el usuario pega guiones terminados o semi-terminados, NO reescribirlos de cero. El trabajo es completar y estandarizar:
1. **Respetar el guion original**: estructura, ángulo y voz se mantienen salvo error evidente (ahí se sugiere, no se impone).
2. **Completar hooks**: si trae 1 hook, generar 2 variantes adicionales (total 3, A/B/C) con gatillos cognitivos DIFERENTES al original. Si no trae hook claro, extraer el ángulo y proponer 3.
3. **Pasar el checklist de humanización** (referencia `humanizacion.md`) solo como auditoría ligera: señalar frases robóticas si las hay, sin cambiar el estilo del autor.
4. **Formatear a la estructura estándar**: título del ángulo, formato, duración, timings por bloque, texto en pantalla, notas de producción — el formato de entrega del Paso 5.
5. **Subir a la plataforma** (si existe) siguiendo el flujo del Paso 6, previa confirmación. Si no, entregar en texto.

### Paso 1 — Definir la ecuación del guion
Todo guion se define por 4 variables antes de escribir una palabra:
- **Objetivo**: venta directa (ad), nutrición/autoridad (orgánico), viralidad/alcance, o retención de comunidad.
- **Plataforma**: TikTok, Reels, Shorts, o multi (ver `references/formatos.md` para reglas por plataforma).
- **Formato**: UGC testimonial, problema-solución, GRWM/día-en-la-vida, antes/después, contrarian/opinión, storytime, educativo-lista, POV, reacción. Ver `references/formatos.md`.
- **Emoción dominante**: curiosidad, indignación, aspiración, identificación ("ese soy yo"), sorpresa, o humor.

### Paso 2 — Hook primero, siempre
El hook decide todo en los primeros 1.5–3 segundos. Reglas duras:
- Hook hablado: máximo 10–14 palabras.
- Genera SIEMPRE 3–5 variantes de hook por guion (el cuerpo se mantiene, solo cambia la apertura — así se testea en ads).
- El hook debe apilar mínimo 2 gatillos cognitivos: curiosidad, interrupción de patrón, auto-relevancia ("llamado directo al avatar"), o activación emocional.
- Prohibido: saludos ("hola chicos"), logos, contexto previo, frases de calentamiento.
- Consulta `references/hooks.md` para la librería completa de fórmulas con ejemplos en español LATAM.

### Paso 3 — Estructura del cuerpo
Estructura base: **Hook → Tensión/Problema → Desarrollo con re-enganches → Payoff → CTA**.
- Cada frase debe hacer una de tres cosas: avanzar la historia, entregar valor, o crear tensión. Si no hace ninguna, se corta.
- Re-enganches cada 5–7 segundos: "pero aquí viene lo bueno...", "y esto es lo que nadie te dice...", cambio de plano, pregunta retórica.
- El payoff debe cumplir EXACTAMENTE lo que prometió el hook, con especificidad (el dato exacto de la ficha, la escena concreta; nada de cifras inventadas). Guarda lo mejor para el final.
- Loop de rewatch: la última frase o visual conecta con el primer frame para inducir replay.
- CTA según objetivo: comentario con palabra clave (comentarios x2), "guárdalo" (alcance 7–14 días), link en bio, o compra directa. Un solo CTA por video.

### Paso 4 — Humanización obligatoria
Todo guion pasa por el filtro anti-IA antes de entregarse. Ver `references/humanizacion.md`. Resumen de las reglas innegociables:
- Oralidad LATAM real: contracciones, muletillas estratégicas ("o sea", "mira", regionalismos solo si el ADN de marca los permite), frases incompletas, ritmo hablado.
- Cero lenguaje corporativo o de landing page ("descubre", "potencia", "revoluciona", "sumérgete").
- Imperfección calculada: una auto-corrección, una duda, un dato hiperespecífico ("me llegó un martes a las 9 de la noche").
- Emoción antes que información: el espectador siente primero, entiende después.
- Test de la voz alta: si no suena como algo que una persona real diría a un amigo, se reescribe.

### Paso 5 — Formato de entrega
Entrega cada guion con esta estructura:

```
## GUION [N] — [Título corto del ángulo]
**Formato:** [tipo] | **Duración:** [seg] | **Emoción:** [dominante] | **Objetivo:** [venta/orgánico/viral]

**HOOKS (variantes A/B/C):**
A) [hook 1]
B) [hook 2]
C) [hook 3]

**GUION COMPLETO (con hook A):**
[0-3s] HOOK: "[texto hablado]" | VISUAL: [qué se ve] | TEXTO EN PANTALLA: [overlay ≤7 palabras]
[3-Xs] [bloque]: "[texto]" | VISUAL: [...]
...
[final] CTA: "[texto]" | VISUAL: [...]

**NOTAS DE PRODUCCIÓN:** [tono de voz, ritmo, props, locación sugerida]
```

- Texto en pantalla del primer frame: máximo 7 palabras, alto contraste, funciona sin sonido.
- Si son 3+ guiones para el mismo producto, varía formatos y emociones — nunca 3 testimoniales seguidos.

### Paso 6 — Integración con tu plataforma de contenido (opcional)
Si el usuario tiene una plataforma/MCP de gestión de contenido (tablero de producción UGC, CMS, gestor de proyectos), sigue este flujo:
1. **Inspecciona las herramientas disponibles** antes de usarlas: qué campos acepta la creación de un ítem y cuáles solo se pueden editar después. Muchas plataformas no aceptan el guion en la creación: en ese caso crea el ítem primero (título, cliente, producto, formato, equipo) y sube el guion en una actualización separada.
2. Para listar ítems existentes, usa el filtro más confiable que ofrezca la herramienta (p.ej. por producto) y verifica los resultados.
3. Si un campo obligatorio no admite el valor real (p.ej. pagos en cero para canjes), no inventes: pregunta al usuario cómo registrarlo.
4. Confirma con el usuario ANTES de crear o actualizar ítems (es acción con efectos en producción para clientes reales).
5. Después de subir, reporta: ítems creados/actualizados, identificadores, y qué quedó pendiente.

**Si no hay plataforma conectada:** entrega los guiones en texto con el formato del Paso 5, listos para copiar a la herramienta que use el usuario (doc, Notion, hoja de cálculo).

### Paso 7 — Lotes y calendarios
Para lotes (ej. "10 guiones para [producto] del mes"):
- Distribuye formatos: ~40% problema-solución/testimonial (conversión), ~30% educativo/lista (autoridad), ~20% storytime/POV (conexión), ~10% contrarian/trend (alcance).
- Cada guion ataca un ángulo de dolor o deseo DIFERENTE del avatar.
- Presenta primero un resumen de ángulos para aprobación, luego desarrolla los guiones completos.

## Referencias (leer según necesidad)
- `references/hooks.md` — Librería de fórmulas de hooks con gatillos cognitivos y ejemplos en español.
- `references/formatos.md` — Estructuras por formato (UGC ad, orgánico, GRWM, antes/después) y reglas por plataforma con timings.
- `references/humanizacion.md` — Sistema completo de humanización anti-IA para LATAM, con listas de reemplazo y checklist final.
- `references/adn-express.md` — Plan B completo: cuestionario de entrevista, protocolo de scraping de competidores, síntesis de ADN Express y persistencia.

## Principios que nunca se negocian
1. Un video = una idea. Si no se puede explicar en una frase, está muy complicado para compartirse.
2. La autenticidad le gana a la producción. Guiones que parecen anuncio pulido de TV mueren en el feed.
3. Especificidad es el multiplicador: "emprendedores" es débil, "mujeres que llevan años depilándose con cera y ya no aguantan el dolor" es fuerte.
4. Rotar fórmulas: nunca repetir el mismo tipo de hook en videos consecutivos del mismo perfil.
5. Todo guion promete algo en el hook y lo cumple en el payoff. Clickbait sin entrega destruye la marca.
