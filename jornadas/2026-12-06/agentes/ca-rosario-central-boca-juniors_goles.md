# Goles y resultado · CA Rosario Central – Boca Juniors (semifinal Clausura, 6-dic 20:00 Bogotá)
Escrito 19:1x Bogotá. Fuentes: ficha (`goles`, `resultados`, `contexto`), informe del modelo (`_resultado.json`), `contexto/`, `notas/`, `arbitros/`. Cuotas Betano leídas 2026-12-06 02:52 UTC (= 5-dic 21:52 Bogotá; una sola lectura, ~21 h antes). Sin onces ni bajas publicados. Criterios de tipsters/medios sin resultados verificados.

## Enfoque de mercados
Pesan: goles totales Menos 2,5 / 2,75 (semifinal a partido único → cerrado), 1T Menos, y el lado Boca en resultado (Boca no perdió ninguno de sus últimos 10 y 6/6 directos sin perder). Ambos marcan No es secundario (Boca valla invicta 8 de 10, Rosario no). No pesan: victoria de Rosario, goles de Rosario Más, Ambos Sí.

## Qué ofrece Betano (leído del informe/ficha, nada inventado)
Goles total 0,5–4,5 (incl. 1,25/1,75/2,25/2,75 asiáticas), por equipo 0,5/1,5/2,5, 1T (0,5–2,5 con asiáticas), 2T (0,5/1,5/2,5); 1X2; doble oportunidad (1X 1,55 · X2 1,42 · 12 1,35); 1T y 2T 1X2; descanso/final (9 combinaciones) y «descanso o final»; ambos marcan Sí 1,95 / No 1,80; hándicap europeo y asiático. Asiáticas en Bet Builder: no verificado.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
1. **Esperado de goles por equipo.** Ficha (últimos 10): Rosario 2,4 a favor / 0,8 en contra; Boca 1,8 / 0,2 → esperado 1,3 + 1,3 = **2,6**. Contraste con la tabla anual (contexto leído): Rosario 46-28 en 32 PJ, Boca 46-23 → esperado (1,44+0,72)/2 = 1,08 y (1,44+0,88)/2 = 1,16 → **2,24**, casi igual a Betano (2,27) y modelo (2,2); liga base 2,11 goles/partido, Más 2,5 en 35 %. → **Sin consenso**: la racha de 10 pide 2,6 (en contra de Menos 2,5, colchón −0,1); el año y el mercado piden ≈2,2 (a favor). Aviso: el 0,2 de Boca (2 goles en 10) y el 3,2 de goles/partido de Rosario son rachas sin ajuste por rival.
2. **Qué se juega y ritmo.** Semifinal a partido único, 1.º (Boca 63 pts) contra 2.º (Rosario 62 pts) de la anual; importancia alta, `decisivo = true`, no derbi. Regla del tipster: decisivo → primeros tiempos más cerrados (contexto lo marca «=» en goles y «−» en ambos marcan Sí). **A favor** de 1T Menos, Menos 2,5 y Ambos No; sin dato de quién «necesita ganar» (ninguno marcado). Cómo se define el empate en 90' (penales o tabla) no está leído en el repo: sin dato (los mercados de Betano son de 90').
3. **Bajas y once.** Sin alineación publicada, bajas «ninguna anotada» = no leído, no confirmado. **Sin dato**; relectura con onces oficiales antes de enviar.
4. **Alertas del modelo.** `alertas` = [] y `historial_vs_mercado` = {} (vacío). El modelo calibra goles al mercado (`fuente_objetivos` = «mercado»): p modelo ≈ p mercado en todas las líneas (diferencia máx. ≈ 2,7 pts, 2T Más 1,5). Eso **no es confirmación independiente**: no lo uso como argumento a favor. Además el informe dice «árbitro sin dato» aunque hay ficha de árbitro (ver 5): el modelo no lo usó.
5. **Ambos marcan.** Rosario: marcaron los dos en 6 de 10; Boca 2 de 10 (8 de 10 sin recibir gol); directos 4 de 6 con ambos (1-1, 1-2, 2-2, 1-2). No cumple (Sí: 6 y 2; No: 4 y 8). Directos a favor de Sí, serie de Boca a favor de No, contexto «−» para Sí. p modelo No 52,8 % frente a 52,0 % sin margen (cuota 1,80, EV −5,0 %). Árbitro Tello Figueroa: 7 penales en 20 partidos (0,35/partido; sin media de liga para comparar) → ligera ayuda a Sí/Más goles, sin dato de referencia.
6. **Resultado / doble oportunidad.** Sin margen: 1 = 31,7 %, X = 30,6 %, 2 = 37,7 % (margen 5,3 %); modelo 31,4 / 31,3 / 37,3 %. «Ganó»: Rosario 8 de 10, Boca 9 de 10; «no perdió»: Rosario 10 de 10, Boca 10 de 10; empates 2 y 1 de 10. Directos (6): Boca 3 victorias, 3 empates, Rosario 0 (Boca X2 = 6 de 6). Ojo: la ficha marca «cumple» solo «12» (1,35, 8 y 9 de 10) porque 1X y X2 exigen que los dos equipos lo vivan a la vez, lo cual es imposible (Rosario 1X = 10 de 10 pero Boca 1X = 1 de 10): para doble oportunidad leer solo el equipo del lado que se apuesta.
7. **1T / 2T / descanso-final.** Sin goles por tiempo en la ficha: **solo modelo y mercado, sin regularidad**. 1T: esperado modelo 0,99 / Betano 0,97; 2T: 1,21 / 1,32 (más abierto el 2T). 1T 1X2 sin margen: 24,8 / 47,0 / 28,2 % (empate 1.er tiempo @1,95, modelo 48,0 %). Descanso/final más probable: Empate/Empate 20,7 % @4,25 (EV −12 %), Boca/Boca 20,7 % @4,20; «descanso o final: Empate» @1,57 con modelo 59,2 % frente a 59,5 % de mercado.
8. **Hándicap / asiáticas.** Hándicap europeo = 3 resultados; Rosario +1 @1,55 es lo mismo que 1X. Asiáticas con media ganancia/pérdida: Más 1,75 @1,60 solo gana completa con 3+ goles (2 goles = media ganancia, ≤1 pierde); Menos 2,75 @1,45 gana completa con ≤2 y con 3 media pérdida; Boca +0,25 @1,55 con empate media ganancia. La «victoria completa» es lo que cuenta la ficha.

