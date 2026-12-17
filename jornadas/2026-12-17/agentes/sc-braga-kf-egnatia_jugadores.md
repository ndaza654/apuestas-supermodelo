# Lectura de jugadores · SC Braga - KF Egnatia · sc-braga-kf-egnatia
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:35Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Lagerbielke G., Wind J., Marqués T., Sota E., Bakayoko S.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/sc-braga-kf-egnatia.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Kryeziu A. (V, M) | remates 1+ | 1.44 | 7 de 8 | 73 | 1.70 | 1.38 | +0.88 | n<10: ≥7 en proporción | Mediocampista visitante, 7 de 8 con ≥1 remate, 73 min. | 8 partidos; 6 de 8 con ≥60 min. |
| Albanese A. (V, F) | remates 2+ | 1.72 | 8 de 10 | 74 | 3.27 | 2.70 | +1.20 | sí | Delantero visitante, 8 de 10 con 2+ remates, tasa 3,3/90. | Cuota 1,72; 74 min medios, 7 de 10 ≥60 min; Egnatia visita (Braga dominará?). |
| Moutinho J. (L, M) | faltas 1+ | 1.28 | 7 de 9 | 80 | 1.49 | 1.33 | +0.83 | n<10: ≥7 en proporción | Mediocentro local, 90 min en 9/9, 7 de 9 con ≥1 falta. | Cuota 1,28 mínima. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Barcia S. | faltas | 1+ | 1.32 | 5 de 5 | 81 | [3, 2, 3, 2, 4] |
| Kryeziu A. | remates | 1+ | 1.44 | 7 de 8 | 73 | [0, 1, 4, 1, 2, 1, 1, 1] |
| Albanese A. | remates | 2+ | 1.72 | 8 de 10 | 74 | [4, 3, 2, 2, 2, 3, 0, 6, 1, 4] |
| Moutinho J. | faltas | 1+ | 1.28 | 7 de 9 | 80 | [1, 1, 1, 0, 0, 3, 3, 2, 1] |
| Víctor P. | al_arco | 1+ | 1.29 | 7 de 9 | 73 | [2, 1, 1, 0, 2, 1, 1, 1, 0] |
| Horta R. | al_arco | 1+ | 1.35 | 6 de 8 | 83 | [1, 0, 1, 2, 1, 0, 1, 4] |
| Yago A. | faltas | 1+ | 1.36 | 6 de 8 | 75 | [0, 0, 2, 1, 1, 2, 1, 1] |

## Predicción comprobable para el guion
- Kryeziu remates 1+ y Albanese remates 2+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.