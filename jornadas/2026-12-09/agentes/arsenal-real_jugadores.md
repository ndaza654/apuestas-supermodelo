# Lectura de jugadores · Arsenal FC – Real Madrid (Champions, 9-dic 15:00 Bogotá)
Agente `jugadores`. Hecho el 9-dic ≈ 14:00 Bogotá. Sin commit.

## Fuentes y horas (qué se leyó)
- **Once OFICIAL:** Sofascore `confirmed=true`, leído 13:53 Bogotá (`onces_oficiales_arsenal_realmadrid_1353.md`). Madrid sin Vinícius Jr. (banca) ni Rüdiger (banca); Konaté, Diomande y Güler/Bellingham/Mbappé arriba; Arsenal con Konsa por Saliba.
- **Historial por jugador:** `jugadores_sofascore/arsenal-fc-real-madrid.json` (guardado con el once PROBABLE del 8-dic; 22 jugadores; filas = [mid, fecha, min, remates, al_arco, goles, asist, amarillas, rojas, faltas, entradas_ganadas, atajadas, entradas_total, faltas_recibidas, centros, xA, rating], la más reciente primero; solo partidos JUGADOS, incluidos cameos de pocos minutos).
- **Cuotas:** (a) catálogo Bet Builder `bb/catalogo_ars_1352.json`, leído 13:52 Bogotá; (b) lectura Betano completa del 8-dic 21:18 Bogotá (`betano/arsenal-fc-real-madrid.json`, base de la ficha). **No se pudo releer nada con mc-leg desde aquí (sin navegador).**
- **Equipos en el once con historial:** 19 de 22. Con historial: Raya, Timber, Gabriel, Hincapié, Lewis-Skelly, Rice, Madueke, Ødegaard, Tzolis, Gyökeres (Arsenal); Courtois, Valverde, Huijsen, Cucurella, Tchouaméni, Camavinga, Güler, Bellingham, Mbappé (Madrid). **SIN historial (sus líneas NO se recomiendan): Konsa (Arsenal), Konaté y Diomande (Madrid).** Konaté ni aparece en el catálogo de Betano. Saliba tiene 1 sola aparición (banca, irrelevante). Vinícius (7 apariciones) y Rüdiger (5) están en la banca: no se usan; si Vinícius entra de cambio, sus líneas valen solo si juega (no contar con ello).
- Muestra corta (< 10 partidos jugados): Tzolis 7, Tchouaméni 7, Rice 8, Raya 8, Hincapié 8, Lewis-Skelly 8; Madueke, Gabriel, Timber, Huijsen, Camavinga, Güler, Bellingham, Valverde, Courtois 9; Ødegaard, Gyökeres, Mbappé, Cucurella 10.

## ALERTAS de datos (leer antes de usar cuotas de la ficha)
1. **Remates, tiros al arco y atajadas de jugador (partido completo) NO están en el catálogo de las 13:52**: los mercados «Viktor Gyokeres Remates totales», «… Tiros al Arco» y «Thibaut Courtois Atajadas de Portero» vienen con 0 selecciones (formato tabla que el extractor no leyó) y no hay mercado de Raya. «Anotar en cualquier momento» también viene vacío. Las cuotas de Mbappé remates/tiros al arco, Bellingham remates, Raya y Courtois salen de la lectura del 8-dic 21:18 Bogotá: **hay que verificarlas con mc-leg antes de usarlas** (los tipos 595/596/1000115/76 sí están entre los mercados «allowed» del Bet Builder, buena señal, pero no es prueba del precio).
2. **Sí están verificadas en el catálogo (13:52):** Tackles totales por jugador (todas las escaleras), Faltas cometidas por jugador, «Recibir una tarjeta», «Jugador que anota o da una asistencia», asistencias, y las parejas «cualquiera de los jugadores…». También hay remates y tiros al arco de PRIMER TIEMPO por jugador (sin estadística por tiempo de jugador en el repo: no hay «X de 10», no se recomiendan).
3. **La cuota de «tarjeta» de jugador de la ficha/8-dic no coincide con «Recibir una tarjeta» del catálogo:** Camavinga 8,75 (ficha) contra 2,62 (catálogo); Tchouaméni 9,25 contra 2,77; Courtois 27 contra 8,0. Las parejas de tarjeta del 8-dic (Rice o Camavinga 1,72) son coherentes con el catálogo, no con la ficha. **Usar solo el catálogo** y no el `tarjeta` de la ficha.
4. Cuota de Mbappé anota-o-asiste: 1,82 (8-dic) contra 1,67 (catálogo 13:52). Se usa 1,67.
5. La ficha asume 80 min y titular 0,9 para todos; se contrastó con los minutos reales (ver notas por jugador). Además la ficha aún lista a Rüdiger y Vinícius como titulares 0,9: no lo son.