## Tabla de líneas (cuota ≥ 1,40; «X de n» = L Rosario / V Boca, cualquier sede, últimos 10; D = directos de 6; p = modelo, pm = mercado sin margen; EV = p·cuota−1, informativo)
| Línea | Cuota | Esperado (ficha / modelo) | Colchón (ficha) | L | V | D | p / pm | EV | Cumple |
|---|---|---|---|---|---|---|---|---|---|
| Goles Menos 2,5 | 1,60 | 2,6 / 2,2 | −0,1 | 4 | 6 | 3 de 6 | 61,7 / 60,2 % | −1,3 % | no |
| Goles Menos 2,75 (asiát.) | 1,45 | 2,6 / 2,2 | +0,1 | 4 | 6 | 3 de 6 | 68,7 / 67,3 % | −0,4 % | no |
| Goles Más 1,5 | 1,47 | 2,6 / 2,2 | +1,1 | 9 | 6 | 4 de 6 | 65,5 / 66,0 % | −3,8 % | no (V 6) |
| Goles Más 1,75 (asiát.) | 1,60 | 2,6 / 2,2 | +0,8 | 6 | 4 | 3 de 6 | 60,3 / 61,0 % | −3,5 % | no |
| Goles Más 2,0 (asiát.) | 1,78 | 2,6 / 2,2 | +0,6 | 6 | 4 | 3 de 6 | 53,7 / 54,8 % | −4,4 % | no |
| Goles Menos 2,25 (asiát.) | 1,78 | 2,6 / 2,2 | −0,3 | 1 | 4 | 2 de 6 | 55,8 / 54,6 % | −0,6 % | no |
| Goles Menos 2,0 (asiát.) | 2,10 | 2,6 / 2,2 | −0,6 | 1 | 4 | 2 de 6 | 47,3 / 46,2 % | −0,6 % | no |
| Goles Boca Más 0,5 | 1,36 | 1,3 / 1,16 | +0,8 | 6 | 9 | 5 de 6 | 70,0 / 70,6 % | −4,8 % | no (<1,40, L 6) |
| Goles Boca Menos 1,5 | 1,44 | 1,3 / 1,16 | +0,2 | 8 | 4 | 3 de 6 | 67,4 / 66,5 % | −2,9 % | no |
| Goles Rosario Menos 1,5 | 1,36 | 1,3 / 1,04 | +0,2 | 2 | 10 | 5 de 6 | 71,7 / 70,8 % | −2,5 % | no |
| Goles Rosario Más 0,5 | 1,45 | 1,3 / 1,04 | +0,8 | 10 | 2 | 4 de 6 | 66,0 / 66,2 % | −4,3 % | no (equipo débil: fuera) |
| 1T Menos 1,0 (asiát.) | 1,60 | — / 0,99 | s/d | s/d | s/d | s/d | 60,6 / 61,1 % | −3,1 % | sin ficha 1T |
| 1T Menos 1,25 (asiát.) | 1,42 | — / 0,99 | s/d | s/d | s/d | s/d | 68,6 / 68,9 % | −2,6 % | sin ficha 1T |
| 1T Más 0,5 | 1,55 | — / 0,99 | s/d | s/d | s/d | s/d | 62,2 / 61,8 % | −3,6 % | sin ficha 1T |
| 2T Menos 1,5 | 1,55 | — / 1,21 | s/d | s/d | s/d | s/d | 64,6 / 61,9 % | +0,1 % | sin ficha 2T |
| 2T Más 0,5 | 1,33 | — / 1,21 | s/d | s/d | s/d | s/d | 71,4 / 72,9 % | −5,0 % | sin ficha 2T |
| Ambos marcan No | 1,80 | — | n/a | 4 | 8 | 2 de 6 | 52,8 / 52,2 % | −5,0 % | no |
| Ambos marcan Sí | 1,95 | — | n/a | 6 | 2 | 4 de 6 | 47,2 / 47,8 % | −8,0 % | no |
| Boca +0,25 (asiát.) | 1,55 | — | n/a | Boca no perdió 10 de 10 | | Boca no perdió 6 de 6 | 63,1 / 63,0 % | −2,3 % | n/a (ver punto 6) |
| Boca -0 (empate anula) | 1,78 | — | n/a | Boca ganó 9 de 10; Rosario perdió 0 de 10 | | Boca ganó 3 de 6 | 54,9 / 54,9 % | −2,4 % | n/a |
| Boca o empate (X2) | 1,42 | — | n/a | Boca no perdió 10 de 10 | | 6 de 6 | 68,6 / 68,4 % | −2,5 % | n/a (cuota < 1,50 para BB Boost) |
| Rosario o empate (1X) / +1 | 1,55 | — | n/a | Rosario no perdió 10 de 10 | | 3 de 6 | 62,7 / 62,1 % | −2,9 % | n/a, lado «débil»: fuera |
| 12 (no hay empate) | 1,35 | — | n/a | 8 | 9 | 3 de 6 | 68,7 / 69,5 % | −7,3 % | sí, pero cuota 1,35 |
| Empate | 3,10 | — | n/a | 2 | 1 | 3 de 6 | 31,3 / 30,5 % | −2,9 % | no |
| Descanso o final: Empate | 1,57 | — | n/a | s/d | s/d | s/d | 59,2 / 59,5 % | −7,1 % | sin ficha 1T |
| Gana Boca / Gana Rosario | 2,52 / 3,00 | — | n/a | 9 / 8 | 0 / 0 (rival perdió) | 3 / 0 | 37,3 / 31,4 % | −5,9 % | no |
(Más líneas —0,5, 1,25, 3,5, 4,5, 1T 1,5, handicaps, htft— están en la ficha y el informe; todas con EV negativo o ≈ 0 y ninguna excluida por colchón.)

