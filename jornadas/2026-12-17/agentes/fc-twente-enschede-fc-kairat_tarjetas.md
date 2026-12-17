# FC Twente Enschede - FC Kairat · Lectura de tarjetas

Competición: UEFA Conference League Conference League · 17-dic-2026 15:00 Bogotá · escrito ≈ 14:00 Bogotá con el once PROBABLE de Sofascore (el oficial sale ≈ 14:00 y se reevaluará). Agente `tarjetas`; estrategia leída: `estrategias/tarjetas_faltas.md`.

**Límites que valen para todo este archivo.** (1) Betano cuenta en puntos (amarilla 1, roja 2) y la serie de la ficha es de Flashscore/Sofascore con **solo amarillas**: queda por debajo de los puntos reales si hubo rojas; en líneas ajustadas (colchón < 1) puede ser decisivo. (2) No hay estadística de tarjetas por tiempo: las líneas de 1T no tienen X de 10 ni esperado propio (solo la media del modelo). (3) Del árbitro solo hay lo que trae ValueStats (muestra y fecha abajo); no se inventa nada más. (4) La dependencia entre equipos no está modelada en las series de la ficha. (5) Criterios de tipsters y medios sin resultados verificados.

## Lectura de tarjetas (cada punto de la ficha: dato leído → a favor / en contra / sin dato)

Dirección de «a favor / en contra»: se dice respecto a **más tarjetas** en el partido (a favor de Más / de Menos); donde cambia por equipo, se aclara.

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro | Kolaric P. (ValueStats, muestra del FAQ: 20 partidos): 3.80 amarillas + 0.30 rojas por partido = 4.40 puntos Betano (4.10 tarjetas); >3.5 tarjetas 60.0 %, >4.5 45.0 %, >5.5 20.0 %; últimos 10: 4.20 tarjetas; locales 1.80 / visitantes 2.00. amarillas; penales 7 en 20. Ficha de ValueStats: partidos registrados 103. | A favor de Más moderado: Kolaric 4,40 puntos por partido (n 20; 3,80 amarillas + 0,30 rojas), >3,5 en 60 %, >4,5 en 45 %, >5,5 en 20 %; últimos 10: 4,20 tarjetas; locales 1,80 / visitantes 2,00 amarillas; 7 penales en 20. Confianza media. |
| 2 | Qué se juegan | Conference League 26/27, jornada 6 de 6 (última de la fase de liga, los 18 partidos a las 15:00 Bogotá): 1º–8º octavos directos, 9º–24º playoff, 25º–36º eliminados. FC Twente (12º, 9 pts): puede entrar al top 8 con victoria (el 8º tiene 10 pts antes de jugar) · FC Kairat Almaty (24º, 5 pts): zona baja (la 24ª tiene 5 pts antes de jugar), necesita sumar para el playoff (notas/, Sofascore 17-dic ≈ 11:37) | A favor de Más: Twente (12º, 9 pts) puede entrar al top 8 con victoria; Kairat (24º, 5 pts) debe sumar. Los dos necesitan ganar (flag propio). |
| 3 | Estilo / quién domina | Modelo (informes/…_resultado.json): gana FC Twente Enschede con p 0.86 (local 0.86 · empate 0.09 · visitante 0.04); formaciones probables Twente 4-2-3-1 / Kairat 4-3-2-1. Estilo por tarjetas propias: local 2.7 a favor / 4.3 que provoca; visitante 2.4 / 1.9 (solo amarillas, n 10+10) | Twente domina (86 %); los rivales de Twente reciben 4,3 amarillas por partido (n 10), mucho más que Kairat 1,9 de sus rivales. Twente a favor 2,7, Kairat 2,4. «Más tarjetas»: Kairat 1,47, Twente 5,50, empate 4,75 (el mercado ve más tarjetas del visitante). |
| 4 | Marcador esperado | Modelo: Twente 86 %; goles esperados de la ficha 3,00; previa: victoria local de Twente | En contra moderado de Más alto: favorito muy probable; a favor porque los rivales de Twente suelen terminar con muchas tarjetas. |
| 5 | Faltas esperadas | 24.3 (local 12.75 · visitante 11.55; ficha.faltas, n 10+10) → zona neutra (21–26) | Sin efecto (24,3). |
| 6 | Directos / rivalidad | sin directos en la ficha (n = 0). Derbi: no | Sin dato (n = 0). No es derbi. |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla de líneas y bloque de «ambos con N / más que» (n local 10, visitante 10) | Cumplen Total Más 2,5 (10 y 9 de 10) y Total Más 3,5 (10 y 8): regularidad muy alta. Kairat Más 1,5 (cuota 1,27) no cumple (V 6 de 10). |
| 8 | Nivel europeo (amarillas ×1,04) | Esperado total de la ficha 5.65 → ≈ 5.88 con el ajuste de tipsters (sin verificar) | Esperado 5,65 → ≈ 5,88; ficha y modelo coinciden con el árbitro (4,4). |

