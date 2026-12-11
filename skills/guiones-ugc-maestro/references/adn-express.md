# ADN Express — Plan B cuando no existe ADN de marca ni de producto

Objetivo: en una sola sesión, pasar de cero contexto a un ADN funcional que permita escribir guiones con avatar, ángulos y tono definidos — y dejarlo guardado (en la plataforma de contenido si existe, o como documento) para el futuro.

## Fase 1 — Entrevista mínima viable (una sola ronda de preguntas)

Hacer estas 6 preguntas agrupadas en un solo mensaje. Si el usuario ya respondió alguna en el brief, no repetirla:

1. **Producto y promesa**: ¿Qué es exactamente y qué resultado concreto le da al cliente? (transformación, no características)
2. **Avatar**: ¿Quién compra? Edad, país/ciudad, situación (empleado/emprendedor/mamá/etc.), y la escena específica donde el problema le duele.
3. **Dolor #1**: ¿Cuál es la frustración más urgente que resuelve? ¿Qué ha intentado el avatar que no le funcionó?
4. **Diferenciador**: ¿Por qué este producto y no el de al lado? (prueba, historia, ingrediente, precio, garantía)
5. **Competidores/referentes**: 2-5 marcas o perfiles de Instagram/TikTok que compiten o inspiran (con @ si los tiene).
6. **Tono y límites**: ¿Formal, cercano, humor? ¿Palabras o claims prohibidos? (registro sanitario, promesas médicas, etc.)

Si el usuario responde parcialmente, trabajar con lo disponible y marcar supuestos explícitamente.

## Fase 2 — Investigación real de competidores (scraping en vivo)

Con los @ de la Fase 1 (o encontrados por búsqueda), ejecutar:

### Con un scraper de redes (opcional: requiere un scraper conectado, p.ej. Apify; si no está, pasa a la búsqueda web)
- Actor `apify/instagram-profile-scraper` (o equivalente) sobre cada competidor: bio, followers, últimos posts con likes/comentarios.
- Si hay presupuesto de scraping, actor de posts/reels para extraer los captions de mayor engagement.
- Analizar de cada perfil: (a) formatos que dominan, (b) hooks/frases que repiten, (c) frecuencia de publicación, (d) los 3 posts con más engagement y por qué, (e) qué CTAs usan.

### Con búsqueda web
- Tendencias activas del nicho en TikTok/Reels (formatos y sonidos del momento).
- **Lenguaje del avatar**: reseñas de productos similares (marketplaces, comentarios de posts) — copiar las frases textuales con que la gente describe su dolor. Ese vocabulario alimenta hooks y guiones.
- Ángulos de venta que corren en ads del nicho (TikTok Creative Center / Biblioteca de anuncios de Meta como referencia).

### Regla de análisis
No copiar a los competidores: mapearlos para encontrar el **gap** — el ángulo, formato o segmento del avatar que nadie está atendiendo. Ahí vive el posicionamiento disruptivo.

## Fase 3 — Síntesis: el documento ADN Express

Entregar en este formato antes de escribir cualquier guion:

```
# ADN EXPRESS — [Marca/Producto]
## Avatar
[Nombre ficticio], [edad], [ciudad/país]. Escena del dolor: [momento hiperespecífico].
## Dolores y deseos (jerarquizados)
1. [dolor #1 con frase textual del avatar encontrada en investigación]
2-5. [...]
## Propuesta de valor diferenciada
[Una frase: para quién, qué resultado, por qué creerle]
## Tono de voz
[3 adjetivos + 3 palabras que SÍ usa + 3 que NUNCA usa]
## Mapa competitivo
[Competidor]: [qué hace bien / qué hace mal / hook típico]
## GAP identificado
[El espacio que nadie cubre — base del posicionamiento]
## 5-8 ángulos de contenido
[Ángulo → emoción → formato sugerido]
## Claims prohibidos / restricciones
[...]
```

Pedir aprobación o ajustes del usuario sobre este documento ANTES de escribir guiones.

## Fase 4 — Persistir el ADN

Con el ADN aprobado:
- **Si hay plataforma/MCP de gestión de contenido:**
  1. Si el cliente o el producto no existen en la plataforma, crearlos (confirmar antes).
  2. Usar la función de generación/guardado de ADN de marca y/o de producto que ofrezca la herramienta, alimentada con la síntesis de la Fase 3.
  3. Verificar leyendo el ADN de vuelta que quedó activo.
- **Si no hay plataforma:** entregar el documento ADN Express en Markdown para que el usuario lo guarde junto al proyecto (p.ej. `brand/adn-[producto].md`), y leerlo en el Paso 0 de las próximas sesiones.

A partir de ahí, los guiones se escriben contra el ADN persistido.

## Atajo cuando hay afán
Si el usuario pide guiones "ya" y no hay tiempo para el flujo completo: hacer solo Fase 1 (entrevista) + una búsqueda web rápida de lenguaje del avatar, marcar el ADN como "provisional", entregar los guiones, y dejar como pendiente la Fase 2-4 completa.
