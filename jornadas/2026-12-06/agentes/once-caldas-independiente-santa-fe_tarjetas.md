# Tarjetas · Once Caldas – Independiente Santa Fe (6-dic-2026, 18:30 Bogotá)

Fuentes: ficha (Sofascore/Flashscore, 10 + 10 + 6 directos), `betano/` leído 6-dic 02:52 UTC, catálogo BB refrescado 17:10 Bogotá, `contexto/`, `notas/` (leídas 5-dic 23:25), `arbitros/` (ValueStats, 5-dic 22:36). Sin onces publicados.

## Enfoque de mercados
En este partido pesan tarjetas de equipo (Santa Fe Menos 3.5 es la línea con más respaldo), goles Menos (ya cumplen 7 de 10 en ambos) y córners. Tarjetas de jugador no se analizan aquí (sin once).

## Límites (siempre)
- Betano cuenta puntos (roja = 2); la serie trae solo amarillas, así que queda por debajo si hubo rojas. Árbitro: 0,25 rojas por partido en sus últimos 20, de modo que en líneas ajustadas (5.5 total, 3.5 Santa Fe) una roja decide.
- Las líneas de 1T no tienen estadística por tiempo.
- La ficha no modela la dependencia entre equipos: «ambos con N» y «más que» van con series por equipo y Poisson independiente (mi cálculo, referencia).
- Santa Fe trae un partido atípico en su serie (8 amarillas, 12 en total, el más reciente), que infla su promedio: 2,6 con él, 2,0 sin él.

## Lectura de tarjetas (cada punto de `estrategias/tarjetas_faltas.md`)
1. **Árbitro:** Bismark Santiago Pitalua. Últimos 20 (27-jul a 2-dic): 4,7 amarillas + 0,25 rojas = 5,2 puntos Betano (4,95 contando roja como 1); superó 3,5 en 75 %, 4,5 en 55 %, 5,5 en 35 % (tarjetas, no puntos); 0,2 penales por partido. Historial 106 partidos: 5,53 amarillas. Muestra de 20 (liga local), confianza media. Veredicto: **neutral para el total 5.5** (5,2 puntos queda justo por debajo de 5,5; 35 % superó 5.5, parecido al 4 de 10 de las series) y **a favor de Más en líneas bajas** (75 % superó 3.5). No contradice los Menos, pero tampoco los sostiene.
2. **Qué se juegan:** Liga, Finalización, Grupo A, ronda 5. Once Caldas 4.º (4 pts, GF 2 GC 5), Santa Fe 3.º (5 pts, GF 5 GC 3). Notas: importancia alta, decisivo = sí, derbi no. **A favor** de más tensión (+). La tabla solo tiene 4 PJ; no leí qué clasifica exactamente.
3. **Estilo:** guion base: Once Caldas domina (modelo 48 / 28 / 24), ritmo cerrado. Posesión 47,7 % local y 45,8 % visitante en sus series (sin favorito claro por posesión). **A favor de Santa Fe con más tarjetas** si defiende más; **en contra** de que el local comete faltas «de dominador». Sin dato de presión.
4. **Marcador:** cerrado/tardío = más tarjetas (+); goleada = menos. El modelo espera 2,1 goles, Menos 3.5 cumple 9 y 9 de 10: marcador cerrado probable. **A favor de Más tarjetas en el tramo final**; no cambia la lectura del total.
5. **Faltas esperadas:** 20,25 total (9,95 + 10,3; ≤ 21 baja tarjetas). **En contra** de Más. Betano no ofrece línea de faltas aquí (dato sin mercado).
6. **Directos (6):** totales 4, 3, 3, 4, 10, 8 (media 5,3); Once Caldas ganó 2, Santa Fe 2, empates 2. Los dos picos (10 y 8) elevan la media; 4 de 6 quedaron ≤ 5. **Neutral**, apenas a favor de Menos 5.5 (4 de 6).
7. **Regularidad / ambos con N / equipo con más:** ver tabla y secciones 5. Ninguna línea de tarjetas llega a 7 de 10 en ambos.
8. **Nivel europeo (×1,04):** no aplica (liga colombiana). Sin dato.

## Tabla por línea (cuotas Betano; L = Once Caldas, V = Santa Fe, ver nota)
Nota: en las líneas «total» L y V son las series completas de cada equipo (propias + del rival). En «local»/«visitante», L = veces que el local se quedó en el lado de la línea y V = veces que el rival concedió ese lado; no son cuatro muestras distintas.