## Lectura de jugadores (puntos de `estrategias/jugadores.md`)
| Punto | Dato leído | Veredicto |
|---|---|---|
| 1. Solo once oficial/probable, con historial | Once oficial 13:53 Bogotá (Sofascore). 19 de 22 con historial (10 de 7-10 partidos). Faltan Konsa, Konaté, Diomande. | A favor para 19; sin dato para 3 (no se recomiendan) |
| 2. Esperado = tasa/90 × minutos/90 (× factor rival, tipster) | Minutos reales de los titulares: Mbappé 19-90 (media 80, 9 de 10 ≥ 83); Bellingham media 83; Cucurella 8 de 10 ≥ 81; Courtois 90 siempre. Pero **Gyökeres media 51 min** (solo 5 de 10 ≥ 68; entra y sale: 29, 85, 32, 87, 1, 27, 78, 13, 90, 68), Lewis-Skelly media 40 (cameos), Tzolis media 48, Tchouaméni/Camavinga/Güler con cambios frecuentes. Factor del rival por puesto: no existe en el repo. | A favor (Mbappé, Bellingham, Cucurella, porteros); **en contra** (Gyökeres, Tzolis, Lewis-Skelly: tasa/90 inflada por cameos); factor rival sin dato |
| 3. Qué concede el rival | Arsenal concede 11,9 remates y 3,3 tiros al arco por partido, xG en contra 1,15 (solo 4 goles en 5 de Champions); Madrid concede 10,4 y 3,5. Madrid genera 19,0 remates y 7,7 al arco; Arsenal 17,2 y 5,2. Esperado de tiros al arco con la regla de la ficha de equipo: Madrid ≈ 5,5, Arsenal ≈ 4,35. | A favor para Madrid-delanteros en volumen; en contra: Arsenal es la defensa que menos concede; sin dato por puesto |
| 4. Guion | Notas: domina «local», ritmo «abierto», sin predicciones (derivado automático, no leído de prensa). Arsenal 7.º, necesita ganar, 0G 5E 0P en sus últimos 5; Madrid 2.º, le sirve el empate. Posesión media casi igual (59,9 % / 58,9 %). Sin Vinícius ni Rüdiger: menos desborde por la banda izquierda madridista y mediocampo Tchouaméni/Camavinga/Valverde de lateral. Cucurella (lateral izq. Madrid) se cruza con Madueke (extremo derecho Arsenal); Hincapié (lateral izq. Arsenal) con Valverde/Güler. Árbitro Jablonski: 3,25 amarillas y 0,15 rojas por partido (3,5 pts). | A favor: Mbappé de único punta recibe la mayoría del volumen madridista; Cucurella defiende mucho si Arsenal empuja; en contra: Arsenal con 5 empates seguidos y Madrid sin necesidad de abrir |
| 5. Regularidad ≤ 10 jugados | Ver tabla de abajo. Solo 5 líneas con cuota ≥ 1,50 llegan a «cumple» (≥ 7 de 10 / n ≥ 7). | Mixto |
| 6. Goleador/anota (el usuario pidió anota/asiste) | Mbappé anota en 7 de 10; anota-o-asiste en 8 de 10; Mbappé o Bellingham anotan en 8 de 9 partidos. Güler y Bellingham dan asistencias 4 de 9 y 2 de 9. | A favor (Mbappé); sin validación de la «p mezcla» |

