# AFC Ajax - Getafe CF · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Bandic A. (ValueStats, muestra del FAQ: 12 partidos): 5.58 amarillas + 0.25 rojas por partido = 6.08 puntos Betano (5.83 tarjetas); >3.5 tarjetas 66.7 %, >4.5 58.3 %, >5.5 50.0 %; últimos 10: 5.80 tarjetas; locales 2.67 / visitantes 2.92. amarillas; penales 8 en 12. Ficha de ValueStats: partidos registrados 12. | A favor de Más: 6,08 puntos por partido, 12 partidos europeos (Champions, Conference, Nations League; confianza media, n ≥ 6) y 58 % de partidos con más de 4,5 tarjetas. En contra de Menos 5,5 y de Menos 6,5 (el promedio del árbitro está pegado a 6,5; 50 % de sus partidos tuvieron 6 o más tarjetas). Sus 2 partidos de Conference de 26/27 fueron bajos (3,0 amarillas por partido): matiz, n 2. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. AFC Ajax (10º, 9 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) · Getafe (25º, 4 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: último partido de la fase, Ajax (10º) puede entrar al top 8 con victoria y Getafe (25º) está en zona baja y necesita sumar; los dos necesitan ganar (flag propio, no del feed). Partido decisivo. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana AFC Ajax con p 0.68 (local 0.68 · empate 0.18 · visitante 0.14); formaciones probables Ajax 4-2-3-1 / Getafe 4-4-2. Estilo por tarjetas propias: local 1.7 a favor / 2.5 que provoca; visitante 3.2 / 2.7 (solo amarillas, n 10+10) | Sin dato de estilo defensivo en la ficha (solo conteos). Getafe provoca y recibe: a favor 3,2 amarillas por partido (n 10), la cifra más alta de los dos y V 8 de 10 con ≥ 2. Ajax local 1,7 a favor. Lectura: tarjetas de Getafe más que de Ajax (el favorito comete menos faltas). Cuota «más tarjetas»: Getafe 1,75, Ajax 3,20. |
| 4 | Marcador esperado | Modelo: gana Ajax 68 %; goles esperados de la ficha 2,95 (Ajax 2,15 · Getafe 0,80) | En contra moderado de Más alto: si Ajax se adelanta pronto y el partido se resuelve, baja la tensión y las tarjetas; a favor si Getafe, que necesita sumar, se desespera. Predominio del favorito = señal mixta. |
| 5 | Faltas esperadas | 24.95 (local 11.6 · visitante 13.35; ficha.faltas, n 10+10) → zona neutra (21–26) | Sin efecto (24,95: ni sube ni baja). Getafe 15,7 faltas a favor de promedio vs Ajax 10,4: refuerza que las tarjetas vengan del visitante. |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Mezcla: cumple Total Menos 6,5 (8 y 7 de 10) y Ajax Menos 3,5 (cuota 1,24, bajo el mínimo); Más 4,5 (4 y 8 de 10) y Más 3,5 (4 y 9) no cumplen porque los partidos del Ajax traen pocas tarjetas (4 de 10 con ≥ 5). Contexto y árbitro respaldan Más aunque falte el 7 de 10 del local (regla: contexto = regularidad). |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.05 → ≈ 5.25 con el ajuste de tipsters (sin verificar) | Esperado 5,05 → ≈ 5,25: refuerza Más 4,5 (colchón sube a ≈ 0,75). Sin verificar. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 5.82, local 2.54, visitante 3.28, 1T 2.0. Esperado ficha: total 5.05 · local 2.2 · visitante 2.85.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 1.5 | 1.67 | sin dato por tiempo | – | – | – | – | no evaluable | 0.586 | -0.021 |
| 1T | Menos | 2.5 | 1.42 | sin dato por tiempo | – | – | – | – | no evaluable | 0.661 | -0.061 |
| local | Mas | 1.5 | 1.39 | 2.2 | +0.70 | 3 de 10 | 8 de 10 | sin dato | no | 0.718 | -0.002 |
| local | Menos | 2.5 | 1.65 | 2.2 | +0.30 | 7 de 10 | 6 de 10 | sin dato | no | 0.545 | -0.101 |
| total | Mas | 3.5 | 1.27 | 5.05 | +1.55 | 4 de 10 | 9 de 10 | sin dato | no | 0.791 | +0.004 |
| total | Mas | 4.5 | 1.55 | 5.05 | +0.55 | 4 de 10 | 8 de 10 | sin dato | no | 0.656 | +0.017 |
| total | Mas | 5.5 | 2.0 | 5.05 | -0.45 | 4 de 10 | 5 de 10 | sin dato | no | 0.505 | +0.011 |
| total | Menos | 5.5 | 1.75 | 5.05 | +0.45 | 6 de 10 | 5 de 10 | sin dato | no | 0.494 | -0.135 |
| total | Menos | 6.5 | 1.42 | 5.05 | +1.45 | 8 de 10 | 7 de 10 | sin dato | SÍ | 0.636 | -0.097 |
| visitante | Mas | 2.5 | 1.6 | 2.85 | +0.35 | 4 de 10 | 5 de 10 | sin dato | no | 0.633 | +0.012 |
| visitante | Menos | 3.5 | 1.53 | 2.85 | +0.65 | 8 de 10 | 6 de 10 | sin dato | no | 0.591 | -0.095 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.12 | 8 de 10 | 10 de 10 | 0.80 | 0.84 | -0.06 |
| Ambos ≥ 1 tarjetas · NO | 5.6 | 8 de 10 | 10 de 10 | 0.20 | 0.16 | -0.09 |
| Ambos ≥ 2 tarjetas · SI | 1.62 | 3 de 10 | 8 de 10 | 0.24 | 0.50 | -0.19 |
| Ambos ≥ 2 tarjetas · NO | 2.22 | 3 de 10 | 8 de 10 | 0.76 | 0.50 | +0.11 |
| Más tarjetas · local / empate / visitante | 3.2 / 4.6 / 1.75 | local > rival en 3 de 10 (empató 1) | visitante > rival en 4 de 10 (empató 3) | – | 0.30 / 0.18 / 0.52 | -0.04 / -0.19 / -0.08 |

