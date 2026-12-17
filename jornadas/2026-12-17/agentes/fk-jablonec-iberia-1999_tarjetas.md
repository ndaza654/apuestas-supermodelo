# FK Jablonec - Iberia 1999 · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Stegemann S. (ValueStats, muestra del FAQ: 20 partidos): 3.70 amarillas + 0.20 rojas por partido = 4.10 puntos Betano (3.90 tarjetas); >3.5 tarjetas 50.0 %, >4.5 45.0 %, >5.5 25.0 %; últimos 10: 4.20 tarjetas; locales 2.05 / visitantes 1.65. amarillas; penales 5 en 20. Ficha de ValueStats: partidos registrados 140. | En contra de Más muy alto, neutro para 4,5: Stegemann 4,10 puntos por partido (n 20; 3,70 amarillas + 0,20 rojas), >3,5 en 50 %, >4,5 en 45 %, >5,5 en 25 %; últimos 10: 4,20 tarjetas; locales 2,05 / visitantes 1,65. Por debajo del esperado de la ficha (5,30) y del modelo (6,31). Confianza media. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FK Jablonec (23º, 5 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff · FC Iberia 1999 (27º, 4 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: dos equipos en zona baja (Jablonec 23º con 5 pts, Iberia 27º con 4 pts) que necesitan sumar; la 24ª tiene 5 pts: partido de supervivencia. Previa: partido cerrado y de pocos goles. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana FK Jablonec con p 0.76 (local 0.76 · empate 0.15 · visitante 0.08); formaciones probables Jablonec 4-1-4-1 / Iberia 4-3-3. Estilo por tarjetas propias: local 1.8 a favor / 1.6 que provoca; visitante 3.4 / 3.8 (solo amarillas, n 10+10) | Iberia es el equipo de tarjetas: 3,4 a favor y 3,8 de los rivales (n 10; hasta 6 amarillas propias y 8 del rival en un partido); Jablonec 1,8 y 1,6. «Más tarjetas»: 2,30 / 4,50 empate / 2,30 (parejo). El modelo da 3,17 y 3,14. |
| 4 | Marcador esperado | Modelo: Jablonec 77 %; goles esperados de la ficha 2,20 (el más bajo del lote); previa: ambos marcan No, partido cerrado | A favor de Más: partido cerrado y de pocos goles, dos equipos en zona baja. |
| 5 | Faltas esperadas | 27.3 (local 13.75 · visitante 13.55; ficha.faltas, n 10+10) → sube (≥ 26) | A favor de Más: 27,3 (≥ 26 sube). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Cumplen 0 líneas en total o de equipo. Jablonec Menos 3,5 (L 10 de 10, V 6 de 10) y Total Más 4,5 (L 3 de 10, V 8 de 10) no cumplen por el lado opuesto: Jablonec es de pocas tarjetas, Iberia de muchas. Es el partido con más desequilibrio entre equipos. |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.3 → ≈ 5.51 con el ajuste de tipsters (sin verificar) | Esperado 5,30 → ≈ 5,51. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 6.16, local 3.08, visitante 3.08, 1T 2.11. Esperado ficha: total 5.3 · local 2.8 · visitante 2.5.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.62 | sin dato por tiempo | – | – | – | – | no evaluable | 0.608 | -0.015 |
| 1T | Menos | 2.5 | 1.47 | sin dato por tiempo | – | – | – | – | no evaluable | 0.640 | -0.059 |
| local | Mas | 2.5 | 1.7 | 2.8 | +0.30 | 4 de 10 | 7 de 10 | sin dato | no | 0.585 | -0.005 |
| local | Menos | 3.5 | 1.44 | 2.8 | +0.70 | 10 de 10 | 6 de 10 | sin dato | no | 0.634 | -0.087 |
| total | Mas | 4.5 | 1.45 | 5.3 | +0.80 | 3 de 10 | 8 de 10 | sin dato | no | 0.690 | +0.001 |
| total | Mas | 5.5 | 1.85 | 5.3 | -0.20 | 1 de 10 | 7 de 10 | sin dato | no | 0.548 | +0.013 |
| total | Menos | 5.5 | 1.9 | 5.3 | +0.20 | 9 de 10 | 3 de 10 | sin dato | no | 0.452 | -0.140 |
| total | Menos | 6.5 | 1.52 | 5.3 | +1.20 | 9 de 10 | 3 de 10 | sin dato | no | 0.587 | -0.108 |
| total | Menos | 7.5 | 1.29 | 5.3 | +2.20 | 9 de 10 | 4 de 10 | sin dato | no | 0.710 | -0.084 |
| visitante | Mas | 2.5 | 1.7 | 2.5 | +0.00 | 1 de 10 | 6 de 10 | sin dato | no | 0.589 | +0.001 |
| visitante | Menos | 3.5 | 1.44 | 2.5 | +1.00 | 9 de 10 | 6 de 10 | sin dato | no | 0.636 | -0.084 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.09 | 8 de 10 | 9 de 10 | 0.72 | 0.86 | -0.06 |
| Ambos ≥ 1 tarjetas · NO | 6.5 | 8 de 10 | 9 de 10 | 0.28 | 0.14 | -0.10 |
| Ambos ≥ 2 tarjetas · SI | 1.47 | 6 de 10 | 9 de 10 | 0.54 | 0.55 | -0.19 |
| Ambos ≥ 2 tarjetas · NO | 2.55 | 6 de 10 | 9 de 10 | 0.46 | 0.45 | +0.15 |
| Más tarjetas · local / empate / visitante | 2.3 / 4.4 / 2.3 | local > rival en 5 de 10 (empató 1) | visitante > rival en 4 de 10 (empató 0) | – | 0.46 / 0.18 / 0.36 | +0.06 / -0.22 / -0.17 |

Qué mirar: Iberia llega a ≥ 2 amarillas 9 de 10 y Jablonec 6 de 10: el límite es Jablonec. Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Jablonec tarjetas Menos 3,5 @ 1,47** — esperado 2,80, colchón +0,70; Jablonec da ≤ 3 en 10 de 10, los rivales de Iberia reciben ≤ 3 en 6 de 10 (no cumple por el visitante); p modelo 0.634, EV -0.087. Apoya: Jablonec casi nunca llega a 4 amarillas, árbitro con locales 2,05. Contradice: el modelo da 3,17 al local (diferencia con la ficha 2,8), zona baja, Iberia provoca tarjetas.
2. **Tarjetas total Más 4,5 @ 1,40** — esperado 5,30, colchón +0,80; Jablonec 3 de 10, Iberia 8 de 10 (no cumple por el local); p modelo 0.690, EV +0.001. Apoya: Iberia, faltas esperadas 27,3, partido cerrado. Contradice: árbitro con >4,5 en solo 45 % y 4,10 puntos de promedio; Jablonec casi sin tarjetas.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 con Iberia ≥ 3 puntos y Jablonec ≤ 3. Falla si el árbitro sigue su promedio (4,1) con reparto igual.

## Qué depende del once (probable, no oficial)

Jablonec sin Milla: efecto sobre tarjetas sin dato. Iberia sin bajas; el oficial no cambia la lectura salvo cambio en la zaga o en la contención.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.