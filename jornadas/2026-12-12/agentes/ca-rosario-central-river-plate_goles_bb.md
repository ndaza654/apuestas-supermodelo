# Rosario Central – River · goles / resultado / ambos marcan · lectura para el BB Boost
Escrito 12-dic-2026 (tarde, antes del partido). Fuentes: `fichas/ficha_…json` y `.md` (goles, resultados, directos), `entradas/…json` (series por partido), `informes/…_resultado.json` (modelo), `bb/catalogo_1440_rosario.json` (Betano, leído 14:33 Bogotá), `bb/precios_ros_1440.json` (130 combos con precio real), `notas/`, `contexto/`, `agentes/…_contexto_fresco.md`, `estrategias/goles_resultado.md`. Once oficial NO publicado (sale ≈ 16:00 Bogotá); no hay previa de Flashscore.

## Enfoque de mercados (goles/resultado)
Final a partido único, sede neutral. En goles/resultado no hay ninguna línea con cuota ≥ 1,50 que cumpla 7 de 10 en ambos equipos: las que cumplen son triviales (Más 0,5 @1,11; Menos 4,5 @1,07; Menos 2,5 de equipo @1,08–1,10; «12» @1,34, todas por debajo del mínimo de 1,50 por pata). Todo lo ≥ 1,50 en este mercado se juega con regularidad 4–6 de 10 en algún equipo y con contexto como único apoyo. Betano ofrece (leído): 1X2, doble oportunidad, ambos marcan (total y 1T), goles totales Más/Menos 0,5–5,5, goles de cada equipo, 1T/2T (total y por equipo), resultado 1T, HT/FT (9 y doble oportunidad), resultado+Más/Menos, resultado+ambos, marcador correcto, total de goles por tramos, «levanta la copa» y «método de triunfo» (tiempo normal / extra / penales). No hay hándicap con selecciones leídas (vacío en el catálogo).

## Formato: ¿90 minutos?
Betano separa «Resultado del partido» de «Levanta la copa» y «Método de triunfo» (tiempo normal / tiempo extra / penales), lo que indica que 1X2, doble oportunidad, goles y ambos marcan son de **tiempo reglamentario**. Es una inferencia por estructura del catálogo, no leí el reglamento del mercado: comprobarlo en el cupón. Si hay empate a los 90' vienen 30' de alargue y penales (contexto fresco); eso no cambia estos mercados, pero un empate al descanso o a los 70' empuja a ambos a cerrarse.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
1. **Esperado de goles por equipo.** Ficha: Central (2,5 a favor + 0,6 que concede River)/2 = **1,55**; River (1,9 + 0,8)/2 = **1,35**; total **2,9** frente a la línea 2,5. → *en contra de Menos 2,5 (colchón −0,4), a favor de Más 2,5 por apenas +0,4 (sin margen)*. Matiz de muestra: Central 5-0 y River 6-1 inflan las medias contra rivales débiles; sin el 6-1, River anota 1,4. El modelo y Betano ponen el total en 2,2–2,24, no 2,9.
2. **Qué se juega y ritmo.** Final (notas `decisivo: true`, importancia alta), prórroga/penales previstos. Ficha: *decisivo → primeros tiempos más cerrados* (tipster sin verificar). → *a favor de 1T Empate, 1T Menos 1,5, ambos marcan No; en contra de 1T Más 0,5 y de Más 2,5*. Ninguno de los dos «necesita ganar» en el sentido de la tabla (ambos `necesita_ganar: false`); en una final el que va por detrás se abre en el 2T (2T Más 1,5 @2,62 es la forma de apostarlo, sin serie).
3. **Bajas y once.** Once oficial pendiente. Central: Campaz duda real (50/50), defensa «rota» (Ovando/Ávila/Ibarra tocados), Di María juega con pubalgia. River: once repetido del 6-1 (Almada–Correa–Driussi), Aníbal Moreno fuera. → *a favor de que River marque (Más 0,5 / Menos 0,5 de Central no), en contra de River Menos 1,5 y de «Central no pierde»; Campaz fuera baja a Central*. Sin dato oficial: toda pata que dependa de esto se reevalúa a las 16:00.
4. **Alertas del modelo.** `alertas: []` y `historial_vs_mercado` vacío: no hay el aviso de «simulación lejos del mercado». **Pero** el modelo está calibrado sobre el mercado (p_simulación ≈ p_mercado en todas las líneas, difiere ≤ 2 pts) y ese mercado es el del 12-dic 01:03 Bogotá (1X2 2,85 / 3,15 / 2,62). A las 14:33 Betano paga 3,65 / 3,10 / 2,20: el modelo está desactualizado en el 1X2 (ver tabla). No lo uso como argumento a favor de ninguna pata; solo como referencia de que el mercado ya lo decía.
5. **Ambos marcan.** Sí 6/10 Central · 4/10 River · directos 2/6; **No** 4/10 · **6/10** · directos **4/6**. Porterías a cero: Central 4/10, River 5/10; Central concede 0,8 y River 0,6 por partido. Cruces 2026: 0-0, 0-1, 1-0 (un solo equipo anotó en los 3). → *No: a favor por directos y contexto, sin cumplir 7 de 10 (4 y 6)*; Sí: en contra (River 4/10, directos 2/6).
6. **Resultado / doble oportunidad.** Central: ganó 8, empató 2, **no perdió ninguno** de 10 (invicto desde agosto: 13). River: ganó 7, empató 1, perdió 2. Ficha: «1X» L 10/10 · V 3/10 (no cumple por River), «X2» 2/10 · 8/10 (no cumple por Central), «12» 8/10 · 9/10 **cumple pero paga 1,34**. Directos: 2 victorias de cada uno y 2 empates en 6. → los dos equipos tienen racha de «no perder»: el empate/90' no está descartado (Empate 3,10, fair ≈ 31 %).
7. **Descanso/final y 1T/2T.** **Sin goles por tiempo en la ficha: solo modelo y mercado, sin regularidad.** 1T: modelo 0,97 goles, Betano 1,04; 2T: modelo 1,21 / Betano 1,18 (el 2T da ≈ 55 % de los goles). 1T Empate: modelo 0,473 (sobre cuota 2,05 de la mañana) vs mercado sin margen hoy **0,459 @2,00**. HT/FT: solo precio (Empate/Empate 4,25; River/River 3,45; Empate/River 5,10); no los veo como patas de BB.
8. **Hándicap.** Sin selecciones en el catálogo leído: no se analiza. Líneas asiáticas de goles: ninguna .25/.75 en el total (el modelo trae .75/1,25 de 1T, fuera de la regla de «solo medias»).

