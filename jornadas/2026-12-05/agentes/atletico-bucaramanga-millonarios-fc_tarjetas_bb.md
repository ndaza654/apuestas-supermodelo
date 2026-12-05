# Tarjetas para el BB Boost — Atlético Bucaramanga (L) – Millonarios (V) · 5-dic-2026 19:00 Bogotá

Elaborado ~17:30 Bogotá. Cuotas: catálogo Bet Builder de Betano leído 17:05 (`bb/contexto_bb_1710.md`). Series de tarjetas: Sofascore (forma de los últimos 10 de cada equipo + 5 directos, leída la noche del 4-dic; estadística «y» = amarillas). Modelo: `informes/atletico-bucaramanga-millonarios-fc_resultado.json` (p con cuotas del 4-dic; las del BB de hoy 17:05 coinciden salvo el hándicap).
No se excluye ninguna línea de Betano por su colchón; todas las que ofrece el BB están en la tabla.

## Límites que se declaran (léelos primero)
1. **Betano cuenta puntos (amarilla 1, roja 2; doble amarilla = roja). Las series solo traen amarillas** (Sofascore «Yellow cards»). Rojas por equipo: sin dato. Corrección estimada con el árbitro: Márquez Ortega tiene 7 rojas + 5 dobles amarillas en 24 partidos de Primera A (0,29 rojas directas por partido → ≈ +0,6 puntos por partido; las dobles ya suman 2 amarillas en la serie, si Betano las cuenta 1+2 serían hasta +0,2 más). Efecto: las líneas **Más** quedan algo mejor que la serie, las **Menos** algo peor. Marcado «≈» abajo = estimación mía (conteo observado ± partidos de borde × 25 % de roja directa), no medición.
2. **Sin estadística de 1T en la ficha.** Para la línea 1T recompuse la serie desde `sofascore/…stats_1t.y` (n = 10 cada equipo, 5 directos): dato informativo, no pasa por el «cumple» de la ficha.
3. **Árbitro:** el nombre (Márquez Ortega) y su historial salen de Sofascore (ValueStats no cubre ligas colombianas): 24 partidos de Apertura, no de este torneo; confianza media-baja. En la mañana el árbitro figuraba «sin anunciar» en Flashscore; los **onces son probables** (oficiales ≈ 18:00).
4. Muestras de 4–6 partidos al separar por sede: pistas, no medidas. La dependencia entre equipos no está modelada en la ficha («ambos con N», «más tarjetas», hándicap).
5. Criterios de tipsters y medios sin resultados verificados; el modelo de tarjetas ≈ precio (Brier 0,1821 / 0,1820).

## 1. Lectura de tarjetas (punto por punto, ficha `estrategias/tarjetas_faltas.md`)
| # | Punto | Dato leído | Lectura | Origen |
|---|---|---|---|---|
| 1 | Árbitro primero | Márquez Ortega: 161 amarillas en 24 partidos = **6,7/partido**; 12 expulsiones (7 rojas + 5 dobles) = 0,5/partido; 7 penales. Los dos equipos promedian 6,7 (Buc) y 7,8 (Mill) en amarillas por partido propio | **A favor de Más** moderado: 6,7 + ≈0,6 por rojas ≈ 7,3 puntos > línea 6,5; pero su promedio es igual al de los equipos, no los sube. Confianza baja (24 partidos, otra competencia) | Dato Sofascore; regla «árbitro primero» = tipster |
| 2 | Qué se juegan | Cuadrangular B, fecha 5 de 6, solo el líder pasa: Mill 1.º 8 pts (mejor defensa, GC 1), Buc 2.º 5 pts. Buc está 3 puntos detrás: necesita ganar para igualar a Mill en 8 antes de la última fecha; a Mill un empate le sirve más | **A favor de Más** (decisivo: más protestas y faltas tácticas; Buc empuja, Mill gestiona/pierde tiempo). Nota: `derbi=false` es correcto (no es clásico) | Dato (notas/contexto); efecto = tipster sin verificar |
| 3 | Estilo | Buc 4-3-3, Mill 4-4-2 (probables). Posesión 51,5 % vs 50,9 % (parejo). Faltas a favor: Buc 10,9, Mill 13,7. Mill, sin 3 titulares (Contreras, Llinás, Ureña; duda Estupiñán). **Quién es «medio de choque» o lateral que corre detrás: sin dato** (no hay historial de jugadores ese día: pedido del 4-dic 20:29) | **Sin dato** de jugadores. Mill comete más faltas que Buc (a favor de que Mill reciba más) pero Buc es el que recibe más amarillas en casa (3,4) | Dato de equipo; jugadores: sin dato |
| 4 | Marcador | Modelo: 35/30/34 %, goles esperados 2,3–2,5, guion «parejo, cerrado» | Partido cerrado y tardío trae más tarjetas (tipster): **a favor de Más y de 2T** (modelo: 2T 4,61 vs 1T 2,25). Una goleada rompería esto | Tipster sin verificar + modelo |
| 5 | Faltas esperadas | 25,65 (local 12,75, visitante 12,9) | **Neutral** (≥ 26 sube, ≤ 21 baja): pegado al umbral alto | Dato ficha; umbral = tipster |
| 6 | Directos | 5 con estadística (el 6.º, Copa 2024, sin estadística): totales 5, 3, 7, 3, 11 (media 5,8); Buc [3,0,3,1,6], Mill [2,3,4,2,5]. El último (24-nov, Mill 4-1) tuvo solo 5 amarillas | **En contra de Más 6,5** (2 de 5) y a favor de Menos; no son del mismo torneo en 3 de 5 | Dato Sofascore, n = 5 |
| 7 | Regularidad | Ver tabla: ninguna línea de tarjetas del BB cumple 7+7 salvo «ambos 2+ Sí» (1,36). Total 6,5: 4/4 de 10 Más, 6/6 Menos | **Sin ventaja de regularidad**: la media 7,25 está inflada por un partido de 20 (Mill, 27-nov) y otro de 12; **mediana de ambos = 6** | Dato + regla del repo (7 de 10) |
| 8 | Nivel europeo (×1,04) | No aplica (Colombia) | Sin dato | tipster |
| + | Tendencia por sede (n 4–5) | Buc en casa: propias 3,4, concede 4,2 (total 7,6). Mill de visita: propias 3,5, concede 3,0 (total 6,5). Sede-ajustado: Buc 3,2, Mill 3,85, total ≈ 7,05 | Igual que la media mixta (7,25): no cambia el lado | Dato, n pequeño |

