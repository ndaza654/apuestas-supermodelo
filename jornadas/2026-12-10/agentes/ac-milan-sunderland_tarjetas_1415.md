# AC Milan – Sunderland · Tarjetas · Europa League 10-dic-2026 15:00 Bogotá (versión con ONCE OFICIAL, 14:15)

Fuentes: ficha `fichas/ficha_ac-milan-sunderland.json` (Sofascore, 10 partidos por equipo, cualquier sede), `arbitros/ac-milan-sunderland.json` (ValueStats, leído 9-dic 22:21), `notas/`, `contexto/`, `previas_flashscore/`, `onces_oficiales_1415.md` (Sofascore lineups confirmed, 10-dic ≈14:12), cuotas `bb/catalogo_1410.json` (leído 10-dic 19:07 UTC = 14:07 Bogotá), ficha de estrategia `estrategias/tarjetas_faltas.md`.

## Enfoque de mercados (tarjetas)
Betano ofrece: total (1,5–9,5), por equipo (Milan y Sunderland 0,5–4,5), 1T total / por equipo, hándicap +/-0,5 y 1,5, equipo con más tarjetas, ambos reciben 1 / 2+ tarjetas, rojas, tarjeta en ambos tiempos. Aquí solo equipo y partido (jugadores: agente `jugadores`).
Lo que pesa: el total alrededor de 4,5 (esperado 4,65 amarillas, línea principal 4,5), con árbitro europeo que promedia más que la línea.

