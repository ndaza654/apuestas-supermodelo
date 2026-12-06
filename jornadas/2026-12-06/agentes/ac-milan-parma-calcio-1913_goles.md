# AC Milan - Parma Calcio 1913 · goles y resultado (agente goles-resultado)
Italia Serie A · 06-Dec-2026 14:45 Bogotá · pool `bb/cand3_ac-milan-parma-calcio-1913.json` (precios leídos 2026-12-06T06:14:48.695Z UTC = 5-dic/6-dic madrugada Bogotá) · ficha con cuotas del 5-dic 21:51 Bogotá (una sola lectura de Betano; el pool trae un catálogo BB más reciente: las cuotas pueden diferir entre ficha y pool).

## Enfoque de mercados
14:45 Bogotá, Serie A: 4.º en casa contra 19.º (8 pts, GC 25 en 13 PJ). Pesan goles Más (Milan marca 2+, el guion pide Más 2.25), resultado local y los tiros del Milan; el pool solo trae UNA línea de goles. Ambos marcan sin «cumple».

## Lectura de goles-resultado
**1. Esperado de goles por equipo** (a favor propio + concedido por el rival)/2, últimos 10 de cada uno (cualquier sede) + directos.
- Dato: esperado local 2.15 · visitante 1.25 · total **3.4**. Local: GF 2.2 / GC 1.6, 7G 0E 3P, portería a cero 2/10, sin marcar 2/10, ambos marcan 6/10 (marcadores: 1-0 4-2 5-1 2-1 0-2 3-1 2-4 2-0 0-3 3-2). Visitante: GF 0.9 / GC 2.1, 2G 1E 7P, portería a cero 2/10, sin marcar 4/10, ambos marcan 5/10 (0-3 1-5 1-2 3-0 0-0 1-2 0-3 0-3 2-1 1-2).
- Directos (n 4, perspectiva del local de hoy): 1G 1E 2P, GF 1.5 / GC 1.8, ambos marcan 3/4 (0-1 2-2 3-2 1-2).
- Milan 2.2 a favor y 7 victorias de 10 (2 sin marcar); Parma 0.9 a favor y 2.1 en contra (7 derrotas de 10, 4 sin marcar, 2 porterías a cero). Esperado 3.4 (Milan 2.15, Parma 1.25). A favor de Milan Más 1.5 y de total Más 2.25/2.5 (9/10 de Parma ≥3 goles totales); en contra: el esperado local depende de que Parma conceda 2.1, y Milan tuvo 0-2 y 0-3 en su serie.

**2. Qué se juega y ritmo.** Dato: Serie A, Ronda 14 · Parma Calcio 1913 19.º de 20 (zona baja) · «Serie A 26/27»: AC Milan 4.º (30 pts, 13 PJ, GF 29 GC 14) · Parma Calcio 1913 19.º (8 pts, 13 PJ, GF 10 GC 25) · importancia normal, decisivo False, derbi False, nada en juego False. Guion del repo: domina local, ritmo abierto (escrito por `guion_base.py`, automático, no una lectura manual).
- Serie A R14, Parma en zona de descenso (19.º, 10 GF y 25 GC en 13 PJ) y Milan 4.º; sin derbi ni decisión. Guion automático: domina local, ritmo abierto, goles Más 2.25 @1.42. A favor de goles del local y Milan 1.

**3. Bajas y once.** Dato: onces **sin publicar** (contexto: «Sin alineación publicada»; los onces oficiales salen ≈ 1 h antes). Bajas de la previa de Flashscore: Milan sin bajas nuevas; Parma probablemente sin Sascha Britschgi. Ficha: bajas ninguna anotada, dudas ninguna.
- Previa: Milan sin bajas nuevas; Parma probablemente sin Britschgi. Once sin publicar. Sin dato de rotación.

**4. Alertas del modelo.** Dato: `alerta` de las 10 patas del pool = ninguna. Modelo (resumen del guion): local 81% · empate 14% · visitante 6%; goles esperados ≈ 3.4. Mercado 1X2 sin margen (ficha, cuotas 5-dic 21:51): 76% / 16% / 8%. Los informes `informes/<partido>_resultado.json` (p_resultado, lambdas_mercado, historial_vs_mercado) **no se abrieron** por instrucción del encargo: la comparación solo cubre las p de las patas del pool y el 1X2 del guion. Sin alerta; la única p de goles del pool (.739) está cerca del mercado (.700; EV −0.2 %). Modelo 81/14/6 vs mercado 76/16/8: el modelo da 5 pts más al local; dentro del margen, sin alerta.

