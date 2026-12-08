# Tarjetas y faltas para BB Boost · Aston Villa – Paris Saint-Germain (Champions, 15:00 Bogotá, 8-dic-2026)

Fuentes: `fichas/ficha_aston-villa-paris-saint-germain.json` (tarjetas: Villa n 10, PSG n 9; directos 3), informe del modelo, `betano/…json` (lectura 8-dic 02:12 UTC), `arbitros/`, `notas/`, `contexto/`. Onces: solo PROBABLES (Sofascore 7-dic noche; ausentes Villa: Onana, Ruggeri, Mings duda; PSG: Doué, Fabián Ruiz, Kvaratskhelia); el oficial no estaba leído.

**Límites.** (1) Puntos de Betano (roja = 2) frente a amarillas de la serie: la serie queda por debajo si hubo rojas; Hernández promedia 0,4 rojas por partido en sus últimos 20 (6,1 puntos frente a 5,3 amarillas), pero en Champions 0 rojas en 14 partidos. (2) Sin estadística de árbitro más allá de ValueStats. (3) 1T sin estadística por tiempo. (4) Catálogo BB de este partido NO leído: precio real y si Betano permite combinar estas patas, sin verificar. (5) Dependencia entre equipos no modelada.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`, punto por punto)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro primero | Hernández (ESP): 131 partidos, 5,18 amarillas y 0,18 rojas. Últimos 20 (2-may→4-dic-26): 5,30 amarillas + 0,40 rojas = 5,70 tarjetas (6,1 puntos); superó 3,5 en 85 %, 4,5 en 70 %, 5,5 en 55 %. **Pero** casi todo es La Liga (26/27: 6,71; 25/26: 5,53). Champions: 26/27 3 partidos 4,67; 25/26 7 partidos 2,29; 24/25 3 partidos 2,00; 23/24 1 partido 1,00 → **14 partidos de CL, 37 amarillas, 0 rojas = 2,64 por partido** (últimos 10: 3,0). Faltas CL 21,6 y 24,7 (La Liga 24–26,6). Penales 0,50. | **A favor** en liga/general, **en contra o neutro en Champions** (el nivel europeo de ESTE árbitro es mucho más bajo que su promedio; la ficha lo exige: con < 6 partidos de ese nivel confianza baja; aquí hay 14 pero solo 3 de la temporada). Es la señal más fuerte a favor del partido y la más fácil de sobreestimar. |
| 2 | Qué se juegan | Villa 11.º (9 pts) debe ganar para asegurar repechaje; PSG 2.º (13 pts) pelea puesto directo y le sirve el empate; no derbi, no decisivo. | **A favor** (Villa necesita ganar → faltas tácticas de PSG para cortar; el Villa que ataca pierde balones). |
| 3 | Estilo / favorito | Estilo no recolectado. PSG favorito (modelo 26-24-50; mejor ataque 22 GF), 4-3-3 y presión. PSG comete 8,1 faltas por partido (la serie más baja) y recibe 12,2. | **Sin dato** de estilo; «favorito comete menos faltas» **en contra de faltas Más de PSG**; a favor de Villa recibiendo más tarjetas. |
| 4 | Marcador | Modelo goles ≈ 3,25–3,5, guion «abierto»; PSG probable goleador. | **En contra** (leve) de Más altas si PSG se adelanta pronto. |
| 5 | Faltas esperadas | Ficha 23,2 (11,95 + 11,25); modelo 21,07; Betano 20,5. | **Neutro** (entre 21 y 26; sobre la línea). |
| 6 | Directos | n 3: total tarjetas 3, 1, 1 (Villa 3/1/1, PSG 0/0/0); total Más 2,5 1 de 3; Villa recibió más tarjetas que PSG 3 de 3; PSG 0 amarillas en los tres. Faltas total Más 20,5: 1 de 3. | **En contra** de Más 1,5 total/Más 2,5 y de «PSG ≥ 1»; **a favor** de Villa recibiendo más. n 3 es pequeño. |
| 7 | Regularidad | Villa: 5,4 tarjetas totales por partido en sus partidos; PSG solo 2,78 (amarillas propias 1,0 por partido; 4 de 9 con ≥ 1). | **Villa lo respalda, PSG no**: en casi toda línea de Más falla V. |
| 8 | Nivel europeo | Puntos ≈ amarillas × 1,04 (sin verificar): esperado 4,09 → 4,25. | Sin verificar. |

## Tabla de líneas (≥ 1,50 elegibles; L = Villa, V = PSG, D = directos)
| Línea | Lado | Cuota | Esperado | Colchón | L / V / D | Cumple 7/10 | p modelo · EV | Nota |
|---|---|---|---|---|---|---|---|---|
| Tarjetas total 2,5 | Más | 1,60 | 4,09 | +1,6 | 9/10 · 4/9 · 1/3 | No (V 4) | .633 · +1,3 % | modelo media 3,41 |
| Tarjetas total 2,5 | Menos | 2,25 | 4,09 | −1,6 | 1/10 · 5/9 · 2/3 | No | .367 · −17,4 % | |
| Tarjetas total 3,5 | Más | 2,30 | 4,09 | +0,6 | 9/10 · 2/9 · 0/3 | No | .436 · +0,3 % | |
| Tarjetas total 3,5 | Menos | 1,57 | 4,09 | −0,6 | 1/10 · 7/9 · 3/3 | No (Villa 1) | .564 · −11,5 % | |
| Tarjetas total 4,5 | Más | 3,55 | 4,09 | −0,4 | 6/10 · 1/9 · 0/3 | No | .270 · −4,2 % | |
| Tarjetas total 1,5 | Más | 1,22 | 4,09 | +2,6 | 10/10 · 7/9 · 1/3 | Sí | — | < 1,50 |
| Tarjetas Villa 1,5 | Más | 1,70 | 2,24 | +0,7 | 7/10 · 6/9 · 1/3 | No (V 6, D 1/3) | .594 · +0,9 % | Villa propias ≥ 2: 7 de 10; PSG concede ≥ 2: 6 de 9 |
| Tarjetas Villa 1,5 | Menos | 2,07 | 2,24 | −0,7 | 3/10 · 3/9 · 2/3 | No | .406 · −15,9 % | |
| Tarjetas Villa 2,5 | Más | 3,05 | 2,24 | −0,3 | 6/10 · 1/9 | No | .311 · −5,1 % | |
| Tarjetas PSG 1,5 | Más | 2,32 | 1,85 | +0,3 | 8/10 · 2/9 · 0/3 | No | .412 · −4,4 % | PSG propias ≥ 2: 2 de 9 |
| Tarjetas PSG 1,5 | Menos | 1,57 | 1,85 | −0,3 | 2/10 · 7/9 · 3/3 | No (Villa 2) | .588 · −7,7 % | |
| Tarjetas PSG 0,5 | Menos | 3,30 | 1,85 | −1,4 | 0/10 · 5/9 · 3/3 | No | .236 · −22,0 % | (Más 0,5 @1,30 < 1,50) |
| 1T total 0,5 | Más | 1,50 | — | — | sin estadística por tiempo | n/d | .665 · −0,3 % | solo modelo (media 1T 1,16) |
| 1T total 1,5 | Más / Menos | 2,75 / 1,42 | — | — | sin estadística por tiempo | n/d | .335 · −7,9 % | |
| Faltas total 20,5 | Más | 1,90 | 23,2 | +2,7 | 8/10 · 6/10 · 1/3 | No (V 6, D 1/3) | .531 · +1,0 % | Hernández faltas CL 21,6–24,7; liga 24–26,6 |
| Faltas total 20,5 | Menos | 1,83 | 23,2 | −2,7 | 2/10 · 4/10 · 2/3 | No | .469 · −14,2 % | |
| Faltas Villa 10,5 | Más / Menos | 1,95 / 1,80 | 11,95 | +1,4 / −1,4 | 5/10 · 7/10 · 2/3 ; 5/10 · 3/10 · 1/3 | No | .507 / .493 | |
| Faltas PSG 9,5 | Más / Menos | 1,70 / 2,07 | 11,25 | +1,8 / −1,8 | 9/10 · 4/10 · 1/3 ; 1/10 · 6/10 · 2/3 | No | .577 / .423 · −1,9 % / −12,5 % | PSG propias 8,1; «favorito comete menos» en contra |
| Ambos con 1+ tarjetas | Sí / No | 1,47 / 2,55 | 2,24 y 1,85 | — | Villa ≥ 1: 10/10; PSG ≥ 1: 4/9 | No | .686 / .314 · +0,8 % / −19,8 % | «Sí» @1,47 < 1,50; el modelo da a PSG más que su serie |
| Ambos con 2+ tarjetas | Sí / No | 3,30 / 1,30 | — | — | Villa ≥ 2: 7/10; PSG ≥ 2: 2/9 | No | .288 · −4,9 % | «No» < 1,50 |

**Equipo con más tarjetas:** Villa 1,91 · empate 3,45 · PSG 3,45. Series: Villa estrictamente más ≈ 48 %, PSG ≈ 32 %, empate ≈ 20 % → p·cuota−1 = −8 % Villa, +9 % PSG, −31 % empate (cifras crudas, series con rivales distintos); en los 3 directos Villa tuvo más (3 de 3, PSG 0 tarjetas). Informativo.

## Las 3 mejores patas de tarjetas/faltas (cuota ≥ 1,50)
1. **Faltas total Más 20,5 @1,90** — L 8/10, V 6/10, D 1/3; esperado 23,2, colchón +2,7 (el más alto), modelo .531. A favor: Hernández en Champions 21,6–24,7 faltas, contexto (Villa debe ganar, PSG presiona). En contra: V 6 de 10, directos 1 de 3, PSG propias 8,1.
2. **Tarjetas Villa Más 1,5 @1,70** — L 7/10 (cumple), V 6/9 (no), D 1/3; colchón +0,7; modelo .594. A favor: Villa necesita ganar, propias 2,7 por partido, PSG presiona alto, directos Villa más tarjetas 3 de 3. En contra: en los directos Villa solo llegó a ≥ 2 una vez (3, 1, 1); Hernández en Champions bajo.
3. **Tarjetas total Más 2,5 @1,60** — L 9/10, V 4/9 (PSG apenas llega), D 1/3; colchón +1,6; modelo .633. A favor: Hernández (85 % > 3,5 en sus 20, 5,7 tarjetas) y el modelo. En contra: PSG propias 1,0 por partido, directos 1 de 3, Hernández en Champions 2,64.

Conjuntos (últimos 10, todas las patas a la vez): total Más 2,5 + faltas Más 20,5 → Villa 7/10, PSG 2/9; + Villa Más 1,5 → 6/10 y 1/9. **PSG casi nunca da el conjunto** (serie baja de tarjetas).

## Conclusión para el BB Boost
- **Ninguna pata de tarjetas/faltas ≥ 1,50 cumple el 7 de 10 en ambos equipos**; el problema es siempre PSG (V de 2 a 6) y los directos. El único respaldo fuerte es el árbitro y el contexto, ambos con el matiz de Champions (Hernández 2,64 por partido en 14 partidos de CL).
- Villa–PSG tiene el mejor contexto de los dos partidos para tarjetas (Villa necesita ganar, árbitro de liga alto), pero la regularidad de PSG lo contradice: partido «con contexto, sin regularidad», no «flojo»; las patas valen como pata única, no como las 3 de un combo solo de tarjetas/faltas (producto 1,90 × 1,70 × 1,60 ≈ 5,17, precio real sin leer y las 3 son el mismo guion).
- Predicción comprobable para el `guion` (que hoy no tiene predicciones): «Villa recibe más tarjetas que PSG» (Más-que Villa @1,91) y total de faltas ≥ 21 (Más 20,5); se falla si Villa no recibe más tarjetas que PSG o si el total de faltas queda ≤ 20 (su media en CL: 2,64 amarillas por partido, 14 partidos).