## Líneas de jugador con cuota ≥ 1,50 (solo con historial). «X de n» = veces que llegó a k en sus últimos partidos JUGADOS; «últ 7» = las 7 más recientes. Colchón = esperado − (k − 0,5), informativo.
Esperado = tasa/90 × 80 min (como la ficha, salvo que se diga lo contrario). Cumple = ≥ 7 de 10 (n ≥ 7).

### Cumplen (≥ 7 de 10) y cuota ≥ 1,50
| Jugador (once) | Línea @ cuota | Origen de la cuota | X de n | últ 7 | Esperado · colchón | Lectura (a favor / en contra) |
|---|---|---|---|---|---|---|
| Mbappé (único punta) | **Remates 4+ @2,07** | 8-dic, **verificar mc-leg** | **8 de 10** | 6 de 7 | 4,98 · +1,48 (con 88 min ≈ 5,5) | A favor: ≥ 83 min en 9 de 10; 5,6 rem/90; sin Vinícius es el centro del ataque; Madrid hace 19 remates por partido. En contra: Arsenal concede solo 11,9 remates; 3 y 3 remates en dos de sus últimos 10; 5+ @3,45 solo 5 de 10. (3+ @1,44 llegó 10 de 10 pero paga < 1,50) |
| Mbappé | **Anota o asiste @1,67** | **Catálogo 13:52 (verificada)** | **8 de 10** | 5 de 7 | — | A favor: gol o asistencia en 8 de 10 (goles 7 de 10, asistencias 3). En contra: precio implica 60 %; Arsenal con 0,9 goles concedidos por partido y mejor defensa de la fase. |
| Mbappé | Tiros al arco 2+ @1,72 | 8-dic, **verificar mc-leg** | **7 de 10** | 5 de 7 | 2,15 · +0,65 | A favor: 3 o más al arco en 5 de 10; Madrid 7,7 al arco por partido. En contra: 3+ @3,20 solo 5 de 10; Raya y Arsenal concede 3,3 al arco. |
| Mbappé | Anota @2,27 (8-dic) | 8-dic; **catálogo 13:52 vacío, verificar** | 7 de 10 | — | — | Solo si el usuario quiere goleador; cuota alta, no se ordena. |
| Cucurella (lat. izq. Madrid) | **Entradas 3+ @1,88** | **Catálogo 13:52 (verificada)** | **7 de 10** | 5 de 7 | 2,96 · +0,46 (por 90 min ≈ 3,0) | A favor: 8 de 10 partidos con ≥ 81 min; frente a Madueke (el que más 1v1 busca en Arsenal: 2,0 faltas recibidas por partido); si Arsenal empuja Madrid defiende y tackleará más. En contra: colchón corto (+0,46); su 4+ @3,15 solo 3 de 10; «entradas» de Sofascore son entradas totales y Betano puede contar distinto. |
| Bellingham (mediapunta/centro) | **Remates 2+ @1,65** | 8-dic, **verificar mc-leg** | **8 de 9** | 7 de 7 | 2,86 · +1,36 | A favor: 83 min de media; 7 de 7 recientes con 2+ remates; hay hueco por Vinícius. En contra: 3+ @2,95 solo 5 de 9; rating y remates dependen de que Madrid pase del medio campo (Arsenal presiona). |

