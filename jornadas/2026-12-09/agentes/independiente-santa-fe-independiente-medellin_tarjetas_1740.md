# Independiente Santa Fe – Independiente Medellín · Tarjetas (9-dic, 19:30 Bogotá, El Campín)
Hecho 17:40 Bogotá, sin navegador. Árbitro Carlos Ortega. Once PROBABLE (Sofascore, `onces_probables_col_1735.md`; el oficial sale ≈ 18:30 y no está leído).
Fuentes: `estrategias/tarjetas_faltas.md`; `fichas/ficha_...json` (series de amarillas: Santa Fe n=9, Medellín n=10, directos n=6); `sofascore/<clave>.json` (de ahí saqué rojas y 1T que la ficha no usa); `arbitros/<clave>.json` (ValueStats, leído 8-dic 21:26); `informes/..._resultado.json` (modelo, corrido el 8-dic con las líneas VIEJAS de Betano); catálogo vigente `bb/catalogo_col_1730.json` (leído 9-dic 22:20Z = **17:20 Bogotá**).

## Límites (siempre)
- Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha es de amarillas y queda por debajo si hubo rojas. Sofascore sí trae rojas por partido: calculé **puntos = amarillas + 2×rojas** para cada equipo (aproximación: si una doble amarilla figura como roja y además cuenta sus dos amarillas, hay doble conteo; si el campo «r» falta lo tomé como 0). Donde cambia el resultado lo muestro como «Y» (ficha) y «Pts» (mío). Las rojas pesan aquí: 4 de los últimos 10 de Medellín tuvieron roja (3 propias); Santa Fe 1 de 10.
- **Las líneas de Betano se movieron desde que corrió el modelo**: total 6,5 (1,88/1,85) → **7,5** (1,90/1,85); Santa Fe 2,5 (Más 1,60) → **3,5** (Más 1,93); Medellín 3,5 Más 1,91 → **1,62**; 1T Más 2,5 2,15 → 1,85 y Menos 1,65 → 1,90. El mercado subió ≈ 1 punto de tarjetas esperadas en un día; no hay dato en el repo que lo explique (no se lo atribuyo al once ni al árbitro). La ficha y el informe del modelo están escritos con las líneas viejas; **las p de las líneas nuevas son mi aproximación** (binomial negativa/Poisson con la media y la desviación del modelo; sobre la línea vieja 6,5 reproduce la p del modelo: 0,537 contra 0,531; en 1T 2,5, 0,404 contra 0,404). Las p de «hándicap», «equipo con más», «ambos 2+» y 1T sí son del modelo.
- El modelo corrió con el árbitro «en neutro» (no usó a Ortega) y con el factor «importancia alta» ×1,10 en tarjetas (sube la media de 6,83 a 7,06; sin dato del partido que lo respalde más allá de la posición en la tabla).
- Las de **1T no tienen estadística por tiempo en la ficha**; la serie de 1T de abajo es de Sofascore (`stats_1t`), no está en el modelo por equipo. Dependencia entre equipos (ambos con N, más tarjetas que) no modelada en la ficha: se comparan series por separado.
- Sin dato por jugador (`jugadores_sofascore` vacío): no sé quién de los once suma amarillas; el efecto del once es solo cualitativo.

## Qué ofrece Betano (catálogo 17:20) en tarjetas
Total 7,5 (Más 1,90 / Menos 1,85) · 1T total 2,5 (1,85 / 1,90) · Santa Fe 3,5 (1,93 / 1,80) · Medellín 3,5 (1,62 / 2,22) · Hándicap tarjetas 0,5 (Santa Fe +0,5 1,87 / Medellín −0,5 1,87) · Equipo con más (Santa Fe 2,82 · empate 5,20 · Medellín 1,87) · Ambos reciben una tarjeta (Sí 1,03 / No 9,75) · Ambos reciben 2+ (Sí 1,20 / No 4,20) · Rojas totales 0,5 (Más 2,25 / Menos 1,60) y 1,5 (Más 7,10 / Menos 1,08) · Roja Santa Fe (Sí 3,80 / No 1,24) · Roja Medellín (Sí 3,35 / No 1,30). No hay otras líneas de tarjetas (ni 2T, ni otras líneas del total).

