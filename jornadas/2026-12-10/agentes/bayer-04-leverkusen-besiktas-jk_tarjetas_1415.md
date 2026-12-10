# Tarjetas · Bayer 04 Leverkusen – Besiktas JK (Europa League, 10-dic-2026, 15:00 Bogotá)

Lectura hecha con el once OFICIAL (`onces_oficiales_1415.md`, Sofascore confirmed, ≈14:12), cuotas de `bb/catalogo_1410.json` (Betano, leído 14:07 Bogotá; los precios de tarjetas coinciden con la ficha), ficha de 10 partidos (Sofascore), informe del modelo, árbitro ValueStats (leído 9-dic ≈22:21), `contexto/`, `notas/` y previa de Flashscore. Ficha de estrategia leída: `estrategias/tarjetas_faltas.md` (criterios de tipsters sin resultados verificados).

## Enfoque de mercados (tarjetas)
Betano ofrece: total (1,5 a 9,5), por equipo, 1T total y por equipo, hándicap, equipo con más tarjetas, ambos con 1+ / 2+, roja (total y por equipo), tarjeta en ambos tiempos. Pesa el total en 3,5 / 4,5 y «quién recibe más», porque el contexto (Besiktas necesita ganar contra el favorito) apunta ahí.

## Límites (siempre)
- Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha (Sofascore) es de amarillas y queda por debajo de los puntos reales si hubo rojas. En líneas ajustadas (3,5 / 4,5) pesa.
- Árbitro: el ValueStats cuenta amarillas + rojas como «tarjetas» (no puntos); en puntos Betano sale 4,25 por partido (3,85 + 2×0,20). Sin faltas ni tarjetas por tiempo del árbitro.
- Sin estadística por tiempo en la muestra: las líneas de 1T no tienen X de 10 (solo p del modelo, que no usa datos de 1T medidos).
- Directos: n = 0 (la ficha no trae enfrentamientos).
- No se leyó amarillas por jugador de los once (el archivo `jugadores_sofascore` no trae esa columna rotulada): efecto de Ndidi/Andrich sobre tarjetas = sin dato.
- La dependencia entre los dos equipos no está modelada en la ficha (series por equipo, no pareadas).

## Lectura de tarjetas (punto por punto de `estrategias/tarjetas_faltas.md`)

| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro primero | Urs Schnyder (ValueStats, 121 partidos registrados; muestra de 20: 11-feb a 5-dic-2026). 3,85 amarillas + 0,20 rojas = 4,05 tarjetas (4,25 puntos Betano) por partido; superó 3,5 en 65 %, 4,5 en 45 %, 5,5 en 25 %; últimos 10: 4,20; locales 1,80 / visitantes 2,05 amarillas. Nivel europeo (de su tabla por temporada, suma mía): 29 partidos CL/UEL/UECL con 122 amarillas = 4,2 por partido y 4 rojas (≈4,5 puntos); pero solo 6 de Europa League (2,7 amarillas por partido, n pequeño). Penales 0,45 por partido. | **Sin dato claro / neutro**: el árbitro promedia ≈ la línea principal (4,5), no la desplaza. Más 3,5 queda cómodo con él (65 % > 3,5, precio 64,5 %); 4,5 queda en el precio (45 % frente a 48 %). Confianza media-baja en Europa League (n = 6). No contradice ningún Más ni Menos; no hay corrección de «Menos» que hacer. |
| 2 | Qué se juegan | Jornada 6 de 8: Leverkusen 4º (12 pts, 10-1, 4G 0E 1P), Besiktas 7º (10 pts, 3G 1E 1P, 13-9); los dos dentro del top 8. «Besiktas necesita ganar» es mi lectura por posición (≤ 3,5 puestos de un corte), no dato de la fuente. No es derbi ni decisivo; sin previa de prensa leída. | **A favor** (moderado): el visitante tiene que ir por el partido y el local cortará con faltas tácticas (regla de contexto). Sin factor en contra de «nada en juego». |
| 3 | Estilo | Leverkusen posesión 61,1 %, faltas cometidas 8,8 (recibe 11,2); Besiktas 60,0 % de posesión en su muestra, comete 13,9 y concede 13,9. Once: Besiktas con Miretti, Poku, Trossard (más creación, sin Ndidi como pivote), Leverkusen con Doué y Badé (rotación en zaga y extremos), sin Andrich. | **A favor de que Besiktas reciba más que Leverkusen** (favorito comete menos faltas, la ficha dice: Leverkusen 8,8 contra 13,9 de Besiktas). **Sin dato** sobre el efecto de Ndidi/Andrich en tarjetas (no se leyeron amarillas por jugador); el once no mueve esta lectura. |
| 4 | Marcador | Modelo: Leverkusen 67 %, empate 19 %, Besiktas 15 %; goles esperados ≈ 3,5–3,9 (línea 3,5); guion base «dominio local, ritmo abierto». | **En contra / doble filo**: una goleada del favorito baja las tarjetas (en los 10 de Leverkusen, 4 partidos de 2–3 tarjetas totales). Pero un Besiktas que necesita ganar y un partido abierto empujan a favor. Neto: neutro. |
| 5 | Faltas esperadas | Ficha 24,1 (línea Betano 23,5; modelo 23,6). Umbrales de la ficha: ≥ 26 sube, ≤ 21 baja. | **Sin dato a favor ni en contra** (zona intermedia). El árbitro de Europa League: 24,5 faltas por partido (n = 2, 2026/27). |
| 6 | Rivalidad e historial | Directos: n = 0. No hay rivalidad leída. | **Sin dato.** |
| 7 | Regularidad ≥ 7 de 10 en ambos; «ambos con N» y «equipo con más» | Total Más 3,5: Leverkusen 6 de 10, Besiktas 7 de 10 → **no cumple** (6 no llega). Total Más 4,5: 4 y 6 → no cumple. Más 2,5: 8 y 10 → cumple (cuota 1,24, fuera de ≥ 1,50). Ambos 2+: Leverkusen recibió ≥ 2 en 6 de 10 (los rivales de Besiktas, ≥ 2 en 5 de 10); Besiktas en 8 de 10 (los rivales de Leverkusen, 7 de 10). «Más tarjetas»: el esperado de la ficha da Besiktas 2,8 contra 2,5 (ventaja 0,3). Series no pareadas. | **Parcial.** La única línea ≥ 1,50 con un equipo en 7 y el otro en 6 es Más 3,5 (1,55). Nada ≥ 1,50 cumple del todo. |
| 8 | Nivel europeo (amarillas × 1,04) | Aplicado al esperado de la ficha: 5,3 × 1,04 ≈ 5,5 (tipster, sin verificar). El modelo (4,36) y el precio (4,41) están por debajo del esperado de la ficha (5,3). | La ficha **sobreestima** frente al mercado y al modelo (5,3 contra 4,4): los partidos de Leverkusen en la muestra incluyen varios de 10–11 tarjetas (2 de 10 con 10 y 11). El colchón de la ficha es optimista; contra el modelo, 3,5 deja ≈ +0,9, 4,5 ≈ −0,1. |

**Esperado vs línea (colchón, ficha):** Leverkusen = (2,8 + 2,2)/2 = 2,5; Besiktas = (2,7 + 2,9)/2 = 2,8; total 5,3. Línea principal Betano 4,5: colchón +0,8 en Más y −0,8 en Menos. Con el esperado del modelo (4,36 total; Leverkusen 1,81, Besiktas 2,55) el colchón de 4,5 es −0,1 (Más) y el de 3,5 es +0,9.

**Directos:** n = 0, no hay dato.

**Contexto del once oficial (cómo afecta a cada pata):**
- Besiktas con Miretti, Poku, Trossard y sin Ndidi, Ouattara, Murillo, Vlahović, Agbadou: más peso ofensivo, equipo que debe llevar el partido contra un rival de bloque alto. Para «Besiktas recibe más» y «total Más»: a favor leve (más contragolpes que Leverkusen cortará con falta), pero sin dato de amarillas del once.
- Leverkusen sin Andrich, con Doué y Badé, rotación en la zaga: sin efecto demostrable sobre tarjetas.

## Tabla de líneas de tarjetas con cuota ≥ 1,50 (Betano 14:07)
Convenciones: X de 10 = ficha (local / visitante, ver `lineas` de la ficha; en las líneas por equipo, el segundo número es lo que concede el rival); p = p del modelo (informe, p recortada); EV = p·cuota − 1; el veredicto no excluye ninguna línea.

