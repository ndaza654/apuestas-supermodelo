# Recolección 17-dic-2026 (jueves) — 29 partidos

Entrega: 17-dic-2026 ≈ 13:00 Bogotá. Cuotas de Betano: una sola lectura ≈ 11:33–11:35 Bogotá. Fuentes: Betano, Sofascore, Flashscore, ValueStats. Límites: sin relectura de cuotas, sin onces oficiales (salvo Kongsvinger), sin guion ni análisis por mercado; BB Boost no identificable por la API.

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

---

# Selección 17-dic-2026

Criterio del usuario (11:29): todos los de Conference League, los de Copa del Rey, el partido con BB Boost si se puede identificar, y los más buenos de la tarde. Se tomaron **todos los eventos de Betano con ≥ 150 mercados** (más Crewe–Salford, Excelsior–NEC, Kongsvinger–Ham-Kam, Wisla–Lech, Leiria–Porto y Benfica–Tondela por tener ≥ 40 líneas y liga con datos):

- 18 Conference League (15:00).
- Copa del Rey: Cádiz–Gijón (13:00), Andorra–Tenerife (13:00), Granada–Athletic (15:00), Real Ávila–Real Madrid (15:00).
- EFL Cup: Fleetwood–Everton (15:00).
- Tarde: Wisla–Lech (14:00), Leiria–Porto (14:00), Benfica–Tondela (15:45), Crewe–Salford (15:00), Kongsvinger–Ham-Kam (12:00), Excelsior–NEC (12:45).

Fuera (menos de 150 mercados en Betano): ligas menores, juveniles, femeninas menores, Liga Bet israelí, Xelajú–Municipal (48 mercados), Costa Rica / El Salvador femenino, Mumbai.

---

# Enfoque de mercados · 17-dic-2026

(Lectura de datos y contexto leídos hoy ≈ 11:30–12:20 Bogotá; cuotas de una sola lectura ≈ 11:35. Sin análisis por mercado todavía: esto dice dónde pesa cada mercado y por qué.)

- **Conference League, última fecha de la fase de liga (18 partidos, 15:00):** todos juegan a la vez y todos tienen algo en la tabla (1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados; el 8º tiene 10 pts y el 24º 5 pts antes de jugar). Aquí pesan **goles, córners y tarjetas de equipo** (con árbitro leído en los 18) y, en los que Betano ofrece escaleras de jugador (40–47 jugadores por partido), **remates, tiros al arco, faltas y atajadas** con once probable. Los 18 tienen las 4 familias de equipo y el historial de 10 partidos por equipo. Mayor número de líneas con «cumple» (7 de 10 en ambos): Mónaco–Lincoln (córners 8, partido 22), Midtjylland–Hajduk (córners 8), Craiova–Copenhague (córners 9), Zalgiris–Friburgo y Nordsjælland–KuPS (córners 7, partido 13).
- **Fleetwood–Everton (EFL Cup, cuartos):** el partido con más mercados del día (167 de equipo + 225 de jugador); regularidad fuerte en estadísticas de partido (28 líneas con «cumple»), pocas en córners (1). Peso en **remates / tiros al arco / faltas** de equipo y de jugador.
- **Copa del Rey (Cádiz–Gijón, Andorra–Tenerife, Granada–Athletic, Real Ávila–Real Madrid) y Taça (Leiria–Porto, Benfica–Tondela), KNVB (Excelsior–NEC):** partidos únicos de eliminatoria; Betano ofrece goles/córners/tarjetas/resultado y de jugador solo goleador o tarjeta → pesan **goles y córners de equipo**; no hay mercados de estadística de jugador, así que no se usó historial de jugadores. Excelsior no tiene estadísticas de 9 de sus 10 partidos (Derde Divisie): sus líneas no tienen respaldo.
- **Kongsvinger–Ham-Kam (final de descenso, ida), Wisla–Lech, Crewe–Salford:** 48–70 líneas, sin estadísticas de jugador; pesan **goles, córners y tarjetas** con el contexto de tabla (descenso en Noruega, líder contra mitad de tabla en Polonia).
- **Lo que falta antes de apostar:** relectura de cuotas y once oficial ≈ 1 h antes (14:00 para los de 15:00; 11:00 para Kongsvinger), guion por partido y los agentes por mercado.
