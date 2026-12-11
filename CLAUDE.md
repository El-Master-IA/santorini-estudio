# Santorini Estudio

Estudio de video de **Santorini** (santorinitienda.com; Instagram y TikTok @santorini.tienda: tienda colombiana de
cosmética y cuidado personal para mujeres, con las categorías Kits, Íntimo, Corporal y Premium y productos de la marca
aliada Piel de Oro) para Claude Code. Lo construye IA Master Tech y se entrega para que
el equipo de Santorini lo use en su propio Claude. Parte de Master Motion (`UPSTREAM.md`).

- **Dónde corre:** todo en el computador de Santorini donde está instalado (renders, Whisper, mediciones, lotes de
  imágenes). **Nunca** se manda material de Santorini a otros servidores, incluidos los de IA Master Tech.
- **Datos personales:** crudos, podcast, referentes descargados y renders van en `trabajo/` o
  `studio/public/clientes/`, que están fuera de git. No se suben a repos ni a servicios externos sin permiso de Santorini.
- **Marca:** `studio/src/marca/` (tomada de santorinitienda.com; no hay manual entregado, ver `tokens-santorini.json`). No se
  cambia, no se recolorea el logo y no se generan logos con IA. Reglas de edición de Santorini: skill `estilo-santorini`.
- Toda pieza a medida pasa por la skill `master-motion` (brief → guion → voz → estilo → storyboard → animática →
  animación → crítico → entrega). Para algo que cabe en una plantilla: skill `mm-plantillas`.
- **Contenido sensible (cosmética íntima, Colombia):** solo se usan las afirmaciones que trae la ficha del producto; nada de
  «elimina», «cura», «blanquea», «garantizado», «permanente» ni resultados en tiempos que la ficha no diga; los antes y
  después son de clientas reales con autorización y llevan «Los resultados pueden variar»; si el video enseña a usar el
  producto, lleva las precauciones (prueba en zona pequeña, no en mucosas ni piel irritada); nada de desnudez ni de zonas
  íntimas explícitas en imagen (producto, manos, piernas, axilas o ilustración), por las políticas de Meta y TikTok.
  Detalle en la skill `estilo-santorini`.
- Antes de animar, `kb/10-anti-look-ia.md`. Antes de entregar, `node scripts/verify.mjs` en verde.
- Primer paso en un equipo nuevo: `/santorini-doctor` (o `bash scripts/doctor.sh`) y `bash scripts/humo.sh`.
- No se inventan precios, descuentos, cifras, testimonios ni clientas: los confirma Santorini. Piel de Oro es marca aliada: su logo no se usa.
- Remotion exige Company License si el equipo que lo usa supera las 3 personas: Santorini debe confirmarlo (`CREDITOS.md`).
- Contenido antes de animar: `estrategia-contenido` (qué decir), `guiones-ugc-maestro` (guion), `ganchos-y-retencion` (gancho), `video-director` (storyboard de pantalla), `ad-creative` y `content-humanizer` (copy); lista completa en el README.
