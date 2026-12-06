# Lectura de córners — Atlético Madrid - Real Betis Balompié
España LaLiga · 2026-12-06 15:00 · cuotas leídas: Cuotas de Betano leídas 2026-12-06T02:52:04.382Z · 621 mercados  
Hora Bogotá 15:00 · pool leído 2026-12-06T06:14:50.499Z · agente córners, 6-dic-2026, para «mini BB cuota 3» (3 patas de familias distintas, 1,30–1,55 por pata, sin boost). Fuentes: ficha (Sofascore, 10 + directos), contexto, notas, árbitros (ValueStats), cand3 (Betano).

**Muestra córners:** local 10, visitante 10, directos 6. Esperado: local 4.4, visitante 5.2, **total 9.6** (local 5.1 a favor / 4.1 en contra; visitante 6.3 / 3.7).

**Cómo leer L / V:** en líneas de equipo, L y V son «de 10 partidos, en cuántos se cumplió la línea»: en la línea del local, L = córners propios del local y V = córners que concede el visitante; en la del visitante, L = lo que concede el local y V = los propios del visitante; en el total, cada equipo con sus partidos. D = directos (n pequeño). ✓ = ≥ 7 de 10 en los dos.

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Guion de notas: domina local, ritmo cerrado; modelo da al Atlético 62 %. Pero los remates esperados NO confirman el dominio local (Betis 16,35 contra Atlético 13,95; Betis hace 18,3 por partido contra 14,2 del Atlético). Lectura mixta: el dominio local es de tabla y modelo, no de remates ni de posesión (ver abajo). Posesión media de sus últimos 10 (sin ajustar por rival; ficha «Estilo de juego»): local 51,3 %, visitante 57,7 %; xG a favor local 1,6 / visitante 1,4. | = / sin dato de posesión | modelo de repo + ficha (dato); criterio tipster sin verificar |
| 2 | Estilo de ataque (bandas, centros, laterales/extremos) | Sin dato de centros ni de toques en el área (no recolectados). Lo único medido del estilo es posesión, xG, remates y córners (puntos 1 y 3). No se infiere estilo de banda. | sin dato | centros: pendiente de recolección |
| 3 | Qué concede el rival | Los dos conceden poco: Atlético concede 4,1 y Betis 3,7. El Betis genera más córners (6,3) que el Atlético (5,1). | =  | ficha (dato); ajuste por nivel del rival: no aplicado |
| 4 | Marcador esperado y gol temprano | Goles esperados 2,3 (de los más bajos del día), ritmo «cerrado» en el guion; un gol temprano del Atlético (favorito) bajaría el ritmo. | + para Menos total | ficha + guion de notas (dato); efecto del gol temprano = tipster sin verificar |
| 5 | Partido desigual | No es un partido desigual (3.º con 34 pts contra 4.º con 27 pts): se suman los esperados de ambos; no hay un dominador absoluto. | = | lección 4-nov (medición propia) + ficha |
| 6 | Alineación (laterales, extremos, cobradores, bajas) | Sin once publicado (`ficha.falta = alineaciones`): no se sabe quién juega ni hay bajas leídas. | sin dato | ficha |
| 7 | Qué se juegan | LaLiga R15, 3.º contra 4.º, sin derbi ni nada decisivo; ninguno obligado a arriesgar. Notas: importancia «normal», decisivo False, derbi False. | = | notas (dato) |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | España LaLiga; muestra de los últimos 10 de cada equipo en cualquier competición; la ficha no distingue si hubo partidos de otra liga o de otra categoría. | = | ficha |
| — | Árbitro | Adrian Cordero Vega: 4,5 tarjetas por partido en sus últimos 20, 3 penales en 20. Sin dato de córners por árbitro (ValueStats solo trae tarjetas y penales). | sin efecto medido en córners | ValueStats (dato) |
| 10 | Regularidad y directos | Ver tabla de cada línea. Directos: n = 6. | ver línea | ficha |
| 11 | Línea y cuota | EV = p·cuota − 1 informado por línea (no decide). Guion de notas previo: [{"tipo": "corners_menos", "linea": 12.0, "cuota": 1.36}, {"tipo": "goles_menos", "linea": 3.75, "cuota": 1.52}]; domina «local», ritmo «cerrado». | informativo | cand3 + notas |

