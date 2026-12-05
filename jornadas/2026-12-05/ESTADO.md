# Estado de la recolección · sábado 2026-12-05 (hecho 4-dic 21:30 Bogotá)

**Cubierto:** 45 de 45 partidos (franjas 15 / 20 / 10 según hora de Bogotá), solo mercados de partido (goles, resultado, ambos marcan, córners, tarjetas, remates, tiros al arco, faltas, fueras de juego, saques de meta/banda según lo que Betano ofrezca en cada uno). Pedido del usuario del 4-dic 20:29: **sin historial de jugadores** (`jugadores_sofascore/` vacío; ningún mercado de jugador entra al análisis).

**Fuentes y horas:** Betano (cuotas de partido, una sola lectura 4-dic 20:34–20:37; no se releyó) · Sofascore (últimos 10 partidos oficiales de cada equipo con estadísticas, directos hasta 6, tabla y ronda, leído 4-dic ≈ 21:10).

**Qué falta o es flojo (se declara, no se rellena):**
- **Onces/alineaciones:** sin publicar en ninguno de los 45 (se publican ≈ 1 h antes): no hay mercados de jugador; las bajas se leen solo si Sofascore las trae.
- **Árbitro:** sin anunciar en Sofascore en la mayoría de partidos; **no se leyó ValueStats** (tarjetas/faltas por árbitro) en ninguno. Las líneas de tarjetas se apoyan solo en los equipos.
- **Previas y noticias de Flashscore:** no leídas. **Sin contraste con Flashscore** (Sofascore es la única fuente de estadísticas).
- **Contexto:** solo la tabla y qué se juega (Sofascore); sin rotación, ánimo ni derbis leídos; 6 partidos marcados «decisivo» (ronda de descenso de la K League: Anyang–Gwangju y Jeju–Bucheon; semifinal Liga MX; semifinal MLS; cuadrangulares de Colombia: Bucaramanga–Millonarios y Cali–América). No hay `guion` escrito todavía.
- **Cobertura de estadísticas:** Chonburi (2 partidos sin estadísticas), Goa (2) y Konyaspor (3).
- **Mercados que Betano NO ofrece:** 9 partidos de la madrugada (Kaiserslautern, Chonburi, Anyang, Goa, Hatta, Jeju, Tokushima, Urawa, Nagasaki) solo traen goles y córners; Chile y Colombia traen además tarjetas; Sportivo Ameliano solo goles y córners. No se inventan líneas.
- **Alertas del modelo:** córners con discrepancia con el mercado en 8 partidos (Anyang, Jeju, Western Sydney, Middlesbrough, Celtic, St Mirren, Sparta, Sportivo Ameliano) y saques de banda en 5 (Chelsea–Liverpool, Leeds, Man United, Nottingham, Brentford).
- **Relectura:** el computador del usuario no estaba disponible para una segunda lectura de cuotas; la relectura y los onces oficiales se hacen cuando él esté conectado (CLV pendiente).
- Criterios de tipsters y reglas de «cumple»: sin resultados verificados; el colchón es informativo.

**Qué se hizo:** `correr_jornada.py` (fichas, ranking, contexto, informe.html, `registro/lineas.csv`), `seleccion_puntos.py`, `analisis_jornada.py`. `sugerencias.csv` no se tocó (se alimenta de lo que se envía).