## Tabla de líneas (cuota del catálogo 14:33 Bogotá; fair = sin margen; «modelo» = p del informe, calibrada al mercado de las 01:03; L/V = «X de 10» de la ficha del equipo local/visitante; D = directos de 6)
| Selección | Cuota | Fair hoy | Modelo | Esperado / colchón | L · V · D | Cumple |
|---|---|---|---|---|---|---|
| Goles Más 1,5 | 1,47 | .645 | .639 | 2,9 / +1,4 | 10 · 6 · 3/6 | no (V 6) · **< 1,50: no es pata** |
| Goles Más 2,5 | 2,42 | .393 | .373 | 2,9 / +0,4 | 6 · 4 · 3/6 | no |
| Goles Menos 2,5 | 1,57 | .607 | .627 | 2,9 / −0,4 | 4 · 6 · 3/6 | no |
| Goles Menos 3,5 | 1,21 | .788 | – | +0,6 | 5 · 8 · 4/6 | no · < 1,50 |
| Central Más 0,5 | 1,53 | .611 | .665 | 1,55 / +1,1 | **10** · 5 · 3/6 | no (V 5) · equipo débil por mercado |
| Central Menos 1,5 | 1,27 | .737 | .713 | −0,1 | 1 · 9 · 4/6 | no · < 1,50 |
| River Más 0,5 | 1,33 | .703 | .679 | 1,35 / +0,8 | 6 · **9** · 4/6 | no (L 6) · < 1,50 |
| **River Menos 1,5** | **1,52** | .614 | .694 | 1,35 / +0,1 | 8 · 6 · 4/6 | **no (V 6)** |
| River Más 1,5 | 2,42 | .386 | .306 | −0,1 | 2 · 4 · 2/6 | no |
| 1T Más 0,5 | 1,52 | .622 | .626 | sin serie | – | sin dato (contra el guion de final) |
| 1T Menos 1,5 | 1,33 | .710 | .738 | sin serie | – | < 1,50 |
| 2T Más 1,5 | 2,62 | .359 | .334 | sin serie | – | sin dato |
| Ambos marcan **No** | **1,75** | .536 | .538 | sin colchón | 4 · **6** · 4/6 | no (4 y 6) |
| Ambos marcan Sí | 2,02 | .464 | .462 | – | 6 · 4 · 2/6 | no |
| 1X2: Central | 3,65 | .261 | .328 | – | 8 · 2 · 2/6 | no (V 2) |
| 1X2: Empate | 3,10 | .307 | .315 | – | 2 · 1 · 2/6 | no |
| 1X2: River | 2,20 | .432 | .358 | – | 0 · 7 · 2/6 | no (L 0) |
| Central o empate | 1,70 | .561 | .642 | – | **10** · 3 · 4/6 | no (V 3) · equipo débil |
| River o empate | 1,31 | .728 | .673 | – | 2 · 8 · 4/6 | no · < 1,50 |
| Central o River (12) | 1,34 | .711 | .685 | – | 8 · 9 · 4/6 | **sí** · < 1,50 |
| 1T Empate | 2,00 | .459 | .473 | sin serie | – | sin dato |
EV (p·cuota−1) con la p del modelo, solo informativo: ambos marcan No −5,8 %, Menos 2,5 −1,5 %, River Menos 1,5 −2,8 % (a la cuota de la mañana, 1,40); a la de hoy 1,52 con p fair ≈ −6,6 %; ninguna es positiva con el margen leído (5–9 % por mercado). El objetivo es la probabilidad, no el EV.

