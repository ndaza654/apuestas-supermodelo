# Recolección de datos · 15-dic-2026 (10 partidos de Favoritos)

Fecha y hora: 15-dic-2026 ≈ 04:50 Bogotá. Cuotas de Betano leídas 04:04–04:05 Bogotá (una sola lectura). Sin análisis ni recomendaciones (pedido del usuario). Límites: ver «Lo que NO se pudo leer».

# Estado de la recolección · martes 15-dic-2026

Pedido de Esteven (15-dic, 04:01 Bogotá): recolección de los 10 partidos de sus Favoritos de Flashscore, completa (cuotas, estadísticas, árbitros, onces, contexto, guion, líneas), **sin análisis ni agentes**. Lectura hecha entre las 04:04 y las 04:45 Bogotá con el Chrome del usuario (solo lectura, ventana propia). **No se colocó ni se preparó ninguna apuesta.** El pipeline (`correr_jornada.py`) corrió tal cual: genera fichas, modelo, `registro/lineas.csv`, ranking, `analisis.json` e `informe.html`, pero **no se escribió ninguna recomendación ni combinada y `registro/sugerencias.csv` no se tocó** (lo de «sugerencias» en `analisis.json` es salida automática, no entrega).

## Qué se leyó

| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Cuotas y mercados (equipo, partido, jugador, 1X2, ambos marcan, DC, HT/FT) | Betano (`/api/` por partido, `betano_extraer.js`) | 04:04–04:05 | 10 de 10; sin avisos de escaleras inválidas |
| Lista de partidos y `mid` | Flashscore, calendario (`f_1_0_-5_en_1`) | 04:08 | 10 de 10 |
| Últimos 10 por equipo con estadísticas, directos, árbitro, estadio | Flashscore (feeds `df_hh/df_st/df_su/df_sui`) | 04:10–04:25 | 20 de 20 equipos con 10/10 partidos con estadísticas |
| Lo mismo + jugadores + once + ausentes | Sofascore (`/api/v1`) | 04:09–04:30 | 10 de 10 (forma 10/10 ambos lados) |
| Historial del árbitro | ValueStats (`/en/referee/...`) | ≈ 04:15 | 6 de 7 árbitros anunciados con historial (ver límites) |
| Previas, onces probables, bajas, páginas de partido | Flashscore (páginas) | 04:25–04:40 | 10 de 10 páginas; 1 previa humana (Man City) |
| Tabla de la liga, forma, ronda de copa | Sofascore (`/event`, `/standings`, `/pregame-form`) | ≈ 04:30 | ligas saudí y Copa Colombia; copas sin tabla |
| ESPN (respaldo) | `site.api.espn.com` Copa del Rey | ≈ 04:42 | partidos existen; **sin rosters ni árbitros** todavía |

