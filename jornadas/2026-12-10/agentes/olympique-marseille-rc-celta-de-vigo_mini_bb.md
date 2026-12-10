# Mini BB (cuota27) · Olympique Marseille – RC Celta de Vigo · Europa League, jornada 6 de 8 · 10-dic-2026 12:45 Bogotá

## Con onces oficiales (11:48 Bogotá) — SE MANTIENE el trío
Fuente: `onces_oficiales_1150.md` (Sofascore, confirmado). **Marsella pasa de 4-2-3-1 a 4-3-3:** entran Bezahaf, Nnadi y Harit; salen **Weah, Højbjerg y Paixão** (Højbjerg figura además como ausente); siguen ausentes Cornelius y Emerson. **Celta (3-4-3):** entran Cáceres, Moriba, Galán e **Iglesias**; salen Lago, Rueda, Febas y Driouech; ausentes Faye, Aspas, Núñez y Miller.
1. **Córners Marsella Menos 5,5: a favor.** Marsella pierde dos de sus tres bandas del once probable (Weah y Paixão) y a su pivote Højbjerg: menos centros y llegadas por fuera.
2. **Remates Celta Más 9,5: a favor / sin efecto.** Entra Iglesias como referencia de área (en lugar de Driouech) y con Marsella sin Højbjerg el Celta puede tener más pelota; sigue sin Aspas. Si el 3-4-3 con carrileros nuevos se descoordina, el riesgo es el de siempre (bajar de 10 como en Barcelona y Real Madrid).
3. **Faltas totales Más 21,5: sin efecto / a favor leve.** Un medio de Marsella sin su pivote y un Celta con medios nuevos (Moriba) favorecen cortes tácticos; el árbitro sigue siendo tarjetero.
El trío **se mantiene** (precio real 2,62 sin cambios leídos aquí; hay que releer el precio): X de 10 conjunto Marsella 5 de 10 · Celta 6 de 10, calidad **media**. La estimación de p (≈ 0,32 contra 0,382) no cambia: el modelo no conoce los onces oficiales.


Fuentes y hora: precio real del cupón (`mc-leg`) leído en Betano a las 11:13 Bogotá; catálogo, fichas y notas de la noche del 9-dic (≈ 22:00–22:40); once PROBABLE de Sofascore (leído 9-dic ≈ 22:00, `confirmada: false`), sin once oficial. Criterios de tipsters sin resultados verificados; el «X de 10 conjunto» y la p del modelo no son probabilidad real ni ventaja demostrada.

## Combo elegido (principal)
**Marseille córners Menos 5,5 @1,42 + Celta remates Más 9,5 @1,32 + faltas totales Más 21,5 @1,42**
- Precio real del cupón: **2,62** (producto de catálogo 2,66; el cupón descuenta un 1,5 %).
- **X de 10 conjunto: Marseille 5 de 10 · Celta 6 de 10** (verificado con `bb_conjunto.py`).
- **p del modelo conjunta: no hay completa.** El modelo no calcula la línea de faltas (`sin_modelo: faltas totales`). Con las dos patas modeladas (0,679 × 0,678 = 0,460) y la p implícita del mercado para faltas (1/1,42 ≈ 0,70, con margen), la estimación es ≈ 0,32 contra **0,382** que exige el precio: ≈ 84 % de lo exigido (no «precio bajo», pero por debajo). Con stress (−5 pts por pata) ≈ 0,26. Es una estimación mixta, no una p del modelo.
- **Calidad: media** (conjunto 5 y 6; la p queda por debajo de 1/precio y una pata no tiene p del modelo).
- Referencia histórica: combinadas/boletos de 3 patas 111 de 381 (29,1 %); cuota27 de 3 patas con «cumple» 38,4 % contra 35,5 % del precio (sin significancia).