### Cerca de cumplir o con una pata en contra (se muestran, no se descartan)
| Jugador | Línea @ cuota | X de n | últ 7 | Esperado · colchón | Nota |
|---|---|---|---|---|---|
| Hincapié (lat. izq. Arsenal, titular por Calafiori en banca) | Entradas 3+ @1,80 (catálogo ✓) | 5 de 8 | 5 de 7 | 3,59 · +1,09 | A favor: 4,0 entradas/90; tackleó 3, 3, 5, 2 en sus 4 partidos completos y 3-4 en cameos de 29 y 45 min. En contra: n 8, no cumple; Arsenal con balón (60 %) reduce entradas de laterales; si Madrid ataca por Güler/Valverde sube. |
| Madueke | Tiros al arco 1+ @1,60 (8-dic, verificar) | 5 de 9 | 5 de 7 | 0,83 · +0,33 | Extremo derecho titular; faltas recibidas 2-3 por partido; en contra: 0 al arco en 4 de 9. |
| Gyökeres | Tiros al arco 1+ @1,50 (8-dic, verificar) | 6 de 10 | 5 de 7 | 1,25 · +0,75 | Con ≥ 68 min jugados: 4 de 5 con al arco. **En contra: se va del partido pronto (media 51 min) y 6 de 10 no cumple.** Remates 3+ @1,91 solo 2 de 10; anota o asiste @2,02 (catálogo 1,98 en ficha) 4 de 10. |
| Güler | Remates 2+ @1,67 · Tiros al arco 1+ @1,85 (8-dic, verificar) | 6 de 9 · 6 de 9 | 4 de 7 · 4 de 7 | 2,67 · +1,17 / 1,39 · +0,89 | Mediapunta/derecha; 3 de sus últimos 6 con remates ≥ 2; minutos 60-90 (cambios). |
| Valverde (ahora lateral derecho) | Remates 1+ @1,53 (8-dic) | 6 de 9 | 5 de 7 | 1,34 · +0,84 | **Rol cambiado a lateral**: su historial viene de mediocampo, el dato no es comparable. |
| Ødegaard | Remates 2+ @1,70 | 5 de 10 | 4 de 7 | 1,79 · +0,29 | No cumple. |
| Raya | Atajadas 3+ @1,52 (8-dic; **catálogo: sin mercado de Raya**) | 4 de 8 | 3 de 7 | 2,17 · −0,33 | Contexto a favor: Madrid hace 7,7 tiros al arco por partido (más que cualquier rival habitual de Raya); en contra: 4 de 8 y sin precio verificable. Regla del usuario (favorito que domina → portero rival), aquí invertida: el que más al arco tira es Madrid, no Arsenal. |
| Courtois | Atajadas 3+ @1,39 (< 1,50) · 4+ @1,98 | 4+: 2 de 9 | 1 de 7 | 2,07 · −1,43 | En contra: Arsenal solo 5,2 al arco por partido; 3+ @1,39 no vale para BB (< 1,50) y 4+ solo 2 de 9. Sin pata. |
| Lewis-Skelly | Entradas 2+ @1,95 (catálogo ✓) · faltas 2+ @1,80 | 4 de 8 · 1 de 8 | 3 de 7 · 1 de 7 | 2,54 · +1,04 / 1,78 · +0,28 | Sus tasas salen de cameos (media 40 min; solo 3 partidos ≥ 60 min, 2 de ellos con 2+ entradas). Titular hoy → esperado real incierto. No cumple. |
| Tchouaméni | Entradas 3+ @1,75 (catálogo ✓) | 2 de 7 | 2 de 7 | 2,48 · −0,02 | Minutos irregulares (33, 45, 45). No cumple. |
| Camavinga | Entradas 3+ @1,50 (catálogo ✓) · faltas 2+ @1,67 | 2 de 9 · 3 de 9 | 1 de 7 · 2 de 7 | 3,25 · +0,75 / 2,44 · +0,94 | Su tasa/90 la inflan 3 partidos de 90 min (9 entradas, 5-6 faltas); mediana baja. No cumple. |

### Tarjetas de jugador (cuota del catálogo «Recibir una tarjeta»; X de n cuenta cualquier tarjeta, amarilla o roja)
| Jugador | Cuota | X de n | últ 7 | Nota |
|---|---|---|---|---|
| Tchouaméni | 2,77 | 4 de 7 (3 amarillas + 1 roja el 6-dic) | 4 de 7 | Pivote con cambios frecuentes (33, 45, 45 min); contexto: Arsenal necesita ganar → Madrid corta contragolpes con faltas tácticas; árbitro 3,25 amarillas/partido. No cumple (n 7, < 7 de 10). |
| Camavinga | 2,62 | 2 de 9 | 2 de 7 | No cumple. |
| Rice | 3,30 | 2 de 8 | 2 de 7 | No cumple. |
| Timber | 3,60 | 2 de 9 | 1 de 7 | No cumple. |
| Cucurella | 3,40 | 1 de 10 | 1 de 7 | No cumple. |
| Ødegaard | 4,00 | 0 de 10 | 0 de 7 | No cumple. |
Mbappé 5,60 (2 de 10), Courtois 8,00 (0 de 9), Gyökeres 4,90 (1 de 10). Ninguna tarjeta de jugador llega a 7 de 10; medición del repo: tarjeta de jugador +7,5 % (vigilada), sin validar. Sin historial (no se recomiendan): Konsa 5,10 y Diomande 4,00.