## Lectura de tarjetas (punto por punto de `estrategias/tarjetas_faltas.md`)
1. **Árbitro primero** (origen: tipster sin verificar; dato: ValueStats). Ortega: 162 partidos, 5,83 amarillas y 0,30 rojas por partido (= 6,43 puntos); últimos 20 (5-ago a 28-nov): 5,35 Y + 0,55 R = **6,45 puntos**, 5,90 «tarjetas» contando la roja como 1; superó 3,5 en 85 %, 4,5 en 60 %, 5,5 en 35 % (no da 6,5 ni 7,5); últimos 10: **7,00 tarjetas** frente a 5,90 de los 20 (tendencia al alza; sus puntos serían ≥ 7,0 y quizá ≈ 7,5 con las rojas, no lo sé: el repo no trae el detalle de los 20 partidos, solo el resumen). Liga BetPlay 2026: 5,63 Y y 0,31 R (32 partidos) = 6,25 puntos; faltas 22,4 por partido. 12 penales en 20 partidos (0,60 por partido). Más de 100 partidos de nivel liga: confianza buena. **A favor de Menos 7,5** el promedio de 6,3–6,5; **en contra** la tendencia de los últimos 10 (≈ 7,0+). Neutro a ligeramente Menos en 7,5; a favor de Más las rojas (0,55) y penales (0,60) recientes.
2. **Qué se juegan** (origen: tipster; `notas/`): cuadrangular Grupo A, fecha 6; Santa Fe 7.º (29 pts), Medellín 11.º (26 pts); `importancia` alta, `derbi` false, `decisivo` false, `necesita_ganar` false en ambos (por regla de tabla, no leído de prensa). Ojo: `contexto/` dice «partido decisivo», pero `notas/` dice decisivo = false: no lo tomo como evidencia. Sin derbi ni necesidad leída, el contexto es **neutro**; lo único a favor de Más es «importancia alta» (el modelo ya le sumó ×1,10).
3. **Estilo** (origen: tipster/lección). Dos 4-4-2 espejo, partido de duelos y balón dividido (guion de los onces). Posesión 44,6 % (Santa Fe) y 44,7 % (Medellín): nadie domina por pelota. Duelos ganados 32,8 / 33,3; entradas 10,1 / 12,6. Santa Fe es el favorito leve (modelo 48 % / 27 % / 25 %) y «el favorito comete menos faltas»: Santa Fe 10,2 faltas por partido contra 11,5 de Medellín. A favor de Menos en Santa Fe; a favor de Más en Medellín (el equipo con más faltas y más puntos de tarjeta). Sin dato de presión alta.
4. **Marcador** (tipster): goles esperados 2,3 (ficha) a 2,65 (modelo); guion `ritmo cerrado`; Menos 3,5 goles a 1,44 (9 y 8 de 10). Partido cerrado y tardío = más tarjetas: a favor de Más; una goleada de Santa Fe (probabilidad baja) = menos tarjetas. Efecto leve, sin medir.
5. **Faltas esperadas** (ficha): 22,05 (10,8 + 11,25); modelo 24,3. Umbral «≥ 26 sube, ≤ 21 baja»: queda en el medio, **neutro**. Ortega 22,4 faltas por partido en liga: neutro.
6. **Rivalidad y directos** (n = 6, fuente Sofascore; orden de los pares = Santa Fe, Medellín): puntos 5 (20-nov-26), 8 (5-oct-26), 18 (23-mar-26, roja doble de Medellín), 13 (oct-25), 14 (1-oct-25 Copa Colombia), 15 (24-sep-25 Copa Colombia). Media 12,2 puntos; **Más 7,5 en 5 de 6**; en amarillas solas: 5, 8, 14, 11, 10, 11 (media 9,8). A favor de Más, pero los 2 más recientes (nov y oct-26) fueron 5 y 8 y los 3 más altos son de Copa o de marzo con otro contexto. 1T de esos directos: 2, 3, 10, 5 (n = 4).
7. **Regularidad** (≥ 7 de 10 en ambos, origen: usuario): ver tabla. Solo cumplen en ambos equipos **Menos 7,5 en amarillas** (8 de 9 y 8 de 10) y **Santa Fe Menos 3,5** (7 de 9 y 7 de 10). En puntos, el total Menos 7,5 baja a 8 de 9 y **6 de 10** (Medellín): no cumple. Ninguna línea Más cumple.
8. **Nivel europeo (×1,04 / ×1,06)**: no aplica, es liga colombiana.
9. **Dato que la ficha no resalta**: la subida de «últimos 3» (Santa Fe 7,3; Medellín 8,7 en amarillas) viene de **un partido cada uno contra Atlético Nacional** (2-dic: 14 puntos; 6-dic: 24 puntos, 3 rojas). Es el efecto de ese rival, no una tendencia general: Quitando los partidos contra Nacional, el total de puntos baja a ≈ 5,7 por partido de Medellín (n 7) y ≈ 3,2 de Santa Fe (n 6).

