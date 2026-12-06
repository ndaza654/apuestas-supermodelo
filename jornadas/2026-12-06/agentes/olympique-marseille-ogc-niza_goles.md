# Olympique Marseille - OGC Niza · goles y resultado (agente goles-resultado)
Francia Ligue 1 · 06-Dec-2026 14:45 Bogotá · pool `bb/cand3_olympique-marseille-ogc-niza.json` (precios leídos 2026-12-06T06:14:58.476Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
14:45 Bogotá, Ligue 1: 5.º contra 8.º (21 y 20 pts) con ambos de ataque en forma (OM GF 26 en 12 PJ, Niza 21). Pesan goles Menos del Marsella y ambos marcan (Niza 8/10); el total Menos 3.5 es la línea débil del pool. La previa de Flashscore va por el empate.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.6 · visitante 1.6 · total **3.2**. Local: GF 1.9 / GC 1.1, 7G 0E 3P, portería a cero 4/10, sin marcar 2/10, ambos marcan 4/10 (marcadores: 2-0 1-0 2-3 2-1 1-0 2-0 4-3 0-1 5-2 0-1). Visitante: GF 2.1 / GC 1.3, 6G 1E 3P, portería a cero 1/10, sin marcar 1/10, ambos marcan 8/10 (4-1 2-3 2-0 5-2 2-1 1-2 2-1 2-1 0-1 1-1).
- Directos (n 6, perspectiva del local de hoy): 2G 2E 2P, GF 1.7 / GC 1.2, ambos marcan 3/6 (1-1 5-1 0-2 2-0 2-2 0-1).
- Marsella 1.9 a favor / 1.1 en contra (7 victorias de 10); Niza 2.1 / 1.3 (ambos marcan 8/10, 1 sola portería a cero). Esperado 1.6 + 1.6 = 3.2 (línea principal 3.0). A favor de OM Menos 2.5: OM ≤2 en 8/10 y Niza concede ≤2 en 9/10; en contra de total Menos 3.5: el Marsella tuvo 4-3 y 5-2 y el Niza 5-2 y 4-1 en su serie.

**2. Qué se juega y ritmo.** Dato: Ligue 1, Ronda 13 · «Ligue 1 26/27»: Olympique Marseille 5.º (21 pts, 12 PJ, GF 26 GC 17) · OGC Niza 8.º (20 pts, 12 PJ, GF 21 GC 16) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo abierto (escrito por `guion_base.py`, automático, no una lectura manual).
- Ligue 1 R13, sin derbi ni decisión; ambos arriba de la tabla media. Guion automático: local abierto, con córners Menos 11 y goles Menos 3.75 @1.50 (abierto + Menos es una combinación tensa). Sin dato de ánimo/rotación.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Marseille decide tarde sobre Geoffrey Kondogbia; Nice sin novedades. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Marseille decide tarde sobre Kondogbia (mediocampista defensivo); Niza sin novedades. Once sin publicar: **sin dato** sobre delanteros y porteros.

**4. Alertas del modelo.** Dato: `alerta` de las 12 patas del pool = ninguna. Modelo (resumen del guion): local 49% · empate 24% · visitante 27%; goles esperados ≈ 3.2. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 47% / 25% / 28%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p modelo .587 en Menos 3.5 igual al mercado (.587); .718 en OM Menos 2.5 vs .698. Modelo 49/24/27 vs mercado 47/25/28: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.47 (L 4 de 10 · V 8 de 10 · D 3 de 6) · no @2.55 (L 6 de 10 · V 2 de 10 · D 3 de 6). Mercado sin margen: Sí 63%.
- Sí @1.47: OM 4/10, Niza 8/10, directos 3/6; No @2.55 (6/10 y 2/10). Sin «cumple» (OM 4/10); el Sí paga dentro de 1.30–1.55 pero solo lo respalda el visitante y el mercado (≈63 %).

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @2.02 (L 7 de 10 · V 3 de 10 · D 2 de 6) · X @3.8 (L 0 de 10 · V 1 de 10 · D 2 de 6) · 2 @3.45 (L 3 de 10 · V 6 de 10 · D 2 de 6) · 1X @1.34 (L 7 de 10 · V 4 de 10 · D 4 de 6) · X2 @1.82 (L 3 de 10 · V 7 de 10 · D 4 de 6) · 12 @1.26 (L 10 de 10 · V 9 de 10 · D 4 de 6 · CUMPLE).
- 1 @2.02 (L7 V3 no cumple), 2 @3.45, X @3.80 (L0 V1; directos 2/6), 1X @1.34 (L7 V4), X2 @1.82, 12 @1.26 cumple (L10 V9). OM nunca empató en sus 10 y Niza 1: la regularidad no respalda la previa del empate. Directos: 2 victorias de cada uno y 2 empates.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.31, 3.4) · 1T 1.5 (2.3, 1.6) · 2T 0.5 (1.16, 5.1) · 2T 1.5 (1.72, 2.1). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 3.5 | @1.55 | 3.2 | +0.30 | 7 de 10 | 7 de 10 | 4 de 6 | sí | 0.587 | 0.587 | -9.1% |
| Local Menos 2.5 | @1.3 | 1.6 | +0.90 | 8 de 10 | 9 de 10 | 5 de 6 | sí | 0.718 | 0.698 | -6.7% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Menos 3.5 @1.55 — veredicto: **media-floja**
- Regularidad: local 7/10, visitante 7/10 (cumple); esperado 3.2 vs línea 3.5 (colchón +0.30, informativo).
- Qué la apoya en ESTE partido: ≤3 goles totales en 7/10 de cada uno; directos 4/6; esperado 3.2, colchón +0.3 (el más bajo del pool de este partido).
- Qué la contradice: cumple justo en ambos; p .587 igual al mercado, EV −9 %; la cuota bajó de 1.62 a 1.55; Niza concede en 9 de 10 partidos y marca 2.1; guion abierto; ambos marcan al 63 % en el mercado; directos con 6 y 4 goles.
- Predicción comprobable: 3 goles o menos.

