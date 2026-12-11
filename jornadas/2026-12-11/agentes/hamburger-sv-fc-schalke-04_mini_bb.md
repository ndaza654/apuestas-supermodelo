# Mini BB (cuota27) · Hamburger SV – Schalke 04 · Bundesliga J13 · 14:30 Bogotá

**Trío elegido: Córners totales Menos 11,5 @1,30 + Tarjetas totales Menos 5,5 @1,38 + Remates Hamburgo Menos 16,5 @1,50.** Precio real 2,55 (producto 2,69). **Conjunto (en cuántos de sus últimos 10 se dieron las 3 patas a la vez): Hamburgo 6 de 10 · Schalke 6 de 10** (comprobado con `bb_conjunto.py`). **Calidad: media**: conjunto 6 y 6 pero la p del modelo (0,343) queda por debajo de lo que exige el precio (1/2,55 = 0,392; 87 %).

Fuentes y límites: precio real de Betano leído el 11-dic ≈ 12:30 Bogotá (una sola lectura; cuota por pata del cupón no leída); ficha de 10 partidos; contexto y notas; árbitro de ValueStats/Sofascore; previa de Flashscore; once PROBABLE de Sofascore (11-dic ≈ 00:06), el oficial sale ≈ 1 h antes. Tarjetas de la ficha = solo amarillas (Betano cuenta puntos). Los 5 directos son anteriores (casi seguro de 2. Bundesliga; la fecha no se leyó). Criterios de tipsters sin resultados verificados. `alertas` del modelo: ninguna. No hay `guion` escrito en `notas/`.

## Contexto del partido (solo hechos leídos)
- **Tabla:** Hamburgo 11º (16 pts, goles 12-25 en 12 partidos, invicto en 4 en casa, viene de ganar); Schalke 16º (7 pts, 6-20, puesto de repesca, sin ganar desde septiembre). Schalke necesita ganar (lectura mía de la tabla); Hamburgo no.
- **Previa Flashscore (Pennington):** gana Hamburgo (local ganó 3 de sus últimos 4 en casa; Schalke perdió 4 de sus últimos 5). Argumentos: Hamburgo sin perder en los últimos 7 directos, menos de 5 córners en 5 de sus últimos 7 en casa, Schalke solo 6 goles en liga.
- **Modelo:** Hamburgo 42,7 % · empate 25,8 % · Schalke 31,6 %. Primer gol: local 52 %.
- **Árbitro Hempel:** ValueStats (últimos 20): 4,8 amarillas + 0,25 rojas = 5,3 puntos Betano por partido, 4 penales; superó 3,5 en 75 %, 4,5 en 60 % y 5,5 en 50 %; sus últimos 10 de esa muestra promedian 4,0. Historial de 53: 4,58 amarillas. Sofascore: 4,48 amarillas y 0,11 rojas en 102 partidos. La Bundesliga promedia 4,3 puntos.
- **Once probable:** Hamburgo 3-5-2, Schalke 3-4-2-1. Bajas Hamburgo: Nadir, Muheim, Remberg, Omari, Poulsen; Schalke: Lasme, Ebimbe, Wöber (motivo y posición no leídos). Oficial: pendiente.

## Pata por pata
**1. Córners totales Menos 11,5 @1,30**
- Regularidad: Hamburgo 8/10 · Schalke 10/10 (partidos con ≤11 córners); directos 2/5; esperado 8,6; colchón +2,9; p modelo 0,731.
- A favor: la mayor regularidad del trío y 3 córners de margen sobre lo esperado; la previa dice que Hamburgo tuvo <5 córners en 5 de 7 en casa; Hamburgo concede 4,7 y Schalke hace 3,5.
- En contra: Schalke necesita ganar y empujaría (más córners si va perdiendo); los 5 directos promediaron 11,8 (3 de 5 pasaron 11,5); los dos juegan con carrileros. Respaldo: **regularidad** (contexto mixto).
- Once: sin efecto claro.

