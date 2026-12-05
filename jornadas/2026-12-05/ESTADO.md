# Estado de la recolección · sábado 2026-12-05 (actualizado 4-dic 22:55 Bogotá)

**Cubierto:** 45 de 45 partidos (franjas 15 / 20 / 10 según hora de Bogotá), solo mercados de partido (goles, resultado, ambos marcan, córners, tarjetas, remates, tiros al arco, faltas, fueras de juego, saques de meta/banda según lo que Betano ofrezca en cada uno). Pedido del usuario del 4-dic 20:29: **sin historial de jugadores** (`jugadores_sofascore/` vacío; ningún mercado de jugador entra al análisis).

**Fuentes y horas:** Betano (cuotas de partido; lectura 1: 4-dic 20:34–20:37; **lectura 2: 4-dic 21:49–22:30**; `cambios_cuotas.json` compara las dos: 823 cuotas distintas en 19 partidos, ninguna línea principal se movió ≥ 15 %) · Sofascore (últimos 10 partidos oficiales de cada equipo con estadísticas, directos hasta 6, tabla y ronda, 4-dic ≈ 21:10) · Flashscore (árbitro anunciado `df_sui` y previa, 4-dic 21:52) · ValueStats (historial de árbitros, 4-dic 21:51–21:55). Solo mercados de partido; los de jugador se quitaron del crudo de la relectura (pedido del usuario).

**Qué se agregó la noche del 4-dic (con el computador conectado):** árbitros, previas de Flashscore, relectura de cuotas, guion de los 45 partidos y limpieza de Descargas.

**Qué falta o es flojo (se declara, no se rellena):**
- **Onces/alineaciones:** sin publicar en ninguno de los 45 (salen ≈ 1 h antes): no hay mercados de jugador ni se sabe de rotación. Hay que releerlos antes de apostar.
- **Árbitro:** anunciado en 33 de 45 (Flashscore). **Historial de tarjetas y penales (ValueStats) en 31**; sin ficha en ValueStats: Barcelona–Celta (Sánchez, sin partidos registrados) y La Serena–Audax (Sepúlveda M. I. R.: ValueStats solo tiene a otro árbitro, C. Galaz Sepúlveda, y no se usó). **Sin anunciar (12):** Anyang, Jeju, Tokushima, Urawa, Nagasaki (Corea/Japón), Goa, Hatta, Chonburi, Al-Fayha, Bucaramanga–Millonarios, Cali–América y Cruz Azul–Toluca.
- **Previas de Flashscore:** previa humana con apuesta recomendada en 14 partidos (`previas_flashscore/`); en los otros 31 la página trae solo «Betting Insights» generado con IA o nada, y no se recolecta. Son criterio de tipsters sin resultados verificados; no son recomendación propia.
- **Sin contraste con otra fuente de estadísticas** (Sofascore es la única).
- **Contexto:** tabla y qué se juega (Sofascore) + previa de Flashscore en 14; sin rotación ni ánimo leídos; 6 partidos «decisivo» (ronda de descenso de la K League: Anyang–Gwangju y Jeju–Bucheon; semifinal Liga MX; semifinal MLS; cuadrangulares de Colombia: Bucaramanga–Millonarios y Cali–América).
- **Guion:** escrito en los 45 (57 predicciones con cuota de Betano ≥ 1,35); 4 partidos sin predicción comprobable (Al-Fayha, Bristol, New England, Tokushima). Es lectura derivada de los datos (`recoleccion/guion_base.py`), no una opinión nueva.
- **Cobertura de estadísticas:** Chonburi (2 partidos sin estadísticas), Goa (2) y Konyaspor (3).
- **Mercados que Betano NO ofrece:** 9 partidos de la madrugada (Kaiserslautern, Chonburi, Anyang, Goa, Hatta, Jeju, Tokushima, Urawa, Nagasaki) solo traen goles y córners; Chile y Colombia traen además tarjetas; Sportivo Ameliano solo goles y córners.
- **Alertas del modelo:** córners con discrepancia con el mercado en 8 partidos (Anyang, Jeju, Western Sydney, Middlesbrough, Celtic, St Mirren, Sparta, Sportivo Ameliano) y saques de banda en 5 (Chelsea–Liverpool, Leeds, Man United, Nottingham, Brentford).
- **Relectura de 1 h antes:** no hecha (es de noche; los partidos son de 00:00 a 22:00 del sábado). Releer cuotas y onces oficiales antes de apostar cada franja; el pipeline compara solo con `cambios_cuotas.py`.
- Criterios de tipsters y reglas de «cumple»: sin resultados verificados; el colchón es informativo.

**Qué se hizo:** `correr_jornada.py` (fichas, ranking, contexto, informe.html, `registro/lineas.csv`), `seleccion_puntos.py`, `analisis_jornada.py`. `sugerencias.csv` no se tocó (se alimenta de lo que se envía).
