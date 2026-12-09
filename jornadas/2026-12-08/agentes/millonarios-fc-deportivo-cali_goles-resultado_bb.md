# Goles y resultado para BB Boost: Millonarios FC – Deportivo Cali (8-dic-2026, 20:15 Bogotá)

Escrito 8-dic ≈ 19:50 Bogotá. Agente goles-resultado. Solo lectura; no es apuesta.

## Enfoque de mercados (qué pesa aquí)
Goles totales, resultado (1X2 / doble oportunidad), ambos marcan y los mercados de 1T/2T/descanso-final **que Betano ofrece en el Bet Builder** (catálogo leído 19:24, `bb/catalogo_1924.json`). Mercados de jugador, remates y faltas no están en el Bet Builder de este partido. El hándicap del resultado (mercado 408) viene **vacío** en el catálogo: no hay hándicap para BB.

## Qué se leyó y qué no (límites)
- Cuotas: catálogo del Bet Builder 8-dic 19:24 (frescas). La ficha y el modelo se hicieron con la lectura del 7-dic 21:12: **las cuotas se movieron** (1: 1,53→1,62; X 4,10→3,70; 2 6,50→6,20; Menos 2,5 1,78→1,65; Más 2,5 1,98→2,15). El mercado ahora espera menos goles y a Millonarios algo menos favorito. Todo «p mercado» de abajo usa las cuotas de 19:24; «p modelo» usa las de 7-dic.
- Once: OFICIAL (Sofascore, `confirmed = true`, 19:30), ver `onces_oficiales_1935.md`.
- Árbitro: José Alexander Ortiz Novoa (Sofascore: 5,74 amarillas por partido, 0,40 rojas); no hay dato de penales en el repo. Para goles es un matiz mínimo.
- **Sin goles por tiempo:** la ficha (y `sofascore/<clave>.json`: `stats_1t` trae xG, córners, remates, tiros al arco, faltas, fueras de juego, saques, amarillas, pero **no goles**) no tiene goles de 1T/2T. Todo lo de 1T, 2T, descanso/final y «ambos marcan 1T» es **solo modelo y mercado, sin regularidad**. No se inventa.
- Contexto de la tabla leído 7-dic ≈ 23:30 (Sofascore): puede haber cambiado si hoy hay otros resultados. No se leyó Flashscore (sin previa ni prensa).
- Regularidad: últimos 10 de cada equipo (cualquier sede, todas las competiciones de la muestra) y 6 directos; goles de partido completo. Marcas calculadas desde `entradas/<clave>.json` y coinciden con la ficha.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
1. **Esperado de goles por equipo** → dato: Millonarios (hace 1,3; Cali concede 1,2) = 1,25; Cali (hace 1,3; Millonarios concede 0,6) = 0,95; **total 2,20**; mercado hoy ≈ 2,3. **A favor** de Menos 2,5 (+0,30) y de Millonarios menos goleador de lo que dice el precio; **en contra** de «Millonarios gana cómodo»: la diferencia esperada por los datos es solo +0,30 goles, mientras el precio (59 % sin margen) pide bastante más. Colchón informativo.
2. **Qué se juega y ritmo** → dato: cuadrangular B, fecha 6 de 6; Millonarios 1.º con 8 pts **necesita ganar**; Cali 4.º con 3 pts, sin opción (0 victorias, 3 empates en el cuadrangular); partido «decisivo». **A favor** de goles Menos / 1T cerrado y de «Millonarios va por el partido»; **en contra** de Más (la regla de tipsters dice que el favorito que no va por delante abre el 2T, pero eso necesita que no marque pronto). Además el partido de Bucaramanga–América es simultáneo: se juegan igual a las 20:15 (si Bucaramanga gana, Millonarios solo sirve ganando).
3. **Bajas y once** → dato (OFICIAL): Millonarios sale con Castro + Contreras arriba, Cuadrado–Ureña–Estupiñán en el medio, Burrai en el arco: **5 de 11 cambian frente al probable y entran justo los que estaban en duda/baja (Ureña, Estupiñán, Contreras)**. Cali: 4-2-3-1 con Dinenno solo, sin ausentes. **A favor** de que Millonarios tenga más gol del que mostraban los últimos partidos (0 goles en 4 de sus últimos 10) y de «Millonarios gana»/Más goles del local; **en contra** de Menos 1,5 de Millonarios y de «Cali no marca» sin cambios. Efecto neto sobre Menos 2,5: ligeramente en contra (el ataque completo suma). Sin datos de Cali en 1T.
4. **Alertas del modelo** → `alertas`: 3 alertas de **córners** de equipo (16–22 pts); **ninguna toca goles ni resultado**. En goles/resultado el modelo está calibrado a las cuotas del 7-dic (`lambdas_mercado` 1,83/0,72) y por eso casi copia el precio: **no es evidencia independiente** y además quedó viejo (ver límites). El modelo da Millonarios 65,9 %, empate 21,8 %, Cali 12,3 %; el mercado de 19:24 sin margen da 58,9 / 25,8 / 15,4: **la diferencia (≈7 pts) es el movimiento de cuotas desde el 7-dic más el ajuste de contexto, no una ventaja**. No lo uso como argumento a favor.
5. **Ambos marcan** → dato: Sí 4 de 10 (Millonarios) · 6 de 10 (Cali) · directos 3 de 6; No 6 · 4 · 3 de 6. Ninguno cumple. **A favor de No:** Millonarios deja el arco en cero en 5 de 10 y concede 0,6 por partido; el contexto «partido decisivo → Sí llega tarde». **En contra de No:** Cali marcó en 8 de sus últimos 10 y la lectura del 2T abierto; Millonarios con ataque completo. Mercado: Sí 44 % / No 56 % sin margen.
6. **Resultado / doble oportunidad** → dato: «Millonarios gana (1)» 4 de 10 (él) y Cali perdió 2 de 10, directos 1 de 6 (4 de 6 empates); **1X** 8 y 8 de 10 (cumple, pero a 1,14 queda bajo 1,50). «Cali o empate» 6 / 8 / 5 de 6 (no cumple). **A favor de 1:** necesita ganar, once completo, mejor defensa del grupo (2 GC), local, Cali sin victorias en el cuadrangular. **En contra:** solo ganó 4 de sus 10 (dos 4-1, un 1-0 y un 2-0), 4 empates de 6 directos (0-0, 1-1, 0-0, 3-3), los datos esperan solo +0,30 de diferencia.
7. **Descanso/final y 1T/2T** → **solo modelo y mercado.** Sin regularidad. Mercado 1T: Millonarios 43 % / empate 42 % / Cali 16 %. 1T «Más 1,5» 33 %; 2T «Más 1,5» 38 %.
8. **Hándicap** → el catálogo del BB trae el mercado 408 y el 407 (1T) **vacíos**: no se ofrece hándicap en el Bet Builder de este partido (los hándicaps de la ficha/modelo eran de la lectura anterior de líneas).

