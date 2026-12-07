# Tarjetas · Guadalajara Chivas – CF Monterrey (Liga MX, semifinal Apertura) · 6-dic-2026, inicio 21:07 Bogotá

Escrito 19:1x Bogotá. Fuentes: ficha (Sofascore, 10 + 10 + 6 directos), cuotas Betano leídas 2026-12-06 02:52 UTC (una sola lectura, sin relectura del precio ni del once), `contexto/` y `notas/` (leídos 5-dic ~23:30), modelo `informes/…_resultado.json` y `registro/lineas.csv`.

## Enfoque de mercados (tarjetas)
Betano ofrece: total 4,5 (Más 1,70 / Menos 2,07), 1T 1,5 (Más 1,78 / Menos 1,95), local 2,5 (Más 2,32 / Menos 1,57), visitante 2,5 (Más 1,75 / Menos 2,02), «ambos con N tarjetas» N=1 (Sí 1,15 / No 5,00) y N=2 (Sí 1,75 / No 2,02), y «más tarjetas que» (Chivas 3,30 · empate 4,40 · Monterrey 1,82). No hay más líneas: no se inventan.

**Límites que valen para todo lo de abajo**
- Betano cuenta puntos (amarilla 1, roja 2); la serie solo trae amarillas, así que queda POR DEBAJO de los puntos reales si hubo rojas. En líneas ajustadas (4,5; 2,5) puede pesar.
- **Árbitro: sin anunciar** (Sofascore no lo trae; no hay `arbitros/<clave>.json`). No hay promedio de tarjetas ni de faltas del árbitro y no lo invento. Es el factor que más pesa según la ficha de estrategia: toda lectura de abajo tiene confianza reducida hasta leerlo (releer ≈ 1 h antes en ValueStats; si el árbitro promedia por debajo de 4 amarillas, la señal de Más se debilita).
- Sin once publicado. Sin estadística de tarjetas por tiempo: lo de 1T no tiene ficha.
- La dependencia entre equipos (y entre patas) no está modelada en la ficha.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`, punto por punto)

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| 1 | Árbitro primero | Sin anunciar; sin promedio | **Sin dato.** Confianza baja en todo; no se puede corregir «Menos» ni «Más» con el árbitro. |
| 2 | Qué se juegan | Semifinal de playoffs, importancia alta, decisivo; no es derbi (nota); Chivas 1.º (33 pts), Monterrey 6.º (27 pts) | **A favor de Más** (tensión, protestas, faltas tácticas). Que no sea derbi lo modera. |
| 3 | Estilo / quién domina | Posesión Chivas 55,6 % (fav) y Monterrey 53,0 %; guion: domina local; el favorito comete menos faltas | **A favor** de que Monterrey reciba más que Chivas (el que defiende más comete más faltas); **en contra** de «Chivas Más». Chivas 11,7 faltas a favor, Monterrey 10,2. |
| 4 | Marcador | Guion: ritmo cerrado; modelo goles ≈ 2,4–2,6; goles Menos 3,5 en el guion | **A favor** de Más (cerrado = más tarjetas); una goleada lo rompería. |
| 5 | Faltas esperadas | 24,8 (local 12,65, visitante 12,15) | **Sin dato claro:** queda entre 21 (baja) y 26 (sube); sin empuje. |
| 6 | Directos | 6 directos, total de amarillas por partido 5, 4, 4, 5, 6, 7 → 6 de 6 con ≥ 4 y 4 de 6 con ≥ 5 | **A favor** de total Más 4,5 (4 de 6). Ambos con ≥ 2: solo 2 de 6; **en contra**. |
| 7 | Regularidad | Total > 4,5: Chivas 6 de 10, Monterrey 8 de 10 (no cumple: 6 < 7). Series por equipo abajo | Ver tablas. |
| 8 | Nivel europeo (×1,04) | No aplica (Liga MX) | **Sin dato / no aplica.** |

Además (contexto/): Chivas viene subiendo, 7,3 tarjetas de promedio en sus 3 últimos (5, 7, 10) contra 5,2 de media; Monterrey 5, 6, 8 en los suyos. El modelo da Más 4,5 al 58,8 % (mercado 55,5 %).

## Series por equipo (amarillas; cada partido [a favor, en contra]; orden: más reciente primero)
- Chivas a favor: 2,5,4,1,1,0,0,0,2,7 (media 2,2) · en contra: 3,2,6,4,4,1,4,1,2,3 (3,0) · total del partido: 5,7,10,5,5,1,4,1,4,10.
- Monterrey a favor: 3,2,2,4,3,7,3,4,2,3 (3,3) · en contra: 2,4,6,4,8,1,2,0,0,3 (3,0) · total: 5,6,8,8,11,8,5,4,2,6.
- Esperado: Chivas 2,6 · Monterrey 3,15 · **total 5,75**.

## Tabla por línea (p = modelo; EV = p·cuota − 1, informativo)

| Línea | Lado | Cuota | Esperado | Colchón | L / V (X de 10) | Directos | Cumple 7/10 | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|
| Total 4,5 | Más | 1,70 | 5,75 | +1,25 | 6 / 8 | 4 de 6 | No (local 6) | 58,8 % | −0,1 % |
| Total 4,5 | Menos | 2,07 | 5,75 | −1,25 | 4 / 2 | 2 de 6 | No | 41,3 % | −14,6 % |
| Monterrey 2,5 | Más | 1,75 | 3,15 | +0,65 | 6 / 7 | 3 de 6 | No (local 6) | 57,5 % | +0,6 % |
| Monterrey 2,5 | Menos | 2,02 | 3,15 | −0,65 | 4 / 3 | 3 de 6 | No | 42,5 % | −14,1 % |
| Chivas 2,5 | Más | 2,32 | 2,60 | +0,10 | 3 / 5 | 3 de 6 | No | 41,8 % | −3,2 % |
| Chivas 2,5 | Menos | 1,57 | 2,60 | −0,10 | 7 / 5 | 3 de 6 | No (visitante 5) | 58,3 % | −8,5 % |
| 1T 1,5 | Más | 1,78 | n/d | n/d | sin estadística por tiempo | n/d | n/d | 53,8 % | −4,3 % |
| 1T 1,5 | Menos | 1,95 | n/d | n/d | sin estadística por tiempo | n/d | n/d | 46,2 % | −9,9 % |

Qué dice cada lectura:
- **Total Más 4,5 @1,70** es la línea mejor respaldada: esperado 5,75, 8 de 10 de Monterrey, 6 de 10 de Chivas (y sus últimos 3 totales fueron 5, 7 y 10), 4 de 6 en directos, contexto de semifinal. No cumple el 7 de 10 por un partido (Chivas 6). Los puntos con roja solo suben el total real.
- **Monterrey Más 2,5 @1,75** (necesita 3+): Monterrey ≥ 3 en 7 de 10 propios y Chivas concede ≥ 3 en 6 de 10; esperado 3,15 (colchón +0,65, justo). Es la que más depende de que Chivas domine y Monterrey defienda. Cumple solo en el visitante.
- **Chivas Menos 2,5 @1,57** (7 de 10 propios de Chivas, pero 5 de 10 de Monterrey; colchón −0,1): Chivas tiene tarjetas 0–1 en 5 de sus 10 y es el favorito; pero viene subiendo (5, 7, 10 en los totales de sus últimos 3) y el esperado (2,6) queda encima de la línea. Pata débil por precio y colchón negativo.
- **1T 1,5 @1,78/1,95:** sin estadística por tiempo; solo cuota y modelo (≈ 54 %). No se puede sostener con datos.

## «Ambos con N tarjetas» (series por equipo; dependencia no modelada)
- **N=1: Sí @1,15 / No @5,00.** Chivas con ≥ 1 en 7 de 10 (3 partidos con 0), Monterrey 10 de 10; Monterrey concede ≥ 1 en 8 de 10. Sí ≈ 80–90 % frente a 87 % del precio: bajo 1,50, no sirve para BB.
- **N=2: Sí @1,75 / No @2,02.** Chivas ≥ 2 en 5 de 10; Monterrey ≥ 2 en 10 de 10; directos 2 de 6 (antes de contar lo que concede cada rival: Chivas recibe ≥ 2 en 8 de 10, Monterrey en 7 de 10). Probabilidad aproximada, mezclando lo propio y lo concedido: Chivas ≈ 6 de 10, Monterrey ≈ 9 de 10, conjunta ≈ 0,54 (Poisson con esperados 2,6 y 3,15: ≈ 0,60). Precio exige 0,57. **EV ≈ −5 % a +3 %: neutral.** El eslabón débil es Chivas ≥ 2.

## «Más tarjetas que» (@3,30 Chivas · 4,40 empate · 1,82 Monterrey; no especifica puntos o amarillas)
- Monterrey con más que su rival: 5 de 10, empate 2, menos 3. Chivas con más que su rival: 2 de 10 (empate 1, menos 7), o sea, el rival tuvo más que Chivas en 7 de 10. Esperado 3,15 contra 2,6. Mezclando ambas lecturas, Monterrey estrictamente más ≈ 50–55 %, empate ≈ 15–20 %; el precio de 1,82 implica ≈ 55 % (con margen). **EV ≈ −5 % a 0 %.** Si hay empate en puntos, cae. Apoyo de contexto: Chivas favorito y con la pelota. Contra: en directos no consta quién llevó más.

## Contexto de ESTE partido
- A favor de Más: semifinal, decisivo, Chivas 1.º contra Monterrey 6.º; guion cerrado (tarjetas tardías); Chivas subiendo.
- A favor de que las reciba Monterrey: Chivas domina (posesión 55,6 %) y Monterrey 3,3 amarillas propias de media (la más alta de las dos).
- En contra o sin dato: árbitro sin anunciar; no es derbi; no hay once; faltas esperadas 24,8 (neutral); serie solo amarillas.

## Candidatas para el BB Boost (patas ≥ 1,50 en el cupón; precio real SIN leer aquí)
1. **Tarjetas total Más 4,5 @1,70** – la más sólida de la familia (X de 10: 6 y 8; colchón +1,25; p 0,59).
2. **Monterrey Más 2,5 @1,75** – segunda (7 y 6 de 10; colchón +0,65; p 0,57). Va muy pegada a la 1: si se ponen las dos, Betano rebaja el precio por correlación y caen juntas (si hay 5+ en total y Monterrey ≥ 3, ambas). Elegir una sola.
3. **Ambos con 2 tarjetas Sí @1,75** – p ≈ 0,54–0,60; débil por Chivas ≥ 2 (5 de 10).
4. **Monterrey más tarjetas que Chivas @1,82** – p ≈ 0,50–0,55; el empate la tumba.
5. 1T Más 1,5 @1,78 – sin estadística; solo si el guion es de partido áspero desde el inicio.
Marca ≥ 1,40 sin llegar a 1,50: Chivas Menos 2,5 @1,57 (sí ≥ 1,50, pero colchón negativo).

**Qué las rompe:** un árbitro permisivo (promedio bajo de amarillas), un partido sin roces con gol temprano de Chivas y Monterrey encerrado sin disputar (pocas faltas), o una goleada. Una roja SUBE los puntos, no las rompe.

## Predicción comprobable para el `guion`
«Se reparten ≥ 5 puntos de tarjetas en 90 minutos (amarillas ≥ 5 en el feed) y Monterrey recibe ≥ 3 (más que Chivas)». Se califica con el marcador de tarjetas de Sofascore/Flashscore (amarillas; sumar rojas ×2 para Betano). Cuota base Más 4,5 @1,70 (≥ 1,35: cumple la regla del guion). Confianza media-baja: sin árbitro.
