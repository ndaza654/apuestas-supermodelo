# FC Lugano - Sint-Truidense VV · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Fotias V. (ValueStats, muestra del FAQ: 20 partidos): 4.05 amarillas + 0.30 rojas por partido = 4.65 puntos Betano (4.35 tarjetas); >3.5 tarjetas 50.0 %, >4.5 40.0 %, >5.5 25.0 %; últimos 10: 4.90 tarjetas; locales 1.55 / visitantes 2.50. amarillas; penales 9 en 20. Ficha de ValueStats: partidos registrados 89. | A favor de Más moderado: Fotias 4,65 puntos por partido (n 20; 4,05 amarillas + 0,30 rojas), >3,5 en 50 %, >4,5 en 40 %, >5,5 en 25 %; últimos 10: 4,90 tarjetas; visitantes 2,50 amarillas vs 1,55 locales (favorece Más del Sint-Truiden). 9 penales en 20. Confianza media (n 20). |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FC Lugano (7º, 10 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) · Sint-Truidense VV (2º, 13 pts): entre los 4 primeros; el top 8 (octavos directos) se define hoy (notas/, Sofascore 17-dic ≈ 11:37) | Mixto: Lugano (7º, 10 pts) necesita ganar para el top 8; Sint-Truiden (2º, 13 pts) ya está entre los 4 primeros y «no necesita ganar» (flag propio). Tensión del local, algo menos del visitante. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana FC Lugano con p 0.43 (local 0.43 · empate 0.25 · visitante 0.32); formaciones probables Lugano 4-2-3-1 / Sint-Truiden 4-2-3-1. Estilo por tarjetas propias: local 2.5 a favor / 2.5 que provoca; visitante 3.1 / 2.7 (solo amarillas, n 10+10) | Partido equilibrado (Lugano 42 %, empate 25 %, Sint-Truiden 33 %). Sint-Truiden a favor 3,1 amarillas (n 10) vs Lugano 2,5; sus partidos recientes han sido bruscos (7, 6, 5 amarillas propias). «Más tarjetas»: Lugano 2,67, Sint-Truiden 2,15, empate 3,75. |
| 4 | Marcador esperado | Modelo: Lugano 42 %, empate 25 %, Sint-Truiden 33 %; goles esperados de la ficha 3,30; previa: empate (mejor defensa de la fase del visitante) | A favor de Más: partido parejo y trabado, sin goleada probable; la previa espera un empate cerrado. |
| 5 | Faltas esperadas | 24.6 (local 11.5 · visitante 13.1; ficha.faltas, n 10+10) → zona neutra (21–26) | Sin efecto (24,6); Sint-Truiden más faltoso (13,1 vs 11,5). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Cumplen: Total Más 2,5 (9 y 9 de 10), Total Más 3,5 (8 y 8) y Sint-Truiden Más 1,5 (8 y 7). Ninguna línea de Menos cumple. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.4 → ≈ 5.62 con el ajuste de tipsters (sin verificar) | Esperado 5,40 → ≈ 5,62. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 4.32, local 2.05, visitante 2.27, 1T 1.47. Esperado ficha: total 5.4 · local 2.6 · visitante 2.8.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 0.5 | 1.33 | sin dato por tiempo | – | – | – | – | no evaluable | 0.745 | -0.009 |
| 1T | Menos | 1.5 | 1.65 | sin dato por tiempo | – | – | – | – | no evaluable | 0.564 | -0.070 |
| local | Mas | 1.5 | 1.62 | 2.6 | +1.10 | 7 de 10 | 6 de 10 | sin dato | no | 0.601 | -0.027 |
| local | Menos | 2.5 | 1.4 | 2.6 | -0.10 | 5 de 10 | 4 de 10 | sin dato | no | 0.676 | -0.053 |
| total | Mas | 2.5 | 1.3 | 5.4 | +2.90 | 9 de 10 | 9 de 10 | sin dato | SÍ | 0.768 | -0.002 |
| total | Mas | 3.5 | 1.65 | 5.4 | +1.90 | 8 de 10 | 8 de 10 | sin dato | SÍ | 0.592 | -0.024 |
| total | Menos | 4.5 | 1.57 | 5.4 | -0.90 | 5 de 10 | 3 de 10 | sin dato | no | 0.584 | -0.083 |
| total | Menos | 5.5 | 1.3 | 5.4 | +0.10 | 6 de 10 | 5 de 10 | sin dato | no | 0.724 | -0.059 |
| visitante | Mas | 1.5 | 1.5 | 2.8 | +1.30 | 8 de 10 | 7 de 10 | sin dato | SÍ | 0.662 | -0.007 |
| visitante | Menos | 2.5 | 1.52 | 2.8 | -0.30 | 6 de 10 | 4 de 10 | sin dato | no | 0.614 | -0.066 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.25 | 10 de 10 | 9 de 10 | 0.90 | 0.87 | +0.09 |
| Ambos ≥ 1 tarjetas · NO | 3.7 | 10 de 10 | 9 de 10 | 0.10 | 0.13 | -0.52 |
| Ambos ≥ 2 tarjetas · SI | 2.2 | 7 de 10 | 7 de 10 | 0.49 | 0.56 | +0.24 |
| Ambos ≥ 2 tarjetas · NO | 1.62 | 7 de 10 | 7 de 10 | 0.51 | 0.44 | -0.29 |
| Más tarjetas · local / empate / visitante | 2.67 / 3.75 / 2.15 | local > rival en 4 de 10 (empató 2) | visitante > rival en 4 de 10 (empató 2) | – | 0.38 / 0.18 / 0.45 | +0.01 / -0.34 / -0.04 |

Qué mirar: ambos equipos llegan a ≥ 2 amarillas 7 de 10 veces; partido parejo (42/25/33). Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 2,5 @ 1,30** — esperado 5,40, colchón +2,90; Lugano 9 de 10, Sint-Truiden 9 de 10 (CUMPLE); p modelo 0.768, EV -0.002. Apoya: colchón alto, árbitro de 4,65, tensión del local. Contradice: nada serio; cuota justa.
2. **Sint-Truiden tarjetas Más 1,5 @ 1,50** — esperado 2,80, colchón +1,30; los rivales de Lugano reciben ≥ 2 en 8 de 10 y Sint-Truiden da ≥ 2 en 7 de 10 (CUMPLE); p modelo 0.662, EV -0.007. Apoya: árbitro con visitantes 2,50 amarillas, Sint-Truiden con 3,1 a favor; Lugano necesita ganar. Contradice: Sint-Truiden no necesita ganar. Alternativa: Total Más 3,5 @ 1,65 (cumple 8 y 8, colchón +1,90).

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 con Sint-Truiden ≥ 2 puntos y el partido sin goleada (diferencia ≤ 1). Falla si Lugano marca temprano y Sint-Truiden pierde la presión.

## Qué depende del once (probable, no oficial)

Lugano sin Grgić y con duda del portero von Ballmoos: efecto sobre tarjetas sin dato. El oficial no cambia la lectura salvo rotación del Sint-Truiden (13 puntos).

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.