## 2. Tabla de líneas de tarjetas del BB (cuotas 17:05)
L/V = veces de los últimos 10 de cada equipo (cualquier sede; amarillas); D = directos (n = 5). «Cumple» = L ≥ 7 y V ≥ 7. «≈pts» = estimación con rojas. Esperado = (a favor propio + concede rival)/2 por equipo (ficha: Buc 3,4, Mill 3,85, total 7,25; modelo con contexto: 3,38 / 3,48 / 6,86). Colchón en amarillas; en puntos suma ≈ +0,6 al esperado total.
EV = p·cuota − 1 con la p del modelo (informativo).

| Línea | Cuota | Esperado | Colchón (amar.) | L | V | D | Cumple | p modelo / EV |
|---|---|---|---|---|---|---|---|---|
| **Total Más 6,5** | 2,05 | 7,25 (≈7,9 pts) | +0,75 (≈+1,3) | 4 de 10 (≈5) | 4 de 10 (≈5) | 2 de 5 | No | 50,5 % / +3,5 % |
| **Total Menos 6,5** | 1,72 | 7,25 | −0,75 | 6 de 10 (≈5) | 6 de 10 (≈5) | 3 de 5 | No | 49,5 % / −14,8 % |
| **Buc Más 2,5** | 1,57 | 3,4 | +0,9 | 7 de 10 | 6 de 10 | 3 de 5 | No (por 1) | 64,8 % / +1,8 % |
| Buc Menos 2,5 | 2,30 | 3,4 | −0,9 | 3 de 10 | 4 de 10 | 2 de 5 | No | 35,2 % / −19,1 % |
| **Mill Más 3,5** | 2,20 | 3,85 | +0,35 | 5 de 10 | 7 de 10 | 2 de 5 | No | 45,1 % / −0,9 % |
| Mill Menos 3,5 | 1,62 | 3,85 | −0,35 | 5 de 10 | 3 de 10 | 3 de 5 | No | 55,0 % / −11,0 % |
| **1T Más 2,5** | 2,27 | 2,45 (modelo 2,25) | ≈ −0,05 | 5 de 10 | 5 de 10 | 1 de 5 | No | 41,0 % / −6,9 % |
| **1T Menos 2,5** | 1,60 | 2,45 | ≈ +0,05 | 5 de 10 | 5 de 10 | 4 de 5 | No | 59,0 % / −5,6 % |
| Ambos reciben tarjeta Sí | 1,07 | — | — | 10 de 10 | 10 de 10 | 4 de 5 | Sí | 94,2 % / +0,8 % — **<1,50: no entra al BB** |
| Ambos reciben 2+ Sí | 1,36 | — | — | 7 de 10 | 8 de 10 | 3 de 5 | **Sí** | 75,6 % / +2,9 % — **<1,50: apoyo** |
| Ambos reciben 2+ No | 2,95 | — | — | 3 de 10 | 2 de 10 | 2 de 5 | No | 24,4 % / −28,1 % |
| Más tarjetas: Buc | 2,55 | 3,4 vs 3,85 | — | 2 de 10* | 4 de 10* | 2 de 5 | No | 36,9 % / −5,9 % |
| Más tarjetas: Mill | 2,10 | | | 4 de 10* | 5 de 10* | 3 de 5 | No | 42,7 % / −10,4 % |
| Más tarjetas: empate | 4,65 | | | 4 de 10* | 1 de 10* | 0 de 5 | No | 20,4 % / −5,0 % |
| Hándicap tarjetas Buc +0,5 (Buc ≥ Mill) | 1,67 | | | 6 de 10* | 5 de 10* | 2 de 5 | No | 57,3 % / −4,3 % |
| Hándicap tarjetas Mill −0,5 (Mill > Buc) | 2,10 | | | 4 de 10* | 5 de 10* | 3 de 5 | No | 42,7 % / −10,4 % |
| Rojas Más 0,5 | 2,47 | sin serie por equipo | — | sin dato | sin dato | sin dato | n/d | ≈ 39 % (Márquez 0,5 exp/partido, Poisson) / ≈ −3 % |
| Rojas Menos 0,5 | 1,50 | | | sin dato | sin dato | sin dato | n/d | ≈ 61 % / ≈ −9 % |

