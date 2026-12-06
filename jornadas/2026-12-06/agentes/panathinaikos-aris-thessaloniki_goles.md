# Panathinaikos - Aris Thessaloniki · goles y resultado (agente goles-resultado)
Grecia Super League 1 · 06-Dec-2026 10:30 Bogotá · pool `bb/cand3_panathinaikos-aris-thessaloniki.json` (precios leídos 2026-12-06T06:14:59.147Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
Pesan goles Menos (el mercado ya inclina a pocos goles tras el 3.75 del guion), tarjetas y tiros del local Menos; ambos marcan y resultado secundarios. 10:30 Bogotá, líder (1.º, 33 pts) contra 5.º.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.65 · visitante 1.25 · total **2.9**. Local: GF 2.2 / GC 1.0, 8G 0E 2P, portería a cero 4/10, sin marcar 1/10, ambos marcan 5/10 (marcadores: 0-3 4-0 2-3 2-0 2-1 2-1 2-0 2-1 1-0 5-1). Visitante: GF 1.5 / GC 1.1, 6G 1E 3P, portería a cero 4/10, sin marcar 3/10, ambos marcan 4/10 (2-0 0-2 1-0 3-0 0-3 1-2 3-1 2-1 3-2 0-0).
- Directos (n 6, perspectiva del local de hoy): 3G 2E 1P, GF 1.7 / GC 1.0, ambos marcan 4/6 (2-1 3-1 3-0 1-1 0-2 1-1).
- A favor de Menos 3.5: ambos ≤3 goles totales en 7/10 y 8/10, 5 de 6 directos; Aris viene bajando (1.7 en los últimos 3 contra 2.6). En contra: Panathinaikos hace 2.2 y viene subiendo (4.0 en los últimos 3 contra 3.2); la tabla de liga (28 GF y 5 GC en 12 PJ) dice que el Pao concede mucho menos (0.4) que lo que muestra la ficha de 10 con copas (1.0): refuerza «Aris marca poco» y no contradice Menos.

**2. Qué se juega y ritmo.** Dato: Stoiximan Super League, Ronda 13 · Panathinaikos 1.º de 14 (arriba) · «Super League 26/27»: Panathinaikos 1.º (33 pts, 12 PJ, GF 28 GC 5) · Aris Thessaloniki 5.º (22 pts, 12 PJ, GF 17 GC 19) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo abierto (escrito por `guion_base.py`, automático, no una lectura manual).
- Super League R13, líder en casa; sin derbi ni decisión. Guion automático «local abierto» pero con goles Menos 3.75 (contradicción interna del guion: abierto vs Menos). Sin dato de rotación/ánimo.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: sin previa recolectada. Ficha: bajas ninguna anotada, dudas ninguna.
- Sin bajas anotadas (no hay previa recolectada) y sin onces: sin dato para delanteros/portero.

**4. Alertas del modelo.** Dato: `alerta` de las 14 patas del pool = ninguna. Modelo (resumen del guion): local 73% · empate 18% · visitante 9%; goles esperados ≈ 2.9. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 70% / 18% / 12%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; modelo (p .650 en Menos 3.5) pegado al mercado (.634); no hay discrepancia que reportar. Modelo 73/18/9 vs mercado 70/18/12.

**5. Ambos marcan.** Dato: si @1.95 (L 5 de 10 · V 4 de 10 · D 4 de 6) · no @1.78 (L 5 de 10 · V 6 de 10 · D 2 de 6). Mercado sin margen: Sí 48%.
- Sí 5/10 y 4/10, directos 4/6 (a favor de Sí); No 5/10 y 6/10, directos 2/6. Ninguno cumple; el contexto de Aris (marca 1.5 pero viene bajando) no inclina.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.37 (L 8 de 10 · V 3 de 10 · D 3 de 6) · X @5.2 (L 0 de 10 · V 1 de 10 · D 2 de 6) · 2 @8.0 (L 2 de 10 · V 6 de 10 · D 1 de 6) · 1X @1.1 (L 8 de 10 · V 4 de 10 · D 5 de 6) · X2 @3.25 (L 2 de 10 · V 7 de 10 · D 3 de 6) · 12 @1.16 (L 10 de 10 · V 9 de 10 · D 4 de 6 · CUMPLE).
- 12 @1.16 cumple (Pao no empató ninguno de 10, Aris 1 de 10) pero paga poco; 1 @1.37 L8 V3 (Aris perdió solo 3 de 10) no cumple; empates poco frecuentes (0/10 y 1/10) pero 2/6 en directos. Modelo y mercado coinciden.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.33, 3.25) · 1T 1.5 (2.45, 1.53) · 2T 0.5 (1.19, 4.6) · 2T 1.5 (1.83, 1.95). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Menos 3.5 | @1.4 | 2.9 | +0.60 | 7 de 10 | 8 de 10 | 5 de 6 | sí | 0.650 | 0.634 | -8.9% |
| Local Menos 2.5 | @1.47 | 1.65 | +0.85 | 8 de 10 | 9 de 10 | 4 de 6 | sí | 0.609 | 0.594 | -10.4% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Menos 3.5 @1.4 — veredicto: **media**
- Regularidad: local 7/10, visitante 8/10 (cumple); esperado 2.9 vs línea 3.5 (colchón +0.60, informativo).
- Qué la apoya en ESTE partido: ≤3 goles en 7/10 (Pao) y 8/10 (Aris), directos 5/6; Aris baja en goles; Pao concede 5 en 12 jornadas de liga.
- Qué la contradice: cumple justo en el local (7/10); Pao hace 2.2 y sube (4.0 últimos 3); la cuota bajó de 1.50 a 1.40 (el mercado ya lo ve más probable y paga menos); p .650, EV −9 %; guion «abierto».
- Predicción comprobable: como mucho 3 goles en total.

