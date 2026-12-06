# Lectura de córners — CA Osasuna - Elche CF
España LaLiga · 2026-12-06 08:00 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:51:24.058Z · 644 mercados  
Hora Bogotá 08:00 · pool leído 2026-12-06T06:14:51.272Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 5. Esperado: local 4.35, visitante 4.95, **total 9.3** (local 4.8 a favor / 4.4 en contra; visitante 5.5 / 3.9).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo 48/29/23; guion: domina local. Remates: Osasuna hace 15,0 y concede 12,7; Elche hace 14,5 y concede 14,3 (esperado 14,65 contra 13,6). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 47,5 %, visitante 55,0 %; xG a favor local 1,4 / visitante 1,3. | = / ligero local | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Elche hace 5,5 (alto) y Osasuna concede 4,4; Osasuna hace 4,8 y Elche concede 3,9. Osasuna viene bajando: 7,3 totales en los últimos 3 contra 9,2. | = | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,85; 4 de 5 directos acabaron empatados (criterio: partido cerrado). | = | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | 14.º contra 19.º (16 y 11 pts): diferencia moderada. | = | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | LaLiga R15; Elche 19.º de 20 (zona baja) necesita puntos: el que necesita ganar empuja. Notas: importancia «normal», decisivo False, derbi False. | + para el visitante | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | España LaLiga; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Mateo Busquets Ferrer: 5,0 tarjetas por partido, 0,3 rojas, 6 penales en 20. Sin dato de córners. | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 5. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: [{"tipo": "tarjetas_mas_que", "linea": 3.5, "cuota": 1.35}, {"tipo": "goles_mas", "linea": 1.5, "cuota": 1.39}]; domina «local», ritmo «None». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | Menos | 5,5 | 1,53 | 7/10 | 8/10 | 4/5 | 4,35 | 1,15 | 62,6 % | -4,2 % | ninguna | **media** |
| visitante | Más | 2,5 | 1,33 | 7/10 | 9/10 | 4/5 | 4,95 | 2,45 | 71,7 % | -4,6 % | ninguna | **sólida** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners local · Menos 5,5 @ 1,53 → **media**
- **A favor (dato):** Osasuna esperado 4,35 (+1,15); L7 V8; 4 de 5 directos; Osasuna bajando.
- **En contra / límites:** Colchón corto (1,15) para una cuota de 1,53; Osasuna hace 4,8 de promedio y es el ligero favorito en casa; Elche necesitado puede dejar la pelota y defender, lo que sube los córners del local; p del modelo .626.
- **Veredicto:** media (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Osasuna ≤ 5 córners» (las líneas de equipo se califican a mano con el resultado).

### Córners visitante · Más 2,5 @ 1,33 → **sólida**
- **A favor (dato):** Elche esperado 4,95 (hace 5,5; Osasuna concede 4,4); necesita 3; Elche ≥ 3 en 9 de 10; Osasuna concede ≥ 3 en 7 de 10; 4 de 5 directos; el Elche necesita ganar.
- **En contra / límites:** 7 en el local (mínimo): Osasuna dejó a su rival en ≤ 2 en 3 de 10; el EV es −4,6 % (p del modelo .717 contra .752 del precio).
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Elche ≥ 3 córners» (las líneas de equipo se califican a mano con el resultado).

**Una sola pata de córners por combo (familias distintas):** estas líneas son de la misma familia y están correlacionadas; en el mini BB entra una.

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 4,0 | @1,05 · col +5,3 · L10 V10 · D 5/5 ✓ | @11,75 · col -5,3 · L0 V0 · D 0/5 |
| 4,5 | @1,05 · col +4,8 · L10 V10 · D 5/5 ✓ | @8,75 · col -4,8 · L0 V0 · D 0/5 |
| 5,0 | @1,11 · col +4,3 · L9 V10 · D 4/5 ✓ | @8,75 · col -4,3 · L0 V0 · D 0/5 |
| 5,5 | @1,11 · col +3,8 · L9 V10 · D 4/5 ✓ | @5,80 · col -3,8 · L1 V0 · D 1/5 |
| 6,0 | @1,24 · col +3,3 · L8 V6 · D 4/5 | @5,80 · col -3,3 · L1 V0 · D 1/5 |
| 6,5 | @1,24 · col +2,8 · L8 V6 · D 4/5 | @3,75 · col -2,8 · L2 V4 · D 1/5 |
| 7,0 | @1,45 · col +2,3 · L8 V5 · D 4/5 | @3,75 · col -2,3 · L2 V4 · D 1/5 |
| 7,5 | @1,45 · col +1,8 · L8 V5 · D 4/5 | @2,60 · col -1,8 · L2 V5 · D 1/5 |
| 8,0 | @1,82 · col +1,3 · L6 V4 · D 4/5 | @2,60 · col -1,3 · L2 V5 · D 1/5 |
| 8,5 | @1,82 · col +0,8 · L6 V4 · D 4/5 | @1,93 · col -0,8 · L4 V6 · D 1/5 |
| 9,0 | @2,37 · col +0,3 · L6 V4 · D 3/5 | @1,93 · col -0,3 · L4 V6 · D 1/5 |
| 9,5 | @2,37 · col -0,2 · L6 V4 · D 3/5 | @1,55 · col +0,2 · L4 V6 · D 2/5 |
| 10,0 | @3,25 · col -0,7 · L4 V3 · D 3/5 | @1,55 · col +0,7 · L4 V6 · D 2/5 |
| 10,5 | @3,25 · col -1,2 · L4 V3 · D 3/5 | @1,31 · col +1,2 · L6 V7 · D 2/5 |
| 11,0 | @4,55 · col -1,7 · L1 V3 · D 1/5 | @1,31 · col +1,7 · L6 V7 · D 2/5 |
| 11,5 | @4,55 · col -2,2 · L1 V3 · D 1/5 | @1,18 · col +2,2 · L9 V7 · D 4/5 ✓ |
| 12,0 | @6,20 · col -2,7 · L0 V3 · D 1/5 | @1,18 · col +2,7 · L9 V7 · D 4/5 ✓ |
| 12,5 | @6,20 · col -3,2 · L0 V3 · D 1/5 | @1,10 · col +3,2 · L10 V7 · D 4/5 ✓ |
| 13,0 | @8,25 · col -3,7 · L0 V2 · D 0/5 | @1,10 · col +3,7 · L10 V7 · D 4/5 ✓ |
| 13,5 | @8,25 · col -4,2 · L0 V2 · D 0/5 | @1,05 · col +4,2 · L10 V8 · D 5/5 ✓ |
| 14,0 | @10,50 · col -4,7 · L0 V2 · D 0/5 | @1,05 · col +4,7 · L10 V8 · D 5/5 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,03 · col +2,9 · L10 V8 · D 5/5 ✓ | @10,00 · col -2,9 · L0 V2 · D 0/5 |
| 2,5 | @1,12 · col +1,9 · L9 V6 · D 3/5 | @5,60 · col -1,9 · L1 V4 · D 2/5 |
| 3,5 | @1,32 · col +0,8 · L9 V4 · D 2/5 | @3,25 · col -0,8 · L1 V6 · D 3/5 |
| 4,5 | @1,70 · col -0,1 · L5 V4 · D 1/5 | @2,07 · col +0,1 · L5 V6 · D 4/5 |
| 5,5 | @2,40 · col -1,1 · L3 V2 · D 1/5 | @1,53 · col +1,1 · L7 V8 · D 4/5 ✓ |
| 6,5 | @3,55 · col -2,1 · L2 V2 · D 1/5 | @1,27 · col +2,1 · L8 V8 · D 4/5 ✓ |
| 7,5 | @5,40 · col -3,1 · L0 V2 · D 1/5 | @1,13 · col +3,1 · L10 V8 · D 4/5 ✓ |
| 8,5 | @7,90 · col -4,2 · L0 V1 · D 1/5 | @1,06 · col +4,2 · L10 V9 · D 4/5 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,10 · col +3,5 · L7 V9 · D 5/5 ✓ | @6,10 · col -3,5 · L3 V1 · D 0/5 |
| 2,5 | @1,32 · col +2,5 · L7 V9 · D 4/5 ✓ | @3,20 · col -2,5 · L3 V1 · D 1/5 |
| 3,5 | @1,78 · col +1,4 · L7 V7 · D 3/5 ✓ | @1,95 · col -1,4 · L3 V3 · D 2/5 |
| 4,5 | @2,65 · col +0,5 · L4 V7 · D 3/5 | @1,45 · col -0,5 · L6 V3 · D 2/5 |
| 5,5 | @4,25 · col -0,6 · L4 V4 · D 3/5 | @1,20 · col +0,6 · L6 V6 · D 2/5 |
| 6,5 | @6,80 · col -1,6 · L3 V3 · D 3/5 | @1,08 · col +1,6 · L7 V7 · D 2/5 ✓ |
| 7,5 | @10,00 · col -2,5 · L2 V3 · D 1/5 | @1,03 · col +2,5 · L8 V7 · D 4/5 ✓ |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **visitante · Más 2,5** — sólida. Predicción: texto «Elche ≥ 3 córners».
- Predicción de córners que ya hay en `notas/ca-osasuna-elche-cf.json`: ninguna. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
