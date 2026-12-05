# Tarjetas para el BB Boost — Deportivo Cali (L) – América de Cali (V) · clásico vallecaucano · 5-dic-2026 19:00 Bogotá

Elaborado ~17:40 Bogotá. Cuotas: catálogo Bet Builder de Betano 17:05 (`bb/contexto_bb_1710.md`). Series: Sofascore (últimos 10 de cada equipo + 6 directos, leída la noche del 4-dic; «y» = amarillas). Modelo: `informes/deportivo-cali-america-de-cali_resultado.json` (p calculadas con las cuotas del 4-dic; **varias cuotas se movieron**: total Más 7,5 de 2,05 a 1,75 y Menos 1,72 a 2,00; Cali 3,5 de 2,07/1,70 a 1,82/1,93; América pasó de la línea 3,5 a **4,5**; 1T 1,93/1,82 a 1,75/2,00. El EV de abajo usa p del modelo × cuota actual; la causa del movimiento no se leyó).
No se excluye ninguna línea de Betano por colchón.

## Límites que se declaran (léelos primero)
1. **Puntos vs amarillas:** Betano cuenta amarilla 1, roja 2 (doble amarilla = roja); las series solo traen amarillas. Árbitro Ulloa Angulo: en 47 partidos de Primera A Finalización, 15 rojas + 9 dobles (0,51 expulsiones/partido; 0,32 rojas directas ≈ +0,64 puntos por partido); en sus 108 partidos totales 23 + 12 (0,32/partido). Las dobles ya están como 2 amarillas en la serie; si Betano las cuenta 1+2, hasta +0,2 más. Las líneas Más quedan mejor que la serie; las Menos peor. «≈» = estimación mía (observado ± partidos de borde × probabilidad de roja directa ≈ 25 % por partido, ≈ 16 % por equipo), no medición.
2. **Sin 1T en la ficha:** la serie 1T sale de `sofascore/…stats_1t.y` (Cali n = 10; América n = 8, sin 1T en 2 partidos de Copa Colombia).
3. **Árbitro de Sofascore (ValueStats no cubre Colombia);** en la mañana figuraba «sin anunciar». **Onces probables** (oficiales ≈ 18:00). Sin historial de jugadores (pedido del 4-dic 20:29): **no se sabe quién cobra cada falta**; no se inventa.
4. **Error por corregir (no lo toqué: solo escribo este archivo):** `notas/` y `contexto/` traen `derbi=false`; es el clásico vallecaucano. El factor «derbi» no está en el contexto automático; lo apliqué a mano.
5. Dependencia entre equipos no modelada. Criterios de tipsters sin verificar. Muestras por sede de 5 partidos: pistas.

## 1. Lectura de tarjetas (punto por punto)
| # | Punto | Dato leído | Lectura | Origen |
|---|---|---|---|---|
| 1 | Árbitro primero | Ulloa: 5,7 amarillas/partido (618 en 108); en Primera A Finalización 6,3 (295 en 47) y **11 penales** en 47 (0,23/partido, alto); expulsiones 0,51/partido en Finalización (0,32 en el total). Los equipos: Cali 6,8 y América 7,5 amarillas por partido | **A favor de Menos 7,5**: 6,3 + ≈0,6 por rojas ≈ 6,9 puntos < línea. Los penales y las rojas altas son riesgo de cola | Dato Sofascore; regla = tipster |
| 2 | Qué se juegan | Cuadrangular B, fecha 5 de 6: Cali 4.º con 2 pts (necesita ganar), América 3.º con 5; solo el líder (Mill, 8) pasa. Clásico del Valle | **A favor de Más** (decisivo + derbi: tensión, protestas). Matiz: el último clásico (24-nov) fue 3+3 = 6 amarillas y el de la 7-nov 4+4 = 8 | Dato (contexto, corregido); efecto = tipster sin verificar |
| 3 | Estilo | 4-2-3-1 los dos. Posesión: América 54,1 %, Cali 51,9 %. Faltas a favor: Cali 12,2, América 10,6. América con 4 bajas (Murillo, Quiñones, Mina, Bertel). **Medios de choque / laterales que corren detrás: sin dato** | América tiene más la pelota pero comete menos faltas (10,6) que Cali (12,2); **sin dato de jugadores**: no se puede decir quién marca a quién | Dato de equipo |
| 4 | Marcador | Modelo: Cali 40 %, X 32 %, Am 28 %; goles esperados 1,9; guion «parejo, cerrado» | Partido cerrado y de pocos goles: tipster dice **más tarjetas tardías**; pocos goles ≠ pocas tarjetas | Tipster sin verificar |
| 5 | Faltas esperadas | **21,6** (Cali 11,2, América 10,4) | **A favor de Menos** (≤ 21 baja tarjetas): el umbral bajo casi exacto | Dato ficha; umbral = tipster |
| 6 | Directos / rivalidad | 6 con estadística, totales 6, 8, 3, 10, 12, 7 (**media 7,7**; 3 de 6 > 7,5, 4 de 6 > 6,5). América recibió más tarjetas que Cali en 4 de 6 y Cali **0 de 6** (2 empates). 1T: 4, 1, 1, 4, 8, 2 | **A favor de Más** (rivalidad) y de «América recibe más» | Dato, n = 6 |
| 7 | Regularidad | Total 7,5: Menos 7 y 6 de 10 (no cumple por uno), Más 3 y 4. **América Menos 4,5: 7 y 7 (cumple)** | Mixta; ver tabla | Dato + regla 7 de 10 |
| 8 | Nivel europeo (×1,04) | No aplica | Sin dato | tipster |
| + | **Sede (n = 5 cada una)** | **América de visita: propias 5,2** (11, 5, 0, 7, 3; incluye el 11 del 27-nov) y concede 5,6 (total 10,8 con un 20 y un 12); en casa 1,8. Cali en casa: propias 2,8, concede 4,4 (total 7,2). Sede-ajustado: Cali ≈ 4,2, América ≈ 4,8, **total ≈ 9,0** (sin el partido de 20: ≈ 7,9) | **En contra del Menos** y del «América Menos 4,5» (de visita 2/5). Promedio mixto (7,15) esconde esto | Dato, n pequeño, con un valor extremo |
| + | Movimiento de cuota | Total Más 7,5 pasó de 2,05 a 1,75 entre la lectura del 4-dic noche y las 17:05 | El mercado se movió hacia Más; causa no leída | Dato de cuotas |

