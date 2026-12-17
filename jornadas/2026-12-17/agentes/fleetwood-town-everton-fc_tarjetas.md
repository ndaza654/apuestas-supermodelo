# Fleetwood Town - Everton FC · Lectura de tarjetas

Competición: Inglaterra EFL Cup · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Ricardo R. (ValueStats, muestra del FAQ: 20 partidos): 4.05 amarillas + 0.15 rojas por partido = 4.35 puntos Betano (4.20 tarjetas); >3.5 tarjetas 45.0 %, >4.5 40.0 %, >5.5 30.0 %; últimos 10: 3.90 tarjetas; locales 2.20 / visitantes 1.85. amarillas; penales 6 en 20. Ficha de ValueStats: partidos registrados 97. | Matiz a favor de Menos: Ricardo (inglés, ValueStats, 97 partidos) 4,35 puntos por partido en los últimos 20 (4,05 amarillas + 0,15 rojas), >3,5 en 45 %, >4,5 en 40 %, >5,5 en 30 %; locales 2,20 / visitantes 1,85. **En Carabao Cup solo 3 partidos en 26/27 con 1,67 amarillas por partido** (y 1 en 25/26: 2,0): copa de ritmo bajo, n 3-4, confianza baja. Su promedio alto viene del Championship (4,56 amarillas/partido). |
| 2 | Qué se juegan | EFL Cup, ronda 27: Fleetwood Town contra Everton. Sin tabla leída (copa o fase sin clasificación en Sofascore). Partido único de eliminatoria: el que pierde queda fuera. (notas/, Sofascore 17-dic ≈ 11:37) | Sin tabla (EFL Cup, partido único: el que pierde queda fuera). Sin flags de necesidad propios; sin rotación anunciada (once oficial pendiente). El contexto no empuja a Más ni a Menos; copa a partido único y diferencia de nivel (Everton 76 %) → matiz a favor de menos tarjetas. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana Everton FC con p 0.77 (local 0.07 · empate 0.16 · visitante 0.77); formaciones probables Fleetwood 3-1-4-2 / Everton 4-2-3-1. Estilo por tarjetas propias: local 1.44 a favor / 2.0 que provoca; visitante 2.6 / 2.3 (solo amarillas, n 9+10) | Everton domina (76 %): el favorito comete menos faltas; Fleetwood es el que corre detrás. Everton a favor 2,6 (n 10) vs Fleetwood 1,44 (n 9). «Más tarjetas»: Fleetwood 1,62, Everton 4,40, empate 3,80 (el mercado ve más tarjetas del local). El modelo da a Everton solo 1,25 por partido (la ficha 2,3). |
| 4 | Marcador esperado | Modelo: Everton 76 %; goles esperados de la ficha 2,60; previa: menos de 2,5 goles (ambos con buenas defensas en esta copa) | A favor de Menos: la previa espera un partido cerrado pero el favorito de nivel superior impone; alta posibilidad de rotación de Everton (sin oficial). |
| 5 | Faltas esperadas | 21.77 (local 11.17 · visitante 10.6; ficha.faltas, n 9+10) → zona neutra (21–26) | En contra de Más: 21,77 (casi ≤ 21 baja) la cifra más baja del lote. |
| 6 | Directos / rivalidad | 1 directos: [[3.0, 1.0]]. Derbi: no | 1 directo en la ficha: Fleetwood Más 1,5, Total Más 2,5 y Everton Más 0,5 se cumplieron (1 de 1); Menos 2,5 del local y Menos 3,5 total, 0 de 1. n = 1: no pesa. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 9, visitante 10) | Cumple solo Everton Más 0,5 (9 y 10 de 10). Fleetwood Menos 2,5 (8/9, 6/10) casi cumple. Total Más 2,5 (6/9, 9/10) no cumple por el local. Serie de Fleetwood de 9 partidos. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 4.17 → ≈ 4.34 con el ajuste de tipsters (sin verificar) | Esperado 4,17 → ≈ 4,34: sin impacto. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 3.42, local 2.17, visitante 1.26, 1T 1.21. Esperado ficha: total 4.17 · local 1.87 · visitante 2.3.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 0.5 | 1.47 | sin dato por tiempo | – | – | – | – | no evaluable | 0.674 | -0.009 |
| 1T | Menos | 1.5 | 1.42 | sin dato por tiempo | – | – | – | – | no evaluable | 0.659 | -0.064 |
| local | Mas | 1.5 | 1.57 | 1.87 | +0.37 | 5 de 9 | 6 de 10 | 1 de 1 | no | 0.633 | -0.006 |
| local | Menos | 2.5 | 1.44 | 1.87 | +0.63 | 8 de 9 | 6 de 10 | 0 de 1 | no | 0.643 | -0.074 |
| total | Mas | 2.5 | 1.57 | 4.17 | +1.67 | 6 de 9 | 9 de 10 | 1 de 1 | no | 0.637 | +0.000 |
| total | Menos | 3.5 | 1.57 | 4.17 | -0.67 | 5 de 9 | 4 de 10 | 0 de 1 | no | 0.574 | -0.100 |
| total | Menos | 4.5 | 1.27 | 4.17 | +0.33 | 7 de 9 | 6 de 10 | 1 de 1 | no | 0.735 | -0.066 |
| visitante | Mas | 0.5 | 1.39 | 2.3 | +1.80 | 9 de 9 | 10 de 10 | 1 de 1 | SÍ | 0.717 | -0.003 |
| visitante | Menos | 1.5 | 1.42 | 2.3 | -0.80 | 3 de 9 | 2 de 10 | 1 de 1 | no | 0.651 | -0.075 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.53 | 7 de 9 | 10 de 10 | 0.78 | 0.76 | +0.16 |
| Ambos ≥ 1 tarjetas · NO | 2.4 | 7 de 9 | 10 de 10 | 0.22 | 0.24 | -0.43 |
| Ambos ≥ 2 tarjetas · SI | 3.6 | 5 de 9 | 8 de 10 | 0.44 | 0.37 | +0.34 |
| Ambos ≥ 2 tarjetas · NO | 1.26 | 5 de 9 | 8 de 10 | 0.56 | 0.63 | -0.21 |
| Más tarjetas · local / empate / visitante | 1.62 / 3.8 / 4.4 | local > rival en 2 de 9 (empató 4) | visitante > rival en 5 de 10 (empató 2) | – | 0.32 / 0.20 / 0.48 | -0.48 / -0.25 / +1.12 |

