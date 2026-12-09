# Tarjetas con ONCES OFICIALES · Palmeiras SP – Deportivo Toluca FC (Copa Intercontinental, 09-dic 12:00 Bogotá)

Rehecho tras `onces_oficiales_1055.md` (Sofascore `confirmed=true` 10:50–10:55 + captura Flashscore 10:48). Complementa `palmeiras-toluca_tarjetas.md` (que usaba el once probable).
Fuentes: `estrategias/tarjetas_faltas.md` (leída), `fichas/ficha_palmeiras-sp-deportivo-toluca-fc.json` (`tarjetas`, `contexto`), `sofascore/palmeiras-sp-deportivo-toluca-fc.json` (forma por partido: posesión, faltas, y/r, `stats_1t`), `arbitros/palmeiras-sp-deportivo-toluca-fc.json` (ValueStats 8-dic ~21:28), `informes/..._resultado.json` (modelo: 2,20 + 2,79 = 4,99 tarjetas), `bb/catalogo_0955.json` (Betano 09:55, **una sola lectura; no existe catalogo_1058**).

## Límites
- Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha son amarillas. En la forma de Sofascore hay rojas: Palmeiras 3 en 10 partidos (Grêmio 1+1, Vasco 1-nov rival 1); Toluca 5 en 10 (Pachuca, Monterrey, América x2, San Luis). Mariani: 4,03 am + 0,14 rojas pp (145 partidos); últimos 20: 3,75 + 0,30 = 4,35 pts. Las series quedan por DEBAJO de los puntos reales.
- Toluca: solo 8 partidos con tarjetas (2 de Liga MX sin dato de amarillas). «6 de 8» no es «6 de 10».
- Directos: `h2h` vacío. Árbitro: sin estadística por equipo ni por tiempo (solo promedios; Mariani local 1,80 / visitante 1,95 amarillas).
- 1T: la ficha dice «sin estadística por tiempo», pero el crudo de Sofascore SÍ trae `stats_1t` por partido; las cifras de 1T de abajo las calculé yo de ahí (n 10 / n 8), no están en la ficha ni en el modelo. Las medias por tiempo del árbitro no existen.
- «Dominó / defendió bajo» = posesión del partido ≥ 54 % / ≤ 48 % en la forma de Sofascore; n de 3–4 por grupo: **son indicios, no regla**. El modelo (`medias`) no se recalculó con el once oficial: sus 2,20 / 2,79 son del probable.
- Mi Poisson independiente (abajo) no es el modelo ni está validado; sirve para ver el orden de magnitud. No se modeló la dependencia entre equipos.
- Cuotas de 09:55; releer con `mc-leg` (cada pata debe seguir ≥ 1,50).

## Qué cambia el once oficial (para tarjetas)
- Palmeiras igual al probable (3-4-2-1, favorito 1,91, con la pelota). Toluca pasa del 5-3-2 probable a un 5-4-1 con un solo punta (Paulinho), bloque bajo, y entran Helinho/Vega para el contragolpe; salen Angulo, Guzmán, Díaz, Viñas.
- Lectura: Toluca defiende (más faltas tácticas, más entradas, más protesta) y Palmeiras domina (el favorito comete menos faltas, punto 3 de la ficha). Eso empuja las tarjetas de Toluca hacia arriba y las de Palmeiras hacia abajo; el total cambia poco. Un bloque cerrado de 5 atrás también baja las faltas de ataque de Toluca, pero la sanción ocurre al defender.

## Lectura de tarjetas (ficha `tarjetas_faltas.md`, punto por punto, con el once oficial)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro primero | Mariani 4,35 pts (últimos 20), 4,31 (145); >3,5 tarjetas 55 %, >4,5 40 %, >5,5 25 %; visitante 1,95 vs local 1,80; Champions 3,00–3,71 am pp | En contra de Más 4,5 y de Toluca Más 2,5; neutral para «Toluca más tarjetas» (1,95 visitante > 1,80 local, mínimo); confianza media. Sin dato del árbitro por mitad |
| 2 | Qué se juegan | Eliminatoria a partido único, importancia alta, sin derbi; ambos «necesitan ganar» (bandera por regla, no leída de prensa) | A favor (tensión), sin cambio por el once |
| 3 | Estilo | Oficial: Toluca 5-4-1 bloque bajo; Palmeiras domina. Forma Palmeiras (n 10): con pos ≥ 54 % (4 partidos) cometió 13,0 faltas y recibió 1,75 amarillas, rival 4,5; con pos ≤ 48 % (4 partidos) 18,5 faltas y 4,75 am propias. Forma Toluca: con pos ≤ 48 % (3 partidos, todos fuera de su estilo) 17 faltas y 4,0 am propias; con pos ≥ 59 % (4 con dato) 2,5 am propias | **A favor de Toluca más/Toluca Más; en contra de Palmeiras Más.** Muestras 3–4 |
| 4 | Marcador | Cerrado/tardío = más; goleada = menos. Bloque bajo de Toluca + «1T cerrado, se abre en el 2T» del contexto | Leve a favor (tarjetas tardías); si Palmeiras abre pronto y golea, en contra |
| 5 | Faltas esperadas | Ficha 25,75 (13,75 + 12,0); modelo 24,16 | Neutral (el once mueve las faltas de un equipo al otro, no el total) |
| 6 | Rivalidad / directos | `h2h` vacío; no derbi | Sin dato |
| 7 | Regularidad ≥ 7 de 10 | Ver tabla | Solo «Ambos 2+» cumple (7/10 y 7/8); ninguna línea de equipo cumple en los dos |
| 8 | Nivel europeo | Clubes no europeos; el árbitro sí | No aplica |

