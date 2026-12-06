# Once Caldas – Independiente Santa Fe · goles y resultado (6-dic-2026, 18:30 Bogotá)

Fuentes: `fichas/ficha_...` (Sofascore, 10 + 10 + 6 directos), `informes/..._resultado.json` (modelo), `contexto/`, `notas/`, `arbitros/` (ValueStats 5-dic 22:36), cuotas Betano leídas 5-dic 21:52 Bogotá (una sola lectura, sin relectura de precio ni onces). Ficha de estrategia leída: `estrategias/goles_resultado.md`. Límites: onces sin publicar, sin goles por tiempo (1T/2T solo modelo + mercado), sin previa de Flashscore para este partido, sin precio real de Bet Builder (`mc-leg`), el campo `contexto.tabla` de la ficha dice «sin dato» pero `contexto/` y `notas/` sí traen la tabla (Sofascore, 5-dic ~23:25).

## Enfoque de mercados
Betano ofrece aquí: goles (total, local, visitante, 1T, 2T), ambos marcan, 1X2 + doble oportunidad, resultado 1T, resultado 2T, descanso/final (htft) y htft_o, hándicaps, córners y tarjetas. NO ofrece remates, tiros al arco, faltas, fueras, saques ni jugadores. Pesan goles Menos (partido cerrado, decisivo, esperado 2,1 pegado a la línea) y córners; el resultado es parejo.

## Lectura de goles-resultado (punto por punto de `estrategias/goles_resultado.md`)
1. **Esperado por equipo:** Once Caldas (1,0 a favor + 0,9 que concede Santa Fe)/2 = 0,95; Santa Fe (1,4 + 0,9)/2 = 1,15; total 2,1 (modelo 2,3; Betano 2,38). → Línea principal ≈ 2,25 de Betano: colchón ≈ 0. **Sin dato a favor ni en contra de Más; leve a favor de Menos 2,5 (+0,4) y 2,75 (+0,65).** Ojo: el esperado de Once Caldas (0,95) coincide con su tabla de liga (2 goles en 4 PJ = 0,5/PJ) pero su serie de 10 dice que marcó en 7 de 10 (mezcla de sedes/competiciones): **a favor de pocos goles locales**.
2. **Qué se juega y ritmo:** Group A ronda 5, Once 4.º (4 pts, GF 2 GC 5), Santa Fe 3.º (5 pts, GF 5 GC 3); importancia alta, `decisivo` = true, no derbi, sin `necesita_ganar` leído. Regla de la ficha: decisivo → primeros tiempos más cerrados. **A favor de Menos / 1T Menos / empate al descanso; en contra de «sí» temprano de ambos marcan.** Matiz: nadie «necesita» ganar por dato leído, así que no hay base para un 2T abierto.
3. **Bajas y once:** sin alineación publicada, bajas no anotadas. **Sin dato** (límite declarado; ninguna pata depende de un jugador).
4. **Alertas del modelo:** dos alertas «la simulación sin contexto se aleja 17 y 18 pts del mercado». **No se usa el modelo como argumento a favor de ninguna línea.** Se reporta p_modelo solo como referencia: en las líneas de goles/resultado queda a 0–3 pts de la probabilidad implícita (sin margen), o sea no aporta información independiente. `historial_vs_mercado` vacío.
5. **Ambos marcan:** Sí 4 de 10 (Once) y 3 de 10 (Santa Fe), directos 3 de 6 → **en contra de Sí**. No: 6 de 10 y 7 de 10, directos 3 de 6 → **a favor de No pero no cumple** (6 < 7). Santa Fe deja el arco en cero 7 de 10 veces, Once 6 de 10; ninguno de los dos «no deja el arco en cero» de forma regular.
6. **Resultado / doble oportunidad (regularidad ganó / no perdió):** ninguna selección cumple en ambos. 1X: 8 de 10 y 6 de 10, directos 4 de 6; 12: 6 y 8, D 4 de 6; X2: 6 y 6, D 4 de 6; 1: 4 y 4, D 2 de 6; X: 4 y 2, D 2 de 6; 2: 2 y 4, D 2 de 6. Probabilidad sin margen (Betano): 1 46,4 % · X 28,8 % · 2 24,7 %; modelo 47,3 / 29,2 / 23,5 (referencia, con alerta). Directos 2-2-2: sin sesgo.
7. **Descanso/final y 1T/2T (solo modelo y mercado, sin regularidad):**
   - Resultado 1T (Betano 1 @2,67 · X @1,98 · 2 @4,30; sin margen 33,7 / 45,4 / 20,9 %): el empate al descanso es lo más probable según el mercado y coincide con el enfoque del modelo («1T Menos y empate al descanso»). No hay serie de 1T: sin «X de 10».
   - Resultado 2T (1 @2,37 · X @2,37 · 2 @3,90; 38,4 / 38,4 / 23,3 %).
   - Goles 1T Menos 1,0 @1,67 (p modelo 58,7 % / mercado 58,2 %, EV −2,0 %); 1T Menos 1,5 @1,33 (73,3 %); 2T Menos 1,5 @1,60 (62,9 % / 60,0 %, EV +0,6 %, la única línea de goles con EV ≥ 0 del modelo, dentro del ruido y con alerta); 2T Más 0,5 @1,30.
   - htft (descanso/final): 1/1 @3,30 · X/X @4,55 · X/1 @4,70 · 2/2 @6,60 · X/2 @7,90 · el resto ≥ 15; margen ≈ 20 % (suma de 1/cuota ≈ 1,20), sin p del modelo en el registro: solo mercado. Ninguna llega a 1,50 con sentido salvo X/X, 1/1 y X/1, que son pata de resultado, no de goles.
