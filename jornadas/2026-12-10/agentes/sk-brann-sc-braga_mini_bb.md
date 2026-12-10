# Mini BB · SK Brann – SC Braga (Conference League, jornada 5 de 6) · jueves 10-dic 12:45 Bogotá

## Con onces oficiales (11:48 Bogotá) — SE MANTIENE «no se arma»
Fuente: `onces_oficiales_1150.md` (Sofascore `confirmed`). Cambios: **Brann** entra Dragsnes, sale Knudsen (ausentes igual: Kjartansson, Tronstad, Pedersen). **Braga** pasa de 4-2-3-1 a **4-3-3**: entran Barcia, Bajrami, Tıknaz y Horta; salen Víctor Gómez, Lagerbielke, Gorby y Dorgeles.
- **Córners total Menos 11.5 — sin efecto / a favor leve:** Braga pierde sus dos vías por banda (Gómez y Dorgeles); menos centros, pero sigue dominando. Única pata que cumple.
- **Tarjetas total Más 2.5 — sin efecto:** Brann casi igual, sin Tronstad; no hay árbitro leído.
- **Remates Braga Más 14.5 — en contra leve:** sale Dorgeles (21 remates en 474 min en el historial, el de mayor ritmo) y entra Horta; el ataque (Pau Víctor, Navarro, Gabriel Martínez) sigue. Más ajustado, p no recalculada (el modelo no lee onces).
- Conclusión: el conjunto (Brann 3/8 · Braga 6/9) no cambia, sigue habiendo una sola pata con «cumple» y no hay precio real: **no se arma**. Los 4 nuevos titulares de Braga no tienen historial guardado.
---


**Veredicto: NO SE ARMA como mini BB «cuota27» decente.** Solo 1 pata del partido cumple 7 de 10 en ambos equipos (córners total Menos 11.5 @1,31) y no hay ningún trío con «cumple» en `cand3` (`n_patas_cumple = 1`, `trios = []`). Abajo va el **mejor trío posible armado con casi-cumple**, declarando lo que le falta. Calidad: **floja**. **No hay `precio_real` leído** (ningún trío de Brann está en `cand3`); el precio mostrado es solo el producto de las cuotas del catálogo de las 11:13 Bogotá, un techo, no un precio de cupón.

Lectura: catálogo Betano 11:11–11:13 Bogotá (`catalogo_1245.json`), ficha de las 21:55 del 9-dic, once PROBABLE de Sofascore (leído ≈ 22:00 del 9-dic, sin oficial). Criterios de tipsters sin resultados verificados; tarjetas: la serie solo trae amarillas (Betano cuenta puntos).

## Combo (mejor trío posible, no recomendado como tal)
Orden de ids: [10960633059, 10986755674, 10986757443]

| # | Mercado · línea · cuota | X/10 Brann · Braga (L·V) | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|
| 1 | Córners total **Menos 11.5** @1,31 | 7/9 · 7/9 (**cumple**) | 0 | 9,61 | +1,89 | 0,73 | regularidad (contexto neutro) |
| 2 | Tarjetas total **Más 2.5** @1,34 (amarillas) | 6/8 · 9/9 (**no cumple**: Brann 6 de 8) | 0 | 5,03 | +2,53 | 0,72 | regularidad parcial + contexto |
| 3 | Remates Braga **Más 14.5** @1,57 | 6/9 · 8/9 (**no cumple**: Brann concede ≥15 en 6 de 9) | 0 | 17,83 | +3,33 | 0,59 | contexto + regularidad parcial |

- Series de 9 (no 10) por faltantes de Sofascore (Grorud y Vitória SC sin estadísticas); tarjetas de Brann 8.
- Producto de cuotas del catálogo: 1,31 × 1,34 × 1,57 = **2,76** (techo; precio real **no leído**). 1/producto = 0,363.
- **p del modelo conjunta 0,291** (p_stress 0,266) frente a 0,363 que exige 2,76 → 80 % justo en el límite del «precio bajo» (<80 %). Si Betano paga menos que el producto (córners Menos y remates Más se mueven en sentido contrario), queda peor.

## «X de 10 conjunto» (`bb_conjunto.py`)
**SK Brann 3 de 8 · SC Braga 6 de 9.** Brann por debajo de 5 → **floja**. Pares: córners+remates 5/9 y 6/9; córners+tarjetas 4/8 y 7/9; tarjetas+remates 4/8 y 8/9. Ninguna variante de tres patas con familias distintas sube de 4/8 en Brann (probé 10 combinaciones con casi-cumple).

