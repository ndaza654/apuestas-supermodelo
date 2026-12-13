# Auditoría de filtros: qué cambió entre el ranking del 8-dic y hoy (12-dic, 21:45 Bogotá)

Fuente: `registro/lineas.csv` + archivo (`LI.abrir()`), solo líneas jugables (medias; regla del 8-dic) y calificadas (se dio / falló / media; las nulas fuera) hasta la jornada del **12-dic**. Script: `python3 recoleccion/auditoria_filtros.py` → `registro/auditoria_filtros.json`. Stake plano de 1 unidad por línea (todas las que pasan el filtro, sin el «una por mercado y partido» del dashboard). IC95 por remuestreo de partidos (las líneas de un partido caen juntas).
Periodos: **antes** = 12-nov → 7-dic (lo que veía el ranking original); **después** = 8 → 12-dic (datos nuevos); **hacia adelante** = desde el 6-dic (v1 congelado el 5-dic). Límites: el ranking original no se guardó como archivo, se rehizo con el mismo método (cuota, K de 10, colchón, equipo/jugador, lado); cifras en la muestra, no prueban ventaja futura; pruebas BB no recalculadas aquí (se leen de `registro/balance_bb*.json`).

## 1. Los filtros con nombre del dashboard
| Filtro | Antes (≤ 7-dic) | Después (8–12-dic) | Lectura |
|---|---|---|---|
| **Prueba v1** (1,80–2,00 · ≥7 de 10 · colchón ≥10 % · equipo y jugadores) | n 396 · 59,6 % vs precio 53,1 % · **ROI +12,4 %** [+2, +23] | n 159 · 46,5 % vs 53,1 % · **ROI −12,6 %** [−29, +5] | **cayó** |
| v1 solo equipo | n 336 · +15,7 % | n 121 · −10,3 % | cayó |
| v1 solo jugadores | n 60 · −5,5 % | n 38 · −19,9 % | peor, ya negativo antes |
| Tu estrategia (1,40–2,20 · ≥7 · colchón >0) | n 3.788 · −1,6 % | n 1.245 · −4,3 % [−10, +2] | bajó 3 pts, sigue cerca de cero |
| Estricta (1,50–2,20 · ≥8 · colchón ≥10 %) | n 700 · −4,3 % | n 254 · −6,4 % | bajó poco |
| Solo regularidad (≥7, sin colchón) | n 3.909 · −1,5 % | n 1.278 · −4,3 % | igual que «Tu estrategia» |
| Colchón sin regularidad (K=5) | n 12.749 · −8,0 % | n 4.187 · −11,1 % [−15, −8] | peor y con intervalo claramente negativo |
| Protección (1,20–1,50 · ≥8) | n 3.607 · −4,1 % | n 1.128 · −8,6 % [−13, −4] | cayó |
| Sin filtro 1,80–2,00 (base) | n 12.387 · −20,4 % | n 4.292 · −26,2 % | sigue muy negativo |

- **Prueba v1 hacia adelante (desde el 6-dic): 188 líneas en 99 partidos, 50,0 % contra 53,2 % que decía el precio, ROI −6,4 % [−21, +9].** Por día: 6-dic +47 % (20 líneas), 7-dic −15 %, 8-dic −45 % (24), 9-dic −3 %, 10-dic −17 % (68, un solo día pesa mucho), 11-dic −38 % (6), 12-dic +12 % (40). Acumulado de todo: n 555, ROI +5,3 % [−3, +14].
- Criterio fijado el 5-dic: decidir con ≥ 150 partidos nuevos; hay 99. **Todavía no manda parar ni confirmar**, pero la cifra nueva está por debajo del precio y el intervalo ya incluye la pérdida. Hay que seguir sin tocar la v1.
- El filtro sigue «protegiendo» frente a no filtrar (−4 % contra −26 %): sube el acierto, pero no más que lo que ya paga la cuota.
- Subir el colchón no ayudó: v1 (equipo) con colchón ≥ 20 % pasó de +13,1 % a −18,4 %; sin colchón (solo ≥7 de 10) de +10,3 % a −7,2 %. Mismo patrón que decía la propuesta v2 del 5-dic (el colchón no aporta).

## 2. El ranking completo (399 combinaciones de cuota · K · colchón · equipo/jugador · lado, con ≥120 líneas antes)
- Las **25 mejores del «antes» promediaban +12,0 % (6.735 líneas) y en «después» promedian −7,5 % (2.531 líneas)**; solo 5 de las 25 siguen en positivo. Todas son variantes de la misma zona: cuota 1,70–2,00 y ≥7 de 10. Es la regresión a la media: un filtro elegido entre cientos por su pasado queda inflado.
- Las 399 juntas: −2,4 % antes y −5,2 % después; 56 de 399 positivas después.
- Mejor «después» entre las del top: «Menos» en 1,80–2,00 con ≥7 de 10 sin colchón: +14,6 % → **+1,1 %** (n 87), la única que se mantiene en cero; con «Más» cae de +9,7 % a −11,2 %. Un solo periodo de cinco días con n 87 no distingue entre mantenerse y ruido.

