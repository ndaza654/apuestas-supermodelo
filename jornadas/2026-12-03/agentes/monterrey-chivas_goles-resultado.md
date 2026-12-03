# CF Monterrey – Guadalajara Chivas · goles y resultado (Liga MX, semifinal de IDA, jue 3-dic 22:00 Bogotá)

Fuentes: `estrategias/goles_resultado.md` (leída primero), ficha (Sofascore, 10 + 10 + 6 directos), `contexto/`, `notas/` (guion), `arbitros/`, `informes/..._resultado.json` (modelo), Betano leído el 2-dic ~22:00 (una sola lectura; onces oficiales NO leídos).

## Enfoque de mercados
Betano ofrece: goles total (0.5–5.5, con .25/.75), por equipo (0.5–3.5), 1T y 2T (0.5–2.5), 1X2, doble oportunidad, resultado 1T y 2T, «descanso o final», descanso/final (9 combinaciones), ambos marcan y hándicap europeo/asiático. Partido parejo (1X2 sin margen 38 / 29 / 33 %), 2,6 goles esperados por mercado. Pesa goles Menos / equipo Menos 1,5 / 1T cerrado. El 1X2 y el htft son de precio casi sin edge. No inventé líneas: todo sale de la lista de Betano.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
| # | Punto | Dato leído | A favor / en contra / sin dato |
|---|---|---|---|
| 1 | Esperado por equipo | Monterrey 1,25 (1,5 a favor / 1,1 en contra de Chivas); Chivas 1,30 (1,5 / 1,0 de Monterrey); total 2,55 vs Betano 2,60 (modelo 2,57). | Neutro: lo esperado está pegado a la línea 2,5; apoya Menos 3,5 (+0,9) y poco más. |
| 2 | Qué se juega y ritmo | Ida de semifinal de liguilla (`decisivo`: true); no leí tabla ni fecha de la vuelta. Regla: decisivo -> primeros tiempos cerrados (tipster sin verificar). | A favor de 1T Menos, empate al descanso, BTTS No y Menos totales. En contra: ninguna necesidad de ganar leída; ida suele jugarse a no perder. |
| 3 | Bajas y once | Monterrey sin Andrada (portero) y dudas Rossi, Cuypers, Pineda, Guzmán (Sofascore probable, 2-dic ~22:10); Chivas sin ausentes. Once distinto entre Sofascore y Flashscore; sin oficial. | En contra de Monterrey Menos 1,5 y de «Chivas Menos 1,5» (portero suplente + dudas atrás). Sin dato oficial: relectura pendiente. |
| 4 | Alertas del modelo | `alertas` = vacío; `historial_vs_mercado` vacío. Pero la p del modelo sale de las lambdas del mercado (p ≈ p_mercado en cada línea, diferencia ≤ 0,5 pts). | El modelo NO aporta opinión independiente: confirma el precio, no es argumento a favor. Sin alerta de lejanía al mercado. |
| 5 | Ambos marcan | BTTS Sí: L 4 de 10, V 6 de 10, D 4 de 6 (no cumple). BTTS No: L 6, V 4, D 2 de 6. Cuota Sí 1,72 / No 2,05; sin margen 54,4 / 45,6 %; modelo 54,8 / 45,2. | Mixto: Monterrey tiende a No (6 de 10), Chivas a Sí (6 de 10), directos a Sí (4 de 6). Guion «trabado» apunta a No, ninguno de los dos lados cumple. |
| 6 | Resultado / doble oportunidad | 1: L5 V2 D1/6; X: 3/3/1; 2: 2/5/4; 1X: 8/5/2; X2: 5/8/5; 12: 7/7/5 de 6 (único «cumple»). Sin margen 38,2 / 28,6 / 33,1 %; modelo 38,2 / 28,6 / 33,2. | Los directos favorecen a Chivas (4 de 6), la forma (5 victorias de 10 cada uno) no separa. 12 cumple pero choca con el guion trabado (empate 29 %). |
| 7 | Descanso/final y 1T/2T | Solo modelo y mercado; sin ficha de goles por tiempo. | Sin dato de regularidad. 1T: Menos 0,5 @2,70 p .328 / empate 1T @2,07 p .448; 2T Más 0,5 @1,26. |
| 8 | Hándicap | Europeo (3 resultados) y asiático; Monterrey +1 @1,45 p .667; Chivas +1 @1,57 p .617. | Sin regularidad en la ficha; solo modelo y mercado. |

## Tabla por línea (todas las de goles / resultado que Betano ofrece y que tienen ficha; cuota ≥ 1,50 en negrita)
Esperado total 2,55; local 1,25; visitante 1,30. «p» = modelo (≈ mercado sin margen). EV = p·cuota − 1 (se informa, no manda).

