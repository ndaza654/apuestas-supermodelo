# ESTADO · jornada 2026-12-29 (recolección en la nube, sin Betano)

Pedido de Esteven 11:58 Bogotá: recolección completa de sus 6 partidos (Hull–Leeds, Tottenham–Brighton, Birmingham–Cardiff, Everton–Man City, Southampton–West Ham, Benfica–Sporting) + toda la Championship del día; Premier y Portugal con jugadores; cuotas de otra casa; mejores líneas por partido.

| Hora Bogotá | Partido | Equipo (L/V con stats de 10) | Árbitro | Once | Cuotas | Jugadores |
|---|---|---|---|---|---|---|
| 13:00 | Wrexham - Blackburn | 10 / 5 | Ricardo R. (con historial) | oficial | córners, tarjetas | — |
| 14:30 | Hull - Leeds | 10 / 10 | Bramall T. (con historial) | oficial 13:31 | córners, tarjetas, goles, BTTS, jugador al arco | 5+5 partidos |
| 14:30 | Tottenham - Brighton | 10 / 10 | Gillett J. (con historial) | oficial 13:31 | córners, tarjetas, goles, BTTS, jugador al arco | 5+5 |
| 14:45 | 9 de Championship (Bristol–Stoke, Burnley–Lincoln, Derby–Sheff Utd, Boro–Bolton, Millwall–Portsmouth, Norwich–Charlton, Swansea–QPR, Watford–Wolves, WBA–Preston) | 10/10 (Charlton 5) | 8 con historial (Bell J. sin) | probable | córners, tarjetas; goles en 6 de 9 | — |
| 15:00 | Birmingham - Cardiff | 10 / 5 | Reeves T. (sin historial) | probable | córners, tarjetas | — |
| 15:15 | Everton - Man City | 10 / 10 | Kavanagh C. (con historial) | probable | córners, tarjetas, goles, jugador al arco | 5+5 |
| 15:15 | Southampton - West Ham | 10 / 10 | Donohue M. (con historial) | probable | córners, tarjetas | — |
| 15:45 | Benfica - Sporting CP | 10 / 10 | Verissimo F. (sin historial) | probable | córners, jugador al arco | 4+4 (falta CrJfxEh4) |

Fuentes: flashscore.mobi (últimos 5 + directos + estadísticas), caché de equipos del repo al 22-dic (partidos 6–10), flashscore.com (árbitro, once, bajas, Player stats: General + Shots), ValueStats en caché del repo (árbitros), Oddschecker UK (córners con todas las casas; tarjetas solo línea principal sin casa; tiros al arco por jugador sin casa), Flashscore casas EE. UU. (goles O/U y BTTS).
No leído: Betano (bloquea el navegador en la nube; Chrome del PC no conectó), Sofascore, entradas/faltas por jugador, tiros al arco de partido y equipo (Oddschecker no los ofrece), cuotas de goles de Wrexham, Birmingham, Southampton, Benfica, Swansea, Watford y West Brom.
Líneas: 410 filas nuevas en registro/lineas.csv (equipo con cuota + jugador al arco con cuota), p = aciertos combinados de los últimos 10 (jugador: últimos 4–5). Sugerencias enviadas: sugerencias.json (23). Datos crudos y scripts: recoleccion_nube/ y scripts/.

## Rearmado 14:30–14:55 Bogotá con el pipeline del repo (pedido del usuario 14:08)
- Cuotas de otra casa pasadas a `betano/<clave>.json` (formato de betano.py, `meta.fuente` = Oddschecker + Flashscore EE. UU. + 1xBet 1X2; NO es Betano): goles total/local/visitante, córners total/local/visitante, tarjetas total, ambos marcan y 1X2. Oddschecker no ofrece tiros al arco, remates, faltas ni fueras de juego; Benfica–Sporting sin tarjetas ni córners por equipo; Wrexham–Blackburn solo córners y tarjetas.
- `flashscore/<clave>.json`: últimos 10 por equipo (Cardiff, Blackburn y Charlton: 5) y directos con estadísticas: 5 por partido como máximo (flashscore.mobi muestra 5, no 6), menos los de hace más de 5 años que armar_entrada descarta.
- `correr_jornada.py`: 16 entradas, fichas, ranking, contexto, 1014 líneas en registro/lineas.csv con regularidad X de 10, directos y cumple; informe.html.
- Falta: modelo (p_modelo, EV, análisis y sugerencias del pipeline) porque scipy no está instalado en la nube; tarjetas de Oddschecker cuentan tarjetas (no puntos de Betano) y la serie de Flashscore cuenta amarillas; líneas de jugador (sin cuotas en formato Betano: quedan en recoleccion_nube/jugadores_resumen.json).
