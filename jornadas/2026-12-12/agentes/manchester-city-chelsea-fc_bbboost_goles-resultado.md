# BB Boost · Manchester City – Chelsea FC (12-dic 12:30 Bogotá) · agente goles-resultado

Fecha del análisis: 12-dic-2026. Fuentes (solo repo, sin navegador): `fichas/ficha_manchester-city-chelsea-fc.json/.md`, `informes/..._resultado.json`, `bb/candbb_...json`, `notas/`, `contexto/`, `previas_flashscore/`, `noticias/premier-j15-monkhouse.json`, `sofascore/` (series de 10 y directos), `onces_lectura_0102.md`, `arbitros/`. Cuotas: Betano, relectura 12-dic ≈ 01:05 Bogotá (una sola lectura; el precio real del cupón `mc-leg` NO se leyó). Criterios de tipsters sin verificar.

## Enfoque (qué ofrece Betano en mi familia)
Goles total / local / visitante (0,5 a 6,5), ambos marcan (Sí 1,52 · No 2,42), resultado 1X2 (1 @1,62 · X @4,40 · 2 @4,90), doble oportunidad (1X 1,20 · X2 2,35 · 12 1,21), 1T empate 2,52, 2T empate 2,95, descanso/final (9 combinaciones; City/City 2,37) y hándicaps. Nada inventado: lo de 1T/2T y descanso/final está en `informe_resultado.json`.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)

| # | Punto | Dato leído (n, fuente) | Lectura |
|---|---|---|---|
| 1 | Esperado de goles | Ficha (Sofascore, 10+10): City 1,4 = (1,5 a favor + 1,3 que concede Chelsea)/2; Chelsea 1,7 = (1,8 + 1,6 que concede City)/2; total 3,1. Mercado (λ de Betano): City 2,2, Chelsea 1,18, total 3,38. | **Sin dato firme / en tensión.** Para City Menos 2,5 la ficha ayuda (1,4 → colchón +1,1); el mercado lo contradice (2,2 → colchón +0,3). La ficha ve a Chelsea marcando más que City; el mercado ve lo contrario. |
| 2 | Qué se juega y ritmo | Notas: City 2º (27 pts), Chelsea 7º (22); no decisivo, no derbi, sin rotación anunciada, no necesita ganar ninguno. City jugó en el Camp Nou el 8-dic (Sofascore); Chelsea no tuvo copa europea. Guion de la nota: domina local, ritmo abierto. Contexto: goles City «bajando» (2,3 por partido en los últimos 3 contra 3,1 de promedio); en los 6 directos 2,2 goles de media. | **Mixto.** Nada en juego extra: ni sube ni baja el ritmo. Cansancio de City y tendencia a la baja favorecen City Menos 2,5; «domina + abierto» lo contradice. |
| 3 | Bajas y once | Once probable de Sofascore (12-dic 01:10, sin oficial). Chelsea sin João Pedro (su delantero), Reece James, Hato, Anselmino; City: Kovačić duda (mediocampo). | **A favor de City Menos 2,5 y de Chelsea poco filoso** (sin delantero titular); no cambia el guion del once probable según `onces_lectura_0102.md`. Sin once oficial: reevaluar. |
| 4 | Alertas del modelo | `alertas`: «la simulación sin contexto se aleja 20 pts del mercado». En las líneas de goles/ambos/1X2 la simulación y el mercado difieren ≤ 2 pts (p. ej. City Menos 2,5: sim 62,0 % · mercado 62,3 %); no pude ubicar qué línea provoca los 20 pts. | **El modelo NO se usa como argumento.** Además es circular: sus λ salen del mercado (`lambdas_mercado` 2,20 / 1,18). Se reporta p_modelo solo como cifra de apoyo. |
| 5 | Ambos marcan | Sí @1,52: City 8 de 10, Chelsea 5 de 10, directos 2 de 6 → **no cumple** (Chelsea 5). Chelsea marcó en 8 de 10 y City encajó en 9 de 10; BTTS bajo en Chelsea porque dejó la portería en cero 3 veces (3-0, 2-0, 2-0). | **En contra (no cumple) con matiz a favor** (City concede casi siempre). Ver veredicto. |
| 6 | Resultado / doble oportunidad | 1 @1,62: City ganó 2 de 10 (5 empates, 3 derrotas); Chelsea perdió 4 de 10; directos City 5 de 6. 1X @1,20: City 7 de 10, Chelsea 5 de 10 (no cumple); X2 @2,35: 8 y 6; 12 @1,21: 5 y 9. Probabilidad sin margen de Betano: 1 = 58,9 %, X = 21,7 %, 2 = 19,5 % (sobrerronda 4,9 %). Modelo: 61,2 / 21,2 / 17,6. | **En contra de «City domina por resultado»**: 2 victorias en 10 y 5 empates (Flashscore previa: «City sin ganar en 90 min en 9 de los últimos 11»). El mercado ya le da 59 %, mucho más que su racha. Ningún 1X2 cumple 7 de 10 en ambos. |
| 7 | Descanso/final y 1T/2T | Betano ofrece 1T Empate @2,52 (p sin margen ≈ 36,5 %), 2T Empate @2,95, descanso/final (City/City @2,37 p ≈ 39 %; Empate/City 4,65). Sin goles por tiempo en la ficha (Sofascore trae solo xG/remates de 1T, no goles). | **Sin regularidad: solo modelo y mercado.** El modelo coincide con el mercado (circular): sin argumento propio. |
| 8 | Hándicap | Betano: City −0,5 @1,62; −1 @2,50 (3 resultados); −0,75 @1,75; Chelsea +1,75 @1,42 (asiática, devuelve media). Modelo ≈ mercado (±2 pts). | **Sin dato propio.** Si el guion es «City contenido», Chelsea +1,5 @1,55 / +1,75 queda coherente, pero eso es otra familia que no me pidieron y no cumple ficha de regularidad (no hay ficha de hándicap). |

