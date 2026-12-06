# Atlético Madrid - Real Betis Balompié · goles y resultado (agente goles-resultado)
España LaLiga · 06-Dec-2026 15:00 Bogotá · pool `bb/cand3_atletico-madrid-real-betis-balompie.json` (precios leídos 2026-12-06T06:14:50.499Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
Pesan goles Menos (total y Atlético) y los conteos de tiros del guion «cerrado»; ambos marcan y resultado son secundarios (regularidad baja, sin «cumple»). 15:00 Bogotá, LaLiga, 3.º vs 4.º, sin nada decisivo.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.15 · visitante 1.15 · total **2.3**. Local: GF 1.5 / GC 0.9, 6G 1E 3P, portería a cero 5/10, sin marcar 1/10, ambos marcan 4/10 (marcadores: 1-2 3-2 2-0 3-0 1-2 0-2 2-0 1-0 1-1 1-0). Visitante: GF 1.4 / GC 0.8, 5G 3E 2P, portería a cero 4/10, sin marcar 2/10, ambos marcan 5/10 (3-1 0-1 2-0 1-1 2-2 2-0 1-2 2-1 0-0 1-0).
- Directos (n 6, perspectiva del local de hoy): 4G 0E 2P, GF 2.2 / GC 0.7, ambos marcan 2/6 (0-1 5-0 2-0 4-1 0-1 2-1).
- A favor de Menos: Atlético concede 0.9 (5 porterías a cero de 10) y Betis 0.8 (4 de 10); ambos marcan solo 4/10 y 5/10. En contra: el mercado pide más goles que la ficha (ver 4): la ficha dice 2.3 y la línea principal de Betano es 3.0.

**2. Qué se juega y ritmo.** Dato: LaLiga, Ronda 15 · «LaLiga 26/27»: Atlético Madrid 3.º (34 pts, 15 PJ, GF 30 GC 14) · Real Betis Balompié 4.º (27 pts, 14 PJ, GF 21 GC 17) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo cerrado (escrito por `guion_base.py`, automático, no una lectura manual).
- LaLiga R15 sin nada decisivo (Atlético 34 pts, Betis 27); ritmo «cerrado» según el guion automático. A favor de Menos 3.5 / Atlético Menos 2.5; sin dato de rotación ni ánimo (no se leyó).

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Atlético sin Ademola Lookman ni Alexander Sørloth; Betis sin lesiones nuevas. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Atlético sin Lookman ni Sørloth (dos delanteros) → a favor de «Atlético Menos 2.5» y de goles Menos; Betis sin lesiones nuevas. Once sin publicar: el peso real de la baja se confirma ≈ 1 h antes.

**4. Alertas del modelo.** Dato: `alerta` de las 15 patas del pool = ninguna. Modelo (resumen del guion): local 62% · empate 22% · visitante 17%; goles esperados ≈ 2.3. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 59% / 22% / 19%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta, pero el modelo (p .594 en Menos 3.5) está pegado al mercado (.58) y 20 pts por debajo del Poisson de la ficha (80 %): no uso el modelo como argumento a favor; lo único que sostiene Menos 3.5 es la regularidad.

**5. Ambos marcan.** Dato: si @1.57 (L 4 de 10 · V 5 de 10 · D 2 de 6) · no @2.32 (L 6 de 10 · V 5 de 10 · D 4 de 6). Mercado sin margen: Sí 60%.
- Sí 4/10 y 5/10, directos 2/6; Sí paga 1.57 (≈60 % sin margen). En contra de Sí: regularidad baja. A favor de Sí: solo el precio. No cumple en ninguna selección.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.6 (L 6 de 10 · V 2 de 10 · D 4 de 6) · X @4.35 (L 1 de 10 · V 3 de 10 · D 0 de 6) · 2 @5.1 (L 3 de 10 · V 5 de 10 · D 2 de 6) · 1X @1.19 (L 7 de 10 · V 5 de 10 · D 4 de 6) · X2 @2.37 (L 4 de 10 · V 8 de 10 · D 2 de 6) · 12 @1.21 (L 9 de 10 · V 7 de 10 · D 6 de 6 · CUMPLE).
- 12 @1.21 cumple (L9 V7, directos 6/6: hay poco empate: 1 y 3 de 10) pero paga poco; 1 @1.60 no cumple (Betis perdió solo 2 de 10). El empate es poco frecuente en Atlético (1/10) y normal en Betis (3/10). Modelo 62/22/17 vs mercado 59/22/19: sin discrepancia.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.29, 3.5) · 1T 1.5 (2.25, 1.62) · 2T 0.5 (1.15, 5.2) · 2T 1.5 (1.7, 2.12). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 3.5 | @1.53 | 2.3 | +1.20 | 9 de 10 | 8 de 10 | 4 de 6 | sí | 0.594 | 0.579 | -9.2% |
| Local Menos 2.5 | @1.44 | 1.15 | +1.35 | 8 de 10 | 10 de 10 | 4 de 6 | sí | 0.647 | 0.625 | -6.8% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Menos 3.5 @1.53 — veredicto: **media**
- Regularidad: local 9/10, visitante 8/10 (cumple); esperado 2.3 vs línea 3.5 (colchón +1.20, informativo).
- Qué la apoya en ESTE partido: Atlético ≤3 goles totales en 9/10 y Betis en 8/10; esperado 2.3; sin Lookman/Sørloth; guion cerrado; 4 de 6 directos con ≤3 goles.
- Qué la contradice: el mercado cobra más goles que la ficha: la cuota bajó de 1.65 (21:51) a 1.53, línea principal 3.0 y ambos marcan Sí al 60 %; p modelo .594 (EV −9 %); los directos incluyen 5-0 y 4-1; la previa de Flashscore apuesta «gana Atlético y ambos marcan» (2-1/3-1 sí caben, 3-2 o 4-1 no).
- Predicción comprobable: el partido termina con 3 goles o menos.

