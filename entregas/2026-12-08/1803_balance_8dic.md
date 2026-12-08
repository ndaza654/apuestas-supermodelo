**Balance del 8-dic-2026 · entregado 18:03 (Bogotá)**
Fuente de resultados: Sofascore (una sola fuente). Cuotas: las de `registro/lineas.csv` leídas de Betano el 8-dic (una lectura) y los cupones que el usuario mandó por el chat. Betano «Mis apuestas» NO se leyó (sin sesión). Límites: ver «Pendientes». Informe interactivo: `jornadas/2026-12-08/balance/balance.html`.

# Balance del 8-dic-2026 (Champions + Champions Sub-19 · 19 partidos calificados; 2 finales y 2 colombianos pendientes)


**Fuente:** Sofascore (marcadores, estadísticas, incidentes y jugadores), una sola fuente. **Límites:** Betano «Mis apuestas» no tenía sesión iniciada: solo se calificaron los 3 cupones que mandaste por el chat; la Sub-19 no trae estadísticas de equipo ni de jugadores (solo goles, resultado y tarjetas); hay 4 partidos pendientes (ver «Pendientes»).



## Plata


**8-dic: −$50.500 + el stake de n288** (no figura en lo leído). Los tres boletos leídos cayeron **cada uno por UNA sola pata**: n289 Barça–City BB @5,60 ($37.500) por **un córner** (9 contra Más 9,5; se dieron fueras Menos 6,5 y Barça gana 2-1); n288 Villa–PSG BB @5,10 por goles 3-5 (1-1 = 2; se dieron córners Más 9,5 con 11 y tarjetas Más 2,5 con 4); n290 combinada de 5 bloques @14,88 ($13.000) por AEK–Galatasaray tarjetas Menos 6,5 (salieron 8 puntos; las otras 9 patas se dieron).



## Estrategia 1 · filtro v1 (cuota 1,80–2,00 · ≥7 de 10 ambos · colchón ≥10 %)


Hoy **5 de 19 líneas (26,3 %)** contra ≈ 53 % que pedía el precio: mal día. Cayeron 4 de 4 «tiros al arco Menos», 2 de 2 «goles Más», 2 de 2 «tarjetas Menos», 2 de 2 «remates Menos» y 2 de 3 «córners Más». Es un día de n 19: el intervalo es enorme, pero baja el acumulado desde el 5-dic y no confirma la ventaja. Qué tanto: se recalcula con `segundo_paso.py` y el dashboard.


«Cumple» en equipo (Champions, sin Sub-19 ni pendientes): **81,5 % con cumple (471 de 578) contra 41,1 % sin cumple**; pero el cumple se concentra en cuotas bajas (media 1,2–1,3), así que acierta lo que el precio ya cobra. Por mercado con cumple: córners Menos 87 % (60/69) y Más 92 % (57/62), tiros al arco Más 97 % (37/38) y Menos 71 % (48/68, p modelo 77 %), saques de meta 91–95 %, remates Menos 59 % (20/34, p modelo 67 %), remates Más 88 %, goles Menos 82 %, goles Más 77 %, tarjetas Menos 71 % y Más 75 %, fueras Menos 61 % (11/18).



## Estrategia 2 · BB Boost y mini BB


BB Boost: 0 de 2 partidos (Barça–City y Villa–PSG, ambos por una pata en la principal y en la alternativa). **Acumulado: 15 de 67 partidos (22,4 %)** contra ≈ 18 % del precio; ROI con boost +47 % (era +51,8 %); calibración: p prudente 15,6 % contra 19,4 % real (n 62). Perdidos: 52, de los cuales 25 por una sola pata (córners 8, tiros al arco 6). Patas: 61,2 % contra 58,5 % que pide el precio. **Monitoreo:** la ventaja sigue viniendo del +25 %, no de que las patas acierten más que el precio; el día baja el ROI pero no cambia la conclusión: se sostiene como señal compatible con ruido (intervalo del ROI con boost [−22 %, +102 %] en n 65).


**Combos de un partido con cuota ≥ 3 (balance_bb3):** 231 combos / 87 partidos; partido principal 24,1 % contra 19,4 % del precio; ROI sin boost +23,8 % con intervalo [−30 %, +82 %]. **cuota27 (mini BB ≈ 3):** 11 de 32 calificados (34,4 %) contra ≈ 30 % del precio. **Hoy los mini BB de las dos finales de la mañana:** Viking (principal y alternativa ✓✓: Viking 3-2 Feyenoord) y Villarreal (principal ✗ por tiros al arco 16 contra Menos 13,5; alternativa ✓).



## Líneas de equipo (calibración del modelo)


3.132 líneas con resultado (Champions): 50,0 % de acierto por construcción (cada línea tiene Más y Menos). Calibración de p del modelo: p 0,0–0,1 → 5,9 % real; 0,2 → 27 %; 0,3 → 32 %; 0,4 → 45 %; 0,5 → 55 %; 0,6 → 68 %; 0,7 → 73 %; 0,8 → 89 %; 0,9 → 94 %. Bien calibrado en equipo, sin sobreestimar.



