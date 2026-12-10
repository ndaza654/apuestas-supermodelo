# Mini BB (cuota27) · AC Omonia Nicosia – Celtic FC · Europa League, jornada 6 de 8 · 12:45 Bogotá

## Con onces oficiales (11:48): SE MANTIENE el trío, calidad media (límite bajo)
Fuente: `onces_oficiales_1150.md` (Sofascore `confirmed`, 10-dic ≈ 11:48 Bogotá) frente al probable del 9-dic. Solo viene la diferencia (no la posición de cada jugador nuevo), así que no afirmo funciones de Balkovec, Costa, Nygren ni Jota.
- **Omonia** (4-2-3-1, igual formación): entran Fabiano (portero), Balkovec y Costa; salen Kaminski, Šatka y Tănase. Sigue con Diony como único delantero, Marić y Andreou de pivotes y Montnor/Tanković; pierde a Tănase y a un central.
- **Celtic** (4-2-3-1): entran **Carter-Vickers** (la duda se resolvió: juega), Nygren y Jota; salen Trusty, McCowan y Tounekti. Ausentes: Osmand, Baur y Murray.
- **Pata 1 Córners Omonia Menos 5,5: a favor.** Omonia pierde a Tănase (el once ofensivo es más corto) y Celtic sigue con cuatro atacantes (Durán, Yang, Nygren, Jota); la duda sobre Celtic era solo de defensa.
- **Pata 2 Remates Omonia Menos 15,5: a favor (la duda anterior desaparece).** Carter-Vickers vuelve al centro de la defensa del Celtic (el que concede ≤ 15 en 10 de 10) y Omonia pierde un creativo.
- **Pata 3 Faltas Omonia Más 8,5: sin efecto.** Montnor y Andreou siguen de titulares; los nuevos (Balkovec, Costa) no tienen historial en el archivo (las líneas de jugador no se usan).
- Conjunto y precio real no cambian (no dependen del once): Omonia 5/10 · Celtic 8/10, 2,50. No hay motivo para reemplazar; el riesgo de fondo sigue siendo que Omonia deba empujar (los dos necesitan ganar).


Hecho el 10-dic-2026 con: `bb/cand3_ac-omonia-nicosia-celtic-fc.json` (catálogo y precio real `mc-leg` leídos 11:13 Bogotá, una sola lectura), ficha de 10 partidos (Sofascore), contexto/notas, árbitro (ValueStats), previa de Flashscore y once PROBABLE de Sofascore (leído el 9-dic ≈ 22:00; **no es el oficial**). Criterios de tipsters sin resultados verificados; tarjetas = solo amarillas (Betano cuenta puntos); no se leyó la cuota por pata del cupón (se usa la del catálogo).

## Combo elegido: calidad MEDIA (en el límite bajo) · precio real 2,50 (producto de cuotas 2,68)
**Conjunto: Omonia 5 de 10 · Celtic 8 de 10** (en cuántos de sus últimos 10 se dieron las 3 patas a la vez; facilidad, no probabilidad; comprobado con `bb_conjunto.py`).

| # | Pata | Cuota | X/10 (Omonia · lo que concede Celtic) | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|---|
| 1 | Córners Omonia **Menos 5,5** | 1,40 | 7/10 · 9/10 | 0 (sin directos) | 4,05 | +1,45 | 0,681 | ambos |
| 2 | Remates Omonia **Menos 15,5** | 1,33 | 7/10 · 10/10 | 0 | 11,85 | +3,65 | 0,730 | ambos |
| 3 | Faltas Omonia **Más 8,5** | 1,44 | 9/10 · 9/10 | 0 | 12,45 (ficha) | +3,95 | sin p del modelo (el modelo no calcula faltas por equipo en cand3) | regularidad (contexto leve) |

p del modelo conjunta: cand3 no la trae (falta la pata de faltas). Producto de las dos patas modeladas = 0,681 × 0,730 = 0,497. Si la pata de faltas rondara 0,70 (estimación mía con la media del modelo, 10,3 faltas, sd 3,2: P(≥9) ≈ 0,71; **no es dato del modelo**), el producto sería ≈ 0,35 frente a lo que exige el precio (1/2,50 = 0,40): ≈ 87 % de lo exigido, no es «precio bajo» pero tampoco hay colchón de probabilidad. `alertas` del modelo: ninguna (simulación consistente con el mercado). Betano paga 2,50 contra 2,68 del producto: ya descuenta una correlación positiva (≈ 7 %) entre las patas.