## Límites que se declaran
- Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha son SOLO amarillas, queda por debajo si hubo rojas. Con Siebert (0,05 rojas por partido en su muestra) la diferencia es ≈ +0,1 punto: pequeña, pero en líneas ajustadas (4,5; 3,5) cuenta.
- Árbitro: solo hay lo de ValueStats (n 20 recientes, 116 históricos, de ellos 31 en torneos UEFA de 2023/24 a 2026/27). No hay estadística de sus decisiones con estos equipos.
- Directos: `ficha.h2h` = null, n = 0. No hay.
- 1T (total y por equipo): la ficha dice «sin estadística por tiempo en la muestra»: NO hay X de 10 ni esperado para 1T; solo el precio de Betano.
- Dependencia entre equipos (el rival que presiona, el marcador) no está modelada en la ficha. Los p de abajo son míos, con Poisson sobre las medias de la ficha (la serie real tiene varianza 3,7 < media 4,65, así que Poisson es el techo y una binomial negativa el piso); no son del informe del modelo salvo donde diga «modelo».
- Historial de tarjetas de jugadores del once oficial: 11 de 22 titulares sin historial en la ficha (Camarda, Jashari, Bartesaghi, Hutchinson, Terracciano; Meunier, Methalie, O'Nien, Angulo, Fofana, Isidor): por eso no se usan datos por jugador aquí.

## Lectura de tarjetas (punto por punto de `estrategias/tarjetas_faltas.md`)

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro primero | Siebert D. (ValueStats). Muestra 20 (04-abr a 05-dic-2026, todas las competiciones): 4,05 amarillas + 0,05 rojas = 4,10 tarjetas/partido (4,15 puntos Betano); superó 3,5 en 55 %, 4,5 en 45 %, 5,5 en 30 %; últimos 10 de la muestra 4,30; locales 1,70 y visitantes 2,35 amarillas. Historial 116 partidos 4,73 amarillas. En torneos UEFA (UCL/UEL/UECL, 4 temporadas, n 31): 157 amarillas = 5,06 por partido (25/26: n 12, 5,83; 26/27: n 6, 4,67); solo Europa League n 7: 36 = 5,14 (muy ruidoso: 2, 9, 5, 6,67...). Penales 7 en 20 (0,35). Faltas por partido en UCL 22–24, UEL 20–33. | A FAVOR del Más (nivel europeo 5,06 > línea 3,5 y > 4,5; muestra de 31, confianza media). En CONTRA / neutro: la muestra reciente de 20 (4,10) queda por debajo de 4,5 y por encima de 3,5; la serie «a favor del Menos 4,5» no se sostiene con el nivel europeo. Regla de la ficha: si el árbitro promedia más que la línea, el Menos no vale: Menos 4,5 queda debilitado. |
| 2 | Qué se juegan | Fase de liga, jornada 6 de 8. Milan 20º (6 pts, 8-9), Sunderland 13º (8 pts, 5-5); los dos en zona de playoff (9–24); no es derbi; importancia «normal»; no decisivo (`notas/`). Notas dicen rotación false (escritas antes del once). | NEUTRO a leve A FAVOR: necesidad de puntos para Milan (20º) sin llegar a decisivo; sin derbi ni rivalidad. No es un contexto que dispare tarjetas. |
| 3 | Estilo | Milan posesión 56,3 % (favorito, hace 10,9 faltas, recibe 13,6 tiros libres); Sunderland 39,7 % (12,2 faltas hechas, 13,2 recibidas del rival por partido; despejes 37,2). Faltas esperadas 24,9 (ficha). Tarjetas a favor: Milan 1,9 · Sunderland 2,5. Modelo: Milan 55 % · X 26 % · Sunderland 20 %. | A FAVOR de que Sunderland reciba más: es el que defiende más (40 % posesión) y recibe 2,5 por partido; el favorito comete menos faltas (tipster). EN CONTRA de «Milan Más 1,5»: el favorito local que domina tiende a recibir menos. |
| 4 | Marcador | Modelo: goles esperados ≈ 2,7; previa de Flashscore sugiere «Ambos marcan: Sí» (Milan vulnerable, Sunderland en alza). Milan: bajando (2,7 en los últimos 3 contra 3,4 de promedio). | Sin respaldo claro: partido abierto con goles de ambos = menos cerrado (ligero en contra de tarjetas tardías); una goleada de Milan bajaría las tarjetas. No se puede predecir el marcador; se anota como riesgo del Más. |
| 5 | Faltas esperadas | 24,9 (línea Betano 24,5); Milan 10,9 + concede 13,6; Sunderland 12,2 + concede 13,2. Umbrales de la ficha: ≥ 26 sube, ≤ 21 baja. | NEUTRO (entre 21 y 26). Faltas europeas de Siebert (22–24 en UCL) coinciden. |
| 6 | Rivalidad / directos | `ficha.h2h` = null, n = 0. No son rivales históricos. | SIN DATO. |
| 7 | Regularidad ≥ 7 de 10 en ambos; «ambos con N» y «más tarjetas» | Ver tabla de líneas y secciones 5 y 6 abajo. Ninguna línea de tarjetas con cuota ≥ 1,50 cumple 7 de 10 en los dos equipos (la mejor: Más 3,5, Milan 6 de 10, Sunderland 7 de 10). | EN CONTRA de «cumple» formal; A FAVOR del total Más 3,5 por esperado y árbitro. |
| 8 | Nivel europeo (puntos = amarillas × 1,04) | Esperado 4,65 × 1,04 = 4,84 (tipster, sin verificar). Sumando ≈ 0,1 por rojas del árbitro: ≈ 4,8–4,9 puntos. | A FAVOR del Más (colchón sobre 3,5 pasa de +1,15 a ≈ +1,3; sobre 4,5 de +0,15 a ≈ +0,3). Sin verificar. |

### Efecto del once oficial (14:12) en tarjetas (lectura propia, a partir de `onces_oficiales_1415.md`; no hay datos por jugador para 11 de 22)
- Milan: 3-4-2-1 con Tomori, Estupiñán y Modrić en el banco; 3 centrales (Terracciano, De Winter, Pavlović) y carrileros Hutchinson / Bartesaghi frente a Talbi, Angulo, Fofana (extremos de Sunderland) = duelos en banda, carrileros jóvenes con poca historia en la ficha. A favor leve de tarjetas del Milan y del total (duelos y desajustes en la zaga rotada). Sin dato de cuántas amarillas llevan esos jugadores: no se cuantifica.
- Sunderland: 4-2-3-1 más ofensivo (Isidor de 9; fuera Mukiele, Reinildo, Alderete): menos mediocentros destructores, pivotes Ahoka y Sadiki (Ahoka tiene 1 de 8 y Sadiki 1 de 9 en tarjeta de jugador). Efecto: neutro a leve en contra de que Sunderland se lleve muchas amarillas por defender; sigue siendo el equipo que se defiende más. Sin efecto medible sobre el total.
- Árbitro y once son independientes: el once no cambia la lectura de Siebert.
- Neto: total Más 3,5: leve a favor (no cambia el veredicto); Milan Más 1,5: leve a favor; Sunderland Más 2,5: sin efecto / leve en contra.

## Tabla de líneas de tarjetas con cuota ≥ 1,50 (Betano 14:07; p = estimación propia Poisson/NB con puntos ≈ 4,8 y por equipo 2,2 / 2,45; modelo = `p` del pool de BB cuando existe)

Esperado: Milan 2,2 · Sunderland 2,45 · total 4,65 (ficha; (a favor propias + concede el rival)/2). X de 10 = en cuántos de los últimos 10 de cada equipo (local = Milan, visitante = Sunderland; cualquier sede, totales del partido o tarjetas del equipo) se cumplió. Colchón = esperado − línea (Más) / línea − esperado (Menos).

| Línea | Lado | Cuota | Esperado | Colchón | Milan X de 10 | Sunderland X de 10 | Cumple 7/10 | p (propia) | EV = p·cuota−1 | Veredicto y por qué |
|---|---|---|---|---|---|---|---|---|---|---|
| Total 3,5 | Más | 1,52 | 4,65 | +1,15 | 6 de 10 | 7 de 10 | No (Milan 6) | 0,63–0,68 (modelo 0,629; empírico 13 de 20 = 0,65; árbitro n20 0,55) | −0,04 a +0,03 | **La mejor de tarjetas.** Esperado, árbitro europeo (5,06 amarillas), once de Milan rotado y colchón > 1; contra: no cumple 7 de 10 y p cerca del precio. Candidata a pata de BB. |
| Total 4,5 | Más | 2,02 | 4,65 | +0,15 | 5 de 10 | 5 de 10 | No | 0,48–0,52 (empírico 0,50; árbitro n20 0,45; árbitro UEFA lo empuja arriba) | −0,03 a +0,05 | Moneda al aire, colchón mínimo; solo si hay que subir cuota y se acepta p ≈ 50 %. |
| Total 4,5 | Menos | 1,75 | 4,65 | −0,15 | 5 de 10 | 5 de 10 | No | 0,48–0,52 | −0,16 a −0,09 | No: colchón negativo y el árbitro europeo promedia más que la línea. |
| Total 3,5 | Menos | 2,45 | 4,65 | −1,15 | 4 de 10 | 3 de 10 | No | 0,32–0,37 | −0,22 a −0,09 | No: contra los datos. |
| Total 5,5 | Más | 2,85 | 4,65 | −0,85 | 2 de 10 | 4 de 10 | No | 0,32–0,35 | −0,09 a −0,03 | No: colchón negativo. |
| Milan 1,5 | Más | 1,70 | 2,2 | +0,7 | 6 de 10 | 9 de 10 (Sunderland concede ≥2 en 9) | No (Milan 6) | 0,55–0,62 (modelo 0,552; Poisson 0,645; con 1,70 del árbitro en locales 0,51) | −0,06 a +0,05 | Segunda opción, floja: el local favorito que domina recibe menos y el árbitro da 1,70 a locales; a favor: once rotado y Sunderland que concede 2,5. |
| Milan 1,5 | Menos | 2,07 | 2,2 | −0,7 | 4 de 10 | 1 de 10 | No | 0,38–0,45 | −0,21 a −0,07 | No. |
| Milan 2,5 | Más | 3,05 | 2,2 | −0,3 | 2 de 10 | 3 de 10 | No | 0,35–0,38 | +0,07 a +0,16 (cuota alta, p baja) | Sin respaldo de regularidad ni colchón: no. |
| Sunderland 2,5 | Más | 1,88 | 2,45 | −0,05 | 4 de 10 | 5 de 10 | No | 0,41–0,44 | −0,23 a −0,17 | No: colchón negativo, 5 de 10 en propias. |
| Sunderland 2,5 | Menos | 1,85 | 2,45 | +0,05 | 6 de 10 | 5 de 10 | No | 0,56–0,59 | +0,04 a +0,09 | Colchón +0,05 irrelevante; sin respaldo. |
| Sunderland 3,5 | Más | 3,15 | 2,45 | −1,05 | 2 de 10 | 3 de 10 | No | 0,23–0,26 | −0,27 a −0,18 | No. |
| Sunderland 1,5 | Menos | 3,30 | 2,45 | −0,95 | 2 de 10 | 4 de 10 | No | 0,30–0,34 | ≈ 0 | No. |
| Hándicap Milan +0,5 | (Milan ≥ Sunderland) | 2,07 | — | — | Milan recibió ≥ rival en 4 de 10 | Sunderland ≥ rival en 6 de 10 | No | 0,45–0,55 | −0,07 a +0,14 | Precio ≈ «Equipo con más tarjetas»; ver sección 6. |
| Hándicap Sunderland −0,5 / Equipo con más: Sunderland | (Sunderland > Milan) | 1,70 | — | — | — | — | No | 0,45–0,55 (central 0,50) | −0,24 a −0,07 | A favor del lado Sunderland por árbitro (2,35 vs 1,70) y estilo; EV negativo al precio. |
| Hándicap Milan +1,5 | Más | 1,44 | — | — | — | — | — | — | (cuota < 1,50) | Fuera de BB por cuota. |
| 1T total 1,5 | Más | 1,98 | sin dato | sin dato | sin dato | sin dato | Sin estadística por tiempo | sin dato | — | No hay datos de 1T: no se evalúa. |
| 1T total 1,5 | Menos | 1,78 | sin dato | sin dato | sin dato | sin dato | — | sin dato | — | Ídem. |
| 1T total 2,5 | Más | 3,55 | sin dato | — | — | — | — | sin dato | — | Ídem. |
| 1T Milan 0,5 | Más / Menos | 1,91 / 1,83 | sin dato | — | — | — | — | sin dato | — | Ídem: solo el precio (≈ 52 % implícito, sin margen). |
| 1T Sunderland 0,5 | Más | 1,55 | sin dato | — | — | — | — | sin dato | — | Ídem. |
| Ambos reciben 2+ tarjetas | Sí | 2,07 | — | — | 6 de 10 (propias ≥2) · 8 de 10 (rival ≥2 en sus partidos) | 6 de 10 · 9 de 10 | No | 0,40–0,45 | −0,17 a −0,07 | Ver sección 5. |
| Ambos reciben 2+ tarjetas | No | 1,70 | — | — | — | — | — | 0,55–0,60 | −0,07 a +0,02 | Ver sección 5. |

Líneas con cuota < 1,50 (no entran en BB; informativas): Total Más 1,5 @1,07 · Más 2,5 @1,22 (9 y 9 de 10) · Menos 5,5 @1,39 (8 y 6) · Menos 6,5 @1,20 · Milan Menos 2,5 @1,34 (8 y 7: cumple) · Sunderland Más 1,5 @1,30 · Sunderland Menos 3,5 @1,33 · Ambos reciben 1 tarjeta Sí @1,23 (p ≈ 0,81, EV ≈ 0) · Tarjeta en ambos tiempos Sí @1,37 (sin estadística por tiempo).
Rojas: Total Más 0,5 @5,30; Milan roja Sí @9,00; Sunderland roja Sí @6,80 (Siebert 0,05 rojas/partido en su muestra de 20).

## 5. «Ambos con N tarjetas» (series por equipo; sin dependencia modelada)
- N = 1 (cuota 1,23): Milan recibió ≥ 1 en 8 de 10, Sunderland 10 de 10; los rivales de Milan recibieron ≥ 1 en 10, los de Sunderland 10. Producto de esperados Poisson 0,89 × 0,91 = 0,81.
- N = 2 (Sí 2,07 / No 1,70): propias ≥ 2: Milan 6 de 10, Sunderland 6 de 10; lo que concede cada uno (rival ≥ 2): Milan 8, Sunderland 9. Con esperados 2,2 y 2,45: Poisson 0,645 × 0,702 = 0,45 (con dispersión 0,40). EV Sí −0,07 a −0,17; No (0,55–0,60 · 1,70) −0,07 a +0,02. No hay cumple en ninguno.
- N = 3: propias ≥ 3: Milan 2, Sunderland 5 (no cumple).
- Dependencia: el partido que se calienta sube a los dos; la ficha no la modela; el producto subestima la probabilidad conjunta si hay correlación positiva.

## 6. «Más tarjetas que» / hándicap
- Serie propia vs rival (cada uno en sus 10): Milan más que el rival 4, igual 0, menos 6; Sunderland más 4, igual 2, menos 4. Con esperados 2,2 vs 2,45 (Poisson): Milan más 0,36, empate 0,19, Sunderland más 0,45. Con el árbitro (locales 1,70, visitantes 2,35 amarillas) y estilo (≈ 2,0 vs 2,6): Milan más 0,30, empate 0,185, Sunderland más 0,515.
- Precios Betano: Sunderland 1,70 (EV −0,24 a −0,07 con 0,45–0,515), Milan 3,60 (con 0,30–0,36 = EV +0,08 a +0,30), empate 4,30 (EV −0,2 a −0,18). Milan +0,5 @2,07 gana si Milan ≥ Sunderland (0,485–0,55): EV ≈ 0 a +0,14. Son pistas sin respaldo de regularidad; con la dependencia no modelada y las diferencias de media de solo 0,25, el margen es pequeño.
- Se informa, no decide: a precio de mercado ninguna es clara.

## Predicción comprobable para el `guion`
1. Principal: **Total de tarjetas (puntos) ≥ 4 (Más 3,5), cuota 1,52** (≥ 1,35 cumplido). Se da con 4 o más puntos al final. Referencia: esperado 4,65–4,85, Siebert en Europa 5,06.
2. Secundaria (informativa): Sunderland recibe al menos tantas amarillas como Milan (equipo con más tarjetas, precio Sunderland 1,70 / Milan +0,5 @2,07: se da si Sunderland ≥ Milan).
3. No se predice 1T (sin datos).

## Veredicto resumido para el BB Boost
- Mejor pata de tarjetas: **Total Más 3,5 @1,52** (cuota justo sobre 1,50: confirmar en el cupón que siga ≥ 1,50; cualquier ajuste del precio BB la baja). Respaldo: esperado/colchón + árbitro europeo + once de Milan rotado; falta: «cumple» formal (6 de 10 en Milan) y directos.
- Segunda opción: Milan Más 1,5 @1,70 (colchón +0,7, 6 de 10 y 9 de 10; contexto en contra por el favorito y árbitro con 1,70 a locales; a favor el once rotado). Con total Más 3,5 en el mismo combo, las dos patas se mueven juntas (correlación): Betano baja el precio BB; el pool ya trae la correlación 1,4–2,0 del modelo; la p conjunta ≈ 0,22–0,24.
- Más 4,5 @2,02 solo si hace falta cuota; Menos y Sunderland Más 2,5 descartadas por datos; 1T sin datos.
- Peor escenario: marcador amplio de Milan o partido con pocas interrupciones (el Más 3,5 cae con 3 o menos puntos: en los 20 partidos de la serie pasó 7 de 20 = 35 %; para el árbitro, 45 % de los partidos de la muestra de 20 quedaron en 3 o menos tarjetas).
- Criterios de tipsters sin resultados verificados; todo lo marcado «propia» o «estimación» es cálculo mío sobre la ficha.