## 3. Por mercado (dentro de «Tu estrategia», 1,40–2,20 · ≥7 · colchón >0; n «después» ≥ 14)
| Mercado y lado | Antes | Después | Estado |
|---|---|---|---|
| Tiros al arco Más | −3,5 % (241) | **+8,7 %** (66) | subió |
| Jugador remates Más | −12,5 % (190) | **+1,5 %** (117) | subió (de negativo a cero) |
| Saques de meta Menos | +9,1 % (103) | **+26,0 %** (23) | subió, n chico |
| Faltas Menos | +6,3 % (52) | +56,4 % (14) [+13, +84] | subió, n 14: ruido probable |
| Tarjetas Menos | +14,4 % (192) | +4,6 % (55) | se mantiene en positivo, menos |
| Remates Más | +7,5 % (355) | +2,8 % (95) | se mantiene cerca de cero |
| Goles Más / Menos | −0,8 % / −1,9 % | −3,5 % / −5,0 % | planos |
| Córners Más | +1,9 % (279) | −2,7 % (71) | plano |
| **Córners Menos** | −9,2 % (244) | −9,8 % (64) | **consistentemente negativo** |
| Tarjetas Más | +6,6 % (174) | −13,2 % (57) | cayó |
| **Fueras de juego Menos** | +20,7 % (102) | **−33,0 %** (20) [−63, −1] | **cayó fuerte** |
| **Jugador faltas Más** | −14,0 % (81) | **−27,5 %** (59) [−48, −7] | **claramente negativo** |
| Jugador tiros al arco Más | −25,3 % (96) | −18,1 % (57) | negativo en los dos |
| Jugador atajadas Más | −11,5 % (45) | −23,2 % (25) | negativo |
- Dentro de la v1 (1,80–2,00) hay muy pocas líneas por mercado después (7 a 24): no se puede decir nada por mercado ahí.

## 4. Filtros que podrían ser nuevos (rebanadas mercado × lado × cuota × K, con ≥ 30 líneas en cada periodo; 51 evaluadas)
Las ocho variantes (seis rebanadas distintas) que dan ROI > 0 en los **dos** periodos están todas en cuota 1,40–1,60 (o 1,50–1,80) y con ≥7 de 10:
| Rebanada | Antes | Después |
|---|---|---|
| Tiros al arco Menos 1,40–1,60 · ≥8 | +7,2 % (66) | +9,5 % (30) |
| Tiros al arco Más 1,40–1,60 · ≥7 | +3,6 % (152) | +6,2 % (44) |
| Jugador remates Más 1,40–1,60 · ≥8 | +7,8 % (38) | +4,9 % (33) |
| Tarjetas Menos 1,40–1,60 · ≥7 | +6,8 % (118) | +3,8 % (37) |
| Remates Más 1,50–1,80 · ≥7 | +4,6 % (178) | +2,3 % (53) |
| Goles Menos 1,40–1,60 · ≥7 | +4,2 % (231) | +0,2 % (53) |
- Todas con acierto 3–5 puntos por encima del precio, pero **todos los intervalos de «después» cruzan cero** (p. ej. +6,2 % [−13, +25]). Entre las 51 rebanadas, 8 positivas en ambos periodos es lo que daría el azar casi tanto (15 positivas antes × 19 después ÷ 51 ≈ 6); la correlación entre periodos es 0,35, una persistencia débil.
- Sube mucho en «después» pero venía negativa: córners Más 1,50–1,80 (−3,4 % → +12,6 %, n 35) y jugador remates Más 1,50–1,80 (−19,2 % → +7,7 %, n 69). Es rebote, no historia.
- Lectura: si hay algo que merece vigilarse como v2 es la zona **cuota 1,40–1,60 con ≥7 de 10 en tiros al arco, tarjetas Menos y remates**, no la de 1,80–2,00; se prueba hacia adelante, no se cambia la v1.

## 5. BB Boost y mini BB (de `registro/balance_bb_historial.csv` y `balance_bb3.json`)
| Corte | Partidos | Ganados | Acierto | ROI con boost |
|---|---|---|---|---|
| 5-dic (congelado) | 57 | 13 | 22,8 % | +51,7 % |
| 7-dic | 65 | 15 | 23,1 % | +51,8 % |
| 12-dic | 78 | 16 | 20,5 % | **+34,5 %** |
- Desde el 5-dic: 21 partidos nuevos, 3 ganados (≈ 14 % contra ≈ 18 % que cubre el equilibrio); el ROI de ese tramo sale ≈ −12 % (derivado de las diferencias, aproximado). El acumulado sigue positivo gracias al boost del primer tramo; el intervalo de 12-dic es amplio (ROI con boost del principal +26,6 % [−28, +84]). Patas: 59,4 % contra 58,6 % del precio, es decir, sin ventaja en las patas.
- Cayó: «Goles Menos» (36 %) y «Córners Menos» (32 %) como pata. Funcionan: goles Más (84 %), remates Más (71 %), tarjetas (70 %).
- Mini BB «cuota27»: 100 partidos calificados, 39,0 % contra 36,9 % del precio, ROI +5,9 % [−20, +32]: estable y sin ventaja probada.

## 6. Resumen
- **Mejoraron:** tiros al arco Más, jugador remates Más (de negativo a cero), saques de meta Menos (n chico).
- **Se mantuvieron:** tarjetas Menos y remates Más (positivos, más bajos), goles y córners Más (planos), el filtro «Tu estrategia» (−2 a −4 %, cerca del precio).
- **Cayeron:** Prueba v1 (+12,4 % → −12,6 %), fueras de juego Menos (+21 % → −33 %), tarjetas Más, el BB Boost como conjunto (ROI +52 % → +35 %).
- **Siguen mal:** córners Menos, jugador faltas Más, jugador tiros al arco Más, jugador atajadas, «colchón sin regularidad».
- **Mensaje honesto:** ningún filtro supera al precio con intervalo por encima de cero; la v1 hacia adelante (−6 %, n 188) todavía no basta para decidir. El ranking inicial con +12 % era en gran parte regresión a la media.
