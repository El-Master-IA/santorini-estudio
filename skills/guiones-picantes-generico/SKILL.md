---
name: guiones-picantes-generico
description: Crea guiones de video estilo newsjacking picante para CUALQUIER marca personal o empresa (marca propia, clientes de agencia, nuevos proyectos, marcas de terceros) — toma una noticia o tendencia del sector de esa marca y la convierte en un video con postura polémica calibrada, alta interacción en comentarios y CTAs alineados al negocio. Usa esta skill SIEMPRE que se pidan guiones picantes, polémicos, de debate, de opinión o de noticias para una marca — por ejemplo "hazme un guion picante para [marca/cliente X]", "un video polémico sobre esta noticia", "newsjacking de [tema]" o "algo que genere comentarios". Arranca completando el perfil de marca (portavoz, audiencia, voz, líneas rojas, nivel de picante).
---

# Guiones Picantes Genérico — Newsjacking con espina dorsal para cualquier marca

## En Santorini Estudio

- La marca está en `studio/src/marca/marca.json` y las reglas de tono en la skill `estilo-santorini`. Esta skill no trae identidad propia: el perfil de marca del Paso 0A se llena con lo que Santorini entrega (portavoz, audiencia, voz, líneas rojas). Santorini (santorinitienda.com) es una tienda colombiana de cosmética y cuidado personal para mujeres (Kits, Íntimo, Corporal, Premium y productos de la marca aliada Piel de Oro), con pago contraentrega, envío a toda Colombia, cuotas con ADDI o PSE y asesoría por WhatsApp. Tono cercano, directo y con energía; tuteo colombiano.
- No se inventan precios, promociones, cifras, testimonios ni nombres de clientas: los confirma Santorini. Una noticia se cita con su fuente real; si no se puede verificar, no se usa.
- **Contenido sensible (cosmética íntima, Colombia).** En esta skill el picante se aplica con estas reglas: (a) solo se usan las afirmaciones que trae la ficha del producto; (b) nada de «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; (c) los antes y después son de clientas reales con autorización y llevan «Los resultados pueden variar»; (d) si el video enseña a usar el producto, incluye las precauciones (prueba en zona pequeña, no en mucosas ni en piel irritada); (e) nada de desnudez ni de zonas íntimas explícitas en imagen: producto, manos, piernas, axilas o ilustración, por las políticas de Meta y TikTok; (f) no se inventan precios, descuentos, cifras, testimonios ni clientas.
- El material de Santorini no sale de su computador.
- **Líneas rojas para una marca de cosmética íntima:** nada de promesas médicas (que un producto «trata», «cura» o «corrige» una condición de la piel o de la salud íntima) ni resultados que la ficha no diga; no atacar a personas ni a otras marcas por nombre (tampoco a competidoras, ni a la marca aliada); no usar el cuerpo ni lo íntimo de forma explícita en imagen ni en texto; no burlarse de complejos de la espectadora (vello, manchas, estrías) ni afirmar atributos personales («tienes manchas»). La postura polémica va contra prácticas (aguantar dolor al depilarse como si fuera normal, comprar cosmética sin ficha ni registro, tener que pagar por adelantado sin ver el producto), nunca contra personas.
- Flujo con el repo: noticia o tendencia del cuidado personal y del comercio en línea → guion picante (esta skill) → animar con `master-motion` o `mm-plantillas` → render. Ejemplos de tema: «antes de comprar cosmética por internet, mira que la ficha traiga el registro INVIMA», «por qué depilarte no tiene que doler».
- El ejemplo ficticio de más abajo (`@contadora_sin_filtro`) solo ilustra el formato del perfil; no es una cuenta real.

Sistema para crear guiones de video que se montan en noticias del sector de una marca, toman postura polémica calibrada y generan comentarios masivos (amores Y odios), sin quemar la credibilidad de la marca.

## PASO 0A — PERFIL DE MARCA (obligatorio antes de todo)

Esta skill NO tiene identidad precargada. Antes de escribir, completa el perfil. Extrae del contexto de la conversación o de la memoria lo que ya se sepa; pregunta SOLO lo que falte (máximo 3 preguntas, agrupadas):

| Campo | Qué necesitas saber |
|---|---|
| **Portavoz** | ¿Quién habla a cámara? Nombre, rol, credencial operativa real (la postura nace de aquí) |
| **Audiencia(s)** | 1 o 2 audiencias. Si son 2 (ej: compra y vende), el guion usa hook y CTA de doble puerta |
| **Sector** | Nicho de la marca — define qué noticias sirven y qué prácticas se pueden atacar |
| **Activo de conversión** | ¿A dónde va el CTA final? (agenda, pool, lista, producto, DM, recurso) |
| **Voz** | 3-5 rasgos de tono + palabras prohibidas/obligatorias si existen |
| **Líneas rojas** | Temas que la marca NO puede tocar (competidores directos, temas sensibles del nicho, claims regulados — salud, finanzas, legal) |
| **Nivel de picante** | 1-3 (ver escala abajo). Si el usuario no lo define, usa nivel 2 |

