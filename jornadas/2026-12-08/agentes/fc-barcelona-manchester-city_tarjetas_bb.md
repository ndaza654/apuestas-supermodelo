# Tarjetas y faltas para BB Boost · FC Barcelona – Manchester City (Champions, 15:00 Bogotá, 8-dic-2026)

Fuentes: `fichas/ficha_fc-barcelona-manchester-city.json` (tarjetas: Barcelona n 10, City n 9; directos 0), `informes/..._resultado.json` (medias y p del modelo), `betano/fc-barcelona-manchester-city.json` (lectura 8-dic 02:12 UTC; 578 mercados), `arbitros/` (ValueStats, leído 7-dic ~23:31), `notas/` y `contexto/`. Onces: solo PROBABLES (Sofascore 7-dic noche); el oficial de este partido no estaba leído (`onces_oficiales_1200.md` solo cubre los de 12:45).

**Límites.** (1) Betano cuenta en puntos (amarilla 1, roja 2); la serie de la ficha solo trae amarillas y queda por debajo si hubo rojas (en líneas ajustadas como Más 3,5 importa). (2) No hay estadística de árbitro más allá de ValueStats (amarillas/rojas/faltas/penales por temporada y competición); no se inventa nada más. (3) Las líneas de 1T no tienen estadística por tiempo (ficha: «sin estadística por tiempo en la muestra»): solo modelo y contexto. (4) El catálogo Bet Builder de este partido NO está leído (`bb/catalogo_1150.json` solo trae Viking y Villarreal): no sé si Betano deja combinar estas patas ni cuál es el precio real `mc-leg`; el producto de cuotas es solo orientativo (Betano baja el precio cuando las patas se parecen, y tarjetas total + faltas total + tarjetas de un equipo son el mismo guion). (5) Dependencia entre equipos no modelada en la ficha.

## Lectura de tarjetas (regla del 25-nov: ficha `estrategias/tarjetas_faltas.md`, punto por punto)
| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro primero | Turpin: 163 partidos, 3,38 amarillas y 0,15 rojas (todo el historial). Últimos 20 (22-abr→5-dic-26): 3,30 amarillas + 0,05 rojas = 3,35 tarjetas, ≈3,4 puntos; superó 3,5 en 35 %, 4,5 en 25 %, 5,5 en 15 %; local 1,5 y visitante 1,8 amarillas. Champions: 26/27 3 partidos 4,67; 25/26 9 partidos 4,33 (2 rojas); 24/25 8 partidos 2,25; 23/24 6 partidos 4,67 → 26 partidos, 3,81 por partido (últimos 12: 4,4 amarillas, ≈4,75 puntos con rojas). Penales 0,55. Faltas CL 23,4 (25/26) y 26,3 (26/27). | **En contra de Más ≥ 4,5**; **mixto en Más 3,5** (muestra general lo desmiente, Champions reciente lo respalda). El ValueStats general (3,38) es el más bajo de la jornada. Confianza media (20 recientes, 12 de CL reciente). Sin dato de H/A de faltas. |
| 2 | Qué se juegan | Champions fecha 6: Barcelona 4.º (12 pts), City 8.º (10 pts), ambos en top 8; City necesita ganar, a Barcelona le sirve el empate; decisivo, no derbi. | **A favor** (más tensión, faltas tácticas de Barcelona para cortar contragolpes). |
| 3 | Estilo / favorito | `contexto.estilo` vacío (sin posesión ni presión recolectadas); el favorito es Barcelona (modelo 49-22-29). Faltas: Barcelona 11,8 a favor y 12,4 en contra; City 9,8 y 15,7 en contra. | **Sin dato** de estilo. Regla «el favorito comete menos faltas»: en contra de faltas Más de Barcelona; City concede muchas (15,7). |
| 4 | Marcador | Modelo: goles esperados ≈ 3,9 y guion «abierto»; Barcelona 49 %. Partidos abiertos con goleada traen menos tarjetas (tipster). | **En contra** (leve) de Más altas; a favor de Menos 4,5/5,5 (cuotas bajas). |
| 5 | Faltas esperadas | Ficha 24,85 (13,75 + 11,1); modelo 23,2; Betano 22,5. Umbral de la ficha: ≥ 26 sube, ≤ 21 baja. | **Neutro** (entre 21 y 26; algo sobre la línea). |
| 6 | Directos | `ficha.h2h` sin datos (n 0). | **Sin dato.** |
| 7 | Regularidad | Total Más 3,5: L 7 de 10, V 6 de 9 (no cumple); Más 2,5: 8 de 10 y 7 de 9 (cumple, pero @1,40); total medio Barcelona 4,7 y City 4,56 por partido (amarillas de ambos equipos). | **Parcial**: solo las cuotas < 1,50 cumplen. |
| 8 | Nivel europeo | Puntos ≈ amarillas × 1,04 y faltas × 1,06 (tipster sin verificar): esperado 4,63 → ≈ 4,8 puntos. | Sin verificar; no cambia la lectura. |

