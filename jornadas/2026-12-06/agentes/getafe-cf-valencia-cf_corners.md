# Lectura de córners — Getafe CF - Valencia CF
España LaLiga · 2026-12-06 12:30 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:51.189Z · 647 mercados  
Hora Bogotá 12:30 · pool leído 2026-12-06T06:14:55.074Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 6. Esperado: local 6.0, visitante 4.1, **total 10.1** (local 5.9 a favor / 3.9 en contra; visitante 4.3 / 6.1).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo 36/32/32 y guion «parejo»: no hay dominador. Remates: Getafe hace 13,2 y concede 13,6; Valencia hace 11,8 y concede 15,8 (esperado 14,5 contra 12,7). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 46,6 %, visitante 46,2 %; xG a favor local 1,1 / visitante 1,0. | = | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Valencia concede 6,1 córners por partido (el visitante con más en contra de la lista); Getafe hace 5,9 y concede 3,9; Valencia hace 4,3 y concede 6,1. | + para Más | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,75; Getafe GF 8 y Valencia GF 10 en 14 PJ (poco gol). | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | 17.º contra 16.º con 13 pts cada uno: parejo; se suman los esperados (Getafe 6,0 + Valencia 4,1). | = | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | LaLiga R15; sin bandera de decisivo en las notas; el dato leído es que ambos tienen 13 pts en el 16.º y 17.º puesto (zona baja): ninguno se conforma con empatar, sin que eso esté medido. Notas: importancia «normal», decisivo False, derbi False. | + | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | España LaLiga; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Manuel Jesús Orellana Cid: 6,9 tarjetas por partido en sus últimos 20 (alto), 6 penales en 20: partido cortado; efecto sobre córners sin medir. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 6. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: []; domina «parejo», ritmo «None». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| total | Más | 7,5 | 1,34 | 7/10 | 9/10 | 5/6 | 10,1 | 2,6 | 71,1 % | -4,7 % | ninguna | **sólida** |
| local | Más | 3,5 | 1,33 | 7/10 | 9/10 | 6/6 | 6,0 | 2,5 | 69,7 % | -7,3 % | ninguna | **sólida** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners total · Más 7,5 @ 1,34 → **sólida**
- **A favor (dato):** Necesita 8; esperado 10,1 (+2,6); L7 V9; 5 de 6 directos; Valencia concede 6,1; sin dominador claro; estilo (centros) sin dato.
- **En contra / límites:** 7 de 10 en el local (mínimo); goles bajos de los dos equipos; hipótesis: un partido cortado por faltas (árbitro de 6,9 tarjetas) puede bajar el ritmo; no hay dato que lo mida.
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** `{"tipo":"corners_mas","linea":7.5}`

### Córners local · Más 3,5 @ 1,33 → **sólida**
- **A favor (dato):** Getafe esperado 6,0 (hace 5,9; Valencia concede 6,1); necesita 4; Valencia concede ≥ 4 en 9 de 10; 6 de 6 directos.
- **En contra / límites:** Getafe propio ≥ 4 en 7 de 10 y es el equipo con GF 8 en 14 partidos (aunque hace 5,9 córners por partido); sin dominador, cualquiera de los dos puede quedarse con la pelota.
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Getafe ≥ 4 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"local"} (Getafe más córners que Valencia) (las líneas de equipo se califican a mano con el resultado).