## Veredictos

### 1) Goles City Menos 2,5 @1,53 (elegible) → **CON CUIDADO** (SÍ solo si el combo asume «City contenido»)
| Criterio | Dato | Cumple |
|---|---|---|
| Regularidad | City ≤ 2 goles en 9 de 10; Chelsea concedió ≤ 2 en 8 de 10 | **cumple** (≥ 7 y ≥ 7) |
| Esperado vs línea | ficha 1,4 → colchón +1,1 (informativo); mercado 2,2 → +0,3 | a favor (ficha) / flojo (mercado) |
| Directos (n 6, Sofascore) | City 1,3,1,3,2,1 goles → ≤ 2 en 4 de 6; media 2,2 goles totales | neutral a favor |
| Modelo vs mercado | p modelo 62,1 % · mercado sin margen 61,1 % (1,53 vs Más 2,5 @2,40) · precio exige 65,4 % | EV −5,1 % con p modelo; con p 0,66 sería +1 % (informativo) |
| Contexto | City jugó Camp Nou el 8-dic, goles en baja, Chelsea sin delantero; PERO el guion de la nota dice «City domina, abierto» | mixto |
- p estimada honesta ≈ 62–67 % (el 9 de 10 sale de rivales variados y el mercado sabe que City hizo 27 goles en 14 de liga). Está al nivel del precio, no por encima.
- **Choque con el guion:** City Menos 2,5 es la pata que más pelea con «City domina, ritmo abierto» y con la previa. Con los λ del mercado (cálculo propio, Poisson independiente) P(City ≤ 2) = 62 %, pero **si se da el total ≥ 4 solo baja a 28 %, y si se da «ambos marcan + 3,5» (la previa) a 31 %**. O sea: esta pata y la previa casi no pueden acertar juntas.
- Cuota 1,53: está a 0,03 del mínimo 1,50 del BB; comprobar `mc-leg` (si el cupón la deja < 1,50, la pata sale).
- Encaja bien con las demás patas del principal (remates City Menos, tiros al arco City Menos, tiros al arco Chelsea Más): todas dicen «City sin gran volumen». Es un solo guion apostado cuatro veces: si City golpea temprano (46 % de gol del favorito antes del 35′ según el modelo), caen todas juntas.

### 2) Ambos marcan Sí @1,52 (variante) → **CON CUIDADO; NO si va junto a City Menos 2,5**
| Criterio | Dato | Cumple |
|---|---|---|
| Regularidad | City 8 de 10, Chelsea 5 de 10 | **no cumple** (Chelsea 5) |
| Directos (n 6) | 2 de 6 (media de goles 2,2) | en contra |
| Modelo vs mercado | p modelo 63,4 % · mercado sin margen 61,4 % · precio exige 65,8 % → EV −3,7 % | sin ventaja; modelo circular |
| Promedio simple de las dos regularidades | (8+5)/20 = 65 %; con directos ≈ 60 % | al nivel del precio, no encima |
| Previa Flashscore (Fisher) y noticia Monkhouse (bet365 @1,53) | a favor de Sí (los dos con 27 goles; Chelsea marcó en las últimas 3 visitas al Etihad, dato del artículo, no verificado en repo) | a favor, tipster sin verificar |
- Fallos probables: City deja el arco en cero (Chelsea sin João Pedro; Chelsea quedó en blanco 2 de 10) o Chelsea blanqueado.
- **Correlación:** BTTS Sí exige City ≥ 1, lo que quita la parte «City 0» de Menos 2,5. Con los λ del mercado: P(City ≤ 2 y BTTS) = 35,5 % frente a 0,62·0,61 = 38 % si fueran independientes, es decir correlación **negativa** (justo 2,8 de cuota justa frente a 1,53·1,52 = 2,33 de producto). No tiene sentido ponerlas juntas; Betano además achicaría el precio. Como variante sustituye a una pata, no se suma.
- Coherencia con el guion: encaja con «City domina + abierto» y con la previa; choca con el guion «City contenido» de las demás patas. Resumen: la variante pertenece a **otro** combo (guion abierto), no al principal.

## Predicción comprobable para el `guion` (a escribir antes del partido)
«City anota 1 o 2 goles en 90 min (no 3+) y el total queda en 2–3 goles; Chelsea marca al menos 1; City no gana por 2 o más.» Comprobables: City ≤ 2 goles (cuota 1,53), total Menos 3,5 (cuota 1,70, directos 5 de 6, L 5 de 10, V 7 de 10, no cumple). Si el partido acaba con ≥ 4 goles o City ≥ 3, el guion «City contenido» falló y no debe mezclarse con la previa «ambos + 3,5».

## Límites
- Sin once oficial ni precio real de cupón; una sola lectura de cuotas (≈ 01:05).
- El «20 pts» de la alerta no se localizó en una línea concreta; no se usa el modelo como argumento.
- Probabilidades conjuntas Poisson/market-λ son cálculo propio rápido (independencia entre equipos), no el simulador.
- Sin goles por tiempo: 1T/2T y descanso/final sin regularidad.
- n: 10 + 10 partidos (incluye 3 de Champions/Copa; City fatigado por el Camp Nou) y 6 directos con 3 de ellos anteriores a 2025.
