# Sofascore — cobertura de la recolección

Fuente: Sofascore `/api/v1` desde una pestaña de www.sofascore.com · generado 2026-12-22T18:16Z · partidos oficiales terminados, últimos 10 de cada equipo.

| partido | forma L/V | directos | jugadores con ≥5 apariciones / guardados | once · árbitro | contraste con Flashscore |
|---|---|---|---|---|---|
| inter-de-milan-ss-lazio | 10/10 | 6 | 20/22 | probable · árbitro Marco Guida | sin Flashscore para contrastar |
| sc-braga-academico-viseu | 10/10 | 1 | 18/22 | probable · árbitro Joao Antonio Ferreira Goncalves | sin Flashscore para contrastar; 2 partidos sin estadísticas |
| sporting-cp-gd-estoril-praia | 10/10 | 6 | 16/22 | probable · árbitro David Rafael Oliveira da Silva | sin Flashscore para contrastar; 3 partidos sin estadísticas |

**Historial por jugador (regla del 4-dic-2026):** solo el once probable/oficial de cada equipo + los dudosos de Sofascore; banca, bajas confirmadas y rotación se omiten (nombres en `sofascore/<clave>.json` → `jugadores_omitidos`). Sin once publicado se guarda todo. `--todos` desactiva el filtro. Si el once oficial trae a alguien omitido, ese jugador queda sin historial: no se recomiendan sus líneas hasta releerlo.

**Límites que se declaran:** API no oficial de Sofascore (puede cambiar o bloquear); el marcador y los datos de jugadores de Betano se liquidan con Opta, que no es esta fuente;
el árbitro viene de Sofascore (ficha corta: partidos, amarillas, rojas): las faltas por partido del árbitro siguen en ValueStats; «entradas» = entradas totales y ganadas de Sofascore (Betano cuenta totales);
las tarjetas por jugador salen de los incidentes del partido; una fila de jugador solo existe si jugó minutos. Diferencias > 1 con Flashscore se listan en `contraste.json`.