**Una sola pata de córners por combo (familias distintas):** estas líneas son de la misma familia y están correlacionadas; en el mini BB entra una.

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 4,0 | @1,03 · col +6,1 · L9 V10 · D 6/6 ✓ | @12,50 · col -6,1 · L0 V0 · D 0/6 |
| 4,5 | @1,03 · col +5,6 · L9 V10 · D 6/6 ✓ | @10,00 · col -5,6 · L1 V0 · D 0/6 |
| 5,0 | @1,08 · col +5,1 · L9 V10 · D 6/6 ✓ | @10,00 · col -5,1 · L1 V0 · D 0/6 |
| 5,5 | @1,08 · col +4,6 · L9 V10 · D 6/6 ✓ | @6,90 · col -4,6 · L1 V0 · D 0/6 |
| 6,0 | @1,17 · col +4,1 · L8 V10 · D 6/6 ✓ | @6,90 · col -4,1 · L1 V0 · D 0/6 |
| 6,5 | @1,17 · col +3,6 · L8 V10 · D 6/6 ✓ | @4,60 · col -3,6 · L2 V0 · D 0/6 |
| 7,0 | @1,34 · col +3,1 · L7 V9 · D 5/6 ✓ | @4,60 · col -3,1 · L2 V0 · D 0/6 |
| 7,5 | @1,34 · col +2,6 · L7 V9 · D 5/6 ✓ | @3,10 · col -2,6 · L3 V1 · D 1/6 |
| 8,0 | @1,60 · col +2,1 · L6 V7 · D 4/6 | @3,10 · col -2,1 · L3 V1 · D 1/6 |
| 8,5 | @1,60 · col +1,6 · L6 V7 · D 4/6 | @2,25 · col -1,6 · L4 V3 · D 2/6 |
| 9,0 | @2,02 · col +1,1 · L5 V6 · D 4/6 | @2,25 · col -1,1 · L4 V3 · D 2/6 |
| 9,5 | @2,02 · col +0,6 · L5 V6 · D 4/6 | @1,75 · col -0,6 · L5 V4 · D 2/6 |
| 10,0 | @2,67 · col +0,1 · L3 V5 · D 2/6 | @1,75 · col -0,1 · L5 V4 · D 2/6 |
| 10,5 | @2,67 · col -0,4 · L3 V5 · D 2/6 | @1,44 · col +0,4 · L7 V5 · D 4/6 |
| 11,0 | @3,70 · col -0,9 · L3 V3 · D 2/6 | @1,44 · col +0,9 · L7 V5 · D 4/6 |
| 11,5 | @3,70 · col -1,4 · L3 V3 · D 2/6 | @1,25 · col +1,4 · L7 V7 · D 4/6 ✓ |
| 12,0 | @5,10 · col -1,9 · L3 V2 · D 1/6 | @1,25 · col +1,9 · L7 V7 · D 4/6 ✓ |
| 12,5 | @5,10 · col -2,4 · L3 V2 · D 1/6 | @1,14 · col +2,4 · L7 V8 · D 5/6 ✓ |
| 13,0 | @6,90 · col -2,9 · L2 V1 · D 1/6 | @1,14 · col +2,9 · L7 V8 · D 5/6 ✓ |
| 13,5 | @6,90 · col -3,4 · L2 V1 · D 1/6 | @1,08 · col +3,4 · L8 V9 · D 5/6 ✓ |
| 14,0 | @9,00 · col -3,9 · L1 V1 · D 0/6 | @1,08 · col +3,9 · L8 V9 · D 5/6 ✓ |
| 14,5 | @9,00 · col -4,4 · L1 V1 · D 0/6 | @1,04 · col +4,4 · L9 V9 · D 6/6 ✓ |
| 15,0 | @11,25 · col -4,9 · L1 V0 · D 0/6 | @1,04 · col +4,9 · L9 V9 · D 6/6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,03 · col +4,5 · L10 V10 · D 6/6 ✓ | @9,75 · col -4,5 · L0 V0 · D 0/6 |
| 2,5 | @1,13 · col +3,5 · L8 V10 · D 6/6 ✓ | @5,40 · col -3,5 · L2 V0 · D 0/6 |
| 3,5 | @1,34 · col +2,5 · L7 V9 · D 6/6 ✓ | @3,10 · col -2,5 · L3 V1 · D 0/6 |
| 4,5 | @1,72 · col +1,5 · L5 V9 · D 6/6 | @2,05 · col -1,5 · L5 V1 · D 0/6 |
| 5,5 | @2,42 · col +0,5 · L3 V6 · D 5/6 | @1,52 · col -0,5 · L7 V4 · D 1/6 |
| 6,5 | @3,65 · col -0,5 · L3 V3 · D 3/6 | @1,26 · col +0,5 · L7 V7 · D 3/6 ✓ |
| 7,5 | @5,60 · col -1,5 · L3 V3 · D 2/6 | @1,12 · col +1,5 · L7 V7 · D 4/6 ✓ |
| 8,5 | @8,25 · col -2,5 · L2 V1 · D 1/6 | @1,05 · col +2,5 · L8 V9 · D 5/6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,06 · col +2,6 · L10 V10 · D 5/6 ✓ | @8,00 · col -2,6 · L0 V0 · D 1/6 |
| 2,5 | @1,19 · col +1,6 · L6 V7 · D 3/6 | @4,30 · col -1,6 · L4 V3 · D 3/6 |
| 3,5 | @1,50 · col +0,6 · L4 V5 · D 2/6 | @2,50 · col -0,6 · L6 V5 · D 4/6 |
| 4,5 | @2,05 · col -0,4 · L3 V5 · D 2/6 | @1,72 · col +0,4 · L7 V5 · D 4/6 |
| 5,5 | @3,00 · col -1,4 · L2 V4 · D 1/6 | @1,35 · col +1,4 · L8 V6 · D 5/6 |
| 6,5 | @4,70 · col -2,4 · L2 V2 · D 1/6 | @1,17 · col +2,4 · L8 V8 · D 5/6 ✓ |
| 7,5 | @7,20 · col -3,4 · L1 V0 · D 1/6 | @1,07 · col +3,4 · L9 V10 · D 5/6 ✓ |
| 8,5 | @10,00 · col -4,4 · L1 V0 · D 0/6 | @1,03 · col +4,4 · L9 V10 · D 6/6 ✓ |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

**Con «cumple» y cuota 1,30–1,55 que no están en el pool:** total Más 7,0 @1,34 (línea entera, gemela de la X,5)

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **total · Más 7,5** — sólida. Predicción: `{"tipo":"corners_mas","linea":7.5}`.
- Predicción de córners que ya hay en `notas/getafe-cf-valencia-cf.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
