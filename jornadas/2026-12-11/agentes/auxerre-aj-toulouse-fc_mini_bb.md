# Mini BB (cuota27) · Auxerre – Toulouse · Ligue 1, jornada 14 · 14:45 Bogotá

Hecho el 11-dic-2026 con `bb/cand3_auxerre-aj-toulouse-fc.json` (catálogo y precio real `mc-leg` leídos 12:30 Bogotá, una sola lectura), ficha de 10 partidos, contexto y notas, árbitro (ValueStats), previa de Flashscore y once PROBABLE de Sofascore (leído ≈ 00:05 Bogotá; **no es el oficial, sale ≈ 13:45**). Tarjetas = solo amarillas en la serie (Betano cuenta puntos, roja = 2). Criterios de tipsters sin resultados verificados. No se leyó la cuota por pata del cupón: se usa la del catálogo.

## Combo elegido: calidad MEDIA · precio real 2,75 (producto de cuotas 2,76)
**X de 10 conjunto: Auxerre 5 de 10 · Toulouse 6 de 10** (en cuántos de sus últimos 10 se dieron las 3 patas a la vez; facilidad, no probabilidad; comprobado con `bb_conjunto.py`).
p del modelo conjunta 0,341 frente a 0,364 que exige el precio (94 %): no es «precio bajo» (> 80 %), pero tampoco hay colchón de probabilidad. Sin alertas del modelo.

| # | Pata | Cuota | X/10 (Auxerre · Toulouse) | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|---|
| 1 | Goles Auxerre **Más 0,5** | 1,45 | marca 8/10 · Toulouse concede 8/10 | 3/6 | 1,25 | +0,75 | 0,669 | ambos |
| 2 | Tarjetas Toulouse **Menos 2,5** | 1,42 | Auxerre concede ≤2 en 9/10 · Toulouse 7/10 | 4/5 | 1,7 | +0,8 | 0,721 | ambos |
| 3 | Remates Toulouse **Menos 15,5** | 1,34 | Auxerre concede ≤15 en 7/10 · Toulouse 10/10 | 6/6 | 13,05 | +2,45 | 0,706 | regularidad |

### Pata por pata
**1. Goles Auxerre Más 0,5 @1,45**
- A favor: Auxerre marca en 8/10 y Toulouse concede 1+ en 8/10; Auxerre necesita ganar; los partidos de Toulouse fuera promedian 3,2 goles (previa); el árbitro lleva 5 penales en 20 partidos; Toulouse pierde a Nicolaisen; Archer (8/10 con tiro al arco) es titular probable.
- En contra: esperado 1,25 (modelo 1,11), el colchón es de solo 0,75; marcó en 3 de 6 directos; peor racha de la liga (sin ganar en 6) y hasta 6 bajas (Tuanzebe, Dioussé, Danois, Sy, Faivre, Fofana; la fuente no da posición ni motivo); 39,5 % de posesión y 1,2 ocasiones claras por partido.
- Once probable: a favor leve (Archer y Namaso/Lascary en el once; Toulouse sin Nicolaisen), en contra por las bajas.

**2. Tarjetas Toulouse Menos 2,5 @1,42** (≤ 2 puntos)
- A favor: Auxerre concede apenas 1,2 de media y 9 de 10 de sus rivales sacaron ≤2; Delajod (ValueStats, 20 partidos): 3,10 tarjetas por partido, 1,35 amarillas al visitante y 1,70 al local; el modelo ya aplica ×0,89 por el árbitro y da 72 % (la más alta de las tres).
- En contra: Toulouse cumple solo 7/10 (el umbral) y promedia 2,2; Auxerre necesita ganar y Toulouse puede cortar contragolpes con faltas (27,8 faltas esperadas); una roja suma 2 y la serie no la cuenta; Sofascore da 3,81 amarillas por partido al árbitro en 266 partidos (más que ValueStats).
- Once probable: sin efecto (Tapé y Sigur, faltas 1+ en 9/10, y McKenzie, 7/10, son titulares, pero el árbitro pesa más).