**5. Ambos marcan.** Dato: si @2.12 (L 6 de 10 · V 5 de 10 · D 3 de 4) · no @1.67 (L 4 de 10 · V 5 de 10 · D 1 de 4). Mercado sin margen: Sí 44%.
- Sí @2.12: Milan 6/10, Parma 5/10, directos 3/4; No @1.67 (L4 V5, D1/4). A favor de Sí: directos; en contra: Parma sin marcar en 4/10 y mercado que descuenta victoria cómoda. No cumple.

**6. Resultado / doble oportunidad.** Dato (cuota, «X de 10» local / visitante, directos): 1 @1.25 (L 7 de 10 · V 7 de 10 · D 1 de 4 · CUMPLE) · X @6.1 (L 0 de 10 · V 1 de 10 · D 1 de 4) · 2 @11.75 (L 3 de 10 · V 2 de 10 · D 2 de 4) · 1X @1.06 (L 7 de 10 · V 8 de 10 · D 2 de 4 · CUMPLE) · X2 @4.2 (L 3 de 10 · V 3 de 10 · D 3 de 4) · 12 @1.12 (L 10 de 10 · V 9 de 10 · D 3 de 4 · CUMPLE).
- 1 @1.25 cumple (L7 V7; 1.25 por debajo del rango), 1X @1.06, 12 @1.12 (L10 V9; Milan casi nunca empata: 0/10); Parma gana 2/10 y empata 1/10. Directos: Milan 1 victoria, Parma 2, 1 empate en 4 → en contra del 1 y del margen cómodo.

**7. Descanso/final y 1T/2T.** Solo mercado y modelo, **sin regularidad** (la ficha no tiene goles por tiempo). Cuotas (Más/Menos): 1T 0.5 (1.3, 3.4) · 1T 1.5 (2.32, 1.6) · 2T 0.5 (1.17, 4.9) · 2T 1.5 (1.75, 2.05). Descanso/final: **no leído** (no se abrió `betano/`; la ficha y el pool no lo traen). 

**8. Hándicap y líneas asiáticas.** Hándicap de Betano: **no leído** en los archivos permitidos. Líneas asiáticas (.25/.75) en el pool de goles: ninguna (el pool de cand3 no trae .25/.75; las que existen en la ficha se listan abajo y solo cuentan la victoria completa).

