# Palmeiras SP – Deportivo Toluca FC · Lectura de goles-resultado con ONCES OFICIALES
Copa Intercontinental FIFA, ronda 2, partido único, Doha, 9-dic-2026 12:00 Bogotá · árbitro Mariani.
Reevaluación de `agentes/palmeiras-toluca_goles.md` (tablas completas de todas las líneas, ahí) con `onces_oficiales_1055.md` (Sofascore `confirmed = true` + Flashscore, 10:48–10:55). Ficha de estrategia leída: `estrategias/goles_resultado.md`.

## Qué se leyó y qué no (primero)
- Cuotas: `bb/catalogo_0955.json` (Betano, 09:55 Bogotá). **No existe `catalogo_1058.json`**: las cuotas son ANTERIORES a la publicación de los onces (≈10:48). Pueden haberse movido (Palmeiras más corta / Toluca más larga / Menos goles más corto); hay que releer antes de enviar. Precio real `mc-leg` del combo de goles: no leído.
- Ficha (`goles`, `resultados`) y modelo: cuotas del 8-dic ~21:18. `alertas: []`, sin `historial_vs_mercado`. El modelo parte del mercado del 8-dic y NO conoce el once: no sirve como argumento (punto 4).
- Once oficial: Palmeiras 3-4-2-1 igual al probable (Roque y Felipe Anderson en la banca, Piquerez en la banca). Toluca 5-4-1 (Flashscore) / 3-4-2-1 (Sofascore): un solo punta (Paulinho); fuera Angulo, Guzmán, Díaz, Viñas, Arce Jr., Barbosa.
- Historial por jugador (`jugadores_sofascore/`): solo los once probables + dudosos. **Paulinho, Helinho, Vega, Castro, Pereira y Simón no tienen historial** (no estaban en el once probable): no se puede medir cuántos goles aporta el ataque que sí juega. Sí se ve lo que sale: Viñas 3 goles en 577 min (10 partidos), Angulo 0, Guzmán 0, Díaz 0; entre los jugadores de Toluca con historial suman 4 de los ≈16 goles de equipo de los últimos 10 (los otros 12 son de jugadores sin historial en el repo). Conclusión: el once quita al delantero más usado (Viñas) pero no se puede cuantificar cuánto gol se pierde.
- Sin directos (`h2h` vacío, n 0). Sin estadística de goles por tiempo (1T/2T solo mercado).

## Lectura de goles-resultado (8 puntos de la ficha, con el once oficial)
| # | Punto | Dato leído | Efecto del once oficial | Veredicto |
|---|---|---|---|---|
| 1 | Esperado por equipo | Palmeiras (1,4 + 1,3)/2 = 1,35; Toluca (1,6 + 1,1)/2 = 1,35; total 2,70 (n 10 y 10). Betano λ 1,54 / 1,16 | Toluca con un punta y bloque de cinco: el esperado de Toluca (1,35 de la serie) está sobreestimado para este once (la serie incluye partidos con dos delanteros y de local en Liga MX). Palmeiras: sin cambio de once, pero ataca a un bloque más cerrado. | **A favor** de Toluca Menos y de total Menos; sobre Palmeiras es neutro (xG 1,8 > goles 1,4: sigue en contra de Menos 1,5). Sin dato para cuantificar el recorte. |
| 2 | Qué se juega y ritmo | Eliminatoria única, `decisivo`; «necesita ganar» de ambos (bandera automática). | Toluca no sale a abrir el partido con cinco atrás: refuerza «decisivo → 1T cerrado» (tipster sin verificar). La regla «necesita ganar → 2T se abre» sigue valiendo para Palmeiras, no tanto para Toluca. | **A favor de 1T Menos / 1T empate / Toluca sin gol en 1T**; neutro-en contra de 2T Menos. |
| 3 | Bajas y once | Ver arriba | Toluca sin Viñas, Angulo, Guzmán, Díaz (cuatro de sus ataques). Palmeiras sin Roque ni Anderson (iguales al probable), con Arias/López/Sosa detrás de Sosa. | **A favor de Toluca marca poco**; Palmeiras sin cambio. |
| 4 | Alertas del modelo | `alertas: []`; modelo = mercado del 8-dic; p de 1X2 desfasadas 4–5 pts | El modelo no incorpora el once. | **Sin uso como argumento.** Se reporta mercado sin margen. |
| 5 | Ambos marcan | Sí @1,75: 6/10 · 6/10 (no cumple). No @2,02: 4/10 · 4/10 (no cumple). Directos: n 0. | Un solo punta baja P(Toluca marca); P(Palmeiras marca) sigue alta (Palmeiras marca en 8/10). | Sí: **en contra** (menos). No: **a favor leve**, pero no llega al 7 de 10 y Toluca marcó en 8 de 10. |
| 6 | Resultado / doble oportunidad | Palmeiras ganó 4/10, no perdió 7/10; Toluca ganó 3/10, no perdió 8/10. 1 @1,91: 4/10 · 2/10 (no cumple). X2 @1,93: 6/10 · 8/10 (no cumple). 1X @1,26 y 12 @1,29 cumplen/«12» no, pero < 1,50. | Toluca cerrado favorece a Palmeiras y al empate frente a la victoria de Toluca. | 1: a favor del once, pero con empate a 90' en 26,8 % (3,55) y 4 de 10 de regularidad: sin respaldo numérico. **Regla del equipo débil: Toluca gana @4,10, X2 @1,93 y Toluca marca/Más: fuera.** |
| 7 | Descanso/final y 1T/2T | Solo mercado y modelo (sin goles por tiempo). | 1T cerrado y Toluca sin gol en el 1T: a favor. | Sin regularidad: no «cumple». |
| 8 | Hándicap | Catálogo BB: «Hándicap» vacío. | — | Sin cuota, no se analiza. |

