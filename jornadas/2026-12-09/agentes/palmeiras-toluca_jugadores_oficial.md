# Jugadores · Palmeiras SP – Deportivo Toluca FC (Copa Intercontinental, 9-dic 12:00 Bogotá, Doha) · con ONCES OFICIALES

Fecha de la lectura: 9-dic. Onces: oficiales, `onces_oficiales_1055.md` (Sofascore `confirmed = true` 10:50–10:55 Bogotá + captura de Flashscore 10:48).
Cuotas usadas: (a) `bb/catalogo_0955.json` (Betano Bet Builder, 9-dic 09:55 Bogotá) para tarjeta, anota/asiste y líneas de 1T; (b) `raw/bet_palmeiras-sp-deportivo-toluca-fc.txt` = Betano página de partido, leída 8-dic 21:18 Bogotá (OJO: 13 h de antigüedad) para remates / tiros al arco / atajadas de jugador. Ninguna cuota se releyó con `mc-leg`.
Historial: `jugadores_sofascore/palmeiras-sp-deportivo-toluca-fc.json` (Sofascore; solo el once PROBABLE de las 02:19Z + dudosos; 3–10 partidos por jugador, NO siempre 10). Columnas leídas: minutos, remates, al arco, goles, asistencias, amarillas, rojas, faltas, entradas ganadas, atajadas, entradas totales, faltas recibidas, centros, xA, rating. «X de n» = veces que llegó a k en los n partidos que hay; cumple = ≥ 70 % con n ≥ 6 (equivale a 5 de 7 / 7 de 10; con n < 7 se avisa).
Ficha de estrategia leída: `estrategias/jugadores.md` y `estrategias/lectura_usuario.md`. No se excluyó ninguna línea de Betano por esto.

## Hallazgos de datos que cambian la lectura (leer primero)
1. **La cuota «tarjeta» de la ficha y de `lineas.csv` para este partido es la de TARJETA ROJA, no la de «Recibir una tarjeta».** Ej.: Barboza `tj=18.5` en la ficha (catálogo «Recibe una tarjeta roja»: 18); la cuota real de «Recibir una tarjeta» es 2,60 (id 10974448499). Igual en todos (Gallardo 22 vs 3,35; Hugo González 37 vs 6,5; Carlos Miguel 50 vs 8). Las filas `tarjeta` de jugador de este partido en `registro/lineas.csv` están mal; usar las del catálogo. A revisar en `betano_extraer.js` (par `1001136`), no lo toqué.
2. **Toluca: las líneas de Betano casi no corresponden al once oficial.** En Betano (catálogo y página) NO aparecen con ese nombre Paulinho, Helinho, Vega, Castro, Simón ni Pereira; sí aparecen Viñas, Angulo, Guzmán, Díaz, Barbosa, Briseño, Virgen, Cervantes, Aceves, etc., que NO están en el once. De los titulares de Toluca solo tienen línea y historial: **Gallardo, Bruno Méndez, Franco Romero, Hugo González (portero; solo tarjeta 6,5) y, por nombre dudoso, «Everardo del Villar» (Betano) = «Everardo López» (Sofascore; no confirmado que sean la misma persona, el once oficial dice «E. López/del Villar»)**. Paulinho, Helinho, Vega, Castro, Simón y Pereira: sin línea en Betano (con ese nombre) y sin historial guardado: no se recomienda nada de ellos. Las líneas de Viñas/Angulo/Guzmán/Díaz tienen historial pero NO son titulares: no se usan (riesgo de anulación/pérdida si no juegan).
3. **Portero de Toluca: Betano no ofrece atajadas** (Hugo González solo `tj`). La pata «atajadas del portero de Toluca» que se buscaba no existe; solo hay **Carlos Miguel (Palmeiras) atajadas** (2+ @1,18, 3+ @1,62, 4+ @2,50, 5+ @4,35).
4. **En el catálogo Bet Builder (09:55) las familias de remates / tiros al arco / atajadas de jugador a partido completo vienen con la lista de selecciones VACÍA** (solo se listó el primer jugador, Felipe Anderson, suplente). Los tipos 595, 596 y 1000115 sí están en `allowed`, pero no hay ids de selección: **no está comprobado que remates de Murilo o atajadas de Carlos Miguel entren al Bet Builder ni a qué precio**. Sí tienen selecciones y precio en el catálogo: «Recibir una tarjeta», «Anota o asiste», «Asistencias totales», «Tiros al arco 1T» y «Remates 1T» por jugador.
5. **Líneas de 1T de jugador (tiros al arco / remates 1T): sin historial por tiempo → «sin dato», no se recomiendan** (ej. Sosa 1T tiros al arco 1+ @1,95; Arias 1T 1+ @2,00; Gallardo 1T remates 1+ @1,53).
6. **«Flaco López» (Betano) y «Jhon López» (once del usuario) = en Sofascore «López J.» = José Manuel López (pid s1094179), delantero.** El nombre no casó con Betano en la ficha (aparece «sin historial»), pero hay 8 partidos. Es la identificación más probable; no la verifiqué contra Betano.
7. Muestras cortas: Sosa 5 partidos (minutos 76, 77, 30, 60, 10: viene de regreso, tasa p90 poco fiable), Hugo González 5, Barbosa 3. Muestra Toluca = 3–10 según jugador, casi toda Liga MX.

