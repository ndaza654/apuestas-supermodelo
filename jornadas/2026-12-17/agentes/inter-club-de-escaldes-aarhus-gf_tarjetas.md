# Inter Club de Escaldes - Aarhus GF · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Stary D. (ValueStats, muestra del FAQ: 20 partidos): 4.20 amarillas + 0.20 rojas por partido = 4.60 puntos Betano (4.40 tarjetas); >3.5 tarjetas 60.0 %, >4.5 50.0 %, >5.5 25.0 %; últimos 10: 3.40 tarjetas; locales 1.80 / visitantes 2.40. amarillas; penales 9 en 20. Ficha de ValueStats: partidos registrados 113. | A favor de Más moderado: Stary 4,60 puntos por partido (n 20; 4,20 amarillas + 0,20 rojas), >3,5 en 60 %, >4,5 en 50 %, >5,5 en 25 %; **pero** últimos 10: 3,40 tarjetas (baja el promedio reciente); visitantes 2,40 vs locales 1,80; 9 penales en 20. Confianza media-baja por la caída de los últimos 10. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. Inter Club d'Escaldes (32º, 3 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff · AGF (14º, 8 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: Escaldes (32º, 3 pts) debe sumar y Aarhus (14º, 8 pts) puede entrar al top 8 con victoria; los dos necesitan ganar (flag propio). Aarhus es un gran favorito sobre papel. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana Aarhus GF con p 0.76 (local 0.09 · empate 0.15 · visitante 0.76); formaciones probables Inter d'Escaldes 4-3-3 / Aarhus 5-3-2. Estilo por tarjetas propias: local 3.0 a favor / 3.7 que provoca; visitante 1.33 / 2.33 (solo amarillas, n 10+9) | Escaldes es el equipo de tarjetas (3,0 a favor y 3,7 en contra, n 10); Aarhus 1,33 a favor (n 9), con 5 porterías a cero en 9 (previa). Aarhus 5-3-2 de contención y Escaldes necesita ir arriba. «Más tarjetas»: 2,35 / empate 4,10 / 2,35: el mercado lo ve parejo. |
| 4 | Marcador esperado | Modelo: Aarhus 75 %; goles esperados de la ficha 2,85; previa: Aarhus gana sin recibir gol | En contra moderado: Aarhus favorito domina; a favor: el underdog sin recursos entra con tarjetas. |
| 5 | Faltas esperadas | 25.0 (local 12.7 · visitante 12.3; ficha.faltas, n 10+9) → zona neutra (21–26) | Sin efecto (25,0). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 9) | Cumplen: Escaldes Más 1,5 (7 de 10 y 8 de 9; 1,35) y Escaldes Menos 3,5 (7 de 10 y 8 de 9; 1,28). Total Más 3,5 no cumple por Aarhus (6 de 9). Aarhus Menos 3,5 (cuota 1,28) es 4 de 10 y 9 de 9 (no cumple). |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.18 → ≈ 5.39 con el ajuste de tipsters (sin verificar) | Esperado 5,18 → ≈ 5,39. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 5.24, local 2.63, visitante 2.62, 1T 1.81. Esperado ficha: total 5.18 · local 2.67 · visitante 2.52.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.82 | sin dato por tiempo | – | – | – | – | no evaluable | 0.532 | -0.032 |
| 1T | Menos | 1.5 | 1.93 | sin dato por tiempo | – | – | – | – | no evaluable | 0.468 | -0.097 |
| 1T | Menos | 2.5 | 1.35 | sin dato por tiempo | – | – | – | – | no evaluable | 0.714 | -0.036 |
| local | Mas | 1.5 | 1.35 | 2.67 | +1.17 | 7 de 10 | 8 de 9 | sin dato | SÍ | 0.742 | +0.001 |
| local | Menos | 2.5 | 1.72 | 2.67 | -0.17 | 3 de 10 | 5 de 9 | sin dato | no | 0.513 | -0.117 |
| local | Menos | 3.5 | 1.28 | 2.67 | +0.83 | 7 de 10 | 8 de 9 | sin dato | SÍ | 0.737 | -0.057 |
| total | Mas | 3.5 | 1.38 | 5.18 | +1.68 | 9 de 10 | 6 de 9 | sin dato | no | 0.730 | +0.007 |
| total | Mas | 4.5 | 1.75 | 5.18 | +0.68 | 9 de 10 | 2 de 9 | sin dato | no | 0.575 | +0.006 |
| total | Menos | 5.5 | 1.55 | 5.18 | +0.32 | 3 de 10 | 9 de 9 | sin dato | no | 0.579 | -0.102 |
| total | Menos | 6.5 | 1.3 | 5.18 | +1.32 | 4 de 10 | 9 de 9 | sin dato | no | 0.711 | -0.076 |
| visitante | Mas | 1.5 | 1.35 | 2.52 | +1.02 | 9 de 10 | 4 de 9 | sin dato | no | 0.737 | -0.005 |
| visitante | Menos | 2.5 | 1.72 | 2.52 | -0.02 | 4 de 10 | 8 de 9 | sin dato | no | 0.518 | -0.109 |
| visitante | Menos | 3.5 | 1.28 | 2.52 | +0.98 | 4 de 10 | 9 de 9 | sin dato | no | 0.738 | -0.056 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.15 | 10 de 10 | 7 de 9 | 0.78 | 0.86 | -0.02 |
| Ambos ≥ 1 tarjetas · NO | 5.0 | 10 de 10 | 7 de 9 | 0.22 | 0.14 | -0.28 |
| Ambos ≥ 2 tarjetas · SI | 1.72 | 7 de 10 | 4 de 9 | 0.31 | 0.53 | -0.08 |
| Ambos ≥ 2 tarjetas · NO | 2.05 | 7 de 10 | 4 de 9 | 0.69 | 0.47 | -0.05 |
| Más tarjetas · local / empate / visitante | 2.35 / 4.1 / 2.35 | local > rival en 4 de 10 (empató 2) | visitante > rival en 2 de 9 (empató 2) | – | 0.44 / 0.18 / 0.38 | +0.02 / -0.26 / -0.10 |