| Línea | Cuota | Colchón | L / V / D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|
| Total Más 1,5 | 1,33 | +1,1 | 7 / 7 / 5 de 6 | sí | .730 | −2,9 % |
| Total Menos 3,5 | 1,33 | +0,9 | 7 / 8 / 3 de 6 | sí | .739 | −1,8 % |
| Total Menos 3,25 | 1,39 | +0,7 | 6 / 7 / 3 | no | .708 | −1,5 % |
| Total Menos 3,0 | 1,47 | +0,5 | 6 / 7 / 3 | no | .670 | −1,5 % |
| **Total Más 2,0** | 1,52 | +0,6 | 4 / 3 / 3 | no | .643 | −2,3 % |
| **Total Menos 2,75** | 1,67 | +0,2 | 6 / 7 / 3 | no | .586 | −2,1 % |
| **Total Más 2,25** | 1,75 | +0,3 | 4 / 3 / 3 | no | .550 | −3,7 % |
| **Total Menos 2,5** | 1,83 | −0,1 | 6 / 7 / 3 | no | .523 | −4,3 % |
| Total Más 2,5 | 1,98 | +0,1 | 4 / 3 / 3 | no | .477 | −5,6 % |
| **Total Menos 2,25** | 2,12 | −0,3 | 3 / 3 / 1 | no | .455 | −3,5 % |
| Monterrey Más 0,5 | 1,30 | +0,8 | 7 / 7 / 4 | sí | .747 | −3,0 % |
| **Monterrey Menos 1,5** | 1,57 | +0,2 | 5 / 7 / 3 | no (local 5) | .608 | −4,5 % |
| Monterrey Más 1,5 | 2,32 | −0,2 | 5 / 3 / 3 | no | .392 | −9,1 % |
| Chivas Más 0,5 | 1,34 | +0,8 | 6 / 9 / 6 de 6 | no (local 6) | .719 | −3,7 % |
| Chivas Menos 1,5 | 1,47 | +0,2 | 8 / 8 / 3 | sí | .648 | −4,7 % |
| **Chivas Más 1,5** | 2,55 | −0,2 | 2 / 2 / 3 | no | .352 | −10,3 % |
| **BTTS No** | 2,05 | — | 6 / 4 / 2 de 6 | no | .452 | −7,3 % |
| **BTTS Sí** | 1,72 | — | 4 / 6 / 4 de 6 | no | .548 | −5,8 % |
| 1X (Monterrey o empate) | 1,45 | — | 8 / 5 / 2 | no (visit. 5) | .668 | −3,1 % |
| **X2 (Chivas o empate)** | 1,57 | — | 5 / 8 / 5 de 6 | no (local 5) | .618 | −3,0 % |
| 12 (no hay empate) | 1,31 | — | 7 / 7 / 5 de 6 | sí | .714 | −6,5 % |
| **1 Monterrey** | 2,47 | — | 5 / 2 / 1 | no | .382 | −5,6 % |
| **X** | 3,30 | — | 3 / 3 / 1 | no | .286 | −5,6 % |
| **2 Chivas** | 2,85 | — | 2 / 5 / 4 | no | .332 | −5,5 % |
| **Hándicap Chivas +1** | 1,57 | — | sin ficha | — | .617 | −3,2 % |

Solo modelo y mercado (sin ficha por tiempo, sin regularidad): **1T Menos 1,25 @1,55** p .623; 1T Menos 1,5 @1,39 p .688; **1T Menos 1,0 @1,83** p .524; 1T Más 0,5 @1,45 p .672; **2T Menos 1,5 @1,70** p .573; 2T Más 0,5 @1,26 p .765; **resultado 1T: empate @2,07** p .448 (Monterrey 3,10 / Chivas 3,50); **resultado 2T: Monterrey 2,75 / empate 2,45 / Chivas 3,05**; **descanso o final: empate @1,65** p .562, Monterrey @1,93 p .473, Chivas @2,15 p .423; htft: Empate/Empate @4,90 p .174, Monterrey/Monterrey @4,05 p .215, Chivas/Chivas @4,75 p .181.

