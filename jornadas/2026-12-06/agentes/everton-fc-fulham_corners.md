# Lectura de córners — Everton FC - Fulham
Inglaterra Premier League · 2026-12-06 09:00 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:30.070Z · 594 mercados  
Hora Bogotá 09:00 · pool leído 2026-12-06T06:14:53.334Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 6. Esperado: local 4.45, visitante 6.15, **total 10.6** (local 4.3 a favor / 7.0 en contra; visitante 5.3 / 4.6).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo 40 % / 28 % / 31 %; guion: parejo, ritmo cerrado. Remates esperados: Everton 12,45 y Fulham 14,6 (Everton concede 17,6 remates por partido, el Fulham hace 11,6). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 45,6 %, visitante 55,9 %; xG a favor local 1,3 / visitante 1,3. | + para Menos del local (Fulham con más balón y más remates esperados) | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Everton hace 4,3 y Fulham concede 4,6 (esperado Everton 4,45). Aparte: Everton concede 7,0 y Fulham hace 5,3 (esperado Fulham 6,15), eso afecta al total y a las líneas del visitante, no a esta. | + para Menos del local | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,3, ritmo cerrado. | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | 13.º contra 16.º con 17 y 12 pts: sin dominador claro. | = | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | Premier R14, sin derbi; ninguno decisivo (los dos lejos de arriba, Fulham cerca de la zona baja). Notas: importancia «normal», decisivo False, derbi False. | = | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | Inglaterra Premier League; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Samuel Barrott: 3,6 tarjetas por partido, 4 penales en 20. Sin dato de córners. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 6. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: [{"tipo": "tarjetas_mas_que", "linea": 2.5, "cuota": 1.42}]; domina «parejo», ritmo «cerrado». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | Menos | 6,5 | 1,30 | 10/10 | 7/10 | 5/6 | 4,45 | 2,05 | 74,1 % | -3,7 % | ninguna | **sólida** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners local · Menos 6,5 @ 1,30 → **sólida**
- **A favor (dato):** Everton esperado 4,45; L10: Everton NUNCA llegó a 7 propios en sus últimos 10; V7: el Fulham dejó a su rival en ≤ 6 en 7 de 10; 5 de 6 directos; colchón +2,05.
- **En contra / límites:** El Fulham tiene el esperado alto (6,15) y más remates esperados (14,6 contra 12,45): si domina, el Everton queda con pocos córners propios (favorece el Menos); el riesgo es que el Everton, atrás en el marcador, empuje; cuota 1,30 en el piso del rango y EV −3,7 % con p del modelo .741.
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Everton ≤ 6 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"visitante"} (el Fulham saca más córners que el Everton) (las líneas de equipo se califican a mano con el resultado).

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 5,0 | @1,06 · col +5,6 · L9 V9 · D 5/6 ✓ | @10,75 · col -5,6 · L1 V0 · D 1/6 |
| 5,5 | @1,06 · col +5,1 · L9 V9 · D 5/6 ✓ | @7,80 · col -5,1 · L1 V1 · D 1/6 |
| 6,0 | @1,13 · col +4,6 · L9 V7 · D 4/6 ✓ | @7,80 · col -4,6 · L1 V1 · D 1/6 |
| 6,5 | @1,13 · col +4,1 · L9 V7 · D 4/6 ✓ | @5,30 · col -4,1 · L1 V3 · D 2/6 |
| 7,0 | @1,27 · col +3,6 · L9 V6 · D 4/6 | @5,30 · col -3,6 · L1 V3 · D 2/6 |
| 7,5 | @1,27 · col +3,1 · L9 V6 · D 4/6 | @3,55 · col -3,1 · L1 V4 · D 2/6 |
| 8,0 | @1,47 · col +2,6 · L8 V6 · D 4/6 | @3,55 · col -2,6 · L1 V4 · D 2/6 |
| 8,5 | @1,47 · col +2,1 · L8 V6 · D 4/6 | @2,55 · col -2,1 · L2 V4 · D 2/6 |
| 9,0 | @1,82 · col +1,6 · L6 V5 · D 4/6 | @2,55 · col -1,6 · L2 V4 · D 2/6 |
| 9,5 | @1,82 · col +1,1 · L6 V5 · D 4/6 | @1,93 · col -1,1 · L4 V5 · D 2/6 |
| 10,0 | @2,35 · col +0,6 · L6 V4 · D 3/6 | @1,93 · col -0,6 · L4 V5 · D 2/6 |
| 10,5 | @2,35 · col +0,1 · L6 V4 · D 3/6 | @1,55 · col -0,1 · L4 V6 · D 3/6 |
| 11,0 | @3,20 · col -0,4 · L6 V4 · D 3/6 | @1,55 · col +0,4 · L4 V6 · D 3/6 |
| 11,5 | @3,20 · col -0,9 · L6 V4 · D 3/6 | @1,32 · col +0,9 · L4 V6 · D 3/6 |
| 12,0 | @4,40 · col -1,4 · L5 V3 · D 1/6 | @1,32 · col +1,4 · L4 V6 · D 3/6 |
| 12,5 | @4,40 · col -1,9 · L5 V3 · D 1/6 | @1,19 · col +1,9 · L5 V7 · D 5/6 |
| 13,0 | @6,00 · col -2,4 · L4 V3 · D 1/6 | @1,19 · col +2,4 · L5 V7 · D 5/6 |
| 13,5 | @6,00 · col -2,9 · L4 V3 · D 1/6 | @1,11 · col +2,9 · L6 V7 · D 5/6 |
| 14,0 | @8,00 · col -3,4 · L2 V1 · D 1/6 | @1,11 · col +3,4 · L6 V7 · D 5/6 |
| 14,5 | @8,00 · col -3,9 · L2 V1 · D 1/6 | @1,06 · col +3,9 · L8 V9 · D 5/6 ✓ |
| 15,0 | @10,25 · col -4,4 · L0 V1 · D 1/6 | @1,06 · col +4,4 · L8 V9 · D 5/6 ✓ |
| 15,5 | @10,25 · col -4,9 · L0 V1 · D 1/6 | @1,03 · col +4,9 · L10 V9 · D 5/6 ✓ |
| 16,0 | @11,75 · col -5,4 · L0 V0 · D 1/6 | @1,03 · col +5,4 · L10 V9 · D 5/6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 2,5 | @1,11 · col +1,9 · L9 V6 · D 5/6 | @5,90 · col -1,9 · L1 V4 · D 1/6 |
| 3,5 | @1,29 · col +0,9 · L7 V5 · D 5/6 | @3,40 · col -0,9 · L3 V5 · D 1/6 |
| 4,5 | @1,65 · col -0,1 · L5 V4 · D 4/6 | @2,15 · col +0,1 · L5 V6 · D 2/6 |
| 5,5 | @2,27 · col -1,1 · L2 V3 · D 3/6 | @1,60 · col +1,1 · L8 V7 · D 3/6 ✓ |
| 6,5 | @3,35 · col -2,0 · L0 V3 · D 1/6 | @1,30 · col +2,0 · L10 V7 · D 5/6 ✓ |
| 7,5 | @5,00 · col -3,0 · L0 V2 · D 0/6 | @1,15 · col +3,0 · L10 V8 · D 6/6 ✓ |
| 8,5 | @7,40 · col -4,0 · L0 V1 · D 0/6 | @1,07 · col +4,0 · L10 V9 · D 6/6 ✓ |
| 9,5 | @10,25 · col -5,0 · L0 V1 · D 0/6 | @1,03 · col +5,0 · L10 V9 · D 6/6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,05 · col +4,7 · L10 V9 · D 6/6 ✓ | @8,75 · col -4,7 · L0 V1 · D 0/6 |
| 2,5 | @1,17 · col +3,6 · L9 V9 · D 4/6 ✓ | @4,70 · col -3,6 · L1 V1 · D 2/6 |
| 3,5 | @1,42 · col +2,6 · L9 V6 · D 4/6 | @2,75 · col -2,6 · L1 V4 · D 2/6 |
| 4,5 | @1,90 · col +1,6 · L7 V6 · D 4/6 | @1,83 · col -1,6 · L3 V4 · D 2/6 |
| 5,5 | @2,72 · col +0,7 · L7 V5 · D 2/6 | @1,42 · col -0,7 · L3 V5 · D 4/6 |
| 6,5 | @4,20 · col -0,3 · L6 V3 · D 1/6 | @1,20 · col +0,3 · L4 V7 · D 5/6 |
| 7,5 | @6,50 · col -1,4 · L4 V2 · D 1/6 | @1,09 · col +1,4 · L6 V8 · D 5/6 |
| 8,5 | @9,50 · col -2,4 · L4 V2 · D 1/6 | @1,04 · col +2,4 · L6 V8 · D 5/6 |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **local · Menos 6,5** — sólida. Predicción: texto «Everton ≤ 6 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"visitante"} (el Fulham saca más córners que el Everton).
- Predicción de córners que ya hay en `notas/everton-fc-fulham.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