## Líneas de goles del pool cand3 (1)
| Línea (pool) | Cuota pool | Esperado | Colchón | L (local) | V (visit.) | Directos | Cumple | p modelo | p mercado s/margen* | EV (p·cuota−1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Local Más 1.5 | @1.35 | 2.15 | +0.65 | 7 de 10 | 7 de 10 | 2 de 4 | sí | 0.739 | 0.700 | -0.2% |

\* p mercado s/margen = quitando el margen entre Más y Menos de la **ficha** (cuotas 5-dic 21:51); si la cuota del pool es distinta, el mercado se movió y esa columna está desfasada. L/V: veces que en los últimos 10 el local / el visitante cumplieron la línea en su rol (p. ej. «local Más 1.5»: L = el local marcó ≥2, V = el visitante concedió ≥2). EV solo informa, no decide. Colchón informativo.

### Local Más 1.5 @1.35 — veredicto: **sólida (moderada)**
- Regularidad: local 7/10, visitante 7/10 (cumple); esperado 2.15 vs línea 1.5 (colchón +0.65, informativo).
- Qué la apoya en ESTE partido: Milan marcó ≥2 en 7/10 y Parma concedió ≥2 en 7/10; Milan es el equipo que más minutos ha pasado ganando en la Serie A (previa); Parma 19.º con GC 25 y subiendo (4.0 últimos 3); esperado local 2.15, colchón +0.65; modelo .739 vs mercado .700.
- Qué la contradice: cumple justo en ambos (7/10); 2 de 4 directos con ≥2 del Milan (Parma ganó 2 de los 4); Milan sin marcar 2/10 y 3 derrotas; EV −0.2 % (precio justo).
- Predicción comprobable: Milan marca al menos 2 goles.

## Otras selecciones de goles/resultado de la ficha cerca del rango 1,30–1,55 (fuera del pool)
Fuera del pool (no aparecen en cand3; el pool no trae líneas asiáticas, supuesto no verificado): total Más 2.25 @1.42 (cumple: L7 V9 D3/4; asiática: gana completo con ≥3, media pérdida con 2) —es la predicción del guion—, total Más 2.5 @1.57 (cumple, sobre el rango), Milan Menos 3.5 @1.29 (cumple L8 V9 D4/4, paga <1.30), total Menos 3.75 @1.47 (L5 V9, no cumple), ambos No @1.67 (no cumple).

## Marcador esperado
- Poisson simple sobre el esperado de la ficha (2.15 / 1.25; no es el modelo del repo, no incorpora la fuerza de cada equipo): 2-1 (10%), 1-1 (9%), 2-0 (8%), 1-0 (7%); 1/X/2 = 58/20/22% frente a 76/16/8% del mercado.
- 2-1 / 2-0 Milan (esperado 2.15-1.25; Poisson 2-1 10 %; mercado 76 % Milan). Central: 2-0 o 2-1 Milan.

## Escenarios de marcador: qué patas se mantienen y cuáles caen
Goles/resultado = cálculo exacto con el marcador; el resto de familias es **heurística de guion** (equipo que va por delante cede remates y córners, el que persigue los sube; sin medir en el repo).
- **2-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen Local Más 1.5; caen —. Otras familias: Milan lidera y administra: se mantienen remates/tiros al arco Milan Menos y fueras total Menos 5.5; tiros al arco total Más 7.5 se mantiene si Parma persigue; tarjetas local Más 0.5 neutra.
- **2-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Local Más 1.5; caen —. Otras familias: partido más abierto: tiros al arco total Más 7.5 y visitante Más 1.5 se mantienen; en riesgo tiros al arco Milan Menos 7.5 (2 goles + ida y vuelta suelen pedir 6-8).
- **3-1** (ambos Sí/1/1X/12 son ciertas). Goles del pool: se mantienen Local Más 1.5; caen —. Otras familias: en riesgo serio: tiros al arco Milan Menos 7.5/8.5 y remates Milan Menos 21.5 por el volumen necesario para 3 goles; se mantienen visitante Más (Parma persigue).
- **1-0** (ambos No/1/1X/12 son ciertas). Goles del pool: se mantienen —; caen Local Más 1.5. Otras familias: cae Milan Más 1.5 (1 gol); se mantiene todo el tinglado «Menos» del Milan; en riesgo tiros al arco total Más 7.5 (partido trabado).
- **1-1** (ambos Sí/X/1X/X2 son ciertas). Goles del pool: se mantienen —; caen Local Más 1.5. Otras familias: cae Milan Más 1.5; Parma gana ritmo (visitante Más de remates y tiros al arco se mantienen); Milan remates Menos 21.5 sufre si va por el gol.

## Previa de Flashscore
Previa humana leída 2026-12-05 23:20 (Bogotá); cuota de la previa no leída. Previa: «Milan marca primero y gana» (previa humana). **Coincide** con la ficha y el mercado (Milan 1 @1.25 cumple 7/10 y 7/10; Milan minutos en ventaja 664); **contradice** solo a los directos (Parma ganó 2 de 4) y es compatible con Milan Más 1.5 y con total Más 2.25.

## Árbitro y penales (ValueStats, últimos 20 partidos)
Daniele Chiffi: 6 penales en 20 partidos (0.30 por partido, entre los más altos de este grupo de 14: rango 1–10): un penal puede dar el segundo gol del Milan o el de Parma.

## Regla del equipo débil (0 de 5 en BB)
Parma es el débil. Ninguna candidata del pool le pide gol ni resultado; Parma Más 0.5 @1.98 y «Parma o empate» (X2 @4.20) no cumplen ni están en rango. Milan Más 1.5 es del favorito: no cae en la regla.

## Veredicto y predicción para el `guion`
- Mejor pata de goles: **Milan Más 1.5 @1.35** (L 7/10, V 7/10, directos 2/4; sólida moderada; EV ≈ 0). Si el combo admite asiática, total Más 2.25 @1.42 (cumple) está fuera del pool.
- Predicción comprobable para el guion: Milan marca 2 o más y gana (central 2-0 / 2-1).

## Límites
- Una sola lectura de Betano (5-dic 21:51; pool/catálogo BB ≈ 6-dic 01:14 Bogotá); sin onces oficiales; el guion del repo es automático (`guion_base.py`); criterios de tipsters y previas sin resultados verificados; muestra de 10 partidos (directos máx. 6), el 7 de 10 es el mínimo exacto en muchas patas; esperado de la ficha = promedio simple (ignora fuerza del rival y localía); sin goles por tiempo; descanso/final y hándicap no leídos; informes del modelo no abiertos (por instrucción).