## Parejas «cualquiera de los jugadores…» (catálogo 13:52, verificadas)
La probabilidad real de la unión no es la suma: los jugadores del mismo equipo comparten los mismos partidos (se calcula con los partidos compartidos); los de equipos distintos no comparten historial (se usa el producto de complementos: solo orientativo).
| Pareja | Cuota | Dato del historial | Lectura |
|---|---|---|---|
| **Anota: Mbappé o Bellingham** | **1,67** | Alguno anotó en **8 de 9** partidos compartidos (union en el mismo equipo) | A favor: cumple; los dos titulares con minutos; sin Vinícius el gol se concentra en ellos. En contra: Arsenal concede 0,9 goles/partido (precio = 60 %); la serie son partidos de Madrid contra rivales más flojos. Es la pareja mejor respaldada. |
| Anota: Mbappé o Madueke | 1,65 | Mbappé 7 de 10; Madueke 2 de 9 (equipos distintos; ≈ 77 % si fueran independientes) | La pata de Madueke casi no suma; es casi Mbappé solo. |
| Anota: Mbappé o Vinícius (1,57) | — | **Vinícius no es titular** | No usar. |
| Anota o asiste: Mbappé o Güler | 1,47 (8-dic 1,52) | 8 de 9 partidos compartidos | **< 1,50** en el catálogo: no vale como pata de BB Boost. |
| Anota o asiste: Mbappé o Ødegaard | 1,28 | — | < 1,50. |
| Anota o asiste: Bellingham o Madueke | 1,60 | Bellingham 5 de 9, Madueke 3 de 9 (≈ 70 % independiente) | Cuota ≥ 1,50; ningún jugador cumple solo; sin pata fuerte. |
| Anota o asiste: Vinícius o Madueke / Vinícius o Bellingham | 1,53 / 1,65 | Vinícius en banca | No usar. |
| Asiste: Ødegaard o Güler | 1,88 | Ødegaard 1 de 10 asistencias; Güler 4 de 9 → ≈ 50 % | Precio implica 53 %: sin ventaja. |
| Asiste: Güler o Bellingham | 2,12 | 4 de 8 partidos compartidos | Sin ventaja. |
| Tarjeta: Rice o Camavinga 1,80 · Timber o Camavinga 1,87 · Odegaard o Tchouaméni 1,98 · Tchouaméni o Gabriel 2,00 · Rice o Timber 2,07 | — | Tasas individuales 0-30 % (Tchouaméni 57 % con n 7), unión estimada 30-45 % contra 50-55 % del precio | En contra: el precio exige más de lo que muestra el historial. Solo «tarjeta» es sensible al contexto (árbitro 3,25 amarillas, Arsenal necesita ganar); sin «cumple». |

## Las 3 mejores patas de jugador (con historial, once oficial, cuota ≥ 1,50, familias distintas)
1. **Mbappé remates 4+ @2,07** — 8 de 10, 6 de 7, esperado ≈ 5 (colchón +1,5), titular único punta. Cuota del 8-dic: **verificar con mc-leg** (no está en el catálogo 13:52).
2. **Mbappé anota o asiste @1,67** (catálogo verificada) — 8 de 10, 5 de 7. Alternativa de la misma idea: pareja Mbappé o Bellingham anotan @1,67 (8 de 9).
3. **Cucurella entradas 3+ @1,88** (catálogo verificada) — 7 de 10, 5 de 7, ≈ 3 esperadas, colchón corto (+0,46). Alternativa de la misma familia: Hincapié entradas 3+ @1,80 (5 de 8; no cumple pero esperado 3,6).
Cerca: Bellingham remates 2+ @1,65 (8 de 9, 7 de 7 últimas, verificar) como reemplazo de Mbappé remates si se quiere evitar que Mbappé repita pata.

