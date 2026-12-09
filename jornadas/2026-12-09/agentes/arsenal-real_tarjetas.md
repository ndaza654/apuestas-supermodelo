# Arsenal FC – Real Madrid · Tarjetas y faltas (reevaluación con once OFICIAL)
Champions, fecha 6, 9-dic 15:00 Bogotá · árbitro Sven Jablonski · cuotas Betano leídas 13:52 (`bb/catalogo_ars_1352.json`) · once oficial Sofascore 13:53 (`onces_oficiales_arsenal_realmadrid_1353.md`).
Fuentes: `fichas/ficha_arsenal-fc-real-madrid.json` (series: Arsenal n=9, Madrid n=10, directos n=2), `sofascore/arsenal-fc-real-madrid.json` (series y desglose por tiempo `stats_1t`), `jugadores_sofascore/`, `arbitros/` (ValueStats), `informes/..._resultado.json` (p del modelo, corrido con cuotas del 8-dic), `estrategias/tarjetas_faltas.md`.

## Límites (siempre)
- Betano cuenta en puntos (amarilla 1, roja 2). La serie es de amarillas: la serie queda por debajo si hubo rojas. En los últimos 10 hubo rojas: Madrid 2 propias (6-dic Athletic, 28-nov Alavés) y 2 al rival (7-nov, 4-nov); Arsenal 1 propia (EFL Cup, Fleetwood). Con +2 por roja, 2 partidos del Madrid y 1 del Arsenal suben 1–2 puntos: puede añadir como mucho 1 de 10 a las líneas Más 4,5 / 5,5; no cambia las de 3,5.
- Árbitro: el repo tiene su promedio (ValueStats), no un modelo de árbitro. El modelo corrió con el árbitro «en neutro» (sin media de liga): su p no lo usa.
- Las p del modelo vienen de la corrida del 8-dic con cuotas del 8-dic. Betano BAJÓ las cuotas de tarjetas Más desde entonces (total Más 3,5: 1,62 → 1,80; Más 4,5: 2,22 → 2,57; Arsenal Más 1,5: 1,80 → 2,02; Madrid Más 2,5: 2,05 → 2,25; ambos 2+ Sí: 2,27 → 2,57; 1T Más 1,5: 2,10 → 2,30; faltas sin cambio). El mercado quitó ≈ 0,3 tarjetas esperadas; el EV de abajo con p del 8-dic es por tanto optimista en las Más. No se atribuye ese movimiento al once (no hay dato de cuándo se movió).
- 1T: la ficha dice «sin estadística por tiempo», pero Sofascore (`stats_1t`) sí trae amarillas por tiempo: calculé las series de 1T desde ahí (Arsenal n=9: falta el partido vs Dortmund; Madrid n=10). No están en la ficha ni en el modelo por equipo.
- Directos: la ficha usa los 2 últimos (2025). Sofascore guarda 5 (2006, 2006, 2019, 2025, 2025), los 3 viejos son de otra época.
- Dependencia entre equipos no modelada (ambos con N / más tarjetas: se multiplican o comparan series por separado).

