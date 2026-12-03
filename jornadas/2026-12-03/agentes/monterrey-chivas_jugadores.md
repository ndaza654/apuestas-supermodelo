# CF Monterrey – Guadalajara Chivas · jugadores (Liga MX, semifinal de ida, jue 3-dic 22:00 Bogotá)

Enfoque de mercados (jugadores): Betano ofrece por jugador solo remates y tiros al arco (escalera), anota, anota o asiste, asiste y tarjeta. NO ofrece atajadas de portero, ni faltas/entradas de jugador, ni parejas «cualquiera de los jugadores…» (`betano.parejas` vacío). Partido parejo (1 @2,47 · X @3,30 · 2 @2,85; goles 2,5 +1,98/-1,83) con guion cerrado y árbitro de 4,44 amarillas por partido: la regularidad de jugador es baja y el contexto no empuja ningún jugador en concreto.

Fuentes y horas (Bogotá): cuotas Betano leídas 2-dic 22:03; Sofascore (once probable) 2-dic 22:09; Flashscore (alineaciones probables) 2-dic 22:18. NO hay onces oficiales (salen ~1 h antes: 3-dic ~21:00). Historial: `jugadores_sofascore/` (últimos ≤10 partidos por jugador). Números de «X de n» calculados por mí a partir de ese historial (coinciden con la ficha donde se comprobó).

## Once probable y conflicto entre fuentes
- Monterrey (Sofascore 4-2-3-1): Cárdenas; Chávez, J. Rodríguez, Salcedo, Arteaga; Torres, Ambríz; Ocampos, Orellano, Corona; de la Rosa. Flashscore (otro once): Cárdenas; Chávez, Medina, J. Rodríguez, Arteaga; Garza, Ambriz; Djurdjevic, Torres, Corona; de la Rosa, y marca a Ocampos y Orellano «Questionable: Injury». Andrada baja (rodilla) → juega Cárdenas (3 partidos de historial). Dudas: Rossi (espalda), Cuypers, Pineda, Guzmán, Ocampos, Orellano. Seguros en ambas fuentes: Cárdenas, Chávez, J. Rodríguez, Arteaga, Torres, Ambríz, Corona, de la Rosa.
- Chivas (Sofascore 3-4-1-2): Rangel; Aguirre, Campillo, Romo; Alvarado, F. González, Govea, B. González; Sandoval; Marín, Sepúlveda. Flashscore: Ledezma y E. Álvarez en lugar de Marín/Sepúlveda. Sin bajas. En ambas: Rangel, D. Aguirre, Campillo, Romo, F. González, Govea, B. González, Alvarado, Sandoval.
- La ficha (`titular` 0,9/0,5/0,0) viene del once de Flashscore: marca a Ocampos y Orellano con titular 0,0 y a Sepúlveda/Marín 0,5. Yo los trato como DUDA, no como «no juega».

## Lectura de jugadores (estrategias/jugadores.md, punto por punto)
1. **Once oficial o probable con fuente y hora.** Dato: solo probables, dos fuentes que se contradicen en 4 puestos. A favor: 17 jugadores coinciden en ambas. En contra: no hay oficial; Ocampos/Orellano/Marín/Sepúlveda quedan en duda; ninguna pata de ellos es «confirmada».
2. **Esperado = tasa por 90 × minutos/90 (× rival).** Calculado con 80 min para titulares probables, sin factor de rival (no hay dato por puesto concedido). Sandoval 2,35 remates; B. González 1,86; Alvarado 1,68; Govea 1,19; Corona 1,0; Ocampos 2,9 (si juega 76); ver tabla. Con p de Poisson sobre ese esperado y no con la p del modelo (inflada 17-19 pts).
3. **Rival:** Chivas hace 15,4 remates y Monterrey concede 12,0; Monterrey hace menos de lo que Chivas concede (lo esperado total 25,1 = línea 24,5; tiros al arco totales 9,7). A favor/en contra: neutro (sin margen). No hay dato de lo que cada rival concede por puesto: sin dato.
4. **Guion.** Mi guion: Monterrey domina en casa, ritmo cerrado, tarjetas altas, más córners que la línea. Un guion cerrado resta remates a todos; el beneficiado serían los volantes/extremos de Monterrey (Ocampos, Orellano, Corona) si juegan, pero son justo los dudosos. En contra para «remates Más» altos; neutro para escalones bajos.
5. **Regularidad ≤10 y minutos.** Ver tabla: ninguna línea de jugador con cuota ≥1,50 llega a 7 de 10 (el máximo es 4/8-4/9). Las únicas con ≥7 son Sandoval y B. González a cuotas 1,07–1,40.
6. **Goleador (solo si el usuario lo pide):** no se pidió; se muestran regularidades porque Betano las ofrece. Nadie pasa de 3 de 10 (Ocampos anota o asiste 3/10 @2,05, Torres 3/9 @2,27, Sandoval 3/10 @2,67). El modelo «anota o asiste» ya falló 0 de 3 el 2-dic. Sin respaldo.

