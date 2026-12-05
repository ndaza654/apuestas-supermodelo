# Simulación histórica: 10.000 a cada línea del filtro + 10.000 a cada BB Boost principal
**Fecha y hora:** sáb 5-dic-2026, ≈ 11:35 (Bogotá). **Datos:** `registro/lineas.csv` + archivo (12-nov → 5-dic, 27 jornadas, líneas calificadas) y `registro/balance_bb.json`. **Script:** `python3 recoleccion/simular_filtro_plano.py`.
**Filtro (captura «Prueba» de Mi estrategia):** cuota 1,80–2,00 · ≥ 7 de 10 en ambos equipos (jugadores: ≥ 7 de 10 propio y titular ≥ 0,7) · colchón ≥ 10 % de la línea · equipo y jugadores · Más y Menos. Sin «nulas» (se devuelve la apuesta); las «medias» pagan la mitad.
**Límites:** es en la muestra: el filtro se vio sobre estos mismos datos, no prueba ventaja futura. Cuotas = las leídas del registro (no la de cierre); el +25 % del boost se supone (el cupón lo mostró en una ganada); la regularidad de jugador del CSV puede diferir un poco de la que recalcula el dashboard; muchas líneas son del mismo partido y caen juntas.

## Resultado
| | Apuestas | Ganadas | Precio decía | Apostado | Neto | ROI |
|---|---|---|---|---|---|---|
| Filtro, todas las que pasan | 367 | 217 (59,1 %) | 53,1 % | $3.670.000 | **+$435.200** | +11,9 % |
| Filtro, una por partido-mercado-equipo | 362 | 213 (58,8 %) | 53,1 % | $3.620.000 | +$407.800 | +11,3 % |
| BB Boost principal con precio real, con boost | 53 | 13 (24,5 %) | 17,9 % | $530.000 | **+$316.250** | +59,7 % |
| BB Boost, sin boost | 53 | 13 | 17,9 % | $530.000 | +$173.000 | +32,6 % |
| **Filtro + BB con boost** | | | | ≈ $4,2 M | **≈ +$751.000** | ≈ +18 % |
Peor caída desde un máximo: filtro −$88.800, BB −$50.000, combinados −$58.950; 9 de 27 días en negativo.

## Qué tan firme es
- **Intervalo del filtro (remuestreo por partido, 217 partidos):** ROI de +0,4 % a +22,3 %: apenas por encima de cero. **BB con boost:** −11 % a +138 % (53 combos).
- **En dos mitades:** 12–25 nov 157 líneas, +6,0 %; 26 nov–5 dic 210 líneas, +16,2 %. Positivo en las dos.
- **Qué lo hace funcionar:** el mismo rango de cuota sin filtro rinde −17,4 % (14.424 líneas). Solo «≥ 7 de 10» (sin colchón): 358 líneas, +14,1 %. Solo colchón ≥ 10 %: −0,8 %. El colchón no añade nada sobre el 7 de 10 en esta muestra.
- **Por tipo:** equipo 307 líneas +15,3 %; jugadores 60 líneas −5,5 %. Menos +17,3 % (184), Más +8,5 % (164).
- **Por mercado (con filtro):** tarjetas Menos 13 de 15 (+65 %), remates Más 70 % (+32 %), córners Más +32 %, tiros al arco Menos +25 %, goles Más +25 %; en contra: tarjetas Más 33 % (−38 %), tiros al arco Más −14 %, anota o asiste y tiros al arco de jugador (−29 % y −36 %).
- **Exposición:** hasta 52 líneas en un día ($520.000 sin contar los BB); 367 apuestas en 217 partidos.