## Líneas de goles y resultado con cuota ≥ 1,50 y efecto del once (cuotas 09:55; p mercado sin margen; EV = p·cuota − 1 con p mercado = −margen, informativo)
«L» = Palmeiras, «V» = Toluca, X de 10 de la ficha (cumple = 7 en ambos). Colchón: Más = esperado − línea; Menos = línea − esperado.
| Línea | Cuota | p mercado | X de 10 (L · V) | Colchón | Cumple | Efecto del once oficial |
|---|---|---|---|---|---|---|
| Palmeiras Menos 1,5 goles | 1,83 | 51,1 % | 8 · 5 | +0,15 | no (V) | A favor: Toluca 5-4-1, Palmeiras sin Roque/Anderson. En contra: xG 1,8; el 6-1 de su serie. |
| Total Menos 2,5 | 1,91 | 49,9 % | 5 · 5 | −0,20 | no | A favor (Toluca con un punta). Colchón negativo por los datos. |
| Total Más 2,5 | 1,90 | 50,1 % | 5 · 5 | +0,20 | no | En contra. |
| Total Más 3,5 | 3,20 | 29,8 % | 1 · 4 | −0,80 | no | En contra. |
| Palmeiras Más 1,5 | 1,91 | 48,9 % | 2 · 5 | −0,15 | no | Ataca a bloque bajo: neutro; sus datos en contra (2/10). |
| Toluca Menos 0,5 (partido) | 2,57 | 36,4 % | 3 · 2 | −0,85 | no | A favor del once, pero los datos lo contradicen (Toluca marca 8/10). |
| Toluca Más 1,5 | 3,10 | 30,2 % | 3 · 6 | −0,15 | no | En contra. Regla del equipo débil: fuera. |
| Toluca Más 2,5 / 3,5 | 7,20 / 12 | 12,9 / 7,8 % | 1 · 1 / 0 · 1 | −1,15 / −2,15 | no | En contra; fuera. |
| 1T Toluca Menos 0,5 | 1,50 | 62,2 % | sin dato | — | n/d | A favor fuerte (un punta, sin Viñas). En el piso de 1,50: si el cupón la baja a 1,49 deja de ser pata BB. |
| 1T Palmeiras Menos 0,5 | 1,93 | 48,5 % | sin dato | — | n/d | En contra (Palmeiras domina). |
| 1T Palmeiras Más 0,5 | 1,82 | 51,5 % | sin dato | — | n/d | A favor leve (domina contra bloque). Sin dato. |
| 1T total Menos 0,5 | 2,85 | 33,3 % | sin dato | — | n/d | A favor, pero de baja probabilidad. |
| 1T total Más 1,5 | 2,75 | 34,4 % | sin dato | — | n/d | En contra. |
| 1T resultado Empate | 2,15 | 42,7 % | sin dato | — | n/d | A favor (cerrado). |
| 1T resultado Palmeiras | 2,50 | 36,7 % | sin dato | — | n/d | Neutro. |
| 1T resultado Toluca | 4,45 | 20,6 % | sin dato | — | n/d | En contra; equipo débil: fuera. |
| 1T ambos marcan Sí | 4,10 | 22,8 % | sin dato | — | n/d | En contra. (No @1,21 < 1,50.) |
| 2T total Menos 1,5 | 1,72 | 54,6 % | sin dato | — | n/d | Neutro (2T se abre por necesidad de Palmeiras; Toluca cerrado). |
| 2T total Más 1,5 | 2,07 | 45,4 % | sin dato | — | n/d | Neutro. |
| 2T Palmeiras Más 0,5 | 1,57 | 59,6 % | sin dato | — | n/d | A favor leve. |
| 2T Toluca Menos 0,5 | 1,72 | 54,4 % | sin dato | — | n/d | A favor (un punta). |
| 2T Toluca Más 0,5 / Más 1,5 | 2,05 / 5,90 | 45,6 / 15,8 % | sin dato | — | n/d | En contra; equipo débil: fuera. |
| 1 Palmeiras | 1,91 | 49,9 % | 4 · 2 | — | no | A favor del once; empate 26,8 % lo pierde. |
| X | 3,55 | 26,8 % | 3 · 5 | — | no | A favor del once (cerrado); sin respaldo. |
| 2 Toluca | 4,10 | 23,2 % | 3 · 3 | — | no | Fuera (equipo débil). |
| DC Toluca o Empate (X2) | 1,93 | 50,1 % | 6 · 8 | — | no | Fuera (equipo débil: Toluca no pierde). |
| Ambos marcan Sí | 1,75 | 53,6 % | 6 · 6 | — | no | En contra. |
| Ambos marcan No | 2,02 | 46,4 % | 4 · 4 | — | no | A favor leve; no cumple. |
| Res+Goles Palmeiras y Menos 3,5 | 2,60 | 32,6 % | sin dato | — | n/d | A favor (gana con partido cerrado). Palmeiras ganó con total ≤ 3 en 3/10; Toluca perdió así 2/10. |
| Res+Goles Palmeiras y Más 1,5 | 2,30 | 36,4 % | sin dato | — | n/d | Neutro. |
| Res+Goles Palmeiras y Menos 4,5 / 5,5 | 2,18 / 1,93 | 38,9 / 44,2 % | sin dato | — | n/d | Es Palmeiras gana + cola alta: p ≈ 1X2 de Palmeiras; sin respaldo. |
| Res/BTTS Palmeiras / No | 3,25 | 25,6 % | Palmeiras ganó a cero 2/10 · Toluca perdió a cero 2/10 | — | no | A favor del once (un punta); poca regularidad. |
| Descanso/final (9 combinaciones) | 2,95–45 | 28,3 % la mayor | sin dato | — | n/d | Margen 19,7 %. Palmeiras/Palmeiras 2,95 y Empate/Palmeiras 4,75 coinciden con el guion; Toluca/Toluca 6,90: fuera. |
Otras (todas < 1,50, no sirven de pata BB y se muestran): total Más 1,5 @1,30 (7 · 10, cumple), Menos 3,5 @1,36 (9 · 6), Menos 4,5 @1,14, Toluca Menos 1,5 @1,34 (7 · 4), Toluca Más 0,5 @1,47 (7 · 8, cumple), Palmeiras Menos 2,5 @1,25, 1X @1,26, 12 @1,29, 1T Palmeiras/Toluca Menos 1,5, 1T BTTS No @1,21.
Ofrecidos y no tabulados: total de goles exacto, rangos de goles, próximo gol (Palmeiras 1,65 · Toluca 2,55 · sin goles 9), marcador correcto, goles de jugador 2+.

