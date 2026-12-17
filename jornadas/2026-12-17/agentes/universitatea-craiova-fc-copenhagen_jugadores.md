# Lectura de jugadores · Universitatea Craiova - FC Copenhagen · universitatea-craiova-fc-copenhagen
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:40Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Romanchuk O., Cornelius A., Sørensen A.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/universitatea-craiova-fc-copenhagen.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; no se analiza.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Suzuki J. (V, D) | faltas 1+ | 1.33 | 7 de 9 | 75 | 1.48 | 1.22 | +0.72 | n<10: ≥7 en proporción | Defensor visitante, 7 de 9 con ≥1 falta, 75 min; árbitro Sylwestrzak 4,87 amarillas/partido. | 7 de 9 con colchón pequeño; Copenhague visita, partido de top 8. |
| Băluță T. (L, M) | remates 1+ | 1.28 | 6 de 8 | 83 | 1.22 | 1.12 | +0.62 | n<10: ≥7 en proporción | Mediocentro local, 6 de 8 con ≥1 remate, 83 min. | 6 de 8 no cumple; cuota 1,28 mínima. |
| Bancu N. (L, M) | faltas 2+ | 1.72 | 5 de 8 | 89 | 1.52 | 1.50 | +0.00 | n<10: no | Lateral local 5 de 8 con 2+ faltas. | 5 de 8 no cumple. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Suzuki J. | faltas | 1+ | 1.33 | 7 de 9 | 75 | [1, 1, 2, 1, 2, 2, 0, 2, 0] |
| Băluță T. | remates | 1+ | 1.28 | 6 de 8 | 83 | [0, 1, 1, 0, 1, 3, 1, 2] |

## Predicción comprobable para el guion
- Suzuki faltas 1+ y Băluţă remates 1+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.