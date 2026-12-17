# Lectura de jugadores · KAA Gent - SK Brann · kaa-gent-sk-brann
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:34Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Burgess C., El Ngom M., De Vlieger T., Kjartansson K., Opsahl S., Tronstad S., Pedersen T.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/kaa-gent-sk-brann.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Roef D. (L, G) | atajadas 2+ | 1.44 | 9 de 10 | 90 | 4.60 | 4.60 | +3.10 | sí | Titular fijo (90 min en 10/10); Brann (9º, 10 pts) necesita ganar y visita: llega; Roef llegó a 2+ en 9 de 10 y a 3+ en 8 de 10 (valores 9,3,3,2,5,7,1,4,5,7). | Gent (18º) también necesita ganar y puede dominar; si Brann se encierra bajan los tiros a puerta contra Roef. |
| Castro N. (V, F) | faltas 1+ | 1.3 | 8 de 8 | 77 | 1.76 | 1.50 | +1.00 | n<10: ≥7 en proporción | Extremo/delantero visitante, 8 de 8 con ≥1 falta cometida, 77 min medios; árbitro Dabanovic 3,71 amarillas/partido (dato ValueStats, sin lectura de faltas por partido). | Solo 8 partidos de historial (n<10); depende de que juegue ≥60 min (7 de 8 lo hizo). |
| Delorge M. (L, M) | remates 1+ | 1.33 | 7 de 10 | 81 | 1.00 | 0.90 | +0.40 | sí | Mediocentro local, 7 de 10, 81 min, titular probable. | Cuota 1,33 con tasa de solo 1,0 remate/90: colchón ligero. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Castro N. | faltas | 1+ | 1.3 | 8 de 8 | 77 | [2, 1, 1, 2, 1, 1, 1, 3] |
| Roef D. | atajadas | 2+ | 1.44 | 9 de 10 | 90 | [9, 3, 3, 2, 5, 7, 1, 4, 5, 7] |
| Castro N. | al_arco | 1+ | 1.67 | 6 de 8 | 77 | [3, 0, 1, 1, 2, 1, 0, 1] |
| Delorge M. | remates | 1+ | 1.33 | 7 de 10 | 81 | [0, 2, 0, 1, 1, 1, 2, 1, 1, 0] |
| Goore H. | faltas | 1+ | 1.34 | 7 de 10 | 70 | [0, 1, 2, 0, 1, 0, 1, 3, 1, 2] |
| Delorge M. | faltas | 1+ | 1.53 | 7 de 10 | 81 | [1, 0, 1, 2, 0, 0, 2, 2, 1, 1] |

## Predicción comprobable para el guion
- Roef atajadas 2+ y Castro faltas 1+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.