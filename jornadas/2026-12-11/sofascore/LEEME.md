# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado 2026-12-11T05:06Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| academico-viseu-fc-arouca | 10/10 | 6 | 21/22 | probable · árbitro Carlos Macedo | sin Flashscore para contrastar; 3 partidos sin estadísticas |
| adelaide-united-macarthur-fc | 10/10 | 6 | 35/60 | sin publicar · árbitro sin anunciar | sin Flashscore para contrastar |
| al-ittihad-club-al-ahli-sfc | 10/10 | 6 | 21/22 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| al-kholood-club-al-hilal-sfc | 10/10 | 5 | 22/22 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| al-qadsiah-fc-al-fateh-sc | 10/10 | 6 | 19/20 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| auckland-fc-sydney-fc | 10/10 | 6 | 29/47 | sin publicar · árbitro sin anunciar | sin Flashscore para contrastar |
| auxerre-aj-toulouse-fc | 10/10 | 6 | 20/22 | probable · árbitro Willy Delajod | sin Flashscore para contrastar |
| bolton-wrexham-fc | 10/10 | 3 | 23/23 | probable · árbitro Gavin Ward | sin Flashscore para contrastar |
| corum-belediyespor-amedspor | 10/10 | 6 | 23/25 | probable · árbitro sin anunciar | sin Flashscore para contrastar; 2 partidos sin estadísticas |
| elche-cf-sevilla-fc | 10/10 | 6 | 20/23 | probable · árbitro Jon Ander Gonzalez Esteban | sin Flashscore para contrastar |
| hamburger-sv-fc-schalke-04 | 10/10 | 6 | 21/22 | probable · árbitro Richard Hempel | sin Flashscore para contrastar |
| krc-genk-oud-heverlee-leuven | 10/10 | 6 | 20/22 | probable · árbitro Massimiliano Ledda | sin Flashscore para contrastar |
| perth-glory-melbourne-city | 10/10 | 6 | 29/69 | sin publicar · árbitro sin anunciar | sin Flashscore para contrastar |
| udinese-calcio-frosinone | 10/10 | 6 | 19/23 | probable · árbitro Andrea Calzavara | sin Flashscore para contrastar |
| universitatea-cluj-cfr-cluj | 10/10 | 6 | 29/46 | sin publicar · árbitro Marcel Birsan | sin Flashscore para contrastar |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
