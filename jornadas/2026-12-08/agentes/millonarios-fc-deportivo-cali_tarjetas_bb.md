# Tarjetas BB · Millonarios FC – Deportivo Cali (8-dic, 20:15)

Fuentes: ficha `ficha_millonarios-fc-deportivo-cali.json` (Sofascore/Flashscore, 10 + 10 + 6 directos, **solo amarillas**), `informes/..._resultado.json` (modelo; **no usó el árbitro**: lo leyó «sin dato»), `arbitros/` (Sofascore carrera completa, leído 19:30), `onces_oficiales_1935.md` (once OFICIAL), catálogo BB `bb/catalogo_1924.json` (leído 19:24 Bogotá). Cuotas = catálogo; el precio real del combo (`mc-leg`) no lo he leído.

Límites: Betano cuenta puntos (amarilla 1, roja 2); la serie queda por debajo si hubo rojas. Árbitro = promedios de TODA su carrera (no solo esta liga), sin faltas ni penales. Sin estadística por tiempo (1T) y sin serie de rojas: esas líneas no tienen X de 10. «Ambos con N» y «más que» salen de series separadas por equipo; la dependencia entre equipos no está modelada. Una serie trae un partido de 20 tarjetas (Millonarios 9 – América 11) que infla las medias: mediana total de Millonarios 6, de Cali 7.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`, punto por punto)
1. **Árbitro** — Ortiz Novoa: 5,74 amarillas + 0,40 rojas (0,11 dobles amarillas) por partido, 103 partidos, carrera completa. En puntos ≈ 5,74 + 2·0,40 = **6,5**, justo en la línea total 6,5. Neutro (no empuja ni a Más ni a Menos); queda por debajo de los 7,45 de la ficha (solo amarillas). Confianza media: n alto pero no es solo liga.
2. **Qué se juegan** — a favor: cuadrangular B, fecha 6/6; Millonarios (8 pts) necesita ganar para ir a la final; Cali (3 pts) ya sin opción. No es derbi. Tensión local alta; el visitante sin nada en juego (en contra de que Cali suba su total).
3. **Estilo** — Millonarios favorito (modelo 66 %): el favorito comete menos faltas (en contra de Más). Cali 4-2-3-1 con Dinenno solo: bloque medio, contra → faltas tácticas de Cali para cortar y de Millonarios al perder balón (a favor leve). Posesión/centros: sin dato (`estilo.hay=false`).
4. **Marcador** — modelo: ritmo «cerrado», goles ≈ 2,2–2,5; cerrado y tardío trae tarjetas; una goleada de Millonarios las baja (66 % favorito). Mixto.
5. **Faltas esperadas** (ficha) — 25,6 total (Millonarios 13,3 a favor, Cali 12,5): justo bajo el umbral 26. Neutral-ligero a favor. (El catálogo no trae líneas de faltas.)
6. **Directos** — 6 partidos: totales 6, 10, 4, 5, 7, 13 → media 7,5; >6,5 en 3 de 6. Neutro.
7. **Regularidad** — ninguna línea de tarjetas cumple 7 de 10 en ambos (ver tabla). Más cerca: Millonarios Más 2.5 (6 y 8).
8. **Nivel europeo ×1,04** — no aplica (liga colombiana).

## Once oficial y tarjetas
- Millonarios sale con su mejor once (entran Ureña, Estupiñán, Contreras, Cuadrado, Arias; 5 de 11 cambios): va por el partido, no rota → **a favor** de intensidad y de Millonarios Más 2.5; **sin efecto medible** sobre el total (no hay historial de tarjetas por jugador leído).
- Cali sin ausentes, 4-2-3-1 con Dinenno solo → bloque medio y contra: **leve a favor** de tarjetas de Cali por faltas tácticas; en contra: Cali no tiene nada en juego.

## Tabla de líneas de tarjetas con cuota ≥ 1,50 (catálogo 19:24)
Esperado = ficha (solo amarillas). Colchón = esperado − línea (Más) / línea − esperado (Menos). «X de n» = veces que se dio la línea (local = serie de Millonarios; visitante = serie de Cali; en líneas de equipo: propia del equipo / lo que concede el rival, como en la ficha). p = modelo (sin árbitro); EV = p·cuota − 1.

| Línea | Cuota | Esperado | Colchón | Local | Visit. | Directos | Cumple | p / EV | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| Millonarios Más 2.5 | 1,57 | 3,95 | +1,45 | 6 de 10 | 8 de 10 | 4 de 6 | no (6) | 0,647 / +1,6 % | **La mejor del partido**: colchón grande, contexto a favor, once completo. Falta 1 para cumplir; el 9 del partido de 20 tarjetas pesa (sin él, 5 de 9). |
| Total Más 6.5 | 1,75 | 7,45 | +0,95 | 4 de 10 | 6 de 10 | 3 de 6 | no | 0,580 / +1,5 % | Intermedia: contexto y modelo a favor, regularidad y árbitro (6,5 pts) neutros. |
| Total Menos 6.5 | 2,00 | 7,45 | −0,95 | 6 de 10 | 4 de 10 | 3 de 6 | no | 0,420 / −16 % | En contra (colchón y contexto). |
| Cali Más 3.5 | 1,75 | 3,50 | 0,0 | 4 de 10 | 3 de 10 | 2 de 6 | no | 0,570 / −0,2 % | Sin respaldo en series (Cali recibe 2,9 por partido); solo el modelo y las faltas tácticas lo apoyan. |
| Cali Menos 3.5 | 2,00 | 3,50 | 0,0 | 6 de 10 | 7 de 10 | 4 de 6 | no (6) | 0,430 / −14 % | Series a favor, precio y modelo en contra; Cali sin nada en juego. Cerca de cumplir. |
| Millonarios Menos 2.5 | 2,32 | 3,95 | −1,45 | 4 de 10 | 2 de 10 | 2 de 6 | no | 0,353 / −18 % | En contra. |
| 1T Más 2.5 | 2,05 | — | — | sin dato por tiempo | | | — | 0,460 / −5,7 % | Modelo 1T = 2,47 vs línea 2,5: moneda al aire. Sin estadística de 1T. |
| 1T Menos 2.5 | 1,72 | — | — | sin dato por tiempo | | | — | 0,540 / −7,1 % | Ídem. |
| Hándicap Millonarios +0.5 (≥ Cali) | 2,00 | 3,95 vs 3,50 | +0,45 | 5 de 10 (Mill ≥ rival) | 8 de 10 (Cali ≤ rival) | 4 de 6 | no (5) | 0,469 / −6 % | Series de Cali favorables (recibe pocas); Millonarios solo 5. |
| Hándicap Cali −0.5 (Cali > Millonarios) = «más tarjetas Cali» | 1,75 | 3,50 vs 3,95 | −0,45 | 5 de 10 (rivales de Mill > Mill) | 2 de 10 (Cali > rival) | 2 de 6 | no | 0,531 / −7 % | **Modelo (Cali 4,07 vs Mill 3,35) y series (Mill 3,95 vs Cali 3,50) se contradicen.** Sin respaldo claro. |
| Más tarjetas: Millonarios | 3,15 | | | 4 de 10 (Mill > rival) | 5 de 10 (Cali < rival) | 3 de 6 | no | 0,281 / −12 % | Sin respaldo. |
| Más tarjetas: empate | 5,10 | | | 1 de 10 | 3 de 10 | 1 de 6 | no | 0,188 / −4 % | Lotería. |
| Rojas Más 0.5 | 2,45 | árbitro 0,40 (0,51 con dobles) | | sin serie | | | sin dato | árbitro: P(≥1) ≈ 33–40 % → EV −19 % a −2 % | Sin ventaja; alto riesgo. |
| Rojas Menos 0.5 | 1,52 | | | sin serie | | | sin dato | árbitro: P(0) ≈ 60–67 % vs 66 % del precio → EV −9 % a +2 % | Sin ventaja: Ortiz pita rojas con frecuencia (0,40/partido). |
| Rojas Más 1.5 | 8,00 | | | | | | | — | No es pata de BB razonable. |
| Millonarios roja Sí / Cali roja Sí | 4,35 / 3,55 | | | sin serie | | | sin dato | — | Sin dato por equipo; no recomendada. |

Fuera del piso 1,50 (no sirven como pata): Ambos 1+ Sí 1,05; Ambos 2+ Sí **1,29** (Millonarios propias ≥2: 8 de 10, Cali ≥2: 8 de 10; modelo 0,79 vs 0,75 del precio, EV +2 %); roja No 1,19 / 1,27; Rojas Menos 1.5 1,06.

«Ambos con N»: N=2 es la única con precio útil y cuota <1,50. «Ambos con 3+» no se ofrece. Dependencia: con 8 y 8 de 10 sueltos, un 64 % independiente frente a 79 % del modelo (el modelo supone mucha cola común: partido caliente).

## Lectura (3 líneas)
Los mejores respaldos: (1) **Millonarios Más 2.5 @1,57** (colchón +1,45, rival concede ≥3 en 8 de 10, necesita ganar, once completo, EV ≈ 0; le falta 1 de 10 para cumplir); (2) **Total Más 6.5 @1,75** (colchón +0,95, EV +1,5 %, pero árbitro en 6,5 puntos y X de 10 de 4 y 6; incluye puntos de rojas); (3) como tercera pata de cuota ≥1,50 solo hay 1T/rojas/handicap, sin respaldo estadístico. Millonarios Más 2.5 y Total Más 6.5 están muy correlacionadas: Betano bajará el precio BB si las combinas.
Cuidado con el contexto «favorito comete menos faltas / goleada baja tarjetas»: el modelo da 66 % a Millonarios.

## Predicción comprobable para el guion (Millonarios–Cali)
«Millonarios recibe ≥ 3 puntos de tarjeta (cuota 1,57) y el total del partido supera 6,5 puntos (1,75); sin roja directa lo más probable (≈ 60 %).» Se califica con tarjetas finales en puntos (amarilla 1, roja 2). Confianza media-baja: ninguna línea cumple el 7 de 10.