## X de 10 conjunto (`bb_conjunto.py`; facilidad, no probabilidad)
- Palmeiras Menos 1,5: Palmeiras 8 de 10 · Toluca 5 de 10.
- Palmeiras Menos 1,5 + total Menos 2,5: Palmeiras 5 de 10 · Toluca 3 de 10.
- Palmeiras Menos 1,5 + ambos marcan No (a mano desde la serie): Palmeiras 4 de 10 · Toluca 2 de 10.
- Total Menos 2,5 + ambos marcan No: 3 de 10 · 3 de 10.
- Con pata de 1T (Toluca sin gol en 1T): no se puede calcular (sin goles por tiempo); se calcula con las demás.

## Las 3 mejores patas con el once oficial (ninguna cumple 7 de 10 en ambos)
1. **Palmeiras Menos 1,5 goles @1,83.** Palmeiras 8/10, Toluca concede ≤ 1 en 5/10, colchón +0,15, p mercado 51,1 % (EV −6,5 %; con el modelo 54,6 % ≈ 0 %, no usable). Once: A FAVOR (Toluca cerrado y sin Viñas/Angulo; Palmeiras igual al probable, sin Roque ni Anderson); en contra: xG 1,8 > goles 1,4.
2. **Toluca Menos 0,5 en el 1T @1,50 («1T Toluca 0 goles»).** 62,2 % de mercado, sin estadística por tiempo (solo mercado). Once: A FAVOR claro (un solo punta, cinco atrás, cuatro delanteros fuera, «decisivo → 1T cerrado»). Cuota justo en el piso: releer el cupón; si pasa a 1,49 se cae como pata BB.
3. **Total Menos 2,5 @1,91** (alternativa: ambos marcan No @2,02). 5/10 · 5/10, colchón −0,20 (los datos no lo respaldan; el once sí). Una pata de goles total Menos junto a Palmeiras Menos 1,5 es la misma historia (conjunto 5 y 3 de 10): se cuentan como una sola.