## Lectura de jugadores (ficha `estrategias/jugadores.md`, punto por punto)

| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Solo once oficial/probable (fuente y hora) | Palmeiras: once oficial = probable (Sofascore + Flashscore, 10:48–10:55). Toluca: oficial muy distinto del probable (sin Angulo, Guzmán, Díaz, Viñas); 6 de sus 11 titulares sin historial o sin línea. | A favor: Palmeiras completo (11 con historial; Sosa solo 5 partidos). En contra: Toluca. Sin dato: Paulinho, Helinho, Vega, Castro, Simón, Pereira. |
| 2 | Esperado = tasa/90 × minutos × factor rival | Titulares con 90 min: Carlos Miguel, Murilo, Gómez, Barboza, Giay, Freitas (≈ 85–90); Arias 77 y López 66 (suelen salir antes), Sosa ≈ 70–76 (muestra corta). Esperados abajo. | Calculado por jugador; la ficha usa 80 min fijo para todos (a un portero le corresponden 90). |
| 3 | Rival: qué concede al puesto; portero rival | Toluca 5-4-1 con un solo punta. Datos de estilo (Sofascore): Palmeiras concede 4,1 tiros al arco y Toluca los hace 5,9 (casi todo Liga MX, de local). Mariani, árbitro europeo de pocas tarjetas en torneos de selecciones, 4,35 pts/pp en sus últimos 20. | A favor de remates de defensas de Palmeiras (córner/balón parado contra bloque bajo) y de tarjeta a Barboza. En contra de tiros al arco de Toluca (un punta). |
| 4 | Guion del partido (delantero del que domina; mediocampista del que defiende comete más faltas) | Palmeiras favorito (1,91; clasifica 1,47) con 3-4-2-1 y carrileros; Toluca 5-4-1 cerrado, contra con Helinho/Vega/Paulinho. Lectura de usuario #1: favorito que domina → atajadas del portero rival (aquí no hay línea de Toluca; sí Carlos Miguel, que sufre si Toluca tira) y tiros al arco del favorito. | A favor: tarjetas a defensas de Palmeiras que frenan contras (Barboza), remates de zagueros en balón parado (Murilo). En contra: atajadas de Carlos Miguel (Toluca cerrado) y tiros al arco de Toluca. |
| 5 | Regularidad (≤ 10 partidos) y minutos | Ver tablas por jugador. | Cumplen (≥ 5/7): Barboza tarjeta 6 de 7; Murilo remates 1+ 5 de 6 (n 6). Carlos Miguel atajadas 3+ 5 de 8 (62 %): no cumple. |
| 6 | Goleador (solo si el usuario lo pide) | No lo pidió para esta jornada. Se anotan 2 datos: López aoa 2 de 8 (cuota 1,83), Arias aoa 4 de 8 (2,25), Sosa aoa 3 de 5 (2,27). | Sin recomendación: ninguna llega a 70 %; «anota o asiste» de López a 1,83 va muy por debajo de lo que paga (25 % contra 55 % del precio). |

## Palmeiras (titulares oficiales) · remates / tiros al arco / atajadas / tarjeta
Cuota de remates/tiros: página 8-dic 21:18; tarjeta: catálogo 09:55. Solo se listan las líneas con cuota ≥ 1,50 y el jugador en el once.