Balance honesto: **hay señales en los dos sentidos y la línea total es cara o cruz** (7 y 6 de 10 en Menos sin cumplir; sede, derbi, directos y precio hacia Más; árbitro y faltas esperadas hacia Menos).

## 2. Tabla de líneas de tarjetas del BB (cuotas 17:05)
L = últimos 10 de Cali, V = últimos 10 de América (cualquier sede; amarillas), D = directos (n = 6). «≈pts» = estimación con rojas. Esperado (ficha): Cali 3,4, América 3,75, total 7,15; modelo con contexto 3,63 / 4,16 / 7,79 (sin contexto 7,47; implícito Betano 7,41). Colchón en amarillas; en puntos el esperado sube ≈ 0,6.

| Línea | Cuota | Esperado | Colchón (amar.) | L | V | D | Cumple | p modelo / EV |
|---|---|---|---|---|---|---|---|---|
| **Total Más 7,5** | 1,75 | 7,15 (≈7,8 pts; sede ≈ 9,0) | −0,35 (≈+0,3) | 3 de 10 (≈4) | 4 de 10 (≈4,5) | 3 de 6 | No | 49,7 % / −13,0 % |
| **Total Menos 7,5** | 2,00 | 7,15 | +0,35 (≈−0,3) | 7 de 10 (≈5,8) | 6 de 10 (≈5,5) | 3 de 6 | No | 50,3 % / +0,6 % |
| **Cali Más 3,5** | 1,82 | 3,4 | −0,1 | 3 de 10 | 5 de 10 | 3 de 6 | No | 48,0 % / −12,7 % |
| **Cali Menos 3,5** | 1,93 | 3,4 | +0,1 | 7 de 10 | 5 de 10 | 3 de 6 | No | 52,0 % / +0,4 % |
| **América Más 4,5** | 2,12 | 3,75 | −0,75 | 3 de 10 | 3 de 10 | 2 de 6 | No | ≈ 40 % (Poisson de la media del modelo 4,16; no modelado a 4,5) / ≈ −15 % |
| **América Menos 4,5** | 1,67 | 3,75 | +0,75 (≈+0,2 pts) | **7 de 10** (≈6,2) | **7 de 10** (≈6,5) | 4 de 6 | **Sí (en amarillas)** | ≈ 60 % / ≈ 0 % (cálculo mío) |
| **1T Más 2,5** | 1,75 | 2,65 (modelo 2,52) | +0,15 | 7 de 10 | 2 de 8 | 3 de 6 | No | 48,0 % / −16,0 % |
| **1T Menos 2,5** | 2,00 | 2,65 | −0,15 | 3 de 10 | 6 de 8 | 3 de 6 | No | 52,0 % / +4,0 % |
| Ambos reciben tarjeta Sí | 1,025 | — | — | 9 de 10 | 8 de 10 | 6 de 6 | **Sí** (9 y 8) | 96 % / ≈ 0 % — **<1,50: no entra** |
| Ambos reciben 2+ Sí | 1,17 | — | — | 7 de 10 | 5 de 10 | 5 de 6 | No | 82,1 % / −3,9 % — **<1,50** |
| Ambos reciben 2+ No | 4,65 | — | — | 3 de 10 | 5 de 10 | 1 de 6 | No | 17,9 % / −16,7 % |
| Más tarjetas: Cali | 2,85 | | | 2 de 10* | 4 de 10* | 0 de 6 | No | 31,1 % / −11,5 % |
| Más tarjetas: América (= hándicap Am −0,5) | 1,85 | | | 5 de 10* | 3 de 10* | **4 de 6** | No | 50,1 % / −7,3 % |
| Más tarjetas: empate | 5,40 | | | 3 de 10* | 3 de 10* | 2 de 6 | No | 18,8 % / +1,7 % |
| Hándicap Cali +0,5 (Cali ≥ Am) | 1,90 | | | 5 de 10* | 7 de 10* | 2 de 6 | No | 49,9 % / −5,2 % |
| Rojas Más 0,5 | 2,12 | sin serie por equipo | — | sin dato | sin dato | sin dato | n/d | 32–40 % (Ulloa 0,32–0,51 exp/partido) / −32 % a −15 % |
| Rojas Menos 0,5 | 1,67 | | | sin dato | sin dato | sin dato | n/d | 60–68 % / 0 % a +14 % |