**Pie de método:** los puntos 1–9 son criterios de tipsters sin resultados verificados (`corners.md`: solo el 4-nov y la medición de centros ↔ córners son propios, y esa medición es del mismo partido, no predictiva). El esperado de la ficha se infla en bandas altas (esperado 10–12 → real ≈ 9,9: `combinadas.md`, punto 7).

## Líneas de córners del pool cand3 (cumple 7 de 10 en ambos, cuota 1,30–1,55)
| Ámbito | Lado | Línea | Cuota | L | V | Directos (ficha) | Esperado | Colchón | p modelo | EV | Alerta modelo | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| total | Menos | 11,5 | 1,36 | 7/10 | 7/10 | 5/6 | 9,6 | 1,9 | 69,4 % | -5,6 % | ninguna | **media** |
| local | Menos | 7,5 | 1,35 | 9/10 | 9/10 | 5/6 | 4,4 | 3,1 | 69,9 % | -5,6 % | ninguna | **sólida** |
| visitante | Más | 2,5 | 1,35 | 7/10 | 9/10 | 5/6 | 5,2 | 2,7 | 70,5 % | -4,8 % | ninguna | **media** |

Nota: el pool de cand3 trae `directos` [0,0] en las líneas de equipo (no se calculan ahí); los directos de la tabla salen de la ficha. Todas las EV son negativas: el precio ya descuenta lo que ve el modelo (hallazgo 4–18 nov).

