# Fuentes por liga: dónde están las estadísticas (probado 8-dic-2026; regla fija del usuario)

El usuario ya había dejado como ley que hay un **stack de fuentes con respaldo** y que «no hay estadísticas» no es una respuesta: el 8-dic se declararon «sin estadísticas» los partidos de Grecia y la Youth League, y Flashscore SÍ las trae. Esta ficha dice, por competición, qué fuente da qué. Se amplía cada vez que se prueba una liga nueva (con fecha y qué se probó).

## Orden obligatorio antes de decir «sin datos» (nada se declara sin pasar por todos)
1. **Sofascore** `/api/v1` (misma web): `event/<id>/statistics`, `/lineups`, `/incidents`, `team/<id>/events/last/0`.
2. **Flashscore feeds** (`https://global.flashscore.ninja/2/x/feed/…`, cabecera `x-fsign: SW9D1eZo`, desde una pestaña de flashscore.com): `f_1_<offset>_-5_en_1` (calendario del día, offset 0 = hoy, −7…0 funcionan), `df_st_1_<mid>` (estadísticas de equipo, total y por tiempo), `df_su_1_<mid>` (incidentes con minuto), `df_sui_1_<mid>` (árbitro). Equipos pasados: búsqueda `https://s.livesport.services/api/v2/search/?q=<nombre>&l=1&s=1&f=1%3B1&pid=2&sid=1` → id de equipo → `/team/<slug>/<id>/results/` (DOM `.event__match`).
3. **Flashscore tabla de jugadores** (`pjTop()`, `flashscore_jugadores_toplevel.js`) → si no hay tabla: **alineación en el DOM de Flashscore** (`STARTING LINEUPS` / `SUBSTITUTES`: los 11 primeros nombres son del local, los 11 siguientes del visitante) + incidentes `df_su` (goles, tarjetas, cambios con minuto) → se califican los mercados de jugador que no necesitan estadística fina (anota, tarjeta, anota o asiste cuando el incidente trae el asistente). Script: `recoleccion/calificar_jugadores_lineup_incidentes.py`.
4. **ESPN** (`site.api.espn.com/apis/site/v2/sports/soccer/<liga>/…`) y **Opta** (Betting Showcase; es la fuente con la que Betano liquida jugadores).
5. **ValueStats** solo para **árbitros** (`/en/referee/<id-slug>`).
Solo si las cinco fallan se dice «sin datos», y se escribe en `ESTADO.md` qué se probó y qué respondió cada fuente.

## Cobertura medida (qué trae cada fuente, por competición)
| Competición | Sofascore | Flashscore equipo (`df_st`) | Flashscore jugadores | Notas |
|---|---|---|---|---|
| Copa de Grecia | partidos y marcador; estadísticas parciales | **completas (34–35 filas)** | tabla `pjTop` sí | el 8-dic se dijo «sin estadísticas»: error |
| UEFA Youth League (Sub-19) | solo goles, tarjetas y cambios (incidentes) | **11–12 filas: córners, remates, tiros al arco, faltas, fueras, saques** | **no hay tabla**; alineación en DOM + `df_su` | líneas de jugador solo anota/tarjeta; sin asistente |
| Colombia (Primera A y finales) | marcador, incidentes, estadísticas en la liga; **las finales no traen córners** | completas (34–35) | tabla `pjTop` sí | los córners de Cartagena–Envigado salieron de Flashscore |
| Segunda División España | sí | completas | tabla sí | |
| Copa del Rey (Numancia, Burgos…) | sí | completas | tabla sí (Numancia); Albacete no | |
| Dinamarca copa (Lyngby) | sí | completas | tabla sí | |
| Ucrania femenino / selecciones | sí | completas | tabla sí | |
| Bulgaria, Rumanía, copa de Bélgica, Chipre | marcador e incidentes; sin alineación en copas rumanas (Craiova) | **10–11 filas (incluyen córners, remates, faltas)** | **no hay tabla** | sin asistente en ninguna fuente → asiste/anota_o_asiste quedan en blanco, se declara |
| AFC Champions League Two | marcador e incidentes; estadísticas parciales | por probar el 9-dic (ver ESTADO) | por probar | |

## Límites que se declaran siempre
- Flashscore trae **amarillas** y no siempre las rojas en `df_st`: los puntos de tarjeta de Betano (amarilla 1, roja 2) se arman con `df_su` (minutos) y se contrastan con Sofascore.
- Tarjetas por tiempo: del incidente con minuto (`df_su`, «1st Half»/«2nd Half»), no del feed de estadísticas.
- Flashscore no trae «faltas recibidas»; «entradas» = ganadas/intentadas (Betano cuenta totales).
- Los feeds `f_1_<offset>` solo cubren 8 días hacia atrás; antes de eso: página del equipo o Sofascore.
- **Descargas:** la segunda descarga desde el mismo origen la bloquea Chrome; truco: dejar el JSON en `window.name`, navegar la misma pestaña a otro origen (sofascore.com) y descargar allí con Blob.
- Betano «Mis apuestas» necesita sesión del usuario: no se inicia sesión por él; los boletos se leen de los cupones que él manda.
