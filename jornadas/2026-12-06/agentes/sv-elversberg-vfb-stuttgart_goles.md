# SV Elversberg - VfB Stuttgart · goles y resultado (agente goles-resultado)
Alemania Bundesliga · 06-Dec-2026 11:30 Bogotá · pool `bb/cand3_sv-elversberg-vfb-stuttgart.json` (precios leídos 2026-12-06T06:15:01.859Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
11:30 Bogotá, Bundesliga: 15.º (13 pts, 17 GF y 24 GC en 11 PJ) contra 11.º. El mercado espera más goles que la ficha (línea principal 3.5, ambos Sí @1.37 ≈ 68 %). Pesan los topes (total Menos 4.5, Stuttgart Menos 2.5), córners Más y tarjetas; resultado: Stuttgart 2 @1.88. Sin directos en la ficha.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.15 · visitante 1.7 · total **2.85**. Local: GF 1.0 / GC 2.1, 2G 1E 7P, portería a cero 1/10, sin marcar 6/10, ambos marcan 4/10 (marcadores: 0-5 0-1 1-2 4-1 0-2 0-4 4-3 0-1 0-0 1-2). Visitante: GF 1.3 / GC 1.3, 4G 3E 3P, portería a cero 3/10, sin marcar 3/10, ambos marcan 5/10 (2-1 2-2 0-2 0-0 1-0 0-2 4-2 1-0 2-3 1-1).
- Directos: **sin dato** (la ficha no trae enfrentamientos directos).
- Elversberg hace 1.0 y concede 2.1 (7 derrotas de 10, 6 sin marcar, ya 0-5, 0-4, 4-3); Stuttgart 1.3 / 1.3 (4G 3E 3P). Esperado 1.15 + 1.70 = 2.85. Pero la tabla da 41 goles totales en 11 PJ del Elversberg (3.7 por partido) y 34 del Stuttgart (3.1) y el mercado fija la línea en 3.5: la ficha de 10 es más baja que el mercado y la tabla. A favor de Menos 4.5 y de Stuttgart Menos 2.5: Stuttgart ≥3 goles en 1 de 10; en contra: Elversberg concede 2.1 y juega partidos abiertos (4-3, 0-5).

**2. Qué se juega y ritmo.** Dato: Bundesliga, Ronda 12 · «Bundesliga 26/27»: SV Elversberg 15.º (13 pts, 11 PJ, GF 17 GC 24) · VfB Stuttgart 11.º (14 pts, 11 PJ, GF 17 GC 17) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina visitante, ritmo sin dato (escrito por `guion_base.py`, automático, no una lectura manual).
- Bundesliga R12, ambos en zona media-baja; sin derbi ni decisión; guion automático: visitante, córners Más 9 @1.45 y goles Menos 4.5 @1.40. Sin dato de ánimo/rotación.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Elversberg: Nicholas Mickelson se perdió los dos últimos partidos; Stuttgart: Jeff Chabot fuera al menos hasta el año nuevo. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Elversberg con Mickelson que se perdió los dos últimos partidos (sin dato de regreso); Stuttgart sin Chabot (central) hasta año nuevo → debilita al Stuttgart atrás (a favor de que Elversberg anote; en contra de total Menos 4.5 en un partido abierto). Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 12 patas del pool = ninguna. Modelo (resumen del guion): local 25% · empate 23% · visitante 52%; goles esperados ≈ 2.9. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 27% / 23% / 50%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p .704 / .647 vs mercado .682 / .625. Modelo 25/23/52 vs mercado 27/23/50: sin discrepancia. La ficha (2.85) y el mercado (3.5) discrepan en goles: no hay colchón real para Menos 4.5 si el mercado acierta.

**5. Ambos marcan.** Dato: si @1.37 (L 4 de 10 · V 5 de 10 · D sin directos) · no @2.95 (L 6 de 10 · V 5 de 10 · D sin directos). Mercado sin margen: Sí 68%.
- Sí @1.37 (≈ 68 % sin margen): Elversberg 4/10, Stuttgart 5/10, **sin directos**; No @2.95 (6/10 y 5/10). El mercado paga Sí muy bajo pero la regularidad no lo respalda: discrepancia que dice que hay información (bajas, abierto) que la ficha no ve, o que el precio es caro.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @3.55 (L 2 de 10 · V 3 de 10 · D sin directos) · X @4.15 (L 1 de 10 · V 3 de 10 · D sin directos) · 2 @1.88 (L 7 de 10 · V 4 de 10 · D sin directos) · 1X @1.95 (L 3 de 10 · V 6 de 10 · D sin directos) · X2 @1.32 (L 8 de 10 · V 7 de 10 · D sin directos · CUMPLE) · 12 @1.23 (L 9 de 10 · V 7 de 10 · D sin directos · CUMPLE).
- Stuttgart 2 @1.88 (L7 V4: Elversberg perdió 7 de 10 pero Stuttgart solo ganó 4); X2 @1.32 cumple (L8 V7); 12 @1.23 cumple (L9 V7); 1 @3.55, 1X @1.95 no cumplen. Stuttgart empata 3 y pierde 3 de 10; Elversberg gana 2/10. Sin directos.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.24, 3.95) · 1T 1.5 (2.02, 1.78) · 2T 0.5 (1.12, 6.1) · 2T 1.5 (1.55, 2.42). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 4.5 | @1.39 | 2.85 | +1.65 | 7 de 10 | 8 de 10 | sin directos | sí | 0.704 | 0.682 | -2.1% |
| Visitante Menos 2.5 | @1.47 | 1.7 | +0.80 | 7 de 10 | 9 de 10 | sin directos | sí | 0.647 | 0.625 | -4.8% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Menos 4.5 @1.39 — veredicto: **media**
- Regularidad: local 7/10, visitante 8/10 (cumple); esperado 2.85 vs línea 4.5 (colchón +1.65, informativo).
- Qué la apoya en ESTE partido: ≤4 goles totales en 7/10 (Elversberg) y 8/10 (Stuttgart); esperado 2.85 (colchón +1.65).
- Qué la contradice: cumple justo en Elversberg (3 de 10 con ≥5 goles: 0-5, 4-3, 4-1); la tabla indica 3.7 goles por partido del Elversberg y el mercado espera 3.5; Stuttgart sin Chabot; 10 penales en 20 partidos del árbitro; EV −2 %; sin directos.
- Predicción comprobable: 4 goles o menos.