## Tabla por línea (todas las que Betano ofrece en el BB con cuota ≥ 1,50; el detalle numérico completo de goles/resultado)
Lectura: L = local (Millonarios, sus últimos 10); V = visitante (Cali, sus últimos 10; para resultado/doble oportunidad se mira lo que le pasó a Cali, p. ej. «1» = Cali perdió); D = últimos 6 directos. «n/d» = sin dato por tiempo. EV = p modelo × cuota − 1 con p de precios del 7-dic: **no decide**. Las filas con p mercado sin margen tomadas de pares de líneas inflan las colas (Menos 0,5, Más 4,5).

| Mercado | Selección | Cuota (19:24) | Esperado / colchón | L / V / directos (X de n) | Cumple 7 de 10 en ambos | p mercado sin margen | p modelo (precios 7-dic) | p·cuota−1 (modelo) |
|---|---|---|---|---|---|---|---|---|
| Resultado | 1 (Millonarios FC) | 1.62 | — | L 4/10 · V 2/10 · D 1/6 | no | 59% | 65% | +0.06 |
| Resultado | X (empate) | 3.7 | — | L 4/10 · V 6/10 · D 4/6 | no | 26% | 22% | -0.20 |
| Resultado | 2 (Deportivo Cali) | 6.2 | — | L 2/10 · V 2/10 · D 1/6 | no | 15% | 13% | -0.19 |
| Goles totales | Menos 0.5 | 6.8 | 2.20 / -1.70 | L 3/10 · V 2/10 · D 2/6 | no | 14% | 8% | -0.49 |
| Goles totales | Menos 1.5 | 2.85 | 2.20 / -0.70 | L 5/10 · V 2/10 · D 3/6 | no | 33% | 28% | -0.20 |
| Goles totales | Más 2.5 | 2.15 | 2.20 / -0.30 | L 3/10 · V 5/10 · D 2/6 | no | 43% | 47% | +0.00 |
| Goles totales | Menos 2.5 | 1.65 | 2.20 / +0.30 | L 7/10 · V 5/10 · D 4/6 | no | 57% | 53% | -0.12 |
| Goles totales | Más 3.5 | 3.75 | 2.20 / -1.30 | L 2/10 · V 3/10 · D 2/6 | no | 25% | 24% | -0.10 |
| Goles totales | Más 4.5 | 6.8 | 2.20 / -2.30 | L 2/10 · V 1/10 · D 1/6 | no | 14% | 11% | -0.28 |
| Doble oportunidad | Deportivo Cali o Empate | 2.37 | — | L 6/10 · V 8/10 · D 5/6 | no | 41% | 35% | -0.17 |
| Ambos marcan | Sí | 2.12 | — | L 4/10 · V 6/10 · D 3/6 | no | 44% | 44% | -0.07 |
| Ambos marcan | No | 1.65 | — | L 6/10 · V 4/10 · D 3/6 | no | 56% | 56% | -0.07 |
| Resultado 1T | 1T: Millonarios FC | 2.12 | — | sin dato (no hay goles por tiempo) | n/d | 43% | 45% | -0.05 |
| Resultado 1T | 1T: Empate | 2.15 | — | sin dato (no hay goles por tiempo) | n/d | 42% | 42% | -0.09 |
| Resultado 1T | 1T: Deportivo Cali | 5.8 | — | sin dato (no hay goles por tiempo) | n/d | 16% | 13% | -0.25 |
| Goles 1T total | Menos 0.5 | 2.7 | — | sin dato (no hay goles por tiempo) | n/d | 34% | 33% | -0.10 |
| Goles 1T total | Más 1.5 | 2.82 | — | sin dato (no hay goles por tiempo) | n/d | 33% | 30% | -0.15 |
| Goles 1T total | Más 2.5 | 6.4 | — | sin dato (no hay goles por tiempo) | n/d | 15% | 10% | -0.37 |
| Goles 1T total | Más 3.5 | 11.25 | — | sin dato (no hay goles por tiempo) | n/d | 8% | — | — |
| Goles Millonarios FC | Menos 0.5 | 4.35 | 1.25 / -0.75 | L 4/10 · V 4/10 · D 2/6 | no | 21% | 15% | -0.36 |
| Goles Millonarios FC | Más 1.5 | 1.87 | 1.25 / -0.25 | L 3/10 · V 4/10 · D 1/6 | no | 50% | 55% | +0.02 |
| Goles Millonarios FC | Menos 1.5 | 1.87 | 1.25 / +0.25 | L 7/10 · V 6/10 · D 5/6 | no | 50% | 45% | -0.15 |
| Goles Millonarios FC | Más 2.5 | 3.6 | 1.25 / -1.25 | L 2/10 · V 1/10 · D 1/6 | no | 26% | 26% | -0.06 |
| Goles Deportivo Cali | Más 0.5 | 1.82 | 0.95 / +0.45 | L 5/10 · V 8/10 · D 3/6 | no | 51% | 51% | -0.07 |
| Goles Deportivo Cali | Menos 0.5 | 1.93 | 0.95 / -0.45 | L 5/10 · V 2/10 · D 3/6 | no | 49% | 49% | -0.06 |
| Goles Deportivo Cali | Más 1.5 | 4.8 | 0.95 / -0.55 | L 1/10 · V 4/10 · D 2/6 | no | 19% | 16% | -0.23 |
| Goles Deportivo Cali | Más 2.5 | 10.5 | 0.95 / -1.55 | L 0/10 · V 1/10 · D 2/6 | no | 9% | — | — |
| Descanso/final | Millonarios FC / Millonarios FC | 2.37 | — | sin dato (no hay goles por tiempo) | n/d | 35% | 40% | -0.06 |
| Descanso/final | Millonarios FC / Empate | 17 | — | sin dato (no hay goles por tiempo) | n/d | 5% | 4% | -0.32 |
| Descanso/final | Millonarios FC / Deportivo Cali | 75 | — | sin dato (no hay goles por tiempo) | n/d | 1% | 1% | -0.33 |
| Descanso/final | Empate / Millonarios FC | 4.3 | — | sin dato (no hay goles por tiempo) | n/d | 19% | 22% | -0.03 |
| Descanso/final | Empate / Empate | 4.9 | — | sin dato (no hay goles por tiempo) | n/d | 17% | 14% | -0.30 |
| Descanso/final | Empate / Deportivo Cali | 12 | — | sin dato (no hay goles por tiempo) | n/d | 7% | 6% | -0.32 |
| Descanso/final | Deportivo Cali / Millonarios FC | 30 | — | sin dato (no hay goles por tiempo) | n/d | 3% | 3% | -0.17 |
| Descanso/final | Deportivo Cali / Empate | 17.5 | — | sin dato (no hay goles por tiempo) | n/d | 5% | 4% | -0.38 |
| Descanso/final | Deportivo Cali / Deportivo Cali | 10 | — | sin dato (no hay goles por tiempo) | n/d | 8% | 7% | -0.34 |
| Goles 1T Millonarios FC | Más 0.5 | 1.72 | — | sin dato (no hay goles por tiempo) | n/d | 54% | — | — |
| Goles 1T Millonarios FC | Menos 0.5 | 2.05 | — | sin dato (no hay goles por tiempo) | n/d | 46% | — | — |
| Goles 1T Millonarios FC | Más 1.5 | 4.3 | — | sin dato (no hay goles por tiempo) | n/d | 22% | — | — |
| Goles 1T Millonarios FC | Más 2.5 | 9.75 | — | sin dato (no hay goles por tiempo) | n/d | 10% | — | — |
| Goles 1T Deportivo Cali | Más 0.5 | 3.05 | — | sin dato (no hay goles por tiempo) | n/d | 31% | — | — |
| Goles 1T Deportivo Cali | Más 1.5 | 9.75 | — | sin dato (no hay goles por tiempo) | n/d | 10% | — | — |
| Goles 2T total | Menos 0.5 | 3.15 | — | sin dato (no hay goles por tiempo) | n/d | 30% | 24% | -0.26 |
| Goles 2T total | Más 1.5 | 2.5 | — | sin dato (no hay goles por tiempo) | n/d | 38% | 42% | +0.05 |
| Goles 2T total | Menos 1.5 | 1.52 | — | sin dato (no hay goles por tiempo) | n/d | 62% | 58% | -0.12 |
| Goles 2T total | Más 2.5 | 5.6 | — | sin dato (no hay goles por tiempo) | n/d | 17% | 17% | -0.04 |
| Total de goles (rango) | 0-2 | 1.65 | — | L 7/10 · V 5/10 · D 4/6 | no | — | — | — |
| Total de goles (rango) | 1-2 | 1.82 | — | L 4/10 · V 3/10 · D 2/6 | no | — | — | — |
| Total de goles (rango) | 2-4 | 1.52 | — | L 3/10 · V 7/10 · D 2/6 | no | — | — | — |
| Total de goles (rango) | 3-4 | 2.45 | — | L 1/10 · V 4/10 · D 1/6 | no | — | — | — |
| Total de goles (rango) | 3-5 | 2.12 | — | L 3/10 · V 5/10 · D 1/6 | no | — | — | — |
| Total de goles (rango) | 3-6 | 2.02 | — | L 3/10 · V 5/10 · D 2/6 | no | — | — | — |
| Total de goles (rango) | 5-6 | 7.5 | — | L 2/10 · V 1/10 · D 1/6 | no | — | — | — |
| Total de goles (rango) | 0-1 | 2.85 | — | L 5/10 · V 2/10 · D 3/6 | no | — | — | — |
| Total de goles (rango) | 2-3 | 1.95 | — | L 3/10 · V 5/10 · D 1/6 | no | — | — | — |
| Total de goles (rango) | 4-6 | 3.95 | — | L 2/10 · V 3/10 · D 2/6 | no | — | — | — |
| Ambos marcan 1T | Sí | 4.75 | — | sin dato (no hay goles por tiempo) | n/d | 20% | — | — |
| Goles 2T Millonarios FC | Más 0.5 | 1.6 | — | sin dato (no hay goles por tiempo) | n/d | 58% | — | — |
| Goles 2T Millonarios FC | Menos 0.5 | 2.25 | — | sin dato (no hay goles por tiempo) | n/d | 42% | — | — |
| Goles 2T Millonarios FC | Más 1.5 | 3.7 | — | sin dato (no hay goles por tiempo) | n/d | 25% | — | — |
| Goles 2T Millonarios FC | Más 2.5 | 8.5 | — | sin dato (no hay goles por tiempo) | n/d | 11% | — | — |
| Goles 2T Deportivo Cali | Más 0.5 | 2.77 | — | sin dato (no hay goles por tiempo) | n/d | 34% | — | — |
| Goles 2T Deportivo Cali | Más 1.5 | 8.75 | — | sin dato (no hay goles por tiempo) | n/d | 11% | — | — |
| Resultado+Goles 1.5 | Millonarios FC y Más 1.5 | 2.05 | — | L 3/10 · V 2/10 · D 0/6 | no | 40% | — | — |
| Resultado+Goles 1.5 | Millonarios FC y Menos 1.5 | 5.3 | — | L 1/10 · V 0/10 · D 1/6 | no | 16% | — | — |
| Resultado+Goles 1.5 | Deportivo Cali y Más 1.5 | 9 | — | L 1/10 · V 2/10 · D 1/6 | no | 9% | — | — |
| Resultado+Goles 1.5 | Deportivo Cali y Menos 1.5 | 12.5 | — | L 1/10 · V 0/10 · D 0/6 | no | 7% | — | — |
| Resultado+Goles 1.5 | Empate y Más 1.5 | 5.2 | — | L 1/10 · V 4/10 · D 2/6 | no | 16% | — | — |
| Resultado+Goles 1.5 | Empate y Menos 1.5 | 6.8 | — | L 3/10 · V 2/10 · D 2/6 | no | 12% | — | — |
| Resultado+Goles 2.5 | Millonarios FC y Más 2.5 | 2.77 | — | L 2/10 · V 2/10 · D 0/6 | no | 31% | — | — |
| Resultado+Goles 2.5 | Millonarios FC y Menos 2.5 | 3.15 | — | L 2/10 · V 0/10 · D 1/6 | no | 27% | — | — |
| Resultado+Goles 2.5 | Deportivo Cali y Más 2.5 | 11.5 | — | L 1/10 · V 1/10 · D 1/6 | no | 7% | — | — |
| Resultado+Goles 2.5 | Deportivo Cali y Menos 2.5 | 9.5 | — | L 1/10 · V 1/10 · D 0/6 | no | 9% | — | — |
| Resultado+Goles 2.5 | Empate y Más 2.5 | 17.5 | — | L 0/10 · V 2/10 · D 1/6 | no | 5% | — | — |
| Resultado+Goles 2.5 | Empate y Menos 2.5 | 4 | — | L 4/10 · V 4/10 · D 3/6 | no | 21% | — | — |
| Resultado+Goles 3.5 | Millonarios FC y Más 3.5 | 5.2 | — | L 2/10 · V 1/10 · D 0/6 | no | 16% | — | — |
| Resultado+Goles 3.5 | Millonarios FC y Menos 3.5 | 2.05 | — | L 2/10 · V 1/10 · D 1/6 | no | 41% | — | — |
| Resultado+Goles 3.5 | Deportivo Cali y Más 3.5 | 30 | — | L 0/10 · V 0/10 · D 1/6 | no | 3% | — | — |
| Resultado+Goles 3.5 | Deportivo Cali y Menos 3.5 | 6.4 | — | L 2/10 · V 2/10 · D 0/6 | no | 13% | — | — |
| Resultado+Goles 3.5 | Empate y Más 3.5 | 17 | — | L 0/10 · V 2/10 · D 1/6 | no | 5% | — | — |
| Resultado+Goles 3.5 | Empate y Menos 3.5 | 4 | — | L 4/10 · V 4/10 · D 3/6 | no | 21% | — | — |
| Resultado+Goles 4.5 | Millonarios FC y Más 4.5 | 9.25 | — | L 2/10 · V 1/10 · D 0/6 | no | 9% | — | — |
| Resultado+Goles 4.5 | Millonarios FC y Menos 4.5 | 1.75 | — | L 2/10 · V 1/10 · D 1/6 | no | 48% | — | — |
| Resultado+Goles 4.5 | Deportivo Cali y Más 4.5 | 45 | — | L 0/10 · V 0/10 · D 0/6 | no | 2% | — | — |
| Resultado+Goles 4.5 | Deportivo Cali y Menos 4.5 | 5.8 | — | L 2/10 · V 2/10 · D 1/6 | no | 15% | — | — |
| Resultado+Goles 4.5 | Empate y Más 4.5 | 100 | — | L 0/10 · V 0/10 · D 1/6 | no | 1% | — | — |
| Resultado+Goles 4.5 | Empate y Menos 4.5 | 3.35 | — | L 4/10 · V 6/10 · D 3/6 | no | 25% | — | — |
| Resultado/Ambos marcan | Millonarios FC / Sí | 4.05 | — | L 2/10 · V 2/10 · D 0/6 | no | 20% | — | — |
| Resultado/Ambos marcan | Millonarios FC / No | 2.32 | — | L 2/10 · V 0/10 · D 1/6 | no | 36% | — | — |
| Resultado/Ambos marcan | Empate / Sí | 5.2 | — | L 1/10 · V 4/10 · D 2/6 | no | 16% | — | — |
| Resultado/Ambos marcan | Empate / No | 6.8 | — | L 3/10 · V 2/10 · D 2/6 | no | 12% | — | — |
| Resultado/Ambos marcan | Deportivo Cali / Sí | 12.5 | — | L 1/10 · V 0/10 · D 1/6 | no | 7% | — | — |
| Resultado/Ambos marcan | Deportivo Cali / No | 9 | — | L 1/10 · V 2/10 · D 0/6 | no | 9% | — | — |