Predicciones comprobables para el `guion`:
- P1: Sandoval (Chivas) hace 2 o más remates (esperado 2,35; 7 de 10).
- P2: Ningún jugador de Monterrey hace 3 o más tiros al arco (nadie lo hizo en más de 1 de 8 partidos; Orellano 1/8, Cuypers 1/8).
- P3: Solo si Ocampos es titular: 3 o más remates (6 de 10; @1,24). Si no juega, no cuenta.

## Tabla de patas con cuota ≥ 1,50 mejor respaldadas (esperado = tasa/90 × 80/90, Poisson como referencia, p implícita = 1/cuota)
| Jugador | Línea | Cuota | X de n | Tasa/90 | Esperado | p Poisson | p impl. | Titular probable | Cumple 7/10 |
|---|---|---|---|---|---|---|---|---|---|
| Omar Govea (CHI) | Remates 1+ | 1,62 | 4/7 | 1,34 | 1,19 | ≈0,70 | 0,62 | Sí (ambas fuentes; min 60-90) | No (n=7) |
| Bryan González (CHI) | Remates 2+ | 1,72 | 4/8 | 2,10 | 1,86 | ≈0,55 | 0,58 | Sí (ambas) | No |
| Roberto Alvarado (CHI) | Remates 2+ | 1,72 | 4/9 | 1,89 | 1,68 | ≈0,50 | 0,58 | Sí (ambas) | No |
| Roberto Alvarado (CHI) | Tiros al arco 1+ | 1,62 | 4/9 | 0,71 | 0,63 | ≈0,47 | 0,62 | Sí (ambas) | No |
| Bryan González (CHI) | Tiros al arco 1+ | 1,65 | 4/8 | 0,65 | 0,57 | ≈0,43 | 0,61 | Sí (ambas) | No |
| Ángel Sepúlveda (CHI) | Remates 2+ | 1,57 | 3/6 | 2,06 | 1,83 | ≈0,50 | 0,64 | DUDA (solo Sofascore; minutos medios 51) | No |
| Ricardo Marín (CHI) | Tiros al arco 1+ | 1,50 | 4/10 | 0,83 | 0,74 | ≈0,50 | 0,67 | DUDA (solo Sofascore; minutos medios 54) | No |
| Efraín Álvarez (CHI) | Tiros al arco 1+ | 1,55 | 3/9 | 1,07 | 0,95 | ≈0,61 | 0,65 | DUDA (solo Flashscore) | No |
| Lucas Ocampos (MTY) | Remates 4+ | 1,60 | 3/10 | 3,30 | 2,9 | ≈0,35 | 0,62 | DUDA (Sofascore sí, Flashscore lesionado) | No |
| Roberto de la Rosa (MTY) | Remates 3+ | 1,67 | 1/3 | 3,03 | 2,7 | — | 0,60 | Sí probable, pero n=3 | No (n=3) |
| Jesús Corona (MTY) | Remates 2+ | 1,65 | 2/8 | 1,14 | 1,01 | ≈0,28 | 0,61 | Sí (ambas) | No |
| Uroš Đurđević, Omar Gálvez y otros delanteros de Monterrey | cualquiera | — | sin historial | — | — | — | — | — | Sin historial: no entran |

Lo que SÍ llega a 7 de 10 (todas bajo 1,50, útiles solo como sencilla/protección, no para BB):
- Santiago Sandoval (CHI, titular probable en ambas fuentes): remates 1+ @1,07 8/10; **2+ @1,40 7/10** (esperado 2,35; colchón informativo +0,85; Poisson ≈0,71 vs implícita 0,71: ni a favor ni en contra del precio). Tasa 2,64/90.
- Bryan González (CHI): remates 1+ @1,15 7/8 (n=8, no llega a 10).
- Lucas Ocampos (MTY, si juega): remates 3+ @1,24 6/10 (no cumple).

## Tiros al arco por jugador
Máximo respaldo: Alvarado 1+ @1,62 y B. González 1+ @1,65 (4 de 8-9, sin llegar a 7). Rangel (portero Chivas) y Cárdenas no tienen mercado. Nadie de Monterrey con ≥1,50 supera 3/8 (Orellano 2+ @2,12 3/8 con 37 min medios; Corona 1+ @1,75 3/8 → el colchón es −0,07).