### Visitante Menos 2.5 @1.47 — veredicto: **media**
- Regularidad: local 7/10, visitante 9/10 (cumple); esperado 1.7 vs línea 2.5 (colchón +0.80, informativo).
- Qué la apoya en ESTE partido: Stuttgart ≤2 goles en 9/10 (solo el 4-2) y Elversberg concede ≤2 en 7/10; esperado 1.7; Stuttgart es de goles justos (1.3).
- Qué la contradice: Stuttgart es el favorito (50 %) contra el equipo que concede 2.1 (2.2 en la tabla); sin Chabot el Stuttgart juega más abierto; 10 penales del árbitro en 20 partidos; p .647 y EV −5 % a 1.47 (la cuota bajó de 1.50).
- Predicción comprobable: el Stuttgart marca como mucho 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Más 2.5 @1.38 (L6 V4, no cumple), Menos 4.25 @1.47 y 4.0 @1.57 (asiáticas; L6 V7), Stuttgart Más 1.5 @1.50 (L6 V4), ambos Sí @1.37 (no cumple), X2 @1.32 (cumple), 12 @1.23 (cumple, paga <1.30), 2 @1.88. El «empate no apuesta Elversberg» de la previa no figura en la ficha ni en el pool (no verificado si Betano lo ofrece).

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.15 / 1.7; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (11%), 0-1 (10%), 1-2 (10%), 0-2 (8%); 1/X/2 = 26/24/50% frente a 27/23/50% del mercado.
- 1-1 por la ficha (Poisson 11 %; esperado 1.15-1.7) y 1-2 / 0-2 por el mercado (Stuttgart 50 %). Central: 1-2 o 0-1/0-2.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 4.5, Visit. Menos 2.5; caen —. Otras familias: se mantienen total Menos 4.5, Stuttgart Menos 2.5, ambos Sí; cae «Stuttgart gana»; conteos en su esperado.
- **0-1** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 4.5, Visit. Menos 2.5; caen —. Otras familias: Stuttgart lidera: se mantienen los topes de goles y remates/tiros al arco Stuttgart Menos 19.5/7.5 (administra); córners totales Más 9.5 dependen de que Elversberg persiga; tarjetas totales Más 2.5 se mantienen.
- **1-2** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 4.5, Visit. Menos 2.5; caen —. Otras familias: se mantienen Menos 4.5 y Stuttgart Menos 2.5; partido abierto: córners locales Más 3.5 y totales Más 9.5 se mantienen; tiros al arco totales Menos 12.5 en riesgo leve.
- **0-2** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 4.5, Visit. Menos 2.5; caen —. Otras familias: se mantienen ambos topes; Stuttgart cede balón al ir ganando: remates Stuttgart Menos 19.5 y tiros al arco Stuttgart Menos 7.5 se mantienen; córners Elversberg Más 3.5 se mantiene.
- **2-3** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen —; caen Total Menos 4.5, Visit. Menos 2.5. Otras familias: **caen total Menos 4.5 (5 goles) y Stuttgart Menos 2.5** (3 goles): es el guion de los 3 partidos de Elversberg con ≥5 goles; córners y tarjetas altos.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Victoria del Elversberg, empate no apuesta» (Elversberg sorprende a los grandes de vez en cuando). **Contradice** a la ficha y al mercado (Elversberg gana 2/10, 25–27 %) y es una pata de resultado del equipo débil; sin cuota leída. Compatible con Stuttgart Menos 2.5 y con Menos 4.5 en 1-0/2-1.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Max Burda: 10 penales en 20 partidos (0.50 por partido, el más alto de los 14 partidos): riesgo directo para ambos topes de goles.

## Regla del equipo débil (0 de 5 en BB)
Elversberg es el débil: la previa pide su victoria (DNB) y «Elversberg marca / no pierde» no están en el pool; 1 @3.55 y 1X @1.95 no cumplen. Las del pool son topes: no caen en la regla, pero el árbitro con 10 penales las expone.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Menos 4.5 @1.39** (L 7/10, V 8/10, sin directos; media: sin colchón real frente a un mercado de 3.5 y un árbitro con 10 penales). Alternativa: Stuttgart Menos 2.5 @1.47 (L7 V9; media).
- Predicción comprobable para el guion: 4 goles o menos y Stuttgart ≤2 (central 1-2 / 0-2 / 1-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