## Cómo caben en un BB con patas de equipo (familias distintas)
- Mbappé remates 4+ y Mbappé tiros al arco 2+ son la misma familia y caen juntos: conjunto en Mbappé 6 de 10 (remates 4+ y al arco 2+); con anota-o-asiste 5 de 10 los tres. Betano además baja el precio de BB cuando las patas se parecen. No poner las tres.
- Pareja de jugador con 1 sola pata de Mbappé: Mbappé remates 4+ y anota o asiste juntos 7 de 10 (mismos partidos de Madrid). Mbappé anota o asiste con «goles Más 2,5» de equipo: ambos en 8 de 10 partidos de Madrid (en ellos el partido siempre tuvo ≥ 3 goles). Mbappé remates 4+ con «tarjetas totales Más 3,5 @1,80» (equipo): 5 de 10 partidos de Madrid.
- Cucurella entradas (Madrid defiende) es compatible con córners/remates de Arsenal «Más» (mismo guion: Arsenal empuja) y con tarjetas; es lo opuesto de «Arsenal remates Menos». Con Mbappé remates 4+ el guion es «partido abierto»: ambos se cumplen si hay intercambio; se contradicen solo si Madrid se encierra del todo (en ese caso Cucurella sube y Mbappé baja).
- Precio de referencia (producto, sin la rebaja de Betano y sin mc-leg): Mbappé remates 4+ 2,07 × Cucurella entradas 3+ 1,88 × tarjetas Más 3,5 1,80 ≈ 7,0; Mbappé anota-o-asiste 1,67 × Cucurella 1,88 × tarjetas 1,80 ≈ 5,65. El «X de 10 conjunto» de un combo que mezcla jugadores de los dos equipos no se puede calcular (jamás jugaron los mismos partidos); solo el conjunto dentro del equipo de Madrid (arriba). `bb_conjunto.py` mide patas de equipo, no de jugador.
- Efecto del once en cada pata: Mbappé (única referencia, a favor: Vinícius fuera concentra el volumen); Bellingham (a favor); Cucurella (a favor: lateral izq. titular sin Vinícius a su lado, enfrenta a Madueke); Hincapié (sin efecto/ligeramente a favor: titular por Calafiori en banca); Gyökeres (en contra: sigue cambiándose temprano); Konsa/Konaté/Diomande (sin historial: sin efecto medible).

## Predicciones comprobables para el `guion` (cuotas ≥ 1,35; se verifican con Sofascore `/event/16938805/lineups` o Opta)
1. **Mbappé hace ≥ 4 remates** (cuota 2,07 a verificar; X de 10: 8 de 10).
2. **Mbappé anota o asiste** (1,67; 8 de 10).
3. **Cucurella hace ≥ 3 entradas** (1,88; 7 de 10; contabilidad de entradas de Betano puede diferir de Sofascore).
No se escribe una predicción de portero: Courtois 3+ atajadas paga 1,39 (≈ cuota polvo de leche) y 4+ solo 2 de 9.

## Límites
- **Sin mc-leg:** ninguna cuota de remates/tiros al arco/atajadas de jugador (Mbappé, Bellingham, Güler, Gyökeres, Madueke, Raya, Courtois) está verificada; «Anotar en cualquier momento» tampoco. Hay que leer mc-leg con los selectionIds de la tabla de Betano antes de enviar un combo.
- Sin historial: Konsa, Konaté, Diomande (once oficial) y toda la banca; sus líneas (p. ej. Konsa faltas 1+ @1,70, Diomande tarjeta 4,00, remates 1T 1,60) no se recomiendan.
- Historial = últimos 7-10 partidos jugados de toda competición (LaLiga/Premier/Champions); rivales de nivel distinto; los cameos de pocos minutos inflan la tasa/90 (Gyökeres, Lewis-Skelly, Tzolis, Camavinga).
- «Entradas» = entradas totales de Sofascore; Betano usa Opta (puede no coincidir). Sin faltas recibidas en los criterios; no se usó la p del modelo de jugador (inflada 7-26 pts).
- Sin estadística por tiempo de jugador → no hay X de 10 para remates/tiros al arco de primer tiempo (Mbappé 1T al arco 1+ @1,70, Güler 1T remates 1+ @1,65, etc.).
- Todas las regularidades son pistas con n pequeño; los criterios por contexto (portero rival del dominador, etc.) son hipótesis del usuario, sin validar.