## Esperado vs línea (colchón en puntos; Más = esperado − línea, Menos = línea − esperado)
Fuentes del esperado: ficha (amarillas); Pts = mi cálculo con rojas (fórmula de la ficha: (a favor + concede el rival)/2); modelo (con importancia, árbitro neutro); árbitro (promedio de Ortega, no es esperado por equipo).

| Línea | Ficha (Y) | Pts (series+rojas) | Modelo | Árbitro Ortega | Colchón Más (ficha / Pts / modelo) | Colchón Menos (ficha / Pts / modelo) |
|---|---|---|---|---|---|---|
| Total 7,5 | 5,94 | 6,66 | 7,06 | 6,43–6,45 | −1,56 / −0,84 / −0,44 | +1,56 / +0,84 / +0,44 |
| Santa Fe 3,5 | 2,83 | 3,24 | 3,25 | n/a | −0,67 / −0,26 / −0,25 | +0,67 / +0,26 / +0,25 |
| Medellín 3,5 | 3,12 | 3,42 | 3,81 | n/a | −0,38 / −0,08 / +0,31 | +0,38 / +0,08 / −0,31 |
| 1T 2,5 | sin dato por tiempo | Santa Fe 1T 2,0 · Medellín 1T 3,4 (medias de total del partido, n 8 y 10) | 2,32 | n/a | n/a | n/a |
Lectura: la línea 7,5 queda por encima de todas las fuentes (5,9–7,1; árbitro 6,4); es la información más clara del partido: **el colchón favorece Menos en total y Santa Fe; Medellín 3,5 queda pegado (±0,1–0,4)**. Informativo, no excluye nada.

## X de 10 por línea (Más / Menos; «Y» = amarillas de la ficha, «Pts» = con rojas; Santa Fe n=9 por falta del 6-dic; Medellín n=10; D = directos n=6)
Para una línea de equipo se cuenta la serie propia del equipo y lo que concede el rival (lo que le hicieron en sus partidos).