## Cumple 7 de 10 en ambos con cuota ≥ 1,50 en goles/resultado: ninguna
Lo único que cumple en ambos equipos son líneas por debajo de 1,40 (Goles Más 0,5 @1,10, Menos 4,5 @1,07, «12» @1,35). Para el BB Boost las patas de goles/resultado son por contexto y no por regularidad; hay que decirlo así.

## Regla del repo: equipo débil
Boca (1.º, favorito del mercado 37,7 % frente a 31,7 %, 0 derrotas en 6 directos) es el lado fuerte; Rosario (local, 2.º, 0 victorias en 6 directos) es el lado «débil» por mercado y directos, aunque invicto en 10. Por la regla se descartan patas de **gol/resultado de Rosario** (Rosario o empate, Rosario +1, Rosario Más 0,5 goles, Rosario Ganar). Patas del lado Boca o neutrales (totales) permitidas.

## Cinco mejores líneas para un BB (cuota ≥ 1,50 preferidas; ≥ 1,40 marca)
1. **Goles Menos 2,5 @1,60** (p 61,7 %, EV −1,3 %).
2. **Boca +0,25 @1,55** (alternativa: Boca -0 @1,78; X2 @1,42 queda <1,50).
3. **1T Menos 1,0 @1,60** (o Menos 1,25 @1,42): solo modelo/mercado.
4. **Ambos marcan No @1,80** (p 52,8 %): la más floja de las cinco.
5. **2T Menos 1,5 @1,55** (p 64,6 % frente a 61,9 %): solo modelo/mercado.
Las patas 1 y 3 son casi el mismo guion (poco gol) y 1 y 2 también (1-0, 0-0, 1-1): Betano rebaja el precio BB si se parecen (leer `mc-leg`). Ver predicción abajo.