*Orientadas a la selección (L = en los 10 de Cali, V = en los 10 de América). «Ambos reciben tarjeta Sí» cumple (9 y 8), pero la cuota 1,025 no sirve en el BB.

## 3. Las 3 mejores patas de tarjetas (cuota ≥ 1,50)
Una sola línea de tarjetas totales (7,5), y la única que cumple 7+7 es **América Menos 4,5**. Elegí el lado Menos por regularidad y árbitro, **sabiendo que sede, derbi, directos y precio apuntan al Más**.
1. **América Menos 4,5 @1,67** — cumple 7 y 7 de 10 (amarillas), directos 4/6, p ≈ 60 % (mía, no del modelo). Riesgos: de visita 2 de 5 ≤ 4,5; una roja de América (≈ 16 %) la rompe (≈ 6/10 en puntos). *Más segura:* Menos 5,5 (L 7, V 8; **no ofrecida**).
2. **Total Menos 7,5 @2,00** — p 50 % (modelo 50,3 %), EV ≈ 0; 7 y 6 de 10 (no cumple por uno), ≈ 6 y 5,5 en puntos; árbitro ≈ 6,9 puntos y faltas esperadas 21,6 la apoyan; sede (≈ 9,0 o 7,9), derbi y la cuota que cayó a 1,75 en Más la contradicen. *Más segura:* Menos 8,5 (L 9, V 7; **no ofrecida**). Nota de diseño: **Cali Menos 3,5 + América Menos 4,5 implican total ≤ 7** → el total Menos 7,5 es redundante con las dos de equipo; no gastes tres patas en la misma idea.
3. **Rojas Menos 0,5 @1,67** — p ≈ 60–68 % según el árbitro (Finalización 0,51 vs total 0,32 exp/partido); precio justo. Sin serie por equipo. En derbi el riesgo de roja sube; es lo que más puede hundir un Menos de tarjetas (una roja = +2). **Alternativa a la 3.ª: Cali Menos 3,5 @1,93** (7 y 5 de 10, p 52 %, directos 3/6; no cumple por V = 5; *más segura* 4,5: L 9, V 6, no ofrecida).

**Si el guion del BB es «clásico caliente»:** Total Más 7,5 @1,75 (3/4 de 10, ≈ 4 y 4,5 en puntos, sede ≈ 9,0), América con más tarjetas @1,85 (directos 4 de 6 y Cali 0 de 6; modelo 50,1 %) y 1T Más 2,5 @1,75 (Cali 7/10, América 2/8). No cumple ninguna; el modelo da EV negativo en las tres a los precios actuales. Más tarjetas ganó 63 % (n 88) en tu historial; y el 1-dic tarjetas Más quedaron por debajo.

**Apoyo 1,30–1,49:** ninguna línea de tarjetas del BB cae en ese rango (Ambos 2+ Sí 1,17 y Ambos Sí 1,025 son < 1,30 y < 1,50).

## 4. Predicción comprobable para el guion
«**Clásico con total ≤ 7 puntos de tarjeta (amarilla 1, roja 2), América ≤ 4 puntos y ninguna expulsión**» (Menos 7,5 @2,00; Menos 4,5 de América @1,67; Rojas Menos 0,5 @1,67; las tres ≥ 1,35). Falla con un total ≥ 8 o cualquier roja (una roja directa ya suma 2). Es una lectura de pocas faltas (21,6 esperadas) y árbitro de 6,3; la contraria (derbi duro, ≥ 8) es igual de posible.
