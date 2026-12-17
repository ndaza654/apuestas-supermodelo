# AS Mónaco - Lincoln Red Imps FC · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Reitala O. (ValueStats, muestra del FAQ: 20 partidos): 3.30 amarillas + 0.25 rojas por partido = 3.80 puntos Betano (3.55 tarjetas); >3.5 tarjetas 50.0 %, >4.5 15.0 %, >5.5 5.0 %; últimos 10: 3.70 tarjetas; locales 1.45 / visitantes 1.85. amarillas; penales 8 en 20. Ficha de ValueStats: partidos registrados 70. | En contra de Más alto: Reitala 3,80 puntos por partido (n 20, 16-may a 5-nov 2026; la muestra mezcla ligas, incluida la Veikkausliiga con 22 partidos en 2026 en su ficha), >3,5 tarjetas solo 50 %, >4,5 solo 15 %, >5,5 solo 5 %. Apoya Más 2,5 y contradice totales altos. Confianza media (en Conference 26/27 solo 2 partidos: 3,5 amarillas). |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. AS Monaco (1º, 13 pts): entre los 4 primeros; el top 8 (octavos directos) se define hoy · Lincoln Red Imps (34º, 3 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | Mixto: Mónaco (1º, 13 pts) está entre los cuatro primeros y el top 8 se define hoy; no necesita ganar con urgencia (flag propio). Lincoln (34º) debe sumar. A favor de tarjetas del Lincoln (necesita sumar y defiende), en contra de más tensión total. |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana AS Mónaco con p 0.96 (local 0.96 · empate 0.03 · visitante 0.01); formaciones probables Mónaco 3-4-2-1 / Lincoln 4-4-1-1. Estilo por tarjetas propias: local 1.89 a favor / 2.33 que provoca; visitante 1.8 / 3.0 (solo amarillas, n 9+10) | Mónaco domina (96 % modelo): el favorito comete menos faltas; Lincoln absorbe y comete las faltas tácticas. Lincoln a favor 1,8 amarillas y recibe 3,0 en sus partidos (n 10): sus partidos son cardos en contra. Cuota «más tarjetas»: Lincoln 1,75, Mónaco 3,50. |
| 4 | Marcador esperado | Modelo: gana Mónaco 96 %; goles esperados de la ficha 3,15 (Mónaco 1,30 · Lincoln 1,85, dato raro: el modelo da 96 % a Mónaco) | En contra de Más alto: goleada probable del favorito, partido sin tensión tardía. A favor de Más 2,5 (mínimo) porque el underdog suma amarillas igual. |
| 5 | Faltas esperadas | 25.85 (local 13.8 · visitante 12.05; ficha.faltas, n 9+10) → zona neutra (21–26) | Sin efecto (25,85, zona neutra, a un paso de 26). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 9, visitante 10) | Cumple Total Más 2,5 (7/9 y 9/10), Lincoln Menos 2,5 y 3,5 (7/9 y 7/10; 8/9 y 10/10); Mónaco n = 9 (serie corta). Más 3,5 no cumple (5/9 y 7/10). |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 4.51 → ≈ 4.69 con el ajuste de tipsters (sin verificar) | Esperado 4,51 → ≈ 4,69; pero el árbitro promedia 3,8 puntos: el ajuste de tipsters no mueve la conclusión. |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 4.5, local 2.0, visitante 2.51, 1T 1.77. Esperado ficha: total 4.51 · local 2.44 · visitante 2.07.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 0.5 | 1.32 | sin dato por tiempo | – | – | – | – | no evaluable | 0.785 | +0.037 |
| 1T | Menos | 1.5 | 1.67 | sin dato por tiempo | – | – | – | – | no evaluable | 0.508 | -0.151 |
| local | Mas | 1.5 | 1.7 | 2.44 | +0.94 | 5 de 9 | 9 de 10 | sin dato | no | 0.581 | -0.013 |
| local | Menos | 2.5 | 1.34 | 2.44 | +0.06 | 7 de 9 | 2 de 10 | sin dato | no | 0.691 | -0.075 |
| total | Mas | 2.5 | 1.28 | 4.51 | +2.01 | 7 de 9 | 9 de 10 | sin dato | SÍ | 0.783 | +0.002 |
| total | Mas | 3.5 | 1.62 | 4.51 | +1.01 | 5 de 9 | 7 de 10 | sin dato | no | 0.624 | +0.011 |
| total | Menos | 4.5 | 1.6 | 4.51 | -0.01 | 6 de 9 | 4 de 10 | sin dato | no | 0.553 | -0.115 |
| total | Menos | 5.5 | 1.31 | 4.51 | +0.99 | 7 de 9 | 6 de 10 | sin dato | no | 0.700 | -0.083 |
| visitante | Mas | 1.5 | 1.42 | 2.07 | +0.57 | 7 de 9 | 6 de 10 | sin dato | no | 0.715 | +0.015 |
| visitante | Menos | 2.5 | 1.62 | 2.07 | +0.43 | 7 de 9 | 7 de 10 | sin dato | SÍ | 0.553 | -0.105 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.25 | 9 de 9 | 9 de 10 | 0.90 | 0.80 | -0.00 |
| Ambos ≥ 1 tarjetas · NO | 3.7 | 9 de 9 | 9 de 10 | 0.10 | 0.20 | -0.25 |
| Ambos ≥ 2 tarjetas · SI | 2.22 | 5 de 9 | 6 de 10 | 0.33 | 0.43 | -0.05 |
| Ambos ≥ 2 tarjetas · NO | 1.62 | 5 de 9 | 6 de 10 | 0.67 | 0.57 | -0.07 |
| Más tarjetas · local / empate / visitante | 3.1 / 3.95 / 1.9 | local > rival en 1 de 9 (empató 4) | visitante > rival en 1 de 10 (empató 1) | – | 0.47 / 0.19 / 0.34 | +0.46 / -0.24 / -0.36 |

Qué mirar: el árbitro promedia 1,85 amarillas al visitante y 1,45 al local; con favorito del 96 % el «Sí ≥ 2» exige que Mónaco también llegue a 2 (5 de 9). Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 2,5 @ 1,28** — esperado 4,51, colchón +2,01; Mónaco 7 de 9, Lincoln 9 de 10 (CUMPLE); p modelo 0.783, EV +0.002. Apoya: colchón alto, regularidad, árbitro de 3,8 puntos por partido (>3,5 en 50 %), el underdog suma. Contradice: nada serio; es línea de seguridad con cuota justa. Está justo en el mínimo de 1,28.
2. **Lincoln tarjetas Más 1,5 @ 1,37** — esperado 2,07, colchón +0,57; los rivales de Mónaco reciben ≥ 2 en 7 de 9, Lincoln da ≥ 2 en 6 de 10 (no cumple por 1); p modelo 0.715, EV +0.015. Apoya: Lincoln es el que defiende, árbitro con visitantes 1,85 amarillas, el mercado «más tarjetas» lo pone favorito (1,75). Contradice: Lincoln da solo 1,8 a favor (cerca de la línea) y el árbitro tiene promedio bajo.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 3 y Lincoln con ≥ 2 puntos; Mónaco con ≤ 2. Falla si el árbitro no amonesta (Reitala promedia 1,85 amarillas al visitante).

## Qué depende del once (probable, no oficial)

Mónaco sin Brunner y Vanderson: sin efecto claro sobre tarjetas. Si Mónaco rota (no hay once oficial), baja el ritmo del favorito. Las patas de Lincoln no dependen de un jugador concreto.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.