### Local Menos 2.5 @1.47 — veredicto: **media-floja**
- Regularidad: local 8/10, visitante 9/10 (cumple); esperado 1.65 vs línea 2.5 (colchón +0.85, informativo).
- Qué la apoya en ESTE partido: Pao ≤2 goles en 8/10 y Aris concede ≤2 en 9/10; directos 4/6; Pao viene de 2.2 por partido pero 8 de 10 con ≤2.
- Qué la contradice: es un tope sobre el equipo que más anota en su liga según la tabla leída (28 GF en 12 PJ, 2.3 por partido) y favorito al 70 %; p .609, EV −10 %, la cuota bajó de 1.57 a 1.47; en 2 de 10 anotó ≥3.
- Predicción comprobable: el Panathinaikos marca como mucho 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Menos 3.75 @1.39 (cumple, L7 V8, directos 5/6; asiática: con exactamente 4 goles se pierde media), total Menos 3.25 @1.62 (no cumple), total Más 2.25 @1.50 (L7 V6, no cumple), Pao Más 1.5 @1.44 (L8 V4, no cumple: Aris concede ≥2 solo 4/10), 1 @1.37 (no cumple). 12 @1.16 y 1X @1.10 pagan poco.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.65 / 1.25; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (11%), 2-1 (9%), 1-0 (9%), 2-0 (7%); 1/X/2 = 47/24/29% frente a 70/18/12% del mercado.
- 2-1 / 2-0 local por el mercado (70 %) y esperado 1.65-1.25; Poisson simple da 1-1. Central: 2-1 o 1-0 Pao.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **2-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: Pao domina y cede ritmo: se mantienen tiros/remates Pao Menos solo si no apila volumen (riesgo: remates local Menos 18.5 si domina de punta a punta); Aris Más de remates 8.5 es la que más sufre si se encierra tras 2-0.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: partido con ida y vuelta: sostiene remates visitante Más 8.5 y córners; en riesgo tarjetas total Menos 6.5 y córners total Menos 10.5 por el ritmo.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Local Menos 2.5; caen —. Otras familias: todo normal; Aris con balón sostiene remates visitante Más 8.5; Pao remates Menos 18.5/19.5 holgado.
- **3-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Total Menos 3.5, Local Menos 2.5. Otras familias: rompe total Menos 3.5 y Pao Menos 2.5; partido abierto: córners totales Menos 10.5 y tiros al arco totales Menos 10.5 en riesgo.

## Previa de Flashscore
No hay previa de Flashscore para este partido (sin PREVIEW humana). Sin contradicción que evaluar.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Christos Vergetis: 5 penales en 20 partidos (0.25 por partido): un penal es un gol fácil y empuja el total hacia arriba y contra «Pao Menos 2.5».

## Regla del equipo débil (0 de 5 en BB)
Aris es el débil: ninguna candidata de goles/resultado le pide marcar ni no perder. Ambas son topes (Menos).

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Menos 3.5 @1.40** (L 7/10, V 8/10, directos 5/6; media: cumple pero con el mínimo en el local y p .650). Alternativa: total Menos 3.75 @1.39 fuera del pool.
- Predicción comprobable para el guion: el partido termina con 3 goles o menos y el Pao gana (marcador central 2-1 / 1-0).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