### Lectura del partido
- **Tabla/qué se juega** (mi lectura de la posición, no dato de la fuente): Omonia 26º (6 pts, 7-11) y Celtic 25º (6 pts, 8-12), los dos en zona de eliminación (25–36), a un paso del corte del 24º; los dos «necesitan ganar». Modelo: Celtic 46 %, empate 24 %, Omonia 30 %; goles esperados ≈ 3,4; guion de la nota: «domina visitante, ritmo abierto».
- **Previa de Flashscore** (Alex Bowmer): «la segunda parte con más goles» (ambos reciben goles tarde en Europa). No toca ninguna de las 3 patas; refuerza «abierto».
- **Árbitro** Al-Hakim: ValueStats solo trae 7 partidos de Allsvenskan (2025): 2,57 tarjetas por partido, 57 % de sus partidos con 0–2 tarjetas, 0 penales. Muestra chica y de otra liga; pesa en contra de cualquier pata de tarjetas (por eso el combo elegido no la lleva). Faltas: ValueStats solo registra 1 partido con faltas (22), sin valor.
- **Estilo (ficha, 10 partidos):** Celtic 59,8 % de posesión, 19,4 remates y 8,1 córners por partido (casi todo contra rivales escoceses); Omonia 13,8 remates y 5,0 córners en general, pero en sus 3 partidos europeos contra equipos fuertes (Juventus, NEC, Benfica) hizo 13, 6 y 7 remates y 3, 2 y 4 córners. Celtic concede ≤ 15 remates en 10 de 10 y ≤ 5 córners en 9 de 10.
- **Once probable** (Sofascore, no oficial): Omonia 4-2-3-1 con un solo delantero (Diony), Tanković-Tănase-Montnor detrás. Celtic 4-2-3-1 con Tounekti y Durán arriba, McCowan y Yang, McGregor y Oxlade-Chamberlain; **ausentes Osmand y Baur, dudas Carter-Vickers y Murray** (centrales). El once real hay que releerlo ≈ 1 h antes.

### Cómo afecta el once a cada pata
1. Córners Omonia Menos 5,5: **a favor** (un solo delantero y juego de Celtic con balón; en Europa Omonia sacó 2–4 córners).
2. Remates Omonia Menos 15,5: **a favor, con una duda**: Celtic con dos centrales en duda podría conceder más, pero concedió ≤ 15 en 10 de 10 y el once probable trae a Trusty y Scales atrás.
3. Faltas Omonia Más 8,5: **sin efecto claro** (Montnor y Andreou, titulares probables, hacen 1+ falta en 7 de 10 partidos cada uno según la ficha de jugadores).

### Qué respalda y qué contradice
- **Más sólida (por p del modelo): pata 2** (remates Omonia Menos 15,5; 10/10 del rival, colchón 3,65). **Más débil: pata 1** (córners, el menor colchón absoluto, +1,45, y el modelo da 0,681); la pata 3 no tiene p del modelo y en el único partido europeo en que Omonia estuvo dominado (Juventus, 40 % posesión) hizo solo 3 faltas: «el dominado falta más» no se cumplió ahí. Menor colchón relativo a la línea: remates (≈ 24 %). Según el historial del repo el colchón no predice cuál pata cae.
- **Las tres son del mismo guion** («Celtic maneja, Omonia con poco volumen y faltas»): se mueven juntas. Si Omonia se ve obligado a empujar (necesita ganar, va 0-1 o 0-2), caen córners y remates a la vez. Eso es lo que más contradice el contexto: la nota dice que **los dos necesitan ganar** y ritmo abierto.
- Familias distintas (córners, remates, faltas); solo una pata «Menos remates» de un equipo; nada de goles ni resultado del equipo débil. Aviso del repo: «remates Menos bajo 1,50» salió en contra en el registro (vigilado, n pequeño); aquí es 1,33.

### Qué lo rompe
Celtic marca pronto y Omonia empuja (≥ 6 córners o ≥ 16 remates); Omonia se adelanta y domina en casa; o un partido muy limpio con pocas faltas de Omonia (≤ 8). Tamaño: 3 patas; histórico del repo en combinadas de 3 patas: se dieron 111 de 381 (29,1 %) (2 patas 55,8 %); para formato «cuota27» con 3 patas y «cumple»: 38,4 % contra 35,5 % del precio (sin significancia). Las 3 patas cumplen el 7 de 10 en ambos equipos (regla activa del repo).

### Por qué este y no los siguientes
- **A (la alternativa)**: tarjetas + remates totales Menos + faltas Omonia, 2,67, conjunto 6/10 y 6/9 (el mejor conjunto del partido). No la elegí como principal porque la pata de tarjetas choca con el árbitro (solo 43 % de sus partidos con ≥ 3 tarjetas en 7 partidos de Suecia) y porque «remates totales Menos 31,5» choca con el ritmo «abierto» de 3,4 goles; sin embargo es defendible: la tarjeta está respaldada por 9/10 y 7/9 y por la tensión (zona de eliminación).
- Córners + tarjetas + remates Omonia Menos 15,5 (2,57; conjunto 5/10 y 6/9; p producto 0,341): mismo problema de árbitro y menos conjunto de Celtic que D.
- Córners + tiros al arco totales Más 8,5 + remates Omonia Menos (2,75; p 0,331; conjunto 5/10 y 6/10): peor conjunto del lado Celtic; mezcla «Omonia pocos remates» con «mínimo 9 tiros al arco» entre los dos.
- Los tríos sin córners ni tarjetas con precio real tienen conjunto 4/10 en Omonia (< 5): descartados.
- Ningún trío tiene precio real, conjunto ≥ 6 en ambos y p ≥ 1/precio a la vez: **no hay combo «bueno» en este partido**.

### Alternativa (con precio real): A · 2,67
Tarjetas total Más 2,5 @1,47 (9/10 · 7/9; esperado 4,61; p 0,685) + Remates totales Menos 31,5 @1,34 (7/10 · 7/10; esp. 28,3; p 0,706) + Faltas Omonia Más 8,5 @1,44. Producto 2,84, precio real 2,67, conjunto 6/10 y 6/9; calidad media.

**Calidad: media (límite bajo).** Conjunto 5 de 10 en Omonia, p por debajo de lo que exige el precio, un solo guion y árbitro/once oficial sin leer.
