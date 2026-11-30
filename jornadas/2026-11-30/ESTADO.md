# Estado de la jornada 30-nov-2026 (recolección etapa 1, 29-nov noche)
- Partidos: 13 de 122 (ver `seleccion.md`). Betano leído una sola vez (29-nov ~21:45 Bogotá): 13/13, sin avisos de escaleras inválidas; ≈ 40–60 jugadores por partido «a fondo».
- Sofascore: 13/13 con 10/10 partidos por equipo y 6 directos; jugadores con ≥ 5 apariciones 29–36 de 43–55 (ver `sofascore/LEEME.md`). Casa Pia: 3 partidos sin estadísticas; Benfica: 1.
- Flashscore: previa, tabla y once probable en los 13 (`paginas/`, `alineaciones_flashscore_txt/`); previas con apuesta en 3 (`previas_flashscore/`); Flashscore no se usó para historial por jugador (Sofascore es la fuente principal).
- Árbitros: Flashscore `df_sui` + ValueStats en 8; sin ValueStats en Besiktas–Galatasaray, Goztepe–Trabzonspor (Turquía), Septemvri–Levski (Bulgaria) y Nea Salamina–Omonia (Chipre) → solo ficha corta de Sofascore; Craiova–Dinamo y Oviedo–Celta B sin árbitro anunciado, Besiktas y Goztepe también sin anunciar en Sofascore.
- Jugadores: Craiova–Dinamo «no apto» en jugadores (datos 47 < 60); Nea Salamina–Omonia 48 < 60 (solo goleador de todos modos).
- No hecho todavía: `guion` en las notas, relectura de cuotas y onces oficiales, ranking de contexto con situación leída. `correr_jornada.py` ya corrió (fichas, contexto, informe.html, analisis.json): son preliminares.
- Límite: Flashscore no trae «faltas recibidas»; «entradas» de Sofascore = totales y ganadas; lo recogido pasa por el chat y se verificó con hash (Betano, árbitros, Sofascore, páginas).