| Línea | Cuota | Santa Fe | Medellín | D | Cumple |
|---|---|---|---|---|---|
| Total Más 7,5 | 1,90 | Y 1/9 · Pts 1/9 | Y 2/10 · Pts 4/10 | 5/6 | no |
| Total **Menos 7,5** | 1,85 | Y 8/9 · Pts 8/9 | **Y 8/10 · Pts 6/10** | 1/6 | sí en Y; **no en Pts** |
| Total 1T Más 2,5 | 1,85 | 3/8 | 4/10 | 3/4 | no |
| Total 1T Menos 2,5 | 1,90 | 5/8 | 6/10 | 1/4 | no |
| Santa Fe Más 3,5 | 1,93 | propias 2/9 · lo que concede Medellín (rivales de Medellín) 3/10 | | Santa Fe 4/6 | no |
| Santa Fe **Menos 3,5** | 1,80 | propias 7/9 | rivales de Medellín 7/10 | 2/6 | **sí** (7/9 y 7/10) |
| Medellín Más 3,5 | 1,62 | concede Santa Fe 2/9 | propias 4/10 | 5/6 | no |
| Medellín Menos 3,5 | 2,22 | concede Santa Fe 7/9 | propias 6/10 | 1/6 | no (Medellín 6) |
| Hándicap Medellín −0,5 (= Medellín más tarjetas, estricto) | 1,87 | Santa Fe tiene menos que el rival 5/9 | Medellín más que el rival 7/10 | 2/6 | no (5/9) |
| Hándicap Santa Fe +0,5 (Santa Fe igual o más) | 1,87 | Santa Fe ≥ rival 4/9 | Medellín ≤ rival 3/10 | 4/6 | no |
| Equipo con más: Santa Fe | 2,82 | más que el rival 4/9 | menos que el rival 2/10 | 3/6 | no |
| Equipo con más: empate | 5,20 | 0/9 | 1/10 | 1/6 | no |
| Equipo con más: Medellín | 1,87 | 5/9 (el rival tuvo más) | 7/10 | 2/6 | no |
| Ambos 1+ Sí | 1,03 | 8/9 | 10/10 | 6/6 | sí (cuota baja) |
| Ambos 2+ Sí | 1,20 | 4/9 | 7/10 | 6/6 | no (Santa Fe 4/9) |
| Rojas totales Menos 0,5 (no hay roja) | 1,60 | 8 de 9 sin roja en el partido (1 con roja; las celdas con «r» vacío se tomaron como 0) | 6/10 sin roja (4 con roja) | 2/6 sin roja (4 con roja) | no (Medellín 6) |
Las filas Más de directos con n = 6 y de 1T con n = 4 son muestra pequeña.

## Cuota: p·cuota−1 (informa, no decide)
| Línea | Cuota | p usada | Origen de la p | EV |
|---|---|---|---|---|
| Total Más 7,5 | 1,90 | 0,41 | aprox. del modelo | −0,22 |
| Total Menos 7,5 | 1,85 | 0,59 | aprox. del modelo | +0,09 |
| 1T Más 2,5 | 1,85 | 0,42 | modelo | −0,22 |
| 1T Menos 2,5 | 1,90 | 0,58 | modelo | +0,10 |
| Santa Fe Más 3,5 / Menos 3,5 | 1,93 / 1,80 | 0,41 / 0,59 | aprox. Poisson | −0,21 / +0,06 |
| Medellín Más 3,5 / Menos 3,5 | 1,62 / 2,22 | 0,53 / 0,47 | aprox. Poisson | −0,14 / +0,05 |
| Hándicap Santa Fe +0,5 / Medellín −0,5 | 1,87 / 1,87 | 0,49 / 0,51 | modelo | −0,08 / −0,05 |
| Equipo con más: Santa Fe / empate / Medellín | 2,82 / 5,20 / 1,87 | 0,30 / 0,19 / 0,51 | modelo | −0,16 / −0,00 / −0,05 |
| Ambos 2+ Sí | 1,20 | 0,76 | modelo | −0,08 |
| Ambos 1+ Sí | 1,03 | 0,94 | modelo | −0,03 |
| Rojas Menos 0,5 | 1,60 | sin p del modelo; Ortega 0,30 rojas/partido (26 % de que haya ≥ 1 por Poisson) a 0,55 (42 %); Santa Fe 1 de 10, Medellín 4 de 10, directos 4 de 6 | rango | de −0,08 a +0,18 |
El precio de Menos 7,5 sin margen implica 51 %; las fuentes de arriba lo ponen sobre 55–60 %, pero el modelo no usó al árbitro y subió la media por «importancia». Hay un efecto de «el mercado se movió y yo uso una p vieja»: la p del modelo de Menos 7,5 no ha visto el movimiento del mercado y debe leerse con cuidado.

