# Atalanta - Mjallby AIF · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Lukjancukas M. (ValueStats, muestra del FAQ: 20 partidos): 3.95 amarillas + 0.10 rojas por partido = 4.15 puntos Betano (4.05 tarjetas); >3.5 tarjetas 60.0 %, >4.5 40.0 %, >5.5 30.0 %; últimos 10: 4.40 tarjetas; locales 2.15 / visitantes 1.80. amarillas; penales 5 en 20. Ficha de ValueStats: partidos registrados 120. | Mixto: Lukjancukas 4,15 puntos por partido (n 20, ago-2025 a nov-2026; ValueStats lista 120 partidos con 4,31 de promedio en la ficha), >3,5 en 60 %, >4,5 en 40 %, >5,5 en 30 %; últimos 10: 4,40 tarjetas; locales 2,15 / visitantes 1,80 amarillas. Apoya Más 3,5; neutro para totales de 4,5 o más. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. Atalanta (6º, 10 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) · Mjällby AIF (20º, 7 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: Atalanta (6º) y Mjällby (20º) pueden entrar al top 8 con victoria; los dos necesitan ganar (flag propio). No hay derbi. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana Atalanta con p 0.88 (local 0.88 · empate 0.09 · visitante 0.04); formaciones probables Atalanta 4-2-3-1 / Mjällby 3-4-3. Estilo por tarjetas propias: local 2.0 a favor / 2.89 que provoca; visitante 1.8 / 2.8 (solo amarillas, n 9+10) | Atalanta es el favorito (88 %). Las tarjetas esperadas del modelo pesan hacia Mjällby (2,85 vs 1,62; la ficha da Atalanta 2,4 y Mjällby 2,34). Sin dato de estilo de presión en la ficha. «Más tarjetas»: Mjällby 1,50, Atalanta 5,10, empate 4,65. |
| 4 | Marcador esperado | Modelo: gana Atalanta 88 %; goles esperados de la ficha 2,80 (1,65 · 1,15); previa Flashscore: Atalanta gana la segunda parte | En contra moderado: favorito muy probable, riesgo de partido resuelto pronto; a favor: la previa dice «sin prisa al inicio y fuerte en el 2T», es decir, 1T cerrado y tarde más duro. |
| 5 | Faltas esperadas | 24.1 (local 12.2 · visitante 11.9; ficha.faltas, n 9+10) → zona neutra (21–26) | Sin efecto (24,1). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 9, visitante 10) | Total Más 2,5 cumple (7/9, 7/10; cuota 1,25 bajo el mínimo); Más 3,5 no cumple (6/9, 5/10); Mjällby Más 1,5 no cumple (6/9, 5/10) pero con colchón +0,84. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 4.74 → ≈ 4.93 con el ajuste de tipsters (sin verificar) | Esperado 4,74 → ≈ 4,93; consistente con Más 3,5. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 4.5, local 1.65, visitante 2.86, 1T 1.65. Esperado ficha: total 4.74 · local 2.4 · visitante 2.34.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 0.5 | 1.29 | sin dato por tiempo | – | – | – | – | no evaluable | 0.781 | +0.007 |
| 1T | Menos | 1.5 | 1.7 | sin dato por tiempo | – | – | – | – | no evaluable | 0.526 | -0.106 |
| local | Mas | 1.5 | 2.0 | 2.4 | +0.90 | 6 de 9 | 7 de 10 | sin dato | no | 0.484 | -0.033 |
| local | Menos | 1.5 | 1.75 | 2.4 | -0.90 | 3 de 9 | 3 de 10 | sin dato | no | 0.516 | -0.096 |
| total | Mas | 2.5 | 1.25 | 4.74 | +2.24 | 7 de 9 | 7 de 10 | sin dato | SÍ | 0.792 | -0.011 |
| total | Mas | 3.5 | 1.57 | 4.74 | +1.24 | 6 de 9 | 5 de 10 | sin dato | no | 0.629 | -0.012 |
| total | Menos | 4.5 | 1.65 | 4.74 | -0.24 | 4 de 9 | 6 de 10 | sin dato | no | 0.543 | -0.105 |
| total | Menos | 5.5 | 1.33 | 4.74 | +0.76 | 5 de 9 | 7 de 10 | sin dato | no | 0.695 | -0.075 |
| visitante | Mas | 1.5 | 1.28 | 2.34 | +0.84 | 6 de 9 | 5 de 10 | sin dato | no | 0.784 | +0.004 |
| visitante | Mas | 2.5 | 1.82 | 2.34 | -0.16 | 6 de 9 | 3 de 10 | sin dato | no | 0.540 | -0.017 |
| visitante | Menos | 2.5 | 1.93 | 2.34 | +0.16 | 3 de 9 | 7 de 10 | sin dato | no | 0.460 | -0.113 |
| visitante | Menos | 3.5 | 1.36 | 2.34 | +1.16 | 6 de 9 | 9 de 10 | sin dato | no | 0.691 | -0.061 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.29 | 9 de 9 | 8 de 10 | 0.80 | 0.82 | +0.06 |
| Ambos ≥ 1 tarjetas · NO | 3.4 | 9 de 9 | 8 de 10 | 0.20 | 0.18 | -0.39 |
| Ambos ≥ 2 tarjetas · SI | 2.4 | 6 de 9 | 5 de 10 | 0.33 | 0.47 | +0.13 |
| Ambos ≥ 2 tarjetas · NO | 1.53 | 6 de 9 | 5 de 10 | 0.67 | 0.53 | -0.19 |
| Más tarjetas · local / empate / visitante | 5.1 / 4.65 / 1.5 | local > rival en 2 de 9 (empató 2) | visitante > rival en 2 de 10 (empató 2) | – | 0.42 / 0.19 / 0.39 | +1.12 / -0.12 / -0.41 |

Qué mirar: Atalanta solo llega a ≥ 2 amarillas 6 de 9 y Mjällby 5 de 10; el modelo de totales no mide dependencia. «Más tarjetas»: el mercado ya paga a Mjällby como favorito (1,50).

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Mjällby tarjetas Más 1,5 @ 1,28** — esperado 2,34, colchón +0,84; los rivales de Atalanta reciben ≥ 2 en 6 de 9, Mjällby da ≥ 2 en 5 de 10 (no cumple); p modelo 0.784, EV +0.004. Apoya: underdog que defiende, necesita ganar, el mercado «más tarjetas» lo pone favorito (1,50). Contradice: serie propia 5 de 10 y 1,8 a favor.
2. **Tarjetas total Más 3,5 @ 1,57** — esperado 4,74, colchón +1,24; Atalanta 6 de 9, Mjällby 5 de 10 (no cumple); p modelo 0.629, EV -0.012. Apoya: árbitro 60 % > 3,5, ambos necesitan ganar, la previa ve un 2T más fuerte. Contradice: 5 de 10 del visitante y favorito del 88 % que puede liquidar. Total Más 2,5 @ 1,25 cumple (7/9 y 7/10, colchón +2,24) pero está bajo 1,28.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 y Mjällby con ≥ 2 puntos; las tarjetas llegan en el 2T (≥ 2 de las ≥ 4). Falla si Atalanta marca antes del 25′ y el partido se apaga.

## Qué depende del once (probable, no oficial)

Atalanta sin Carnesecchi (portero): sin efecto en tarjetas; si Atalanta rota con el 6º puesto en juego, cambia. Mjällby sin Stavitski y Dalsgaard: sin dato de su rol disciplinario.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.