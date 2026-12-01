# Estado de la recolección · martes 1-dic-2026 (leído 00:20–03:30 Bogotá)

**Selección:** 13 partidos + 4 de reserva (`seleccion.md`). Una sola lectura de cuotas de Betano (1-dic ~00:22 Bogotá, 45 partidos con ≥ 170 mercados); sin relectura ni onces oficiales todavía.

| Fuente | Qué hay | Qué falta |
|---|---|---|
| Betano | 45 partidos (`betano/`, `raw/bet_*.txt`); mercados de jugador de estadística solo en Coventry–Ipswich, Inter–Genoa y Bayern–Hertha (Bayern con 2 líneas de remates y 4 de tiros al arco) | América–Millonarios sin líneas de jugador; League One/Two, KNVB, Escocia y Suiza sin tarjetas |
| Sofascore | 43 de 45 con 10/10 partidos por equipo y directos; jugadores (últimos 10) en `jugadores_sofascore/`; onces probables | Ukraine (F)–Inglaterra (F) y Numancia–Athletic: sin evento en Sofascore (sin estadística de equipo) |
| Flashscore | Resumen, tabla (donde hay) y onces probables de 15 partidos (`paginas/`, `raw/lu_*.txt`) | Copas sin tabla; solo Coventry–Ipswich tiene Preview (apuesta: gana Ipswich) |
| ValueStats (árbitros) | 9 de 13: Kitchen, Crezzini, Stegemann, Siebert, Stieler, Osmers, Oostrom, Santiago Pitalua, Roldán | FCSB–Csikszereda, Petrolul–Sepsi, AEK–AEL y Albacete–Las Palmas: árbitro no anunciado |
| Historial de jugadores (regla 14-nov) | Coventry, Inter y Bayern (los que tienen mercado de jugador de estadística) vía Sofascore: 34/50, 35/51 y 34/43 jugadores con ≥ 5 partidos | No es Flashscore; Sofascore trae faltas recibidas, Flashscore no; «entradas» = totales de Sofascore (Betano cuenta totales) |
| Contexto | `notas/<clave>.json` con tabla, `decisivo` (Chipre, cuadrangular) y `guion` en 13 partidos + Ucrania; `contexto/` armado | Rotación y necesidad de ganar no leídas: «situación sin leer» donde no hay hechos |

Límites: API de Sofascore no oficial; lo recogido pasa transcrito por el chat y se verificó con hash (sf 2171790527 y 2898740642, Betano 2518390620, árbitros 1572295906, Flashscore 651467695). Regularidad con la muestra de 10; criterios de tipsters sin resultados verificados.
