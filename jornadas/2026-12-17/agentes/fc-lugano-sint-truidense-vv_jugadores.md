# FC Lugano - Sint-Truidense VV — Lectura de jugadores (agente `jugadores`, 17-dic-2026)

Once: **probable**, Sofascore `Alineaciones probables (Sofascore)`, leído 2026-12-17T16:37Z (≈ 11:37 Bogotá). El oficial sale ≈ 14:00 Bogotá y debe releerse; las líneas marcadas «dependen del once» cambian si el titular no está. No se usa la p del modelo de jugador (inflada 17–19 pts). Cuotas: `registro/lineas.csv`, lectura FC Lugano - Sint-Truidense VV ≈ 11:33 Bogotá (16:33Z).

## Enfoque de mercados (jugadores)
Lugano local 2,32 (7º, 10 pts: gana y entra top 8) vs STVV 2,87 (2º, 13 pts, no necesita ganar). Partido parejo; Árbitro Fotias (4,54 am). Goles Más 2,5 @1,53.

## Lectura de jugadores (ficha `estrategias/jugadores.md`, punto por punto)

| Punto | Dato leído | A favor / en contra / sin dato |
|---|---|---|
| 1. Once oficial o probable | Probable Sofascore 2026-12-17T16:37Z; los jugadores de las picks aparecen en el once con prob. 0,9 de Betano | A favor (probable), oficial pendiente (dependen del once: todas) |
| 2. Esperado = tasa/90 × min/90 | Cálculo propio sobre los últimos ≤10 partidos con minutos (Sofascore); minutos esperados = media de minutos jugados | Ver tabla; el factor del rival no se aplica numéricamente (*tipster*), se razona en el punto 3 |
| 3. Rival (qué concede) / portero rival | Contexto y 1X2 de Betano arriba; sin ficha numérica de concesiones por puesto en el repo | Sin dato numérico; razonamiento de contexto (a favor/en contra se indica en cada pata) |
| 4. Guion | Sebaoui (STVV) remata a puerta ≥1; Bislimi (Lugano) comete ≥1 falta. | Predicción comprobable (ver abajo) |
| 5. Regularidad y minutos | «X de n» de cada pata en la tabla (n = partidos con minutos en Sofascore, 4–10, no siempre 10) | A favor donde ≥7 de 10 o ≥ 70 % con n ≥ 7; en contra donde n < 7 o min medios < 65 |
| 6. Goleador | El usuario no lo pidió hoy; solo se miran remates/al arco/faltas/entradas/atajadas, y anota-o-asiste solo informativo | Sin dato (no se analiza) |
| Parejas «cualquiera de los jugadores…» | No hay filas de parejas en `registro/lineas.csv` para este partido (Betano no las trajo en la lectura) | Sin dato |

## Las 2 líneas más sólidas (cuota ≥ 1,28)

- **Ilias Sebaoui** — Tiros al arco 1+ @1.53 (visitante). X de n: **7 de 10** · min esperados 86 · tasa/90 1.05 · esperado 1.0 · colchón +0.50 · cumple (≥7 de 10): sí · titular probable (0,9). Historial [1, 0, 0, 0, 2, 3, 1, 1, 1, 1]. 7 de 10 (1,0,0,0,2,3,1,1,1,1), esp 1,0, 86 min; también remates 3+ @1,67 (7 de 10, esp 2,8) y faltas 1+ @1,31 (7 de 10): jugador de volumen en las tres. Contra: STVV ya tiene casi seguro el top 4 (podría gestionar).
- **Uran Bislimi** — Faltas cometidas 1+ @1.35 (local). X de n: **7 de 9** · min esperados 87 · tasa/90 1.04 · esperado 1.0 · colchón +0.50 · cumple (≥7 de 10): n<10: ≥70 % · titular probable (0,9). Historial [1, 1, 1, 1, 0, 1, 1, 3, 0]. 7 de 9 (1,1,1,1,0,1,1,3,0), 87 min, esp 1,0; Lugano necesita ganar → presión y faltas. Colchón 0,5.

**Predicción comprobable para el guion:** Sebaoui (STVV) remata a puerta ≥1; Bislimi (Lugano) comete ≥1 falta.

**Otras líneas:** Dos Santos (Lugano) remates 2+ @1,40 (6 de 8, 61 min); Pupe faltas 1+ @1,37 (6 de 10); Bazdar al arco 1+ @1,42 (6 de 10, 55 min); Papadopoulos faltas 1+ @1,47 (6 de 9).

## Candidatas con cuota 1,28–1,90, titular probable y n ≥ 4 (ordenadas por regularidad)