## Líneas de jugador (Champions, solo quienes jugaron)


5.843 líneas: el modelo de jugador sigue **inflado**: p 0,5–0,6 → 42 % y 40 % reales; p 0,7 → 60 %; p 0,8 → 66 %. Por escalón (real contra p del modelo): remates 1+ 51,4 % (58,3 %), 2+ 25,1 % (36,1 %), 3+ 14,8 % (22,0 %); tiros al arco 1+ 32,2 % (39,4 %), 2+ 9,3 % (14,7 %); anota 11,6 % (18,0 %); anota o asiste 20,7 % (33,5 %); asiste 10,6 % (20,7 %); faltas 1+ 49,8 % (66,8 %), 2+ 22,8 % (36,5 %); entradas 1+ 51,5 % (72,5 %). Atajadas (portero): 2+ 5 de 7, 3+ 10 de 13, 4+ 10 de 15 (sin modelo). Tarjeta de jugador 15,2 % con cuota mal leída (extractor: no comparable). **Lectura:** el modelo de jugador sobreestima 7–20 puntos; sin validación mejor **no se recomiendan líneas sueltas de jugador**; los porteros (atajadas) con once probable fueron lo único por encima del precio (n pequeño).



## Guion y pronósticos


Guion: 21 de 41 predicciones (51 %), por debajo del 62 % del 7-dic. Aciertan las que paga poco; las de cuota ≥ 1,40 acertaron lo que el precio decía. Empates en papel: 0 candidatos hoy; acumulado ROI plano +57,6 % en n 16: ruido, no se usa para apostar.



## Combinadas


aprender_combos: 823 combinadas evaluadas, 32 % se dieron; 3 patas 98 de 347 (28 %), 4+ patas 27 de 219 (12 %). La combinada n290 (5 bloques de 2 patas, 9 de 10 patas dadas) confirma el patrón: **una sola pata mata el boleto**; con 10 patas la probabilidad conjunta ya era ≈ 6,7 % (1/14,88).



## Qué funcionó, qué falló, qué mejorar


**Funcionó:** los mini BB de Viking (✓✓) y la alternativa de Villarreal; las líneas de equipo con «cumple» de córners, saques de meta y tiros al arco Más; la calibración del modelo de equipo; los tres boletos acertaron 13 de 16 patas (2 de 3, 2 de 3 y 9 de 10). **Falló:** el filtro v1 hoy (5 de 19; tiros al arco Menos 0 de 4), la principal de Villarreal (tiros al arco Menos 13,5 con un 4-2 abierto: salieron 16), los BB con córners Más (Barça–City 9 contra 9,5) y las tarjetas Menos de AEK–Galatasaray en un 3-3. **Mejorar:** 1) en partidos de marcador abierto (3-3, 3-5, 6 goles) no apoyar «Menos» de tarjetas ni de remates/tiros al arco del mismo guion; 2) iniciar sesión en Betano antes del balance para leer todos los boletos y el stake real; 3) corregir el extractor de tarjeta de jugador; 4) la Champions Sub-19 no trae estadísticas: excluirla o declarar «sin datos» desde la recolección.

## Pendientes
- Finales del 8-dic aún sin jugar al cierre de este balance: Real Cartagena–Envigado y Universitario–Alianza Lima (con sus mini BB cuota27 principal+alternativa, registrados en bb_boost_resumen.json como «pendiente»). Se califican en el balance siguiente.
- Millonarios–Cali y América–Bucaramanga (20:15 Bogotá): sus 154 líneas de equipo y 93 de jugador quedan SIN calificar (partidos no jugados).
- Champions League Sub-19: Sofascore no publica estadísticas de equipo ni tabla de jugadores. Solo se calificaron goles, resultado y tarjetas (marcador e incidentes); córners, remates, tiros al arco, faltas, fueras y saques quedan «SIN resultado»: 8–10 líneas por partido en 9 partidos (AEK, Roma, AZ, Villa, Barça, Bayern, Napoli, Viking, Villarreal).
- Boletos del 8-dic: Betano «Mis apuestas» no tenía sesión iniciada en el navegador (ni integrado ni Chrome), así que NO se leyó el historial. Se calificaron solo los 3 cupones que el usuario mandó por el chat: n288 (Villa–PSG BB @5,10), n289 (Barça–City BB @5,60, $37.500) y n290 (combinada de 5 bloques @14,88, $13.000), los tres Perdidos. Si hubo más boletos, faltan.
- n288: el stake no figura en lo leído (se sugirió 0,5 u): la plata del día es −$50.500 más el stake de n288. n290: si se hizo cash out ($8.215 mencionado) no está confirmado; se cuenta como perdido hasta leer el cobro.
- Las 4 líneas de tarjeta de jugador siguen con la cuota mal leída (extractor); su tasa real (15,2 %) no es comparable con el precio.