## Qué las rompe
- Menos 2,5: gol temprano de Rosario (la racha de 3,2 goles totales por partido), penal (0,35 por partido del árbitro, 7 en 20), expulsión (15 %), «partido abierto» 17 %. Peor guion del modelo: empate 0-0 no la rompe; el que más: favorito golpea y se abre.
- Boca +0,25: derrota de Boca en Rosario (Boca fue local o visitante en esas 10: no leído por sede).
- 1T Menos 1,0: 2+ goles antes del descanso (≈ 26 %).
- Ambos No: 1-1 y 2-1, Rosario marca (Rosario marcó en 10 de 10 sus últimos partidos de la serie: L Más 0,5 goles = 10 de 10).

## Contexto de ESTE partido a favor / en contra (solo hechos leídos)
A favor de pocos goles: semifinal a partido único, 1.º contra 2.º de la anual, importancia alta, tabla anual → ≈2,24 goles, base de liga 2,11. En contra: racha de 10 (Rosario 3,2 goles por partido), directos con 4 de 6 con ambos marcando y 3 de 6 con 3+ goles, penales del árbitro (7 en 20), sin onces: porteros y delanteros no confirmados. El árbitro (Tello, 5,35 tarjetas/partido) pesa en tarjetas, no en goles. Sin dato: sede de cada uno de los últimos 10, posesión del partido real, clima (no se recolecta).

## Límites
Sin goles por tiempo → 1T/2T solo modelo y mercado. Muestra de 10 con rivales sin ajustar; directos n = 6 (orientación local/visitante de los marcadores no verificada). El modelo se apoya en el precio de Betano: coincidir con el mercado no prueba nada. Una sola lectura de cuotas. Asiáticas en Bet Builder no confirmadas.

## Predicción comprobable para el `guion` (cuota ≥ 1,35 y con mercado directo)
«**Se marcan 2 goles o menos en los 90' (Goles Menos 2,5 @1,60) y Boca no pierde (Boca +0,25 @1,55 / X2 @1,42)**». Subpredicción: 1T con 1 gol o menos (1T Menos 1,5 @1,30 queda <1,35: usar 1T Menos 1,0 @1,60, 0 goles gana completo). Se califica con el marcador final y el del descanso.
