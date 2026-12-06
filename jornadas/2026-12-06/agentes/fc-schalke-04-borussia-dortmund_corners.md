# Lectura de córners — FC Schalke 04 - Borussia Dortmund
Alemania Bundesliga · 2026-12-06 09:30 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:36.560Z · 580 mercados  
Hora Bogotá 09:30 · pool leído 2026-12-06T06:14:54.511Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 2. Esperado: local 4.3, visitante 5.15, **total 9.45** (local 3.8 a favor / 4.4 en contra; visitante 5.9 / 4.8).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo: Dortmund 62 %, empate 22 %, Schalke 16 %; guion: domina visitante. Remates: Schalke hace 12,1 y concede 14,7; Dortmund hace 15,7 y concede 16,3. Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 43,3 %, visitante 52,0 %; xG a favor local 1,2 / visitante 1,7. | + para el visitante | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Schalke hace 3,8 córners por partido y Dortmund concede 4,8 (esperado Schalke 4,3); Dortmund hace 5,9 y Schalke concede 4,4. Schalke es el equipo que menos genera de la comparación. | − | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,8; Schalke lleva GF 6 en 11 PJ (el menos goleador de los 14 partidos de esta lista). Equipo que va perdiendo empuja y saca córners (criterio de tipster). | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | Partido desigual (16.º con 7 pts contra 4.º con 24 pts): córners del dominador (Dortmund) tienen sentido; el Schalke como underdog acumula menos, salvo que vaya perdiendo. | − | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | Bundesliga R12; Schalke en zona baja (16.º de 18). Notas: importancia «normal», decisivo False, derbi False. | = | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | Alemania Bundesliga; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Sven Jablonski: 3,55 tarjetas por partido, 3 penales en 20. Sin dato de córners. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 2. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: [{"tipo": "tarjetas_menos_que", "linea": 5.5, "cuota": 1.44}, {"tipo": "goles_menos", "linea": 3.75, "cuota": 1.44}]; domina «visitante», ritmo «None». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | Más | 2,5 | 1,31 | 9/10 | 9/10 | 1/2 | 4,3 | 1,8 | 72,6 % | -4,9 % | ninguna | **media** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners local · Más 2,5 @ 1,31 → **media**
- **A favor (dato):** Umbral bajo: 3 córners propios; Schalke ≥ 3 en 9 de 10 y Dortmund concede ≥ 3 en 9 de 10; esperado 4,3 (+1,8); underdog que va por detrás empuja.
- **En contra / límites:** Es el equipo dominado (16 % de ganar): si Dortmund se adelanta pronto y controla, el Schalke puede quedar en 2; solo 2 directos (1 de 2 cumple); Schalke remata 12,1 por partido y marca poco (GF 6 en 11 PJ).
- **Veredicto:** media (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Schalke ≥ 3 córners» (las líneas de equipo se califican a mano con el resultado).

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 4,0 | @1,03 · col +5,5 · L10 V10 · D 2/2 ✓ | @12,50 · col -5,5 · L0 V0 · D 0/2 |
| 4,5 | @1,03 · col +5,0 · L10 V10 · D 2/2 ✓ | @10,00 · col -5,0 · L0 V0 · D 0/2 |
| 5,0 | @1,08 · col +4,5 · L8 V10 · D 2/2 ✓ | @10,00 · col -4,5 · L0 V0 · D 0/2 |
| 5,5 | @1,08 · col +4,0 · L8 V10 · D 2/2 ✓ | @6,90 · col -4,0 · L2 V0 · D 0/2 |
| 6,0 | @1,17 · col +3,5 · L7 V10 · D 2/2 ✓ | @6,90 · col -3,5 · L2 V0 · D 0/2 |
| 6,5 | @1,17 · col +3,0 · L7 V10 · D 2/2 ✓ | @4,60 · col -3,0 · L3 V0 · D 0/2 |
| 7,0 | @1,33 · col +2,5 · L7 V6 · D 2/2 | @4,60 · col -2,5 · L3 V0 · D 0/2 |
| 7,5 | @1,33 · col +1,9 · L7 V6 · D 2/2 | @3,15 · col -1,9 · L3 V4 · D 0/2 |
| 8,0 | @1,60 · col +1,4 · L6 V6 · D 2/2 | @3,15 · col -1,4 · L3 V4 · D 0/2 |
| 8,5 | @1,60 · col +0,9 · L6 V6 · D 2/2 | @2,25 · col -0,9 · L4 V4 · D 0/2 |
| 9,0 | @2,02 · col +0,5 · L3 V6 · D 1/2 | @2,25 · col -0,5 · L4 V4 · D 0/2 |
| 9,5 | @2,02 · col -0,1 · L3 V6 · D 1/2 | @1,75 · col +0,1 · L7 V4 · D 1/2 |
| 10,0 | @2,67 · col -0,6 · L1 V6 · D 1/2 | @1,75 · col +0,6 · L7 V4 · D 1/2 |
| 10,5 | @2,67 · col -1,1 · L1 V6 · D 1/2 | @1,44 · col +1,1 · L9 V4 · D 1/2 |
| 11,0 | @3,65 · col -1,6 · L0 V6 · D 1/2 | @1,44 · col +1,6 · L9 V4 · D 1/2 |
| 11,5 | @3,65 · col -2,0 · L0 V6 · D 1/2 | @1,26 · col +2,0 · L10 V4 · D 1/2 |
| 12,0 | @5,10 · col -2,5 · L0 V5 · D 1/2 | @1,26 · col +2,5 · L10 V4 · D 1/2 |
| 12,5 | @5,10 · col -3,0 · L0 V5 · D 1/2 | @1,15 · col +3,0 · L10 V5 · D 1/2 |
| 13,0 | @6,90 · col -3,5 · L0 V2 · D 0/2 | @1,15 · col +3,5 · L10 V5 · D 1/2 |
| 13,5 | @6,90 · col -4,0 · L0 V2 · D 0/2 | @1,08 · col +4,0 · L10 V8 · D 2/2 ✓ |
| 14,0 | @9,00 · col -4,5 · L0 V0 · D 0/2 | @1,08 · col +4,5 · L10 V8 · D 2/2 ✓ |
| 14,5 | @9,00 · col -5,0 · L0 V0 · D 0/2 | @1,04 · col +5,0 · L10 V10 · D 2/2 ✓ |
| 15,0 | @11,00 · col -5,5 · L0 V0 · D 0/2 | @1,04 · col +5,5 · L10 V10 · D 2/2 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,10 · col +2,8 · L10 V9 · D 2/2 ✓ | @6,40 · col -2,8 · L0 V1 · D 0/2 |
| 2,5 | @1,31 · col +1,8 · L9 V9 · D 1/2 ✓ | @3,25 · col -1,8 · L1 V1 · D 1/2 |
| 3,5 | @1,72 · col +0,8 · L7 V8 · D 0/2 ✓ | @2,05 · col -0,8 · L3 V2 · D 2/2 |
| 4,5 | @2,57 · col -0,2 · L2 V6 · D 0/2 | @1,47 · col +0,2 · L8 V4 · D 2/2 |
| 5,5 | @4,10 · col -1,2 · L0 V3 · D 0/2 | @1,21 · col +1,2 · L10 V7 · D 2/2 ✓ |
| 6,5 | @6,50 · col -2,2 · L0 V2 · D 0/2 | @1,09 · col +2,2 · L10 V8 · D 2/2 ✓ |
| 7,5 | @9,75 · col -3,2 · L0 V1 · D 0/2 | @1,03 · col +3,2 · L10 V9 · D 2/2 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 2,5 | @1,08 · col +2,6 · L7 V7 · D 2/2 ✓ | @6,90 · col -2,6 · L3 V3 · D 0/2 |
| 3,5 | @1,23 · col +1,6 · L7 V7 · D 2/2 ✓ | @3,95 · col -1,6 · L3 V3 · D 0/2 |
| 4,5 | @1,50 · col +0,7 · L5 V6 · D 2/2 | @2,50 · col -0,7 · L5 V4 · D 0/2 |
| 5,5 | @1,98 · col -0,3 · L4 V5 · D 2/2 | @1,78 · col +0,3 · L6 V5 · D 0/2 |
| 6,5 | @2,82 · col -1,4 · L2 V4 · D 1/2 | @1,40 · col +1,4 · L8 V6 · D 1/2 |
| 7,5 | @4,15 · col -2,4 · L0 V3 · D 1/2 | @1,21 · col +2,4 · L10 V7 · D 1/2 ✓ |
| 8,5 | @6,30 · col -3,4 · L0 V3 · D 1/2 | @1,10 · col +3,4 · L10 V7 · D 1/2 ✓ |
| 9,5 | @8,75 · col -4,3 · L0 V1 · D 1/2 | @1,05 · col +4,3 · L10 V9 · D 1/2 ✓ |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

**Nota del partido:** Cerca de entrar (no cumplen): total Menos 10.5 @1,44 (L9 V4: los partidos de Dortmund casi siempre pasan de 10) y total Más 7.5 @1,33 (L7 V6).

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **local · Más 2,5** — media. Predicción: texto «Schalke ≥ 3 córners».
- Predicción de córners que ya hay en `notas/fc-schalke-04-borussia-dortmund.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
