# Lectura de córners — Tottenham Hotspur - Arsenal FC
Inglaterra Premier League · 2026-12-06 11:30 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:44.230Z · 689 mercados  
Hora Bogotá 11:30 · pool leído 2026-12-06T06:15:02.614Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 6. Esperado: local 5.75, visitante 4.35, **total 10.1** (local 7.5 a favor / 3.2 en contra; visitante 5.5 / 4.0).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo: Arsenal 50 %, empate 26 %, Tottenham 23 %; guion: domina visitante. Remates: Arsenal hace 17,6 y concede 11,9; Tottenham hace 16,0 y concede 10,3 (partido de remates parejos: 13,95 y 13,95). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 64,0 %, visitante 59,3 %; xG a favor local 1,6 / visitante 2,2. | = / mixto (modelo: visitante; posesión y remates propios: local) | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Tottenham hace 7,5 córners por partido (alto) y Arsenal concede 4,0; Arsenal hace 5,5 y Tottenham concede 3,2 (bajo). Es decir: el Tottenham es el equipo de córners del partido; el Arsenal saca poco para lo que remata. | − | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,55; el guion no trae ritmo ni predicciones. | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | Arsenal 1.º (30 pts, GC 10) contra Tottenham 10.º: el dominador (visitante) suele acumular, pero con 5,5 de promedio no es un acumulador de córners. En los 6 directos Arsenal ganó 5. | − | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | Premier R14, derbi del norte de Londres según las notas («la forma pesa menos»: tipster); líder visitando. Notas: importancia «normal», decisivo False, derbi True. | = | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | Inglaterra Premier League; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Michael Oliver: 3,45 tarjetas por partido, 4 penales en 20. Sin dato de córners. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 6. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: []; domina «visitante», ritmo «None». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| visitante | Menos | 6,5 | 1,38 | 10/10 | 7/10 | 4/6 | 4,35 | 2,15 | 68,8 % | -5,1 % | ninguna | **media** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners visitante · Menos 6,5 @ 1,38 → **media**
- **A favor (dato):** Arsenal esperado 4,35 (hace 5,5; Tottenham concede 4,0): llegar a 7 pasó en 3 de 10 del Arsenal y en 0 de 10 de los rivales del Tottenham; colchón +2,15.
- **En contra / límites:** Arsenal es el dominador (50 %) y gana los directos (5 de 6): en 2 de 6 directos sacó 7 o más; derbi; remates altos del Arsenal (17,6) con tendencia a acumular si va por detrás.
- **Veredicto:** media (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Arsenal ≤ 6 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"local"} (el Tottenham saca más córners que el Arsenal) (las líneas de equipo se califican a mano con el resultado).

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 5,0 | @1,05 · col +5,1 · L10 V10 · D 5/6 ✓ | @11,50 · col -5,1 · L0 V0 · D 0/6 |
| 5,5 | @1,05 · col +4,6 · L10 V10 · D 5/6 ✓ | @8,50 · col -4,6 · L0 V0 · D 1/6 |
| 6,0 | @1,11 · col +4,1 · L8 V8 · D 5/6 ✓ | @8,50 · col -4,1 · L0 V0 · D 1/6 |
| 6,5 | @1,11 · col +3,6 · L8 V8 · D 5/6 ✓ | @5,80 · col -3,6 · L2 V2 · D 1/6 |
| 7,0 | @1,22 · col +3,1 · L8 V7 · D 4/6 ✓ | @5,80 · col -3,1 · L2 V2 · D 1/6 |
| 7,5 | @1,22 · col +2,6 · L8 V7 · D 4/6 ✓ | @3,95 · col -2,6 · L2 V3 · D 2/6 |
| 8,0 | @1,40 · col +2,1 · L6 V6 · D 4/6 | @3,95 · col -2,1 · L2 V3 · D 2/6 |
| 8,5 | @1,40 · col +1,6 · L6 V6 · D 4/6 | @2,80 · col -1,6 · L4 V4 · D 2/6 |
| 9,0 | @1,67 · col +1,1 · L6 V4 · D 4/6 | @2,80 · col -1,1 · L4 V4 · D 2/6 |
| 9,5 | @1,67 · col +0,6 · L6 V4 · D 4/6 | @2,10 · col -0,6 · L4 V6 · D 2/6 |
| 10,0 | @2,15 · col +0,1 · L4 V4 · D 4/6 | @2,10 · col -0,1 · L4 V6 · D 2/6 |
| 10,5 | @2,15 · col -0,4 · L4 V4 · D 4/6 | @1,65 · col +0,4 · L6 V6 · D 2/6 |
| 11,0 | @2,85 · col -0,9 · L4 V2 · D 4/6 | @1,65 · col +0,9 · L6 V6 · D 2/6 |
| 11,5 | @2,85 · col -1,4 · L4 V2 · D 4/6 | @1,39 · col +1,4 · L6 V8 · D 2/6 |
| 12,0 | @3,90 · col -1,9 · L3 V2 · D 4/6 | @1,39 · col +1,9 · L6 V8 · D 2/6 |
| 12,5 | @3,90 · col -2,4 · L3 V2 · D 4/6 | @1,23 · col +2,4 · L7 V8 · D 2/6 ✓ |
| 13,0 | @5,40 · col -2,9 · L3 V1 · D 3/6 | @1,23 · col +2,9 · L7 V8 · D 2/6 ✓ |
| 13,5 | @5,40 · col -3,4 · L3 V1 · D 3/6 | @1,13 · col +3,4 · L7 V9 · D 3/6 ✓ |
| 14,0 | @7,20 · col -3,9 · L1 V1 · D 1/6 | @1,13 · col +3,9 · L7 V9 · D 3/6 ✓ |
| 14,5 | @7,20 · col -4,4 · L1 V1 · D 1/6 | @1,07 · col +4,4 · L9 V9 · D 5/6 ✓ |
| 15,0 | @9,25 · col -4,9 · L1 V0 · D 0/6 | @1,07 · col +4,9 · L9 V9 · D 5/6 ✓ |
| 15,5 | @9,25 · col -5,4 · L1 V0 · D 0/6 | @1,04 · col +5,4 · L9 V10 · D 6/6 ✓ |
| 16,0 | @11,25 · col -5,9 · L1 V0 · D 0/6 | @1,04 · col +5,9 · L9 V10 · D 6/6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,04 · col +4,2 · L10 V10 · D 5/6 ✓ | @9,00 · col -4,2 · L0 V0 · D 1/6 |
| 2,5 | @1,16 · col +3,2 · L10 V9 · D 4/6 ✓ | @4,80 · col -3,2 · L0 V1 · D 2/6 |
| 3,5 | @1,40 · col +2,2 · L10 V5 · D 4/6 | @2,80 · col -2,2 · L0 V5 · D 2/6 |
| 4,5 | @1,87 · col +1,2 · L7 V3 · D 2/6 | @1,87 · col -1,2 · L3 V7 · D 4/6 |
| 5,5 | @2,72 · col +0,2 · L5 V2 · D 2/6 | @1,42 · col -0,2 · L5 V8 · D 4/6 |
| 6,5 | @4,10 · col -0,8 · L4 V1 · D 2/6 | @1,21 · col +0,8 · L6 V9 · D 4/6 |
| 7,5 | @6,30 · col -1,8 · L4 V0 · D 1/6 | @1,10 · col +1,8 · L6 V10 · D 5/6 |
| 8,5 | @9,00 · col -2,8 · L3 V0 · D 0/6 | @1,04 · col +2,8 · L7 V10 · D 6/6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 2,5 | @1,09 · col +1,9 · L6 V9 · D 6/6 | @6,60 · col -1,9 · L4 V1 · D 0/6 |
| 3,5 | @1,24 · col +0,8 · L6 V7 · D 6/6 | @3,80 · col -0,8 · L4 V3 · D 0/6 |
| 4,5 | @1,52 · col -0,1 · L3 V6 · D 5/6 | @2,42 · col +0,1 · L7 V4 · D 1/6 |
| 5,5 | @2,02 · col -1,1 · L2 V4 · D 4/6 | @1,75 · col +1,1 · L8 V6 · D 2/6 |
| 6,5 | @2,90 · col -2,1 · L0 V3 · D 2/6 | @1,38 · col +2,1 · L10 V7 · D 4/6 ✓ |
| 7,5 | @4,25 · col -3,1 · L0 V2 · D 2/6 | @1,20 · col +3,1 · L10 V8 · D 4/6 ✓ |
| 8,5 | @6,40 · col -4,2 · L0 V1 · D 2/6 | @1,09 · col +4,2 · L10 V9 · D 4/6 ✓ |
| 9,5 | @9,00 · col -5,2 · L0 V1 · D 2/6 | @1,04 · col +5,2 · L10 V9 · D 4/6 ✓ |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **visitante · Menos 6,5** — media. Predicción: texto «Arsenal ≤ 6 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"local"} (el Tottenham saca más córners que el Arsenal).
- Predicción de córners que ya hay en `notas/tottenham-hotspur-arsenal-fc.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
