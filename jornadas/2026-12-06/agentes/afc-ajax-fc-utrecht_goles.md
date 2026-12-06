# AFC Ajax - FC Utrecht · goles y resultado (agente goles-resultado)
Países Bajos Eredivisie · 06-Dec-2026 08:30 Bogotá · pool `bb/cand3_afc-ajax-fc-utrecht.json` (precios leídos 2026-12-06T06:14:49.009Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
08:30 Bogotá, Eredivisie: 3.º contra 14.º en el partido con más goles esperados del bloque (esperado 4.25; línea principal 3.8). Pesan goles Más y ambos marcan (Utrecht 8/10); sin previa de Flashscore. El guion automático solo trae córners Menos.

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 2.7 · visitante 1.55 · total **4.25**. Local: GF 3.1 / GC 0.9, 8G 2E 0P, portería a cero 4/10, sin marcar 0/10, ambos marcan 6/10 (marcadores: 5-2 1-1 4-0 3-0 2-2 6-1 1-0 2-1 2-0 5-2). Visitante: GF 2.2 / GC 2.3, 5G 1E 4P, portería a cero 1/10, sin marcar 1/10, ambos marcan 8/10 (5-2 4-3 2-3 2-3 2-4 1-0 1-1 2-1 3-1 0-5).
- Directos (n 6, perspectiva del local de hoy): 1G 2E 3P, GF 1.0 / GC 1.7, ambos marcan 3/6 (0-0 1-2 1-2 0-4 2-2 2-0).
- Ajax 3.1 a favor / 0.9 en contra (ninguna derrota en 10); Utrecht 2.2 / 2.3 (ambos marcan 8/10, 1 sola portería a cero). Esperado 2.7 + 1.55 = 4.25. A favor de Más 2.5 (7/10 y 8/10 con ≥3 totales; tabla: 36 GF y 40 GC con 14 PJ → 2.6 y 2.9 por partido); en contra: los 6 directos dieron 2.7 goles de media (0-0, 2-0 con ≤2).

**2. Qué se juega y ritmo.** Dato: VriendenLoterij Eredivisie, Ronda 15 · «Eredivisie 26/27»: AFC Ajax 3.º (29 pts, 14 PJ, GF 36 GC 16) · FC Utrecht 14.º (15 pts, 14 PJ, GF 27 GC 40) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo abierto (escrito por `guion_base.py`, automático, no una lectura manual).
- Eredivisie R15 sin nada decisivo; Ajax 3.º con 29 pts, Utrecht 14.º. Guion automático local abierto (el repo sí marca «Más» pero con córners Menos). Sin dato de rotación/ánimo.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: sin previa recolectada. Ficha: bajas ninguna anotada, dudas ninguna.
- Sin previa recolectada, sin bajas anotadas y sin once: **sin dato** de ataque/portería.

**4. Alertas del modelo.** Dato: `alerta` de las 10 patas del pool = ninguna. Modelo (resumen del guion): local 76% · empate 15% · visitante 9%; goles esperados ≈ 4.2. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 72% / 17% / 11%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; p modelo .740 vs mercado .720 (ficha 1.32/3.40, igual que el pool). Modelo 76/15/9 vs mercado 72/17/11: sin discrepancia. El Poisson simple da 80 % para Más 2.5 (ficha); modelo y mercado piden ≈ 72–74 %: no usar el colchón 1.75 como margen real (regla: la ficha se infla en bandas altas).

**5. Ambos marcan.** Dato: si @1.53 (L 6 de 10 · V 8 de 10 · D 3 de 6) · no @2.4 (L 4 de 10 · V 2 de 10 · D 3 de 6). Mercado sin margen: Sí 61%.
- Sí @1.53: Ajax 6/10, Utrecht 8/10, directos 3/6; No @2.40 (4/10 y 2/10). Sin «cumple» (Ajax 6/10): Ajax deja el arco en cero 4 de 10 y gana 8; el Sí está cerca de la línea 1.30–1.55 pero no tiene respaldo en el local.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.32 (L 8 de 10 · V 4 de 10 · D 1 de 6) · X @5.7 (L 2 de 10 · V 1 de 10 · D 2 de 6) · 2 @8.5 (L 0 de 10 · V 5 de 10 · D 3 de 6) · 1X @1.09 (L 10 de 10 · V 5 de 10 · D 3 de 6) · X2 @3.5 (L 2 de 10 · V 6 de 10 · D 5 de 6) · 12 @1.14 (L 8 de 10 · V 9 de 10 · D 4 de 6 · CUMPLE).
- Ajax 1 @1.32 (L8 V4: Utrecht perdió solo 4 de 10) no cumple; 12 @1.14 cumple (L8 V9); 1X @1.09. Directos: Ajax 1 victoria, Utrecht 3, 2 empates: el historial reciente va en contra del 1. Utrecht pierde 4/10 y gana 5.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.2, 4.4) · 1T 1.5 (1.85, 1.93) · 2T 0.5 (1.11, 6.3) · 2T 1.5 (1.52, 2.5). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (1)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 2.5 | @1.32 | 4.25 | +1.75 | 7 de 10 | 8 de 10 | 4 de 6 | sí | 0.740 | 0.720 | -2.3% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Total Más 2.5 @1.32 — veredicto: **sólida**
- Regularidad: local 7/10, visitante 8/10 (cumple); esperado 4.25 vs línea 2.5 (colchón +1.75, informativo).
- Qué la apoya en ESTE partido: ≥3 goles en 7/10 (Ajax) y 8/10 (Utrecht), directos 4/6; esperado 4.25, colchón +1.75; Ajax 36 GF y Utrecht 40 GC (2.9 por partido); últimos 3 de Utrecht a 6.3 goles de media.
- Qué la contradice: los directos promedian 2.7 y 2 de 6 fueron ≤2 (0-0, 2-0); Ajax 4 porterías a cero (partidos 1-0, 4-0, 3-0, 2-0); EV −2 % (sin ventaja); el colchón de bandas altas se infla.
- Predicción comprobable: al menos 3 goles en el partido.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool: total Más 3.0 @1.45 y 3.25 @1.62 (L5 V7, no cumplen), Menos 4.5 @1.47 (L7 V4), Ajax Más 1.5 @1.26 (paga <1.30), Ajax Menos 3.5 @1.39 (L6 V8, no cumple), Utrecht Más 0.5 @1.45 (L6 V9, no cumple; pata del equipo débil), ambos Sí @1.53 (no cumple). 1 @1.32 (no cumple), 12 @1.14.

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (2.7 / 1.55; no es el modelo del repo, no incorpora la fuerza de cada equipo): 2-1 (8%), 3-1 (7%), 2-2 (6%), 1-1 (6%); 1/X/2 = 62/17/21% frente a 72/17/11% del mercado.
- 3-1 / 2-1 Ajax (esperado 2.7-1.55; mercado 72 % Ajax; Poisson 2-1 8 %). Central: 3-1 o 2-1.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 2.5; caen —. Otras familias: se mantiene Más 2.5; Utrecht persigue: remates visitante Más 8.5 y tiros al arco visitante Más 2.5 se mantienen; tarjetas visitante Más 1.5 probable; remates local Menos 22.5 aguanta.
- **3-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Total Más 2.5; caen —. Otras familias: se mantiene Más 2.5; en riesgo remates Ajax Menos 22.5/23.5 si Ajax domina y mete 3 (volumen alto); tarjetas visitante Más 1.5 se mantiene.
- **2-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Total Más 2.5. Otras familias: **cae Más 2.5** (2 goles); se mantienen remates/tiros del Ajax Menos y córners totales Menos 12.5; Utrecht no persigue con éxito: remates visitante Más 8.5 en riesgo.
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Total Más 2.5. Otras familias: cae Más 2.5; partido trabado: córners totales Menos 12.5 y remates totales Menos 33.5/34.5 se mantienen; remates visitante Más 8.5 se mantiene.

## Previa de Flashscore
No existe previa de Flashscore para este partido (sin PREVIEW humana). Sin contradicción que evaluar; el contexto del repo («Utrecht sube a 6.3 goles») y la tabla respaldan los goles.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Dennis Higler: 3 penales en 20 partidos; sin sesgo.

## Regla del equipo débil (0 de 5 en BB)
Utrecht es el menor: «Utrecht marca» (@1.45, Más 0.5) y «Utrecht o empate» (X2 @3.50) caen en la regla y no cumplen: evitar. Más 2.5 total no cae en ella.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Total Más 2.5 @1.32** (L 7/10, V 8/10, directos 4/6; sólida: el partido de más goles esperados del bloque, aunque justa en el local y sin colchón real a 3 goles).
- Predicción comprobable para el guion: 3 goles o más (central 3-1 / 2-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
