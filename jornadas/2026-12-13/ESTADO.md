# ESTADO · jornada 2026-12-13 (domingo) — etapa 1 (selección y recolección), 12-dic 19:10–21:00 Bogotá

## Qué se leyó
| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Cuotas y mercados | Betano (API de la página) | 12-dic ≈ 19:10 | **48 de 48**, 0 errores, 0 avisos. Una sola lectura; ≈ 30 % más líneas de equipo que la prelectura del 11-dic (copia anterior en `betano_previo/` y `raw/previo_1915/`; `cambios_cuotas.json` las compara) |
| Estadísticas de equipo (últimos 10) y de jugadores | Sofascore (`sofascore_extraer.js` + `sofascore_decod.py`) | 12-dic ≈ 19:10–20:40 | **48 de 48**, 10 partidos por equipo, directos hasta 6. **1.147 jugadores** guardados con historial de 10 partidos |
| Alineaciones | Sofascore `/lineups` (probables) y Flashscore «Predicted lineups» | 12-dic 19:12–20:50 | **48 de 48 con once probable**: 45 de Sofascore y 3 de Flashscore (Voluntari–Dinamo, Rapid–UTA, Western Sydney–Wellington). **Ninguno oficial** (salen ≈ 1 h antes de cada partido) |
| Árbitros | Flashscore `df_sui` + Sofascore + ValueStats | 12-dic ≈ 19:30–20:30 | **44 de 48** con árbitro e historial |
| Tablas / qué se juega | Sofascore `standings/total` | 12-dic ≈ 19:55 | 48 de 48 (la del 11-dic quedó en `tablas/sofascore_tablas_11dic.json`) |
| Previas | Flashscore | 12-dic ≈ 19:40 | 19 con PREVIEW humana (las mismas y con la misma apuesta que el 11-dic); Chivas–Cruz Azul y el resto sin previa humana |

## Sin dato o con límite (se dice, no se rellena)
- **Sin árbitro:** FC Voluntari–Dinamo Bucureşti y Rapid București–UTA Arad (no anunciado en Flashscore ni Sofascore); Guadalajara–Cruz Azul (final de Liga MX, no anunciado); Sigma Olomouc–Slovácko (anunciado «Cerny D.» pero sin perfil en ValueStats con ese nombre). Las tarjetas de esos cuatro se leen solo con la ficha y el contexto.
- **Sin once publicado en Sofascore:** Voluntari–Dinamo, Rapid–UTA y Western Sydney–Wellington. Se usó el probable de Flashscore y, como no hay once que filtre, se guardó la plantilla completa de esos tres (el filtro «solo once + dudosos» no se aplicó ahí).
- **Once probable, no oficial:** cambios frente al probable del 11-dic: AEK, Atlético, Atromitos, Palace, Dépor–Athletic, Inter, Slavia–Liberec (ambos lados), Rennes–Monaco, Sunderland–Forest y Bremen–Leverkusen. Un jugador del once oficial que no esté en el historial guardado no tiene líneas recomendables hasta releerlo.
- **Correcciones de datos del 11-dic:** Hoffenheim–Bayern y Parma–Fiorentina estaban emparejados con partidos juveniles de Sofascore (ids 17462200 y 17751845); corregidos a 16434125 y 16285123. Con eso la tabla y las notas de esos dos partidos son de la liga correcta.
- **Una sola lectura de cuotas.** No hay CLV ni relectura todavía.
- Flashscore no trae «faltas recibidas»; «entradas» son las de Flashscore/Sofascore, no idénticas a las que cuenta Betano.
- La situación («qué se juega») sale de la tabla y del once probable; 17 partidos salen «apto» y 31 «reserva: situación sin leer» porque la tabla sola no marca necesidad de ganar. Es el mismo criterio del sábado.

## Archivos
`betano/` · `sofascore/` · `jugadores_sofascore/` · `alineaciones_sofascore/` · `alineaciones/` (3 de Flashscore) · `arbitros/` · `previas_flashscore/` · `tablas/` · `notas/` · `contexto/` · `fichas/` · `ranking.md` · `seleccion.md` · `analisis.json` · `informe.html` · `enfoque.md`.
Las fichas, el ranking y `registro/lineas.csv` se regeneraron con `correr_jornada.py` el 12-dic 20:5x–21:0x; los de la prelectura del 11-dic ya no valen.