### Córners total · Menos 11,5 @ 1,36 → **media**
- **A favor (dato):** Esperado 9,6 (colchón +1,9); 5 de 6 directos por debajo de 11,5; Betis viene bajando (7,7 córners totales en los últimos 3 contra 10,0 de promedio); goles esperados 2,3 y ritmo cerrado.
- **En contra / límites:** Cumple justo en el mínimo (7 y 7: en 3 de 10 partidos de cada equipo hubo 12 o más); remates esperados 30,3 (criterio de tipster: muchos remates suelen traer córners); el esperado 9,6 está pegado a la línea principal de Betano (9,5), o sea el margen lo da solo que la línea 11,5 es lejana.
- **Veredicto:** media (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** `{"tipo":"corners_menos","linea":11.5}  (en notas ya hay corners_menos 12.0 @1,36)`

### Córners local · Menos 7,5 @ 1,35 → **sólida**
- **A favor (dato):** Atlético esperado 4,4 (hace 5,1; Betis concede 3,7): hay que llegar a 8 propios; pasó en 1 de 10 del Atlético y 1 de 10 de los rivales del Betis; 5 de 6 directos; ritmo cerrado y favorito que controla.
- **En contra / límites:** Si el Atlético domina de verdad (62 %) acumula córners y, si va perdiendo, empuja; la línea 7,5 de Betano coincide con una cuota baja (1,35) y el modelo da 70 % contra 74 % del precio.
- **Veredicto:** sólida (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Atlético ≤ 7 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"visitante"} (el Betis saca más córners que el Atlético) (las líneas de equipo se califican a mano con el resultado).

### Córners visitante · Más 2,5 @ 1,35 → **media**
- **A favor (dato):** Betis esperado 5,2 (hace 6,3 por partido; Atlético concede 4,1); necesita solo 3; Betis ≥ 3 en 9 de 10; 5 de 6 directos; si el Atlético se adelanta el Betis empuja.
- **En contra / límites:** El rival (Atlético) deja a su contrario en ≤ 2 córners en 3 de 10 partidos (por eso el 7 de 10); el Betis viene bajando (7,7 en los últimos 3 totales); remates esperados del Betis son los más altos de los dos, eso apoya.
- **Veredicto:** media (criterio propio: sólida = suma L+V ≥ 16, directos ≥ 2/3 (sin directos no puede ser sólida) y ningún factor de contexto en contra; media = cumple pero falla alguno de esos tres; floja = directos < 1/2 o el contexto la contradice).
- **Predicción comprobable:** texto «Betis ≥ 3 córners» (las líneas de equipo se califican a mano con el resultado).

**Una sola pata de córners por combo (familias distintas):** estas líneas son de la misma familia y están correlacionadas; en el mini BB entra una.

## Todas las líneas de córners que Betano ofrece en la ficha (ninguna se excluye)

**total**

| Línea | Más | Menos |
|---|---|---|
| 5,0 | @1,06 · col +4,6 · L10 V9 · D 6/6 ✓ | @11,00 · col -4,6 · L0 V0 · D 0/6 |
| 5,5 | @1,06 · col +4,1 · L10 V9 · D 6/6 ✓ | @8,00 · col -4,1 · L0 V1 · D 0/6 |
| 6,0 | @1,12 · col +3,6 · L8 V9 · D 6/6 ✓ | @8,00 · col -3,6 · L0 V1 · D 0/6 |
| 6,5 | @1,12 · col +3,1 · L8 V9 · D 6/6 ✓ | @5,50 · col -3,1 · L2 V1 · D 0/6 |
| 7,0 | @1,25 · col +2,6 · L6 V6 · D 5/6 | @5,50 · col -2,6 · L2 V1 · D 0/6 |
| 7,5 | @1,25 · col +2,1 · L6 V6 · D 5/6 | @3,75 · col -2,1 · L4 V4 · D 1/6 |
| 8,0 | @1,44 · col +1,6 · L4 V5 · D 4/6 | @3,75 · col -1,6 · L4 V4 · D 1/6 |
| 8,5 | @1,44 · col +1,1 · L4 V5 · D 4/6 | @2,65 · col -1,1 · L6 V5 · D 2/6 |
| 9,0 | @1,75 · col +0,6 · L3 V4 · D 4/6 | @2,65 · col -0,6 · L6 V5 · D 2/6 |
| 9,5 | @1,75 · col +0,1 · L3 V4 · D 4/6 | @2,00 · col -0,1 · L7 V6 · D 2/6 |
| 10,0 | @2,25 · col -0,4 · L3 V4 · D 2/6 | @2,00 · col +0,4 · L7 V6 · D 2/6 |
| 10,5 | @2,25 · col -0,9 · L3 V4 · D 2/6 | @1,60 · col +0,9 · L7 V6 · D 4/6 |
| 11,0 | @3,00 · col -1,4 · L3 V3 · D 1/6 | @1,60 · col +1,4 · L7 V6 · D 4/6 |
| 11,5 | @3,00 · col -1,9 · L3 V3 · D 1/6 | @1,36 · col +1,9 · L7 V7 · D 5/6 ✓ |
| 12,0 | @4,10 · col -2,4 · L2 V3 · D 1/6 | @1,36 · col +2,4 · L7 V7 · D 5/6 ✓ |
| 12,5 | @4,10 · col -2,9 · L2 V3 · D 1/6 | @1,21 · col +2,9 · L8 V7 · D 5/6 ✓ |
| 13,0 | @5,60 · col -3,4 · L1 V2 · D 0/6 | @1,21 · col +3,4 · L8 V7 · D 5/6 ✓ |
| 13,5 | @5,60 · col -3,9 · L1 V2 · D 0/6 | @1,12 · col +3,9 · L9 V8 · D 6/6 ✓ |
| 14,0 | @7,50 · col -4,4 · L1 V2 · D 0/6 | @1,12 · col +4,4 · L9 V8 · D 6/6 ✓ |
| 14,5 | @7,50 · col -4,9 · L1 V2 · D 0/6 | @1,07 · col +4,9 · L9 V8 · D 6/6 ✓ |
| 15,0 | @9,50 · col -5,4 · L1 V2 · D 0/6 | @1,07 · col +5,4 · L9 V8 · D 6/6 ✓ |
| 15,5 | @9,50 · col -5,9 · L1 V2 · D 0/6 | @1,04 · col +5,9 · L9 V8 · D 6/6 ✓ |
| 16,0 | @11,50 · col -6,4 · L0 V1 · D 0/6 | @1,04 · col +6,4 · L9 V8 · D 6/6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 2,5 | @1,05 · col +1,9 · L9 V7 · D 6/6 ✓ | @8,75 · col -1,9 · L1 V3 · D 0/6 |
| 3,5 | @1,13 · col +0,9 · L7 V3 · D 6/6 | @5,40 · col -0,9 · L3 V7 · D 0/6 |
| 4,5 | @1,30 · col -0,1 · L4 V2 · D 5/6 | @3,30 · col +0,1 · L6 V8 · D 1/6 |
| 5,5 | @1,60 · col -1,1 · L4 V2 · D 3/6 | @2,25 · col +1,1 · L6 V8 · D 3/6 |
| 6,5 | @2,12 · col -2,1 · L3 V2 · D 3/6 | @1,67 · col +2,1 · L7 V8 · D 3/6 ✓ |
| 7,5 | @3,05 · col -3,1 · L1 V1 · D 1/6 | @1,35 · col +3,1 · L9 V9 · D 5/6 ✓ |
| 8,5 | @4,40 · col -4,1 · L1 V1 · D 1/6 | @1,19 · col +4,1 · L9 V9 · D 5/6 ✓ |
| 9,5 | @6,40 · col -5,1 · L1 V0 · D 1/6 | @1,10 · col +5,1 · L9 V10 · D 5/6 ✓ |
| 10,5 | @8,75 · col -6,1 · L1 V0 · D 0/6 | @1,05 · col +6,1 · L9 V10 · D 6/6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 1,5 | @1,11 · col +3,7 · L9 V10 · D 6/6 ✓ | @5,80 · col -3,7 · L1 V0 · D 0/6 |
| 2,5 | @1,35 · col +2,7 · L7 V9 · D 5/6 ✓ | @3,05 · col -2,7 · L3 V1 · D 1/6 |
| 3,5 | @1,85 · col +1,7 · L7 V9 · D 2/6 ✓ | @1,88 · col -1,7 · L3 V1 · D 4/6 |
| 4,5 | @2,80 · col +0,7 · L4 V5 · D 1/6 | @1,40 · col -0,7 · L6 V5 · D 5/6 |
| 5,5 | @4,55 · col -0,3 · L1 V4 · D 1/6 | @1,18 · col +0,3 · L9 V6 · D 5/6 |
| 6,5 | @7,30 · col -1,3 · L1 V4 · D 0/6 | @1,07 · col +1,3 · L9 V6 · D 6/6 |

Nota: la ficha lista pares X,0 / X,5 con la misma cuota; no se verificó cómo liquida Betano la línea entera (devolución) y el pool usa la X,5. Líneas de 1T/2T: no hay estadística por tiempo, no se analizan.

**Con «cumple» y cuota 1,30–1,55 que no están en el pool:** total Menos 12,0 @1,36 (línea entera, gemela de la X,5)

## Predicción comprobable para el `guion`
- Pata de córners propuesta: **local · Menos 7,5** — sólida. Predicción: texto «Atlético ≤ 7 córners»; complemento coherente (no implicado por la línea): {"tipo":"mas_corners","equipo":"visitante"} (el Betis saca más córners que el Atlético).
- Predicción de córners que ya hay en `notas/atletico-madrid-real-betis-balompie.json`: [{"tipo": "corners_menos", "linea": 12.0, "cuota": 1.36}]. Este archivo no modifica las notas.
- `calificar_guion.py` solo califica córners del total (`corners_mas/menos` con línea) y «equipo con más córners» (`mas_corners`); las líneas de córners por equipo se califican a mano con el resultado.

## Límites de datos
- Sin centros ni toques en el área (punto 2 sin dato; la posesión y el xG sí están en la ficha, aunque `corners.md` aún los marca como pendientes); sin onces ni bajas; sin clima; directos con n pequeño; esperado de la ficha inflado en bandas altas; criterios de tipsters sin verificar; el modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678). Cumple 7 de 10 es el mínimo de la regla del usuario, no una garantía.
