# Estado de la recolección — sábado 28-nov-2026 (leída la tarde del 27-nov, Bogotá)

**Una sola lectura de cuotas** (Betano 18:48–18:51 Bogotá del 27-nov). Sin relectura 1 h antes: las cuotas pueden moverse y los onces son «probables».

## Qué se hizo (35 partidos elegidos de 969)
- **Selección:** 969 partidos en Betano → 59 preseleccionados → 35 elegidos con los filtros duros y los puntos de la estrategia (`seleccion.md`: tabla de los 59 con sus puntos y los 5 descartados por filtro duro).
- **Betano:** 35 partidos con todos sus mercados (`betano/`, 208–354 líneas de jugador por partido (37–73 jugadores), sin avisos). Los 35 traen goles, córners, tarjetas, remates y tiros al arco (equipo y jugador); faltas, fueras de juego y entradas en 19; saques de meta/banda en 4.
- **Sofascore (principal):** forma de los últimos 10 partidos oficiales de cada equipo con estadísticas completas (los 35 en 10 de 10), directos (0–6), once probable y ausentes; historial por jugador (≈45–52 por partido) en `jugadores_sofascore/`. Esto cumple la regla de historial por jugador (todos los 35 traen mercados de jugador de estadística).
- **Árbitro:** anunciado en 31 de 35 y leído con historial en ValueStats en los 31 (`arbitros/`). **No anunciado todavía:** Al-Ahli–Al-Taawoun, Al-Hazem–Al-Nassr, Atlas–Toluca y América–Monterrey.
- **Contexto (notas + guion):** tabla y situación leídas en Flashscore para los 35 (`notas/`; páginas crudas en `paginas/`). Los 5 cruces de vuelta (MLS ×3, liguilla Liga MX ×2) y la final de la Libertadores se leyeron con su serie (Flashscore y forma de Sofascore). Sin tabla de clasificación: esos 6 partidos (eliminatorias).
- **Previas de Flashscore:** 30 con Preview (18 escritas por una persona con apuesta recomendada, 12 generadas por IA solo con probabilidades); 5 sin Preview (Atlas–Toluca, Botafogo–Bahia, América–Monterrey, LAFC–St. Louis, Palmeiras–Estudiantes): no se recolecta apuesta. Archivos en `previas_flashscore/`.
- **Noticias de pronósticos:** la noticia de la Premier (jornada 12, 6 picks) ya está guardada en `jornadas/2026-11-27/noticias/` y cubre Man. United–Brentford (más de 3,5 goles según la previa y 2,06 en la noticia) e Ipswich–Aston Villa (victoria del Villa a 1,28). No apareció otra noticia de pronósticos para el sábado en la búsqueda web.
- **Reserva en el ranking:** Le Mans–Lille, Motherwell–Hibernian y West Ham–Stoke (sin factor de situación fuerte), no por falta de lectura.

## Límites
- Sofascore/Flashscore no traen «faltas recibidas»; las entradas no son idénticas a las de Betano; las tarjetas y córners son los de Sofascore (Betano liquida con Opta).
- Onces: probables (sin oficial). Revisar 1 h antes si el computador del usuario está conectado.
- Previas con IA: sin apuesta recomendada. Los criterios de tipsters y medios no tienen resultados verificados.
- Los puntos de contexto de la preselección fueron provisionales; se confirmaron con las tablas y previas leídas.
- `registro/lineas.csv` supera los 50 MB (GitHub avisa; sigue funcionando).
- Pendientes de calificar: noche del 26-nov (Pachuca–Chivas, León–Cruz Azul) y los combos del 27-nov.

## Actualización 28-nov 10:35 Bogotá
- **Santa Fe–Nacional** pasó de `descartados/` a la jornada (lo pidió el usuario por el BB Boost +25 %): Betano releído 10:11 (Bet Builder solo con goles, córners y resultado), Sofascore 10+10 y 6 directos, árbitro Bismarks Santiago (ValueStats), `notas/` y `arbitros/`.
- **Palmeiras–Estudiantes** releído 10:11 y analizado con los 10 de Libertadores de cada equipo (Sofascore); notas con bajas y árbitro (Valenzuela).
- **Goles a 90 minutos:** el extractor de Sofascore guardaba prórroga y penales; corregido en el código y en 10 partidos de esta jornada.