| Línea | Lado | Cuota | Esperado | Colchón | L | V | Directos | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|---|
| Total 5.5 | Más | 1.67 | 5,25 | −0,25 | 4 de 10 | 4 de 10 | 2 de 6 | no | 0,602 | +0,01 |
| Total 5.5 | Menos | 2.12 | 5,25 | +0,25 | 6 de 10 | 6 de 10 | 4 de 6 | no | 0,398 | −0,16 |
| Once Caldas 2.5 | Más | 1.75 | 2,3 | −0,2 | 3 de 10 | 5 de 10 | 2 de 6 | no | 0,577 | +0,01 |
| Once Caldas 2.5 | Menos | 2.02 | 2,3 | +0,2 | 7 de 10 | 5 de 10 | 4 de 6 | no (V 5) | 0,423 | −0,15 |
| Santa Fe 3.5 | Más | 2.12 | 2,95 | −0,55 | 4 de 10 | 2 de 10 | 1 de 6 | no | 0,461 | −0,02 |
| Santa Fe 3.5 | Menos | 1.67 | 2,95 | +0,55 | 6 de 10 | 8 de 10 | 5 de 6 | no (L 6) | 0,539 | −0,10 |
| 1T 2.5 | Más | 2.35 | sin dato | sin dato | sin estadística por tiempo | | | no | 0,382 | −0,10 |
| 1T 2.5 | Menos | 1.55 | sin dato | sin dato | sin estadística por tiempo | | | no | 0,618 | −0,04 |

Detalle de las series (más reciente primero). Once Caldas propias: 2,1,1,0,6,1,3,4,2,2; concede: 2,3,3,6,4,4,3,4,1,3. Santa Fe propias: 8,2,3,2,0,1,2,1,4,3; concede: 4,4,1,3,1,2,1,2,3,3. Totales Once Caldas (media 5,5) y Santa Fe (media 5,0). Tendencia últimos 3: Once Caldas 4,0 contra 5,5; Santa Fe 7,3 contra 5,0 (solo por el partido de 12).

## «Ambos con N tarjetas» y «Más tarjetas que» (series por equipo; dependencia no modelada)
Betano ofrece N = 1 (Sí 1.08 / No 7.10) y N = 2 (Sí 1.42 / No 2.75); no hay N = 3.
| Selección | Cuota | Once Caldas ≥ N (propias) | Santa Fe ≥ N (propias) | Ambos a la vez, por equipo (L / V) | Directos (ambos) | Poisson indep. (λ 2,3 y 2,95) | EV con p de series / Poisson |
|---|---|---|---|---|---|---|---|
| Ambos ≥ 1 Sí | 1.08 | 9 de 10 | 9 de 10 | 9 / 9 de 10 | 6 de 6 | 0,853 | −0,03 / −0,08 |
| Ambos ≥ 2 Sí | 1.42 | 6 de 10 | 7 de 10 | 5 / 5 de 10 | 3 de 6 | 0,531 | −0,29 / −0,25 |
| Ambos ≥ 2 No | 2.75 | — | — | falla 5 / 5 de 10 | 3 de 6 | 0,469 | +0,38 / +0,29 |

«Ambos ≥ 2 Sí» queda en 5 de 10 y 5 de 10: no cumple y el precio (p implícita 0,70) pide más de lo que dan los datos. «Ambos ≥ 1 Sí» es casi seguro pero a 1.08 no entra en un BB (pata < 1,50). «Ambos ≥ 2 No» tiene EV positivo en los datos, pero solo 5 de 10 y 3 de 6: es una pista, no cumple.

**Equipo con más tarjetas (empate incluido):** Once Caldas 2.95, empate 4.75, Santa Fe 1.88.
- Series: Once Caldas más que el rival en 2 de 10 (empató 3, menos 5); Santa Fe más en 4 de 10 (empató 1, menos 5). Directos: 2 / 2 / 2 (local, empate, visitante).
- Poisson independiente: Once Caldas 0,305, empate 0,172, Santa Fe 0,523. EV: 2.95 → −0,10; 4.75 → −0,18; 1.88 → −0,02.
- Lectura: Santa Fe más tarjetas es la dirección del precio y de los datos, pero la serie la apoya solo en 4 de 10 (y con el partido atípico de 8). No cumple; sin colchón claro. Con ±1 roja cambia.