## Lectura de tarjetas (puntos de `estrategias/tarjetas_faltas.md`)
1. **Árbitro** (peso alto, tipster): Jablonski 109 partidos, 3,83 amarillas y 0,09 rojas pp en total; últimos 20: 3,25 Y + 0,15 R = 3,40 tarjetas (>3,5: 50 %, >4,5: 25 %, >5,5: 15 %); últimos 10: 4,50. En Champions es bajo: 2026/27 4 partidos 2,75 Y pp, 2025/26 4 partidos 2,25, 24/25 1 partido 3,0, 23/24 1 partido 2,0 → 10 partidos, 2,5 Y pp; faltas CL 22,5 y 20,5 pp (≈ 21,2 en 10). Reparto en la muestra de 20: local 1,45 / visitante 1,80 Y. Penales 0,20 pp. **EN CONTRA de las líneas Más altas** (Más 4,5: el árbitro la pasa 25 %, el precio pide 39 %); neutro en Más 3,5 (50 % frente a 56 % del precio); favorece más al Madrid (visitante) que al Arsenal. Aviso de la regla: «si el árbitro promedia menos que la línea, la señal de Más no vale»: aquí promedia 3,4–3,55 puntos (3,25 + 0,15×2) frente a línea 3,5: justo en la línea.
2. **Qué se juegan:** Champions fecha 6; Arsenal 7.º (11 pts, 5 empates seguidos) necesita ganar; Madrid 2.º (15 pts) le sirve el empate; importancia alta (modelo: tarjetas ×1,10). No es derbi. **A favor** moderado (un equipo que necesita ganar y otro cómodo; ninguno decisivo). Es un contexto leído por posición en tabla, no por prensa (la previa de Flashscore solo habla de 1X y bajas).
3. **Estilo / quién domina:** los dos dominan la posesión en sus partidos (59,9 % Arsenal, 58,9 % Madrid), el favorito comete menos faltas (tipster): faltas propias 9,7 y 9,0 pp. **En contra de faltas altas**; ver «Faltas» abajo.
4. **Marcador:** modelo goles ≈ 3,0 (partido abierto 31,5 %, favorito golpea temprano 8 %, trabado 9 %). Un partido abierto con goleada trae menos tarjetas; uno cerrado más. **Sin dato claro**, ligeramente en contra de Más 4,5+.
5. **Faltas esperadas:** ficha 23,85 (≥ 26 sube / ≤ 21 baja): zona neutra; modelo 23,3. Pero el esperado mezcla lo que el rival concede (14,6 y 14,4 faltas contra pp, rivales más débiles que se encierran): contra un rival de su nivel lo razonable es acercarse a las propias (9,7 + 9,0 = 18,7), aunque Arsenal necesite presionar. Lectura mía, no calculada. Árbitro CL 21,2 pp. **Neutro / ligeramente en contra de Más.**
6. **Directos (ficha n=2):** 5 y 5 amarillas (2025-04-16: 2+3; 2025-04-08: 1+4); en 1T: 3 y 0. Con los 5 de Sofascore: 5, 5, 7, 5, 4 (todos > 3,5; 4 de 5 > 4,5). Faltas 33 y 17. **A favor de Más 3,5 y 4,5** (n 2 / n 5, con árbitros distintos).
7. **Regularidad:** abajo, línea por línea; ninguna línea ≥ 1,50 llega a ≥ 7 de 10 en los dos equipos (ver tabla). Las series de la ficha cuentan partidos contra rivales muy distintos (Madrid en LaLiga, Arsenal en Premier).
8. **Nivel europeo:** puntos = amarillas × 1,04, faltas × 1,06 (tipster sin verificar): +0,2 tarjetas; en los dos equipos, sus 4 partidos de Champions de la serie dan 3, 4, 4 y 2 amarillas en total (media 3,25; Más 3,5: 2 de 4; Más 4,5: 0 de 4). **En contra de Más 4,5+, neutro en 3,5.**

## Once oficial → efecto en tarjetas y faltas
Historial Sofascore (últimos 8–10 partidos; Y/90 y faltas/90 = amarillas y faltas cometidas):
- Madrid: **Vinícius fuera** (0 Y en 525 min, 0,69 F/90, pero RECIBE 18 faltas en 7 partidos, 2,6 por partido): Arsenal comete menos faltas/amarillas en esa banda; efecto sobre las tarjetas del Madrid = ninguno directo (no ve amarillas). **Rüdiger fuera**: 1 Y en 405 min (0,22 Y/90), Konaté entra (sin historial en el repo y sin jugar los dos últimos, según la previa). **Valverde de lateral** (0 Y, 0,68 F/90). **Pivote Tchouaméni (3 Y + 1 R en 483 min = 0,56 Y/90, 1,12 F/90) + Camavinga (2 Y, 2,74 F/90 —el que más faltas comete del Madrid—, 0,37 Y/90)**: los dos más proclives titulares: **a favor** de Madrid Más 1,5 y total Más. Güler de mediapunta (0 Y, 0,13 F/90) y Mbappé (0,22 F/90) casi no faltan; Bellingham 2 Y + 1 R en 756 min; Cucurella 1 Y, 1,79 F/90.
- Arsenal: **Konsa por Saliba** (Konsa sin historial en el repo: «sin dato»; Saliba tenía 1 Y en 1 partido, muestra inútil). **Rice (2 Y, 0,29 Y/90, 0,72 F/90) + Lewis-Skelly (2 Y en 315 min = 0,57 Y/90, 2,0 F/90)** titulares: Lewis-Skelly es el más proclive; a favor de Arsenal Más 1,5. Timber 2 Y (0,32 Y/90), Gabriel 0 Y en 810 min, Hincapié 0 Y, Ødegaard 0 Y.
- Balance: el pivote de ambos conserva los jugadores que más amonestan, la baja de Vinícius quita al que más faltas recibe: **efecto neto ligeramente a favor de tarjetas Más en los dos equipos**, algo menos de faltas del Arsenal hacia su izquierda. En el mercado de jugadores Betano paga Camavinga 2,62 y Tchouaméni 2,77 a recibir tarjeta (los dos más probables), Rice 3,30, Lewis-Skelly 3,50 (eso es del agente `jugadores`).