**3. Remates Toulouse Menos 15,5 @1,34**
- A favor: Toulouse nunca pasó de 15 remates en sus últimos 10 (hace 10,5 de media) y en 6 de 6 directos el visitante quedó ≤ 15; esperado 13,05 (modelo 13,6), colchón +2,45; solo 49 % de posesión.
- En contra: Auxerre concede 15,6 por partido (≤ 15 solo en 7/10) y llega con bajas; Toulouse tiene 4+ tiros al arco en 5 de 6 fuera y sus tiros al arco totales suben (10,3 en los últimos 3 contra 8,6); si Auxerre se adelanta y se encierra, Toulouse sube.
- Once probable: sin efecto (leve en contra: Tengstedt hace 2+ remates en 10/10 y Auxerre sin 6 jugadores puede conceder más).

### Mejor y peor pata (por regularidad y contexto, no por el modelo)
- **Mejor: pata 3 (remates Toulouse Menos 15,5).** Única con un 10/10 propio, 6/6 en directos y +2,45 de colchón (≈ 19 % de la línea).
- **Peor: pata 2 (tarjetas Toulouse Menos 2,5).** Toulouse está justo en el 7/10, el contexto (Auxerre necesita ganar, muchas faltas esperadas, una roja vale 2) empuja a más tarjetas y solo la sostiene el árbitro de pocas tarjetas al visitante. La pata 1 tiene el menor colchón absoluto (+0,75) pero 8/10 y 8/10; el historial del repo dice que el colchón no predice cuál pata cae.

### Contexto en una línea
Auxerre 15º (12 pts, 15-28), sin ganar en 6 y «necesita ganar»; Toulouse 12º (17 pts), 1 derrota en 8 de visitante, favorito leve (primer gol 59 % visitante, empate 16 %). Previa Flashscore: empate (X); Auxerre 3+ amarillas en 4 de sus últimos 5 de liga. Árbitro Delajod: pocas tarjetas al visitante. Once probable: Auxerre 4-3-3, Toulouse 4-4-2.

### Qué lo rompe
Auxerre no marca (≈ 33 % según el modelo); Toulouse llega a 3+ puntos de tarjeta; o Auxerre se adelanta, se encierra y Toulouse pasa de 15 remates. Las dos patas de Toulouse caen juntas si «Auxerre empuja» domina el partido. Tamaño: 3 patas, formato «cuota27» con las 3 patas en «cumple» (38,4 % de acierto histórico contra 35,5 % del precio, sin significancia); para 3 patas el repo registra 28,7 %.

### Por qué este y no los otros
- **Trío con mejor conjunto (precio 2,42; conjunto 6/10 y 6/10): tiros al arco Toulouse Menos 5,5 + tarjetas Toulouse Menos 2,5 + remates Toulouse Menos 15,5.** Descartado: tres patas «Toulouse con poco volumen» (dos de ellas tiros al arco y remates Menos del mismo equipo, el patrón que cayó junto en el registro), tiros al arco Menos 5,5 choca con la previa (4+ al arco en 5 de 6 fuera) y p 0,321 es solo 78 % de lo que exige el precio. Si prefieres el mayor conjunto, es defendible, con precio bajo de 2,42.
- Goles Auxerre + remates totales Más 21,5 + tarjetas Toulouse Menos (2,57; conjunto 5/6; p 0,343, 88 %): remates totales Más choca con los directos (solo 2 de 6 con 22+, media 20,7).
- Los tríos con precio < 2,3 (2,07–2,27) se descartan por precio.
- Ningún trío reúne conjunto ≥ 6 en ambos, precio ≥ 2,5 y p ≥ 1/precio: es un combo de calidad **media**.

## Alternativa (con precio real): Tiros al arco Auxerre Más 2,5 + Tarjetas Toulouse Menos 2,5 + Remates Toulouse Menos 15,5 · 2,55
Cambia la pata de goles por Tiros al arco Auxerre Más 2,5 @1,37 (Auxerre 7/10 · Toulouse concede 3+ en 8/10; esperado 4,1, colchón +1,6; directos 2/6; el modelo da 3,6). Producto 2,61, precio real 2,55, conjunto Auxerre 5/10 · Toulouse 6/10, p modelo 0,350 (89 % de lo que exige el precio), calidad media. Tiene más colchón en la primera pata (+1,6 frente a +0,75), pero solo 2 de 6 directos con 3+ tiros al arco de Auxerre (6,5 totales en directos), paga 0,20 menos y su p relativa al precio es menor.

## No evaluado
Once oficial (≈ 13:45), cuota por pata en el cupón, posición y motivo de las 6 bajas de Auxerre, tarjetas con rojas (la serie solo cuenta amarillas) y penales/faltas del árbitro (ValueStats solo trae un total).