## Contexto a favor / en contra (por mercado)
- **Total Menos 7,5:** a favor: árbitro 6,4 puntos promedio; esperado 5,9–7,1; faltas 22 (neutro-bajo); Santa Fe favorito; sin derbi; X de 10 (Y) 8/9 y 8/10. En contra: Ortega sube a 7,0 en los últimos 10; roja y penal frecuentes; directos 12,2 (5 de 6 sobre 7,5); Medellín en puntos 4/10 sobre 7,5 y con 4 de 10 con roja; dos 4-4-2 espejo de duelos; Medellín sin lateral titular (ver once).
- **Total Más 7,5:** a favor: directos, tendencia de Ortega, duelos, rojas; en contra: todo el resto (colchón negativo en las cuatro fuentes, 1/9 y 2–4/10).
- **Santa Fe Menos 3,5:** a favor: local y favorito (comete menos), 2,6–2,8 propias por partido, 7/9 y 7/10. En contra: directos Santa Fe 4/6 sobre 3,5 (sube con la historia vieja de Copa y marzo), una sola amarilla de más lo rompe.
- **Medellín Más 3,5 / equipo con más / hándicap −0,5:** a favor: Medellín es el equipo con más puntos (4,5 propios, 7/10 más que el rival), rojas propias 3/10, directos 5/6 sobre 3,5, más faltas (11,5). En contra: Santa Fe concede solo 2,3; solo 4/10 sobre 3,5; Más 3,5 ya cuesta 1,62 (el mercado lo ve); el 1,62 depende de partidos contra Nacional (15 y 4 puntos).
- **1T:** sin estadística por tiempo en la ficha; Sofascore: los 1T de Medellín fueron de 2 puntos o menos en 6 de 10; los dos altos (10 y 9) son contra Nacional. Sin respaldo estadístico para ninguno de los lados; Menos tiene EV del modelo +0,10 pero con una p calculada con el precio viejo.
- **Rojas:** Medellín recibió roja en 4 de 10 y Ortega pita penales a 0,6 por partido; en contra, Santa Fe solo 1 de 10. Sin modelo.

## Efecto del once (probable; Medellín sin Fabra, Escorcia ni Hayen Palacios; Santa Fe sin Puerta)
- Datos: sin historial por jugador en el repo (jugadores_sofascore vacío), así que **no sé si Fabra sumaba amarillas** ni cuánto pesa su reemplazo; no invento.
- Lectura cualitativa (tipo hipótesis, sin medir): lateral izquierdo sustituto de menor experiencia ante la banda derecha de Santa Fe (L. Palacios), y menos recambio en el mediocampo: más duelos perdidos y faltas tácticas posibles → **leve a favor de Más / de «Medellín más tarjetas»**. Dos 4-4-2 espejo de balón dividido: a favor de Más también. En contra: sin Escorcia ni Fabra Medellín pudo haber perdido físico y presión (menos entradas). Efecto neto: **sin efecto medible**; no cambia el orden de las líneas. Con el once oficial (≈ 18:30) revisar: si juega un lateral sin minutos o un volante de marca entra por Escorcia, mirar sus amarillas.

