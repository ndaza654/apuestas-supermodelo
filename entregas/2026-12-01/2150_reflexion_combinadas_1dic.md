# Reflexión: por qué cayeron C1, C2 y C3 (1-dic) y cómo combinar la próxima
Fecha y hora: 1-dic-2026 21:50 Bogotá. Fuentes: `combinadas_enviadas_1437.json` (cupones 14:30–14:40), resultados Sofascore/Flashscore del 1-dic, `registro/lineas.csv` (295.059 líneas, 9-nov a 1-dic), `registro/aprendizaje_combos.json` (600 combinadas), `registro/analisis_historial_boletos.json` (230 boletos tuyos). Límites: un solo día para lo de «córners/tarjetas por debajo de lo esperado»; n pequeño en contexto; ninguna cifra de aquí es una ley.

## 1. Tu idea, probada con los resultados
Con 18 patas en 13 partidos se dieron 13 (72 %): C1 5/6, C2 5/6, C3 3/6. Pasar 2 patas ganadas de C3 a C1 y C2 (en lugar de las que cayeron por una unidad) habría ganado las dos: C1 $117.120 + C2 $76.794 = $193.914 → neto **+$133.146** en vez de −$60.768. Es cierto, pero solo se ve con el resultado en la mano. Las 5 caídas:

| Boleto | Pata caída | Salió | Esperado de la ficha | Faltó |
|---|---|---|---|---|
| C1 | Gladbach tarjetas Más 2.5 | 2 puntos (1-1 en tarjetas; Darmstadt solo 5 faltas) | 5,1 | 1 |
| C2 | Plymouth córners Más 8.5 | 8 (4-4, empate 2-2) | 11,6 | 1 |
| C3 | Notts córners Más 7.5 | 7 (4-3, 1-1) | 10,9 | 1 |
| C3 | Northampton goles Más 1.5 | 0-1 | 2,65 | 1 |
| C3 | Oldham goles Más 1.5 | 0-0 | 2,9 | 2 |

## 2. Por qué no se podía saber antes (cuatro hechos)
1. **5 de 6 es el resultado más frecuente de un boleto de 6 patas.** Con patas al 72–75 %: se dan las 6 el 14–18 %, 5 de 6 el 33–36 %, 4 de 6 el ≈30 %. En 18 patas se esperaban 4,5 caídas; cayeron 5. Que dos boletos queden «a una» y otro a tres es el día promedio, no un mal armado.
2. **Mis patas «débiles» y «firmes» no predijeron nada.** Marqué como débiles Hertha remates, Hertha al arco, Darmstadt córners (alerta del modelo) y Northampton: cayó 1 de 4. La «pata más respaldada de C1» (Gladbach tarjetas, p 74 %) y Plymouth (9/9) cayeron. Igual que en las 600 combinadas: la pata de menor colchón cae 48 de 116 veces (azar ≈ 44).
3. **Las caídas tenían los colchones más grandes de córners/tarjetas (+2,6 a +3,4) y la ficha se infla en las bandas altas:** con esperado de córners 10–12 el real fue 9,91 (esperado 10,65; n 189) y con goles ≥ 3,5 fue 3,28 (esperado 3,80; n 100). El 1-dic los córners promediaron 8,97 contra 10,34 esperados (n 39) y las tarjetas 3,07 contra 4,65 (n 14); los goles quedaron en lo esperado (2,88 contra 2,98). Tres de las cinco caídas son del mismo golpe: un día con pocos córners y pocas tarjetas, que baja a todas las patas de ese tipo a la vez.
4. **Cada pata vale lo que su precio.** Goles Más 1.5 con cuota 1,15–1,45 acierta 75,3 % (n 263) contra 80,6 % del precio; córners Más 7.5, 77,3 % (n 181) contra 79,4 %; tarjetas Más 2.5 con «cumple», 84,3 % (n 102) contra 78,8 %. Elegir una pata «mejor» entre patas del mismo precio mueve poco; lo que cambia el resultado del boleto es la cuota total (≈ 5 ⇒ se da ≈ 15–19 %).

