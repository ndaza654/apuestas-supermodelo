# Once Caldas – Independiente Santa Fe · estadísticas de partido (18:30 Bogotá, 6-dic-2026)

Fuentes: ficha del partido (Sofascore, 10 + 10 + 6 directos; cuotas Betano leídas 6-dic 02:52 UTC = 5-dic 21:52 Bogotá, una sola lectura), `contexto/`, `notas/`, `arbitros/` (ValueStats, leído 5-dic ~22:36). Sin onces publicados. Se leyeron `estrategias/remates_tiros_arco.md`, `tarjetas_faltas.md` y `saques_fueras.md`.

## Hallazgo principal: Betano NO ofrece líneas de estadísticas de partido aquí
En la ficha (`partido.*.lineas = []`) y en `registro/lineas.csv` de este partido no hay línea para remates, tiros al arco, faltas, fueras de juego, saques de banda ni saques de meta (total ni por equipo). Betano solo trae córners, goles, tarjetas, ambos marcan y resultado (+ 1T/2T de córners/goles/tarjetas, y jugadores sin once). No se inventa ninguna línea: abajo va solo la lectura de referencia (sin cuota, sin colchón, sin «cumple»).

## Datos de referencia (esperado de la ficha; medianas de la serie de 10)
| Stat | Esperado local / visit. / total | Mediana L (a favor / en contra) | Mediana V (a favor / en contra) | Directos (total, mediana; rango) |
|---|---|---|---|---|
| Remates | 13,1 / 12,3 / 25,4 | 13 / 10,5 | 11,5 / 10,5 | 27; 19–31 |
| Tiros al arco | 4,1 / 4,25 / 8,35 | 4,5 / 4 | 5 / 3 | 10,5; 4–12 |
| Faltas | 9,95 / 10,3 / 20,25 | 9,5 / 10,5 | 9,5 / 9,5 | 15,5; 10–28 |
| Fueras de juego (n 9) | 2,56 / 1,28 / 3,83 | 3 / 1 | 1 / 2 | 3; 2–5 |
| Saques de banda | 16,9 / 16,45 / 33,35 | 16 / 15,5 | 15 / 16,5 | 32,5; 25–42 |
| Saques de meta | 8,85 / 8,75 / 17,6 | 8 / 9 | 8 / 8 | 20; 14–24 |

## Lectura de partido (punto por punto de las fichas)

### Remates y tiros al arco (`remates_tiros_arco.md`)
1. Dominio esperado: Once Caldas ligeramente (remates 14,9 a favor, xG 1,3 vs 1,0; modelo 48/28/24) pero posesión 47,7 % (juega sin balón): **a favor de «local algo más», sin dominador claro**.
2. Necesidad de ganar: partido «decisivo» (Group A, ronda 5; Once 4.º con 4 pts, Santa Fe 3.º con 5): ambos necesitan; **sin dato** de rotación/necesidad concreta (flags en False). Neutro.
3. Rival que se encierra / concede: Santa Fe concede 11,3 remates y 3,7 al arco; Once Caldas concede 12,5 y 3,9: **ninguno concede mucho; neutro**.
4. Marcador temprano: **sin dato**; ritmo «cerrado» del guion (goles esperados 2,1) = pocos remates tras un gol.
5. Portero rival y bajas ofensivas / once oficial: **sin dato** (onces sin publicar; jugadores no se recomiendan).
6. Liga/nivel: Colombia, promedios de liga propia (Sofascore): coherentes, sin ajuste; **sin dato** para contrastar.
7. Regularidad ≥ 7 de 10: **sin línea de Betano, no hay X de 10**. Series muy dispersas (remates de Once 7–29; tiros al arco totales 2–14): inestable aunque no hay línea.
Predicción comprobable (para el `guion`): Once Caldas termina con más remates que Santa Fe (fecha: 6-dic, 18:30); referencia, no apostable (Betano no la ofrece).

### Tarjetas y faltas (`tarjetas_faltas.md`) — solo las faltas; tarjetas son de otro agente
1. Árbitro Bismark Santiago Pitalua: 4,7 amarillas + 0,25 rojas por partido en los últimos 20 (5,2 pts Betano), historial 106 partidos 5,53 amarillas; 4 penales en 20: **a favor de tarjetas altas**; para faltas, ValueStats sin cuenta: **sin dato de faltas**.
2. Qué se juegan: decisivo, no derbi: **a favor** (más tensión).
3. Estilo: ninguno es presión alta evidente; el local casi no tiene el balón (47,7 %), pero comete pocas (9,2). **Neutro**.
4. Marcador: ritmo cerrado: neutro/leve a favor de tarjetas tardías.
5. Faltas esperadas 20,25 (≤ 21 baja tarjetas): **en contra** de tarjetas, y medianas de directos aún más bajas (15,5).
6. Directos: 6 con faltas totales 10–28, mediana 15,5: **a favor de pocas faltas**.
7. Regularidad: **sin línea de faltas en Betano**, sin X de 10.
Predicción comprobable: faltas totales ≤ 22 (esperado 20,25; mediana de ambos equipos 18,5–20); referencia, sin mercado.

### Saques de meta, saques de banda y fueras de juego (`saques_fueras.md`)
- Saques de meta: sin dominador claro, total esperado 17,6 (mediana directos 20): **a favor de total normal-alto**, lo que no contradice la lección del 4-nov (solo castiga «muchos» con dominador). Dato `gk` de Sofascore, no inferido. **Sin línea de Betano**.
- Fueras de juego: Once Caldas genera 2,56 por partido (mediana 3) y Santa Fe concede 2,56; Santa Fe genera solo 1,1: **a favor de fueras del local altos y visitante bajos**; muestra n=9 (no 10) y directos n=5. Total 3,83. **Sin línea**.
- Saques de banda: **sin estrategia en el repo** (ficha lo dice); solo esperado 33,35 y medianas 32–32,5, series 24–42. **Sin línea**.
Predicción comprobable: fueras de Once Caldas > fueras de Santa Fe (esperado 2,56 vs 1,28; solo comprobable, sin mercado).

## Consecuencia para el BB Boost
Con estadísticas de partido no hay patas disponibles; los candidatos solo salen de córners, goles y tarjetas (otros agentes). De la ficha, con «cumple» en ambos: córners visitante Más 3,5 @1,62 (L 7/10, V 8/10, directos 5/6, colchón +1,4), goles local Menos 1,5 @1,62 (7/8 de 10, directos 3/6, +0,6), goles total Menos 2,5 @1,65 (7/7, directos 3/6, +0,4) y Menos 2,75 @1,50 (7/7, +0,7), goles local Más 0,5 @1,27 (bajo 1,50). Goles Menos 2,5/2,75 y local Menos 1,5 están correlacionados entre sí (una sola idea: partido cerrado); producto de 3 patas ≈ 4,3–4,4 < 5,00, así que llegar a 5,00 exige una pata de tarjetas (p. ej. total Menos 5,5 @2,12, 6/6 de 10: no cumple) y el precio real del cupón será menor que el producto. Límites: una sola lectura de cuotas, sin onces, tabla leída antes de la jornada, árbitro con 20 partidos de muestra.