## Compatibilidad con goles y córners (para el Bet Builder)
- **Goles Menos 3,5 (1,44; guion de la jornada)** o Santa Fe goles Menos 1,5 (1,91): compatibles con tarjetas Menos (partido controlado) y también con Más (partido cerrado = más tarjetas); la correlación no está en la ficha.
- **Córners Más 8,5 (1,52)**: 6/10 y 9/10; compatibles con un partido de bandas y balón dividido; lección del 1-dic: máximo 2 patas de conteo «Más» de córners/tarjetas por boleto.
- **Menos tarjetas con Menos goles/córners**: todas son «partido pobre», se caen juntas si hay un expulsado temprano (expulsión antes del 70′: 16 % del modelo): una roja temprana rompe Menos 7,5, Menos 3,5 de equipo y Menos 0,5 rojas a la vez.
- Tarjetas total Menos 7,5 + Santa Fe Menos 3,5 + 1T Menos 2,5 son **la misma apuesta repetida**: Betano suele bajar el precio real de estas combinaciones (hay que leerlo con `mc-leg`). «X de 10 conjunto» (solo amarillas, `bb_conjunto.py`): tarjetas total Menos 7,5 + Santa Fe Menos 3,5 = **Santa Fe 7 de 9 · Medellín 7 de 10**; total Menos 7,5 + goles Menos 3,5 = Santa Fe 7 de 9 · Medellín 7 de 10; esas tres juntas = Santa Fe 6 de 9 · Medellín 7 de 10 (facilidad, no probabilidad; con rojas no cambia en esas parejas, 7 de 9 y 7 de 10 de mi recuento en puntos).

## Las 5 mejores patas de tarjetas (cuota ≥ 1,50; sin descartar las demás)
1. **Total tarjetas Menos 7,5 @1,85**: esperado 5,9–7,1 y árbitro 6,4; Y 8 de 9 y 8 de 10 (en Pts, 8/9 y 6/10); directos 1 de 6; EV +0,09 (p aprox. 0,59). Riesgo: Ortega últimos 10 ≈ 7,0+; rojas.
2. **Santa Fe Menos 3,5 @1,80**: cumple 7/9 y 7/10; colchón +0,3 a +0,7; Santa Fe local favorito; EV +0,06; directos 2 de 6.
3. **Equipo con más tarjetas: Medellín @1,87** (misma apuesta que Hándicap Medellín −0,5): Medellín más que su rival en 7/10 y 4,5 puntos propios contra 2,3 que concede Santa Fe; pero en la serie de Santa Fe el rival tuvo más solo en 5/9, así que no cumple en ambos; EV −0,05 con p 0,51 (precio justo). Es la coherente con las dos de arriba (Santa Fe poco, Medellín más).
4. **1T Menos 2,5 @1,90**: EV +0,10 con p del modelo; sin estadística por tiempo en la ficha; Sofascore 5/8 y 6/10, directos 1/4: la más débil en datos.
5. **Rojas totales Menos 0,5 @1,60**: sin roja en 8/9 de Santa Fe, 6/10 de Medellín, 2/6 de directos; Ortega 26–42 % de roja. Sin modelo; una sola roja rompe las demás Menos.
Líneas que **no** pasan de 1,50: Ambos 2+ Sí 1,20, Ambos 1+ Sí 1,03, rojas No de cada equipo 1,24 y 1,30, rojas Menos 1,5 1,08: no sirven como pata de BB Boost. Medellín Menos 3,5 @2,22 y Total Más 7,5 @1,90 no cumplen; no las uso pero tampoco las excluyo.
Honestidad: ninguna combinación de tarjetas de este partido llega a «cumple en ambos» con respaldo fuerte salvo las dos Menos del punto 1–2; la mayor parte de lo que hay es Menos y todas dependen de que no haya rojas.

## Predicción comprobable para el `guion`
Tarjetas totales (puntos Betano: amarilla 1, roja 2) **Menos de 7,5** (cuota 1,85, ≥ 1,35 ✓), con **Santa Fe ≤ 3** y **Medellín igual o más que Santa Fe**, y **sin roja**. Se falsa si el total llega a 8 puntos o más, o si hay una roja antes del 60′. Segunda lectura opcional: 1T ≤ 2 puntos (Menos 2,5). Cómo calificarlo: contar amarillas + 2×rojas del partido (Sofascore `incidents`, sin el cuerpo técnico) y contrastar con Flashscore.
