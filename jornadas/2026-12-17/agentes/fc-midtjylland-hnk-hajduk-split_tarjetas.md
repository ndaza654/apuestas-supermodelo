# FC Midtjylland - HNK Hajduk Split · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Masiyev E. (ValueStats, muestra del FAQ: 3 partidos): 5.00 amarillas + 0.33 rojas por partido = 5.66 puntos Betano (5.33 tarjetas); >3.5 tarjetas 100.0 %, >4.5 33.3 %, >5.5 33.3 %; locales 1.67 / visitantes 3.33. amarillas; penales 0 en 3. Ficha de ValueStats: partidos registrados 1. | SIN DATO FIABLE: Masiyev tiene solo 3 partidos en ValueStats (5,00 amarillas + 0,33 rojas = 5,67 puntos; >3,5 en 100 %, >4,5 en 33 %; visitantes 3,33 vs locales 1,67). El campo `amarillas_pp_total` de la ficha dice 8,0 y no cuadra con el FAQ: no se usa. Confianza muy baja (n 3 < 6 de la regla): el árbitro no sirve para decidir; se declara sin respaldo y se lee solo por equipos y contexto. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FC Midtjylland (21º, 7 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) · HNK Hajduk Split (22º, 6 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: Midtjylland (21º, 7 pts) y Hajduk (22º, 6 pts) necesitan puntos (flag propio); partido de dos que pelean el playoff. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana FC Midtjylland con p 0.66 (local 0.66 · empate 0.20 · visitante 0.14); formaciones probables Midtjylland 3-4-3 / Hajduk 4-2-3-1. Estilo por tarjetas propias: local 2.5 a favor / 1.7 que provoca; visitante 2.3 / 2.2 (solo amarillas, n 10+10) | Midtjylland domina (67 %); Hajduk lleva 6 bajas o dudas (Hadžikadunić, Bamba, Ivušić, Šotiček, Brajković y Livaja en duda). Hajduk a favor 2,3, Midtjylland 2,5 (n 10). «Más tarjetas»: Hajduk 1,65, Midtjylland 3,65, empate 4,50 (el mercado ve más tarjetas del visitante). |
| 4 | Marcador esperado | Modelo: Midtjylland 67 %; goles esperados de la ficha 3,20; previa: Midtjylland gana con portería a cero | Mixto: favorito claro del local puede liquidar; sin embargo, Hajduk necesita puntos y las ausencias lo obligan a defender. |
| 5 | Faltas esperadas | 28.07 (local 14.84 · visitante 13.23; ficha.faltas, n 10+10) → sube (≥ 26) | A favor de Más: 28,07 (≥ 26 sube), la cifra más alta de las 11; esperado de faltas del Midtjylland 14,8. |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Cumplen: Midtjylland Más 1,5 (7 y 7 de 10), Hajduk Menos 3,5 (8 y 8) y Total Menos 6,5 (10 y 7; cuota 1,26). Total Más 3,5 no cumple (6 y 7). |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 4.35 → ≈ 4.52 con el ajuste de tipsters (sin verificar) | Esperado 4,35 → ≈ 4,52. El modelo da 5,12 (por encima de la ficha): discrepancia notable. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 5.1, local 2.06, visitante 3.04, 1T 1.75. Esperado ficha: total 4.35 · local 2.35 · visitante 2.0.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.87 | sin dato por tiempo | – | – | – | – | no evaluable | 0.522 | -0.024 |
| 1T | Menos | 1.5 | 1.88 | sin dato por tiempo | – | – | – | – | no evaluable | 0.478 | -0.101 |
| 1T | Menos | 2.5 | 1.32 | sin dato por tiempo | – | – | – | – | no evaluable | 0.726 | -0.042 |
| local | Mas | 1.5 | 1.62 | 2.35 | +0.85 | 7 de 10 | 7 de 10 | sin dato | SÍ | 0.612 | -0.009 |
| local | Menos | 2.5 | 1.4 | 2.35 | +0.15 | 6 de 10 | 6 de 10 | sin dato | no | 0.667 | -0.066 |
| total | Mas | 3.5 | 1.4 | 4.35 | +0.85 | 6 de 10 | 7 de 10 | sin dato | no | 0.722 | +0.011 |
| total | Mas | 4.5 | 1.82 | 4.35 | -0.15 | 5 de 10 | 6 de 10 | sin dato | no | 0.554 | +0.009 |
| total | Menos | 4.5 | 1.93 | 4.35 | +0.15 | 5 de 10 | 4 de 10 | sin dato | no | 0.446 | -0.140 |
| total | Menos | 5.5 | 1.5 | 4.35 | +1.15 | 6 de 10 | 6 de 10 | sin dato | no | 0.605 | -0.092 |
| total | Menos | 6.5 | 1.26 | 4.35 | +2.15 | 10 de 10 | 7 de 10 | sin dato | SÍ | 0.738 | -0.070 |
| visitante | Mas | 1.5 | 1.25 | 2.0 | +0.50 | 4 de 10 | 7 de 10 | sin dato | no | 0.813 | +0.016 |
| visitante | Mas | 2.5 | 1.72 | 2.0 | -0.50 | 4 de 10 | 4 de 10 | sin dato | no | 0.581 | -0.000 |
| visitante | Menos | 3.5 | 1.42 | 2.0 | +1.50 | 8 de 10 | 8 de 10 | sin dato | SÍ | 0.646 | -0.083 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.19 | 10 de 10 | 8 de 10 | 0.80 | 0.78 | -0.07 |
| Ambos ≥ 1 tarjetas · NO | 4.35 | 10 de 10 | 8 de 10 | 0.20 | 0.22 | -0.05 |
| Ambos ≥ 2 tarjetas · SI | 1.91 | 7 de 10 | 7 de 10 | 0.49 | 0.40 | -0.23 |
| Ambos ≥ 2 tarjetas · NO | 1.83 | 7 de 10 | 7 de 10 | 0.51 | 0.60 | +0.09 |
| Más tarjetas · local / empate / visitante | 3.65 / 4.5 / 1.65 | local > rival en 5 de 10 (empató 2) | visitante > rival en 3 de 10 (empató 3) | – | 0.47 / 0.20 / 0.34 | +0.70 / -0.12 / -0.44 |

