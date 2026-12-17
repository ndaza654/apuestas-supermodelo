# Lectura de jugadores · Pafos FC - Heart of Midlothian FC · pafos-fc-heart-of-midlothian-fc
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:35Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Jajá, Miller C., Halkett C., Milne H., Kingsley S.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/pafos-fc-heart-of-midlothian-fc.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Lelê (L, F) | al_arco 1+ | 1.45 | 8 de 8 | 66 | 2.21 | 1.62 | +1.12 | n<10: ≥7 en proporción | Delantero local, 8 de 8 con ≥1 tiro al arco, tasa 2,2/90; ambos necesitan sumar (29º y 28º), partido abierto. | 66 min medios (7 de 8 con ≥60): riesgo de cambio; solo 8 partidos de historial. |
| Kerjota S. (V, M) | remates 2+ | 1.4 | 8 de 10 | 74 | 3.39 | 2.80 | +1.30 | sí | Mediocampista visitante, 8 de 10 con 2+ remates, tasa 3,4/90, 74 min medios. | Hearts visita y puede ceder la pelota; si el guion es de bloque bajo, menos remates. |
| Majecki R. (L, G) | atajadas 2+ | 1.3 | 7 de 9 | 90 | 3.89 | 3.89 | +2.39 | n<10: ≥7 en proporción | Portero local titular (90 min, 9/9), 7 de 9 con 2+ y tasa 3,9/90; Hearts necesita ganar. | Cuota 1,30; si Pafos domina, baja la carga de Majecki. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Lelê | al_arco | 1+ | 1.45 | 8 de 8 | 66 | [1, 1, 1, 1, 1, 2, 3, 3] |
| Mendy L. | remates | 1+ | 1.29 | 8 de 10 | 81 | [2, 1, 0, 1, 1, 1, 2, 1, 0, 1] |
| Kerjota S. | remates | 2+ | 1.4 | 8 de 10 | 74 | [4, 1, 3, 2, 2, 5, 6, 3, 2, 0] |
| Altena J. | remates | 1+ | 1.57 | 8 de 10 | 89 | [1, 1, 2, 0, 2, 2, 3, 1, 0, 2] |
| Braga C. | remates | 3+ | 1.62 | 8 de 10 | 88 | [4, 3, 3, 6, 3, 2, 5, 4, 2, 4] |
| Kaboré P. | remates | 2+ | 1.32 | 7 de 9 | 76 | [1, 2, 3, 4, 2, 2, 2, 2, 0] |
| Kaboré P. | al_arco | 1+ | 1.47 | 7 de 9 | 76 | [1, 1, 1, 3, 1, 0, 2, 1, 0] |

## Predicción comprobable para el guion
- Lelê al_arco 1+ y Kerjota remates 2+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.