## Palmeiras: dominó vs defendió (forma, n 10, `sofascore`; [tarjetas propias, rival])
- Dominó (pos ≥ 54 %): Estudiantes [4,5], Chapecoense [1,3], Remo [0,4], Vasco 1-nov [2,6] → propias ≥ 2 en 2 de 4; el rival recibió más en **4 de 4**; total ≥ 5 en 2 de 4.
- Defendió/sufrió (pos ≤ 48 %): Grêmio [6,4], Flamengo [4,2], Cruzeiro [4,4], Vasco 8-nov [5,5] → propias ≥ 2 en 4 de 4; el rival recibió más en 0 de 4; total ≥ 5 en 4 de 4.
- Intermedios (50–51 %): Coritiba [1,1], Santos [4,3].
- Lectura: Palmeiras cobra tarjetas sobre todo cuando no manda. Hoy se espera que mande contra un 5-4-1: Palmeiras Más 1,5 queda **en contra** (p ≈ 0,52–0,57 con 1,8–1,9 de media frente a 0,645 que exige el 1,55).

## Toluca: defendió vs dominó (forma, n 8–10)
- Con poca posesión (≤ 48 %): Cruz Azul 5-dic [2,3], Cruz Azul 2-dic [5,3], América [5,5]: propias 4,0 de media; totales 5, 8, 10 (3 de 3 ≥ 5). Propias ≥ 3 en 2 de 3.
- Con mucha posesión (≥ 59 %, con dato): Atlas [2,1], Pachuca [4,3], Monterrey [1,7], León [3,3]: propias 2,5; ≥ 3 en 2 de 4. (Tijuana 76 % y San Luis 71 %: sin dato de amarillas.)
- Lectura: refuerza (n pequeño) que Toluca recibe más cuando no tiene la pelota. Hoy sí defiende: **a favor** de Toluca Más 2,5, «Toluca más tarjetas» y Toluca 1T.

## 1T (calculado del crudo `stats_1t`; amarillas por tiempo, rojas aparte)
- Toluca ≥ 1 amarilla en 1T: propio 6 de 8 (media 0,875); el rival de Palmeiras ≥ 1 en 1T en 9 de 10 (media 1,7). Palmeiras 1T ≥ 1: propio 6 de 10 (0,9 de media); Toluca concede ≥ 1 en 5 de 8. 1T total ≥ 2: partidos de Palmeiras 8 de 10; de Toluca 4 de 8.
- Mi Poisson (medias 0,6–1,3): Toluca ≥ 1 en 1T entre 0,45 y 0,73 (central ≈ 0,62 frente a 0,654 que exige 1,53). El árbitro no da split por tiempo; tarjetas tempranas por tensión de una eliminatoria + Toluca defendiendo son el argumento, no un dato.

