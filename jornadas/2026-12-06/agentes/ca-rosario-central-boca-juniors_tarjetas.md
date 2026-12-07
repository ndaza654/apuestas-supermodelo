# Tarjetas · CA Rosario Central – Boca Juniors (semifinal Clausura, 6-dic 20:00 Bogotá)
Escrito 19:1x Bogotá. Fuentes: ficha (Sofascore con Flashscore de respaldo, últimos 10 de cada equipo + 6 directos), `registro/lineas.csv` (lectura Betano 6-dic 02:52 UTC), catálogo BB `bb/catalogo_1500.json` (Betano, 15:00 Bogotá; mercados de tarjetas más amplios), ValueStats (árbitro, leído 5-dic 22:35), `contexto/` y `notas/`. Sin onces publicados.

## Enfoque de mercados
Tarjetas: el partido es decisivo (semifinal, 1.º contra 2.º de la tabla anual) pero los datos de equipo dicen «pocas tarjetas» (esperado 5,95 puntos; ambos equipos reciben poco y los rivales de Rosario reciben más que él). El árbitro empuja a mitad de camino (5,55 puntos Betano por partido). La zona jugable por regularidad es Menos 6,5 y Menos 7,5/8,5; Más solo tiene 5 de 10.

## Límites que se declaran
- Betano cuenta puntos (roja = 2); Flashscore/Sofascore de la serie solo amarillas: la serie queda por debajo si hubo rojas. Las líneas ajustadas (6,5) son las más expuestas. Tello: 0,2 rojas por partido (4 en 20), 0,35 penales por partido (7 en 20).
- Sin estadística por tiempo: las líneas de 1T (total y por equipo) no tienen X de 10; solo cuota y árbitro.
- Del árbitro solo hay promedios (5,15 amarillas, 0,2 rojas, 20 partidos; historial 197 partidos: 5,22 amarillas) y los porcentajes de superar 3,5/4,5/5,5 tarjetas (75/50/35 %). No hay su dato por encima de 5,5 ni sus faltas ni su promedio específico en semifinales o con Boca/Rosario.
- Dependencia entre equipos no modelada en la ficha (ambos con N, más tarjetas que). Hay muestra mezclada: la serie de Boca incluye partidos de 12 y 14 puntos (copas/clásicos) que inflan el promedio.
- La orientación de los 6 directos (quién es «a» y quién «b») se asumió local = Rosario; en totales no importa.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`, punto por punto)
1. **Árbitro primero.** Dato: Facundo Tello, últimos 20: 5,15 amarillas + 0,2 rojas = 5,55 puntos Betano; superó 3,5 en 75 %, 4,5 en 50 %, 5,5 en 35 %; 197 partidos, 5,22 amarillas (n 20 de la liga actual, confianza media). El modelo de equipos dice 5,95 (ficha) y el modelo del súper modelo 6,82 (6,55 en Betano). Veredicto: **a favor de Menos 6,5/7,5** (árbitro 5,55 queda bajo la línea de 6,5; no contradice como en otros casos). Sin dato del árbitro por encima de 5,5 ni de su comportamiento en semifinales.
2. **Qué se juegan:** semifinal, importancia alta, decisivo = sí; no derbi. A favor de Más (tensión y faltas tácticas). Sin datos de necesidad de ganar ni rotación.
3. **Estilo:** posesión Rosario 57,5 % / Boca 60,3 % (ambos «dominan»: nadie se encierra). Faltas cometidas 11,6 y 11,2 (poco). En contra de Más; a favor de Menos (el favorito comete menos faltas).
4. **Marcador:** modelo parejo (local 32 %, empate 30 %, visitante 38 %), goles esperados 2,6. Partido cerrado y tardío = más tarjetas; es lo que se espera de una semifinal (primeros tiempos cerrados, «sí» llega tarde). Matiz a favor de Más; sin dato propio.
5. **Faltas esperadas:** 23,85 total (11,35 + 12,5). Entre 21 y 26: neutro (ni sube ni baja).
6. **Directos (n 6):** puntos por partido 6, 5, 5, 8, 4, 9 → media 6,2. Menos 6,5 en 4 de 6, Menos 7,5 en 4 de 6, Menos 8,5 en 5 de 6; Más 4,5 en 5 de 6, Más 5,5 en 3 de 6. Cumple el matiz de Menos 7,5/8,5; 6,5 queda en 4 de 6 (n pequeño).
7. **Regularidad** (puntos totales de los partidos de cada equipo, serie sin rojas): Rosario [7,1,6,10,3,5,6,4,12,4]; Boca [12,4,6,4,3,6,14,7,3,2]. Menos 6,5: 7 y 7; Menos 7,5: 8 y 8; Menos 8,5: 8 y 8; Más 5,5: 5 y 5; Más 4,5: 6 y 5. Cumple (≥ 7 de 10 en ambos): Menos 6,5, 7,5 y 8,5. «Ambos con N» y «más tarjetas que»: ver tabla.
8. **Nivel europeo (× 1,04):** no aplica (liga argentina).

## Tabla por línea (cuota Betano; esperado ficha 5,95 total; L = Rosario, V = Boca, D = directos)
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|
| Total Menos 6,5 | 1,78 | 5,95 | +0,55 | 7 de 10 / 7 de 10 / 4 de 6 | sí | 0,50 | −0,105 |
| Total Menos 7,5 | 1,45 | 5,95 | +1,55 | 8 / 8 / 4 de 6 | sí | 0,63 | −0,092 |
| Total Menos 8,5 | 1,27 | 5,95 | +2,55 | 8 / 8 / 5 de 6 | sí | 0,73 | −0,069 |
| Total Más 5,5 | 1,57 | 5,95 | +0,45 | 5 / 5 / 3 de 6 | no | 0,63 | −0,009 |
| Total Más 4,5 | 1,30 | 5,95 | +1,45 | 6 / 5 / 5 de 6 | no | 0,76 | −0,010 |
| Total Más 6,5 | 1,98 | 5,95 | −0,55 | 3 / 3 / 2 de 6 | no | 0,50 | −0,015 |
| Rosario Menos 3,5 | 1,57 | 2,85 | +0,65 | 9 / 6* / 4 de 6 | no (6 en Boca) | 0,58 | −0,083 |
| Boca Menos 3,5 | 1,65 | 3,10 | +0,40 | 5* / 8 / 4 de 6 | no | 0,55 | −0,094 |
| Rosario Más 3,5 | 2,32 | 2,85 | −0,65 | 1 / 4 / 2 de 6 | no | 0,42 | −0,035 |
| Boca Más 3,5 | 2,15 | 3,10 | −0,40 | 5 / 2 / 2 de 6 | no | 0,45 | −0,030 |
| 1T total Menos 2,5 | 1,62 | sin estadística por tiempo | n/d | n/d | n/d | 0,59 | −0,039 |
| 1T total Más 2,5 | 2,20 | n/d | n/d | n/d | n/d | 0,41 | −0,105 |

(* el segundo número en las líneas por equipo es el rival que concede; EV = p·cuota−1 con la p del súper modelo de `lineas.csv`; se informa, no decide.) Todas las EV del modelo son negativas.

Catálogo BB 15:00 (sin ficha de X de 10; solo cuota): Rosario Menos 1,5 en 1T @1,42, Boca Menos 1,5 en 1T @1,45, Rosario Más 0,5 1T @1,40, Boca Más 0,5 1T @1,37, Rojas Menos 0,5 @1,45 (Tello 4 rojas en 20 = 80 % sin roja, n 20), Tarjeta roja Sí Rosario @4,3 / Boca @4,1.

## «Ambos con N tarjetas» y «más tarjetas que» (serie de cada equipo; dependencia no modelada)
Tarjetas propias por partido (últimos 10, amarillas): Rosario [3,0,2,2,1,2,1,2,5,2]; Boca [3,2,2,1,1,1,7,4,2,1].
| Mercado | Cuota | Rosario ≥N | Boca ≥N | Directos (ambos ≥N) | Lectura |
|---|---|---|---|---|---|
| Ambos reciben ≥1 | 1,06 | 9 de 10 | 10 de 10 | 6 de 6 | sin valor (cuota) |
| Ambos reciben ≥2 | 1,34 | 7 de 10 | 6 de 10 | 5 de 6 | no cumple (Boca 6); cuota < 1,40 |
| Ambos ≥3 (no ofrecido) | — | 2 | 3 | 3 de 6 | referencia: la fuerza no está |
| Equipo con más tarjetas: Boca | 2,12 | Rosario recibió menos que su rival en 8 de 10 (igual en 2) | Boca recibió más que su rival en 2 de 10 | 2 de 6 (más Boca), 2 empates | contradicho por los datos: Rosario casi nunca recibe más |
| Equipo con más tarjetas: Rosario | 2,40 | 0 de 10 | — | 2 de 6 | en contra |
| Hándicap Boca +0,5 (Boca ≥ Rosario) | 1,53 | en Rosario, el rival recibe ≥ él en 10 de 10 | Boca ≥ su rival en 5 de 10 | 4 de 6 | cuota alta de ver (≥ 1,50) pero no cumple en Boca (5 de 10) |
| Hándicap Rosario +0,5 (Rosario ≥ Boca) | 1,67 | Rosario ≥ rival en 2 de 10 | Boca ≤ rival en 8 de 10 | 4 de 6 | en contra |
Lectura: Rosario casi nunca recibe más que su rival (0 de 10 estrictamente más); Boca lo hace en 2 de 10 y en 5 de 10 recibe igual o más. Datos de dos series con rivales distintos, no del enfrentamiento: sin dependencia modelada.

## Contexto de este partido
Semifinal con ambos arriba en la tabla (62 y 63 puntos): decisivo, alta tensión, sin derbi. Los dos con posesión alta y pocas faltas, el partido es parejo (Boca 38 %, empate 30 %, Rosario 32 % del modelo). Los partidos de Boca vienen subiendo (7,3 en los últimos 3 contra 6,1 de promedio): matiz a favor de Más. Árbitro 5,55 puntos: matiz neutro-a-favor de Menos 6,5. Sin onces: no se analizan jugadores (el agente `jugadores` se ocupa).

## Qué rompe cada cosa
- Menos 6,5: roja (2 puntos), partido que se rompe pronto o cae en fase caliente tipo Boca 12 y 14 puntos; penal en tiempo extra (Tello 0,35 por partido). Ficha sin rojas: una roja en la muestra no está contada.
- Menos 7,5/8,5: lo mismo pero necesita 2–3 puntos extra; es lo más probable de cumplir pero a cuota < 1,50 (solo 7,5 de 1,45 está por encima de 1,40).
- Líneas de equipo Menos 3,5: depende del árbitro y del marcador.

## BB Boost (cada pata ≥ 1,50 en el cupón; total ≥ 5,00)
La única línea de tarjetas con cuota ≥ 1,50 y «cumple» en ambos es **Total Menos 6,5 @1,78** (7 de 10 y 7 de 10; la más ajustada y la más expuesta a rojas). Menos 7,5 (1,45) y Menos 8,5 (1,27) cumplen más fuerte pero no llegan a la pata mínima de 1,50. Las líneas ≥ 1,50 sin cumple (Rosario Menos 3,5 @1,57, Boca Menos 3,5 @1,65, Más 5,5 @1,57, hándicap Boca +0,5 @1,53, 1T Menos 2,5 @1,62) son opciones de apoyo con cumple «no». El precio BB real hay que leerlo con `mc-leg`; no se calcula aquí. Nota: los combos ya registrados el 6-dic 14:58 (Menos 7,5 @1,45) son del formato cuota ≈ 3, no BB Boost (pata < 1,50).

## Predicción comprobable para el `guion`
«Total de tarjetas (puntos Betano) ≤ 6 (Menos 6,5): pocas faltas por la posesión de ambos y 5,55 puntos por partido de Tello.» Complemento: «Rosario no recibe más tarjetas que Boca (Rosario ≤ Boca)». Falla con roja o ≥ 7 puntos. Ya está en el `guion` Menos 7,5 @1,45 (la línea de 6,5 es la más estrecha del mismo guion).