Crudo en el PC del usuario: `Documents\Claude-Apuestas\recoleccion\` (`bet_15dic.json`, `sf_15dic.json`, `fs_15dic.json`, `vs_15dic.json`, `sfctx_15dic.json`, `fspag_15dic.json`); transcritos al repo con hash verificado (Betano 99801679, Sofascore 105022597, Flashscore 3227169235, ValueStats 1855742481, contexto 1639225410 en origen).

## Por partido

| Hora | Partido | Competición / ronda | Betano ofrece | Árbitro | Once | Previa | Historial jugadores |
|---|---|---|---|---|---|---|---|
| 09:50 | Al-Hazem – Al-Qadsiah | Saudi Pro League, J16 | equipo + jugador (remates, al arco, entradas, faltas, asist., tarjeta, goleador) | no anunciado | probable Sofascore | IA sin apuesta | sí (22 jug.) |
| 12:00 | Al-Ahli – Al-Ettifaq | Saudi Pro League, J16 | ídem | no anunciado | probable Sofascore | IA sin apuesta | sí (21 jug.) |
| 13:00 | CE Europa – Málaga | Copa del Rey, 1/16 | goles, córners, 1T/2T, 1X2, DC, ambos, HT/FT, hándicaps (sin tarjetas/remates/jugadores) | Muñiz C. | sin publicar | no | no necesita |
| 13:00 | Zamora – Real Betis | Copa del Rey, 1/16 | ídem | Busquets M. | sin publicar | no | no necesita |
| 15:00 | Antequera – Villarreal | Copa del Rey, 1/16 | ídem | Sánchez J.M. | sin publicar | no | no necesita |
| 15:00 | Cartagena – Sevilla | Copa del Rey, 1/16 | ídem | Díaz de Mera I. | sin publicar | no | no necesita |
| 15:00 | Zaragoza – Barcelona | Copa del Rey, 1/16 | + tarjetas de equipo y goleador | Quintero A. | probable Sofascore | no | no necesita (solo goleador) |
| 15:00 | Man City – Bradford | EFL Cup, cuartos | equipo (+faltas, fueras, remates, al arco) + jugador | Herczeg A. | probable Sofascore y Flashscore | **humana**: gana City y ambos marcan | sí (22 jug.) |
| 15:00 | Bologna – Palermo | Coppa Italia, octavos | equipo + jugador | Arena A. (Flashscore) / Garofalo (Sofascore) | probable Sofascore y Flashscore | no | sí (34 jug.) |
| 19:30 | América de Cali – Once Caldas | Copa Colombia, **FINAL (ida)** | goles, córners, tarjetas, goleador, 1X2… | no anunciado | sin publicar | no | no necesita (solo goleador/tarjeta) |

Líneas guardadas en `registro/lineas.csv` (4.865 filas; con «cumple» 7 de 10 en ambos: 268): Hazem–Qadsiah 1.008 (47), Ahli–Ettifaq 978 (36), América–Once 133 (12), Antequera–Villarreal 76 (11), Bologna–Palermo 854 (60), Europa–Málaga 74 (9), Cartagena–Sevilla 76 (8), Man City–Bradford 1.401 (73), Zaragoza–Barça 189 (24), Zamora–Betis 76 (12). Ranking, fichas, contexto por mercado y guion: `ranking.md`, `fichas/`, `contexto/`, `notas/`, `informe.html`.

## Hechos del contexto que cambian la lectura

- **América de Cali – Once Caldas es la IDA de la final de la Copa Colombia** (Flashscore: «Second stage – Final, First leg»; Sofascore: «Final»). 19:30 Bogotá.
- **Copa del Rey: los 4 partidos sin Barcelona solo traen goles, córners, 1T/2T, resultado, DC, ambos marcan y HT/FT** en Betano (nada de tarjetas, remates ni jugadores). Zaragoza–Barça añade tarjetas de equipo y goleador.
- **Bologna–Palermo: dos árbitros distintos** (Flashscore «Arena A.», con ValueStats 75 partidos y 4,86 amarillas por partido; Sofascore «Garofalo Di Torredel Greco», sin página en ValueStats). Releer ≈ 1 h antes.
- **Man City: los onces probables de Sofascore y Flashscore difieren** (Guehi, Anderson, McAidoo y Oliver solo en Flashscore; Nunes, Dias, Allan y Samba solo en Sofascore). Para Bologna–Palermo también. Se guardó el historial de los jugadores de **ambos** onces cuando existe (Bologna 34 jugadores, City 22); Rulli, Vitor Reis, McAidoo, Oliver y Samba no tienen historial en los últimos 10 de City: sin sus líneas de jugador hasta releer el once oficial.
- Rotación: solo se leyó la de Man City (previa de Flashscore: rotación esperada, Foden podría volver). En Betis, Sevilla, Villarreal y Barcelona (juegan Champions entre semana) no se leyó nada de rotación.

## Lo que NO se pudo leer (y por qué)

- **Onces:** Copa del Rey ×4 y América–Once Caldas sin once probable en Flashscore, Sofascore ni ESPN (los publican ≈ 1 h antes); no se inventan. Los 5 que sí trajeron once son probables, no oficiales: releer ≈ 1 h antes y actualizar `onces_oficiales_HHMM.md` si se quiere reevaluar jugadores omitidos (el filtro guarda solo once probable + dudosos).
- **Árbitros:** Hazem–Qadsiah, Ahli–Ettifaq y América–Once sin anunciar en Flashscore ni Sofascore (04:30). Antequera–Villarreal: Sánchez Martínez J.M. figura en ValueStats con **0 partidos** (sin cifras). ValueStats aportó cifras de 6 de 7; Bologna solo con Arena (no con Garofalo). Ver `arbitros/`.
- **Flashscore:** ninguna previa humana salvo Man City (Hazem y Ahli traen una previa generada por IA, no se recolecta como previa; sus hechos —tabla, forma— se usaron como contexto). No hay tabla de copa (los partidos de copa no tienen «STANDINGS»; solo la hay en las ligas saudíes).
- **Opta:** no se consultó (los onces y árbitros aún no están publicados; se prueba ≈ 1 h antes).
- **Ranking de aptos** marca «situación sin leer» en las 6 eliminatorias de copa aunque sí hay notas: el cálculo solo premia «necesita ganar / motivación», que no se marcó en eliminación directa; **no es falta de lectura**.
- **Contexto de motivación**: en las copas no se marcó `necesita_ganar` ni rotación salvo City (no hay hechos leídos). Las notas solo traen lo leído.
- El `guion` salió de `guion_base.py` (derivado de las fichas y el árbitro, no una opinión nueva): 10 guiones; las predicciones con mercado directo tienen cuota ≥ 1,35 (`cuotas_guion.json`).

## Archivos

`betano/` (10), `flashscore/` (10), `sofascore/` (10 + LEEME + contraste), `arbitros/` (7), `alineaciones/` (2, Flashscore), `alineaciones_sofascore/` (5), `jugadores_sofascore/` (10), `previas_flashscore/` (1 + `_lista.json`), `paginas/` (10, texto de cada página de Flashscore), `notas/` (10, con `guion`), `contexto/` (10), `fichas/`, `ranking.md/json`, `analisis.json`, `informe.html`.
