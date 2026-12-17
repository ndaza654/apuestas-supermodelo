# Lectura de jugadores · Nordsjælland - Kuopio PS · nordsjelland-kuopio-ps
Ficha leída: estrategias/jugadores.md + lectura_usuario.md. Once PROBABLE (no oficial): Sofascore, leído 2026-12-17 ~11:35 Bogotá (lectura_utc 2026-12-17T16:40Z); el oficial sale ≈ 14:00 y puede cambiar el rol de estos jugadores. Bajas: Pennanen P.. Historial: Sofascore últimos ≤10 partidos con minutos > 0. Cuotas de lineas.csv (jornada 2026-12-17); no se usa la p del modelo de jugador (inflada 17-19 pts).

## Lectura punto por punto (estrategias/jugadores.md)
1. Once probable/oficial (fuente y hora): ver arriba. A favor para los jugadores listados en el once; ningún jugador de la lista es suplente probable. Sin dato oficial hasta ≈ 14:00.
2. Esperado = tasa por 90 × minutos esperados /90 (sin factor de rival): calculado por línea abajo. El factor de rival NO se aplicó: no hay en el repo qué concede cada rival por puesto (sin dato).
3. Rival (qué concede al puesto / portero rival): sin dato en el repo (no recolectado por puesto). Para atajadas, la lectura es de guion (quién domina), no del rival.
4. Guion: ver contexto por pata. Todos los partidos son de la última fecha de fase de liga con necesidad de resultado (notas/nordsjelland-kuopio-ps.json); sin rotación anunciada.
5. Regularidad (X de n) y minutos: en la tabla y por pata.
6. Goleador: el usuario no lo pidió; anota/AoA solo se citan si aparecen como pata (Adel). Alerta: en Nordsjælland, Adel remates 4+ @1,30 y 5+ @1,70 solo se dieron 2 y 1 de 10 (tasa 3,5/90): cuota muy por debajo de su historial; no se recomienda sin entender por qué Betano la baja.

## Las 2 líneas más sólidas (cuota ≥ 1,28) y alternativa
| Jugador | Línea | Cuota | X de n | Min medios | Tasa/90 | Esperado | Colchón | Cumple 7 de 10 | Qué apoya | Qué contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| Adel I. (L, F) | anota_o_asiste 1+ | 1.37 | 7 de 10 | 72 | 1.76 | 1.40 | +0.90 | sí | Delantero local, 7 de 10 (goles+asistencias), 72 min medios; Kuopio es 36º con 1 pt y Nordsjælland necesita ganar (top 8). | Un solo escalón con 7/10; si sale al 60 baja el margen; 72 min medios implican riesgo de cambio. |
| Lötjönen A. (V, D) | faltas 1+ | 1.42 | 6 de 9 | 90 | 1.00 | 1.00 | +0.50 | n<10: no | Central visitante, 90 min en 9/9, 6 de 9 con ≥1 falta; Kuopio (visitante débil) defenderá mucho y el árbitro Erceg promedia 4,27 amarillas/partido (ValueStats). | 6 de 9 no llega al 7; tasa 1,0 falta/90, colchón mínimo. |
| Markmann N. (L, D) | remates 1+ | 1.42 | 6 de 9 | 79 | 0.89 | 0.78 | +0.28 | n<10: no | Defensor local con 6 de 9 y 79 min, cuota 1,42: llega por balón parado (hipótesis, sin dato de pelota parada). | 6 de 9 no cumple; rol defensivo. |

## Todas las líneas de jugador en el once con cuota ≥ 1,28 y proporción ≥ 70 % (orden por regularidad)
| Jugador | Mercado | Línea | Cuota | X de n | Min | Valores (reciente → antiguo) |
|---|---|---|---|---|---|---|
| Gasc V. | faltas | 2+ | 2.07 | 6 de 7 | 89 | [0, 2, 2, 2, 3, 3, 3] |

## Predicción comprobable para el guion
- Adel anota_o_asiste 1+ y Lotjonen faltas 1+ (ver tabla); se califican con Sofascore/Opta tras el partido; si el once oficial deja fuera a alguno, la pata cae por «no jugó» (nula).

## Límites
- Historiales de 4-10 partidos (n<10 declarado por jugador); «faltas» = cometidas en Sofascore (no se verificó que Betano use la misma definición); «remates» de Sofascore incluyen bloqueados (Betano usa Opta: pueden diferir). Esperado sin factor de rival.