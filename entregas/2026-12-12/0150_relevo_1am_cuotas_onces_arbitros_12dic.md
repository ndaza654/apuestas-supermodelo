# Relevo de la 1 a.m. · sábado 12-dic-2026: cuotas, onces y árbitros (47 partidos)

**Fecha y hora:** 12-dic-2026 01:50 (Bogotá).
**Cuotas:** Betano, leídas 12-dic 01:03 (Central Coast–Brisbane: 11-dic 18:24). Precio real de los mini BB: `mc-leg` 01:29.
**Límites:** casi todo son onces probables (1 oficial); 2 partidos sin árbitro anunciado; tablas de posiciones del 11-dic; no es recomendación de apuesta, el usuario decide.

## Qué se releyó
| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Cuotas y mercados | Betano (API de la página) | 12-dic 01:03 | 46 de 47, 0 errores, 0 avisos. Central Coast–Brisbane no se releyó (empezó 01:00): conserva la lectura del 11-dic 18:24 |
| Alineaciones | Sofascore `/lineups`; Flashscore «Predicted lineups» | 01:02 y 01:20 | **47 de 47 con once**: 1 oficial (Central Coast), 44 probables de Sofascore, 2 probables de Flashscore (Melbourne Victory–Newcastle, Csíkszereda–Farul). Detalle: `onces_lectura_0102.md` |
| Árbitros | Flashscore `df_sui` + Sofascore + ValueStats | 01:05–01:15 | **45 de 47** con árbitro e historial (ayer 33). Palmeiras–Sundowns solo lo da Sofascore |
| Previas | Flashscore | 01:15 | Las 29 sin previa guardada siguen sin previa humana (solo texto de IA o nada); quedan las 18 del 11-dic |
| Noticias con pronósticos | Flashscore UK | 01:20 | 1: Premier J15 (F. Monkhouse) → `noticias/premier-j15-monkhouse.json`: Liverpool–Leeds X2 y City–Chelsea ambos marcan Sí. Sin verificar, no es recomendación |
| Precio real de los mini BB | Betano `mc-leg` | 01:29 | 7 de 8 combos registrados (Central Coast ya había empezado) |

## Cuotas que más se movieron (11-dic ≈18:25 → 12-dic 01:03)
- **Rosario Central–River:** Central 4,15 → **2,85**, River 2,00 → **2,62**; se movió igual en doble oportunidad, empate no válido y tiempos. No se encontró la causa. Es la **final del Clausura en sede neutral** (La Plata): la ficha y el modelo tratan a Central como local.
- New England–Charlotte, remates Menos 25,5: 2,25 → 2,67. Heerenveen–Go Ahead, remates Go Ahead Más 15,5: 3,80 → 4,80. Málaga–Barcelona, fueras de juego Barça Más 2,5: 2,37 → 3,05. Todas las demás en `cambios_cuotas.json` y en el dashboard.

## Mini BB registrados: precio real releído (01:29)
Melbourne 2,65 → 2,57 · Erzurum 2,75 → 2,80 · Csíkszereda 2,90 → 2,92 · Preston 2,45 → 2,47 · QPR 2,37 → 2,37 · Stoke 2,47 → 2,47 · Neom 2,75 → 2,77. El precio registrado no se cambió (es el que se envió); la relectura va en el campo `releido`. Se corrigió la fecha de lectura original, que decía 12-dic 19:45 y era **11-dic** 19:45.

## Cambios que conviene saber
- Al-Nassr–Al-Shabab: ahora **11:00** (antes 12:30).
- Manchester City–Chelsea: Chelsea sin João Pedro ni Jorrel Hato. Liverpool–Leeds: Nmecha en duda. Lens: entra Baidoo, fuera Chávez. Rosario: el probable de Sofascore pone a Campaz, pero Infobae (11-dic) lo da en duda.
- Guion de US Lecce–Sassuolo: se quitó «tarjetas menos de 4,5» (la cuota bajó a 1,34, por debajo de 1,35).

## Lo que falta y por qué
- **Árbitro sin anunciar (2):** Neom–Al-Taawoun y Al-Nassr–Al-Shabab. Se probó Flashscore `df_sui` (sin árbitro), Sofascore `/event` (sin árbitro) y búsqueda web en árabe (nada).
- **Onces oficiales:** solo Central Coast. Releer ≈ 1 h antes de cada partido.
- **Jugadores sin historial:** Alexander Meyer (Dortmund) y Dhari Sayyar Al-Anazi (Al-Shabab) no jugaron en los últimos 10: no se recomiendan sus líneas. Samson Baidoo se agregó.
- Betano recortó plantillas en algunos partidos (30–68 líneas de jugador por partido; Palmeiras pasó de 83 a 51). Sin escaleras rotas.
- Árbitros con muestra corta: Alpaslan Sen (6 partidos), Kelly S. (12). ValueStats no da faltas sin cuenta.
- No se releyeron las tablas de posiciones (son las del 11-dic ≈18:30). Sin contraste de estadísticas de equipo Sofascore–Flashscore.

