# Tottenham Hotspur - Arsenal FC · goles y resultado (agente goles-resultado)
Inglaterra Premier League · 06-Dec-2026 11:30 Bogotá · pool `bb/cand3_tottenham-hotspur-arsenal-fc.json` (precios leídos 2026-12-06T06:15:02.614Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
Derbi del norte de Londres 11:30 Bogotá, líder Arsenal (30 pts) contra 10.º. El guion automático no pudo poner predicción de goles; la previa va por Menos 2.5. Pesan goles Más 1.5 / ambos marcan (directos 5/6) frente a Menos 3.5 (directos 2/6): los directos no coinciden con la ficha de 10.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.3 · visitante 1.25 · total **2.55**. Local: GF 1.6 / GC 1.0, 5G 2E 3P, portería a cero 4/10, sin marcar 1/10, ambos marcan 5/10 (marcadores: 1-1 2-0 2-0 0-1 2-0 2-0 3-1 1-1 2-3 1-3). Visitante: GF 1.5 / GC 1.0, 4G 6E 0P, portería a cero 3/10, sin marcar 0/10, ambos marcan 7/10 (1-1 2-2 1-1 2-2 1-0 2-1 1-0 1-1 2-0 2-2).
- Directos (n 6, perspectiva del local de hoy): 0G 1E 5P, GF 1.2 / GC 2.7, ambos marcan 5/6 (1-4 1-4 1-2 0-1 2-3 2-2).
- Ambos de poca vulnerabilidad pero con goles: Tottenham 1.6 a favor / 1.0 en contra (4 porterías a cero), Arsenal 1.5 / 1.0 (6 empates, invicto en 10), ambos marcan 5/10 y 7/10. Esperado 2.55. Directos (n 6): Arsenal ganó 5, 3.8 goles por partido, ambos marcan 5/6: en contra de Menos 3.5 y de la previa Menos 2.5.

**2. Qué se juega y ritmo.** Dato: Premier League, Ronda 14 · Arsenal FC 1.º de 20 (arriba) · «Premier League 26/27»: Tottenham Hotspur 10.º (19 pts, 13 PJ, GF 15 GC 12) · Arsenal FC 1.º (30 pts, 13 PJ, GF 20 GC 10) · importancia normal, decisivo False, derbi True, nada en juego False. Guion del repo: domina visitante, ritmo sin dato (escrito por `guion_base.py`, automático, no una lectura manual).
- Premier R14, derbi (el empate gana peso según el repo); Arsenal 1.º, Tottenham 10.º. Guion automático: domina visitante, sin predicciones. Sin dato de ánimo/rotación.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Tottenham podría recuperar a James Maddison; Arsenal: Martín Zubimendi probablemente baja. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Tottenham podría recuperar a Maddison; Arsenal probablemente sin Zubimendi (pivote). Efecto: Maddison suma creación local (a favor de «Tottenham marca»); sin Zubimendi el Arsenal pierde cobertura (a favor de goles Más). Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 13 patas del pool = ninguna. Modelo (resumen del guion): local 23% · empate 26% · visitante 50%; goles esperados ≈ 2.5. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 24% / 27% / 49%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; modelo (.749 / .717 / .664) pegado al mercado (.732 / .697 / .646). Modelo 23/26/50 vs mercado 24/27/49: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.72 (L 5 de 10 · V 7 de 10 · D 5 de 6) · no @2.05 (L 5 de 10 · V 3 de 10 · D 1 de 6). Mercado sin margen: Sí 54%.
- Sí @1.72: Tottenham 5/10, Arsenal 7/10, directos 5/6 (a favor de Sí); No @2.05. Es la selección con más apoyo de directos, pero no cumple (Tottenham 5/10).

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @3.95 (L 5 de 10 · V 0 de 10 · D 0 de 6) · X @3.5 (L 2 de 10 · V 6 de 10 · D 1 de 6) · 2 @1.95 (L 3 de 10 · V 4 de 10 · D 5 de 6) · 1X @1.88 (L 7 de 10 · V 6 de 10 · D 1 de 6) · X2 @1.27 (L 5 de 10 · V 10 de 10 · D 6 de 6) · 12 @1.29 (L 8 de 10 · V 4 de 10 · D 5 de 6).
- 2 @1.95 y X2 @1.27: Arsenal invicto en sus 10 (X2 10/10, directos 6/6) pero Tottenham no ganó solo 5/10 → no cumple; empate 6/10 en Arsenal; 12 @1.29 (L8 V4); 1 @3.95. El derbi y los 6 empates apuntan a que el empate pesa; Tottenham 0 victorias en los 6 directos.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.4, 2.87) · 1T 1.5 (2.72, 1.45) · 2T 0.5 (1.25, 3.9) · 2T 1.5 (2.07, 1.72). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (3)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.3 | 2.55 | +1.05 | 9 de 10 | 8 de 10 | 5 de 6 | sí | 0.749 | 0.732 | -2.6% |
| Total Menos 3.5 | @1.37 | 2.55 | +0.95 | 7 de 10 | 7 de 10 | 2 de 6 | sí | 0.717 | 0.697 | -1.8% |
| Local Más 0.5 | @1.44 | 1.3 | +0.80 | 9 de 10 | 7 de 10 | 5 de 6 | sí | 0.664 | 0.646 | -4.3% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.3 — veredicto: **sólida**
- Regularidad: local 9/10, visitante 8/10 (cumple); esperado 2.55 vs línea 1.5 (colchón +1.05, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 9/10 (TOT) y 8/10 (ARS), directos 5/6 (3.8 de media); esperado 2.55, colchón 1.05; ambos marcan en 5/6 directos; sin Zubimendi; p .749.
- Qué la contradice: un derbi puede cerrarse (Arsenal 3 porterías a cero, Tottenham 4); EV −3 %; 1-0 / 0-1 / 0-0 ≈ 28 %.
- Predicción comprobable: al menos 2 goles.

### Total Menos 3.5 @1.37 — veredicto: **media-floja**
- Regularidad: local 7/10, visitante 7/10 (cumple); esperado 2.55 vs línea 3.5 (colchón +0.95, informativo).
- Qué la apoya en ESTE partido: ≤3 goles en 7/10 de cada uno; esperado 2.55, colchón 0.95; derbi y previa Menos 2.5 empujan a pocos goles.
- Qué la contradice: directos en contra: solo 2 de 6 con ≤3 goles (totales de los 6 directos: 5, 5, 3, 1, 5, 4 goles) y 3.8 de media; cumple justo en ambos; Arsenal ≥4 goles en 3 de 10; el contexto de Tottenham «bajando» (2.0 últimos 3) apoya Menos pero los directos no.
- Predicción comprobable: el partido termina con 3 goles o menos.

### Local Más 0.5 @1.44 — veredicto: **floja (regla del equipo débil)**
- Regularidad: local 9/10, visitante 7/10 (cumple); esperado 1.3 vs línea 0.5 (colchón +0.80, informativo).
- Qué la apoya en ESTE partido: Tottenham marcó en 9/10 y Arsenal concede ≥1 en 7/10; directos 5/6 con gol local.
- Qué la contradice: el local es el menor del mercado (2 @1.95 vs 1 @3.95); es la pata de gol del equipo débil (0 de 5 en BB); Arsenal 3 porterías a cero; p .664, EV −4 %.
- Predicción comprobable: el Tottenham marca al menos 1.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: Tottenham Menos 1.5 @1.36 (L4 V7, D4/6, no cumple), total Más 2.0 @1.45 (L3 V4, no cumple), Menos 3.0 @1.53 y 3.25 @1.44 (L7 V6, directos 1/6: no cumplen), ambos Sí @1.72 (no cumple, directos 5/6), X2 @1.27 (cumple solo en Arsenal: 10/10; Tottenham 5/10; paga <1.30), 1X @1.88 y 12 @1.29 (L8 V4) no cumplen.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.3 / 1.25; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (13%), 1-0 (10%), 0-1 (10%), 2-1 (8%); 1/X/2 = 38/27/35% frente a 24/27/49% del mercado.
- 1-1 (Poisson 13 %, esperado 1.3-1.25), con el mercado inclinando a Arsenal (49 %): 1-2 / 0-1 Arsenal. Central: 1-1 o 1-2.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5, Total Menos 3.5, Local Más 0.5; caen —. Otras familias: se mantienen Más 1.5, Menos 3.5 y «Tottenham marca»; conteos en su esperado; cae cualquier pata «Arsenal gana».
- **0-1** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5; caen Total Más 1.5, Local Más 0.5. Otras familias: Arsenal por delante: Tottenham persigue (sube remates local Más 10.5, tiros al arco local Más 2.5 se mantienen) y sube la presión de córners del local; cae «Tottenham marca»; Más 1.5 cae (1 gol).
- **1-2** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Más 1.5, Total Menos 3.5, Local Más 0.5; caen —. Otras familias: se mantienen Más 1.5, Menos 3.5, «Tottenham marca»; partido abierto: córners visitante Menos 6.5 y tiros al arco visitante Menos 5.5 en riesgo; tarjetas total Menos 6.5 en riesgo si se calienta.
- **2-3** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Más 1.5, Local Más 0.5; caen Total Menos 3.5. Otras familias: rompe total Menos 3.5 (5 goles; repite el 2-3 de los directos); se mantiene Más 1.5; tarjetas/córners totales altos, fueras total Menos 5.5 en riesgo.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: Menos 2.5 goles (el 77 % de los partidos de liga del Tottenham tuvo menos de 2.5). **Contradice a los directos** (5 de 6 con ≥3 goles; ambos marcan 5/6) y a la regularidad de Más 1.5 (9/10 y 8/10); es compatible con Menos 3.5 y con 1-1/1-0, no con el 2-3/1-4. La ficha propia confirma ≤2 goles solo en 7/10 (TOT) y 6/10 (ARS).

## Árbitro y penales (ValueStats, últimos 20 partidos)
Michael Oliver: 4 penales en 20 partidos; sin sesgo de goles.

## Regla del equipo débil (0 de 5 en BB)
Tottenham es el menor del mercado: «Tottenham marca» (@1.44) cae en la regla (0 de 5): **evitar** aunque tenga 9/10 y 5/6 en directos. Más 1.5 y Menos 3.5 totales no caen en ella.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 1.5 @1.30** (L 9/10, V 8/10, directos 5/6; sólida: derbi con 3.8 goles de media en los directos). Menos 3.5 @1.37 solo como media-floja por los directos.
- Predicción comprobable para el guion: al menos 2 goles y ambos marcan es el guion que dicen los directos (central 1-1 / 1-2).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