| Jugador (titular) | Línea @cuota | X de n | Minutos recientes | Esperado | Cumple | Lectura |
|---|---|---|---|---|---|---|
| **Alexander Barboza** (zaga izq., 90 min) | **Recibir una tarjeta @2,60** | **6 de 7** (amarilla) | 90,90,85,90,45,71,90 | 1 de cada 1,2 partidos; con la regla de recorte (prior 30 % por zaga, peso 10) ≈ 50 % | **Sí (6/7)**, n 7 | Cuota implica 38 %. Zaga que recibe las contras de Helinho/Vega/Paulinho; Palmeiras favorito. Árbitro Mariani: neutral-favorable a tarjetas de Palmeiras. Ojo: «amarilla» de Sofascore, no contrastada con Flashscore. |
| Carlos Miguel (portero, 90) | Atajadas 3+ @1,62 | 5 de 8 (1,3,6,4,1,4,1,4) | 90 en los 8 | tasa 3,0/90; con estilo (Palmeiras concede 3,2 atajadas rivales, Toluca genera 4,5) ≈ 3,0–3,7; con Toluca de un solo punta ≈ 3,0–3,3 | No (62 %, < 70 %) | Cuota implica 62 %: es justa. 4+ @2,50 = 4 de 8 (50 %); 2+ @1,18 <1,50. Es una pata de «Toluca tira bastante», contradice parte del guion cerrado. |
| Murilo (zaga der., 83–90 min) | **Remates 1+ @1,75** | **5 de 6** (2,1,0,1,1,1) | 90,90,83,74,90,90 | tasa ≈ 1,0/90 → 1+ ≈ 62–65 % | Sí por 5/7 (5 de 6), n 6 | Cuota implica 57 %. Zaga que remata en balón parado; si Palmeiras acumula córners contra bloque bajo, más cabezazos. Sin identificarlo en Betano con ese nombre («Murilo Cerqueira»): lo asumo, confirmar en el cupón. SOT 1+ @3,00: 2 de 6. |
| Gustavo Gómez (zaga central) | Remates 1+ @1,62 | 4 de 7 | 90 casi todos | 0,77/90 → 1+ ≈ 50 % | No | Cuota implica 62 %: por encima de lo que los datos dicen. |
| Jhon Arias (mediapunta, 77 min típico) | Remates 3+ @1,83 · tiros al arco 2+ @2,45 · anota o asiste @2,25 | 4 de 8 · 3 de 8 · 4 de 8 | 77,86,90,17,71,45,90,75 | remates ≈ 2,0 (colchón −1 en 3+) | No | Reparte juego; minutos irregulares. |
| Ramón Sosa (único punta, ≈ 70–77 min) | Remates 3+ @1,50 · tiros al arco 2+ @2,27 · anota o asiste @2,27 | 2 de 5 · 1 de 5 · 3 de 5 | 76,77,30,60,10 | remates ≈ 3,5 (p90 3,9) | No (n 5) | Mejor guion de tiro (punta del favorito) pero 5 partidos y minutos de recuperación: sin historial suficiente. 1+ tiros al arco @1,30 y 2+ remates @1,15 < 1,50. |
| «Flaco» López (J. López, 66 min típico) | Remates 4+ @1,80 · tiros al arco 2+ @2,25 · anota o asiste @1,83 | 1 de 8 · 1 de 8 · 2 de 8 | 66,77,71,30,71,45,90,79 | remates ≈ 2,7 | No | Sale antes de los 70 minutos casi siempre. |
| Agustín Giay (carrilero) | Tarjeta @3,00 · remates 2+ @2,75 | 2 de 6 · 0 de 6 | 90 | — | No | Tarjeta: 33 % = el precio. |
| Marlon Freitas / L. Evangelista / Arthur Gabriel (medios) | Tarjeta @4,45 / @4,85 / @5,00 · remates 2+ @2,07 (Freitas, Evangelista) · Arthur remates 1+ @1,55 | 2 de 8 · 0–1 de 8 · Arthur 0 de 8 | — | — | No | Sin respaldo. |

## Toluca (titulares con línea Y con historial)
| Jugador | Línea @cuota | X de n | Minutos | Esperado | Cumple | Lectura |
|---|---|---|---|---|---|---|
| Jesús Gallardo (carrilero/lateral, 90) | Tarjeta @3,35 · remates 2+ @1,60 · tiros al arco 1+ @1,78 | 3 de 10 · 4 de 10 · 4 de 10 | 90 en los 10 | remates 1,3 (colchón −0,2 en 2+) | No | Su 9 de 10 en remates 1+ paga 1,12. Faltas: 0–4 por partido. |
| Franco Romero (medio defensivo) | Tarjeta @3,30 · remates 1+ @1,52 | 2 de 9 · 4 de 9 | 76–90 | 0,6 | No | Sin respaldo. |
| Bruno Méndez (zaga central) | Tarjeta @2,87 · remates 1+ @1,91 | 2 de 6 · 0 de 6 | 70–90 | 0 | No | Sin respaldo. |
| «Everardo del Villar» (≟ E. López, Sofascore) | Tarjeta @3,30 · remates 1+ @1,91 | 0 de 8 · 3 de 8 | 27–90 | — | No | Identidad no confirmada; minutos irregulares. |
| Hugo González (portero) | Tarjeta @6,50; sin línea de atajadas | 1 de 5 | 90 | — | — | Su 7,4,2,6,4 atajadas por partido (Liga MX) no tiene mercado. |
Sin historial o sin línea (no se recomienda nada): Paulinho, Helinho, Vega, Castro, Simón, Pereira.