## Pipeline
`correr_jornada.py` el 12-dic ≈ 01:10–01:30 (más una regeneración de guiones e informe ≈ 01:36): 47 entradas, 47 fichas, 47 modelos, 43.769 líneas en `registro/lineas.csv` (reemplazan las de ayer, que no tenían apuestas ni resultados), 55 predicciones de guion todas ≥ 1,35, `cambios_cuotas.json`, `informe.html`. `registro/sugerencias.csv` no se tocó.

## Fuentes externas leídas
- Betano.co, Sofascore, Flashscore, ValueStats (páginas y sus datos).
- [Infobae: cómo llegan River y Central a la final](https://www.infobae.com/deportes/2026/12/11/regresos-importantes-y-figuras-en-duda-asi-llegan-river-plate-y-rosario-central-para-la-final-del-clausura/)
- [0223: cuotas de la final el 10-dic](http://www.0223.com.ar/nota/2026-12-10-16-1-0-river-plate-vs-rosario-central-quien-ganara-la-final-del-clausura)
- [Flashscore UK: pronósticos Premier jornada 15](https://www.flashscore.co.uk/news/football-premier-league-premier-league-gameweek-15-predictions-best-bets-and-odds/vV1puP4k/)

---

# Onces · lectura del sábado 12-dic-2026 01:02–01:20 (Bogotá)

Fuentes: Sofascore `/event/<id>/lineups` (01:02) para 45 partidos; Flashscore «Predicted lineups» (01:20) para los 2 en que Sofascore no publica once (Melbourne Victory–Newcastle Jets y Csíkszereda–Farul).

Cobertura: **47 de 47 con once** (1 oficial, 46 probables). Los «cambios» son contra lo guardado el 11-dic. **Ningún once probable es definitivo: releer el oficial ≈ 1 h antes.**

| Hora | Partido | Fuente | Once | Leído | Cambios frente a lo guardado | Qué cambia en el guion |
|---|---|---|---|---|---|---|
| 01:00 | Central Coast Mariners - Brisbane Roar FC | Sofascore | **OFICIAL** | 01:02 | Pasa de sin once a once OFICIAL (antes no había probable) | El partido ya había empezado al releer cuotas; no se cambió el guion. |
| 03:40 | Melbourne Victory - Newcastle Jets | Flashscore | probable | 01:20 | Pasa de sin once a once probable de Flashscore (Sofascore no lo publica) | Se conoce el once y las bajas; sin cambio en las predicciones del guion. |
| 05:30 | Erzurum Buyuksehir Belediyesi Spor - Kasimpasa SK | Sofascore | probable | 01:02 | sin cambios | — |
| 07:30 | FK Csikszereda Miercurea Ciuc - Farul Constanta | Flashscore | probable | 01:20 | Pasa de sin once a once probable de Flashscore (Sofascore no lo publica) | Se conoce el once y las bajas; sin cambio en las predicciones del guion. |
| 07:30 | Preston - Middlesbrough FC | Sofascore | probable | 01:02 | sin cambios | — |
| 07:30 | Queens Park Rangers - Watford | Sofascore | probable | 01:02 | sin cambios | — |
| 07:30 | Stoke City - West Bromwich Albion | Sofascore | probable | 01:02 | sin cambios | — |
| 07:40 | Neom SC - Al Taawoun | Sofascore | probable | 01:02 | sin cambios | — |
| 09:00 | Cagliari Calcio - Venezia FC | Sofascore | probable | 01:02 | sin cambios | — |
| 09:00 | SK Artis Brno - FC Banik Ostrava | Sofascore | probable | 01:02 | sin cambios | — |
| 09:30 | 1. FC Köln - RB Leipzig | Sofascore | probable | 01:02 | sin cambios | — |
| 09:30 | Borussia Dortmund - FC Augsburg | Sofascore | probable | 01:02 | sin cambios | — |
| 09:30 | VfB Stuttgart - 1. FC Union Berlin | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Fulham - Brentford FC | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Ipswich Town - Newcastle United | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Kalamata - Panaitolikos | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Kilmarnock FC - Dundee FC | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Liverpool FC - Leeds United | Sofascore | probable | 01:02 | Leeds: L. Nmecha aparece en duda (sigue en el once probable) | Sin cambio en el guion; las líneas de Nmecha quedan a la espera del once oficial. |
| 10:00 | Portsmouth FC - Birmingham | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | West Ham United - Bristol City | Sofascore | probable | 01:02 | sin cambios | — |
| 10:00 | Wolverhampton Wanderers - Millwall FC | Sofascore | probable | 01:02 | sin cambios | — |
| 10:15 | Villarreal CF - Rayo Vallecano | Sofascore | probable | 01:02 | sin cambios | — |
| 10:30 | FC Utrecht - Fortuna Sittard | Sofascore | probable | 01:02 | sin cambios | — |
| 10:30 | Iraklis - Aris Thessaloniki | Sofascore | probable | 01:02 | sin cambios | — |
| 11:00 | Al-Nassr FC - Al-Shabab FC | Sofascore | probable | 01:02 | sin cambios | — |
| 11:00 | Eyüpspor - Galatasaray SK | Sofascore | probable | 01:02 | sin cambios | — |
| 11:15 | Paris Saint-Germain - Paris FC | Sofascore | probable | 01:02 | sin cambios | — |
| 11:30 | Levadiakos - Asteras Tripolis | Sofascore | probable | 01:02 | sin cambios | — |
| 12:00 | FC Hradec Kralove - FC Zbrojovka Brno | Sofascore | probable | 01:02 | sin cambios | — |
| 12:00 | Palmeiras SP - Mamelodi Sundowns FC | Sofascore | probable | 01:02 | sin cambios | — |
| 12:00 | US Lecce - US Sassuolo Calcio | Sofascore | probable | 01:02 | sin cambios | — |
| 12:15 | Raal La Louviere - Royal Antwerp FC | Sofascore | probable | 01:02 | sin cambios | — |
| 12:30 | Borussia Monchengladbach - Eintracht Frankfurt | Sofascore | probable | 01:02 | sin cambios | — |
| 12:30 | Manchester City - Chelsea FC | Sofascore | probable | 01:02 | Chelsea: bajas nuevas Jorrel Hato y João Pedro (ninguno cambia el once probable guardado) | Chelsea sin un delantero (João Pedro): pesa en contra de sus remates y goles; no se recomienda ninguna línea suya de jugador. El guion no cambia. |
| 12:30 | Málaga CF - FC Barcelona | Sofascore | probable | 01:02 | sin cambios | — |
| 12:45 | SC Heerenveen - Go Ahead Eagles | Sofascore | probable | 01:02 | sin cambios | — |
| 14:45 | Como 1907 - Bologna FC | Sofascore | probable | 01:02 | sin cambios | — |
| 14:45 | KV RS Waasland Beveren - Cercle Brugge KSV | Sofascore | probable | 01:02 | sin cambios | — |
| 14:45 | Le Havre AC - Le Mans UC 72 | Sofascore | probable | 01:02 | sin cambios | — |
| 14:45 | OGC Niza - RC Lens | Sofascore | probable | 01:02 | Lens: entra Samson Baidoo, sale Jhoanner Chávez (ahora baja) | Cambio en la defensa o banda de Lens; sin cambio en el guion. Se leyó el historial de Baidoo. |
| 14:45 | SV Zulte Waregem - Standard Liège | Sofascore | probable | 01:02 | sin cambios | — |
| 14:45 | Stade Brestois 29 - ES Troyes AC | Sofascore | probable | 01:02 | sin cambios | — |
| 15:00 | PEC Zwolle - Excelsior Rotterdam | Sofascore | probable | 01:02 | sin cambios | — |
| 15:00 | Real Betis Balompié - Racing Santander | Sofascore | probable | 01:02 | sin cambios | — |
| 17:00 | CA Rosario Central - River Plate | Sofascore | probable | 01:02 | Rosario: entra Jaminton Campaz, sale Julián Fernández | Once de Rosario un poco más ofensivo (Campaz); el guion no cambia. |
| 18:30 | New England Revolution - Charlotte FC | Sofascore | probable | 01:02 | sin cambios | — |
| 21:00 | Vancouver Whitecaps FC - St. Louis City SC | Sofascore | probable | 01:02 | sin cambios | — |

## Jugadores del once sin historial

- Borussia Dortmund: Alexander Meyer (portero) no jugó en los últimos 10 partidos → sus líneas no se recomiendan.
- Al-Shabab: Dhari Sayyar Al-Anazi no jugó en los últimos 10 → sus líneas no se recomiendan.
- Lens: Samson Baidoo entró al once; se leyó su historial (9 partidos).