| Línea | Cuota | Esperado (ficha / modelo) | Colchón (ficha) | X de 10 L / V | Cumple | p modelo | EV | Veredicto y por qué |
|---|---|---|---|---|---|---|---|---|
| **Total Más 3,5** | 1,55 | 5,3 / 4,36 | +1,8 | 6 / 7 | no (por 1) | 0,600 | −0,07 | **La mejor de tarjetas para el BB.** Árbitro supera 3,5 en 65 %; contexto a favor (Besiktas debe ir; ref europeo ≈ 4,2–4,5); regularidad parcial. Riesgo: goleada del favorito (4 de 10 de Leverkusen con 2–3 tarjetas) y serie sin rojas. Cuota en el cupón: confirmar ≥ 1,50. |
| Total Más 4,5 | 2,07 | 5,3 / 4,36 | +0,8 | 4 / 6 | no | 0,431 | −0,11 | Floja: modelo y árbitro la dejan en 43–45 %. Solo con una pata más sólida al lado; no es pata base. |
| Total Menos 4,5 | 1,70 | 5,3 / 4,36 | −0,8 | 6 / 4 | no | 0,569 | −0,03 | Cerca del precio, pero contradice el esperado de la ficha y el contexto (necesita ganar). Sin respaldo. |
| Total Menos 3,5 | 2,35 | 5,3 / 4,36 | −1,8 | 4 / 3 | no | 0,400 | −0,06 | En contra de la ficha. |
| Total Más 5,5 | 3,00 | 5,3 / 4,36 | −0,2 | 4 / 2 | no | 0,281 | −0,16 | Árbitro 25 % sobre 5,5; solo lotería. |
| 1T Más 1,5 | 2,05 | sin dato 1T | n. d. | n. d. | n. d. | 0,443 | −0,09 | Sin estadística por tiempo: solo p del modelo (generada sin datos medidos de 1T). No recomendable. |
| 1T Menos 1,5 | 1,72 | sin dato 1T | n. d. | n. d. | n. d. | 0,559 | −0,04 | Ídem: sin dato por tiempo. |
| 1T Menos 0,5 | 3,45 | sin dato 1T | n. d. | n. d. | n. d. | 0,233 | −0,20 | Sin dato; cuota alta por probabilidad baja. |
| Besiktas Más 2,5 | 1,98 | 2,8 / 2,55 | +0,3 | 6 / 5 | no | 0,460 | −0,09 | Contexto a favor (visitante que persigue, visitantes de Schnyder 2,05 amarillas), regularidad corta. Moneda al aire. |
| Besiktas Menos 2,5 | 1,78 | 2,8 / 2,55 | −0,3 | 4 / 5 | no | 0,539 | −0,04 | Contradice el contexto de «necesita ganar». |
| Besiktas Más 3,5 | 3,35 | 2,8 / 2,55 | −0,7 | 3 / 3 | no | 0,241 | −0,18 | Lotería. |
| Besiktas Menos 1,5 | 3,10 | 2,8 / 2,55 | −1,3 | 3 / 2 | no | 0,275 | −0,15 | En contra de todo. |
| Leverkusen Más 1,5 | 1,70 | 2,5 / 1,81 | +1,0 | 6 / 5 | no | 0,539 | −0,08 | Ficha a favor, modelo (favorito, comete 8,8 faltas) en contra: 1,81 contra 1,5. Dependiente de que el partido se abra. |
| Leverkusen Menos 1,5 | 2,07 | 2,5 / 1,81 | −1,0 | 4 / 5 | no | 0,461 | −0,05 | Lo apoya el estilo (menos faltas, 61 % de posesión), lo contradice la ficha. |
| Leverkusen Más 2,5 | 3,05 | 2,5 / 1,81 | 0,0 | 4 / 4 | no | 0,268 | −0,18 | Lotería. |
| Equipo con más tarjetas: Besiktas (= hándicap Besiktas −0,5, 1,75) | 1,75 | Besiktas 2,8 contra Leverkusen 2,5 (ficha); 2,55 contra 1,81 (modelo) | +0,3 | no pareado | n. d. | 0,543 | −0,05 | **Mejor lectura de «quién»**: favorito comete menos faltas (8,8 contra 13,9), Besiktas persigue. Riesgo: el empate (≈ 22 %) lo pierde («estrictamente más»); dependencia entre equipos sin modelar. |
| Hándicap Leverkusen +0,5 | 2,00 | idem (gana con igual o más) | n. d. | n. d. | n. d. | ≈ 0,46 (1 − 0,543) | ≈ −0,09 | Contra del contexto; no es pata. |
| Hándicap Besiktas −1,5 | 2,80 | n. d. | n. d. | n. d. | n. d. | sin p en el informe | n. d. | Sin modelo para esta línea (no calculada); exige 2+ tarjetas más que el rival. |
| Más tarjetas: Leverkusen | 3,45 | n. d. | n. d. | n. d. | n. d. | 0,235 | −0,19 | En contra del contexto. |
| Más tarjetas: empate | 4,15 | n. d. | n. d. | n. d. | n. d. | 0,222 | −0,08 | Lotería. |
| Ambos con 2+ tarjetas: Sí | 2,12 | Leverkusen ≥ 2 en 6 de 10 · Besiktas ≥ 2 en 8 de 10 (propias) | n. d. | 6 / 8 | no | 0,429 | −0,09 | Producto ingenuo 0,48; con lo que conceden los rivales (5 y 7 de 10) baja. Dependencia no modelada. |
| Ambos con 2+ tarjetas: No | 1,67 | idem | n. d. | n. d. | no | 0,571 | −0,05 | Contra el contexto. |
| Ambos con 1+ tarjetas: No | 3,85 | Leverkusen ≥ 1: 10 de 10; Besiktas ≥ 1: 10 de 10 | n. d. | 0 / 0 (la serie dice No nunca) | no | 0,211 | −0,19 | Sin respaldo. |
| Roja total Más 0,5 | 5,40 | árbitro 0,17–0,20 rojas por partido | n. d. | n. d. | n. d. | sin p en el informe | n. d. | Precio ≈ 18,5 %; árbitro 17–20 %: sin ventaja visible. La ficha no mide rojas. |