### Local Menos 2.5 @1.44 — veredicto: **media**
- Regularidad: local 8/10, visitante 10/10 (cumple); esperado 1.15 vs línea 2.5 (colchón +1.35, informativo).
- Qué la apoya en ESTE partido: Atlético ≤2 goles en 8/10 y Betis concede ≤2 en 10/10 (4 porterías a cero); directos 4/6 con ≤2 del Atlético; sin dos delanteros (Lookman, Sørloth); Atlético marca 1.5 de media.
- Qué la contradice: p .647 con EV −7 %; el Atlético es favorito (59 %) en casa y metió 5 y 4 al Betis en dos directos; esperado 1.15 deja colchón 1.35 pero el 2.5 ya cuesta 1.44.
- Predicción comprobable: el Atlético no marca más de 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: Betis Menos 1.5 @1.39 (L6 V5, no cumple; directos 6/6), total Más 2.25 @1.38 (4/10 y 4/10, no cumple; asiática: gana completo con ≥3 goles), ambos Sí @1.57 (no cumple), 1 @1.60 (no cumple). 1X @1.19 y 12 @1.21 pagan poco.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.15 / 1.15; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (13%), 0-1 (12%), 1-0 (12%), 0-0 (10%); 1/X/2 = 36/28/36% frente a 59/22/19% del mercado.
- 1-1 o 1-0 del Atlético por la ficha (esperado 1.15-1.15); el mercado inclina a Atlético (59 %): 1-0 / 2-1 Atlético. Marcador central que usaría para el combo: 1-0 o 1-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: se mantienen remates/tiros al arco Atlético Menos y córners Atlético Menos (el que gana cede balón); córners/tiros al arco/remates Betis Más sostenidos por la presión del que pierde; en riesgo: remates total Más 26.5/27.5 si el 1-0 llega tarde y el partido se traba.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: todo en su esperado; los conteos totales dependen solo del ritmo; fueras total Más 2.5 neutro.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: partido más abierto: en riesgo córners total Menos 11.5 y tiros al arco total Menos 11.5; remates total Más 26.5 se mantiene; Atlético Menos de remates sigue probable.
- **2-2** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Local Menos 2.5; caen Total Menos 3.5. Otras familias: cae total Menos 3.5 y con él el combo si lo lleva; córners/tiros totales Menos en riesgo serio (ritmo alto).

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. La previa (Atlético gana y ambos marcan) **contradice a la ficha** en ambos marcan (4/10 y 5/10; directos 2/6) y al guion cerrado, y coincide con el mercado (Sí ≈60 %, 1 ≈59 %). Con Menos 3.5 es compatible solo en 2-1 y 3-1; no se contradice con «Atlético Menos 2.5» salvo 3-1.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Penales 3 en 20: sin sesgo relevante a favor de goles por penal.

## Regla del equipo débil (0 de 5 en BB)
Ninguna candidata de goles/resultado pide gol o resultado del equipo débil (Betis no es débil: 4.º, 5 victorias de 10). Ambas son topes (Menos).

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Atlético Menos 2.5 @1.44** (L 8/10, V 10/10, directos 4/6; media: la baja de dos delanteros del Atlético lo respalda más que a Menos 3.5, p .647). Alternativa: total Menos 3.5 @1.53 (9/10 y 8/10, media, EV −9 %).
- Predicción comprobable para el guion: el Atlético no pasa de 2 goles y el total no pasa de 3 (marcador central 1-0 / 1-1 / 2-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
