# FK Kauno Zalgiris - SC Friburgo · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Schnyder U. (ValueStats, muestra del FAQ: 20 partidos): 3.75 amarillas + 0.20 rojas por partido = 4.15 puntos Betano (3.95 tarjetas); >3.5 tarjetas 60.0 %, >4.5 40.0 %, >5.5 25.0 %; últimos 10: 4.40 tarjetas; locales 1.75 / visitantes 2.00. amarillas; penales 8 en 20. Ficha de ValueStats: partidos registrados 122. | A favor de Más moderado: Schnyder 4,15 puntos por partido (n 20; 3,75 amarillas + 0,20 rojas), >3,5 en 60 %, >4,5 en 40 %, >5,5 en 25 %; últimos 10: 4,40 tarjetas; locales 1,75 / visitantes 2,00 amarillas. 8 penales en 20. Confianza media. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FK Kauno Žalgiris (35º, 3 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff · SC Freiburg (4º, 12 pts): entre los 4 primeros; el top 8 (octavos directos) se define hoy (notas/, Sofascore 17-dic ≈ 11:37) | Mixto: Kauno (35º, 3 pts) debe sumar; Friburgo (4º, 12 pts) ya está entre los 4 primeros, no necesita ganar (flag propio). Tensión del local con un visitante tranquilo. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana SC Friburgo con p 0.84 (local 0.04 · empate 0.12 · visitante 0.84); formaciones probables Kauno 4-1-4-1 / Friburgo 4-2-3-1. Estilo por tarjetas propias: local 2.5 a favor / 2.4 que provoca; visitante 2.3 / 2.1 (solo amarillas, n 10+10) | Friburgo domina (83 %): el favorito comete menos faltas; Kauno es el que provoca y comete: a favor 2,5 (n 10), en contra 2,4. «Más tarjetas»: Kauno 1,60, Friburgo 3,95, empate 4,55: el mercado ve más tarjetas del local. |
| 4 | Marcador esperado | Modelo: Friburgo 83 %; goles esperados de la ficha 2,95; previa: Friburgo gana y marca 2+ goles (Kauno mala defensa) | En contra de Más alto: goleada probable de Friburgo reduce tensión; a favor de tarjetas de Kauno cuando va perdiendo. |
| 5 | Faltas esperadas | 23.7 (local 12.0 · visitante 11.7; ficha.faltas, n 10+10) → zona neutra (21–26) | Sin efecto (23,7: algo bajo, más cerca del límite inferior). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Cumplen: Kauno Más 1,5 (7 y 7; cuota 1,25 bajo el mínimo), Kauno Menos 3,5 (7 y 8; 1,40), Friburgo Más 1,5 (7 y 8; 1,70), Total Más 3,5 (8 y 7; 1,45). Los Menos de total no cumplen. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 4.65 → ≈ 4.84 con el ajuste de tipsters (sin verificar) | Esperado 4,65 → ≈ 4,84. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 4.93, local 2.98, visitante 1.95, 1T 1.77. Esperado ficha: total 4.65 · local 2.3 · visitante 2.35.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.91 | sin dato por tiempo | – | – | – | – | no evaluable | 0.513 | -0.019 |
| 1T | Menos | 1.5 | 1.83 | sin dato por tiempo | – | – | – | – | no evaluable | 0.486 | -0.110 |
| 1T | Menos | 2.5 | 1.3 | sin dato por tiempo | – | – | – | – | no evaluable | 0.734 | -0.046 |
| local | Mas | 1.5 | 1.25 | 2.3 | +0.80 | 7 de 10 | 7 de 10 | sin dato | SÍ | 0.800 | -0.000 |
| local | Mas | 2.5 | 1.75 | 2.3 | -0.20 | 4 de 10 | 4 de 10 | sin dato | no | 0.570 | -0.003 |
| local | Menos | 3.5 | 1.4 | 2.3 | +1.20 | 7 de 10 | 8 de 10 | sin dato | SÍ | 0.662 | -0.073 |
| total | Mas | 3.5 | 1.45 | 4.65 | +1.15 | 8 de 10 | 7 de 10 | sin dato | SÍ | 0.685 | -0.006 |
| total | Mas | 4.5 | 1.9 | 4.65 | +0.15 | 6 de 10 | 4 de 10 | sin dato | no | 0.526 | -0.001 |
| total | Menos | 4.5 | 1.85 | 4.65 | -0.15 | 4 de 10 | 6 de 10 | sin dato | no | 0.474 | -0.123 |
| total | Menos | 5.5 | 1.45 | 4.65 | +0.85 | 6 de 10 | 8 de 10 | sin dato | no | 0.629 | -0.088 |
| visitante | Mas | 1.5 | 1.7 | 2.35 | +0.85 | 7 de 10 | 8 de 10 | sin dato | SÍ | 0.573 | -0.025 |
| visitante | Menos | 2.5 | 1.34 | 2.35 | +0.15 | 7 de 10 | 5 de 10 | sin dato | no | 0.698 | -0.065 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.21 | 10 de 10 | 9 de 10 | 0.90 | 0.81 | -0.02 |
| Ambos ≥ 1 tarjetas · NO | 4.05 | 10 de 10 | 9 de 10 | 0.10 | 0.19 | -0.25 |
| Ambos ≥ 2 tarjetas · SI | 2.02 | 7 de 10 | 8 de 10 | 0.56 | 0.46 | -0.08 |
| Ambos ≥ 2 tarjetas · NO | 1.75 | 7 de 10 | 8 de 10 | 0.44 | 0.54 | -0.05 |
| Más tarjetas · local / empate / visitante | 1.6 / 4.55 / 3.95 | local > rival en 6 de 10 (empató 2) | visitante > rival en 5 de 10 (empató 2) | – | 0.40 / 0.19 / 0.41 | -0.37 / -0.13 / +0.63 |

Qué mirar: Kauno llega a ≥ 2 amarillas 7 de 10 y Friburgo 8 de 10; con Friburgo sin necesidad de ganar, el visitante podría controlar. Sin dependencia modelada.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 3,5 @ 1,45** — esperado 4,65, colchón +1,15; Kauno 8 de 10, Friburgo 7 de 10 (CUMPLE); p modelo 0.685, EV -0.006. Apoya: regularidad, árbitro 60 % > 3,5, Kauno necesita puntos y el underdog comete las faltas. Contradice: favorito 83 % puede ganar con comodidad; Friburgo no necesita ganar.
2. **Kauno tarjetas Menos 3,5 @ 1,40** — esperado 2,30, colchón +1,20; Kauno da ≤ 3 en 7 de 10 y los rivales de Friburgo reciben ≤ 3 en 8 de 10 (CUMPLE); p modelo 0.662, EV -0.073. Apoya: regularidad. Contradice: el modelo da 3,0 a Kauno (la ficha 2,3) y un underdog bajo presión suma tarjetas; va en sentido opuesto a la candidata 1 si Kauno sale muy tarjeteado: no usarlas juntas.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 y Kauno con más puntos que Friburgo (Kauno ≥ 2). Falla si el árbitro amonesta solo a Friburgo o si el partido se resuelve temprano.

## Qué depende del once (probable, no oficial)

Kauno sin Kastrati y Friburgo sin Scherhant y Matanović: sin efecto claro en tarjetas. Si Friburgo rota con el puesto casi asegurado, baja la intensidad y favorece Menos.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.