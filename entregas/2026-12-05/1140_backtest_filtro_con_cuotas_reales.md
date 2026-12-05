# Backtest del filtro con cuotas reales (goles 2,5) — 5-dic-2026 11:40 (Bogotá)

**Fuente:** `pruebas/backtest/datos.json` (football-data.co.uk, 5 grandes ligas + Brasil, 2000–2026; cuotas Over/Under 2,5 reales de cierre de la casa). Script: `pruebas/backtest/filtro_roi.py` (`python3 -I pruebas/backtest/filtro_roi.py`).
**Qué se probó:** filtro «Prueba» = cuota 1,80–2,00 · ≥ 7 de 10 en ambos equipos · colchón ≥ 10 % de la línea. Sin mirar el futuro (solo los 10 partidos previos de cada equipo). 37.186 partidos con ≥ 7 previos y cuota.
**Límite principal:** football-data trae cuota solo de goles 2,5 y 1X2. Córners, remates, tiros al arco, tarjetas y faltas tienen estadística pero NO cuota histórica: ahí solo se mide acierto, no plata. El BB Boost no se puede probar (no hay precio de Bet Builder histórico). Cuotas europeas de cierre; el usuario juega Betano.co.

| Periodo | Grupo | n | Acierto | Precio | ROI plano | IC95 |
|---|---|---|---|---|---|---|
| Todo | cuota 1,80–2,00 sin filtro | 17.782 | 49,8 % | 52,7 % | −5,6 % | −7,0 a −4,3 |
| Todo | + ≥ 7 de 10 | 438 | 51,1 % | 53,3 % | −4,1 % | −13,1 a +4,8 |
| Todo | + colchón ≥ 10 % | 5.231 | 50,5 % | 52,9 % | −4,6 % | −7,2 a −1,9 |
| Todo | **filtro completo** | 407 | 51,6 % | 53,2 % | **−3,2 %** | −12,5 a +6,1 |
| 2000–2014 | filtro completo | 189 | 49,2 % | 53,4 % | −7,8 % | −21,7 a +5,9 |
| 2015–2019 | filtro completo | 89 | 55,1 % | 53,3 % | +3,0 % | −16,1 a +21,8 |
| 2020–2026 | filtro completo | 129 | 52,7 % | 53,0 % | −0,7 % | −16,8 a +15,2 |
| 2020–2026 | filtro completo, Más | 83 | 48,2 % | 53,0 % | −9,3 % | −28,1 a +10,9 |
| 2020–2026 | filtro completo, Menos | 46 | 60,9 % | 52,9 % | +15,0 % | −12,7 a +40,9 |

## Lectura
- En goles 2,5 el filtro **no le gana al precio**: acierta 51,6 % contra 53,2 % que ya pagaba la cuota (ROI −3,2 %, IC cruza cero). Apostar a todo lo de cuota 1,80–2,00 sin filtro pierde −5,6 % (IC claramente negativo, el margen de la casa); el filtro recorta la pérdida pero no la vuelve ganancia.
- Pocas líneas pasan el filtro (407 de 17.782, ≈ 2 %): con n tan chico los intervalos son de ±10–20 puntos; ni «sirve» ni «no sirve» queda probado. El +15 % de «Menos» en 2020–26 (n 46) es ruido compatible con cero.
- Coincide con el hallazgo del 19-nov: el acierto del filtro es el que ya paga el precio.
- El +11,9 % de la simulación del 12-nov–5-dic (IC +0,4 a +22,3) es una muestra corta de la propia casa Betano y de varios mercados (jugadores, córners, remates): no se contradicen, pero este backtest no lo confirma para goles.

## Qué no se pudo medir (y cómo cerrarlo)
- Córners, remates, tiros al arco, tarjetas, faltas: acierto sí (ya está en la página «Backtest histórico»), plata no. Se mide hacia adelante con `registro/lineas.csv` (protocolo en `estrategias/dos_estrategias.md`).
- BB Boost: solo hacia adelante (precio real `mc-leg`).
