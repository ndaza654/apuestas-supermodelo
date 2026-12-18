# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado 2026-12-18T03:54Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| al-khaleej-fc-diriyah-club | 10/10 | 5 | 20/22 | probable · árbitro sin anunciar | contraste 320/320 iguales, 0 con diferencia > 1 |
| al-taawoun-al-faisaly | 10/10 | 6 | 21/22 | probable · árbitro sin anunciar | contraste 316/316 iguales, 0 con diferencia > 1 |
| amedspor-goztepe-sk | 10/10 | 2 | 22/22 | probable · árbitro sin anunciar | contraste 288/288 iguales, 0 con diferencia > 1; 2 partidos sin estadísticas |
| cfr-cluj-corvinul-1921-hunedoara | 10/10 | 2 | 31/46 | sin publicar · árbitro sin anunciar | contraste 288/300 iguales, 12 con diferencia > 1 |
| farul-constanta-fc-arges-pitesti | 10/10 | 6 | 31/49 | sin publicar · árbitro sin anunciar | contraste 299/304 iguales, 2 con diferencia > 1 |
| fc-bayern-munchen-werder-bremen | 10/10 | 6 | 22/22 | probable · árbitro Timo Gerach | contraste 318/318 iguales, 0 con diferencia > 1 |
| frosinone-ss-lazio | 10/10 | 6 | 23/23 | probable · árbitro Simone Sozza | contraste 320/320 iguales, 0 con diferencia > 1 |
| hellas-verona-us-cremonese | 10/10 | 6 | 20/22 | probable · árbitro Simone Galipo | contraste 316/316 iguales, 0 con diferencia > 1 |
| kasimpasa-sk-fenerbahce-sk | 10/10 | 6 | 21/22 | probable · árbitro sin anunciar | contraste 283/284 iguales, 0 con diferencia > 1; 2 partidos sin estadísticas |
| ogc-niza-toulouse-fc | 10/10 | 6 | 34/40 | sin publicar · árbitro sin anunciar | contraste 313/314 iguales, 1 con diferencia > 1 |
| royal-antwerp-fc-oud-heverlee-leuven | 10/10 | 6 | 21/22 | probable · árbitro sin anunciar | contraste 281/308 iguales, 12 con diferencia > 1 |
| sc-telstar-willem-ii-tilburg | 10/10 | 6 | 21/22 | probable · árbitro sin anunciar | contraste 296/298 iguales, 0 con diferencia > 1 |
| sydney-fc-perth-glory | 10/10 | 6 | 34/54 | sin publicar · árbitro sin anunciar | contraste 266/266 iguales, 0 con diferencia > 1 |
| us-lecce-inter-de-milan | 10/10 | 6 | 21/22 | probable · árbitro Juan Luca Sacchi | contraste 320/320 iguales, 0 con diferencia > 1 |
| wellington-phoenix-auckland-fc | 10/10 | 6 | 28/51 | sin publicar · árbitro sin anunciar | contraste 147/148 iguales, 0 con diferencia > 1 |
| west-bromwich-albion-sheffield-united | 10/10 | 6 | 23/24 | probable · árbitro sin anunciar | contraste 319/320 iguales, 0 con diferencia > 1 |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