## Las 3 patas
| # | Mercado y línea | Cuota | X de 10 (L · V) | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|---|
| 1 | Córners Marseille Menos 5,5 | 1,42 | 8 · 9 | sin directos | 3,55 | +1,95 | 0,679 | regularidad |
| 2 | Remates Celta Más 9,5 | 1,32 | 9 · 8 | sin directos | 14,15 | +4,65 | 0,678 | ambos |
| 3 | Faltas totales Más 21,5 | 1,42 | 8 · 7 | sin directos | 24,85 | +3,35 | sin modelo | ambos |

Cómo leer L · V: en la línea del Marseille, «L» es lo que hace Marseille y «V» lo que concede Celta; en la línea de Celta (visitante), «L» es lo que concede Marseille y «V» lo que hace Celta; en el total, las series del partido de cada equipo. La línea 21,5 de faltas no está en la ficha (solo 23,5); su X de 10 sale de las series de faltas de Flashscore/Sofascore del repo (8 y 7 de 10) y el esperado de la ficha (24,85).

## Lectura del partido
- **Qué se juega:** Europa League, jornada 6 de 8. Marseille 24º (6 pts, 3-6; en el último puesto del playoff 9–24), Celta 32º (3 pts, 5-8; zona de eliminación). «Necesita ganar» es lectura de tabla, no dato de la fuente. Marseille viene de ganar 1-0 a Niza (y 2-0 en Auxerre); Celta, de perder 4-1 en Barcelona y 1-2 con Villarreal.
- **Modelo/mercado:** Marseille 41 %, empate 26 %, Celta 32 %; goles esperados ≈ 2,8; guion escrito: parejo. Alertas del modelo en el partido: ninguna.
- **Previa de Flashscore (Peter Stavrinou, humana):** «Ambos marcan: No»; «los equipos pueden anularse». Va con partido cerrado; los goles totales de los partidos de Marseille vienen bajando (1,3 en los 3 últimos contra 3,0 de promedio).
- **Árbitro (ValueStats): Giorgi Kruashvili** (36 partidos en la base, muestra de 20): 4,15 amarillas + 0,25 rojas = 4,40 tarjetas por partido, los 10 más recientes 6,00; superó 3,5 en 60 %, 4,5 en 45 % y 5,5 en 25 %; visitantes 2,35 amarillas contra 1,80 de locales; 3 penales en 20. Tarjetero reciente: respalda la pata de faltas.
- **Once probable (Sofascore, no oficial):** Marseille 4-2-3-1 (De Lange; Weah, Egan-Riley, Aguerd, Ulisses García; Højbjerg, Abdelli; Abdallah, Gomes, Paixão; Gouiri); ausentes Cornelius y Emerson. Celta 3-4-3 (Radu; Javi Rodríguez, Lago, Marcos Alonso; Rueda, Febas, Burcio, Carreira; Swedberg, Durán, Driouech); ausentes **Faye, Aspas y Álvaro Núñez**, Milla en duda. Celta sale con tres delanteros y cinco defensores.
- **Advertencia de muestra:** Celta enfrentó a Barcelona, Real Madrid, Villarreal y Betis: sus remates bajos (8, 8) son contra gigantes. Las series de ambos mezclan Ligue 1 / LaLiga con Europa y Copa del Rey (Celta jugó dos partidos de Copa contra equipos menores: Arosa y Salamanca).

