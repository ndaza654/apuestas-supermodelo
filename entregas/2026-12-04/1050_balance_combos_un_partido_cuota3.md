# Balance de los combos de UN partido con cuota ≥ 3 que armó Claude

**Fecha y hora:** 4-dic-2026 10:50 (Bogotá) · **Pedido del usuario** de 10:40: «el balance de las combinadas de un solo partido, cuota 3 para arriba, como una BB Boost sin condiciones; ¿es rentable?, ¿vale la pena esforzarse más?».
**Fuente de las cuotas:** precio REAL de Betano (`mc-leg`, campo `precio_bb`) en los BB del 19-nov al 3-dic; la cuota de los combos del 13–16-nov y de las misiones es la ESTIMADA/producto de cuotas de ese día (no el precio real del cupón). Resultados: los ya calificados en `bb_boost_resumen.json` y `registro/sugerencias.csv`. Generado con `python3 recoleccion/balance_bb3.py` → `registro/balance_bb3.json`.
**Límites:** muestra pequeña (intervalos amplios); 4-dic aún sin partidos terminados; «principal» = el combo que Claude marcó como principal del partido (en los primeros días, el primero listado); en 19 partidos de 9–16-nov y misiones y en 3 BB no hay precio real y NO entran en la plata; el +25 % del boost se supone igual que en `balance_bb.py` (aplica solo si precio real ≥ 5,00 y cada pata ≥ 1,50).

## Qué hay (y qué no hay) en la historia
| Fuente | Partidos | Cuota | Nota |
|---|---|---|---|
| BB Boost (19-nov → 3-dic) | 53 (50 con precio real) | 3,6 a 7,6 (mediana 5,7) | casi todo ≥ 5,00: se armaron para el boost |
| «Combinada de un partido» / Bet Builder (13 → 16-nov) | 14 | 3,0 a 6,7 | cuota estimada, sin precio real |
| Misiones «Arma tu apuesta» | 5 | 3,0 a 4,05 | cuota estimada |
| **Total** | **72 partidos (201 combos)** | | |

**Lo que casi no existe:** el formato «cuota 3 a 4,99 sin boost» de verdad: solo 13 partidos en esa banda (12 con cuota estimada). Casi toda la evidencia es de combos ≥ 5 con boost.

## Resultado
| | Partidos | Se dieron | Acierto (IC 95 %) | Lo que dice el precio | ROI plano sin boost (IC 95 %) | ROI con boost (IC 95 %) |
|---|---|---|---|---|---|---|
| **Todos (72)** | 72 | 19 | **26,4 %** (17,6–37,6) | 19,6 % | — | — |
| **BB con precio real (50)** | 50 | 13 | **26,0 %** (15,9–39,6) | 18,0 % | **+40,6 %** (−24 a +108) | **+54,2 %** (−18 a +130) |
| 13–16-nov y misiones (19) | 19 | 5 | 26,3 % | 24,4 % | sin precio real | — |
| Todos los combos (201, con variantes) | 201 | 40 | 19,9 % (15,0–26,0) | 18,5 % | +16,2 % (−18 a +53) | +28,7 % (−10 a +70) |

Con 10.000 COP por combo en los 50 BB con precio real: apostado 500.000; neto +203.000 sin boost, +271.000 con boost (cifras de la muestra, no una promesa: el intervalo incluye pérdida).

## Cómo se ve por dentro
- **Por pata:** 106 de 175 (60,6 %) frente a 58,4 % que dice el precio de cada pata: las patas se dan casi como el precio. La ventaja del combo (26 % frente a 18 %) viene de que las patas de un mismo guion se mueven juntas (correlación) y del +25 %, no de que cada pata sea mejor que el precio. Coincide con tus propios boletos Bet Builder de un partido: 109 boletos, 23,9 % ganados, ROI +30,8 %.
- **Por nº de patas (partidos):** 3 patas 14 de 51 (27,5 %); 4 patas 5 de 22 (22,7 %).
- **Por cuota:** 3,0–4,9: 6 de 13 (46 %, 12 de 13 con cuota estimada); 5,0–5,9: 11 de 44 (25 %); 6,0–6,9: 2 de 13 (15 %); 7+: 0 de 3. Entre más alta la cuota, peor (como esperaría el precio).
- **Por periodo (BB):** 19–23-nov 7/25 (28 %), 24–30-nov 6/23 (26 %), 1–3-dic 4/11 (36 %). Siempre por encima del precio; ninguno por sí solo es concluyente.
- **Los 13–16-nov (manuales, cuota estimada):** 2 de 14: peor que el precio (23 %), antes de leer el precio real y de la regla de patas.
- **Los 39 BB perdidos:** 17 por UNA pata, 15 por dos, 7 por tres o más. Distribución de patas dadas: 3 de 3: 10 · 4 de 4: 4 · 2 de 3: 8 · 3 de 4: 6 · 2 de 4: 7 · 1 de 3: 11 · 0: 6.
- **Qué patas se dan (BB):** tarjetas Menos 9/9, fueras de juego Menos 6/6, goles Más 11/14 (79 %), remates Más 10/14 (71 %), tarjetas total 18/25 (72 %), tiros al arco 14/26 (54 %), **córners 15/35 (43 %): córners Menos 3/14 (21 %)**, goles Menos 5/11 (46 %), resultado/doble oportunidad 2/5.

## Lectura honesta
- **¿Es rentable?** La muestra dice sí (+41 % sin boost, +54 % con boost, 26 % de acierto contra 18 % del precio), pero el intervalo del ROI incluye cero: con 50 combos con precio real no se puede distinguir ventaja de buena racha. Es consistente con tu propio historial (+30,8 % en 109 BB de un partido), que es una segunda muestra independiente en la misma dirección.
- **¿Vale la pena esforzarse?** Sí para seguir midiendo; no es una prueba. Para confirmar un 26 % contra 18 % hacen falta ≈ 200 partidos (vamos en 72 con 50 de precio real; a 3–4 por día, unas 5–6 semanas).
- **Dónde se pierde con más frecuencia:** córners Menos y goles Menos; dónde se gana: tarjetas, fueras de juego, goles Más y remates Más.
- **Sobre «cuota 3 para arriba»:** para saber si 3,0–4,9 sin boost sirve hay que registrar esos combos con precio real (hoy son 13, 12 con cuota estimada). Cada combo de un partido que se envíe debe quedar con su precio real leído (`mc-leg`) en `bb_boost_resumen.json`, aunque no llegue a 5,00.