8. **Hándicap:** europeo (3 vías) y asiático; Once Caldas −0,25 @1,72, −0,5 @1,98, 0 (DNB) @1,45; Santa Fe +0,5 @1,80, +0,75 @1,60. Sin regularidad de hándicap en la ficha.

## Tabla por línea (cuota ≥ 1,50 o ≥ 1,40 con «cumple»; L/V/D «X de n» = veces que se cumplió la línea; p_mod con alerta)
| Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p mod | p mercado | EV mod |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 2,5 | 1,65 | 2,1 | +0,40 | 7/10 | 7/10 | 3/6 | sí | 59,7 % | 57,3 % | −1,5 % |
| Total Menos 2,75 (asiática: 3 goles = media pérdida) | 1,50 | 2,1 | +0,65 | 7/10 | 7/10 | 3/6 | sí | 66,6 % | 64,4 % | −0,2 % |
| Total Menos 2,25 (asiática) | 1,85 | 2,1 | +0,15 | 4/10 | 2/10 | 1/6 | no | 53,7 % | 51,5 % | −0,7 % |
| Total Más 1,5 | 1,40 | 2,1 | +0,60 | 6/10 | 8/10 | 5/6 | no | 66,9 % | 68,6 % | −6,3 % |
| Total Más 1,75 / 2,0 | 1,50 / 1,65 | 2,1 | +0,35 / +0,10 | 3/10 | 3/10 | 3/6 | no | 62,6 / 56,5 % | 64,5 / 58,6 % | −6,2 / −6,8 % |
| Once Caldas Menos 1,5 | 1,62 | 0,95 | +0,55 | 7/10 | 8/10 | 3/6 | sí | 60,0 % | 58,4 % | −2,9 % |
| Once Caldas Más 0,5 | 1,27 | 0,95 | +0,45 | 7/10 | 7/10 | 4/6 | sí | 75,3 % | 76,3 % | −4,3 % |
| Santa Fe Más 0,5 | 1,53 | 1,15 | +0,65 | 6/10 | 6/10 | 5/6 | no | 61,0 % | 62,3 % | −6,6 % |
| Santa Fe Menos 1,5 | 1,29 | 1,15 | +0,35 | 8/10 | 6/10 | 4/6 | no | 76,6 % | 75,1 % | −1,2 % |
| Ambos marcan No | 1,80 | n/a | n/a | 6/10 | 7/10 | 3/6 | no | 53,2 % | 51,7 % | −4,3 % |
| Ambos marcan Sí | 1,91 | n/a | n/a | 4/10 | 3/10 | 3/6 | no | 46,8 % | 48,3 % | −10,6 % |
| 1X2: 1 / X / 2 | 2,05 / 3,30 / 3,85 | — | — | 4 / 4 / 2 | 4 / 2 / 4 | 2 / 2 / 2 de 6 | no | 46,8 / 29,3 / 23,8 % | 47,1 / 28,6 / 24,3 % | −4 / −3 / −8 % |
| 1X / X2 / 12 | 1,29 / 1,82 / 1,32 | — | — | 8 / 6 / 6 | 6 / 6 / 8 | 4 / 4 / 4 de 6 | no | 76,2 / 53,2 / 70,7 % | 75,7 / 52,9 / 71,4 % | −2 / −3 / −7 % |
| 1T Menos 1,0 | 1,67 | — | — | sin serie | sin serie | — | n/a | 58,7 % | 58,2 % | −2,0 % |
| 2T Menos 1,5 | 1,60 | — | — | sin serie | sin serie | — | n/a | 62,9 % | 60,0 % | +0,6 % |
Resto de líneas (Menos 3,5 @1,24 con 9/10 y 9/10; Menos 4,5 @1,08; local Menos 2,5/3,5; visitante Menos 2,5; Más 0,5 @1,09) cumplen pero pagan < 1,40: valen como seguro, no como pata de BB. Todas las demás líneas de la ficha y de Betano están en `registro/lineas.csv` (no se excluyó ninguna).