Qué mirar: Escaldes llega a ≥ 2 amarillas 7 de 10 y Aarhus 4 de 9: el límite es Aarhus; Escaldes tuvo ≥ 3 amarillas propias en 7 de 10. Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Escaldes tarjetas Más 1,5 @ 1,35** — esperado 2,67, colchón +1,17; Escaldes da ≥ 2 en 7 de 10 y los rivales de Aarhus reciben ≥ 2 en 8 de 9 (CUMPLE); p modelo 0.742, EV +0.001. Apoya: regularidad, necesita puntos, defiende ante favorito, 3,0 amarillas a favor. Contradice: árbitro con locales 1,80 y últimos 10 de 3,4 tarjetas.
2. **Tarjetas total Más 3,5 @ 1,38** — esperado 5,18, colchón +1,68; Escaldes 9 de 10, Aarhus 6 de 9 (no cumple por el visitante); p modelo 0.730, EV +0.007. Apoya: Escaldes provoca 3,7 y da 3,0, árbitro >3,5 en 60 %. Contradice: Aarhus da solo 1,33, previa de portería a cero (partido controlado), últimos 10 del árbitro 3,4. Reverso de seguridad: Escaldes Menos 3,5 @ 1,28 (cumple 7/10 y 8/9).

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 y Escaldes ≥ 2 puntos. Falla si Aarhus marca temprano y el árbitro sigue el promedio de sus últimos 10 (3,4).

## Qué depende del once (probable, no oficial)

Aarhus con 4 bajas (Grétarsson, Tingager, Hansen, Poulsen; posiciones no están en el repo) y 5-3-2: puede cambiar la defensa; Escaldes sin bajas. Si el oficial cambia el once de Aarhus, la pata de Escaldes no cambia; la del total sí.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.