# Combinadas / BB Boost · Atlético Nacional – Once Caldas (19:30 Bogotá) · agente `combinadas`
Escrito 9-dic-2026 ~17:50 Bogotá. Insumos: `estrategias/combinadas.md`, `estrategias/lectura_usuario.md`, `registro/aprendizaje_combos.json`, `onces_probables_col_1735.md` (probables, sin oficial), informes `corners_1740` y `goles_1740`, `bb/res_atletico-nacional-once-caldas.json`, series de `entradas/` y `sofascore/` (X de 10 conjunto recalculado por mí, incluye hándicap de córners, que `bb_conjunto.py` no cubre). Precios `mc-leg` y p de N1…N21 = los que dio el caller (17:25); no los releí.

## Enfoque de mercados
Betano solo da goles, resultado, BTTS, HT/FT y córners. Con cada pata ≥ 1,50 y «cumple» en ambos equipos solo hay TRES patas: córners Más 8,5 @1,50, goles Menos 2,5 @1,87, Nacional Menos 1,5 @1,95. Las tres juntas pagan 3,25 (N1): **no existe un BB Boost de 3 patas con todas «cumple»**. Para llegar a 5,00 hay que meter una pata que no cumple (hándicap Caldas +2,5, Nacional 5/10), una del equipo débil (X2, excluida por regla), una de 1T (sin serie) o una cuarta pata (regla: 4+ patas se dieron 12 %). Todo lo de abajo es el mejor compromiso, no un combo «limpio».

## Reglas del repo aplicadas
- `aprendizaje_combos.json`: 3 patas se dieron 100 de 356 (28 %), 4+ 27 de 222 (12 %); regla activa «todas las patas con cumple» (sin cumplir 51 % vs 71 % con cumplir). N9/N8 llevan 2 de 3 con «cumple» (cumple la regla del BB del 25-nov «≥ 2 de 3», **incumple la regla activa de todas**). El colchón no predice cuál pata cae.
- Familias: N9/N8 tienen dos patas de córners (Más 8,5 + hándicap) + una de goles. Solo una es «conteo Más»; el hándicap es de diferencia. No son familias distintas del todo.
- Equipo débil fuera: X2 / «Caldas o empate» (N18) queda fuera. El hándicap Caldas +2,5 NO es gol ni resultado, pero es lectura del mismo lado (Caldas aguanta): se trata como pata dudosa, no excluida.
- Guion repetido en el día: Palmeiras–Toluca (principal: córners Más 8,5 + goles local Menos 1,5 + tarjetas) y este combo comparten tesis «córners altos con pocos goles». Dos boletos de partidos distintos con la misma tesis = apuesta repetida parcial (regla 5). Máximo una «córners Más + goles Menos» por día en las sugerencias; en BB es aviso, no veto.

## Por pata (a favor / en contra / efecto del once probable)
| Pata | Cuota | X de 10 Nac · Cal · directos | A favor | En contra | Once |
|---|---|---|---|---|---|
| Córners Más 8,5 | 1,50 | 7 · 8 · 4/6 · cumple | esperado 9,85 (+1,35); Nacional necesita ganar; Caldas concede 5,3 | exactamente 1,50 (en el cupón puede salir 1,49 → deja de ser pata válida); si Nacional se adelanta pronto el ritmo baja; el modelo da .62 vs .667 que exige el precio | sin efecto / leve (sin Morelos menos centro al área; bandas intactas) |
| Hándicap córners Caldas +2,5 (no pierde por 3+) | 1,65 | 5 · 7 · 4/6 · **no cumple** | Caldas no perdió por 3+ en 7 de 10; esperado de diferencia solo +0,85; Caldas contragolpea | Nacional ganó por 3+ en 5 de 10 (10-3, 7-2, 6-3, 4-1, 9-1); en 2 de los 6 directos Nacional ganó por exactamente 3 (6-3, 4-1): la línea cae justo en el borde; 2 vías con margen ≈ 12 % (1/1,95+1/1,65 = 1,119) | a favor leve (sin 9 ni creativo, Caldas completo), pero Caldas cede la pelota (posesión 37 %) |
| Goles Menos 2,5 | 1,87 | 7 · 7 · 5/6 · cumple | cruces recientes 0-0, 1-1, 1-1, 2-2; Nacional sin Morelos; Caldas 2 goles en 5 | mercado espera 2,74 goles; necesita ganar → 2T abierto | a favor |
| Nacional Menos 1,5 goles | 1,95 | 7 · 8 · 4/6 · cumple | Nacional ≥ 2 goles solo en 3 de 10; sin 9 puro | mercado le da λ 1,82 (Más 1,5 pagaría .52); dato contra mercado 25 pts | a favor directo |
| Caldas Más 3,5 córners | 1,78 | 5 · 8 · 4/6 · no cumple | Caldas 5,3/partido; contragolpe | Nacional concede 3,7; positiva con Más 8,5 → baja el precio BB (por eso casi nunca llega a 5,00) | a favor |
| BTTS No | 1,93 | 2 · 6 · 3/6 · no cumple | — | Nacional 2 de 10 | en contra leve |

