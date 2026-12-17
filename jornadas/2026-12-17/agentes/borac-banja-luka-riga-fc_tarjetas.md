# Borac Banja Luka - Riga FC · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Delajod W. (ValueStats, muestra del FAQ: 20 partidos): 3.05 amarillas + 0.05 rojas por partido = 3.15 puntos Betano (3.10 tarjetas); >3.5 tarjetas 40.0 %, >4.5 10.0 %, >5.5 0.0 %; últimos 10: 2.90 tarjetas; locales 1.65 / visitantes 1.40. amarillas; penales 5 en 20. Ficha de ValueStats: partidos registrados 132. | En contra de Más: Delajod 3,15 puntos en sus últimos 20 partidos (3,05 amarillas + 0,05 rojas; >3,5 en 40 %, >4,5 en 10 %, >5,5 en 0 %; últimos 10: 2,90 tarjetas; locales 1,65 / visitantes 1,40) y 3,82 en el historial largo (132 partidos, 3,58 amarillas + 0,12 rojas; ahí entra Ligue 1). A favor de Menos 5,5 y Menos 4,5; contradice el esperado de la ficha (5,17) y la media del modelo (4,99). |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FK Borac Banja Luka (30º, 3 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff · Riga FC (33º, 3 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | Mixto: dos equipos en zona baja (Borac 30º y Riga 33º, ambos con 3 puntos) que necesitan sumar: tensión a favor de Más. Pero con pocos goles previstos (previa: «menos de 2,5; solo 9 goles entre los dos en la fase») el partido puede ser cerrado y sin fricción. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana Borac Banja Luka con p 0.53 (local 0.53 · empate 0.22 · visitante 0.25); formaciones probables Borac 4-3-3 / Riga 4-2-3-1. Estilo por tarjetas propias: local 2.33 a favor / 2.33 que provoca; visitante 2.44 / 3.22 (solo amarillas, n 9+9) | Sin favorito claro (Borac 52 %, empate 23 %, Riga 25 %). Faltas esperadas: Riga 15,3 vs Borac 11,7. «Más tarjetas»: Borac 2,72, Riga 2,05 (el mercado ve más tarjetas del Riga). |
| 4 | Marcador esperado | Modelo: Borac 52 %, empate 23 %, Riga 25 %; goles esperados de la ficha 2,90; previa Flashscore: menos de 2,5 goles | A favor de Más: partido cerrado y trabado en dos equipos que deben puntuar; en contra: pocos goles sin desgaste. |
| 5 | Faltas esperadas | 27.0 (local 11.67 · visitante 15.33; ficha.faltas, n 9+9) → sube (≥ 26) | A favor de Más: 27,0 (≥ 26 sube, ficha.faltas) por Riga 15,3. Choca con el árbitro bajo: señal contradictoria. |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 9, visitante 9) | Cumple solo Riga Menos 3,5 (8/9, 7/9; cuota 1,28). Total Menos 5,5 y Más 3,5 no cumplen (4 de 9 / 5 de 9): serie corta (n = 9) y dispersa. Contexto + árbitro respaldan Menos; faltas y ficha, Más. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.17 → ≈ 5.38 con el ajuste de tipsters (sin verificar) | Esperado 5,17 → ≈ 5,38: empuja a Más, contra el árbitro. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 5.02, local 2.36, visitante 2.66, 1T 1.69. Esperado ficha: total 5.17 · local 2.78 · visitante 2.39.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.9 | sin dato por tiempo | – | – | – | – | no evaluable | 0.508 | -0.035 |
| 1T | Menos | 1.5 | 1.83 | sin dato por tiempo | – | – | – | – | no evaluable | 0.492 | -0.100 |
| 1T | Menos | 2.5 | 1.31 | sin dato por tiempo | – | – | – | – | no evaluable | 0.734 | -0.038 |
| local | Mas | 1.5 | 1.47 | 2.78 | +1.28 | 6 de 9 | 7 de 9 | sin dato | no | 0.688 | +0.012 |
| local | Menos | 2.5 | 1.55 | 2.78 | -0.28 | 6 de 9 | 4 de 9 | sin dato | no | 0.582 | -0.098 |
| total | Mas | 3.5 | 1.44 | 5.17 | +1.67 | 5 de 9 | 5 de 9 | sin dato | no | 0.707 | +0.018 |
| total | Mas | 4.5 | 1.87 | 5.17 | +0.67 | 5 de 9 | 5 de 9 | sin dato | no | 0.547 | +0.024 |
| total | Menos | 4.5 | 1.87 | 5.17 | -0.67 | 4 de 9 | 4 de 9 | sin dato | no | 0.453 | -0.154 |
| total | Menos | 5.5 | 1.47 | 5.17 | +0.33 | 6 de 9 | 4 de 9 | sin dato | no | 0.607 | -0.107 |
| total | Menos | 6.5 | 1.25 | 5.17 | +1.33 | 6 de 9 | 4 de 9 | sin dato | no | 0.740 | -0.075 |
| visitante | Mas | 1.5 | 1.34 | 2.39 | +0.89 | 8 de 9 | 5 de 9 | sin dato | no | 0.754 | +0.010 |
| visitante | Mas | 2.5 | 2.0 | 2.39 | -0.11 | 3 de 9 | 4 de 9 | sin dato | no | 0.499 | -0.001 |
| visitante | Menos | 2.5 | 1.75 | 2.39 | +0.11 | 6 de 9 | 5 de 9 | sin dato | no | 0.501 | -0.124 |
| visitante | Menos | 3.5 | 1.28 | 2.39 | +1.11 | 8 de 9 | 7 de 9 | sin dato | SÍ | 0.728 | -0.068 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.18 | 7 de 9 | 8 de 9 | 0.69 | 0.85 | +0.01 |
| Ambos ≥ 1 tarjetas · NO | 4.55 | 7 de 9 | 8 de 9 | 0.31 | 0.15 | -0.33 |
| Ambos ≥ 2 tarjetas · SI | 1.87 | 6 de 9 | 5 de 9 | 0.37 | 0.53 | -0.01 |
| Ambos ≥ 2 tarjetas · NO | 1.88 | 6 de 9 | 5 de 9 | 0.63 | 0.47 | -0.11 |
| Más tarjetas · local / empate / visitante | 2.72 / 4.05 / 2.05 | local > rival en 3 de 9 (empató 0) | visitante > rival en 1 de 9 (empató 1) | – | 0.48 / 0.18 / 0.34 | +0.30 / -0.28 / -0.29 |

