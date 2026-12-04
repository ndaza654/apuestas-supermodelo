# Estado de la recolección · viernes 4-dic-2026 (leído el 3-dic 22:30–23:40 Bogotá, víspera)

**Selección:** 11 de 17 partidos leídos de los 303 que Betano lista para el 4-dic (`seleccion.md`): Bayern–Paderborn, Toulouse–PSG, Bologna–Roma, Al-Nassr–Al-Qadsiah, Farul–FCSB, Galatasaray–Rizespor, Sporting–Marítimo, Sheffield United–West Ham, Alavés–Espanyol, Al-Ahli–Al-Faisaly y Pardubice–Slavia. Los otros 6 leídos (Neom, Khaleej, Telstar, Pisa, Brugge, Union SG) quedan fuera con sus cuotas en `betano_no_seleccionados/` y sus fichas en `no_seleccionados/`. **Una sola lectura de cuotas de Betano** (3-dic ~22:30 Bogotá); sin onces oficiales (salen ~1 h antes de cada partido).

| Fuente | Qué hay | Qué falta |
|---|---|---|
| Betano | 11 partidos (`betano/`, `raw/bet_*.txt`); líneas de equipo y de jugador | Una sola lectura. Farul–FCSB: jugadores con pocos datos (36 < 60) |
| Sofascore (principal) | Estadística de equipo (últimos 10 + directos), jugadores de los últimos 10 (`jugadores_sofascore/`), onces probables y ausentes (`alineaciones_sofascore/`), tabla (`tablas_sofascore.json`) | Ausentes sin motivo (lesión/sanción por confirmar); Bayern con 8+ ausentes reportados. Flashscore no se usó para equipos |
| Flashscore | Resumen por partido (`flashscore/`) | **No se leyó la previa (PREVIEW), ni la tabla, ni el once de Flashscore, ni noticias de pronósticos** |
| ValueStats (árbitros) | 9 de 11 (`arbitros/`): Dingert (Bayern), Vernice (Toulouse), Marcenaro (Bologna), Ergün (Galatasaray), Godinho (Sporting), Allison (Sheffield), Hernández (Alavés), Fesnic (Farul), Berka (Pardubice); Ergün y Fesnic leídos a mano (`manual`) | **Sin árbitro anunciado: Al-Nassr–Al-Qadsiah y Al-Ahli–Al-Faisaly** (los análisis lo declaran) |
| Historial de jugadores (regla 14-nov) | 11 partidos con 45–52 jugadores cada uno vía Sofascore (≥ 5 apariciones donde las hay) | Farul–FCSB (datos 36): sus mercados de jugador no se recomiendan. «Entradas» de Sofascore ≠ entradas de Betano; sin «faltas recibidas» fiables |
| Contexto | `notas/<clave>.json` con tabla, forma, ausentes y árbitro leídos de Sofascore/ValueStats; `contexto/` armado | **Sin `guion`, sin previa, sin `necesita_ganar`/derbi/rotación** (todos en falso por «no leído»): por eso `ranking.md` marca los 11 como «reserva» (situación sin leer). Hay que escribirlos con la previa y los onces antes de recomendar |

**Límites de esta lectura:** (1) el 3-dic ~23:20 se agotó el límite semanal de WebSearch/WebFetch (vuelve el 8-dic): no hay noticias de bajas, previas ni onces de la web; (2) las banderas de contexto son solo hechos de tabla/ausentes; (3) la regularidad usa 10 partidos por equipo y hasta 6 directos; (4) Brugge/Union (Copa de Bélgica) y Pisa–Sampdoria no traen remates de equipo y quedaron fuera.

**Registro:** `registro/lineas.csv` recibió las líneas de los 11 partidos (`apostada`, `stake` y `resultado` vacíos). `sugerencias.py` NO se corrió (lo que se envíe al usuario se registra al enviarlo).