## Tabla de líneas (cuota Betano ≥ 1,50 = elegibles a BB Boost; X de n = veces que se cumplió la línea; L = Barcelona, V = City)
| Línea | Lado | Cuota | Esperado | Colchón | L / V / D | Cumple 7/10 | p modelo · EV | Nota |
|---|---|---|---|---|---|---|---|---|
| Tarjetas total 3,5 | Más | 1,90 | 4,63 | +1,1 | 7/10 · 6/9 · D n/d | No (V 6) | .526 · 0,0 % | Turpin mixto; modelo medias 3,91 (con contexto ×1,10) |
| Tarjetas total 3,5 | Menos | 1,85 | 4,63 | −1,1 | 3/10 · 3/9 | No | .474 · −12,4 % | |
| Tarjetas total 4,5 | Más | 2,75 | 4,63 | +0,1 | 5/10 · 3/9 | No | .351 · −3,5 % | Turpin 25 % |
| Tarjetas total 2,5 | Menos | 2,80 | 4,63 | −2,1 | 2/10 · 2/9 | No | .287 · −19,7 % | |
| Tarjetas total 2,5 | Más | 1,40 | 4,63 | +2,1 | 8/10 · 7/9 | Sí | — | < 1,50, no sirve de pata BB; sí para el guion |
| Tarjetas City 1,5 | Más | 1,57 | 2,28 | +0,8 | 6/10 · 4/9 | No | .636 · −0,2 % | City propias ≥ 2: 4 de 9; Barcelona concede ≥ 2: 6 de 10 |
| Tarjetas City 1,5 | Menos | 2,32 | 2,28 | −0,8 | 4/10 · 5/9 | No | .364 · −15,5 % | |
| Tarjetas City 2,5 | Más | 2,65 | 2,28 | −0,2 | 6/10 · 2/9 | No | .359 · −4,9 % | |
| Tarjetas Barcelona 1,5 | Más | 1,90 | 2,34 | +0,8 | 5/10 · 7/9 | No | .513 · −2,6 % | |
| Tarjetas Barcelona 1,5 | Menos | 1,85 | 2,34 | −0,8 | 5/10 · 2/9 | No | .487 · −9,9 % | |
| Tarjetas Barcelona 2,5 | Más | 3,60 | 2,34 | −0,2 | 3/10 · 7/9 | No | .251 · −9,6 % | |
| 1T total 1,5 | Más / Menos | 2,40 / 1,53 | — | — | sin estadística por tiempo | n/d | .388 / .613 · −7,0 % / −6,3 % | solo modelo (media 1T 1,34) |
| 1T total 0,5 | Menos | 2,82 | — | — | sin estadística por tiempo | n/d | .290 · −18,3 % | (Más 0,5 @1,40 < 1,50) |
| Faltas total 22,5 | Más | 1,90 | 24,85 | +2,4 | 7/10 · 5/10 | No (V 5) | .533 · +1,3 % | Turpin faltas CL 23,4 / 26,3 |
| Faltas total 22,5 | Menos | 1,83 | 24,85 | −2,4 | 3/10 · 5/10 | No | .467 · −14,6 % | |
| Faltas Barcelona 11,5 | Más / Menos | 2,05 / 1,72 | 13,75 | +2,2 / −2,2 | 5/10 · 8/10 ; 5/10 · 2/10 | No | .478 / .522 | favorito comete menos |
| Faltas City 11,5 | Más / Menos | 2,00 / 1,75 | 11,1 | −0,4 / +0,4 | 4/10 · 3/10 ; 6/10 · 7/10 | No (Menos: 6 y 7) | .494 / .506 | |
| Ambos con 2+ tarjetas | Sí / No | 2,60 / 1,45 | 2,34 y 2,28 | — | Barcelona ≥ 2: 5/10; City ≥ 2: 4/9 | No | .370 / .630 · −3,8 % / −8,7 % | «No» < 1,50 |
| Ambos con 1+ tarjetas | Sí | 1,34 | — | — | Barcelona ≥ 1: 9/10; City ≥ 1: 7/9 | No (City 7/9 = 78 %, cumple por proporción) | — | < 1,50; «No» 3,10 p .249 |