Qué mirar: la serie de Ajax es la que limita (pocas amarillas propias); el «No ≥ 2» depende de que Ajax no llegue a 2 amarillas. Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 4,5 @ 1,55** — esperado 5,05, colchón +0,55 (≈ +0,75 con el ajuste europeo); Ajax 4 de 10 (partidos del Ajax con ≥ 5), Getafe 8 de 10 (no cumple por el local); p modelo 0.656, EV +0.017. Apoya: árbitro 6,08 puntos y 58 % > 4,5, ambos necesitan ganar, Getafe provoca tarjetas. Contradice: Ajax favorito (68 %) puede cerrar el partido; la serie es solo amarillas (una roja suma a favor del Más).
2. **Getafe tarjetas Más 2,5 @ 1,60** — esperado 2,85, colchón +0,35; Getafe da ≥ 3 en 5 de 10 y los rivales de Ajax reciben ≥ 3 en 4 de 10 (no cumple); p modelo 0.633, EV +0.012. Apoya: Getafe 3,2 a favor, necesita sumar, árbitro con visitantes 2,92 amarillas vs 2,67 locales. Contradice: línea ajustada con serie baja del rival. Alternativa que sí cumple: Total Menos 6,5 @ 1,42 (8 y 7 de 10, colchón +1,45), pero choca con el árbitro (6,08 de promedio).

## Predicción comprobable para el `guion`

Total del partido (puntos Betano) ≥ 5 y Getafe con más puntos que Ajax (Getafe ≥ 3 puntos). Se falla si Ajax gana por 2+ de diferencia con pocas faltas o si el total ≤ 4.

## Qué depende del once (probable, no oficial)

Ajax sin Blind, Mokio, Dolberg y Wijndal y Getafe sin Carvajal, Djené y Mangala (duda Terrats): ausencias titulares en ambos lados, sin efecto medido en tarjetas. Una pata de Getafe depende de que el once oficial mantenga a los volantes (Serrano, Martín) del probable.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.