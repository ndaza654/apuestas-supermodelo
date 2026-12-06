# Gremio RS - Palmeiras SP · goles y resultado (agente goles-resultado)
Brasil Copa do Brasil · 06-Dec-2026 14:00 Bogotá · pool `bb/cand3_gremio-rs-palmeiras-sp.json` (precios leídos 2026-12-06T06:14:55.682Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
14:00 Bogotá, **final de la Copa do Brasil** (importancia alta, decisivo, sin tabla). El contexto manda: finales cerradas y goles Menos; el pool solo trae UN gol-línea (total Más 1.5 @1.42), que va contra ese contexto. Pesan tiros al arco/remates (conteo) y saques de meta; ambos marcan y resultado sin «cumple».

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.15 · visitante 1.25 · total **2.4**. Local: GF 1.3 / GC 1.1, 5G 2E 3P, portería a cero 6/10, sin marcar 1/10, ambos marcan 4/10 (marcadores: 1-0 1-3 2-0 0-0 1-1 1-3 2-0 2-0 1-0 2-4). Visitante: GF 1.4 / GC 1.0, 4G 3E 3P, portería a cero 4/10, sin marcar 2/10, ambos marcan 5/10 (1-1 1-0 0-3 1-1 1-2 1-2 6-1 1-0 0-0 2-0).
- Directos (n 6, perspectiva del local de hoy): 1G 2E 3P, GF 1.0 / GC 1.3, ambos marcan 3/6 (0-0 1-2 3-2 0-1 0-1 2-2).
- Gremio 1.3 a favor / 1.1 en contra (6 porterías a cero de 10, 5G); Palmeiras 1.4 / 1.0 (4 porterías, 4G). Esperado 1.15 + 1.25 = 2.4 (línea principal 2.2). A favor de Más 1.5: ≥2 goles en 7/10 de cada uno; en contra: 3 de 6 directos con ≤1 gol (0-0, 0-1, 0-1) y 6 porterías a cero del Gremio.

**2. Qué se juega y ritmo.** Dato: Copa do Brasil, Final · sin tabla en Sofascore (partido a eliminación: final) · importancia alta, decisivo True, derbi False, nada en juego False. Guion del repo: domina visitante, ritmo cerrado (escrito por `guion_base.py`, automático, no una lectura manual).
- Partido a eliminación (final): el repo dice «los primeros tiempos suelen ser más cerrados; el sí llega tarde» (tipster sin verificar) y la ficha de estrategias recuerda la final Atlético-MG–Boca (una sola muestra, no se dio). Guion automático: domina visitante, ritmo cerrado, pero con goles **Más** 1.5 @1.42 (contradicción interna). Sin dato de formato (prórroga/penales) ni de si la línea Betano es a 90 min.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: sin previa recolectada. Ficha: bajas ninguna anotada, dudas ninguna.
- Sin previa recolectada ni bajas anotadas; once sin publicar. **Sin dato** de bajas ni rotación (en una final suelen jugar los titulares, pero no hay lectura).

**4. Alertas del modelo.** Dato: `alerta` de las 7 patas del pool = ninguna. Modelo (resumen del guion): local 12% · empate 25% · visitante 62%; goles esperados ≈ 2.4. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 13% / 27% / 60%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p .671 vs mercado .669 (misma cuota). Modelo 12/25/62 vs mercado 13/27/60: sin discrepancia (Palmeiras favorito).

**5. Ambos marcan.** Dato: si @2.2 (L 4 de 10 · V 5 de 10 · D 3 de 6) · no @1.62 (L 6 de 10 · V 5 de 10 · D 3 de 6). Mercado sin margen: Sí 42%.
- Sí @2.20: Gremio 4/10, Palmeiras 5/10, directos 3/6; No @1.62 (6/10 y 5/10, directos 3/6). Sin «cumple»; el contexto de final también va contra el Sí.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @7.2 (L 5 de 10 · V 3 de 10 · D 1 de 6) · X @3.55 (L 2 de 10 · V 3 de 10 · D 2 de 6) · 2 @1.6 (L 3 de 10 · V 4 de 10 · D 3 de 6) · 1X @2.4 (L 7 de 10 · V 6 de 10 · D 3 de 6) · X2 @1.12 (L 5 de 10 · V 7 de 10 · D 5 de 6) · 12 @1.28 (L 8 de 10 · V 7 de 10 · D 4 de 6 · CUMPLE).
- Palmeiras 2 @1.60 (L3 V4: no cumple; ficha de 10 no lo respalda); X @3.55 (directos 2/6); 12 @1.28 cumple (L8 V7); X2 @1.12 (L5 V7, no cumple); 1X @2.40 (L7 V6, no cumple). Directos: Palmeiras 3, Gremio 1, 2 empates. En una final, X también significa prórroga/penales (formato no leído).

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.55, 2.42) · 1T 1.5 (3.3, 1.32) · 2T 0.5 (1.31, 3.35) · 2T 1.5 (2.35, 1.57). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (1)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.42 | 2.4 | +0.90 | 7 de 10 | 7 de 10 | 3 de 6 | sí | 0.671 | 0.669 | -4.8% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.42 — veredicto: **media-floja**
- Regularidad: local 7/10, visitante 7/10 (cumple); esperado 2.4 vs línea 1.5 (colchón +0.90, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 7/10 de cada uno; esperado 2.4, colchón +0.9; mercado ≈ 67 %.
- Qué la contradice: cumple justo en ambos; directos solo 3/6; **contexto en contra**: final, partido decisivo (primeros tiempos cerrados), Gremio con 6 porterías a cero de 10; guion automático «cerrado» contradice su propia predicción; p .671, EV −5 %; no consta si el mercado cuenta tiempo reglamentario.
- Predicción comprobable: al menos 2 goles (si el contexto de final pesa, el 0-0 / 1-0 es el riesgo).

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: Palmeiras Menos 2.5 @1.26 (cumple L7 V9, directos 6/6; paga <1.30), total Menos 3.0 @1.34 y 2.75 @1.50 (L7 V6, no cumplen: el lado que respalda el contexto no cumple por poco), total Menos 2.5 @1.65 (L7 V6), total Más 1.75 @1.55 (L3 V4), ambos No @1.62 (L6 V5, no cumple), 12 @1.28 (cumple L8 V7), X2 @1.12.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.15 / 1.25; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (13%), 0-1 (11%), 1-0 (10%), 0-0 (9%); 1/X/2 = 34/28/39% frente a 13/27/60% del mercado.
- 1-1 o 0-1 (esperado 1.15-1.25; Poisson 1-1 13 %; mercado 60 % Palmeiras); en una final el 1-0/0-1 y los 0-0 pesan más. Central: 0-1 o 1-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5. Otras familias: **cae total Más 1.5** (1 gol); Gremio por delante: se mantienen saques de meta local Más 7.5 y fueras totales Menos 3.5; remates totales Más 24.5 y tiros al arco totales Más 6.5 en riesgo.
- **0-1** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5. Otras familias: **cae Más 1.5**; Palmeiras por delante: tiros al arco visitante Menos 6.5 se mantiene si Palmeiras administra; Gremio persigue: remates totales Más 24.5 y tiros al arco totales Más 6.5 se mantienen.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen —. Otras familias: se mantiene Más 1.5; partido que va a la prórroga/penales: remates y tiros al arco totales Más se mantienen; fueras Menos 3.5 se mantiene.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen —. Otras familias: se mantiene Más 1.5; partido abierto: remates y tiros al arco totales Más se mantienen; tiros al arco visitante Menos 6.5 en riesgo.
- **0-0** (ambos No/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5. Otras familias: **cae Más 1.5**; partido muerto: remates totales Más 24.5 y tiros al arco Más 6.5 en riesgo; se mantienen fueras Menos 3.5 y remates totales Menos 30.5.

## Previa de Flashscore
No existe previa de Flashscore para este partido (sin PREVIEW humana). Sin contradicción que evaluar; el contexto leído (final) es lo que más pesa.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Bruno Arleu de Araujo: 7 penales en 20 partidos (0.35; alto): un penal es el camino al Más 1.5 en una final cerrada.

## Regla del equipo débil (0 de 5 en BB)
Gremio es el débil (12 % en el mercado). Ninguna candidata del pool pide su gol o resultado (1X @2.40 y 1 @7.20 no están en rango). Total Más 1.5 no cae en la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 1.5 @1.42** (L 7/10, V 7/10, directos 3/6; media-floja: el contexto de final lo contradice y es la única de goles en el pool). Si se busca el lado «cerrado», las líneas Menos de la ficha no cumplen por 1 de 10.
- Predicción comprobable para el guion: al menos 2 goles en los 90 minutos (central 0-1 / 1-1); el riesgo es el patrón de final cerrada (0-0, 1-0, 0-1), que se comprueba con el marcador de 90 min.

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