**2. Tarjetas totales Menos 5,5 @1,38**
- Regularidad: Hamburgo 7/10 · Schalke 8/10 (≤5 amarillas); directos 2/5; esperado 4,05 amarillas; colchón +1,45; p modelo 0,718.
- A favor: regularidad en ambos y esperado 4,05; Schalke viene bajando (2,3 en sus últimos 3 contra 3,5); los últimos 10 del árbitro en la muestra: 4,0.
- En contra: **el contexto la contradice**: Hempel 5,3 puntos y 50 % de sus partidos superan 5,5 (la línea está en su mediana); Schalke necesita ganar y Hamburgo cortará con faltas tácticas; directos 6,4 de promedio; el «Enfoque de mercados» del informe favorece tarjetas Más; la serie no incluye rojas (0,25 por partido). Respaldo: solo **regularidad**.
- Once: sin efecto.

**3. Remates Hamburgo (local) Menos 16,5 @1,50**
- Regularidad: Hamburgo 8/10 · Schalke concede 8/10 (≤16); directos 2/5; esperado 13,8; colchón +2,7; p modelo 0,654.
- A favor: Hamburgo favorito y local, invicto en 4: si se adelanta se cierra y contragolpea; Schalke apenas marca (6 goles); Hamburgo sin cinco jugadores.
- En contra: Hamburgo concede 17,2 remates y Schalke viene subiendo (32,7 totales en los últimos 3 contra 25,9); si Schalke marca primero, Hamburgo tiene que empujar; en directos pasó 16,5 en 3 de 5. Es la cuota más alta (1,50) y la única pata de «remates Menos» (máximo una por combo). Respaldo: **ambos**.
- Once: a favor leve, incierto (posiciones de las bajas no leídas).

## Mejor y peor pata (por regularidad y contexto, no por p del modelo)
- **Mejor: pata 1, córners Menos 11,5.** Regularidad 18 de 20 y +2,9 de colchón; la previa de Flashscore la apoya; lo que la contradice (Schalke empujando, directos) es más débil que lo que la sostiene.
- **Peor: pata 2, tarjetas Menos 5,5.** Menos regular (7/10) y con el contexto en contra (árbitro en su mediana, Schalke obligado a ganar). Es la que más probablemente se caiga por una sola tarjeta. El colchón no predice cuál pata cae (aprendizaje de combos); esto es lectura de contexto.

## El combo
- p modelo: 0,731 × 0,718 × 0,654 = 0,343 (producto de las tres, sin correlación) contra 0,392 que exige el precio; con cada pata 5 puntos peor, 0,274. El precio real (2,55) ya descuenta 5 % frente al producto (2,69): Betano reconoce correlación positiva.
- Las tres son el mismo guion («partido cerrado y de poco volumen») y se mueven juntas; no es el guion de un Schalke que necesita ganar. Familias distintas.
- Histórico del repo: combinadas de 3 patas se dieron 28,7 %; formato «cuota27» con 3 patas y «cumple» 38,4 % contra 35,5 % del precio (sin significancia). Las 3 patas cumplen el 7 de 10 en ambos (regla activa). Pata de menor colchón (relativo): tarjetas (+1,45, 26 %); el colchón no predice.
- **Lo rompe:** Schalke marca primero o el partido se abre (suben córners y remates de Hamburgo a la vez); un árbitro con ≥ 6 puntos; una roja temprana.

## Alternativa (también con precio real): 2,62
**Córners Menos 10,5 @1,52 + Tarjetas Menos 5,5 @1,38 + Remates Hamburgo Menos 17,5 @1,33.** Producto 2,79, precio real 2,62, conjunto Hamburgo 6 de 10 · Schalke 5 de 10, p modelo 0,325 (exige 0,382). Los remates 17,5 son la pata más holgada del partido (9/10 · 8/10, colchón +3,7), pero los córners quedan más justos (8/10 · 9/10, colchón +1,9) y la tarjeta se mantiene: es peor que la principal (menos conjunto de Schalke y menos p). Descartados: córners 10,5 + tarjetas + remates 16,5 (2,92, más riesgo por más precio) y córners 10,5 + tiros al arco local Menos 6,5 + remates 16,5 (2,42, tiros y remates de Hamburgo son la misma familia y Betano descuenta 19 %: 2,99 a 2,42). Los demás tríos con precio real bajan de 2,3 o repiten familia.