**Escala de picante:**
- **Nivel 1 — Opinión firme**: postura clara sobre una tendencia, sin línea roja moral. Para marcas corporativas o nichos regulados.
- **Nivel 2 — Postura 70/30** (default): postura moralmente cargada contra una práctica del sector + pregunta polarizante.
- **Nivel 3 — Contrarian frontal**: defender lo impopular o atacar una creencia central del nicho. Solo para marcas personales con credencial fuerte y estómago para el debate.

## PASO 0B — Investigar SIEMPRE

1. **Verifica la noticia con búsqueda web**: fechas, cifras, nombres exactos. Dato no verificable = dato descartado.
2. **Busca el dato escondido**: la letra pequeña, el "quién paga", la consecuencia de segundo orden para la audiencia de esta marca.
3. **Valida el ángulo**: ¿la noticia conecta con la audiencia de la marca en máximo 2 saltos lógicos? Si no, propón otra noticia del sector antes de forzarla.
4. **Nichos regulados (salud, finanzas, legal, suplementos)**: verifica además qué claims están prohibidos en publicidad para ese sector y país. El picante nunca puede ser un claim ilegal.

## LA CIENCIA (aplicar, no citar en el guion)

- **Activación alta > valencia**: se comparte lo que ACTIVA (asombro, indignación, ansiedad, diversión). La tristeza desactiva. Cada bloque mantiene activación alta.
- **Contagio moral**: cada palabra moral-emocional ("engañar", "injusto", "proteger") aumenta la difusión ~12-20%. Banco abajo, 1-2 por bloque.
- **La ira genera clics más que la ansiedad**: UN motivo legítimo de indignación por video (una práctica injusta, no una persona).
- **Negatividad medida**: negativas en el hook suben CTR, pero se cierra SIEMPRE en oportunidad.
- **El límite del rage bait**: outrage fabricado = atención sin retención + fuga de confianza + marcas/clientes que huyen. Por eso: **controversia con espina dorsal** — posturas reales, defendibles, argumentadas.

## LA REGLA DE ORO

**Se ataca a prácticas e ideas. NUNCA a personas, marcas ni competidores con nombre.**

✅ Permitido: prácticas del sector ("cobrar por X sin entregar Y es estafar"), categorías sin nombre ("la mayoría de [categoría] hace Z"), mitos del nicho, posturas contrarian argumentadas.
❌ Prohibido: nombres propios como blanco, política partidista/religión/género/nacionalidad como eje del conflicto, datos inventados o exagerados, claims regulados sin sustento, cualquier cosa que el mejor cliente de la marca leería y pensaría "con estos no trabajo".

**Test de fuego**: ¿el portavoz defendería esta postura frente a su cliente/comprador más escéptico? Si no, se reescribe.

## LA POSTURA 70/30

El punto dulce NO es 50/50 (guerra tóxica). Es **70/30**: ~70% de la audiencia asiente con rabia compartida y ~30% salta a debatir. La postura debe ser **moralmente defendible pero incómoda para alguien del nicho**, y debe nacer de la credencial operativa del portavoz ("yo hago/veo X todos los días"), no de opinología.

Fórmula de calibración: "[Cosa del nicho] es una herramienta increíble / una práctica válida, PERO cuando se usa para [abuso concreto], eso no es [eufemismo], es [palabra moral dura]."

## ESTRUCTURA DEL GUION (7 bloques, 75-95 segundos)

### 1. HOOK (0-4s)
Nombra a la(s) audiencia(s) con consecuencia concreta. Con 2 audiencias, hook doble: "Si eres [A], [beneficio inesperado]. Y si eres [B], [amenaza concreta]." Con 1 audiencia: "Si [haces X], [evento] te acaba de cambiar las reglas. Y ni te diste cuenta." Mínimo 1 palabra activadora. Primer frame = la promesa.

### 2. CONTEXTO CON CIFRAS (4-20s)
La noticia en 3-4 frases con datos exactos verificados. Cierra con el dato escondido: "Y ojo: [letra pequeña]". Cifras en texto grande en pantalla.

### 3. GIRO "ESTO SÍ TE AFECTA" (20-36s)
Anticipa la objeción literal del espectador y destrúyela: "Y si estás pensando '[objeción]'... mira más allá." Escala evidencia en beats de 1 segundo. Conecta con lo que la audiencia de ESTA marca valora (plata, tiempo, reputación, salud del negocio).

### 4. CTA #1 SUAVE — PALABRA CLAVE (36-44s)
Tras el pico de "esto me afecta". Como solución, no como venta: "Si [situación de la audiencia] y quieres [resultado]... comenta '[PALABRA]' y te cuento/comparto [recurso]." Palabra clave conectada al tema del video. Con 2 audiencias, doble puerta en una frase. En pantalla: "Comenta [PALABRA] 👇".

