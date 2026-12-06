# FC Schalke 04 - Borussia Dortmund · goles y resultado (agente goles-resultado)
Alemania Bundesliga · 06-Dec-2026 09:30 Bogotá · pool `bb/cand3_fc-schalke-04-borussia-dortmund.json` (precios leídos 2026-12-06T06:14:54.511Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
09:30 Bogotá, Bundesliga: 16.º (7 pts, 6 GF en 11 PJ) contra 4.º. Pesan los topes de goles (Dortmund Menos 2.5, total Menos 3.5, guion «visitante») y las tarjetas Menos 5.5; resultado: Dortmund 2 @1.65. Ambos marcan Sí tiene 8/10 en Dortmund pero 4/10 en Schalke.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.05 · visitante 1.75 · total **2.8**. Local: GF 0.6 / GC 1.8, 1G 3E 6P, portería a cero 3/10, sin marcar 6/10, ambos marcan 4/10 (marcadores: 1-8 0-0 1-2 0-2 0-2 0-0 0-1 1-2 0-0 3-1). Visitante: GF 1.7 / GC 1.5, 6G 2E 2P, portería a cero 2/10, sin marcar 0/10, ambos marcan 8/10 (2-5 1-2 1-1 1-0 2-1 2-1 2-2 3-2 1-0 2-1).
- Directos (n 2, perspectiva del local de hoy): 0G 1E 1P, GF 1.0 / GC 1.5, ambos marcan 1/2 (2-2 0-1).
- Schalke casi no anota (0.6, sin marcar 6/10) y concede 1.8 (con un 1-8); Dortmund hace 1.7 y concede 1.5 (ambos marcan 8/10). Esperado 1.05 / 1.75 = 2.8. A favor de Menos 3.5 y de Dortmund Menos 2.5 (Dortmund ≥3 goles solo en 1 de 10); en contra: los dos vienen subiendo (4.0 totales en los últimos 3 contra 2.4 y 3.2).

**2. Qué se juega y ritmo.** Dato: Bundesliga, Ronda 12 · FC Schalke 04 16.º de 18 (zona baja) · «Bundesliga 26/27»: FC Schalke 04 16.º (7 pts, 11 PJ, GF 6 GC 19) · Borussia Dortmund 4.º (24 pts, 11 PJ, GF 18 GC 9) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina visitante, ritmo sin dato (escrito por `guion_base.py`, automático, no una lectura manual).
- Bundesliga R12, Schalke en zona baja (16.º con 6 GF), Dortmund 4.º; sin derbi/decisión. Guion automático: domina el visitante, ritmo n/d; goles Menos 3.75 @1.44 y tarjetas menos que 5.5. Sin dato de ánimo.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Schalke sin Junior Dina Ebimbe; Dortmund sin Marcel Sabitzer ni Konstantinos Karetsas. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Schalke sin Dina Ebimbé; Dortmund sin Sabitzer ni Karetsas (dos mediocampistas ofensivos) → a favor de Dortmund Menos 2.5 y de total Menos. Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 8 patas del pool = ninguna. Modelo (resumen del guion): local 16% · empate 22% · visitante 62%; goles esperados ≈ 2.8. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 19% / 23% / 58%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p modelo (.624 / .661) pegada al mercado (.614 / .650). Modelo 16/22/62 vs mercado 19/23/58: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.62 (L 4 de 10 · V 8 de 10 · D 1 de 2) · no @2.2 (L 6 de 10 · V 2 de 10 · D 1 de 2). Mercado sin margen: Sí 58%.
- Sí @1.62: Schalke 4/10 y Dortmund 8/10, directos 1/2; No @2.20 (6/10 y 2/10). Sin «cumple»: Schalke sin marcar en 6/10 frena el Sí; el mercado (58 %) sigue a Dortmund.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @4.9 (L 1 de 10 · V 2 de 10 · D 0 de 2) · X @4.2 (L 3 de 10 · V 2 de 10 · D 1 de 2) · 2 @1.65 (L 6 de 10 · V 6 de 10 · D 1 de 2) · 1X @2.3 (L 4 de 10 · V 4 de 10 · D 1 de 2) · X2 @1.2 (L 9 de 10 · V 8 de 10 · D 2 de 2 · CUMPLE) · 12 @1.22 (L 7 de 10 · V 8 de 10 · D 1 de 2 · CUMPLE).
- Dortmund 2 @1.65: L6 V6 no cumple; X2 @1.20 cumple L9 V8 (D2/2) pero paga poco; 12 @1.22 cumple (L7 V8). Schalke gana 1 de 10 y empata 3; Dortmund gana 6 y empata 2. Directos: 1 empate y 1 victoria del Dortmund (n 2).

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.31, 3.35) · 1T 1.5 (2.35, 1.57) · 2T 0.5 (1.18, 4.7) · 2T 1.5 (1.8, 1.98). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 3.5 | @1.55 | 2.8 | +0.70 | 8 de 10 | 7 de 10 | 1 de 2 | sí | 0.624 | 0.614 | -3.2% |
| Visitante Menos 2.5 | @1.45 | 1.75 | +0.75 | 9 de 10 | 9 de 10 | 2 de 2 | sí | 0.661 | 0.650 | -4.2% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Menos 3.5 @1.55 — veredicto: **media-floja**
- Regularidad: local 8/10, visitante 7/10 (cumple); esperado 2.8 vs línea 3.5 (colchón +0.70, informativo).
- Qué la apoya en ESTE partido: ≤3 goles en 8/10 (Schalke) y 7/10 (Dortmund); esperado 2.8; Dortmund sin Sabitzer ni Karetsas; Schalke marca 0.6.
- Qué la contradice: cumple justo en Dortmund (7/10: 3 de sus 10 con ≥4 goles, 2-5, 2-2 y 3-2); ambos con goles en alza (4.0 en últimos 3); la previa de Flashscore apunta a Más 2.5 con victoria Dortmund (3 goles caben en Menos 3.5); p .624, EV −3 %; directos 1/2 (n 2).
- Predicción comprobable: 3 goles o menos.