### Local Menos 2.5 @1.3 — veredicto: **sólida (moderada)**
- Regularidad: local 8/10, visitante 9/10 (cumple); esperado 1.6 vs línea 2.5 (colchón +0.90, informativo).
- Qué la apoya en ESTE partido: OM ≤2 goles en 8/10 y Niza concede ≤2 en 9/10; directos 5/6 con ≤2 del OM; esperado local 1.6; Kondogbia en duda.
- Qué la contradice: OM es favorito (47 %) y marca 2.17 por partido en la tabla (26 GF en 12 PJ); en 2 de 10 anotó 4 o 5 (4-3, 5-2); p .718 y EV −7 % a 1.30; guion abierto.
- Predicción comprobable: el Marsella marca como mucho 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Más 2.25 @1.40 y 2.5 @1.55 (L4 V7, no cumplen), total Menos 3.75 @1.50 (asiática; cumple L7 V7 D4/6), Menos 4.5 @1.26 (cumple, paga <1.30), Niza Más 0.5 @1.28 (L6 V9, no cumple), Niza Menos 1.5 @1.60 (L7 V3), ambos Sí @1.47 (no cumple), 1X @1.34 (no cumple), X2 @1.82; X @3.80 con la previa del empate.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.6 / 1.6; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (10%), 1-2 (8%), 2-1 (8%), 2-2 (7%); 1/X/2 = 38/23/38% frente a 47/25/28% del mercado.
- 1-1 / 2-1 (esperado 1.6-1.6; Poisson 1-1 10 %, 1-2, 2-1; mercado con ligera ventaja local 47 %). Central: 1-1 o 2-1 OM.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: se mantienen total Menos 3.5 y OM Menos 2.5; es el escenario de la previa (empate); conteos en su esperado.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: se mantienen Menos 3.5 y OM Menos 2.5; partido de ida y vuelta: remates visitante Más 9.5 se mantiene, córners totales Menos 10.5/11.5 en riesgo leve.
- **1-2** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: Niza lidera: se mantienen Menos 3.5 y OM Menos 2.5; OM persigue: remates local Menos 17.5 y córners local Menos 6.5 en riesgo; tarjetas locales Menos 2.5 en riesgo si se calienta.
- **2-2** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Local Menos 2.5; caen Total Menos 3.5. Otras familias: **cae total Menos 3.5** (4 goles); OM Menos 2.5 se mantiene; tiros al arco totales Menos 11.5 y córners Menos en riesgo serio.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Empate» (dos equipos en forma que podrían anularse). **Contradice a la regularidad** (X: OM 0/10, Niza 1/10; directos 2/6) aunque coincide con los dos 1-1 que cabrían bajo Menos 3.5; el mercado le da ≈ 25 % al X. Sin cuota leída en la previa; no la uso como argumento.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Ruddy Buquet: 3 penales en 20 partidos; sin sesgo.

## Regla del equipo débil (0 de 5 en BB)
Ninguno es claramente débil (OM 47 % / Niza 28 % en el mercado, 5.º y 8.º). Ninguna candidata pide gol o resultado de Niza; «Niza o empate» (X2 @1.82) no está en rango ni cumple.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Marsella Menos 2.5 @1.30** (L 8/10, V 9/10, directos 5/6; sólida moderada, EV −7 % porque el precio ya es bajo). El total Menos 3.5 @1.55 queda como media-floja.
- Predicción comprobable para el guion: el Marsella marca como mucho 2 y el total no pasa de 3 (central 1-1 / 2-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
