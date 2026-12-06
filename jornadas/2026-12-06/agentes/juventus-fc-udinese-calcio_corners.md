# Lectura de córners — Juventus FC - Udinese Calcio
Italia Serie A · 2026-12-06 12:00 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:49.648Z · 573 mercados  
Hora Bogotá 12:00 · pool leído 2026-12-06T06:14:56.977Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 6. Esperado: local 5.4, visitante 5.15, **total 10.55** (local 6.3 a favor / 5.0 en contra; visitante 5.3 / 4.5).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo: Juventus 69 %, empate 21 %, Udinese 10 %; guion: domina local, ritmo abierto. Remates: Juventus hace 13,7 y concede 15,4; Udinese hace 14,6 y concede 14,2 (esperado 13,95 contra 15,0: el remate no confirma el dominio). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 52,9 %, visitante 52,1 %; xG a favor local 1,4 / visitante 1,2. | + para el local | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Juventus hace 6,3 (de los más altos del día) y Udinese concede 4,5; Udinese hace 5,3 y Juventus concede 5,0. El Juventus es de los locales con más córners propios de la lista. | − | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 3,1, ritmo abierto. | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | 8.º contra 17.º (21 contra 9 pts): el dominador debería acumular córners; la línea del local en Menos va contra eso. | − | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | Serie A R14; sin derbi; Udinese 17.º. Notas: importancia «normal», decisivo False, derbi False. | = | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | Italia Serie A; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Rosario Abisso: 4,65 tarjetas por partido, 0,4 rojas, 6 penales en 20. Sin dato de córners. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 6. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: []; domina «local», ritmo «abierto». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | Menos | 7,5 | 1,53 | 7/10 | 8/10 | 2/6 | 5,4 | 2,1 | 62,2 % | -4,8 % | ninguna | **floja** |
| visitante | Más | 2,5 | 1,50 | 9/10 | 8/10 | 4/6 | 5,15 | 2,65 | 63,1 % | -5,3 % | ninguna | **sólida** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners local · Menos 7,5 @ 1,53 → **floja**
- **A favor (dato):** Esperado 5,4 (+2,1); L7 V8; la línea exige 8 o más para perder.
- **En contra / límites:** Solo 2 de 6 directos por debajo de 7,5 (4 de 6 la superaron): contradicción fuerte; Juventus hace 6,3 de promedio, es el dominador (69 %) y los córners del dominador son los que tienen sentido; sin dato de bajas.
- **Veredicto:** floja (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Juventus ≤ 7 córners» (la lectura de dominio apunta a lo contrario: {"tipo":"mas_corners","equipo":"local"}) (las líneas de equipo se califican a mano con el resultado).

### Córners visitante · Más 2,5 @ 1,50 → **sólida**
- **A favor (dato):** Udinese esperado 5,15 (hace 5,3; Juventus concede 5,0); necesita 3; Juventus concede ≥ 3 en 9 de 10; Udinese ≥ 3 en 8 de 10; 4 de 6 directos; si Juventus se adelanta, Udinese empuja.
- **En contra / límites:** Udinese es el dominado (10 % de ganar); colchón +2,65 con cuota 1,50 y p del modelo .632 (el precio pide .667: EV −5,2 %); 2 de 6 directos en que no llegó.
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Udinese ≥ 3 córners» (las líneas de equipo se califican a mano con el resultado).

**Una sola pata de córners por combo (familias distintas):** estas líneas son de la misma familia y están correlacionadas; en el mini BB entra una.

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 5,0 | @1,05 · col +5,5 · L10 V9 · D 6/6 ✓ | @11,50 · col -5,5 · L0 V0 · D 0/6 |
| 5,5 | @1,05 · col +5,0 · L10 V9 · D 6/6 ✓ | @8,50 · col -5,0 · L0 V1 · D 0/6 |
| 6,0 | @1,11 · col +4,5 · L9 V9 · D 6/6 ✓ | @8,50 · col -4,5 · L0 V1 · D 0/6 |
| 6,5 | @1,11 · col +4,0 · L9 V9 · D 6/6 ✓ | @6,00 · col -4,0 · L1 V1 · D 0/6 |
| 7,0 | @1,22 · col +3,5 · L8 V7 · D 6/6 ✓ | @6,00 · col -3,5 · L1 V1 · D 0/6 |
| 7,5 | @1,22 · col +3,0 · L8 V7 · D 6/6 ✓ | @4,05 · col -3,0 · L2 V3 · D 0/6 |
| 8,0 | @1,39 · col +2,5 · L6 V7 · D 5/6 | @4,05 · col -2,5 · L2 V3 · D 0/6 |
| 8,5 | @1,39 · col +2,0 · L6 V7 · D 5/6 | @2,85 · col -2,0 · L4 V3 · D 1/6 |
| 9,0 | @1,67 · col +1,6 · L5 V5 · D 4/6 | @2,85 · col -1,6 · L4 V3 · D 1/6 |
| 9,5 | @1,67 · col +1,1 · L5 V5 · D 4/6 | @2,12 · col -1,1 · L5 V5 · D 2/6 |
| 10,0 | @2,12 · col +0,6 · L5 V4 · D 4/6 | @2,12 · col -0,6 · L5 V5 · D 2/6 |
| 10,5 | @2,12 · col +0,1 · L5 V4 · D 4/6 | @1,67 · col -0,1 · L5 V6 · D 2/6 |
| 11,0 | @2,80 · col -0,5 · L5 V2 · D 4/6 | @1,67 · col +0,5 · L5 V6 · D 2/6 |
| 11,5 | @2,80 · col -0,9 · L5 V2 · D 4/6 | @1,40 · col +0,9 · L5 V8 · D 2/6 |
| 12,0 | @3,80 · col -1,4 · L4 V1 · D 2/6 | @1,40 · col +1,4 · L5 V8 · D 2/6 |
| 12,5 | @3,80 · col -1,9 · L4 V1 · D 2/6 | @1,24 · col +1,9 · L6 V9 · D 4/6 |
| 13,0 | @5,20 · col -2,5 · L4 V1 · D 1/6 | @1,24 · col +2,5 · L6 V9 · D 4/6 |
| 13,5 | @5,20 · col -3,0 · L4 V1 · D 1/6 | @1,14 · col +3,0 · L6 V9 · D 5/6 |
| 14,0 | @6,90 · col -3,5 · L3 V1 · D 1/6 | @1,14 · col +3,5 · L6 V9 · D 5/6 |
| 14,5 | @6,90 · col -4,0 · L3 V1 · D 1/6 | @1,08 · col +4,0 · L7 V9 · D 5/6 ✓ |
| 15,0 | @9,00 · col -4,5 · L2 V1 · D 0/6 | @1,08 · col +4,5 · L7 V9 · D 5/6 ✓ |
| 15,5 | @9,00 · col -5,0 · L2 V1 · D 0/6 | @1,04 · col +5,0 · L8 V9 · D 6/6 ✓ |
| 16,0 | @10,75 · col -5,5 · L2 V1 · D 0/6 | @1,04 · col +5,5 · L8 V9 · D 6/6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 3,5 | @1,08 · col +1,9 · L7 V7 · D 5/6 ✓ | @6,90 · col -1,9 · L3 V3 · D 1/6 |
| 4,5 | @1,20 · col +0,9 · L6 V2 · D 5/6 | @4,25 · col -0,9 · L4 V8 · D 1/6 |
| 5,5 | @1,40 · col -0,1 · L4 V2 · D 5/6 | @2,80 · col +0,1 · L6 V8 · D 1/6 |
| 6,5 | @1,78 · col -1,1 · L4 V2 · D 4/6 | @1,98 · col +1,1 · L6 V8 · D 2/6 |
| 7,5 | @2,40 · col -2,1 · L3 V2 · D 4/6 | @1,53 · col +2,1 · L7 V8 · D 2/6 ✓ |
| 8,5 | @3,40 · col -3,1 · L3 V1 · D 1/6 | @1,29 · col +3,1 · L7 V9 · D 5/6 ✓ |
| 9,5 | @4,80 · col -4,1 · L2 V1 · D 1/6 | @1,16 · col +4,1 · L8 V9 · D 5/6 ✓ |
| 10,5 | @6,90 · col -5,1 · L2 V0 · D 1/6 | @1,08 · col +5,1 · L8 V10 · D 5/6 ✓ |
| 11,5 | @9,00 · col -6,1 · L2 V0 · D 1/6 | @1,04 · col +6,1 · L8 V10 · D 5/6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 0,5 | @1,03 · col +4,7 · L10 V10 · D 6/6 ✓ | @10,25 · col -4,7 · L0 V0 · D 0/6 |
| 1,5 | @1,16 · col +3,6 · L10 V8 · D 5/6 ✓ | @4,75 · col -3,6 · L0 V2 · D 1/6 |
| 2,5 | @1,50 · col +2,6 · L9 V8 · D 4/6 ✓ | @2,50 · col -2,6 · L1 V2 · D 2/6 |
| 3,5 | @2,20 · col +1,6 · L8 V6 · D 3/6 | @1,62 · col -1,6 · L2 V4 · D 3/6 |
| 4,5 | @3,55 · col +0,7 · L6 V5 · D 1/6 | @1,27 · col -0,7 · L4 V5 · D 5/6 |
| 5,5 | @5,90 · col -0,3 · L2 V4 · D 1/6 | @1,11 · col +0,3 · L8 V6 · D 5/6 |
| 6,5 | @9,25 · col -1,4 · L1 V3 · D 1/6 | @1,04 · col +1,4 · L9 V7 · D 5/6 ✓ |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **visitante · Más 2,5** — sólida. Predicción: texto «Udinese ≥ 3 córners».
- Predicción de córners que ya hay en `notas/juventus-fc-udinese-calcio.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
