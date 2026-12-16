# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado 2026-12-16T03:30Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| al-fateh-sc-al-kholood-club | 10/10 | 4 | 18/20 | probable · árbitro sin anunciar | contraste 320/320 iguales, 0 con diferencia > 1 |
| al-fayha-fc-al-nassr-fc | 10/10 | 6 | 21/21 | probable · árbitro sin anunciar | contraste 320/320 iguales, 0 con diferencia > 1 |
| al-shabab-fc-neom-sc | 10/10 | 2 | 18/21 | probable · árbitro sin anunciar | contraste 282/294 iguales, 7 con diferencia > 1 |
| arosa-sc-atletico-madrid | 10/10 | 0 | 17/21 | probable · árbitro Miguel Sesma Espinosa | contraste 236/274 iguales, 19 con diferencia > 1 |
| as-roma-f-real-madrid-f | 10/10 | 1 | 35/46 | sin publicar · árbitro Ionela Alina Pesu | contraste 312/312 iguales, 0 con diferencia > 1 |
| atletico-bucaramanga-independiente-santa-fe | 10/10 | 6 | 23/23 | probable · árbitro sin anunciar | contraste 204/204 iguales, 0 con diferencia > 1 |
| atromitos-athinon-aek-atenas | 10/10 | 6 | 22/23 | probable · árbitro sin anunciar | contraste 303/320 iguales, 2 con diferencia > 1 |
| cd-castellon-albacete-balompie | 10/10 | 6 | 33/48 | sin publicar · árbitro Rafael Sanchez Lopez | contraste 263/264 iguales, 1 con diferencia > 1 |
| crystal-palace-fc-sunderland | 10/10 | 6 | 17/22 | probable · árbitro Thomas Bramall | contraste 318/318 iguales, 0 con diferencia > 1 |
| fc-bayern-munchen-f-fc-barcelona-f | 10/10 | 6 | 34/46 | sin publicar · árbitro Silvia Gasperotti | contraste 309/312 iguales, 1 con diferencia > 1 |
| girona-fc-deportivo-alaves | 10/10 | 6 | 36/50 | sin publicar · árbitro Javier Alberola Rojas | contraste 288/288 iguales, 0 con diferencia > 1 |
| hb-koge-f-sl-benfica-f | 10/10 | 0 | 35/46 | sin publicar · árbitro Ivana Martinčić | contraste 179/234 iguales, 38 con diferencia > 1; 1 partidos sin estadísticas |
| inter-de-milan-f-arsenal-fc-f | 10/10 | 0 | 34/42 | sin publicar · árbitro Eleni Antoniou | contraste 311/316 iguales, 2 con diferencia > 1 |
| liverpool-fc-afc-bournemouth | 10/10 | 6 | 18/21 | probable · árbitro Paul Tierney | contraste 316/318 iguales, 0 con diferencia > 1 |
| manchester-city-f-fk-austria-vienna-f | 10/10 | 0 | 14/41 | sin publicar · árbitro Kristina Georgieva | contraste 218/220 iguales, 0 con diferencia > 1 |
| olympique-lyonnais-f-bk-hacken-f | 10/10 | 2 | 36/50 | sin publicar · árbitro Rasa Grigone | contraste 269/302 iguales, 18 con diferencia > 1 |
| oud-heverlee-leuven-f-chelsea-lfc-f | 10/10 | 0 | 35/39 | sin publicar · árbitro Jelena Cvetkovic | contraste 243/280 iguales, 23 con diferencia > 1 |
| paris-saint-germain-f-juventus-fc-f | 10/10 | 2 | 35/47 | sin publicar · árbitro Marta Huerta de Aza | contraste 316/316 iguales, 0 con diferencia > 1 |
| paris-saint-germain-mamelodi-sundowns-fc | 10/10 | 0 | 14/23 | probable · árbitro Iván Barton | contraste 230/250 iguales, 12 con diferencia > 1; 2 partidos sin estadísticas |
| psv-eindhoven-vitesse-arnhem | 10/10 | 6 | 37/49 | sin publicar · árbitro Marc Nagtegaal | contraste 314/316 iguales, 0 con diferencia > 1 |
| servette-fc-chenois-f-paris-fc-f | 10/10 | 1 | 17/43 | sin publicar · árbitro Maria Sole Ferrieri Caputi | contraste 206/206 iguales, 0 con diferencia > 1; 2 partidos sin estadísticas |
| ssc-napoli-ac-fiorentina | 10/10 | 6 | 15/22 | probable · árbitro Gianluca Manganiello | contraste 320/320 iguales, 0 con diferencia > 1 |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
