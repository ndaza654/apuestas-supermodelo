# Selección y recolección del domingo 13-dic-2026 (etapa 1)

Entrega del 12-dic-2026 ≈ 21:20 Bogotá. Cuotas: Betano, **una sola lectura** 12-dic ≈ 19:10. Estadísticas y jugadores: Sofascore 12-dic ≈ 19:10–20:40. Límites al final (qué no se leyó).

## Resultado
- **48 partidos elegidos** de un pool de 101 (los que Betano ofrece con más mercados): 6 en la franja 00:00–08:00, 41 entre 08:00 y 16:00 y 1 entre 16:00 y 24:00 (hora Bogotá). Niveles: **A 31 · B 14 · C 3** (`jornadas/2026-12-13/seleccion.md`).
- Betano 48/48 sin errores; Sofascore 48/48 (10 partidos por equipo, 1.147 jugadores con historial); once probable en 48/48 (45 Sofascore, 3 Flashscore), ninguno oficial; árbitro 44/48; previas humanas de Flashscore 19; tablas al día.
- Pipeline corrido: fichas, ranking (17 aptos, 31 reserva por situación sin leer), 45.091 líneas en `registro/lineas.csv`, 464 líneas de equipo con «cumple» a cuota ≥ 1,35 sin alerta, `informe.html`.

## Enfoque de mercados
- **Remates y tiros al arco pesan más (en equipo):** remates Más 100 y Menos 71 (38 partidos tienen al menos una línea de remates); tiros al arco Más 56 y Menos 47 (35 partidos). Es donde más partidos cumplen. En lo medido hasta hoy, remates Más se dio 74 % frente a 69 % dicho (n 1.283) y remates Menos 64 % frente a 65 % (n 1.506): el lado Menos es el más flojo de la tabla, se lee con el contexto del partido y no solo con el conteo.
- **Goles:** Menos 30 líneas, Más 19 (32 partidos). Goles Menos lleva 87 % real (n 4.361) y es el mercado más estable; la cuota casi siempre es baja (1,35–1,50).
- **Córners:** Menos 31 y Más 21 (28 partidos). Sin sesgo de lado: se decide por estilo y contexto (regla del 25-nov), no por el promedio.
- **Tarjetas:** Más 20 y Menos 20 (20 partidos). El árbitro está anunciado e historiado en 44 de 48; faltan cuatro (ver ESTADO.md) y ahí la tarjeta se lee solo con la ficha y el contexto. En el clásico Lazio–Roma y en los partidos con algo en juego (Lyon–Marseille, Napoli–Milan) el contexto pesa tanto como el conteo.
- **Fueras de juego** (15 líneas, 10 partidos), **saques de meta** (15, 7 partidos), **resultado** (9 líneas en 9 partidos: X2 ×7, 12 ×2), **ambos marcan Sí** (4) y **faltas** (4, 3 partidos): pocas líneas con respaldo; entran como cualquier mercado, sin foco.
- **Jugadores:** once probable en los 48 (45 de Sofascore y 3 de Flashscore: Voluntari–Dinamo, Rapid–UTA y Western Sydney–Wellington; ninguno oficial todavía) e historial de 10 partidos del once probable + dudosos en 45 partidos; en los 3 sin once de Sofascore se guardó toda la plantilla. Todas las líneas de jugador se leen con el once oficial (≈ 1 h antes) y sin usar la p del modelo de jugador, que sigue inflada.
- **Cuidado de cuotas:** una sola lectura de Betano (12-dic ≈ 19:10). Las cuotas de los partidos de la mañana y de la tarde del domingo se pueden mover; la relectura va en el relevo.

## Límites
- **Sin árbitro:** FC Voluntari–Dinamo Bucureşti y Rapid București–UTA Arad (no anunciado en Flashscore ni Sofascore); Guadalajara–Cruz Azul (final de Liga MX, no anunciado); Sigma Olomouc–Slovácko (anunciado «Cerny D.» pero sin perfil en ValueStats con ese nombre). Las tarjetas de esos cuatro se leen solo con la ficha y el contexto.
- **Sin once publicado en Sofascore:** Voluntari–Dinamo, Rapid–UTA y Western Sydney–Wellington. Se usó el probable de Flashscore y, como no hay once que filtre, se guardó la plantilla completa de esos tres (el filtro «solo once + dudosos» no se aplicó ahí).
- **Once probable, no oficial:** cambios frente al probable del 11-dic: AEK, Atlético, Atromitos, Palace, Dépor–Athletic, Inter, Slavia–Liberec (ambos lados), Rennes–Monaco, Sunderland–Forest y Bremen–Leverkusen. Un jugador del once oficial que no esté en el historial guardado no tiene líneas recomendables hasta releerlo.
- **Correcciones de datos del 11-dic:** Hoffenheim–Bayern y Parma–Fiorentina estaban emparejados con partidos juveniles de Sofascore (ids 17462200 y 17751845); corregidos a 16434125 y 16285123. Con eso la tabla y las notas de esos dos partidos son de la liga correcta.
- **Una sola lectura de cuotas.** No hay CLV ni relectura todavía.
- Flashscore no trae «faltas recibidas»; «entradas» son las de Flashscore/Sofascore, no idénticas a las que cuenta Betano.
- La situación («qué se juega») sale de la tabla y del once probable; 17 partidos salen «apto» y 31 «reserva: situación sin leer» porque la tabla sola no marca necesidad de ganar. Es el mismo criterio del sábado.


## Nivel C (seguimiento)
Göztepe–Konyaspor, Kocaelispor–Gençlerbirliği y Slavia Praga–Slovan Liberec: pocas líneas respaldadas; se analizan solo si el usuario las pide.