Líneas bajo 1,50 que existen (no sirven como pata de BB, se listan para no ocultar nada): Más 0,5 @1,08 (cumple L7/V8/D4 de 6), Más 1,5 @1,39 (5/8), **Menos 3,5 @1,24 (cumple 8/7, D 4 de 6, +1,30)**, Menos 4,5 @1,08 (cumple), Menos 5,5 @1,025 (cumple), Millonarios o empate @1,15 (**1X cumple 8/8, D5/6**), Millonarios o Cali (12) @1,27 (6/4), Millonarios Más 0,5 @1,19 (6/6), Millonarios Menos 2,5 @1,26 (cumple 8/9), Cali Menos 1,5 @1,16 (9/6), 1T Más 0,5 @1,42, 1T Menos 1,5 @1,40, 2T Más 0,5 @1,34, 1T Menos 0,5 de Cali @1,35, Cali 2T Menos 1,5 @1,05, ambos marcan 1T No @1,16.

## Lo que dice cada pata ≥ 1,50 (veredicto con el once oficial)
| Línea | Cuota | Respaldo | Cómo la afecta el once | Veredicto |
|---|---|---|---|---|
| **Menos 2,5 goles** | 1,65 | Colchón +0,30; L 7/10, V 5/10, D 4 de 6; p mercado 57 % (subió desde 53 %) | Ataque completo de Millonarios (Castro, Contreras, Cuadrado) **empuja a Más**; Cali con 4-2-3-1 y Dinenno solo, bloque medio, **empuja a Menos** → efecto casi nulo | **La mejor pata de goles, pero no cumple** (le falta el 7 de 10 de Cali: 5). Contexto la respalda (decisivo → cerrado, Millonarios mejor defensa del grupo). Sin alerta de modelo. |
| **Millonarios gana (1)** | 1,62 | p mercado 59 % (bajó de 62 %); L 4/10, V(Cali perdió) 2/10, D 1/6; esperado solo +0,30 | A favor: once completo y recuperados | **No cumple regularidad; el contexto es lo fuerte** (necesita ganar, local, once completo, Cali sin opción). Contra: 4 empates en 6 directos; los datos no muestran la superioridad que cobra el precio. |
| **Millonarios Menos 1,5 goles** | 1,87 | L 7/10 (Millonarios marcó ≤1 en 7 de 10), V 6/10 (Cali concedió ≤1 en 6 de 10); D 5/6; col +0,25 | En contra: Contreras/Ureña/Estupiñán de vuelta | **Casi cumple (7/6)**. Choca con «Millonarios gana»: ganar con ≤1 gol es solo 1-0. No pegar las dos. |
| **Ambos marcan: No** | 1,65 | L 6, V 4, D 3/6; p 56 % | Neutral | No cumple; Cali marca en 8 de 10 → pata débil. |
| **Ambos marcan: Sí** | 2,12 | L 4, V 6, D 3/6; p 44 % | A favor leve (ataque completo) | No cumple. |
| Más 2,5 goles | 2,15 | col −0,30; L 3, V 5, D 2/6 | A favor leve | No cumple, en contra de datos. |
| **Cali o empate (X2)** | 2,37 | L 6, V 8, D 5/6; p 41 % | Neutro | No cumple. **Pata del equipo débil: regla «0 de 5 en BB» (Cali o empate HT/FT el 1-dic con 4-1). No la recomiendo.** |
| Cali Más 0,5 / Menos 0,5 | 1,82 / 1,93 | 5-8 / 5-2 | — | Más 0,5: V 8/10 pero L solo 5/10 (Millonarios concede 0,6); es **pata gol del equipo débil** (regla 0 de 5) |
| Empate / Cali gana | 3,70 / 6,20 | X: L4 V6 D4/6; 2: 2 y 2 | — | Empate: 4 de 6 directos son empate y Cali 6 de 10; **cuota alta con mucho riesgo**, no cumple. Cali gana: equipo débil, fuera. |
| 1T: Millonarios / Empate (2,12 / 2,15) | — | **sin dato** | Once completo favorece 1T Millonarios | Solo modelo (45 % / 42 %) y mercado (43 % / 42 %). Contexto: «decisivo → 1T cerrado» a favor del empate. |
| Descanso/final: Mil/Mil 2,37; Empate/Mil 4,30 | — | **sin dato** | — | Solo mercado 35 % / 19 %; modelo 40 % / 22 %. Mil/Mil exige gol temprano (p primer gol local del modelo 68 %, pero 42 % gol temprano del favorito). Sin regularidad. |
| Resultado+Goles: **Millonarios y Menos 2,5 @3,15**, Millonarios y Más 1,5 @2,05, Millonarios y Menos 3,5 @2,05, Millonarios y Menos 4,5 @1,75 | — | Mil y Menos 2,5: L 2, V 0, D 1/6 (nunca se dio en la forma de Cali); Mil y Más 1,5: 3/2/0 | — | Una sola selección (cuenta como 1 pata ≥ 1,50). p mercado 27 % para «Millonarios y Menos 2,5» (≈ 46 % de los triunfos de Millonarios son 1-0 o 2-0). **No cumple en ninguna.** |
| Total de goles (rango) 0-2 @1,65 / 2-4 @1,52 / 2-3 @1,95 | — | 0-2 = Menos 2,5; 2-4: L 3, V 7, D 2/6 | — | 2-4 sale 7 de 10 de Cali pero 3 de 10 de Millonarios (Millonarios hace 0-1 gol con frecuencia). No cumple. |