Ambos con N: conteo propio por equipo (nº de partidos donde el equipo recibió ≥ N): N=1 9/10 y 7/9; N=2 5/10 y 4/9; N=3 3/10 y 2/9. Dependencia entre equipos no modelada.

**Equipo con más tarjetas (Betano mas_que tarjetas):** Barcelona 3,05 · empate 3,65 · City 2,00. Series (Barcelona estrictamente más que su rival 3/10; City: rivales de City con más que City 5/9; tomando el promedio de los dos lados): Barcelona ≈ 43 %, City ≈ 36 %, empate ≈ 22 %. Con esas frecuencias crudas p·cuota−1 = +31 % Barcelona, −28 % City, −21 % empate; **es dato de series diferentes rivales, no probabilidad**, y el contexto (City necesita ganar) y el precio (City 2,00) dicen lo contrario. Solo informativo; no entra a BB (no se sabe si Betano lo permite combinar).

## Las 3 mejores patas de tarjetas/faltas (cuota ≥ 1,50) para este partido
1. **Tarjetas total Más 3,5 @1,90** — L 7/10, V 6/9 (no cumple por 1), colchón +1,1, modelo .526. A favor: decisivo y City debe ganar (contexto), Turpin en Champions reciente 4,4 amarillas y ≈ 4,75 puntos. En contra: Turpin pasó 3,5 solo en 35 % de sus últimos 20; goles esperados ≈ 3,9 (partido abierto); serie por debajo si hubo rojas (ayuda a Más: los puntos reales ≥ amarillas).
2. **Faltas total Más 22,5 @1,90** — L 7/10, V 5/10 (no cumple), colchón +2,4 (el más alto de las tres), modelo .533 (EV +1,3 %). A favor: esperado 24,85; Turpin en Champions 23,4 y 26,3 faltas. En contra: Barcelona favorito y con balón (menos faltas), partido abierto; V solo 5 de 10.
3. **Tarjetas City Más 1,5 @1,57** — L 6/10, V 4/9 (no cumple), colchón +0,8, modelo .636. A favor: City debe ganar y recibe lo de visitante (Turpin visitantes 1,8 amarillas contra 1,5 locales); Barcelona concede ≥ 2 en 6 de 10. En contra: City propias ≥ 2 en solo 4 de 9 (media 1,67). Alternativa de la misma cuota/familia: Barcelona Más 1,5 @1,90 (5/10 · 7/9).

Conjuntos (bb_conjunto, últimos 10, todas las patas a la vez): tarjetas total Más 3,5 + faltas total Más 22,5 → Barcelona 6/10, City 4/9; + City Más 1,5 → 6/10 y 3/9. Facilidad, no probabilidad.

## Conclusión para el BB Boost
- **Ninguna pata de tarjetas/faltas ≥ 1,50 cumple el 7 de 10 en ambos equipos.** Las que cumplen (Más 2,5 @1,40; local Más 0,5 @1,20) no llegan a 1,50. Con la regla del 25-nov (menos de 2 de 3 patas con «cumple» = no recomendado), un combo hecho solo de tarjetas/faltas de este partido sale **no recomendado por regularidad**; el contexto (decisivo, City debe ganar) lo respalda a medias, el árbitro no lo respalda en la muestra general.
- Si el usuario insiste en una pata de tarjetas, la más sostenible es **Más 3,5 @1,90** (colchón +1,1; solo falla V 6 de 9); faltas Más 22,5 como segunda con precio real por leer. Las tres comparten guion (partido caliente): Betano recortará el precio y caen juntas si Turpin reparte 2–3.
- Predicción comprobable para el `guion` (ya está «tarjetas total Más 2,5 @1,40»): total de puntos de tarjetas ≥ 4 (Más 3,5) con City recibiendo ≥ 2; se falla si Turpin termina con ≤ 3.