## Lectura (resumen)
- Ninguna línea de goles/resultado con cuota ≥ 1,50 cumple el 7 de 10 en ambos equipos. Las que cumplen están bajo 1,50 (Menos 3,5 @1,33; Chivas Menos 1,5 @1,47; 12 @1,31). Las de ≥ 1,50 que respalda el contexto (trabado) se quedan en 6/7 o 5/7: Menos 2,75 @1,67, Monterrey Menos 1,5 @1,57.
- El modelo copia el mercado (p ≈ p_mercado): no añade evidencia; el EV es −2 a −7 % en todo. Directos (n 6) contradicen el guion: 3 de 6 con 4+ goles y 3 de 6 con ambos Más 2,5; Chivas ganó 4 de 6. La forma reciente: Monterrey bajando (1,3 goles en los últimos 3 vs 2,6 de media), Chivas subiendo (3,0 vs 2,5).
- Ojo con el guion «domina el local»: los datos de estilo dicen lo contrario en volumen (Chivas posesión 58 %, 15,4 remates a favor vs 12,0 que concede Monterrey; Monterrey solo 52 % y 12,0). Monterrey sin portero titular y con dudas. Eso es un riesgo para todo lo que apoye a «Monterrey sin recibir».

## Candidatas y BB Boost (cada pata ≥ 1,50; total ≥ 5,00; mismo partido, ≥ 3 mercados)
Por la regla del repo (fuera gol/resultado del equipo débil; 0 de 5 en BB: «X o empate»/«gol» del débil) y la 8.ª regla del 26-nov (si menos de 2 de 3 patas cumplen el 7 de 10, «no recomendado» aunque el boost dé EV):
1. **Total Menos 2,75 @1,67** — 6/7, +0,2, p .586, D 3 de 6. Contexto + (ida trabada, decisivo, esperado 2,55) / − (Monterrey sin Andrada; Chivas subiendo 3,0 en los últimos 3; 3 goles = media pérdida). No cumple por una unidad en el local.
2. **Monterrey Menos 1,5 @1,57** — 5/7, +0,2, p .608. Contexto + (marcó 1 o menos en 5 de 10; trabado) / − (sin portero titular, Chivas fav. 1,5 goles; contra la regla «equipo con portero suplente»). No cumple.
3. **1T Menos 1,25 @1,55** (media pérdida con 1 gol) o **1T Menos 1,0 @1,83** — solo modelo p .623 / .524. Contexto + (decisivo → primeros tiempos cerrados; tipster sin verificar). Sin regularidad.
4. **2T Menos 1,5 @1,70** — p .573, sin regularidad; el 2T concentra goles (esperado 1,42 vs 1T 1,15): argumento en contra.
5. **Chivas Menos 1,5 @1,47** (cumple 8/8, +0,2, p .648) queda **por debajo de 1,50**: no vale como pata de BB; sí como sencilla de protección. **Total Menos 3,5 @1,33** (cumple 7/8, +0,9, p .739) idem: es la línea del guion, pero tampoco llega a 1,50.
- Goles/resultado de esta noche **no sostienen** un BB Boost solos: sin pata de goles/resultado con «cumple» a ≥ 1,50, las patas de goles serían 0 de 3 con 7 de 10. Si el BB se arma, que las patas con respaldo vengan de otras familias de la ficha (cumplen a ≥ 1,50: córners local Más 4,5 @1,53; remates local Menos 14,5 @1,55; remates visitante Más 10,5 @1,57; solo contenido de la ficha, no analizado aquí) y a lo sumo UNA de goles Menos (Menos 2,75), porque Menos total y Menos de equipo caen juntas (mismo guion).
- Resultado (1X2/doble) a ≥ 1,50: ninguna cumple; X2 @1,57 (visitante 8/10, local 5/10) es el «débil o empate» que la regla del repo descarta (Chivas aquí no es claramente débil, pero la ruta «X o empate» perdió 0 de 5). No recomendada.

## Predicciones comprobables para el `guion`
- Goles totales ≤ 3 (Menos 3,5; p .74; falla si salen 4+). Marcador de 90 min con Menos 2,5 (≤ 2 goles): p ≈ .52.
- Resultado al descanso = empate (cuota 2,07; p ≈ .45); 1T con ≤ 1 gol (p ≈ .69).
- Ambos marcan: sin lectura firme (No ≈ 45 %).
- Contra-chequeo del guion: «domina el local» se comprueba con remates y posesión del local > visitante; los datos de estilo sugieren que Chivas tendrá más remates (15,4 de media).

## Límites
Una sola lectura de Betano (2-dic ~22:00, ~25 h antes del partido); onces oficiales no leídos (Monterrey sin Andrada y dudas solo de Sofascore); no leí tabla de liguilla ni fecha de la vuelta; sin goles por tiempo no hay ficha 1T/2T ni htft (solo modelo y mercado); modelo calibrado al mercado, sin información independiente; n = 10 por equipo y 6 directos (de distintas competiciones); las líneas asiáticas cuentan solo victoria completa en la regularidad. Criterios de tipsters sin resultados verificados.