## Aviso del repo: patas de gol o resultado del equipo débil
Cali es el equipo débil (6,20 a ganar, sin opción, 0 victorias en el cuadrangular). La lección de 1-dic («Cali o empate HT/FT con 4-1», 0 de 5 en BB con Once Caldas, Westerlo, Bucaramanga, Cali) **aplica** a: «Cali o empate», «Cali marca (Más 0,5)», «Cali gana», «empate». **No usar esas patas.**

## Veredicto del partido (goles-resultado)
- **No hay ninguna pata de goles/resultado con cuota ≥ 1,50 que cumpla el 7 de 10 en ambos.** La que más se acerca por regularidad: Millonarios Menos 1,5 (7/6) y Menos 2,5 (7/5); por contexto: Millonarios gana y Menos 2,5.
- **Mejores 3, en orden:** (1) **Menos 2,5 @1,65** (regularidad casi, esperado +0,30, contexto de partido decisivo/Millonarios mejor defensa, el mercado se movió a su favor); (2) **Millonarios gana @1,62** — solo si el usuario acepta que el contexto pesa más que la regularidad (4/2/1 no la respalda; el once oficial sí); (3) **Millonarios Menos 1,5 @1,87** como alternativa a (2), nunca junto con (2) (equivale a 1-0). **Ambos marcan No @1,65** queda cuarto (Cali marca en 8 de 10).
- **Combinación entre estas patas, X de 10 conjunto:** «Millonarios gana + Menos 2,5» L 2 / V 0 / D 1 de 6 (solo 1-0 y 2-0); «Menos 2,5 + Ambos marcan No» L 6 / V 3 / D 3 de 6; «Menos 2,5 + Millonarios Menos 1,5» L 6 / V 5 / D 4 de 6 (marcadores 0-0, 1-0, 0-1, 0-2, 1-1: partido bajo); «Millonarios gana + Millonarios Menos 1,5» = 1-0. Cualquier BB de 3 patas que use dos patas de goles de este partido tiene facilidad histórica muy baja: **máximo una pata de resultado y una de goles**, y completar con otra familia.
- Cuota: p·cuota−1 con p modelo (7-dic): Menos 2,5 −0,12; Millonarios gana +0,06; Millonarios Menos 1,5 −0,15. Con p mercado sin margen todas son negativas (el margen). No decide.

## Predicción comprobable para el `guion` (con cuota Betano ≥ 1,35)
**Menos de 2,5 goles totales** (Betano 1,65; en el 7-dic estaba a 1,78). Se califica con el marcador: se da con 0, 1 o 2 goles totales. Respaldo: esperado 2,20 (+0,30), partido decisivo, Millonarios mejor defensa del grupo (2 GC), Cali sin opción. Riesgo que la rompe: gol temprano de Millonarios + 2T abierto (los partidos de Cali promedian 3,7 goles totales en sus últimos 3). Nota: ritmo cerrado, domina el local, ya escrito en `notas`. «Millonarios no pierde» (1X) también se espera pero paga 1,15 (polvo de leche): no entra al guion.