## Tabla por línea (cuota 09:55, ≥ 1,50; L = Palmeiras, V = Toluca; «cumple» = ≥ 7 en ambos con n ≥ 7; «efecto oficial»)
| Línea | Lado | Cuota | Esperado ficha / modelo | Colchón ficha / modelo | L | V | D | Cumple | p aprox. con el once (Poisson, no modelo) → EV | Efecto oficial |
|---|---|---|---|---|---|---|---|---|---|---|
| **Toluca 1T 0,5** | Más | 1,53 | sin esp. de la ficha | n/a (1T) | 9 de 10 (Palmeiras concede) | 6 de 8 | — | No (V 6/8) | 0,45–0,73, central ≈ 0,62 → ≈ −5 % | A favor |
| **Equipo con más tarjetas** | Toluca | 1,82 | modelo 2,79 vs 2,20 | n/a | 4 de 10 (rival > propio) | 4 de 8 (propio > rival) | — | No | 0,51 (2,79 v 2,20), 0,53 (2,5 v 1,8), 0,60 (3,0 v 1,9) → de −7 % a +10 % | A favor (dominó 4/4 rival > propio) |
| Hándicap Toluca −0,5 | | 1,82 | = lo anterior (misma selección: estrictamente más) | | idem | idem | — | No | idem | A favor |
| **Toluca 2,5** | Más | 1,87 | 3,35 / 2,79 | +0,85 / +0,29 | 8 de 10 (Palmeiras concede) | 4 de 8 | — | No | 0,38–0,58 (central ≈ 0,50) → ≈ −7 % | A favor, pero árbitro en contra |
| Ambos reciben 2+ | Sí | 1,90 | cada uno ≥ 2 | n/a | 7 de 10 | 7 de 8 | — | **Sí** | 0,38–0,50 (Poisson) frente a 0,526; empírico 12 de 18 (67 %) → −5 % a −27 % | Mixto: sube Toluca, baja Palmeiras (≥ 2 en 2 de 4 cuando domina) |
| Total | Más 4,5 | 1,87 | 6,53 / 4,99 | +2,03 / +0,49 | 7 de 10 | 6 de 8 | — | No (V) | 0,41–0,56 (árbitro 4,35 → 0,43) → ≈ −10 % | Sin efecto neto |
| Palmeiras 1,5 | Más | 1,55 | 3,17 / 2,20 | +1,67 / +0,70 | 7 de 10 | 6 de 8 | — | No (V) | 0,52–0,57 → −19 % a −12 % | **En contra** |
| Hándicap Palmeiras +0,5 | | 1,93 | | | 6 de 10 | 4 de 8 | — | No | 0,40–0,56 → peor que el precio | En contra |
| Palmeiras 1T 0,5 | Más | 1,78 | sin dato de ficha | | propio 6 de 10 | Toluca concede 5 de 8 | — | No | ≈ 0,55–0,60 vs 0,56 exige | En contra leve (domina) |
| 1T total 1,5 | Más | 1,90 | | | 8 de 10 | 4 de 8 | — | No | ≈ 0,49 (modelo) | Neutral |
| Palmeiras 1,5 / Toluca 2,5 / total / 1T | Menos | 1,6–2,4 | | | 2–3 de 10 | 2–4 de 8 | — | No | — | Toluca Menos 2,5 (1,87) y Total Menos 4,5 (1,87) EN CONTRA del once y de la ficha |
| Ambos 1 tarjeta Sí | | 1,18 | | | 9/10 | 8/8 | | Sí | — | < 1,50, no sirve de pata |
| Rojas | | 4,20 / 5,80 / 7,30 | | | sin serie en la ficha; en forma Sofascore 0,30 y 0,50 por partido | | | sin dato | — | Lotería |

«Ambos con N» y «más que»: calculados de la serie por equipo; dependencia entre equipos no modelada. El EV (p·cuota−1) se informa, no decide; ninguna línea se excluyó por colchón.

## Las 3 mejores patas de tarjetas con el once oficial (una sola pata de tarjetas por combo; son alternativas del mismo hueco)
1. **Toluca 1T Más 0,5 @1,53** — mejor X de n entre las que sirven (rival de Palmeiras ≥ 1 en 1T 9/10; Toluca 6/8), el once la favorece (bloque bajo y presión del favorito desde el pitazo). Debilidad: cuota pegada al 1,50 mínimo (relectura puede dejarla en 1,50 o menos), no cumple por n 8, p central ≈ precio, dato de 1T solo del crudo de Sofascore.
2. **Toluca con más tarjetas @1,82 (= hándicap −0,5)** — el once lo empuja a favor (Palmeiras con la pelota recibió más tarjetas que el rival 4 de 4 cuando dominó; Toluca recibió más cuando defendió); Mariani visitante 1,95 > local 1,80. Debilidad: 4 de 10 y 4 de 8, empate 4,25 (el empate pierde), ≈ moneda con ligera ventaja.
3. **Toluca Más 2,5 @1,87** — Toluca ≥ 3 en 2 de 3 cuando defendió; Palmeiras concede ≥ 3 en 8 de 10. En contra: Toluca 4 de 8 y el árbitro (1,95 am pp). Alternativa formal: **Ambos 2+ Sí @1,90**, la única que cumple 7/10 y 7/8, pero el once baja la mitad de Palmeiras y mi chequeo la deja por debajo del precio.
Fuera: Palmeiras Más 1,5 (la pata del BB anterior; el once la contradice), Total Más 4,5 como pata de apoyo (neutral; árbitro), Menos de cualquier línea de Toluca.

## Predicción comprobable para el `guion`
- Toluca recibe más puntos de tarjeta que Palmeiras (puntos Betano, incluidas rojas); Palmeiras ≤ 2 amarillas.
- Toluca ≥ 1 amarilla en el 1T (minuto de incidentes: Sofascore `/event/17415984/incidents`).
- Total en 4–6 puntos (4,35 del árbitro); no se predice ≥ 7.
- Revisar en balance: puntos por equipo y por tiempo; si Palmeiras abrió el marcador pronto (cae el total).
