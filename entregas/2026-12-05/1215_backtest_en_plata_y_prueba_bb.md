# Backtest en plata (10.000 COP por apuesta) y prueba del armado del BB Boost — 5-dic-2026 12:15 (Bogotá)

Fuente: `pruebas/backtest/datos.json` (50.408 partidos, 6 ligas, 2000–2026, football-data). Scripts: `pruebas/backtest/filtro_roi.py` y `pruebas/backtest/bb_prueba.py`.
Límites: cuota real solo en goles 2,5 y 1X2; córners, remates, tiros, faltas y tarjetas tienen estadística pero NO precio; no existe precio histórico de Bet Builder.

## 1. Filtro en goles 2,5 (cuota real), 10.000 por apuesta
| | Apuestas | Jugado | Resultado | Rango razonable |
|---|---|---|---|---|
| Todo lo de cuota 1,80–2,00, sin filtro | 17.782 | $177.820.000 | ≈ −$9.960.000 | −$12,4 M a −$7,6 M |
| Filtro completo | 407 | $4.070.000 | ≈ −$130.000 | −$509.000 a +$248.000 |
Acierto 51,6 % contra 53,2 % que paga el precio. En goles 2,5 el filtro no es rentable (ni prueba serlo); el rango incluye cero por la poca muestra.

## 2. Armado del BB Boost: cómo se probó
Sin precios históricos de Bet Builder el precio de cada pata es un SUPUESTO (mezcla del acierto base de la liga y la forma de los dos equipos, margen 6 %; goles 2,5 usa cuota real). Lo real es si las 3 patas SE DIERON juntas. Triples de un partido, 3 familias distintas (goles, córners, remates, tiros, faltas, tarjetas), cada pata ≥ 1,50, 10.000 por combo; filtro (≥ 7 de 10 en ambos + colchón ≥ 10 %) contra patas al azar.
- Triples del filtro: 430 combos, patas dadas 68 %, las 3 juntas 36,5 % (si fueran independientes serían ≈ 31 %: las patas se dan juntas algo más de lo que dicen las cuentas). Precio medio del producto 4,26.
- Precio de cupón = producto: +$3,5 M con boost (+82 %); si Betano baja el precio al 70 % del producto: +$1,07 M (+24,8 %, IC +9,6 a +41,3). Los del azar con precio al 70 %: −$69,7 M (−17,9 %).
- Solo combos que cumplen la regla del BB Boost (precio ≥ 5,00): el filtro deja **47 combos** en 26 años (ganó 19,1 % contra equilibrio 15,3 %; +$110.913, IC −46,7 % a +98,4 %): muy poca muestra. Con precio al 70 % del producto queda 1 combo.
## 3. Lectura
- El resultado depende de cuánto baje Betano el precio (en un boleto real 5,17 → 3,00, ≈ 58 %); con esa rebaja los combos al azar pierden, y los del filtro no llegan a 5,00 casi nunca con precios supuestos.
- El precio supuesto no es el del mercado real (que conoce mejor los equipos): lo que dice el histórico es una cota optimista, no una ganancia.
- La mejor evidencia del BB sigue siendo la propia: 115 BB de un partido del usuario +29,4 % (`registro/analisis_historial_boletos.json`) y la prueba hacia adelante de `estrategias/dos_estrategias.md`.