## Qué respalda y qué contradice cada pata (y el once probable)
1. **Córners Marseille Menos 5,5.** A favor: promedia 4,1 córners y solo 2 de 10 superaron 5 (7 y 6); Celta concede 3,0 (9 de 10 por debajo de 5,5); esperado 3,55. En contra: Marseille necesita ganar y juega de local; sus partidos totales de córners suben (10,0 en los 3 últimos contra 8,2); el mercado ofrece córners locales Menos 6,5 a 1,20: el 5,5 ya está medio caro. **Once: sin efecto** (sin extremos ausentes en Marseille; Weah, Abdallah y Paixão por las bandas en el once probable; la fuente solo da la formación, no el estilo).
2. **Remates Celta Más 9,5.** A favor: Celta tiró 10 o más en 8 de 10 (solo 8 y 8 contra Barcelona y Real Madrid); Marseille concede 13,8 remates por partido y 9 de 10 con 10 o más; Celta necesita ganar y sale con tres delanteros; esperado 14,15 (colchón +4,65, el mayor del combo). En contra: sin Aspas (ausente confirmado por Sofascore; no se leyó cuánto pesa en los remates del Celta); si Marseille domina la pelota, Celta podría bajar de 10 remates como contra Barcelona y Real Madrid. **Once: en contra leve** por Aspas, compensado por tres delanteros.
3. **Faltas totales Más 21,5.** A favor: 8 de 10 partidos de Marseille y 7 de 10 de Celta superaron 21,5; esperado 24,85; partido decisivo para ambos; árbitro con 6 tarjetas por partido en los 10 recientes. En contra: la línea 23,5 (la principal) tiene Marseille en 4 de 10 y el Celta en 7: 21,5 es un colchón corto relativo a la línea de Betano; no hay estadística de faltas del árbitro leída (ValueStats solo con cuenta). No tiene p del modelo. **Once: sin efecto**.

Dependencia de guion: las 3 piden un partido de disputa (Celta tira, ambos cometen faltas) sin que Marseille se vaya al ataque con muchos córners. Si Marseille domina y Celta se encierra, caen 2 y posiblemente 1. Pata más sólida por p: la 1 y la 2 (≈ 0,68; la 2 con el mayor colchón); la más débil: la 3 (sin modelo, colchón corto en la línea principal) y, entre las modeladas, la 1 (más colchón relativo bajo: +1,95 sobre 5,5). El colchón no predice cuál se cae.

## «X de 10 conjunto» y precio
- Conjunto Marseille 5 de 10 · Celta 6 de 10: la mitad de las veces la combinación se dio en el último mes y medio; es facilidad, no probabilidad.
- p ≈ 0,32 (estimada) contra 0,382 exigido. EV estimado = 0,32 × 2,62 − 1 ≈ −16 % (informativo, con p mixta). Cuota de cada pata en el cupón no leída pata por pata.

## Qué rompe el combo
Un Marseille dominador con muchos córners (rompe 1), un Celta que no tire (rompe 2; si Marseille presiona alto y marca pronto), un partido limpio sin faltas (rompe 3) y un once oficial distinto (Milla entra, o Aspas juega).

## Por qué este trío y no los siguientes (precio real)
- Córners Marseille Menos + tiros al arco totales Más 6,5 + remates Celta Más 9,5 (2,32, conjunto 5 y 6, p 0,328 contra 0,431 = 76 %): precio bajo (el cupón descuenta la correlación entre remates y tiros a puerta) y dos patas de la misma familia.
- Los tríos con goles totales Menos 3,5 tienen conjunto de 4 en Marseille (3 partidos suyos con ≥ 4 goles en 10) y es la alternativa elegida.
- Los tríos con remates totales Más 22,5 + tiros a puerta + faltas (2,22–2,52) dan precio bajo por la misma razón.
- Marseille remates locales Menos 15,5 + córners locales Menos + faltas (2,55, 5 y 6): dos «Menos» de producción de Marseille del mismo guion (equipo local controlado) y sin modelo para la pata de faltas; casi igual al elegido, con menos diversidad de guion.

## Alternativa (precio real 2,67, mayor que el producto 2,53)
**Goles totales Menos 3,5 @1,35 + Marseille córners Menos 5,5 @1,42 + Celta remates Más 9,5 @1,32.** Conjunto Marseille 4 de 10 · Celta 7 de 10 (por debajo de 5 en Marseille: calidad **floja**), p modelo 0,332 contra 0,375 (89 %, la mejor relación de los tríos con precio real y sin precio bajo). El contexto la respalda (previa «ambos marcan: No», guion de goles Menos 3,5 en la nota); la regularidad conjunta no.

## Veredicto
Calidad **media**: patas con «cumple», las tres de familias distintas y el cupón a 2,62, pero conjunto de 5 y 6, una pata sin p del modelo y una estimación de p por debajo de lo que exige el precio. Sin patas de jugador (sin once oficial).
