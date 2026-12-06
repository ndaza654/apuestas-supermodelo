# Getafe CF - Valencia CF · goles y resultado (agente goles-resultado)
España LaLiga · 06-Dec-2026 12:30 Bogotá · pool `bb/cand3_getafe-cf-valencia-cf.json` (precios leídos 2026-12-06T06:14:55.074Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
12:30 Bogotá, LaLiga: 17.º contra 16.º (13 pts cada uno), ambos con pocos goles (GF 8 y 10 en 14 PJ). El mercado (Menos 2.5 @1.45, ambos No @1.65) y la previa (ambos NO) apuntan a pocos goles; el esperado de la ficha (2.75) es más alto que el mercado. Pesan resultado sin empate, Valencia marca y los conteos de tiros.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 0.95 · visitante 1.8 · total **2.75**. Local: GF 0.8 / GC 2.0, 2G 1E 7P, portería a cero 1/10, sin marcar 7/10, ambos marcan 3/10 (marcadores: 0-1 0-0 0-1 0-3 0-2 0-1 3-1 3-2 0-4 2-5). Visitante: GF 1.6 / GC 1.1, 4G 3E 3P, portería a cero 5/10, sin marcar 2/10, ambos marcan 4/10 (2-0 1-1 1-0 6-0 0-3 1-0 1-2 0-0 2-2 2-3).
- Directos (n 6, perspectiva del local de hoy): 1G 1E 4P, GF 0.3 / GC 1.5, ambos marcan 1/6 (0-1 0-3 0-3 1-1 0-1 1-0).
- Getafe hace 0.8 y concede 2.0 (7 de 10 sin marcar, 7 derrotas); Valencia hace 1.6 y concede 1.1 (5 porterías a cero). Esperado 0.95 / 1.80 = 2.75, pero la tabla da 2.1–2.2 goles por partido en la liga y el mercado (Menos 2.5 @1.45, Menos 2.25 @1.57) espera ≈ 2.3–2.5: el esperado de la ficha sobreestima. A favor de Valencia Más 0.5 (Getafe 4 de 6 directos sin marcar; solo 1 de 6 con ambos marcan); en contra: Valencia viene bajando (1.7 en los últimos 3 contra 2.7) y Getafe 0.7 en sus últimos 3.

**2. Qué se juega y ritmo.** Dato: LaLiga, Ronda 15 · «LaLiga 26/27»: Getafe CF 17.º (13 pts, 14 PJ, GF 8 GC 21) · Valencia CF 16.º (13 pts, 14 PJ, GF 10 GC 21) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina parejo, ritmo sin dato (escrito por `guion_base.py`, automático, no una lectura manual).
- LaLiga R15, duelo de zona baja (17.º y 16.º), sin derbi ni decisión. Guion automático: «parejo», sin predicciones. Sin dato de ánimo/rotación.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Getafe sin Dani Carvajal; Valencia: Guido Rodríguez sancionado. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Getafe sin Dani Carvajal; Valencia con Guido Rodríguez sancionado (pivote) → ligero a favor de que cada uno marque menos y de Valencia con menos control. Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 9 patas del pool = ninguna. Modelo (resumen del guion): local 36% · empate 32% · visitante 32%; goles esperados ≈ 2.8. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 35% / 33% / 32%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; modelo en la única pata de goles (.635) pegado al mercado (.620). Modelo 36/32/32 vs mercado 35/33/32: sin discrepancia. El esperado de la ficha (2.75) no coincide con mercado ni modelo: no se usa.

**5. Ambos marcan.** Dato: si @2.15 (L 3 de 10 · V 4 de 10 · D 1 de 6) · no @1.65 (L 7 de 10 · V 6 de 10 · D 5 de 6). Mercado sin margen: Sí 43%.
- Sí @2.15: Getafe 3/10, Valencia 4/10, directos 1/6; No @1.65: Getafe 7/10, Valencia 6/10, directos 5/6 (justo en el límite: no cumple por Valencia 6/10). A favor de No: Getafe sin marcar en 7 de 10 y la previa de Flashscore; en contra: ninguna pata cumple.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @2.7 (L 2 de 10 · V 3 de 10 · D 1 de 6) · X @2.9 (L 1 de 10 · V 3 de 10 · D 1 de 6) · 2 @3.0 (L 7 de 10 · V 4 de 10 · D 4 de 6) · 1X @1.42 (L 3 de 10 · V 6 de 10 · D 2 de 6) · X2 @1.5 (L 8 de 10 · V 7 de 10 · D 5 de 6 · CUMPLE) · 12 @1.38 (L 9 de 10 · V 7 de 10 · D 5 de 6 · CUMPLE).
- Parejo: 1 @2.70, X @2.90, 2 @3.00. 12 @1.38 cumple (L9 V7, directos 5/6) pero el mercado le da ≈ 67 % (X ≈ 33 %); X2 @1.50 cumple (L8 V7, directos 5/6); 1X @1.42 no cumple (Getafe ganó o empató 3 de 10). Getafe empata 1/10 y Valencia 3/10, pero con el perfil de pocos goles el empate (0-0, 1-1) pesa más que su historia.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.67, 2.18) · 1T 1.5 (3.9, 1.24) · 2T 0.5 (1.4, 2.87) · 2T 1.5 (2.77, 1.44). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (1)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Visitante Más 0.5 | @1.5 | 1.8 | +1.30 | 9 de 10 | 8 de 10 | 5 de 6 | sí | 0.635 | 0.620 | -4.7% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Visitante Más 0.5 @1.5 — veredicto: **media**
- Regularidad: local 9/10, visitante 8/10 (cumple); esperado 1.8 vs línea 0.5 (colchón +1.30, informativo).
- Qué la apoya en ESTE partido: Valencia marcó en 8/10 y Getafe concedió ≥1 en 9/10; directos 5/6 con gol de Valencia (Getafe 7 de 10 sin marcar); Getafe sin Carvajal; esperado 1.8, colchón +1.3.
- Qué la contradice: es el pick más caro del pool (1.50) con p .635 (EV −5 %); Valencia viene bajando (1.7 en los últimos 3), 2 de 10 sin marcar y 0-0 en su serie; el mercado ve partido corto (línea ≈2.25); sin Guido Rodríguez; la previa va por ambos NO (compatible solo si Valencia gana 1-0/2-0).
- Predicción comprobable: Valencia marca al menos un gol.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool (ficha 5-dic): 12 @1.38 (cumple L9 V7 D5/6), X2 @1.50 (cumple L8 V7 D5/6), 1X @1.42 (L3 V6 no cumple), ambos No @1.65 (L7 V6 D5/6; justo bajo el mínimo), Getafe Menos 1.5 @1.34 (L7 V6, directos 6/6, no cumple), total Menos 2.75 @1.33 y 2.5 @1.45 (L5 V5, no cumplen), total Más 1.25 @1.42 (L6 V7), Valencia Menos 1.5 @1.29. El mercado apunta a poco gol pero la regularidad de Menos no cumple.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (0.95 / 1.8; no es el modelo del repo, no incorpora la fuerza de cada equipo): 0-1 (12%), 1-1 (11%), 0-2 (10%), 1-2 (10%); 1/X/2 = 20/23/57% frente a 35/33/32% del mercado.
- 0-1 / 1-1 (esperado de la ficha 0.95-1.8 sobreestima; Poisson 0-1 12 %); por tabla y mercado: 1-1, 0-1 o 1-0. Central: 0-1 o 1-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **0-1** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Visit. Más 0.5; caen —. Otras familias: se mantiene Valencia marca y ambos No; Getafe persigue: córners local Más 3.5 y tiros al arco local Más 2.5 se mantienen; tarjetas total Menos 7.5 se mantiene si no se calienta; remates visitante Más 8.5 en riesgo si Valencia se encierra.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Visit. Más 0.5; caen —. Otras familias: se mantiene Valencia marca; cae «12» (empate) y «ambos No»; conteos en su esperado; remates total Más 21.5 y tiros al arco total Más 5.5 se mantienen.
- **0-2** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Visit. Más 0.5; caen —. Otras familias: se mantiene Valencia marca; Getafe persigue sin éxito; fueras local Menos 2.5 en riesgo (el que persigue fuerza fueras); córners local Más 3.5 se mantiene.
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Visit. Más 0.5. Otras familias: **cae Valencia marca** y «Valencia o empate»; Valencia persigue: remates visitante Más 8.5 se mantiene; al_arco local Más 2.5 en riesgo (Getafe se repliega).
- **0-0** (ambos No/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Visit. Más 0.5. Otras familias: **cae Valencia marca**; 12 cae (empate); todos los «Más» de tiros/remates/córners en riesgo; tarjetas Menos 7.5 se mantiene.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Ambos equipos NO marcan» (Valencia sólido de visitante, a Getafe le cuesta marcar). **Coincide** con Getafe sin marcar 7/10 y 4/6 directos; **contradice** a la ficha de 10 en Valencia (ambos No solo 6/10) y al esperado de 2.75. Compatible con Valencia Más 0.5 (1-0/2-0 de Valencia) y con 12 si no hay 0-0.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Manuel Orellana Cid: 6 penales en 20 partidos (0.30; alto en este grupo): un penal desmonta ambos NO.

## Regla del equipo débil (0 de 5 en BB)
Parejo: Valencia es mejor por números y Getafe levemente favorito por mercado/localía; no hay un «débil» claro. «Valencia marca» y «X2/12» no caen limpiamente en la regla, pero cualquier «o empate» es la familia que falló 0 de 5 en BB: tratar con cautela.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Valencia Más 0.5 @1.50** (L 9/10, V 8/10, directos 5/6; media: cumple pero p .635 y Valencia baja). Fuera del pool, 12 @1.38 (cumple, EV ≈ −8 % por empate al 33 % del mercado) como alternativa.
- Predicción comprobable para el guion: Valencia marca (central 0-1 / 1-1) y el partido tiene ≤3 goles.

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