### Visitante Menos 2.5 @1.45 — veredicto: **sólida**
- Regularidad: local 9/10, visitante 9/10 (cumple); esperado 1.75 vs línea 2.5 (colchón +0.75, informativo).
- Qué la apoya en ESTE partido: Dortmund ≤2 goles en 9/10 (solo el 3-2 pasó de 2) y Schalke concede ≤2 en 9/10 (el único ≥3 fue el 1-8); directos 2/2; sin Sabitzer ni Karetsas; esperado 1.75.
- Qué la contradice: Dortmund es favorito (58 %) contra un Schalke que concede 1.8 (19 GC en 11 PJ) y el 1-8 muestra el techo; p .661, EV −4 %; la previa pide Más 2.5 con victoria de Dortmund (cabe 0-3 como contraejemplo).
- Predicción comprobable: Dortmund marca como mucho 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: Schalke Menos 1.5 @1.36 (L9 V6, no cumple por Dortmund 6/10), total Menos 3.75 @1.44 (asiática; cumple L8 V7), total Más 2.25 @1.45 y 2.5 @1.60 (L4 V7, no cumplen), Schalke Más 0.5 @1.44 (L4 V8, no cumple: pata del equipo débil), Dortmund Más 1.5 @1.57 (no cumple). X2 @1.20 y 12 @1.22 cumplen pero pagan <1.30. ambos Sí @1.62 no cumple.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.05 / 1.75; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (11%), 0-1 (11%), 1-2 (10%), 0-2 (9%); 1/X/2 = 23/24/54% frente a 19/23/58% del mercado.
- 1-2 / 0-2 Dortmund (esperado 1.05-1.75; mercado 58 % Dortmund; Poisson simple 1-1, 0-1, 1-2). Central: 1-2 o 0-2.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **0-2** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 2.5; caen —. Otras familias: Dortmund lidera y controla: se mantienen remates visitante Menos 18.5 (controla sin volumen) y tarjetas totales Menos 5.5; córners local Más 2.5 se mantiene (Schalke empuja en el 2T); fueras visitante Más 1.5 se mantiene.
- **1-2** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 2.5; caen —. Otras familias: partido más abierto: se mantienen córners local Más 2.5 y fueras total Más 3.5; en riesgo tiros al arco total Menos 11.5 y remates visitante Menos 18.5 si Dortmund domina el volumen.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 2.5; caen —. Otras familias: Schalke aguanta: se mantienen córners local Más 2.5 y tarjetas Menos 5.5; cae cualquier pata «Dortmund gana».
- **0-3** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5; caen Visit. Menos 2.5. Otras familias: Menos 3.5 se mantiene (3 goles) pero **cae Dortmund Menos 2.5**; Dortmund domina volumen: remates visitante Menos 18.5 en riesgo y tiros al arco total Menos 11.5 en riesgo.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Victoria del Dortmund y más de 2,5 goles» (mala forma local y dominio de Dortmund). **Coincide** con el mercado (Dortmund 58 %) y con Dortmund 6 victorias de 10; **contradice** al guion automático (goles Menos 3.75) y a la ficha en el Más 2.5 (L4 V7 no cumple: Schalke 6 de 10 sin marcar). Compatible con Menos 3.5 solo con exactamente 3 goles.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Sven Jablonski: 3 penales en 20 partidos; sin sesgo.

## Regla del equipo débil (0 de 5 en BB)
Schalke es el débil: ninguna candidata le pide gol o resultado (Schalke Más 0.5 @1.44 no cumple y sería la pata prohibida). Las dos del pool son topes: no caen en la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Dortmund Menos 2.5 @1.45** (L 9/10, V 9/10, directos 2/2; sólida: ataque dependiente de bajas de mediocampo y rival que casi no marca). Total Menos 3.5 @1.55 queda como media-floja.
- Predicción comprobable para el guion: Dortmund gana marcando 2 goles como máximo (central 0-2 / 1-2); total ≤3.

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
