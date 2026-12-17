# Estado de la recolección · 17-dic-2026 (jueves)

Recolección hecha el 17-dic entre ≈ 11:30 y 12:20 hora Bogotá (los mercados de Betano se leyeron una sola vez, ≈ 11:33–11:35; no hay relectura de cuotas ni onces oficiales todavía). Sin análisis ni combinadas: solo datos.

## Partidos (29) y qué mercados trae Betano
| Grupo | Partidos | Betano |
|---|---|---|
| Conference League, última fecha de la fase de liga (15:00) | 18 | 126–133 líneas de equipo, 40–47 jugadores con escaleras de remates / tiros al arco / faltas / entradas / atajadas / asistencias |
| EFL Cup (cuartos) | Fleetwood–Everton | 167 líneas de equipo + 225 de escaleras de jugador |
| Copa del Rey (16avos) | Cádiz–Gijón, Andorra–Tenerife, Granada–Athletic, Real Ávila–Real Madrid | 111–113 líneas; de jugador solo goleador/tarjeta |
| League Two | Crewe–Salford | 70 líneas de jugador pero solo goleador/tarjeta |
| Otros | Kongsvinger–Ham-Kam (48), Excelsior–NEC (40), Wisla–Lech (50), Leiria–Porto (51), Benfica–Tondela (51) | sin mercados de jugador |

Historial por jugador (regla del 14-nov): necesario solo en los 18 de Conference y Fleetwood–Everton. Se trajo para los 29 (Sofascore, 10 partidos por equipo, once probable + dudosos; ver `sofascore/LEEME.md`).

## Fuentes leídas (todas verificadas con hash tras pasar por el chat)
- **Betano** (cuotas, 29 partidos, sin escaleras de jugador inválidas en `avisos`).
- **Sofascore** (equipo, jugadores, alineaciones, árbitro, tablas): 29 de 29, 0 errores. Cinco partidos necesitaron el id de evento a mano (nombres distintos).
- **Flashscore** (últimos 10 de cada equipo + directos, 29 de 29), páginas de partido y **previas** (19 con PREVIEW: los 18 de Conference + Fleetwood–Everton; el resto no trae previa y no se recolecta).
- **ValueStats** (árbitros): 28 de 28 anunciados.

## Límites que se declaran
- **Excelsior 31 (Derde Divisie):** solo 1 de 10 partidos con estadísticas en Flashscore y 1 de 10 en Sofascore (9 sin estadísticas). ESPN (búsqueda de equipo) solo lo tiene en la KNVB Beker (`ned.cup`), no en la Derde Divisie; Opta no cubre esa categoría. Probadas todas las fuentes del stack: su ficha de equipo es de muestra mínima y las líneas de Excelsior–NEC no tienen respaldo estadístico (el partido solo tiene 40 líneas y sin jugadores).
- Otros con pocos partidos con estadísticas: Lincoln Red Imps (3 de 10 en Flashscore), Real Ávila (9 de 10), Crewe (3 sin estadísticas), Leiria–Porto (3 sin estadísticas), Borac y Benfica (2 sin estadísticas).
- **Árbitro:** Excelsior–NEC no tiene árbitro anunciado; Crewe–Salford tampoco en Sofascore. El de Leiria–Porto y Benfica–Tondela viene de Sofascore (Flashscore no lo trae).
- **Onces:** probables en la mayoría; sin publicar en Cádiz–Gijón, Andorra–Tenerife, Granada–Athletic, Wisla–Lech, Crewe–Salford y Excelsior (para esos se guardó toda la plantilla); Kongsvinger ya tiene once oficial. Los oficiales salen ≈ 1 h antes: si traen a alguien que el filtro omitió, ese jugador no tiene historial y sus líneas no se recomiendan hasta releerlo.
- **Una sola lectura de cuotas** (≈ 11:35). Antes de jugar hay que releer precio y onces; en los de las 15:00 eso es ≈ 14:00.
- **BB Boost:** la API de Betano no marca qué partido lo lleva (ni en el calendario, ni en los catálogos `bt=10`, ni en la página de promociones). No se pudo identificar solo; si dices cuál es, se lee su precio real.
- Contexto: las notas salen de la tabla de Sofascore + previa + árbitro. La importancia y «necesita ganar» son lectura propia de la tabla (Conference: pos. 5–14 pelea el top 8, pos. ≥ 19 pelea el playoff); no hay rotación anunciada leída. **No hay `guion` escrito**: lo hago al analizar cada partido.
- Betano liquida con Opta; Sofascore/Flashscore cuentan «entradas» distinto; Flashscore no trae faltas recibidas.

## Qué falta para analizar (no se hizo)
Relectura de cuotas y onces oficiales, guion por partido, agentes por mercado, combinadas. El BB Boost y la cuota ≈ 3 se arman cuando digas partidos.