### 5. LA POSTURA (44-58s) — el corazón picante
- Credencial: "[yo hago/opero/reviso X], así que te lo digo claro:"
- Opinión 70/30 con matiz (según nivel de picante del perfil)
- Línea roja moral (niveles 2-3): "Eso no es [eufemismo], eso es [palabra moral dura]"
- Pregunta polarizante sí/no a cámara: "¿tú [acción] harías/comprarías/pagarías?"

### 6. LA OPORTUNIDAD (58-76s)
"Ahora conecta los puntos." 2-3 evidencias de que el problema es la ventaja de quien actúa. Cierra con la **frase de poder**: una línea citeable que resuma la tesis en la voz de la marca.

### 7. CTA #2 FUERTE (76-95s)
Hacia el activo de conversión del perfil. Con 2 audiencias, doble puerta explícita (la audiencia que paga va primero): "Si eres [A]: [acción + link]. Y si eres [B]: [acción + link]." Con 1 audiencia, camino único. Cierre aspiracional — NUNCA en negativo.

## INGENIERÍA DE COMENTARIOS (aplicar 3+ por guion)

1. **Pregunta polarizante sí/no** en el bloque 5 (obligatoria).
2. **Palabra clave** en CTA #1 (obligatoria).
3. **Comentario fijado** post-publicación repitiendo la pregunta como encuesta.
4. **El hueco del experto**: dejar UN matiz sin cubrir (jamás un dato falso) para que los conocedores lo completen.
5. **Frase citeable** del bloque 6.
6. **Responder los primeros 20-30 comentarios en la primera hora** con preguntas de vuelta.
7. **Al detractor**: datos + calidez + pregunta de vuelta. Nunca a la defensiva.

## BANCO DE VOCABULARIO MORAL-EMOCIONAL (español LATAM)

1-2 por bloque, sin saturar. Adaptar al registro de la marca:
- **Indignación**: engañar, estafar, descarado, injusto, abusivo, jugar con [la plata/la confianza/la salud] de la gente, letra pequeña
- **Protección**: proteger, blindar, cuidar, respaldar, defender
- **Urgencia moral**: confesar, revelar, destapar, quedar en evidencia, las reglas cambiaron
- **Aspiración**: real, verificable, construir, ganarse, valer más, sistema

Prohibidas: "no vas a creer", "destruido", "humillado", clickbait vacío, y cualquier término de la lista de prohibidas del perfil de marca.

## VOZ (se llena con el perfil)

Aplica los rasgos de voz del perfil de marca en cada bloque. Reglas universales:
- El picante de autoridad serena pega más que el grito: el portavoz no pelea, sentencia.
- La postura siempre se ancla en la credencial operativa del portavoz.
- Si la marca tiene vocabulario obligatorio/prohibido, se respeta letra por letra.

### Plantilla rápida de voz (si el perfil no la trae)

```
Marca: [Tu marca] · [@tu_handle]
Portavoz: [nombre / rol] — credencial operativa: [qué hace todos los días]
Tono (3-5 rasgos): [ej. sereno, directo, irónico sin burla]
Registro: [tuteo/voseo/usted] · regionalismos permitidos: [...]
Palabras obligatorias: [...] · Palabras prohibidas: [...]
```

**Ejemplo ficticio — [@contadora_sin_filtro]** (contadora independiente, nicho pymes): tono sereno y tajante, tuteo, cero tecnicismos sin traducir; obligatorias "flujo de caja", "margen real"; prohibidas "hack", "truco secreto", cualquier promesa de "no pagar impuestos". Nivel de picante 2.

## NOTAS DE PRODUCCIÓN (incluir siempre con el guion)

- Momentos de texto en pantalla (cifras, palabra clave, CTA final).
- Beat visual cada 2-3 segundos.
- Comentario a fijar sugerido.
- SIEMPRE variante B del hook para A/B testing.
- Si supera 95 segundos, ofrecer versión corta (45-50s).

## CHECKLIST FINAL

- [ ] Perfil de marca completo (portavoz, audiencia, activo de conversión, voz, líneas rojas, nivel de picante)
- [ ] Datos verificados con búsqueda web
- [ ] Claims legales verificados si el nicho es regulado
- [ ] Postura 70/30 defendible ante el cliente más escéptico de la marca
- [ ] Ataca prácticas, no personas ni marcas con nombre
- [ ] Hook con consecuencia + palabra activadora
- [ ] 2 CTAs: palabra clave + activo de conversión
- [ ] Pregunta polarizante sí/no
- [ ] Frase de poder citeable
- [ ] Cierre aspiracional
- [ ] Variante B del hook + notas de producción + comentario a fijar
