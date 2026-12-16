# Crystal Palace – Sunderland (EFL Cup, cuartos, 16-dic-2026 14:30 Bogotá) · Lectura de tarjetas

Fuentes: ficha (Sofascore, 10+10, directos 2), `informes/..._resultado.json` (modelo), catálogo Betano `bb/catalogo_1420_...json` (leído 19:20 UTC = 14:20 Bogotá), ValueStats (Bramall T., leído 15-dic 22:29), once oficial 14:20. Una sola lectura de cuotas.
**Límite:** Betano cuenta puntos (roja = 2), Flashscore/Sofascore de la ficha solo amarillas: la serie queda por debajo si hubo rojas (el árbitro tiene 0,06–0,10 rojas por partido, poco). Sin estadística por tiempo: las líneas de 1T no tienen ficha. Del árbitro solo hay lo de ValueStats; no se inventa nada más.

## Tabla de líneas candidatas (cuota 1,30–1,60)
| Línea | Cuota | Esperado | Colchón | L (Palace) | V (Sunderland) | Directos | Cumple 7/10 | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|
| Total Más 2,5 | 1,47 | 5,15 | +2,6 | 9 de 10 | 8 de 10 | 1 de 2 | Sí | 69,1 % | +1,5 % |
| Ambos reciben ≥1 tarjeta: Sí | 1,37 | (2,65 + 2,5; ambos ≥1: serie) | n/a | 10 de 10 | 9 de 10 | 2 de 2 (3-3 y 1-1) | Sí | 74,3 % | +1,8 % |
| Sunderland Menos 2,5 | 1,38 | 2,5 | 0,0 | 6 de 10 | 5 de 10 | 1 de 2 | No | 67 % (sim) | — |
| Hándicap Sunderland +0,5 (≥ que Palace) | 1,36 | — | — | 4 de 10 | 7 de 10 | — | No | — | — |
| Total Menos 4,5 | 1,36 | 5,15 | −0,7 | 4 de 10 | 4 de 10 | 1 de 2 | No | — | — |
Fuera de rango: Total Más 3,5 @2,00 (7/7, cumple), Palace Más 0,5 @1,22 y Sunderland Más 0,5 @1,14 (cumplen pero cuota baja), Palace Más 1,5 @1,95, Ambos ≥2 Sí @2,77 (L 3 de 10, V 7 de 10).

## Lectura punto por punto (ficha `estrategias/tarjetas_faltas.md`)
1. Árbitro: Bramall T. 4,30 tarjetas por partido en sus últimos 20 (4,20 amarillas + 0,10 rojas), 55 % de esos partidos pasó de 3,5; últimos 10 promedian 3,70; local 1,8 y visitante 2,4 amarillas. Histórico completo 124 partidos 3,79 amarillas. Carabao Cup: 3,00 (1 partido 26/27) y 3,67 (3 partidos 25/26): muestra de copa muy pequeña. A favor de Más 2,5 y de «ambos ≥1»; confianza media (n 20; el modelo encoge a ×1,02).
2. Qué se juegan: cuartos a partido único, sin empate (prórroga/penales), importancia alta, no es derbi. A favor (más tensión y posible prórroga, que suma minutos).
3. Estilo: Palace favorito (cuota 2,15 contra 3,35), 3-4-2-1 los dos. Favorito suele cometer menos faltas: leve en contra para el techo de Palace. Sunderland recibe más amarillas por partido que Palace según Bramall (2,4 contra 1,8): a favor de que Sunderland vea al menos 1.
4. Marcador: la ficha espera ~3 goles y Palace con 48 % de ganar; una goleada temprana bajaría tarjetas. Sin dato firme: neutro.
5. Faltas esperadas del modelo: 25,2 (zona de 26 en adelante sube tarjetas, ≤21 baja): neutro, algo a favor.
6. Directos (n 2): 3 y 3 tarjetas, 1 y 1: total ≥3 en 1 de 2, ambos ≥1 en 2 de 2. Muestra mínima.
7. Regularidad: tabla de arriba; «equipo con más»: Sunderland 2,07, Palace 3,00 (Sunderland ≥ Palace en 7 de 10 de sus partidos, solo 4 de 10 Palace), dependencia entre equipos no modelada en la ficha.
8. Nivel europeo: no aplica (Copa inglesa).

Discrepancia declarada: el esperado de la ficha es 5,15 y el modelo (con árbitro y contexto) da 3,79 de media (sd 2,14, p10–p90: 1 a 7). Aun así la p del modelo de Más 2,5 sale 69 %. Palace viene bajando (3,7 en los últimos 3 contra 5,4 de promedio).

## Las 2 mejores patas de tarjetas
1. **Ambos reciben ≥1 tarjeta: Sí @1,37** · L 10/10, V 9/10, directos 2/2, p modelo 74 %, EV +1,8 %; árbitro con 4,3 por partido y Sunderland con 2,4 amarillas de media.
2. **Total Más 2,5 @1,47** · L 9/10, V 8/10, directos 1/2, esperado 5,15, colchón +2,6, p modelo 69 %, EV +1,5 %; árbitro 4,3 por partido.
Aviso: las dos patas están muy correlacionadas (si ambos reciben una ya hay 2 y la tercera decide Más 2,5): sirven como par, pero no son independientes; el «X de 10 conjunto» exacto se calcula con `bb_conjunto.py` (no corrido aquí).

## Predicción comprobable para el `guion`
Total de tarjetas del partido (puntos) ≥ 3 y Palace y Sunderland con al menos una tarjeta cada uno al final de los 90 min. Rompen la predicción: gol temprano y goleada, o un partido con muy pocas faltas (< 21).