Modelo contra mercado (1X2): Central .328 vs .261 (+6,7 pts), Empate .315 vs .307, River .358 vs .432 (−7,4 pts). Sin alertas, pero el modelo está atrasado respecto al mercado de las 14:33 (no usar `p_resultado` ni `p` de «Central o empate» como argumento). La nota `guion` del repo todavía dice 22/29/49 (corrida anterior); tampoco coincide.
Además la ficha y el modelo tratan a Central como local: **sede neutral**, el «1» no tiene ventaja de campo. Las series del «X de 10» mezclan sedes, por eso no cambian.

## Qué respalda o contradice en ESTA final
- **A favor de pocos goles / ambos marcan No:** directos 0-0, 0-1, 1-0 en 2026 (y 2-1 en oct-2025); Central concede 0,8 y River 0,6; clean sheets 4/10 y 5/10; final con primeros tiempos cerrados; césped «paupérrimo» (menos juego combinado); empate al descanso con 46 % de mercado.
- **En contra:** River viene de 6-1 y Central de 2-0 a Boca y 5-0 a Indep. Rivadavia (ataques en forma, defensa de Central tocada: Ovando/Ávila/Ibarra); el esperado de la ficha es 2,9; la línea de goles totales cierra en 2,24 (mercado) con Más 2,5 a 2,42 (fair 39 %).
- **Conclusión de familia:** ni Más ni Menos de goles totales tienen regularidad (6/4 y 4/6) ni colchón claro; es un mercado de moneda al aire para el BB. Lo único con respaldo parcial de varios lados (directos, contexto, ambos equipos 4–6/10) es «un equipo se queda en blanco / River ≤ 1 gol».

## Candidatos del brief que tocan goles/resultado
| Combo (precio real) | Pata de goles/resultado | Veredicto |
|---|---|---|
| **#88** 5,10: Tarj Más 6,5 + Tarj Central Más 3,5 + **Ambos marcan No** @1,75 + Tarj 1T Más 2,5 | BTTS No: .536 fair, directos 4/6, 6/10 River, 4/10 Central | **la mejor pata de goles/resultado que cumple precio**; sólida a medias (no cumple 7, sin pata de equipo débil). Conjunto «BTTS No + Tarj total Más 6,5 + Tarj Central Más 3,5» = **0/10 Central · 1/10 River**: lo que lo hunde es la tarjeta Más 6,5 (3/10 y 1/10 por sí sola; la ficha da Menos 6,5 como la cumplida 7/10–9/10), no el BTTS |
| #99 5,90: Tarj Más 6,5 + Tarj Central Más 3,5 + Tarj River Más 3,5 + **1T Empate** @2,00 | 1T Empate: fair .459, modelo .473, **sin serie** | Coherente con «final cerrada», pero p < 50 % en una pata y sin regularidad; tres patas de tarjetas con el mismo guion (viola «el guion no se repite»). Débil |
| #122 5,80: Tarj Más 6,5 + **Central o empate** @1,70 + Tarj River Más 3,5 + Tiros al arco River Menos 4,5 | Central o empate | **Fuera por tu regla** (resultado/gol del equipo débil: 0 de 5 en BB). Por mercado Central es el débil (3,65 vs 2,20); aunque «no perdió 10 de 10», V 3/10 no cumple, y fair hoy .561 contra .642 del modelo (viejo) |
| #117 5,00: Tarj Más 6,5 + **Goles Más 2,5** @2,42 + **Goles River Más 1,5** @2,42 | dos patas del mismo guion (River marca 2+ ⇒ casi siempre Más 2,5) | **Descartar**: guion repetido, 1/10 y 0/10 de conjunto, River Más 1,5 solo 2/10 y 4/10, fair .386; contradice el contexto de final cerrada |
| #86 4,90 (no cumple precio): Goles River Menos 1,5 @1,52 + Remates River Menos 12,5 + Tiros al arco River Menos 3,5 | River Menos 1,5 | Tres veces «River se apaga»: mismo guion; 3/10 Central · 1/10 River. Descartar |