## Líneas de tarjetas de Betano (cuota 1,25–2,00; las de cuarto no se muestran; las de 1T sin estadística por tiempo)

Esperado = (tarjetas a favor propias + las que recibe el rival)/2 por equipo, total = suma (ficha, solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos), informativo. L / V / D = en cuántos de los últimos n partidos de local / visitante (cualquier sede) y directos se cumplió la línea. p y EV = modelo (`informes/…_resultado.json`): EV = p·cuota − 1, se informa, no decide. Media del modelo (puntos): total 4.54, local 1.6, visitante 2.93, 1T 1.68. Esperado ficha: total 5.65 · local 2.3 · visitante 3.35.

| Ámbito | Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T | Mas | 0.5 | 1.29 | sin dato por tiempo | – | – | – | – | no evaluable | 0.785 | +0.013 |
| 1T | Menos | 1.5 | 1.7 | sin dato por tiempo | – | – | – | – | no evaluable | 0.524 | -0.109 |
| local | Menos | 1.5 | 1.72 | 2.3 | -0.80 | 3 de 10 | 4 de 10 | sin dato | no | 0.529 | -0.090 |
| total | Mas | 2.5 | 1.25 | 5.65 | +3.15 | 10 de 10 | 9 de 10 | sin dato | SÍ | 0.793 | -0.009 |
| total | Mas | 3.5 | 1.57 | 5.65 | +2.15 | 10 de 10 | 8 de 10 | sin dato | SÍ | 0.635 | -0.004 |
| total | Menos | 4.5 | 1.65 | 5.65 | -1.15 | 1 de 10 | 6 de 10 | sin dato | no | 0.537 | -0.114 |
| total | Menos | 5.5 | 1.33 | 5.65 | -0.15 | 5 de 10 | 8 de 10 | sin dato | no | 0.690 | -0.082 |
| visitante | Mas | 1.5 | 1.27 | 3.35 | +1.85 | 10 de 10 | 6 de 10 | sin dato | no | 0.791 | +0.004 |
| visitante | Mas | 2.5 | 1.78 | 3.35 | +0.85 | 10 de 10 | 5 de 10 | sin dato | no | 0.553 | -0.016 |
| visitante | Menos | 2.5 | 1.95 | 3.35 | -0.85 | 0 de 10 | 5 de 10 | sin dato | no | 0.447 | -0.128 |
| visitante | Menos | 3.5 | 1.38 | 3.35 | +0.15 | 4 de 10 | 6 de 10 | sin dato | no | 0.670 | -0.075 |

(Líneas por debajo de 1,25 o por encima de 2,00 existen en la ficha y no se listan aquí; la línea de 1,25–1,27 queda por debajo del mínimo de 1,28 del mini BB.)

## «Ambos con N tarjetas» y «equipo con más tarjetas»

