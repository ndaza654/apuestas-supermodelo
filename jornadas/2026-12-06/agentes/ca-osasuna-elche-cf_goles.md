# CA Osasuna - Elche CF · goles y resultado (agente goles-resultado)
España LaLiga · 06-Dec-2026 08:00 Bogotá · pool `bb/cand3_ca-osasuna-elche-cf.json` (precios leídos 2026-12-06T06:14:51.272Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
08:00 Bogotá, LaLiga: 14.º contra 19.º; partido de empates (4 de 5 directos, 1 Sí en ambos marcan 4/5). Pesan goles Más 1.5 (guion y previa alineados), tarjetas Más (3.5) y tiros; resultado: 1X @1.29 con directos 5/5. Es el primer partido del día.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.5 · visitante 1.35 · total **2.85**. Local: GF 1.8 / GC 1.2, 4G 3E 3P, portería a cero 4/10, sin marcar 1/10, ambos marcan 5/10 (marcadores: 3-0 1-1 1-0 1-1 1-2 6-0 0-2 2-0 2-5 1-1). Visitante: GF 1.5 / GC 1.2, 3G 4E 3P, portería a cero 3/10, sin marcar 4/10, ambos marcan 5/10 (3-3 2-3 1-1 0-2 0-1 3-1 3-0 0-0 0-0 3-1).
- Directos (n 5, perspectiva del local de hoy): 1G 4E 0P, GF 1.0 / GC 0.8, ambos marcan 4/5 (0-0 1-1 2-1 1-1 1-1).
- Osasuna 1.8 a favor / 1.2 en contra, Elche 1.5 / 1.2; Osasuna ≥2 goles totales 9/10, Elche 7/10. Esperado 1.5 + 1.35 = 2.85 (tabla: 38 y 41 goles por 14 PJ → 2.7 y 2.9, coherente; línea principal 2.2). A favor de Más 1.5; en contra: Osasuna baja (2.0 en los últimos 3 contra 3.0), Elche con 4 de 10 sin marcar y 2 0-0.

**2. Qué se juega y ritmo.** Dato: LaLiga, Ronda 15 · Elche CF 19.º de 20 (zona baja) · «LaLiga 26/27»: CA Osasuna 14.º (16 pts, 14 PJ, GF 14 GC 24) · Elche CF 19.º (11 pts, 14 PJ, GF 17 GC 24) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo sin dato (escrito por `guion_base.py`, automático, no una lectura manual).
- LaLiga R15, Elche en zona de descenso (19.º, 11 pts). Sin derbi ni decisión. Guion automático: goles Más 1.5 @1.39 y tarjetas Más 3.5 @1.35. Sin dato de ánimo/rotación.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Osasuna: Aitor Fernández y Abel Bretones se perdieron los dos últimos partidos de liga; Elche: Thomas Lemar con molestia muscular. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Osasuna con Aitor Fernández (portero) y Abel Bretones que se perdieron los dos últimos partidos (no consta si vuelven → sin dato); Elche con Lemar con molestia muscular. Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 10 patas del pool = ninguna. Modelo (resumen del guion): local 48% · empate 29% · visitante 23%; goles esperados ≈ 2.9. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 47% / 28% / 25%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p .694 vs mercado .687 (misma cuota 1.39). Modelo 48/29/23 vs mercado 47/28/25: sin discrepancia.

**5. Ambos marcan.** Dato: si @1.9 (L 5 de 10 · V 5 de 10 · D 4 de 5) · no @1.85 (L 5 de 10 · V 5 de 10 · D 1 de 5). Mercado sin margen: Sí 49%.
- Sí @1.90: Osasuna 5/10, Elche 5/10, directos 4/5 (1-1 tres veces y un 2-1); No @1.85 (5/10 y 5/10, directos 1/5). La previa de Flashscore apunta a Sí; ficha sin «cumple», pero los directos y la previa coinciden.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @2.05 (L 4 de 10 · V 3 de 10 · D 1 de 5) · X @3.4 (L 3 de 10 · V 4 de 10 · D 4 de 5) · 2 @3.75 (L 3 de 10 · V 3 de 10 · D 0 de 5) · 1X @1.29 (L 7 de 10 · V 7 de 10 · D 5 de 5 · CUMPLE) · X2 @1.8 (L 6 de 10 · V 7 de 10 · D 4 de 5) · 12 @1.31 (L 7 de 10 · V 6 de 10 · D 1 de 5).
- 1X @1.29 cumple (L7 V7, directos 5/5); 12 @1.31 no cumple (L7 V6, directos 1/5: 4 empates en 5 directos); X @3.40 (directos 4/5; L3 V4); 1 @2.05, 2 @3.75. Osasuna no pierde 7 de 10; Elche no gana 7 de 10. El empate es el resultado de los directos pero no de las series de 10.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.5, 2.57) · 1T 1.5 (3.15, 1.35) · 2T 0.5 (1.29, 3.55) · 2T 1.5 (2.25, 1.62). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (1)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.39 | 2.85 | +1.35 | 9 de 10 | 7 de 10 | 4 de 5 | sí | 0.694 | 0.687 | -3.6% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.39 — veredicto: **sólida**
- Regularidad: local 9/10, visitante 7/10 (cumple); esperado 2.85 vs línea 1.5 (colchón +1.35, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 9/10 (Osasuna) y 7/10 (Elche), directos 4/5; esperado 2.85, colchón +1.35; previa y guion en la misma línea; Elche sube (4.3 goles en los últimos 3).
- Qué la contradice: cumple justo en Elche (7/10, 4 sin marcar); Osasuna baja (2.0 en 3) y los directos incluyen un 0-0; 0-0/1-0/0-1 ≈ 22 % por Poisson y ≈ 31 % por el mercado; EV −3.6 %.
- Predicción comprobable: al menos 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: local Más 0.5 @1.26 (L9 V7 cumple, paga <1.30), total Menos 3.5 @1.27, Menos 3.0 @1.38 (L6 V5, no cumple), Menos 2.75 @1.55 (asiática; no cumple), total Más 1.75 @1.50 y 2.0 @1.62 (L4 V5), Elche Menos 1.5 @1.30 (L7 V5, directos 5/5, no cumple), Elche Más 0.5 @1.50 (L6 V6, no cumple; pata del equipo débil), 1X @1.29 (cumple), 12 @1.31 (no cumple), ambos Sí @1.90.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.5 / 1.35; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (12%), 2-1 (9%), 1-0 (9%), 1-2 (8%); 1/X/2 = 41/25/34% frente a 47/28/25% del mercado.
- 1-1 (Poisson 12 %; 4 de 5 directos empatados); 2-1 Osasuna como segunda opción (esperado 1.5-1.35; mercado 47 % Osasuna). Central: 1-1 o 2-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen —. Otras familias: se mantienen total Más 1.5, 1X y ambos Sí; es el marcador típico de los directos; conteos en su esperado, tarjetas Más 3.5 neutro.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen —. Otras familias: se mantienen Más 1.5, 1X y ambos Sí; partido abierto: tiros al arco total Más 6.5 y remates totales Más 22.5/23.5 se mantienen; tarjetas Menos 6.5 en riesgo leve.
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5. Otras familias: **cae Más 1.5** (1 gol); se mantiene 1X; Elche persigue: córners visitante Más 2.5 se mantiene; local Menos de tiros (al arco Menos 5.5, córners Menos 5.5) se mantienen.
- **0-0** (ambos No/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Total Más 1.5. Otras familias: **cae Más 1.5** y ambos Sí; se mantiene 1X; tiros al arco total Más 6.5 y remates totales Más en riesgo.
- **1-2** (ambos Sí/2/X2/12 son ciertas). Goles del pool: se mantienen Total Más 1.5; caen —. Otras familias: se mantiene Más 1.5 y ambos Sí; **cae 1X**; Osasuna persigue: tiros al arco local Menos 5.5 y córners local Menos 5.5 en riesgo.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Ambos equipos marcan» (4 de los últimos 5 directos en El Sadar). **Coincide** con los directos de la ficha (4/5) y con total Más 1.5; **no tiene respaldo** en las series de 10 (5/10 y 5/10) ni compatibilidad con 0-0/1-0. La previa elige Sí frente a la victoria seca.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Mateo Busquets Ferrer: 6 penales en 20 partidos (0.30; alto en este grupo): empuja Más 1.5 y ambos marcan.

## Regla del equipo débil (0 de 5 en BB)
Elche es el débil: «Elche marca» (@1.50, no cumple) y X2 @1.80 caen en la regla (evitar). La candidata del pool (Más 1.5) y 1X @1.29 no la violan.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 1.5 @1.39** (L 9/10, V 7/10, directos 4/5; sólida: guion, previa y directos alineados). Alternativa de resultado: 1X @1.29 (directos 5/5, cumple 7/10 y 7/10).
- Predicción comprobable para el guion: al menos 2 goles con ambos marcando; central 1-1 / 2-1; Osasuna no pierde.

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
