# Juventus FC - Udinese Calcio · goles y resultado (agente goles-resultado)
Italia Serie A · 06-Dec-2026 12:00 Bogotá · pool `bb/cand3_juventus-fc-udinese-calcio.json` (precios leídos 2026-12-06T06:14:56.977Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
12:00 Bogotá, Serie A: Juventus 8.º contra Udinese 17.º (9 pts, GC 26 en 13 PJ). Pesan goles Más 1.5 y el tope de la Juventus (la previa dice que Udinese marca primero), tarjetas y tiros del pool. El guion automático salió sin predicciones.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 2.05 · visitante 1.05 · total **3.1**. Local: GF 2.0 / GC 1.2, 6G 2E 2P, portería a cero 3/10, sin marcar 2/10, ambos marcan 5/10 (marcadores: 2-1 0-3 4-1 4-0 2-2 2-1 2-0 0-2 2-0 2-2). Visitante: GF 0.9 / GC 2.1, 1G 2E 7P, portería a cero 2/10, sin marcar 4/10, ambos marcan 5/10 (1-0 1-1 1-2 2-5 0-0 0-2 0-3 1-2 0-1 3-5).
- Directos (n 6, perspectiva del local de hoy): 5G 0E 1P, GF 1.7 / GC 0.3, ambos marcan 1/6 (1-0 2-0 3-1 2-0 2-0 0-1).
- Juventus hace 2.0 y concede 1.2 (10/10 con ≥2 goles totales); Udinese hace 0.9 y concede 2.1 (7 derrotas, 4 sin marcar). Esperado 3.1 (Juventus 2.05, Udinese 1.05). A favor de Más 1.5: 10/10 y 7/10; en contra: los directos (n 6) promedian 2.0 goles con 4 porterías a cero de la Juventus y 2 de 6 con ≤1 gol (1-0, 0-1).

**2. Qué se juega y ritmo.** Dato: Serie A, Ronda 14 · «Serie A 26/27»: Juventus FC 8.º (21 pts, 13 PJ, GF 19 GC 15) · Udinese Calcio 17.º (9 pts, 13 PJ, GF 14 GC 26) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo abierto (escrito por `guion_base.py`, automático, no una lectura manual).
- Serie A R14 sin derbi/decisión; Udinese 17.º. Guion automático: local abierto, sin predicciones (ninguna alcanzó cuota ≥1.35). Udinese viene bajando (2.0 en los últimos 3 contra 3.0).

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Juventus sin Randal Kolo Muani (dos fechas de liga por roja ante el Como); Udinese: se anuncia otra baja probable, pero el nombre quedó cortado en la lectura. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Juventus sin Kolo Muani (dos fechas por roja ante el Como) → resta ataque a la Juve (a favor de local Menos 2.5, en contra de goles Más); Udinese: otra baja probable cuyo nombre se cortó en la lectura (sin dato). Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 12 patas del pool = ninguna. Modelo (resumen del guion): local 69% · empate 21% · visitante 10%; goles esperados ≈ 3.1. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 66% / 21% / 13%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p .766 / .666 vs mercado .750 / .650 (ficha). **Las cuotas se movieron:** Más 1.5 de 1.27 a 1.33 y local Menos 2.5 de 1.44 a 1.36 (el mercado ve menos goles que a las 21:51); la p de mercado de la tabla está desfasada. Modelo 69/21/10 vs mercado 66/21/13: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.98 (L 5 de 10 · V 5 de 10 · D 1 de 6) · no @1.78 (L 5 de 10 · V 5 de 10 · D 5 de 6). Mercado sin margen: Sí 47%.
- Sí @1.98: 5/10 y 5/10, directos 1/6; No @1.78: 5/10 y 5/10, directos 5/6. Sin «cumple»; los directos van a No (Juve 4 porterías a cero en 6) pero la regularidad no.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.45 (L 6 de 10 · V 7 de 10 · D 5 de 6) · X @4.45 (L 2 de 10 · V 2 de 10 · D 0 de 6) · 2 @7.3 (L 2 de 10 · V 1 de 10 · D 1 de 6) · 1X @1.12 (L 8 de 10 · V 9 de 10 · D 5 de 6 · CUMPLE) · X2 @2.82 (L 4 de 10 · V 3 de 10 · D 1 de 6) · 12 @1.2 (L 8 de 10 · V 8 de 10 · D 6 de 6 · CUMPLE).
- Juventus 1 @1.45: L6 V7 D5/6 no cumple (Juve ganó y rival perdió 6 de 10); 1X @1.12 y 12 @1.20 cumplen y pagan poco; Udinese gana 1/10, empata 2/10; Juve gana 6/10 y empata 2/10. Directos: Juve 5 victorias en 6. A favor del 1: directos y mercado; en contra: Juve sin Kolo Muani y 2 derrotas en 10.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.39, 2.95) · 1T 1.5 (2.67, 1.45) · 2T 0.5 (1.22, 4.2) · 2T 1.5 (1.95, 1.82). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (2)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.33 | 3.1 | +1.60 | 10 de 10 | 7 de 10 | 4 de 6 | sí | 0.766 | 0.750 | +1.9% |
| Local Menos 2.5 | @1.36 | 2.05 | +0.45 | 8 de 10 | 7 de 10 | 5 de 6 | sí | 0.666 | 0.650 | -9.4% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.33 — veredicto: **sólida**
- Regularidad: local 10/10, visitante 7/10 (cumple); esperado 3.1 vs línea 1.5 (colchón +1.60, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 10/10 (Juve) y 7/10 (Udinese), directos 4/6; esperado 3.1, colchón +1.6; Udinese concede 2.1 (GC 26 en 13 PJ, 2.0 por partido); modelo .766, único EV positivo del bloque (+1.9 % a 1.33).
- Qué la contradice: cumple justo en Udinese (7/10); directos con 2 de 6 en ≤1 gol (1-0, 0-1) y 4 porterías a cero de la Juve; Kolo Muani fuera; Udinese baja (2.0 en 3); la cuota subió de 1.27 a 1.33 (menos goles esperados).
- Predicción comprobable: al menos 2 goles.

### Local Menos 2.5 @1.36 — veredicto: **media**
- Regularidad: local 8/10, visitante 7/10 (cumple); esperado 2.05 vs línea 2.5 (colchón +0.45, informativo).
- Qué la apoya en ESTE partido: Juve ≤2 goles en 8/10 (solo 4-1 y 4-0 pasaron) y Udinese concede ≤2 en 7/10; directos 5/6 con ≤2 de la Juve; sin Kolo Muani.
- Qué la contradice: la Juve es favorita al 66 % y anota 2.0; Udinese concedió ≥3 en 3 de 10 (2-5, 0-3, 3-5); p .666, EV −9 % a 1.36 (el precio bajó de 1.44); colchón solo +0.45.
- Predicción comprobable: la Juventus marca como mucho 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Menos 3.5 @1.40 (L6 V8, no cumple), Menos 3.25 @1.50 y 3.0 @1.60 (L3 V5, directos 5/6), total Más 2.0 @1.40 (L7 V5, no cumple; asiática), Juve Más 1.5 @1.57 (L8 V6), ambos No @1.78 (directos 5/6, no cumple), 1 @1.45 (no cumple). 1X @1.12 y 12 @1.20 (cumplen, pagan poco).

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (2.05 / 1.05; no es el modelo del repo, no incorpora la fuerza de cada equipo): 2-1 (10%), 1-1 (10%), 2-0 (9%), 1-0 (9%); 1/X/2 = 60/21/19% frente a 66/21/13% del mercado.
- 2-0 / 2-1 Juventus (esperado 2.05-1.05; mercado 66 % Juve; Poisson 2-1 10 %). Central: 2-0 o 2-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **2-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5, Local Menos 2.5; caen —. Otras familias: Juve lidera: se mantienen Más 1.5 y Juve Menos 2.5; remates/córners locales Menos y Udinese remates Más (persigue) se mantienen; tarjetas visitante Menos 2.5 en riesgo si pierde y se frustra.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5, Local Menos 2.5; caen —. Otras familias: se mantienen Más 1.5 y Menos 2.5; partido más abierto: fueras local Más 1.5 y fueras visitante Más 0.5 se mantienen; remates total Más 25.5 se mantiene.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5, Local Menos 2.5; caen —. Otras familias: se mantiene Más 1.5; cae «Juve gana»; Juve persigue: remates local Menos 20.5 se mantiene (esperado 13.95); tarjetas locales Más 0.5 se mantiene.
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Local Menos 2.5; caen Total Más 1.5. Otras familias: **cae Más 1.5** (1 gol); Menos 2.5 se mantiene; partido trabado: remates total Más 25.5 y córners en riesgo.
- **3-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen Local Menos 2.5. Otras familias: se mantiene Más 1.5 pero **cae Juve Menos 2.5**; en riesgo remates local Menos 20.5 y córners local Menos 7.5 por volumen.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Udinese marca primero» (descuidos de la Juve y un Udinese en mejora). **Contradice** al contexto del repo (Udinese baja 2.0 vs 3.0 en los últimos 3, concede 2.1, 1 victoria de 10) y a los directos (Juve 5 de 6); no choca con Más 1.5 (el gol del Udinese ayuda). Sin cuota leída; el «primer gol» no tiene regularidad en la ficha.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Rosario Abisso: 6 penales en 20 partidos (0.30; alto): un penal favorece Más 1.5 y no a Juve Menos 2.5.

## Regla del equipo débil (0 de 5 en BB)
Udinese es el débil: ninguna candidata del pool le pide gol ni resultado (Udinese Más 0.5 no está en el pool; el 2/X2 pagan 7.30/2.82). Más 1.5 y Juve Menos 2.5 no caen en la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 1.5 @1.33** (L 10/10, V 7/10, directos 4/6; sólida; EV +1.9 % con p .766).
- Predicción comprobable para el guion: al menos 2 goles y la Juventus gana (central 2-0 / 2-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
