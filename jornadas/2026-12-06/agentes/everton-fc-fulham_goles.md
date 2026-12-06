# Everton FC - Fulham · goles y resultado (agente goles-resultado)
Inglaterra Premier League · 06-Dec-2026 09:00 Bogotá · pool `bb/cand3_everton-fc-fulham.json` (precios leídos 2026-12-06T06:14:53.334Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
09:00 Bogotá, Premier R14 entre 13.º y 16.º sin nada decisivo; la previa de Flashscore va por goles Menos 2.5. Pesan goles Más 1.5 (empates con goles), tarjetas Más y los conteos de tiros; ambos marcan Sí tiene el apoyo de Fulham (7/10).

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.1 · visitante 1.2 · total **2.3**. Local: GF 1.2 / GC 1.5, 4G 2E 4P, portería a cero 2/10, sin marcar 3/10, ambos marcan 5/10 (marcadores: 1-2 1-1 0-4 3-1 1-0 3-1 0-2 0-2 2-2 1-0). Visitante: GF 0.9 / GC 1.0, 2G 5E 3P, portería a cero 2/10, sin marcar 1/10, ambos marcan 7/10 (1-1 1-2 1-1 1-1 1-1 0-1 1-0 1-0 1-2 1-1).
- Directos (n 6, perspectiva del local de hoy): 3G 3E 0P, GF 1.5 / GC 0.7, ambos marcan 4/6 (2-1 2-0 3-1 1-1 0-0 1-1).
- Fulham marca casi siempre exactamente 1 (9 de 10 partidos con 1 gol y 1 sin marcar), empata 5 de 10 y 7 de 10 son ambos marcan; Everton hace 1.2 y concede 1.5. Esperado 2.3 (línea principal 2.5). A favor de Más 1.5: 8/10 y 7/10 con ≥2 goles; en contra: con 0-0 / 1-0 / 0-1 en el 20 % de los partidos de Everton y el 30 % de los de Fulham no llega.

**2. Qué se juega y ritmo.** Dato: Premier League, Ronda 14 · «Premier League 26/27»: Everton FC 13.º (17 pts, 13 PJ, GF 14 GC 17) · Fulham 16.º (12 pts, 13 PJ, GF 13 GC 16) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina parejo, ritmo cerrado (escrito por `guion_base.py`, automático, no una lectura manual).
- Premier R14 sin derbi ni decisión; guion automático «parejo cerrado» con solo una predicción de tarjetas. Sin dato de rotación/ánimo.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Everton sin James Tarkowski (sancionado) ni Christian Nørgaard (lesión); Fulham sin Oscar Bobb; con dudas Joachim Andersen y Emile Smith-Rowe. Ficha: bajas ninguna anotada, dudas ninguna.
- Everton sin Tarkowski (sancionado) y Nørgaard (lesión) → defensa más débil, a favor de goles Más y de «Fulham marca»; Fulham sin Bobb y con dudas Andersen y Smith-Rowe (central y creativo). Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 14 patas del pool = ninguna. Modelo (resumen del guion): local 40% · empate 28% · visitante 31%; goles esperados ≈ 2.3. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 40% / 28% / 32%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p .737 y .714 pegadas al mercado (.723 / .693). Modelo 40/28/31 vs mercado 40/28/32: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.72 (L 5 de 10 · V 7 de 10 · D 4 de 6) · no @2.05 (L 5 de 10 · V 3 de 10 · D 2 de 6). Mercado sin margen: Sí 54%.
- Sí @1.72: Everton 5/10, Fulham 7/10, directos 4/6; No @2.05 (5/10 y 3/10). A favor de Sí: Fulham y los directos; no cumple (Everton 5/10). La previa de Flashscore va en dirección contraria (Menos 2.5).

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @2.37 (L 4 de 10 · V 3 de 10 · D 3 de 6) · X @3.35 (L 2 de 10 · V 5 de 10 · D 3 de 6) · 2 @3.0 (L 4 de 10 · V 2 de 10 · D 0 de 6) · 1X @1.42 (L 6 de 10 · V 8 de 10 · D 6 de 6) · X2 @1.6 (L 6 de 10 · V 7 de 10 · D 3 de 6) · 12 @1.31 (L 8 de 10 · V 5 de 10 · D 3 de 6).
- Everton (1) @2.37 y Fulham (2) @3.00: parejo con ligera ventaja local; empates 2/10 y 5/10, directos 3 empates de 6 (Everton nunca perdió en los 6). 1X @1.42 L6 V8 D6/6 (no cumple: Everton ganó o empató solo 6 de 10).

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.44, 2.75) · 1T 1.5 (2.87, 1.4) · 2T 0.5 (1.25, 3.9) · 2T 1.5 (2.07, 1.72). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.33 | 2.3 | +0.80 | 8 de 10 | 7 de 10 | 5 de 6 | sí | 0.737 | 0.723 | -2.0% |
| Visitante Más 0.5 | @1.36 | 1.2 | +0.70 | 8 de 10 | 9 de 10 | 4 de 6 | sí | 0.714 | 0.693 | -2.9% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.33 — veredicto: **sólida (justa en el visitante)**
- Regularidad: local 8/10, visitante 7/10 (cumple); esperado 2.3 vs línea 1.5 (colchón +0.80, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 8/10 (Everton) y 7/10 (Fulham), 5/6 directos; Everton sin Tarkowski ni Nørgaard; esperado 2.3 y colchón 0.8.
- Qué la contradice: la previa de Flashscore apuesta a Menos 2.5 («los goles escasean»); 1-0/0-1/0-0 ≈ 30 %; ambos con muchos empates 1-1 (que sí cumplen); guion «cerrado»; EV −2 %.
- Predicción comprobable: al menos 2 goles; lo más probable 1-1 o un 2-1.

### Visitante Más 0.5 @1.36 — veredicto: **media por datos, cae en la regla del equipo débil**
- Regularidad: local 8/10, visitante 9/10 (cumple); esperado 1.2 vs línea 0.5 (colchón +0.70, informativo).
- Qué la apoya en ESTE partido: Fulham marcó en 9/10 y Everton concedió en 8/10; directos 4/6 con gol de Fulham; Everton sin dos titulares defensivos.
- Qué la contradice: Fulham es el visitante y el menor en mercado (31 % vs 40 %); casi siempre marca solo 1 gol; es una pata de gol del equipo débil: 0 de 5 en BB; p .714, EV −3 %.
- Predicción comprobable: Fulham marca al menos un gol.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Menos 3.5 @1.34 (L6 V10, no cumple), Menos 3.25 @1.42 (L5 V8), Menos 3.0 @1.50 (L5 V8), total Más 1.75 @1.39 y 2.0 @1.50 (L5 V2, no cumplen), Fulham Menos 1.5 @1.47 (L5 V10, D6/6, no cumple por Everton), Everton Más 0.5 @1.27 (cumple, paga poco), Everton Menos 1.5 @1.62. 1X @1.42 (D6/6, no cumple), X2 @1.60, 12 @1.31 (L8 V5, no cumple); ambos Sí @1.72.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.1 / 1.2; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (13%), 0-1 (12%), 1-0 (11%), 0-0 (10%); 1/X/2 = 33/28/38% frente a 40/28/32% del mercado.
- 1-1 (Poisson 13 %, esperado 1.1-1.2); central 1-1 o 1-0 Everton; el mercado casi no inclina (40/28/32).

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5, Visit. Más 0.5; caen —. Otras familias: se mantienen total Más 1.5 y Fulham marca; es el más probable (5 empates 1-1 de 10 en Fulham); conteos de tiros en su esperado.
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5, Visit. Más 0.5. Otras familias: Everton por delante: cae «Fulham marca»; se mantiene Más 1.5 solo si hay otro gol (aquí no: 1 gol = cae); remates Everton Menos 15.5/16.5 sufre si Everton domina el balón.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5, Visit. Más 0.5; caen —. Otras familias: se mantienen Más 1.5 y Fulham marca; partido abierto sube tiros al arco total Más 6.5 y córners; tarjetas total Más 2.5 se mantiene.
- **0-0** (ambos No/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5, Visit. Más 0.5. Otras familias: cae total Más 1.5 y Fulham marca; se mantienen conteos Menos (remates/tiros al arco locales, fueras Menos), cae tiros al arco total Más 6.5 y remates Fulham Más 10.5 probablemente.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: Menos 2.5 goles («los goles escasean en el Hill Dickinson y ninguno es goleador»). La ficha la respalda a medias: Fulham ≤2 goles en 8/10, pero Everton solo 5/10 y directos 4/6; **contradice** «Más 1.5 + ambos marcan» solo en 0-0/1-0/0-1; es compatible con Más 1.5 en 1-1 / 2-0 / 0-2.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Samuel Barrott: 4 penales en 20 partidos; sin sesgo.

## Regla del equipo débil (0 de 5 en BB)
«Fulham marca» (@1.36) es pata de gol del equipo menor: cae en la regla (0 de 5 en BB: Once Caldas marca, Westerlo o empate...). Aunque tenga 9/10 y 8/10, **evitar**. Más 1.5 total es neutra respecto de la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 1.5 @1.33** (L 8/10, V 7/10, directos 5/6; sólida pero justa: el visitante cumple en el mínimo y la previa va por Menos 2.5).
- Predicción comprobable para el guion: al menos 2 goles; Fulham y Everton se reparten 1-1 o 2-1 (central 1-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