Cálculo: (a) empírico = en cuántos de los últimos n partidos de cada equipo recibió ≥ N amarillas (serie propia), producto de las dos frecuencias; (b) Poisson independiente con el esperado de cada equipo. **La dependencia entre equipos no está modelada**: son series de partidos distintos, solo una referencia. EV = p·cuota − 1, informativo; un EV de Poisson fuera de ±0,30 es casi siempre un artefacto del esperado de la ficha (que a veces no coincide con el modelo ni con lo que paga el mercado), no una ventaja.

| Mercado | Cuota Betano | Local (series) | Visitante (series) | p empírica | p Poisson | EV (Poisson) |
|---|---|---|---|---|---|---|
| Ambos ≥ 1 tarjetas · SI | 1.3 | 10 de 10 | 9 de 10 | 0.90 | 0.87 | +0.13 |
| Ambos ≥ 1 tarjetas · NO | 3.3 | 10 de 10 | 9 de 10 | 0.10 | 0.13 | -0.56 |
| Ambos ≥ 2 tarjetas · SI | 2.42 | 7 de 10 | 6 de 10 | 0.42 | 0.57 | +0.37 |
| Ambos ≥ 2 tarjetas · NO | 1.52 | 7 de 10 | 6 de 10 | 0.58 | 0.43 | -0.34 |
| Más tarjetas · local / empate / visitante | 5.5 / 4.75 / 1.47 | local > rival en 2 de 10 (empató 0) | visitante > rival en 5 de 10 (empató 1) | – | 0.25 / 0.16 / 0.59 | +0.40 / -0.25 / -0.13 |

Qué mirar: Twente llega a ≥ 2 amarillas 7 de 10 veces y Kairat 6 de 10. Sin dependencia modelada entre equipos.

## Las 2 mejores candidatas de tarjetas para el mini BB (una sola pata de tarjetas por combo)

1. **Tarjetas total Más 3,5 @ 1,57** — esperado 5,65, colchón +2,15; Twente 10 de 10, Kairat 8 de 10 (CUMPLE); p modelo 0.635, EV -0.004. Apoya: regularidad muy alta, ambos necesitan ganar, árbitro >3,5 en 60 %. Contradice: favorito 86 % puede liquidar y apagar el partido; 5 bajas de Twente. Mejor línea de tarjetas del lote por regularidad + contexto.
2. **Kairat tarjetas Más 2,5 @ 1,78** — esperado 3,35, colchón +0,85; los rivales de Twente reciben ≥ 3 en 10 de 10 y Kairat da ≥ 3 en 5 de 10 (no cumple); p modelo 0.553, EV -0.016. Cuota fuera del rango 1,30–1,60: solo como alternativa. Apoya: underdog, rivales de Twente muy tarjeteados (4,3 de promedio), «más tarjetas» Kairat 1,47. Contradice: Kairat da 2,4 a favor y 5 de 10. Total Más 2,5 @ 1,25 cumple (10 y 9) pero está bajo 1,28.

## Predicción comprobable para el `guion`

Total (puntos Betano) ≥ 4 y Kairat con más puntos que Twente (Kairat ≥ 3). Falla si Twente marca pronto y el partido se resuelve sin choques.

## Qué depende del once (probable, no oficial)

Twente sin Weghorst, Adelgaard, van Rooij, Nijstad y Van den Belt (5 bajas; posiciones no están en el repo): el oficial puede cambiar la línea defensiva y el ritmo local. Kairat sin Jorginho: sin efecto claro.

## Fuentes y hora

`fichas/ficha_<clave>.json` (clave `tarjetas`, `partido.faltas`), `informes/<clave>_resultado.json` (`medias`, `lineas`), `betano/<clave>.json` (`unicos`: `ambos_n_tarjetas`, `mas_que`; cuotas leídas el 17-dic, hora sin registrar en el archivo), `arbitros/<clave>.json` (ValueStats, leído 17-dic ≈ 11:44 Bogotá), `notas/<clave>.json` y `alineaciones_sofascore/<clave>.json` (probables, 16:37 UTC = 11:37 Bogotá). Cuotas: una sola lectura, sin relectura.