| Jugador | Lado | Mercado | Línea | Cuota | X de n | Min esp | Esperado | Colchón | Valores (reciente→antiguo) |
|---|---|---|---|---|---|---|---|---|---|
| Uran Bislimi | L | Faltas cometidas | 1+ | 1.35 | 7/9 | 87 | 1.0 | +0.50 | [1, 1, 1, 1, 0, 1, 1, 3, 0] |
| Daniel Dos Santos | L | Remates | 2+ | 1.40 | 6/8 | 61 | 2.12 | +0.62 | [0, 1, 2, 2, 4, 2, 3, 3] |
| Ilias Sebaoui | V | Tiros al arco | 1+ | 1.53 | 7/10 | 86 | 1.0 | +0.50 | [1, 0, 0, 0, 2, 3, 1, 1, 1, 1] |
| Ilias Sebaoui | V | Faltas cometidas | 1+ | 1.31 | 7/10 | 86 | 1.0 | +0.50 | [1, 1, 2, 3, 0, 0, 1, 1, 1, 0] |
| Ilias Sebaoui | V | Remates | 3+ | 1.67 | 7/10 | 86 | 2.8 | +0.30 | [2, 3, 1, 4, 4, 4, 3, 1, 3, 3] |
| Antonios Papadopoulos | L | Faltas cometidas | 1+ | 1.47 | 6/9 | 82 | 1.0 | +0.50 | [1, 1, 0, 2, 1, 2, 2, 0, 0] |
| Robert-Jan Vanwesemael | V | Faltas cometidas | 1+ | 1.47 | 6/9 | 71 | 0.89 | +0.39 | [1, 0, 1, 0, 1, 0, 3, 1, 1] |
| Daniel Dos Santos | L | Tiros al arco | 1+ | 1.85 | 5/8 | 61 | 1.0 | +0.50 | [0, 0, 2, 1, 2, 0, 1, 2] |
| Joedrick Pupe | V | Faltas cometidas | 1+ | 1.37 | 6/10 | 84 | 1.2 | +0.70 | [3, 2, 0, 3, 1, 0, 1, 2, 0, 0] |
| Samed Bazdar | V | Tiros al arco | 1+ | 1.42 | 6/10 | 55 | 1.1 | +0.60 | [4, 2, 0, 2, 1, 1, 1, 0, 0, 0] |
| Joedrick Pupe | V | Remates | 1+ | 1.82 | 6/10 | 84 | 0.7 | +0.20 | [1, 2, 1, 1, 0, 1, 1, 0, 0, 0] |
| Mattia Zanotti | L | Remates | 1+ | 1.60 | 4/7 | 86 | 1.29 | +0.79 | [2, 0, 1, 2, 4, 0, 0] |
| Dereck Moncada | L | Tiros al arco | 1+ | 1.45 | 4/7 | 44 | 0.71 | +0.21 | [1, 1, 2, 1, 0, 0, 0] |
| Nelson Ishiwatari | V | Remates | 2+ | 1.85 | 5/9 | 86 | 2.33 | +0.83 | [1, 3, 2, 1, 1, 2, 4, 6, 1] |
| Antonios Papadopoulos | L | Remates | 1+ | 1.75 | 5/9 | 82 | 1.22 | +0.72 | [2, 0, 1, 0, 3, 3, 2, 0, 0] |
| Shion Shinkawa | V | Tiros al arco | 1+ | 1.60 | 5/9 | 55 | 0.89 | +0.39 | [2, 1, 0, 1, 0, 2, 2, 0, 0] |
| Nathanael Mbuku | V | Tiros al arco | 1+ | 1.67 | 5/9 | 63 | 0.89 | +0.39 | [1, 1, 1, 1, 0, 0, 0, 4, 0] |
| Shion Shinkawa | V | Remates | 2+ | 1.37 | 5/9 | 55 | 1.44 | -0.06 | [2, 2, 0, 1, 2, 3, 3, 0, 0] |
| Visar Musliu | V | Faltas cometidas | 1+ | 1.53 | 4/8 | 88 | 0.75 | +0.25 | [1, 0, 1, 2, 0, 0, 0, 2] |
| Abdoulaye Sissako | V | Remates | 1+ | 1.50 | 5/10 | 87 | 0.7 | +0.20 | [1, 0, 0, 3, 0, 1, 0, 0, 1, 1] |
| Daniel Dos Santos | L | Faltas cometidas | 1+ | 1.42 | 4/8 | 61 | 0.62 | +0.12 | [0, 0, 1, 0, 1, 1, 0, 2] |
| Elias Pihlström | L | Faltas cometidas | 1+ | 1.34 | 4/8 | 31 | 0.5 | +0.00 | [1, 0, 1, 0, 1, 1, 0, 0] |
| Leo Kokubo | V | Atajadas | 3+ | 1.40 | 4/9 | 90 | 2.22 | -0.28 | [1, 4, 1, 4, 0, 1, 4, 2, 3] |
| Mattia Zanotti | L | Faltas cometidas | 2+ | 1.50 | 3/7 | 86 | 1.71 | +0.21 | [1, 2, 1, 1, 1, 2, 4] |
| Renato Steffen | L | Tiros al arco | 1+ | 1.57 | 3/7 | 54 | 0.57 | +0.07 | [1, 0, 2, 0, 0, 1, 0] |

## Límites
- Historial Sofascore de ≤10 partidos con minutos (cada uno trae 4–10); «X de n», no siempre «de 10». Faltas recibidas no se ofrecen aquí. «Entradas» = entradas totales de Sofascore (Betano usa Opta: pueden diferir). Solo los 22 probables tienen historial (regla del once). Colchón = esperado − (k − 0,5), informativo, no excluye nada. Cuotas de una sola lectura (≈ 11:33 Bogotá). Tarjeta y anota solo con cuota, no se recomiendan aquí.
