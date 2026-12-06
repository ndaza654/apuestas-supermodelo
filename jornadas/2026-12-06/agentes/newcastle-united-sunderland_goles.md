# Newcastle United - Sunderland · goles y resultado (agente goles-resultado)
Inglaterra Premier League · 06-Dec-2026 09:00 Bogotá · pool `bb/cand3_newcastle-united-sunderland.json` (precios leídos 2026-12-06T06:14:57.716Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
Derbi Tyne-Wear a las 09:00 Bogotá: pesan goles Menos 3.5 y el tope de Sunderland, y los conteos de tarjetas del derbi; el 1X2 es el más incierto (X2 de la previa). Resultado y ambos marcan: sin «cumple».

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 1.25 · visitante 1.1 · total **2.35**. Local: GF 1.2 / GC 1.4, 4G 2E 4P, portería a cero 2/10, sin marcar 2/10, ambos marcan 6/10 (marcadores: 2-1 1-0 2-2 1-1 0-1 1-3 2-0 0-1 1-4 2-1). Visitante: GF 0.8 / GC 1.3, 2G 4E 4P, portería a cero 3/10, sin marcar 4/10, ambos marcan 5/10 (1-2 0-2 1-1 0-0 1-0 0-2 1-3 3-2 0-0 1-1).
- Directos (n 3, perspectiva del local de hoy): 1G 0E 2P, GF 1.3 / GC 1.0, ambos marcan 1/3 (1-2 0-1 3-0).
- Equipos de pocos goles: Newcastle hace 1.2 y concede 1.4; Sunderland 0.8 y 1.3 (4 de 10 sin marcar, 4 empates). Esperado 2.35 contra línea principal 2.5. A favor de Menos 3.5 (7/10 y 8/10, 3 de 3 directos) y del tope de Sunderland (≤1 gol en 9/10); en contra de Más 1.5: 3 de cada 10 partidos de cada uno terminaron con ≤1 gol (0-0, 1-0 o 0-1).

**2. Qué se juega y ritmo.** Dato: Premier League, Ronda 14 · Sunderland 19.º de 20 (zona baja) · «Premier League 26/27»: Newcastle United 11.º (19 pts, 13 PJ, GF 18 GC 19) · Sunderland 19.º (9 pts, 13 PJ, GF 9 GC 21) · importancia normal, decisivo False, derbi True, nada en juego False. Guion del repo: domina local, ritmo cerrado (escrito por `guion_base.py`, automático, no una lectura manual).
- Premier R14, derbi (el contexto del repo: «la forma pesa menos y el empate gana peso»); Sunderland 19.º con 9 pts. Guion automático «local cerrado» con goles Menos 3.5 @1.36. A favor de Menos; el derbi baja la brecha de calidad.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Newcastle con dudas por Matias Fernandez-Pardo y Joelinton; Sunderland: lectura de bajas cortada; no se completó. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Newcastle con dudas por Joelinton y Fernández-Pardo (medio y ataque) → a favor de Menos y de Sunderland Menos 1.5; Sunderland: lectura de bajas cortada, **sin dato**. Once sin publicar.

**4. Alertas del modelo.** Dato: `alerta` de las 15 patas del pool = ninguna. Modelo (resumen del guion): local 54% · empate 25% · visitante 20%; goles esperados ≈ 2.4. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 52% / 26% / 22%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; modelo (.751 / .714 / .741) pegado al mercado (.73 / .70 / .72); sin discrepancia. Modelo 54/25/20 vs mercado 52/26/22.

**5. Ambos marcan.** Dato: si @1.78 (L 6 de 10 · V 5 de 10 · D 1 de 3) · no @1.98 (L 4 de 10 · V 5 de 10 · D 2 de 3). Mercado sin margen: Sí 53%.
- Sí 6/10 y 5/10, directos 1/3; No 4/10 y 5/10, directos 2/3. Sin «cumple»: el derbi y la baja producción de Sunderland no inclinan.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.82 (L 4 de 10 · V 4 de 10 · D 1 de 3) · X @3.65 (L 2 de 10 · V 4 de 10 · D 0 de 3) · 2 @4.4 (L 4 de 10 · V 2 de 10 · D 2 de 3) · 1X @1.23 (L 6 de 10 · V 8 de 10 · D 1 de 3) · X2 @2.02 (L 6 de 10 · V 6 de 10 · D 2 de 3) · 12 @1.27 (L 8 de 10 · V 6 de 10 · D 3 de 3).
- 1 @1.82: 4/10 y 4/10; 1X @1.23 L6 V8 no cumple; 12 @1.27 L8 V6 no cumple; directos 2 victorias de Sunderland en 3. Sunderland empata 4/10. Previa X2: coherente con el derbi y los directos, pero X2 paga 2.02 y la regla del equipo débil lo marca.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.42, 2.8) · 1T 1.5 (2.8, 1.42) · 2T 0.5 (1.24, 3.95) · 2T 1.5 (2.05, 1.75). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (3)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 1.5 | @1.3 | 2.35 | +0.85 | 7 de 10 | 7 de 10 | 2 de 3 | sí | 0.751 | 0.732 | -2.4% |
| Total Menos 3.5 | @1.36 | 2.35 | +1.15 | 7 de 10 | 8 de 10 | 3 de 3 | sí | 0.714 | 0.698 | -2.9% |
| Visitante Menos 1.5 | @1.31 | 1.1 | +0.40 | 7 de 10 | 9 de 10 | 2 de 3 | sí | 0.741 | 0.716 | -2.9% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 1.5 @1.3 — veredicto: **media**
- Regularidad: local 7/10, visitante 7/10 (cumple); esperado 2.35 vs línea 1.5 (colchón +0.85, informativo).
- Qué la apoya en ESTE partido: ≥2 goles en 7/10 de ambos, directos 2/3; esperado 2.35, colchón 0.85.
- Qué la contradice: cumple justo (7/10 y 7/10); en un derbi de equipos que empatan 0-0 (Sunderland 2 de 10) el 0-0/1-0/0-1 pesa ≈ 30 %; dudas de Newcastle en el ataque; guion «cerrado»; EV −2 %.
- Predicción comprobable: al menos 2 goles en el partido.

