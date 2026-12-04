# Combos de un partido a ~2,7 (3 patas de 1,35–1,50): análisis por partido, 4-dic

**Fecha y hora:** 4-dic-2026 11:05 (Bogotá) · pedido del usuario de 10:56.
**Fuente de las cuotas:** Betano, UNA sola lectura el 3-dic ~22:27–00:20 (Bogotá). **No se leyó el precio real del cupón (`mc-leg`)** ni onces oficiales: el computador del usuario no estaba conectado hoy. El «precio» de cada combo es el **producto de cuotas** (estimado; el real suele quedar por debajo cuando las patas se parecen, mediana real/producto 0,98, rango 0,73–1,14 en los BB medidos).
**Límites:** sin onces oficiales (Bayern sin Kane, Musiala, Kimmich ni Neuer según los onces probables); Roma y Espanyol excluidos por pedido; relectura de cuotas y onces ≈ 1 h antes sigue pendiente (la hace el usuario cuando lo pida). Probabilidades: producto de las p del modelo (el modelo da p por debajo del precio en las 4 piernas de Bayern) y simulación histórica; sin ventaja demostrada.

## ¿Qué rango de cuota por pata conviene? (`recoleccion/rango_cuota_patas.py` → `registro/rango_cuota_patas.json`)
89.078 líneas de equipo ya calificadas en 513 partidos (26-nov→3-dic + archivo), cuotas y resultados reales de Betano. Combos simulados de un partido (familias distintas, producto 2,4–3,4):
| Esquema | partidos | acierto del combo (IC 95 %) | lo que dice el precio | ROI al producto | ROI con precio al 90 % |
|---|---|---|---|---|---|
| 2 patas ~1,6 (todas) | 491 | 35,9 % (33,8–38,1) | 39,0 % | −8,2 % | −13,8 % |
| **3 patas 1,35–1,50, todas con «cumple»** | 241 | **38,4 % (33,8–43,1)** | 35,5 % | **+8,4 %** | **+1,4 %** |
| 3 patas 1,35–1,50, sin exigir «cumple» | 403 | 31,3 % | 35,4 % | −11,9 % | −17,6 % |
| 4 patas ~1,28 (con cumple) | 256 | 33,5 % | 39,2 % | −14,6 % | −19,7 % |
| 5 patas ~1,2 (con cumple) | 189 | 34,7 % | 40,5 % | −14,5 % | −19,6 % |
| 6 patas ~1,15 (con cumple) | 87 | 33,7 % | 40,6 % | −17,0 % | −22,0 % |
- Tu intuición se sostiene: **3 patas de 1,35–1,50 con «cumple» en las tres** es el único esquema que no pierde; más patas con cuotas menores (1,20–1,30) pierden más y se caen más seguido por una sola pata (38–45 % de sus fallos).
- Pata suelta en 1,35–1,50: con «cumple» 71,0 % (precio 70,8 %); sin «cumple» 65,1 % (precio 70,1 %, −4,9 pts). El «cumple» pesa porque quita las patas malas.
- Familias en 1,35–1,50 (todas): tarjetas −1,1, goles −1,0, fueras −1,5, tiros al arco −2,3, córners −3,8, saques de meta −5,9, **remates −7,7 puntos** frente al precio: remates y córners son los que más fallan; evitar apilar «remates Menos» (regla de una sola).
- Cautela: el IC del 38,4 % (33,8–43,1) incluye el precio (35,5 %): **no es una prueba**; muchas comparaciones, pistas.

## Combos del día (3 patas, todas con «cumple»; registrados en `bb/bb_boost_resumen.json`, `formato: cuota27`)
Probabilidad honesta de cada trío = producto de las p del modelo (≈ 29–33 %) frente a lo que exige el precio (≈ 37 %): están **en el precio, no por encima**. Monto sugerido: 0,5–1 u. Ninguno es BB Boost (total < 5,00).

### 1) Bayern – Paderborn (14:30) · cuota ≈ 2,70 · p modelo 31 %
- **Tarjetas Bayern Más 0,5 @1,39** (Bayern 10/10; árbitro Dingert 4,46 amarillas; Paderborn viene presionando). **Córners totales Menos 12,5 @1,39** (8/10 y 8/10; esperado 8,9; el mercado centra en ~10,8). **Remates Bayern Menos 25,5 @1,40** (8/10; ojo: Betano centra los remates de Bayern en ~23,5, el colchón «8,2» de la ficha NO es margen real: son ≈ 2).
- **Juntas:** Bayern 7 de 10, Paderborn 9 de 10 (tarjetas: solo amarillas). Variante: cambiar remates por **tiros al arco totales Menos 13,5 @1,36** (7/10 y 7/10; cuota 2,63).
- **Qué la rompe:** goleada de 5+ (Bayern 5+ goles en cada victoria local del año): sube remates y córners. Una pata «Menos» de remates = la única; no se apila con la de tiros al arco.
- Lo mejor de este partido es la combinación; no la subo a goles Menos 5,5 (@1,33, bajo rango).

