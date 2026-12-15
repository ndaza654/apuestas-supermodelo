# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado 2026-12-15T09:10Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| al-ahli-sfc-al-ettifaq | 10/10 | 6 | 21/21 | probable · árbitro sin anunciar | sin Flashscore para contrastar; 1 partidos sin estadísticas |
| al-hazem-sc-al-qadsiah-fc | 10/10 | 6 | 22/22 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| america-de-cali-once-caldas | 10/10 | 6 | 33/47 | sin publicar · árbitro sin anunciar | sin Flashscore para contrastar |
| antequera-fc-villarreal-cf | 10/10 | 0 | 34/47 | sin publicar · árbitro José María Sánchez Martínez | sin Flashscore para contrastar |
| bologna-fc-us-palermo | 10/10 | 6 | 16/22 | probable · árbitro Garofalo Di Torredel Greco | sin Flashscore para contrastar |
| ce-europa-malaga-cf | 10/10 | 0 | 34/51 | sin publicar · árbitro Carlos Muniz Munoz | sin Flashscore para contrastar |
| fc-cartagena-sevilla-fc | 10/10 | 2 | 35/53 | sin publicar · árbitro Isidro Diaz de Mera Escuderos | sin Flashscore para contrastar |
| manchester-city-bradford-city | 10/10 | 2 | 18/19 | probable · árbitro Adam Herczeg | sin Flashscore para contrastar; 1 partidos sin estadísticas |
| real-zaragoza-fc-barcelona | 10/10 | 6 | 20/21 | probable · árbitro Alejandro Quintero Gonzalez | sin Flashscore para contrastar |
| zamora-cf-real-betis-balompie | 10/10 | 0 | 36/47 | sin publicar · árbitro Mateo Busquets Ferrer | sin Flashscore para contrastar |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