## Cuota y directos
EV = p·cuota − 1 es informativo: todo ronda −1 % a −7 % porque el modelo calca el precio. Directos (n = 6, `ficha` no trae `h2h` detallado, solo «D X de 6»): 2 victorias de cada uno y 2 empates; 3 de 6 con ≥ 3 goles (Menos 2,5 solo 3 de 6), ambos marcan 3 de 6 → los directos no confirman «pocos goles»: **en contra / neutros** frente a las series de 10.

## Contexto de ESTE partido (a favor / en contra para goles Menos)
- A favor: decisivo, ritmo cerrado del guion, esperado 2,1, Once Caldas con 2 goles en 4 PJ de liga (tabla Group A); Santa Fe tiene 5 GF y 3 GC en 4 PJ (el «cómo llega» resultado a resultado no se leyó).
- En contra: árbitro con 4 penales en sus últimos 20 partidos (0,20 por partido); directos con 3 de 6 de ≥ 3 goles; Once Caldas «viene subiendo» (2,3 goles en los últimos 3 partidos vs 1,9 de media) según contexto; 21 % de guion «abierto» del modelo (con alerta).
- Quién domina: Once Caldas algo más (48 % modelo; remates 14,9 a favor; xG 1,3 vs 1,0) pero con 47,7 % de posesión: no hay dominador claro.
- Equipo débil: Santa Fe es el no favorito por precio (3,85) pero está 3.º en la tabla y es el que más marca en la serie (1,4): por la regla del repo (fuera gol/resultado del equipo débil) quedan fuera X2 y «Santa Fe Más 0,5»; no se usa 2 ni «Santa Fe o empate» como pata del BB.

## Mejores líneas (para BB Boost, patas ≥ 1,50 preferidas)
1. Total Menos 2,5 @1,65: cumple (7/10 · 7/10), D 3/6, esperado 2,1, colchón +0,4. Respaldo: regularidad + contexto (decisivo, cerrado).
2. Once Caldas Menos 1,5 @1,62: cumple (7/10 · 8/10), D 3/6, colchón +0,55. Respaldo: regularidad + contexto (2 GF en 4 PJ). Es pata de gol del local favorito leve, pero limita su ataque en vez de exigirle marcar.
3. Ambos marcan No @1,80: 6/10 · 7/10, D 3/6, no cumple por una (Once 6). Respaldo: contexto (decisivo/cerrado) + regularidad parcial.
4. 2T Menos 1,5 @1,60 / 1T Menos 1,0 @1,67: solo modelo y mercado (EV +0,6 % / −2,0 %); sin serie de goles por tiempo.
5. Total Menos 2,75 @1,50 (asiática; no sumar a Menos 2,5, es la misma pata).
Más bajo de 1,50 con respaldo: Once Caldas Más 0,5 @1,27, Menos 3,5 @1,24.

## Qué rompe cada línea
- Menos 2,5 / Menos 2,75: gol temprano de Once Caldas (el guion «favorito golpea temprano» es 12 % del modelo) o penal (árbitro: 0,20 por partido) → 3+ goles; 3 de 6 directos ya fueron así.
- Once Menos 1,5: que Once Caldas gane 2-0 / 2-1 (el modelo da ≈ 40 % a que marque 2+).
- Ambos No: gol de Santa Fe con Once Caldas ya marcando; cae con cualquier 1-1 / 2-1 (3 de 6 en directos).
- 1T/2T: sin serie, un gol antes del 15' del 1T rompe 1T Menos 1,0.

## Advertencia para el BB (precio)
Las cuatro líneas anteriores son la MISMA historia («pocos goles / 1-0, 1-1 poco, 0-0, 1-0»), por lo que Betano bajará mucho el precio real: el producto de Menos 2,5 × Once Menos 1,5 × Ambos No = 4,81 ya está bajo 5,00 y el real saldrá menor. Tres patas de goles Menos casi seguro NO alcanzan 5,00 en el cupón. Para llegar necesitaría mezclar con otra familia (de la ficha: córners visitante Más 3,5 @1,62, 7/10 · 8/10, D 5/6; fuera de este agente) y leer `mc-leg` real. No se ha leído el precio BB: pendiente.

## Predicción comprobable para el `guion`
«Menos de 2,75 goles totales (2 o menos) y Once Caldas marca 1 gol o menos» (Betano Menos 2,75 @1,50 y Once Menos 1,5 @1,62, ambas ≥ 1,35; resultado esperado 1-0, 1-1 o 0-0, 0-1). Se califica con el marcador final a 90'. Matiz: el guion actual solo trae `goles_menos 2,75`.

## Honestidad de la muestra
n = 10 por equipo y 6 directos; «cumple» solo marca la regularidad, no la probabilidad; los criterios de tipsters no tienen resultados verificados; el modelo alerta y su p ≈ precio, así que no hay evidencia independiente de ventaja.