Qué mirar: con un árbitro de 3,1 tarjetas por partido el «Sí ≥ 2» exige dos equipos amonestados al menos 2 veces; Borac 6 de 9 y Riga 5 de 9. Sin dependencia modelada.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Menos 5,5 @ 1,47** — esperado 5,17, colchón +0,33 (con el ajuste ×1,04 ≈ +0,12); Borac 6 de 9, Riga 4 de 9 (no cumple); p modelo 0.607, EV -0.107. Apoya: árbitro con >5,5 en 0 % de 20 partidos y 3,15 puntos de promedio, previa de pocos goles. Contradice: faltas esperadas 27, esperado de la ficha 5,17, dos equipos de zona baja; colchón mínimo. Confianza baja.
2. **Riga tarjetas Menos 3,5 @ 1,28** — esperado 2,39, colchón +1,11; los rivales de Borac reciben ≤ 3 en 8 de 9 y Riga da ≤ 3 en 7 de 9 (CUMPLE); p modelo 0.728, EV -0.068. Apoya: árbitro con 1,40 amarillas al visitante, regularidad. Contradice: Riga tuvo un partido de 7 amarillas y otro de 4 (serie de 9).

## Predicción comprobable para el `guion`

Total (puntos Betano) ≤ 5 (el promedio del árbitro es 3,15); Riga ≤ 3 puntos. Falla si hay roja o más de 5 amarillas.

## Qué depende del once (probable, no oficial)

Borac sin Juričić y Riga sin Varslavāns: efecto desconocido sobre tarjetas. Sin oficial: reevaluar solo si cambian los volantes de contención.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.