Qué mirar: «Ambos ≥ 1» depende de Fleetwood (7 de 9) porque Everton llega 10 de 10; «Ambos ≥ 2» Sí paga 3,60 con Fleetwood 5 de 9 y Everton 8 de 10. Sin dependencia modelada.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Everton tarjetas Más 0,5 @ 1,39** — esperado 2,30, colchón +1,80; los rivales de Fleetwood reciben ≥ 1 en 9 de 9 y Everton da ≥ 1 en 10 de 10 (CUMPLE; directos 1 de 1); p modelo 0.717, EV -0.003. Apoya: regularidad total y directo. Contradice: Everton (nivel superior) puede rotar y jugar sin choques; el modelo da 1,25 de media; Carabao con pocas tarjetas (n 3).
2. **Fleetwood tarjetas Menos 2,5 @ 1,44** — esperado 1,87, colchón +0,63; Fleetwood da ≤ 2 en 8 de 9 y los rivales de Everton reciben ≤ 2 en 6 de 10 (no cumple); p modelo 0.643, EV -0.074. Apoya: Fleetwood 1,44 a favor, faltas esperadas 21,8, copa de ritmo bajo. Contradice: el mercado «más tarjetas» pone a Fleetwood (1,62) por encima de Everton; directo 0 de 1. Total Menos 4,5 @ 1,27 queda bajo el mínimo.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≤ 4 y Everton ≥ 1 punto. Falla si el partido se calienta (Fleetwood protege su local en copa) o hay roja.

## Qué depende del once (probable, no oficial)

Fleetwood con Potter en duda y Everton sin Nørgaard: sin efecto claro en tarjetas. El mayor riesgo es la rotación de Everton (sin once oficial): cambia quién recibe tarjetas. Reevaluar con el oficial antes de usar Everton Más 0,5.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.