## Tabla por línea (cuotas 13:52; X de n = en cuántos de sus últimos partidos se cumplió; local = Arsenal n=9, visitante = Madrid n=10; «cumple» = ≥ 7 de 10 en AMBOS; en líneas de equipo, local = lo que el Arsenal recibe y el visitante-rival-conceder = lo que reciben los rivales del Madrid, según la ficha)
Solo líneas ≥ 1,50 (para BB) y las que importan. Esperado de la ficha: total 5,15 (Arsenal 2,56, Madrid 2,59). p y EV: modelo del 8-dic (optimista en Más, ver límites); EV = p·cuota−1 con la cuota de 13:52.

| Línea | Cuota | Esperado | Colchón | Arsenal | Madrid | Directos | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|
| Total Más 3,5 | 1,80 | 5,15 | +1,65 | 6 de 9 | 7 de 10 | 2 de 2 | No (6 de 9) | 61,5 % | +10,8 % |
| Total Más 4,5 | 2,57 | 5,15 | +0,65 | 5 de 9 | 4 de 10 | 2 de 2 | No | 44,0 % | +13,2 % |
| Total Menos 3,5 | 1,95 | 5,15 | −1,65 | 3 de 9 | 3 de 10 | 0 de 2 | No | 38,5 % | −25 % |
| Total Menos 4,5 | 1,47 (<1,50) | 5,15 | −0,65 | 4 de 9 | 6 de 10 | 0 de 2 | No | 56,0 % | −18 % |
| Arsenal Más 1,5 (≥2) | 2,02 | 2,56 | +1,06 | 6 de 9 | rivales del Madrid ≥2: 8 de 10 | 1 de 2 | No (6 de 9) | 54,1 % | +9,3 % |
| Arsenal Menos 1,5 | 1,75 | 2,56 | −1,06 | 3 de 9 | 2 de 10 | 1 de 2 | No | 45,9 % | −20 % |
| Madrid Más 2,5 (≥3) | 2,25 | 2,59 | +0,09 | rivales del Arsenal ≥3: 6 de 9 | 5 de 10 | 2 de 2 | No | 47,8 % | +7,6 % |
| Madrid Menos 2,5 | 1,60 | 2,59 | −0,09 | 3 de 9 | 5 de 10 | 0 de 2 | No | 52,2 % | −16 % |
| Más tarjetas: Madrid (= hándicap Madrid −0,5) | 1,72 | — | — | rival>Arsenal: 4 de 9 | Madrid>rival: 2 de 10 | 2 de 2 (Madrid 3 y 4 contra 2 y 1) | No | 55,5 % | −4,5 % |
| Hándicap Arsenal +0,5 (Arsenal ≥ Madrid) | 2,05 | — | — | Arsenal ≥ rival: 5 de 9 | Madrid ≤ rival: 8 de 10 | 0 de 2 | No | 44,5 % | −8,8 % |
| Ambos con 2+ tarjetas: Sí | 2,57 | 2,56 y 2,59 | — | ≥2: 6 de 9 | ≥2: 5 de 10 | 1 de 2 | No | 43,8 % | +12,6 % |
| Ambos con 1+ tarjeta: Sí | 1,33 (<1,50) | — | — | 8 de 9 | 9 de 10 | 2 de 2 | Sí | 79,4 % | — |
| Tarjeta en ambos tiempos: Sí (cualquier equipo, 1T y 2T) | 1,52 | — | — | 7 de 9 (Sofascore) | 5 de 10 (Sofascore) | — (1T directos 3 y 0) | No | sin modelo | sin p |
| 1T total Más 1,5 | 2,30 | 1,58 (calc. propio) | +0,08 | 3 de 9 | 4 de 10 | 1 de 2 | No | 44,1 % | +1,5 % |
| 1T total Menos 1,5 | 1,57 | 1,58 | −0,08 | 6 de 9 | 6 de 10 | 1 de 2 | No (6 de 10) | 55,9 % | −12,3 % |
| 1T Arsenal Menos 0,5 | 1,67 | 0,78 | — | 6 de 9 (propio 0 en 1T) | 4 de 10 (rivales del Madrid 0) | — | No | sin modelo | sin p |
| 1T Madrid Más 0,5 | 1,67 | 0,80 | — | rivales del Arsenal ≥1 en 1T: 7 de 9 | 3 de 10 | — | No | sin modelo | sin p |
| Faltas total Más 22,5 | 1,85 | 23,85 | +1,35 | 6 de 10 | 5 de 10 | 1 de 2 | No | 55,3 % | +2,4 % |
| Faltas total Menos 22,5 | 1,88 | 23,85 | −1,35 | 4 de 10 | 5 de 10 | 1 de 2 | No | 44,7 % | −16 % |
| Faltas Arsenal Más 10,5 | 1,78 | 12,05 | +1,55 | 4 de 10 | rivales del Madrid ≥11: 7 de 10 | 1 de 2 | No | 55,6 % | −1,0 % |
| Faltas Arsenal Menos 10,5 | 1,98 | 12,05 | −1,55 | 6 de 10 | 3 de 10 | 1 de 2 | No | 44,4 % | −12 % |
| Faltas Madrid Más 11,5 | 1,78 | 11,8 | +0,30 | rivales del Arsenal ≥12: 9 de 10 | 2 de 10 | 1 de 2 | No | 56,0 % | −0,4 % |
| Faltas Madrid Menos 11,5 | 1,95 | 11,8 | −0,30 | 1 de 10 | 8 de 10 | 1 de 2 | No | 44,0 % | −14 % |