## Lectura del partido
- **Qué se juega:** Brann 13º (7 pts, 8-7) y Braga 10º (7 pts, 6-3), ambos en zona de playoff (9–24); cortes top 8 / 9–24 / 25+. Braga a un paso del top 8 (la bandera «necesita ganar» sale de mi regla de posición, no de la fuente).
- **Modelo:** Brann 21 % · empate 23 % · Braga 56 %; goles esperados 3,3 (Brann 1,15, Braga 1,85). Guion base: domina Braga, ritmo abierto.
- **Previa Flashscore (Tom Penn):** «Braga mantiene la portería a cero» (Braga sólido de visitante). Contradice un partido abierto de 3,3 goles: si se cumple, el partido es más cerrado, con Braga mandando.
- **Árbitro:** Marton Rusz (Hungría); **ValueStats sin página («sin candidato»)** → no hay historial de tarjetas/faltas. Las patas de tarjetas no tienen respaldo de árbitro.
- **Estilo:** Braga pone 20,7 remates y 31,3 centros por partido (Brann concede 15,0 remates, 16,0 centros); Brann hace 13,4 remates y concede 8,7 a rivales como Braga; posesión Brann 60/Braga 56 en sus series.
- **Once PROBABLE (Sofascore, sin oficial):** Brann 4-3-3 (Nilsen; Cornic, Knudsen, Kasanwirjo, Soltvedt; Ingason, Wassberg, Guðmundsson; Mathisen, Holm, Castro), **ausentes Tronstad (medio centro), Kjartansson y Pedersen**. Braga 4-2-3-1 (Fontes; Gómez, Barišić, Lagerbielke, Travassos; Moutinho, Gorby; Dorgeles, Pau Víctor, Gabriel Martínez; Navarro), sin bajas. Once completo de ataque en Braga.

## Efecto del once, pata por pata
1. **Córners Menos 11.5 — en contra leve:** Braga con extremos (Dorgeles, Gabriel Martínez) y laterales que centran (31 centros por partido) frente a un Brann sin Tronstad: más presión sostenida de Braga; esperado 9,6 queda por debajo de 11,5, pero la suma bruta (Braga 8,0 + Brann 5,3 a favor) se acerca al límite.
2. **Tarjetas Más 2.5 — a favor leve:** Brann sin su pivote Tronstad y obligado a cortar contragolpes de Braga («necesita ganar» → faltas tácticas); 3 puntos es poco con 5,0 esperados. Sin árbitro leído.
3. **Remates Braga Más 14.5 — a favor:** once de ataque completo (Pau Víctor, Navarro, Gabriel Martínez, Dorgeles, Moutinho) y Brann sin pivote; Braga hizo ≥15 remates en 8 de 9.

## Qué respalda y qué contradice
- Córners Menos 11.5: **cumple** (7/9 y 7/9), colchón +1,89, p 0,73. Contradice: Braga necesita ganar → empuja y centra; el contexto de la ficha marca «+» a Más córners. Es la pata más sólida por p y es la única que cumple.
- Tarjetas Más 2.5: 9 de 9 en Braga, 6 de 8 en Brann; colchón +2,53; p 0,72. Sin árbitro; amarillas solamente (los rojos suman a favor de Más).
- Remates Braga Más 14.5: contexto claro (Braga domina, Brann concede 15,0), pero Brann 6 de 9 y cuota 1,57 (>1,55). **Pata más débil por p (0,59).** Tensión con la pata 1: más remates de Braga empujan córners hacia arriba.

## Por qué este trío y no los siguientes
- Las 10 combinaciones casi-cumple con familias distintas dieron conjunto Brann entre 1/8 y 4/8; esta es la de mayor conjunto mínimo con patas que el contexto respalda (Braga domina).
- Descartadas: goles Braga Menos 2.5 @1,34 (contradice el guion: Braga 1,85 goles esperados, xG 2,5, «necesita ganar»); tarjetas Brann Menos 2.5 @1,45 (colchón +0,1, 6/8 y 6/9, y «Braga necesita ganar → Brann corta con faltas»); córners total Más 7.5 @1,28 (cuota <1,30); doble oportunidad Braga o empate @1,24 y goles Más 1.5 @1,17 (bajo 1,30). Jugadores (Pau Víctor tiros al arco 1+, Moutinho remates 1+) cumplen su regularidad pero el once es probable y no se usa su p inflada: no los meto en un trío sin modelo para ellos.

## Qué rompe el combo
Que Braga mande y abra el partido con muchos centros (córners ≥12 y remates de Braga altos a la vez: hay tensión entre pata 1 y 3); o que un partido muy cerrado (previa: Braga a cero) deje menos de 3 puntos de tarjetas / menos de 15 remates de Braga.

## Alternativa (sin precio real)
2 patas: córners total Menos 11.5 + tarjetas total Más 2.5 (ids 10960633059, 10986755674). Producto 1,76 (no entra en el rango de cuota ≈ 3), conjunto 4/8 y 7/9, p modelo 0,52. No hay trío con `precio_real` para Brann.

## No pude evaluar
Precio real del cupón (mc-leg) de este trío; árbitro; once oficial; p de la previa de Flashscore (sin cuota); series de 9 por Sofascore.