Qué mirar: ambos 7 de 10 con ≥ 2 amarillas; árbitro sin dato, así que el Sí/No depende solo de series. Sin dependencia modelada.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 3,5 @ 1,40** — esperado 4,35, colchón +0,85; Midtjylland 6 de 10, Hajduk 7 de 10 (no cumple por 1); p modelo 0.722, EV +0.011. Apoya: faltas esperadas 28, ambos necesitan puntos, media del modelo 5,12. Contradice: árbitro sin dato fiable (3 partidos); colchón corto; solo amarillas.
2. **Hajduk tarjetas Menos 3,5 @ 1,42** — esperado 2,00, colchón +1,50; los rivales de Midtjylland reciben ≤ 3 en 8 de 10 y Hajduk da ≤ 3 en 8 de 10 (CUMPLE); p modelo 0.646, EV -0.083. Apoya: regularidad. Contradice: el modelo da 3,04 al visitante (modelo y ficha discrepan), árbitro sin dato, y las bajas del Hajduk pueden desordenar su defensa. Midtjylland Más 1,5 @ 1,62 también cumple (7 y 7).

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4; Hajduk ≤ 3 puntos. Falla si hay una expulsión temprana o si sale un árbitro con más de 4 amarillas de promedio.

## Qué depende del once (probable, no oficial)

Hajduk con 6 bajas o dudas (Hadžikadunić, Bamba, Ivušić, Šotiček, Brajković, Livaja duda): sus posiciones no están en el repo; un once distinto cambia la candidata 2. Si el oficial confirma a Livaja, cambia poco; reevaluar con el oficial.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.