Líneas ≥ 1,50 que NO existen o están bajo 1,50 en Betano 13:52: total Más 2,5 (1,36), Madrid Más 1,5 (1,44), Arsenal Más 0,5 (1,23), 1T Más 0,5 (1,36), Arsenal +1,5 (1,40): no sirven como pata de BB. 1T Arsenal/Madrid Más 1,5: 6,2 y 4,0 (X de 10 bajo, 1T Arsenal 0 de 9 con ≥2 propias salvo 1).
Para 1T y «ambos tiempos»: la ficha no trae el desglose; los X de n salen de `stats_1t` de Sofascore (calculo propio, a verificar).

## «Ambos con N» y «más que»
- Ambos 1+ Sí (1,33): Arsenal 8 de 9, Madrid 9 de 10, directos 2 de 2; modelo 79 %; precio bajo 1,50.
- Ambos 2+ Sí (2,57): Arsenal 6 de 9, Madrid 5 de 10 (no cumple); multiplicando las dos tasas simples sale ≈ 33 % (el precio pide 39 %); el modelo da 43,8 %. La dependencia entre equipos NO está modelada en la ficha: un partido caliente sube las dos a la vez. Sin respaldo claro; si el modelo tiene razón el EV es +12 %, si la serie, −15 %.
- Madrid más tarjetas (1,72) / Arsenal ≥ Madrid (2,05): Madrid ha recibido más que su rival solo en 2 de 10 partidos (en 6 recibió menos); los rivales del Arsenal recibieron más que Arsenal en 4 de 9 y empataron en 3. La serie apoya poco «Madrid más»; el modelo (55,5 %) sigue al precio. El árbitro da más amarillas al visitante (1,80 contra 1,45 en 20 partidos). Dato mixto; no recomendable.