## X de 10 conjunto (recalculado; coincide con el tuyo) y directos
- N9 (Más 8,5 + hándicap + Menos 2,5): Nacional 3/10 · Caldas 4/10 (7/20 = 35 %), directos 3/6.
- N8 (… + Nacional Menos 1,5): 3 · 5 (8/20), directos 2/6. N19 (4 patas): 3 · 4, directos 2/6. N1: 5 · 6, directos 3/6.
- Pares: Más 8,5 + hándicap 3 · 6 (Nacional 3/10 con 7/10 y 5/10 por separado: se esperaría 3,5; **leve correlación negativa**: en la serie de Nacional los totales altos fueron de Nacional dominando 10-3, 7-2, 9-1, y eso rompe el hándicap). Más 8,5 + Menos 2,5: 5 · 6. Hándicap + Menos 2,5: 4 · 4.
- Es facilidad, no probabilidad: 35 % histórico contra p .167 del precio. La diferencia es que el mercado ve a Nacional dominante (1,75; λ 1,82) y los datos recientes no.

## Precio y p (EV informado, no decide)
Pago con boost = 1 + 1,25·(precio − 1); equilibrio = 1/pago.
| Combo | Precio | Producto cuotas | p | Equilibrio boost | EV con boost | stress |
|---|---|---|---|---|---|---|
| N9 | 5,30 | 4,63 | .167 | .157 | +6,5 % (sin boost −11,5 %) | .151 → −3,7 % |
| N8 | 5,90 | 4,82 (1,5·1,65·1,95) | .146 | .140 | +4,0 % | no dado |
| N19 (4) | 6,70 | — | .131 | .123 | +6,4 % | — |
| N20 | 5,30 | — | .148 | .157 | −5,6 % | — |
| N21 | 5,30 | — | .155 | .157 | −1,2 % | — |
| N18 (X2) | 7,10 | — | .125 | .116 | +7,8 % | — |
Cuestiones de lectura: (1) el precio real de N9 (5,30) es MAYOR que el producto (4,63): Betano está pagando una correlación negativa (Más 8,5 y hándicap Caldas se estorban), es decir, es menos probable que el producto, no un regalo. (2) La p del hándicap (.55) viene de la propia cuota (normalizada .542) y la de los combos «ajustada al mercado»: el EV es circular; un error de ±2 pts en la p mueve el EV de N9 entre −6 % y +19 %. Con stress ya es negativo. No hay ventaja demostrable.

## ¿El hándicap Caldas +2,5 es buena pata?
Aceptable, no buena. p honesta ≈ .55–.60 (mercado normalizado .542; frecuencia 12/20 = .60; directos 4/6; el .75 crudo del modelo lo ignoro: trata la diferencia como Poisson independiente y no ve la dispersión real). A 1,65 el equilibrio es .606, o sea EV ≈ −1 a −9 % solo. No cumple (Nacional 5/10). Es la pata que sostiene el precio ≥ 5,00 (sin ella N1 = 3,25), y es la que choca con la historia dominante del precio (Nacional favorito). Sustituirla: no hay mejor opción bajo las reglas. Caldas Más 3,5 se correlaciona positivo con Más 8,5 y el precio cae bajo 5,00 (producto 4,99); X2 es lado débil (0 de 5 en BB); BTTS No no cumple (Nacional 2/10, conjunto 1 · 5); 1T córners no tiene serie oficial. Si al releer el precio N9 baja de 5,00, no se reemplaza la pata: no se juega.

## Decisión
**Principal: N9** = córners Más 8,5 [1,50] + hándicap córners Caldas +2,5 [1,65] + goles Menos 2,5 [1,87] → 5,30, p .167 (stress .151), equilibrio con boost .157, conjunto 3/10 · 4/10, directos 3/6.
Por qué sobre N8: p más alta (.167 vs .146), la tercera pata cumple en ambos y en directos (5/6; Nacional Menos 1,5 4/6), colchón de precio mayor sobre 5,00 (0,30 vs 0,90, pero N8 baja la p), y no depende de que Nacional se quede en 1 gol (si Nacional gana 2-0 con dominio, N9 solo pierde por el hándicap; N8 pierde por dos patas).
Pata más frágil: **hándicap Caldas +2,5** (no cumple, borde de 3 córners, correlación negativa con Más 8,5). Pata de menor colchón: Más 8,5 (+1,35 en córners, pero 1,50 justo en cuota; en goles Menos 2,5 el colchón es +0,2, el menor en términos relativos). Tasa histórica del tamaño: 3 patas 28 % (100/356), pata individual 63,5 %.