## Anota / anota o asiste / asiste (cuota y regularidad, sin predecir)
| Jugador | Anota | Anota o asiste | Asiste | Nota |
|---|---|---|---|---|
| Ocampos | @3,10 2/10 | @2,05 3/10 | @2,75 2/10 | duda |
| Torres | — | @2,27 3/9 | @2,22 3/9 | sí; 3 partidos con asistencia (4 asistencias en 9) |
| Sandoval | @3,20 1/10 | @2,67 3/10 | @4,05 2/10 | titular |
| Sepúlveda | @2,77 2/6 | @2,18 2/6 | @3,40 0/6 | duda |
| Marín | @2,95 2/10 | @2,45 2/10 | @3,90 0/10 | duda |
| E. Álvarez | @4,65 2/9 | @2,82 2/9 | @3,25 1/9 | duda |
| Orellano | @3,90 2/8 | @2,77 2/8 | — | duda |
| de la Rosa | @3,50 1/3 | @2,77 1/3 | — | n=3 |
Ninguna llega a 7 de 10 ni a 4 de 10. Sin respaldo; el 2-dic «anota o asiste» falló 0 de 3.

## Tarjeta de jugador (cuotas altas; regularidad de amarillas en ≤10)
Árbitro Ramos Palazuelos: 4,44 amarillas/partido en 149 partidos (4,33 en Liga MX 26-27, 9 partidos; ValueStats, leído 2-dic 22:19); partido decisivo. Veces con amarilla: Torres 3/9 @17,0 · Chávez 3/8 @17,0 · F. González 3/10 @15,5 · D. Aguirre 3/10 @14,5 · Ledezma 3/10 @15,0 (duda, Flashscore) · Sandoval 3/10 @19,5 · Salcedo 2/7 @13,5 · Ambríz 2/7 @24,0. Con una tasa suavizada de ≈10-14 % (la medición propia da 11,7 % frente a la implícita de 4-6 %), la cuota 14-17 tiene valor esperado positivo, pero es lotería (se cae 87-90 % de las veces), no cumple 7 de 10 y no sirve de pata de BB con respaldo. Se informa, no se recomienda. Sin una estrategia validada para tarjeta de jugador (+7,5 % vigilada).

## Suplentes de oro (Chivas, entran 15-30 min; no son titulares)
Kevin Castañeda: remates 2+ @1,55, 3/6 (tasa 4,4/90, minutos medios 31); Brian Gutiérrez: sot 1+ @1,60 3/7, remates 3+ @2,27 2/7 (3,96/90); Hugo Camberos: remates 2+ @1,78 1/4; Jesús Hernández: n=4, 17 min. Minutos inciertos, X de n < 7: no entran a ningún combo.

## Portero y parejas
- Atajadas: Betano no ofrece mercado de portero en este partido. Referencia de contexto (no apostable): Rangel (CHI) 2-5 atajadas/partido en sus últimos 9; Cárdenas (MTY, reemplaza a Andrada) 4, 8, 4 en 3 partidos.
- «Cualquiera de los jugadores…»: Betano no lo ofrece (`parejas: []`). No hay unión que calcular.

## BB Boost (cada pata ≥1,50, total ≥5,00): patas de jugador respaldadas
**Ninguna.** Con X de 10 ≥ 7 y titular probable solo existen Sandoval remates 1+/2+ y B. González remates 1+, todas con cuota < 1,50 (no valen como pata de BB). Las patas ≥1,50 más cercanas (Govea, B. González, Alvarado) están en 4 de 7-9 y no cumplen. Decirlo es válido: este partido se arma con equipo (goles, córners, tarjetas) y no con jugadores. Si el usuario aun así quiere una pata de jugador por contexto, la menos mala es Sandoval remates 2+ @1,40 (7 de 10, titular) pero hay que resolver que queda bajo 1,50 y en un BB de 3 patas obliga a subir las otras.

## Mejores 5 patas de jugador (por respaldo, no por EV)
1. Sandoval (CHI) remates 2+ @1,40 · 7/10 · 2,64/90 · titular sí (S+F) · cumple, pero <1,50.
2. B. González (CHI) remates 1+ @1,15 · 7/8 · 2,10/90 · titular sí · protección.
3. Govea (CHI) remates 1+ @1,62 · 4/7 · 1,34/90 · titular sí.
4. B. González (CHI) remates 2+ @1,72 · 4/8 · 2,10/90 · titular sí.
5. Alvarado (CHI) remates 2+ @1,72 · 4/9 · 1,89/90 · titular sí (también sot 1+ @1,62 4/9).

## Límites
- Sin once oficial; Sofascore y Flashscore difieren en Ocampos, Orellano, Marín, Sepúlveda, Ledezma, Álvarez y Djurdjevic; releer ~1 h antes (21:00 Bogotá del 3-dic) y recalcular.
- Historial corto en Monterrey por lesiones (de la Rosa n=3, Cárdenas n=3, J. Rodríguez n=5, Ambríz n=7): X de n con n<7 no se evalúa contra «cumple».
- Tasa por 90 de suplentes inflada por minutos cortos. Sin factor del rival por puesto. Sin faltas recibidas ni entradas de jugador (Betano no las ofrece aquí). Sofascore y Betano/Opta pueden contar remates distinto.
- Una sola lectura de cuotas (2-dic 22:03); sin relectura.
