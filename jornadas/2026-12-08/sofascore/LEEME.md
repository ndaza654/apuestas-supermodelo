# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| aek-atenas-galatasaray-sk | 10/10 | 0 | 0/0 | probable · árbitro Sandro Schärer | sin Flashscore para contrastar |
| aek-atenas-sub-19-galatasaray-sk-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Joakim Ostling | sin Flashscore para contrastar |
| america-de-cali-atletico-bucaramanga | 10/10 | 6 | 0/0 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| as-roma-sporting-cp | 10/10 | 2 | 0/0 | probable · árbitro Istvan Kovacs | sin Flashscore para contrastar |
| as-roma-sub-19-sporting-cp-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Florian Badstubner | sin Flashscore para contrastar |
| aston-villa-paris-saint-germain | 10/10 | 3 | 0/0 | probable · árbitro Alejandro Hernandez | sin Flashscore para contrastar |
| aston-villa-sub-19-paris-saint-germain-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Ioannis Christodoulou | sin Flashscore para contrastar |
| az-alkmaar-sub-19-rangers-fc-sub-19 | 10/10 | 1 | 0/0 | sin publicar · árbitro Klim Zabroda | sin Flashscore para contrastar |
| fc-barcelona-manchester-city | 10/10 | 6 | 0/0 | probable · árbitro Clement Turpin | sin Flashscore para contrastar |
| fc-barcelona-sub-19-manchester-city-sub-19 | 10/10 | 3 | 0/0 | sin publicar · árbitro Aleko Aptsiauri | sin Flashscore para contrastar |
| fc-bayern-munchen-sk-slavia-praha | 10/10 | 0 | 0/0 | probable · árbitro Goga Kikacheishvili | sin Flashscore para contrastar |
| fc-bayern-munchen-sub-19-sk-slavia-praha-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Loic Thomas | sin Flashscore para contrastar |
| manchester-united-rb-leipzig | 10/10 | 2 | 0/0 | probable · árbitro Davide Massa | sin Flashscore para contrastar |
| manchester-united-sub-19-rb-leipzig-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Arnes Talic | sin Flashscore para contrastar |
| millonarios-fc-deportivo-cali | 10/10 | 6 | 0/0 | probable · árbitro sin anunciar | sin Flashscore para contrastar |
| napoli-sub-19-club-brugge-kv-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Fotios Polychronis | sin Flashscore para contrastar |
| ssc-napoli-club-brugge-kv | 10/10 | 2 | 0/0 | probable · árbitro Felix Zwayer | sin Flashscore para contrastar |
| viking-fk-feyenoord-rotterdam | 10/10 | 0 | 0/0 | probable · árbitro Andrea Colombo | sin Flashscore para contrastar |
| viking-sub-19-feyenoord-rotterdam-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Joao Antonio Ferreira Goncalves | sin Flashscore para contrastar |
| villarreal-cf-fc-sabah | 10/10 | 0 | 0/0 | probable · árbitro Irfan Peljto | sin Flashscore para contrastar |
| villarreal-cf-sub-19-fc-sabah-sub-19 | 10/10 | 0 | 0/0 | sin publicar · árbitro Robin Hensgens | sin Flashscore para contrastar |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