## Las 3 patas de jugador que mejor aguantan (y sus límites)
1. **Alexander Barboza «recibir una tarjeta» @2,60 (6 de 7 amarillas, cumple).** Titular oficial, 90 min. A favor: racha, contexto de contras de Toluca, Mariani no frena a Palmeiras. En contra: serie de Sofascore sin contrastar; el árbitro tiene tarjetas bajas en Champions/Mundial; si Palmeiras manda y Toluca no sale, hay pocas faltas de zaga; Betano cuenta amarilla y roja. Cabe en un BB **en lugar** de «tarjetas Palmeiras Más 1,5» (misma familia, dependen entre sí: si Barboza cae, ya aporta 1 de las 2); poner ambas baja el precio real.
2. **Murilo «remates 1+» @1,75 (5 de 6, n 6, cabeza/balón parado).** Titular, 90 min. En contra: solo 6 partidos de historial, es un zaga con tasa ≈ 1 remate/90 (si no hay córners, 0), el nombre en Betano («Murilo Cerqueira») no está confirmado y **el Bet Builder no mostró esa selección en el catálogo de 09:55** (lista vacía). Familia remates: no mezclarla con remates de equipo de Palmeiras en el mismo combo.
3. **Carlos Miguel «atajadas 3+» @1,62 (5 de 8, no cumple).** Titular, 90 min. Es justa (62 % del precio contra 62 % del historial) y choca con el guion de Toluca cerrado (5-4-1, un punta): solo se sostiene si Toluca llega con tiros desde fuera del área o Palmeiras se adelanta. Mismo problema de catálogo vacío. Se juega solo como sustituta de «tiros al arco Toluca Más» (misma variable, no se suman).

## Encaje con el BB (familias distintas; precio real SIN leer)
- El guion cambió con el once oficial (Toluca 5-4-1, Palmeiras con la iniciativa): pierden fuerza córners Toluca Más 4,5, tiros al arco Toluca Más 4,5 y remates Palmeiras Menos 16,5.
- Forma sugerida (lectura, no cotizada): una pata de tarjeta como **Barboza tarjeta @2,60** + una pata de resultado/volumen de Palmeiras (p. ej. Gana Palmeiras @1,91 o córners/remates de Palmeiras Más) + una pata de gol (p. ej. goles). Producto aprox. = 2,60 × 1,91 × 1,5–1,9 ≈ 7,5–9,5 nominal; el precio BB real será menor y hay que leerlo con `mc-leg`.
- **«X de 10 conjunto» con jugadores** (calculado a mano, partidos comunes de Sofascore; `bb_conjunto.py` no lee jugadores): Barboza tarjeta + Murilo remates 1+ = **4 de 6** (Palmeiras); Barboza + Carlos Miguel 3+ atajadas = 3 de 7; Murilo + Carlos Miguel = 3 de 6; las tres juntas = 2 de 6. Toluca: no aplica (ninguna de las patas es de Toluca). Muestra de 6–7 partidos, no de 10.

## Predicciones comprobables para el `guion`
- Barboza recibe tarjeta (amarilla o roja) en los 90 minutos: sí (p ≈ 45–50 %, cuota 2,60).
- Murilo remata al menos una vez: sí (p ≈ 60–65 %, cuota 1,75).
- Carlos Miguel hace 3 o más atajadas: 55–60 % (justo con 1,62); 4+ ≈ 40 %.
- Ningún jugador de Toluca (con línea) llega a 2 remates, salvo Gallardo (39 %) o Romero (<10 %); Gallardo 2+ remates no se recomienda.
- Ningún titular de Toluca sin historial (Paulinho, Helinho, Vega) se evalúa; si alguno marca o asiste no hay línea comparable.

## Límites
- Cuotas de remates/tiros/atajadas de la página con 13 h de edad; relectura con `mc-leg` pendiente. Sin selecciones de esos mercados en el catálogo BB.
- Historial = Sofascore, 3–10 partidos, casi todo liga doméstica (Brasileirão para Palmeiras, Liga MX para Toluca): no viaja limpio a un partido de eliminación en neutral.
- Entradas, faltas cometidas y faltas recibidas de jugador: **Betano no ofrece esos mercados en este partido** (solo remates, tiros al arco, atajadas del portero, tarjeta, anota/asiste, asistencias y 1T).
- La p del modelo de jugador no se usó (inflada 7–26 pts); las probabilidades de arriba son mías: tasa histórica reducida hacia un valor base (zaga ≈ 30 % tarjeta) o Poisson con la tasa/90; honestidad: ±10 pts.
- Estrategia de jugadores no validada: acierto de líneas de jugador 12,4 % y ROI plano −61,6 % (medición del repo).
