# ESTADO · jornada 2026-12-30 (recolección en la nube, sin Betano)

Pedido de Esteven 12:04 Bogotá: recolección de datos y análisis BB Boost de Manchester Utd – Sunderland (14:30) y Aston Villa – Liverpool (15:15), Premier League ronda 18.

| Hora Bogotá | Partido | Equipo (L/V con stats de 10) | Directos con stats | Árbitro | Once | Cuotas | Jugadores |
|---|---|---|---|---|---|---|---|
| 14:30 | Manchester Utd - Sunderland | 10 / 10 | 3 (bb usa 2 por antigüedad) | Attwell S. (con historial) | probable 12:13 | goles total/local/visitante, BTTS, córners total/local/visitante, tarjetas, jugador al arco 1+/2+ | 5+5 partidos (General + Shots) |
| 15:15 | Aston Villa - Liverpool | 10 / 10 | 3 | Madley A. (con historial) | probable 12:20 | igual | 5+5 |

Fuentes: flashscore.mobi (últimos 5 + directos + estadísticas), caché de equipos del repo al 22-dic (partidos 6–10), flashscore.com (árbitro, once, bajas, previa, Player stats), ValueStats en caché del repo (árbitros, 11-dic), Oddschecker UK (mejor cuota, sin casa), Flashscore casas EE. UU. (goles O/U, BTTS), 1xBet en flashscore.mobi (1X2).
No leído: Betano (bloquea el navegador en la nube), Sofascore, entradas/faltas por jugador, tiros al arco / remates / faltas / fueras de partido o equipo (Oddschecker no los ofrece), remates totales por jugador, once oficial.
Pipeline: `correr_jornada.py` → fichas, ranking, contexto, 217 líneas en registro/lineas.csv, informe.html. Falta el modelo (scipy no instalado: p_modelo, EV y analisis.json).
BB Boost: `bb/bb_boost_resumen.json` (2 principales + 2 alternativas, `bbboost_offline`, `bb_ficha.py validar` OK). Datos crudos y scripts: recoleccion_nube/ y scripts/.