## Regla del equipo débil (Toluca) — dicho
Fuera de cualquier combo: Toluca gana @4,10, X2 @1,93, Toluca Más 1,5 @3,10 / 2,5 / 3,5, 1T y 2T Toluca Más 0,5, 1T resultado Toluca, descanso/final Toluca/Toluca @6,90, Toluca marca en el combinado resultado+BTTS. Ninguna tiene respaldo (todas < 7 de 10 o sin dato) y el once oficial va en contra (un solo punta). Toluca Más 0,5 @1,47 sí cumple (7 · 8) pero queda < 1,50 y además el once la debilita. «Toluca Menos» no es una pata del equipo débil que marca: es la lectura del favorito; se mantiene, solo con el aviso de que ningún Menos de Toluca tiene 7 de 10 (partido: 3 · 2; 1,5 @1,34: 7 · 4).

## Predicción comprobable para el `guion` (90 min y 1T, sin prórroga)
1. Toluca no marca en el 1T (Toluca Menos 0,5 1T @1,50; solo mercado).
2. Palmeiras anota como máximo 1 gol en los 90 min (Menos 1,5 @1,83; 8 de 10).
3. Total de goles ≤ 3 (Menos 3,5 @1,36; Palmeiras 9/10, Toluca 6/10, cuota ≥ 1,35).
Si Toluca se adelanta pronto o Palmeiras marca 2 antes del 60', las tres se caen juntas (misma historia).

## Límites
- Cuotas 09:55 (antes del once); relectura pendiente. Precio BB real de un combo de goles: no leído; Betano baja el precio cuando las patas se parecen (Menos 2,5 + Palmeiras Menos 1,5 + 1T Toluca 0 son la misma historia).
- Once oficial: 5-4-1 (Flashscore) frente a 3-4-2-1 (Sofascore) para Toluca; nombres de Flashscore («del Villar») no casan con Sofascore («E. López»). Sin historial de Paulinho, Helinho, Vega, Castro, Pereira, Simón.
- Regularidad en n 10 por equipo, cualquier sede y rival, sin ajuste por nivel; los Toluca de la serie jugaron con otros onces: el esperado de Toluca está sobreestimado, pero no se cuantifica.
- 1T/2T, resultado+goles, descanso/final y hándicap: sin regularidad. Sin directos.
- Las reglas de tipsters («decisivo → 1T cerrado», «un punta → menos goles») no tienen resultados verificados; el efecto del once es cualitativo. El modelo no se usa.