### Total Menos 3.5 @1.36 — veredicto: **sólida**
- Regularidad: local 7/10, visitante 8/10 (cumple); esperado 2.35 vs línea 3.5 (colchón +1.15, informativo).
- Qué la apoya en ESTE partido: ≤3 goles en 7/10 (NEW) y 8/10 (SUN), 3 de 3 directos; esperado 2.35, colchón +1.15; derbi y guion cerrado; Joelinton/Fernández-Pardo en duda.
- Qué la contradice: cumple justo en el local; Newcastle tuvo 3 partidos de 10 con ≥4 goles (2-2, 1-3, 1-4); p .714, EV −3 %.
- Predicción comprobable: como mucho 3 goles.

### Visitante Menos 1.5 @1.31 — veredicto: **sólida**
- Regularidad: local 7/10, visitante 9/10 (cumple); esperado 1.1 vs línea 1.5 (colchón +0.40, informativo).
- Qué la apoya en ESTE partido: Sunderland ≤1 gol en 9/10 (marca 0.8) y Newcastle concede ≤1 en 7/10; 4 partidos sin marcar de 10; derbi cerrado.
- Qué la contradice: cumple justo en el local; Newcastle concede 1.4 (perdió 1-3 y 1-4 en su serie); Sunderland marcó 3 en 1 de 10; en directos anotó en 2 de 3 (no en el que ganó el Newcastle 3-0); p .741.
- Predicción comprobable: Sunderland marca 1 gol o ninguno.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: Newcastle Menos 2.5 @1.27 (L10 V9, cumple pero paga <1.30), total Menos 3.25 @1.44 y 3.0 @1.53 (L5 V7, no cumplen), total Más 1.75 @1.37 y 2.0 @1.47 (L5 V3, no cumplen), Sunderland Más 0.5 @1.50 (L8 V6, no cumple; es la pata del equipo débil), 1X @1.23 y 12 @1.27 (no cumplen). X2 @2.02 es la previa.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (1.25 / 1.1; no es el modelo del repo, no incorpora la fuerza de cada equipo): 1-1 (13%), 1-0 (12%), 0-1 (10%), 0-0 (10%); 1/X/2 = 40/28/32% frente a 52/26/22% del mercado.
- 1-1 o 1-0 (esperado 1.25-1.10; Poisson 1-1 13 %); por mercado 52 % Newcastle. Central: 1-1 / 1-0 Newcastle.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 1.5; caen Total Más 1.5. Otras familias: derbi cerrado: se mantienen córners local Menos 6.5, tiros al arco local Menos 6.5 y remates local Menos 17.5/18.5 (el que gana se repliega); en riesgo remates total Más 24.5/25.5 y córners total Más 7.5 si el partido se traba.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Más 1.5, Total Menos 3.5, Visit. Menos 1.5; caen —. Otras familias: normal: tarjetas local Más 1.5 y fueras total Más 2.5 se mantienen por el derbi; remates total Más 24.5 neutro.
- **0-1** (ambos No/2/X2/12 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 1.5; caen Total Más 1.5. Otras familias: Sunderland por delante: Newcastle persigue y rompe «local Menos» (remates/tiros al arco/córners del local) y sube total Más de remates; tarjetas visitante Menos 3.5 se mantiene.
- **0-0** (ambos No/X/1X/X2 son ciertas). Goles del pool: se mantienen Total Menos 3.5, Visit. Menos 1.5; caen Total Más 1.5. Otras familias: cae total Más 1.5; se mantienen Menos 3.5 y Sunderland Menos 1.5; córners total Más 7.5 y remates Más en riesgo (partido muerto).

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: X2 (empate o Sunderland), porque el historial del Sunderland en este duelo pesa más que su racha. La ficha la respalda a medias: directos 2 de 3 para Sunderland y derbi, pero X2 aquí es una pata del equipo débil y no cumple (L6 V6).

## Árbitro y penales (ValueStats, últimos 20 partidos)
Paul Tierney: 1 penal en 20 partidos; sin sesgo de penales.

## Regla del equipo débil (0 de 5 en BB)
Sunderland es el débil. «Sunderland marca» (@1.50) y X2 son exactamente la familia que falló 0 de 5 y aquí no cumplen (L8 V6; L6 V6): **evitar**. Las candidatas del pool (Más 1.5, Menos 3.5, Sunderland Menos 1.5) son topes, no caen en la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Menos 3.5 @1.36** (L 7/10, V 8/10, directos 3/3; sólida: derbi cerrado, bajas de ataque del Newcastle). Casi equivalente: Sunderland Menos 1.5 @1.31 (L7 V9).
- Predicción comprobable para el guion: 3 goles o menos en total; Sunderland marca como mucho 1 (central 1-1 / 1-0).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