**Alternativa: N8** (Más 8,5 + hándicap + Nacional Menos 1,5 [1,95] → 5,90, p .146, conjunto 3 · 5). Es una variante, no otro guion: comparte 2 de 3 patas con N9, así que si el principal cae por el hándicap o por córners, cae también. Cambia solo el caso 2-0 (gana N9, pierde N8) frente al 1-2 (gana N8, pierde N9). La regla de no repetir el mismo guion en dos boletos del mismo partido aplica: jugar solo uno, o stake dividido y contarlo como un partido. No hay alternativa de OTRO guion que cumpla las reglas: «Nacional gana con goles» (Gana 1,75 + Más 2,5 + BTTS Sí) no cumple en ninguna pata y contradice los datos (Nacional ganó 2 de 10, las dos con 4+ goles).
Descartados: N19 (4 patas; la 4.ª es casi redundante, conjunto igual 3 · 4, p cae a .131), N20/N21 (EV negativo y patas que no cumplen: Caldas Más 3,5; BTTS No), N18 (X2, equipo débil), N1 (3,25: no es BB Boost).

## Escenarios que rompen N9
1. **Nacional domina y gana 2-0 o 3-1 con 8-3 / 9-2 en córners** (el guion del mercado: 54 % gana): córners Más ✓, hándicap ✗ (margen ≥ 3), goles Menos 2,5 ✓ en 2-0 y ✗ en 3-1 → cae por 1 o 2 patas.
2. **Gol temprano de Nacional y el partido se cierra** (1-0 / 2-0, 5-7 córners totales): Más 8,5 ✗ (total ≤ 8), el resto ✓. Cae por una pata (la más típica: 5 de 10 en Nacional y 4 de 10 en Caldas se quedaron en 9–10 o menos con partidos de 5–8).
3. **Partido abierto, 2-1 / 1-2 / 2-2 con 12+ córners**: goles Menos 2,5 ✗, córners ✓, hándicap depende del dominador.
Caen juntas: hándicap y Más 8,5 se estorban entre sí (rara vez las dos se dan con dominio claro); Menos 2,5 se cae junto con Más 8,5 solo en partido abierto. Pata redundante en N9: ninguna (el hándicap añade precio, no seguridad). En N8 sí hay solape (Menos 2,5 y Nacional Menos 1,5 comparten casi toda la serie).

## Línea una unidad más segura (regla combinadas.md 5)
Córners Más 8,5 → Más 7,5: no ofrecida en el catálogo leído (la mínima es 8,5; Más 9,5 es más exigente). Goles Menos 2,5 → Menos 3,5 @1,35 (cumple 7/9, bajo 1,50: sale del BB). Hándicap Caldas +2,5 → +3,5: no ofrecido. Es decir, no hay versión «más segura» válida para BB Boost.

## Qué cambiaría el once oficial (≈ 18:30)
- Aparece Morelos, Cardona o Campuzano en Nacional: Nacional tiene más control y goles → en contra de Menos 2,5, Nacional Menos 1,5 y del hándicap (Nacional gana el territorio); se reevalúa y probablemente se descarta.
- Caldas sin Barrios, Quiñones o Jefry Zapata (el contragolpe): hándicap Caldas +2,5 y Más 8,5 pierden respaldo.
- Laterales o extremos de Nacional distintos (Reyes, Román, Moreno, Sarmiento): menos córners → Más 8,5 en riesgo.
- Once igual al probable: nada cambia; se relee `mc-leg` (Más 8,5 debe seguir ≥ 1,50 y el total ≥ 5,00).
- Límite: sin historial de jugadores de Nacional no sé si las bajas ya estaban en los últimos 10, así que el «a favor» del once puede estar ya contado en el 7 de 10.

## Qué no pude evaluar
Precio `mc-leg` y p de los combos con hándicap (los tomé del caller; el `res_*.json` es anterior y no incluye el hándicap: su 3-patas Más 8,5 + Menos 2,5 + Nacional Menos 1,5 + BTTS No daba 4,45); stress de N8 y N19; posesión/centros por jugador y quién cobra los córners; goles/córners por tiempo; efecto real de las bajas en los últimos 10; registro en `bb_boost_resumen.json` (`bb_ficha.py completar/validar`) y `conjunto` en el JSON: pendiente del caller, con hándicap y «sin_modelo: p del hándicap = calibración a la cuota».