*L = en los 10 de Buc, V = en los 10 de Mill, orientado a la selección (p. ej. «Más tarjetas Buc»: L = Buc recibió más que su rival, V = el rival de Mill recibió más que Mill). Dependencia entre equipos no modelada.
Cuotas Más y Menos son de la misma línea única: el BB no ofrece 5,5 ni 7,5 de tarjetas totales, ni otra línea por equipo.

## 3. Las 3 mejores patas de tarjetas (cuota ≥ 1,50)
Orden por probabilidad respaldada (regularidad, contexto, modelo). **Ninguna cumple 7+7**: la mejor es Buc Más 2,5 (7 y 6).
1. **Buc Más 2,5 @1,57** — p modelo 64,8 %; 7/10 y 6/10; directos 3/5; Buc es el que empuja (necesita ganar) y en casa promedia 3,4 amarillas y concede 4,2. En puntos sube (rojas solo ayudan al Más): ≈ 7,5 y 6,6. *Línea una unidad más segura:* Buc Más 1,5 — **no está en el BB** (una sola línea por equipo); en datos sería 7/10 y 9/10 (cumpliría), cuota inexistente.
2. **Total Más 6,5 @2,05** — p modelo 50,5 %, p mía en puntos ≈ 50 %: 4/4 de 10 en amarillas, ≈ 5/5 en puntos; árbitro 6,7 + rojas ≈ 7,3; decisivo; media 7,25 pero mediana 6 y directos 2/5. Es **cara o cruz**: *línea una unidad más segura* Más 5,5 (6 y 7 de 10), **no ofrecida**. Su contraria **Menos 6,5 @1,72** (6/6 de 10, ≈5/5 en puntos, p 49,5 %, EV −14,8 %) tiene la misma probabilidad con peor precio; si el guion del BB es «partido trabado y pocas tarjetas», va Menos; si es «decisivo y duro», Más. Pata 1 y 2 están correlacionadas (si Buc ≥ 3 el total sube).
3. **1T Menos 2,5 @1,60** — p modelo 59 % (media 1T 2,45; modelo 2,25); L 5 y V 5 (no cumple), directos 4/5; coherente con la idea «las tarjetas llegan tarde» (2T esperado 4,6). *Más segura:* 1T Menos 3,5 (9/10 y 7/10, serie de Sofascore) — **no ofrecida**. Alternativa de tercera pata: **hándicap Buc +0,5 @1,67** (p 57,3 %, empate sirve; datos flojos 6/5, directos 2/5).

**Apoyo (1,30–1,49, no sirven como pata del BB por ser < 1,50):** Ambos reciben 2+ Sí @1,36 — la única línea que **cumple** (7 y 8 de 10; modelo 75,6 %). Ambos reciben tarjeta Sí @1,07 (10/10 y 10/10) paga casi nada.
Rojas Menos 0,5 @1,50 es válida por el límite (≥ 1,50) con p ≈ 61 %, pero es lo contrario a Más 6,5 (una roja suma 2).

## 4. Predicción comprobable para el guion
«**Buc recibe ≥ 3 puntos de tarjeta y el total del partido es ≥ 7 puntos (amarilla 1, roja 2), con ≤ 2 puntos en el 1T**» — tarjetas tardías, Buc empujando. Se da si: Buc ≥ 3, total ≥ 7, 1T total ≤ 2. Se falla si el total ≤ 6 o 1T ≥ 3. Cuotas directas: Buc Más 2,5 @1,57, Total Más 6,5 @2,05, 1T Menos 2,5 @1,60 (las tres ≥ 1,35).
Lectura sin ventaja clara: tarjetas Más ganó 63 % (n 88) y Menos 84 % (n 32) en tu historial, y el 1-dic tarjetas y córners Más quedaron por debajo: por eso aquí el Más no está respaldado por los números, solo por contexto y árbitro.
