# Jugadores: CA Rosario Central – Boca Juniors (semifinal Clausura, 6-dic, 20:00 Bogotá)
Escrito 6-dic 19:10 Bogotá. Fuentes revisadas: ficha del partido, `jugadores_sofascore/`, `alineaciones_sofascore/`, `contexto/`, `notas/`, `bb/catalogo_1500.json` (catálogo Bet Builder leído 6-dic 14:59 Bogotá).

## Veredicto: JUGADORES NO ENTRAN en el BB de este partido
Motivo en una línea: no hay once (probable ni oficial) y no hay historial por jugador. Las reglas 1 y 5 de `estrategias/jugadores.md` se incumplen, así que ninguna línea de jugador tiene respaldo.

## Estado de los datos (lo que se encontró)
| Dato | Estado |
|---|---|
| Once probable / oficial | No existe. `alineaciones_sofascore/` está vacía, no hay `raw/lu_*` del partido, `contexto` dice «Sin alineación publicada: los mercados de jugador no se recomiendan». El once oficial debería salir ≈ 19:00 y no está en el repo; no se leyó. |
| Historial de jugadores (10 partidos) | No existe. `jugadores_sofascore/ca-rosario-central-boca-juniors.json` es `{}` (2 bytes). ESTADO.md: «Historial de jugadores: no se recolectó (jornada solo de mercados de equipo/partido)». |
| Mercados de jugador en la lectura de Betano del 5-dic 21:51 | Ninguno (0 líneas `P|` en `raw/bet_*.txt`; `lineas.csv` solo trae equipo/partido). |
| Mercados de jugador en el catálogo BB del 6-dic 14:59 | Sí, pero solo estos: anota o asiste (73 selecciones), recibir tarjeta (79), asistencias 1+/2+, tiros al arco 1T y remates 1T por jugador. No hay remates/tiros al arco de partido completo por jugador (los mercados «Remates totales» y «Tiros al Arco» de los jugadores vienen con 0 selecciones) ni atajadas de portero (Ledesma, 0 selecciones) ni «anotar en cualquier momento» (0 selecciones). |

## Lectura de jugadores (puntos de `estrategias/jugadores.md`)
1. Once oficial o probable: SIN DATO. Sin él no se recomienda nada.
2. Esperado = tasa/90 × minutos: SIN DATO (sin historial ni titulares).
3. Rival (qué concede al puesto): solo datos de equipo. Boca concede 2,3 tiros al arco por partido y 12,3 remates (ficha); Rosario concede 4,2 y 11,7. Eso es de equipo, no de jugador.
4. Guion: a favor de remates/tiros al arco 1+ de un delantero titular: Rosario hace 5,6 tiros al arco (L 10/10 con 1.5 y 9/10 con 2.5) y Boca 5,1 (V 10/10 con 2.5); en contra: el guion es «parejo», partido decisivo, primeros tiempos cerrados (por eso los mercados de 1T son más flojos) y Boca concede solo 2,3 al arco.
5. Regularidad del jugador en ≤10 jugados: SIN DATO para todos.
6. Goleador: el usuario no lo pidió; sin historial no se calcula «p mezcla».

## Cuotas que existen (catálogo BB, solo para que se vean; NO son recomendación)
- Anota o asiste (cuota ≥ 1,50): Merentiel 2,25; Villa 2,27; Valencia 2,40; Badaloni 2,52; Bareiro/M. Giménez 2,62; Copetti 2,72; Di María 2,90; Rubén 2,92. Dependen de que el jugador sea titular y de que el partido tenga gol; sin historial: sin dato.
- Tiros al arco 1T 1+: Valencia 1,83; Merentiel 1,88; Di María 2,07; Rubén 2,10 (cuota ≥ 1,50 sí; regularidad: sin dato).
- Remates 1T 1+: Velasco 1,23; Di María y Valencia 1,29; Rubén 1,31; Merentiel 1,33; Villa 1,35 (todas < 1,50: no sirven como pata BB).
- Recibir tarjeta: Paredes 1,80; Costa 1,98; Ibarra 2,10; Coronel 2,20. Contexto a favor: partido decisivo, árbitro Tello 5,15 amarillas (5,55 pts) por partido en sus últimos 20, 7 penales; en contra: la ficha espera 6,0 tarjetas, bajo la línea 6,5, y ambos equipos cometen pocas faltas (L 2,0 y V 2,4 tarjetas hechas por partido). Sin historial por jugador no se sabe quién las acumula; la cuota de tarjeta individual tiene medición +7,5 % «vigilada», no validada.
- Asistencias 1+: Villa 2,42; Di María 3,70; Merentiel 4,00 (sin historial).

## Predicción comprobable para el `guion` (de equipo, no de jugador)
Total de tiros al arco: la ficha da esperado 8,6 contra línea 8,5 (colchón +0,1), no hay margen para «Más». La predicción respaldada por regularidad es «tiros al arco totales Menos 10,5» (L 7/10, V 9/10, cuota 1,38) y «tarjetas Menos 7,5» (8/10 y 8/10, cuota 1,45, ya en el guion). Cuando se publique el once se puede añadir: «el delantero titular de cada equipo (Merentiel/Valencia o Rubén/Copetti) hace al menos 1 tiro al arco en el partido», pero hoy no es comprobable por falta de historial.

## Qué haría falta para que entre alguna pata de jugador
1. Leer el once oficial (Sofascore `/event/96480374/lineups`) ≈ 19:00–19:30 Bogotá.
2. Traer el historial de los 22 titulares (últimos 10) y su X de 10 propio en remates, tiros al arco, asistencias; el portero y su X de atajadas. Con eso, la primera candidata sería «tiros al arco 1+» de un delantero titular (cuota 1,83–2,10 solo existe en 1T, donde el guion «parejo, primeros tiempos cerrados» juega en contra).