## Las 3 mejores patas (ninguna ≥ 7 de 10 en ambos; se dice «no cumple» y se muestra igual)
1. **Tarjetas total Más 3,5 @1,80** — Arsenal 6 de 9, Madrid 7 de 10 (n 9/10), esperado 5,15 (+1,65), directos 2 de 2 (5 de 5 ampliados), modelo 61,5 %/EV +10,8 % (p del 8-dic; el precio implica ≈ 55,6 %). Árbitro neutro (50 % >3,5 en 20 partidos; CL 2,5 Y pp). Once: pivotes proclives (Tchouaméni, Camavinga, Lewis-Skelly, Rice) titulares = a favor; Vinícius fuera = sin efecto en tarjetas propias. Es la línea con más colchón que no es casi segura.
2. **Arsenal Más 1,5 (≥2 tarjetas) @2,02** — Arsenal 6 de 9, rivales del Madrid ≥2 en 8 de 10, esperado 2,56 (+1,06), modelo 54,1 %/EV +9,3 %. Contexto: Arsenal necesita ganar (5 empates seguidos), si el partido se atasca se vuelca y comete faltas tácticas. Once: Lewis-Skelly (0,57 Y/90) y Rice titulares = a favor; Konsa sin historial (sin dato); Vinícius fuera = en contra leve (menos faltas que hacerle). En contra: árbitro da 1,45 al local frente a 1,80 al visitante.
3. **Tarjeta en ambos tiempos: Sí @1,52** (apoyo de menor cuota) — Arsenal 7 de 9, Madrid 5 de 10 (12 de 19 = 63 %; el precio pide 66 %); sin modelo y sin ficha (cálculo propio con Sofascore `stats_1t`); no depende de que el partido tenga muchas tarjetas, solo de que haya una en cada tiempo; árbitro CL bajo (2,5 Y pp) y el 1T del Madrid tiene 0 tarjetas en 4 de 10. Es la pata más débil de las tres por falta de modelo; alternativa mejor documentada pero más arriesgada: **Ambos 2+ Sí @2,57** (ver arriba).
Aviso de armado: las tres son de la misma familia y Betano baja el precio BB cuando las patas se parecen: una sola pata de tarjetas (la 1) en el combo, las demás de otros mercados. Regla del 25-nov: si menos de 2 de 3 patas cumplen el 7 de 10 el combo se marca «no recomendado»; con tarjetas aquí no se puede aportar una pata que cumpla. Contexto leído a favor (Arsenal necesita ganar, pivotes), pero es contexto de tabla, no de prensa.

## Faltas (≥ 1,50)
Ninguna cumple. La más respaldada por datos propios es **Faltas Madrid Menos 11,5 @1,95** (Madrid 8 de 10 con ≤ 11, propia 9,0 pp) pero los rivales del Arsenal cometen ≥ 12 casi siempre (9 de 10 contra), y como equipo que se defiende (visitante) comete más; no recomendada. Faltas total (22,5): fifty-fifty, ficha Más +1,35 pero con la lectura de ritmo (equipos dominadores, árbitro CL 21,2) tira a Menos; ninguna lo respalda con ≥ 7. Once: Camavinga (2,74 F/90), Lewis-Skelly (2,0), Cucurella (1,79) suben faltas; Vinícius fuera (quien las recibe más) las baja: neto sin efecto.

## Predicción comprobable para el `guion` (antes del partido)
- «Tarjetas totales del partido ≥ 4 (Más 3,5 @1,80)»: 4 o más puntos (amarillas + 2×rojas). Sin cuota inferior a 1,35. Se califica con el total de Sofascore/Flashscore.
- «Arsenal recibe ≥ 2 tarjetas (@2,02)».
- No pronosticar «Madrid más tarjetas» (serie en contra) ni «tarjeta antes del 30'» (sin dato).
- El guion sigue sin predicciones en `notas/`; esta es la propuesta (no se escribió en `notas/`).