### 2) Toulouse – PSG (14:45) · cuota ≈ 2,64 · p modelo 33 %
- **Tiros al arco Toulouse Más 2,5 @1,38** (10/10 y 8/10 del rival concede; esperado 4,85; directos 4/6). **Córners Toulouse Más 2,5 @1,47** (8/10 y 8/10; directos 5/6; esperado 4,1). **Fueras totales Menos 4,5 @1,30** (9/10 y 8/10; directos 4/6; pata 1,30, un punto bajo el rango; familia que históricamente se da).
- **Juntas:** Toulouse 7 de 10, PSG 6 de 10. Mejor que la combinación inicial (fueras PSG Menos 1,5 @1,50: colchón 0,45 y conjunto 6/10 · 4/10).
- Contexto a favor: Toulouse en racha en casa (3 goles en 3 de 4), PSG con 6 de 7 salidas con ambos marcando → partido abierto (más tiros para el local). **Descartado a propósito:** tarjetas totales Menos 4,5 (árbitro Vernice 4,34 amarillas + 0,19 rojas: el contexto la contradice) y remates PSG Menos 18,5 (contradice el guion de dominio visitante).
- **Qué la rompe:** gol temprano de PSG y Toulouse replegado (pocos córners y tiros).

### 3) Sporting – Marítimo (15:15) · cuota ≈ 2,65 · p modelo 33 %
- **Remates Marítimo Más 5,5 @1,38** (7/9). **Tiros al arco Marítimo Más 1,5 @1,35** (8/9). **Goles Sporting Menos 3,5 @1,42** (9/10; directos 4/6).
- **Juntas:** Sporting 9 de 10, Marítimo 7 de 9: el mejor conjunto del día.
- Contexto: Marítimo 16.º (DLLLL) necesita ganar → algo de iniciativa; Sporting local a cuota 1,14. **Qué la rompe:** goleada de 4+ (Marítimo concede ≈ 2,1 por partido); la pata de goles es la frágil. Una unidad más segura: goles Sporting Menos 4,5 @1,16 (paga poco).

### 4) Farul – FCSB (13:00) · cuota ≈ 2,64 · p modelo 29 % · CON RESERVAS
- **Remates totales Más 25,5 @1,38** (8/10 y 7/8). **Tiros al arco totales Más 7,5 @1,32** (9/10 y 7/9; directos 6/6). **Córners FCSB Más 4,5 @1,45** (7/10 y 7/9; colchón 1,3).
- **Juntas:** Farul 6 de 10, FCSB 4 de 8: **conjunto bajo**. Guion de FCSB dominando remates y córners lo respalda, pero la pata de córners es la débil. La alternativa de mejor conjunto (tarjetas totales Menos 5,5 @1,35; 8/10 y 6/8) la contradice el árbitro (Fesnic, 5,39 amarillas y 0,23 rojas: el más alto del día), así que no la uso. Monto 0,5 u o saltarlo.

## No se arma
- **Galatasaray–Rizespor (12:00):** el mejor trío (tiros al arco Rizespor Más 2,5 + remates Galatasaray Menos 22,5 + goles Menos 4,5) da 4 de 10 conjunto y la tercera pata contradice los directos (promedio 4,6 goles); sin Osimhen ni Leão. Sin trío limpio.
- **Al-Nassr–Al-Qadsiah (12:30):** solo 2 patas con respaldo (4 líneas con «cumple» en el rango). **Pisa, Sheffield–West Ham, Brugge, Union–Westerlo:** sin trío con «cumple» y contexto a la vez. **Al-Ahli y Pardubice** ya empezaron. **Roma y Espanyol:** excluidos por pedido.

## Qué falta
Relectura de cuotas y onces oficiales ≈ 1 h antes (cuando el usuario conecte el computador): si cambian onces (Bayern, Galatasaray) o una pata baja de 1,35, se rehace. Precio real del cupón sin leer: el producto puede quedar 0–30 % por encima.
