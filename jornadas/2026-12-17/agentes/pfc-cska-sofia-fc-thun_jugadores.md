# Lectura de jugadores · PFC CSKA Sofia - FC Thun · pfc-cska-sofia-fc-thun
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:34Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Sensi S., Balaruban A., Saiz F., Montolio G., Bamert J., Roth J., Dähler L., Käit M., Christoffersson N.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/pfc-cska-sofia-fc-thun.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Labeau B. (V, F) | remates 2+ | 1.35 | 7 de 9 | 84 | 2.87 | 2.67 | +1.17 | n<10: ≥7 en proporción | Delantero visitante, 7 de 9 con 2+ remates, tasa 2,9/90, 84 min, titular probable; Thun (31º, 3 pts) y CSKA (26º) necesitan sumar. | Solo 9 partidos; Thun visitante: si CSKA domina, menos remates. |
| Steffen N. (V, G) | atajadas 3+ | 1.31 | 6 de 8 | 90 | 4.62 | 4.62 | +2.12 | n<10: ≥7 en proporción | Portero visitante titular (90 min, 8/8), 6 de 8 con 3+, tasa 4,6/90; Thun visita a un CSKA que necesita ganar: atajará. | 6 de 8 no cumple 7; si Thun es dominante, menos atajadas. |
| Reichmuth N. (V, M) | remates 2+ | 1.38 | 7 de 9 | 63 | 3.80 | 2.67 | +1.17 | n<10: ≥7 en proporción | Mediocampista visitante, 7 de 9 con 2+ remates y tasa 3,8/90. | Solo 63 min medios (riesgo de ser sustituido; t60 7 de 9). |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Ouorou T. | faltas | 1+ | 1.34 | 4 de 5 | 60 | [1, 2, 2, 1, 0] |
| Bürgy N. | faltas | 1+ | 1.37 | 4 de 5 | 81 | [1, 1, 0, 1, 2] |
| Labeau B. | remates | 2+ | 1.35 | 7 de 9 | 84 | [3, 3, 5, 1, 2, 1, 2, 3, 4] |
| Martino Á. | remates | 1+ | 1.35 | 7 de 9 | 87 | [1, 0, 1, 1, 0, 1, 4, 2, 2] |
| Reichmuth N. | remates | 2+ | 1.38 | 7 de 9 | 63 | [1, 3, 2, 3, 2, 2, 3, 7, 1] |
| Reichmuth N. | al_arco | 1+ | 1.53 | 7 de 9 | 63 | [1, 3, 2, 0, 1, 2, 2, 3, 0] |
| Jordão B. | faltas | 2+ | 1.62 | 7 de 9 | 77 | [2, 5, 3, 2, 2, 1, 2, 2, 0] |
| Labeau B. | faltas | 2+ | 1.8 | 7 de 9 | 84 | [4, 1, 2, 3, 1, 3, 4, 3, 2] |
| Steffen N. | atajadas | 3+ | 1.31 | 6 de 8 | 90 | [7, 10, 2, 6, 2, 4, 3, 3] |
| Almeida D. | faltas | 1+ | 1.36 | 6 de 8 | 67 | [1, 1, 2, 0, 1, 2, 0, 1] |

## Predicción comprobable para el guion
- Labeau remates 2+ y Steffen atajadas 3+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.