## Contexto de ESTE partido (qué respalda cada pata: regularidad, contexto o ambos)
- Contexto a favor de Más: decisivo (4.º y 3.º, ronda 5), Santa Fe viene subiendo (7,3 en últimos 3), árbitro con 4,7 amarillas y 0,25 rojas.
- Contexto a favor de Menos: faltas esperadas 20,25 (bajas); Once Caldas viene bajando (4,0 en últimos 3); partido esperado cerrado con pocos goles (2,1); árbitro 5,2 puntos por debajo de 5,5.
- Resultado: no hay contexto fuerte en una sola dirección. Tarjetas Menos de Santa Fe se apoya en regularidad (8 de 10 propias, 5 de 6 directos); lo que no hay es contexto: el árbitro y la tabla empujan hacia arriba. El modelo (0,54) está bastante más abajo que la serie (≈0,66 con Poisson).
- Tabla: solo 4 PJ y sin leer qué se juega exactamente; onces sin publicar (rotación, bajas y árbitro designado no cambian).

## Desacuerdo clave: series contra modelo
Con λ = 5,25 (ficha), P(total ≥ 6) ≈ 0,43 y las series dan 4 de 10; el modelo de la ficha da 0,60 a Más 5.5 y el mercado sin margen 0,57. El modelo parece contar roja como 2 y el árbitro (5,2). Esto explica que el EV del modelo sea negativo en todos los Menos. Para el usuario: **los Menos de tarjetas tienen respaldo de series pero el modelo y el mercado piensan lo contrario**; si falla, suele ser por una roja o por un partido de 7+.

## Lo que rompe cada línea
- Santa Fe Menos 3.5: roja de Santa Fe (cuenta 2), repetición del partido de 8; un partido cerrado y de necesidad la sube. Precio BB real 1,67 verificado en el catálogo 17:10.
- Once Caldas Menos 2.5: Once Caldas llegó a ≥ 3 en 3 de 10 y Santa Fe concede ≤ 2 en solo 5 de 10; si el local tiene que defender un marcador corto o ir perdiendo, la línea cae. Una roja la rompe sola.
- Total Menos 5.5: roja, penal, partido tardío; modelo 0,40, la más frágil del catálogo (`pata_mas_fragil`).
- 1T Menos 2.5: nada que medir (sin estadística por tiempo); solo modelo 0,62 y guion «cerrado».
- Combinar varias tarjetas Menos en un BB: están muy correlacionadas (Menos 3.5 de Santa Fe casi contenida en Menos 5.5 total): Betano baja el precio y se duplica la misma causa de fallo.

## Mejores líneas (cuota ≥ 1,50 preferidas)
1. **Santa Fe Menos 3.5 @1.67** (V 8 de 10, L 6 de 10, D 5 de 6, esp. 2,95, colchón +0,55). La mejor de tarjetas. No cumple solo por L (6).
2. **Once Caldas Menos 2.5 @2.02** (L 7, V 5, D 4 de 6, esp. 2,3, colchón +0,2). Colchón mínimo; sirve de cuota alta.
3. **Total Menos 5.5 @2.12** (6 y 6, D 4 de 6, colchón +0,25). El modelo la rechaza (0,40); usar solo si el usuario acepta una pata de tarjetas fuerte.
4. **1T Menos 2.5 @1.55** (sin estadística; solo contexto «cerrado» y modelo 0,62).
5. Marca ≥ 1,40 sin cumplir: Ambos ≥ 2 Sí @1.42 (5 y 5 de 10): **no recomendable**.
Dónde está el valor mejor: más tarjetas que, Santa Fe @1.88 (EV ≈ −0,02; no hay ventaja).

## Combinación BB con tarjetas (catálogo 17:10, 6 patas candidatas, precios no verificados con mc-leg)
Producto 5,32 para «Goles Once Caldas Menos 1.5 (1.75) + Santa Fe tarjetas Menos 3.5 (1.67) + Goles Menos 2.5 (1.82)» con p_sim 0,226 y stress 0,202; combinar con 1 sola pata de tarjetas. «Santa Fe Menos 3.5 + total Menos 5.5» no se recomienda en el mismo combo. Para el BB real: leer mc-leg y los onces antes de enviar; esta lista no llena la ficha de `bb_ficha.py`.

## Predicción comprobable para el `guion`
- **Santa Fe termina con ≤ 3 puntos de tarjetas (Betano; amarilla 1, roja 2)**, cuota 1.67 en la línea Menos 3.5. Se rompe con una roja de Santa Fe o con 4+ amarillas.
- Segunda: total de tarjetas ≤ 5 puntos (Menos 5.5), con menos confianza.
Ambas se califican con el resultado real (Sofascore + Flashscore).
