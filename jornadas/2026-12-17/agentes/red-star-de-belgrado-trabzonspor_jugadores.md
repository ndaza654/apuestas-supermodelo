# Lectura de jugadores · Red Star de Belgrado - Trabzonspor · red-star-de-belgrado-trabzonspor
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:35Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Avdić A., Ristić M., Fabinho, Salah M., Yokuşlu O.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/red-star-de-belgrado-trabzonspor.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Saviolo N. (V, F) | remates 2+ | 1.47 | 8 de 10 | 77 | 2.22 | 1.90 | +0.40 | sí | Delantero visitante, 8 de 10 con 2+ remates, titular (9 de 10 ≥60 min); Red Star necesita ganar y obligará a Trabzonspor a contragolpear. | Trabzonspor (3º) no necesita ganar y puede cerrarse: menos remates. |
| Onana A. (V, G) | atajadas 3+ | 1.5 | 7 de 10 | 90 | 4.10 | 4.10 | +1.60 | sí | Portero visitante: 7 de 10 con 3+ atajadas (90 min en 10/10), tasa 4,1/90; Red Star local necesita ganar → carga de tiros. | Si Trabzonspor se adelanta pronto y cierra, o Red Star remata fuera, bajan. |
| Savić S. (V, D) | faltas 1+ | 1.42 | 5 de 6 | 90 | 1.67 | 1.67 | +1.17 | n<10: ≥7 en proporción | Central visitante (5 de 6), 90 min. | Solo 6 partidos: historial incompleto. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Tufan O. | remates | 1+ | 1.45 | 8 de 9 | 53 | [1, 3, 1, 1, 4, 2, 1, 0, 2] |
| Savić S. | faltas | 1+ | 1.42 | 5 de 6 | 90 | [3, 2, 2, 0, 2, 1] |
| Saviolo N. | remates | 2+ | 1.47 | 8 de 10 | 77 | [2, 2, 2, 3, 2, 4, 2, 0, 2, 0] |
| Arnautović M. | faltas | 2+ | 1.8 | 4 de 5 | 67 | [2, 2, 2, 0, 2] |
| Muçi E. | remates | 2+ | 1.3 | 7 de 9 | 80 | [2, 5, 1, 5, 7, 1, 5, 4, 3] |
| Lučić V. | remates | 2+ | 1.45 | 6 de 8 | 72 | [5, 2, 2, 4, 0, 1, 4, 4] |
| Saviolo N. | faltas | 1+ | 1.33 | 7 de 10 | 77 | [1, 1, 1, 0, 2, 1, 1, 1, 0, 0] |
| Onana A. | atajadas | 3+ | 1.5 | 7 de 10 | 90 | [5, 2, 5, 7, 5, 1, 2, 4, 6, 4] |

## Predicción comprobable para el guion
- Saviolo remates 2+ y Onana atajadas 3+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.