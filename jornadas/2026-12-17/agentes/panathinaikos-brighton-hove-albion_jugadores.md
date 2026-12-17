# Lectura de jugadores · Panathinaikos - Brighton & Hove Albion · panathinaikos-brighton-hove-albion
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:37Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Ounahi A., Van Drongelen R., Ioannou S., Mitoma K., Dunk L., Yalcouyé M.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/panathinaikos-brighton-hove-albion.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| de Vrij S. (L, D) | faltas 1+ | 1.47 | 6 de 9 | 90 | 0.78 | 0.78 | +0.28 | n<10: no | Central local, 90 min, 6 de 9 con ≥1 falta; local con necesidad de ganar y Brighton con bajas (Mitoma, Dunk, Yalcouyé). | 6 de 9 no cumple; tasa 0,8/90 (colchón ≈ −0,2). |
| Groß P. (V, M) | remates 2+ | 1.62 | 6 de 10 | 84 | 2.05 | 1.90 | +0.40 | no | Mediocampista visitante, 84 min, titular 10 de 10; 6 de 10 con 2+; Brighton 5º necesita ganar. | 6 de 10 no cumple; cuota 1,62 por encima de la regularidad. |
| Andrés C. (V, M) | faltas 2+ | 1.45 | 5 de 8 | 75 | 2.54 | 2.13 | +0.63 | n<10: no | Tasa 2,5/90, 5 de 8 (@1,45): se muestra por completitud. | 5 de 8 no cumple; sin Opta del rol. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|

## Predicción comprobable para el guion
- Vrij faltas 1+ y Groß remates 2+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.