Fuera de la tabla (cuota < 1,50, solo informativo): total Más 2,5 @1,24 (8 / 10, cumple), Más 1,5 @1,08, Menos 5,5 @1,36 (6 / 8), Besiktas Más 1,5 @1,33 (7 / 8, cumple), Leverkusen Menos 2,5 @1,34, Besiktas Menos 3,5 @1,29 (7 / 7, cumple), Ambos 1+ Sí @1,23, 1T Más 0,5 @1,28, hándicap Besiktas +0,5 @1,28.

## Lectura (resumen)
1. La pata de tarjetas con respaldo para el BB es **total Más 3,5 @1,55**: p del modelo 0,60, árbitro con 65 % de partidos por encima de 3,5, y el contexto (Besiktas necesita ganar contra el favorito, Leverkusen corta con faltas) la respalda; no cumple por regularidad (6 de 10 en Leverkusen) y el EV es −0,07: se juega por contexto + árbitro, no por precio. Cuota al borde de 1,50: confirmar en el cupón.
2. Más allá del total, la lectura «Besiktas más tarjetas que Leverkusen» (@1,75, p 0,54) tiene lógica (favorito con 8,8 faltas contra 13,9), pero depende del empate (22 %) y del marcador; solo como pata alterna.
3. La ficha (5,3) exagera frente al modelo y al mercado (≈ 4,4): no se debe leer el +0,8 de 4,5 como colchón real. Las de 1T carecen de estadística por tiempo: no se recomiendan.

## Predicciones comprobables para el `guion`
- **Tarjetas totales ≥ 4 puntos (Más 3,5, cuota 1,55, p 0,60).** Se comprueba con las tarjetas del partido en puntos (amarilla 1, roja 2).
- **Besiktas recibe más tarjetas (puntos) que Bayer 04 Leverkusen (estrictamente más; cuota 1,75, p 0,54).**
- Alternativa por árbitro: 4 o más tarjetas con Schnyder ≥ 4 en su media europea (≈ 4,5 puntos); si el partido acaba con ≤ 3 puntos, lo más probable es una goleada del favorito (guion «Favorito golpea temprano y gana»).

## Qué la rompe
Gol temprano de Leverkusen y partido controlado/goleada (menos faltas del favorito, el visitante se desordena sin faltar), árbitro permisivo (en Europa League 2,7 amarillas por partido con n = 6), y rojas no contadas en la serie (que ayudarían al Más).