Otras combinaciones con goles del catálogo (no listadas A): **ninguna pata de goles/resultado mejora el «X de 10 conjunto»** del mejor núcleo (tiros al arco Más 7,5 + remates Más 23,5 = 7/10 Central · 5/10 River; con tarjetas Menos 7,5 = 5·5). Al añadir Goles Más 2,5 baja a 5·2; ambos marcan Sí a 5·2; River goles Menos 1,5 + tarjetas Menos (núcleo #36/#12) a 4·3; BTTS No con ese núcleo a 2·3. O sea: **cada pata de gol resta**; si el usuario quiere el mejor conjunto, la pata de gol más barata de coste en conjunto es «Goles River Menos 1,5» (4·3 frente a 5·5), y la mejor por cuota/precio que sí llega a ≥ 5,00 es BTTS No (#88).

## Sólida / débil (en una frase por pata)
- **BTTS No @1,75 — media.** A favor: directos 4/6, River 6/10, contexto de final, modelo y mercado .536; en contra: Central 4/10, River puede anotar (Almada–Correa–Driussi), Central con zaga tocada y Campaz en duda.
- **River Menos 1,5 @1,52 — media-débil.** 8/10 y 6/10, directos 4/6; pero River viene de 6-1, el once es el ofensivo, la cuota es 1,52 (solo 0,02 sobre el mínimo: comprobar el cupón) y su «colchón» es +0,1.
- **Goles Menos 2,5 @1,57 — débil** (colchón −0,4; Central 4/10). **Goles Más 2,5 @2,42 — débil** (6/4; contexto en contra).
- **1T Empate @2,00 — débil-media** (sin serie, p ≈ 46 %); **1T Más 0,5 @1,52 — débil** (contra el guion).
- **Central o empate / Central marca — excluidas por la regla del usuario** (equipo débil por mercado), aunque Central tenga el mejor «no perdió» (10/10).
- **River gana @2,20 — débil:** modelo viejo .358 vs fair .432; L 0/10 (Central no perdió ninguno), directos 2/6.

## Lo que valen los candidatos (respuesta corta)
Con goles/resultado solo vale la pena **#88 (BTTS No)** y, como segunda opción, tener **«Goles River Menos 1,5»** como pata de reserva en un núcleo de tarjetas Menos/tiros al arco (precio real < 5,00, no cumple solo). #99 queda como lotería, #122 excluido por regla y #117/#86 descartados.

## Predicción comprobable para el `guion` (cuota ≥ 1,35, mercado directo)
«**Ambos marcan: No** (Betano @1,75): en los 90' al menos un equipo se queda en 0 (se espera 1-0, 0-1 o 0-0; marcador tipo directos 2026)». Segunda, p ≈ 46 %: «**1T Empate** @2,00 (sin goles por tiempo en la ficha)». Si el once oficial trae a Campaz fuera y la defensa de Central mermada, la predicción pasa a «River marca ≥ 1» y BTTS No pierde fuerza.

## Límites
Muestra de 10 por equipo (6 directos), mezcla de sedes y rivales de nivel muy distinto (6-1, 5-0); sin goles por tiempo ni 1T/2T con serie; el modelo está calibrado a un mercado de las 01:03 (no independiente); 1X2 movido desde entonces (Central 2,85 → 3,65 y River 2,62 → 2,20) (causa no encontrada); once oficial pendiente; criterios de tipsters sin verificar; el «X de 10 conjunto» de BTTS y de patas por tiempo no se puede calcular con `bb_conjunto.py` (lo calculé a mano para BTTS con las series de la ficha); 90' inferido, sin leer el reglamento del mercado.