## 3. Lo que sí quedó mal en cómo armé
- **Sin contexto:** 13 de las 18 patas son de 11 partidos de League One/Two **sin contexto leído** (ni tabla, ni qué se juega, ni bajas, ni árbitro, ni `guion`); las notas del día cubrían 15 partidos y ninguno de esos. Con contexto: 4 de 5 patas (Gladbach, Bayern); sin contexto: 9 de 13. Con n así no prueba nada, pero tú dijiste que el contexto pesa tanto como los números y estos boletos se armaron solo con números. La regla del 25-nov (sin plantilla de contexto el partido queda «reserva») no la cumplí al armar.
- **Pocas familias:** C3 fue 4 goles Más + 2 córners Más (todo «Más» de conteo); C1 y C2 repetían «goles Más 1.5» ×2–3 cada una. La regla del 25-nov era «familias distintas».
- **El margen «una unidad más» solo a veces existe:** las 4 caídas por una unidad se habrían dado con la línea siguiente, pero en Plymouth (línea mínima 8,5) y Notts (mínima 7,5) Betano no ofrecía otra más baja, y «goles Más 0.5» paga 1,05–1,08. Donde existía costaba mucho: Gladbach tarjetas Más 1.5 @1,14 (p 89 %) en vez de 2.5 @1,42; Northampton goles Más 0.5 @1,08 en vez de 1.5 @1,40. La línea más segura la cobra el mercado: pasar de 1,26 a 1,06 por pata convierte un boleto de cuota 5 en uno de cuota ≈ 1,6. Es una decisión de pago contra probabilidad, no un error de selección.

## 4. Cómo combinaré la próxima (lo que cambia)
1. **Solo partidos con contexto leído** (nota + guion + once/bajas + árbitro) entran a combinadas; si el partido no lo tiene, queda de reserva aunque tenga 10/10 en la ficha.
2. **Por partido, antes de elegir, escribo «cómo lo leerías tú»** (quién domina, qué le pasa al portero rival, qué tan físico es) y propongo 1 pata de jugador o portero cuando el contexto la respalda (ver `estrategias/lectura_usuario.md`); no solo goles/córners Más.
3. **Familias distintas por boleto** (goles, córners, tarjetas, tiros al arco/remates, resultado…), y máximo **2 patas de conteo Más de córners/tarjetas** por boleto (hipótesis, un solo día).
4. **No etiqueto patas como «la más segura» o «la débil» por el colchón** (no predice). Informo cuota, «cumple», contexto, p conjunta y qué pata depende de qué guion.
5. **Junto a cada pata muestro la línea una unidad más segura y su cuota real** (o digo que Betano no la ofrece), para que decidas el cambio de pago por probabilidad con el precio delante.
6. **p conjunta honesta:** el boleto de 6 patas lo presento con su probabilidad de darse (≈ 14–19 %) y la de quedar «a una» (≈ 33–36 %); no como «tres combinadas muy buenas».
7. **Día con córners/tarjetas por debajo de lo esperado:** si hay lectura de resultados antes de armar (partidos de la mañana), lo anoto y no apilo patas de ese tipo.
8. Se mide en cada balance (`aprender_combos.py`); las reglas con n < 25 solo avisan.

## 5. Para decidir tú (no es regla)
En tu historial de 230 boletos: combinadas entre partidos 120 boletos, 15 % se dan, ROI −18,7 %; Bet Builder de un partido 97 boletos, 25,8 %, ROI +39,4 % (con boost). Con las mismas 18 patas del 1-dic repartidas al azar: en 3 boletos de 6 (como fueron) el promedio es −$34.100 y 27 % de ganar alguno; en 6 de 3 patas, 2,1 boletos ganados y −$14.400; en 9 de 2, 4,6 ganados y −$8.600 (real: −$60.768). Todos pierden en promedio porque cada pata paga un poco menos que su probabilidad; cambia cuántas veces ves un boleto cobrado. Tú decides cuántas patas.
