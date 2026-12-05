# Goles y resultado para el BB Boost — Deportivo Cali (L) – América de Cali (V), clásico vallecaucano
Primera A, cuadrangulares Grupo B, fecha 5 de 6 · hoy 5-dic 19:00 Bogotá · análisis escrito 5-dic ~17:25 Bogotá.

**Fuentes y límites de lectura**
- Cuotas y mercados que valen: Bet Builder de Betano leído 17:05 (`bb/contexto_bb_1710.md`, id 96555125). La ficha y el modelo usan cuotas de las 02:55.
- X de 10: calculado por mí con `sofascore/deportivo-cali-america-de-cali.json` (últimos 10 oficiales de cada equipo, cualquier sede, incluye 2 de Copa Colombia de América; leído 4-dic ~20:43 Bogotá). Coincide con la ficha en todas las líneas que ella trae. Directos n = 6.
- Cumple = ≥ 7 de 10 en AMBOS equipos (6 de 10 se muestra y no cumple). Sin goles por tiempo: 1T/2T y 1T/FT solo modelo y mercado.
- Onces probables (Sofascore 17:08), no confirmados; oficiales ≈ 18:00. Árbitro Diego Ulloa Angulo (Sofascore).
- «p implícita» = 1/cuota normalizada con el lado contrario (sin margen) a las 17:05. «p modelo» = súper modelo con cuotas de las 02:55.
- Corrección ya hecha en `notas/`: derbi = sí (la nota de las 21:10 del 4-dic decía no; el `contexto/` JSON todavía no lo refleja).

## Enfoque de mercados
Pesan: (1) goles totales Menos (esperado 1,95 contra línea 2,5: colchón +0,55; directos 5 de 6 con Menos 2,5, media 1,33 goles); (2) ambos marcan No y doble oportunidad (América o empate cumple 8 y 9 de 10); (3) goles por equipo Menos 1,5 (Cali cumple 7 y 9, pero cuota 1,40). Más goles solo con Más 1,5 (7 y 6). Resultado directo 1/2: sin regularidad (Cali ganó 2 de 10, América 4). 1T/2T y 1T/FT: solo modelo y mercado.

## Qué cambió entre las 02:55 y las 17:05
Casi nada: Cali 2,40 → 2,47, América 3,30 → 3,15, empate 3,05 igual, Menos 2,5 1,50 igual, ambos marcan 2,07/1,67 igual; 1T y 2T idénticos. El modelo está vigente salvo un pequeño giro hacia América (1X2 y doble oportunidad: América o empate 1,62 → 1,57).

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
1. **Esperado (dato; cálculo mío con sofascore):** Cali hace 1,1 y concede 1,0; América hace 1,1 y concede 0,7. Esperado: Cali (1,1 + 0,7)/2 = **0,90**, América (1,1 + 1,0)/2 = **1,05**, total **1,95**. Directos (6): 0-0 en dos, 1-0, 0-2 (dos), 1-2: media 1,33. → **A favor** de Menos 2,5 (+0,55) y Menos 3,5 (+1,55); a favor de Más 1,5 con +0,45 (esperado 1,95). **Matiz de forma:** los partidos de Cali suben (3,3 goles en los 3 últimos contra 2,1 de media: en contra de Menos); los de América bajan (1,3 contra 1,8: a favor).
2. **Qué se juega y ritmo (nota + tipster sin verificar):** clásico vallecaucano (derbi), cuadrangular fecha 5 de 6, solo el líder pasa; Cali 4.º con 2 pts **necesita ganar**; América 3.º con 5. Reglas del tipster: «partido decisivo → primeros tiempos más cerrados» (a favor de 1T Menos, en contra de ambos marcan Sí) y «necesita ganar → se abre en el 2T si no va por delante» (a favor de 2T Más 0,5 @1,37; en contra de 2T Menos 1,5). Ritmo del guion de la ficha: cerrado. Derbi con 2 pts en 4 jornadas: tensión, no necesariamente goles.
3. **Bajas y once (dato, probables 17:08):** Cali 4-2-3-1 completo, sin bajas listadas (Gallese; Viáfara, Caldera, F. Álvarez, Velasco; D. Giraldo, L. Chaverra; S. Rodríguez, Benedetti, Manyoma; Dinenno). América sin Murillo, Quiñones, Mina y Bertel (la posición de cada uno no está leída en el repo; no se afirma qué línea toca): J. Fernandes; Márquez, Tovar, M. Torres, N. Hernández; Cavadia, Escobar; D. Valencia, Y. Guzmán, Tortolero; T. Ángel. → Cuatro bajas en América: en contra de «América marca» (Más 0,5 @1,52, 5 y 6 de 10) y de ambos marcan Sí; matiz a favor de Cali. Árbitro Ulloa: 11 penales en 47 partidos de la Finalización (≈ 0,23 por partido); sin referencia de liga en el repo para saber si es alto: sin dato.
4. **Alertas del modelo (dato):** `alertas = []`, `historial_vs_mercado = {}`: no hay el alejamiento de 22–48 pts. Aun así, el modelo se ancla al mercado (lambdas 1,17 / 0,95) y reproduce sus cuotas a ±1–2 pts: no es una segunda opinión independiente. Se reporta; no se usa como argumento a favor.
5. **Ambos marcan (dato):** Sí: L 5, V 5, D 1 de 6 → no cumple y en contra. No: L 5, V 5, D 5 de 6 → no cumple por la muestra de 10 (5 y 5) pero los directos lo respaldan. Contexto de la ficha: «-» para Sí (directos 1 de 6 y partido decisivo).
6. **Resultado/doble oportunidad (dato):** 1: L 2, V 1, D 1 de 6; X: 6, 5, D 2; 2: 2, 4, D 3; Cali o empate: 8, 6, D 3; **América o empate: 8, 9, D 5 de 6 (cumple)**; Cali o América (no empate): 4, 5, D 4. Empate es el resultado más frecuente (Cali 6 de 10). Precio sin margen: 1 38,6 %, X 31,2 %, 2 30,2 %.
7. **1T/2T y descanso/final (modelo/mercado, sin regularidad):** 1T: modelo y mercado igual, empate al descanso ≈ 50 % (modelo 49,95 %, 1,87 a las 02:55); Menos 1,5 1T @1,26 (modelo 77 %). 2T Más 0,5 @1,37 (modelo 68,7 %). 1T/FT (cuotas 02:55, no releídas en el BB): Empate/Empate 4,05 (22,3 %), Cali/Cali 3,95 (22,2 %), América/América 5,50 (15,3 %), Empate/Cali 5,10 (16,2 %), Empate/América 6,70 (11,6 %).
8. **Hándicap/asiáticas:** el catálogo BB leído no lista hándicap de goles (solo córners y tarjetas): sin dato.

## Tabla: todas las líneas de goles/resultado del BB (cuotas 17:05)
L = Cali (últimos 10), V = América (últimos 10), D = directos (n 6). En líneas de equipo L y V = «ataque del equipo» y «lo que concede el rival». Cumple = ≥ 7 en L y V.

| Selección | Cuota | Esperado / colchón | L | V | D | Cumple | p implícita | p modelo (02:55) |
|---|---|---|---|---|---|---|---|---|
| Total Más 0,5 | 1,12 | 1,95 / +1,45 | 7 | 7 | 4 de 6 | sí | 83,6 % | 86,9 % |
| Total Menos 0,5 | 5,70 | | 3 | 3 | 2 | no | 16,4 % | 13,1 % |
| **Total Más 1,5** | **1,52** | 1,95 / +0,45 | 7 | 6 | 3 | no (V 6) | 61,4 % | 61,2 % |
| Total Menos 1,5 | 2,42 | | 3 | 4 | 3 | no | 38,6 % | 38,8 % |
| Total Más 2,5 | 2,50 | 1,95 / −0,55 | 4 | 4 | 1 | no | 37,5 % | 34,4 % |
| **Total Menos 2,5** | **1,50** | 1,95 / +0,55 | 6 | 6 | 5 | no (6 y 6) | 62,5 % | 65,6 % |
| Total Más 3,5 | 4,65 | / −1,55 | 2 | 1 | 0 | no | 20,1 % | 15,7 % |
| Total Menos 3,5 | 1,17 | / +1,55 | 8 | 9 | 6 | sí | 79,9 % | 84,3 % |
| Total Menos 4,5 / 5,5 | cuota no leída | | Menos 4,5: 9 y 10 (D 6); Menos 5,5: 10 y 10 (D 6) | | | cumple | | |
| Cali Más 0,5 | 1,40 | 0,90 / +0,40 | 7 | 6 | 2 | no (V 6) | 71,4 %* | 68,9 % |
| Cali Más 1,5 | 2,80 | / −0,60 | 3 | 1 | 0 | no | 33,3 % | 31,5 % |
| Cali Menos 1,5 | 1,40 | 0,90 / +0,60 | 7 | 9 | 6 | sí | 66,7 % | 68,5 % |
| América Más 0,5 | 1,52 | 1,05 / +0,55 | 5 | 6 | 3 | no | 65,8 %* | 61,2 % |
| América Más 1,5 | 3,35 | / −0,45 | 3 | 5 | 3 | no | 27,8 % | 23,5 % |
| América Menos 1,5 | 1,29 | 1,05 / +0,45 | 7 | 5 | 3 | no (V 5) | 72,2 % | 76,5 % |
| América Menos 2,5 | 1,06 | / +1,45 | 9 | 10 | 6 | sí | 94,3 %* | 93,7 % |
| Ambos marcan Sí | 2,07 | sin colchón | 5 | 5 | 1 | no | 44,7 % | 43,1 % |
| **Ambos marcan No** | **1,67** | | 5 | 5 | 5 | no (5 y 5) | 55,3 % | 56,9 % |
| 1 (gana Cali) | 2,47 | | 2 | 1 | 1 | no | 38,6 % | 39,9 % |
| X | 3,05 | | 6 | 5 | 2 | no | 31,2 % | 31,9 % |
| 2 (gana América) | 3,15 | | 2 | 4 | 3 | no | 30,2 % | 28,2 % |
| Cali o empate | 1,38 | | 8 | 6 | 3 | no (V 6) | 69,3 % | 71,8 % |
| **América o empate** | **1,57** | | 8 | 9 | 5 | **sí** | 60,9 % | 60,1 % |
| Cali o América (no empate) | 1,37 | | 4 | 5 | 4 | no | 69,8 % | 68,1 % |
| Goles 1T Más 0,5 / Menos 0,5 | 1,60 / 2,25 | sin ficha 1T | — | — | — | sin dato | 58,4 / 41,6 % | 59,4 / 40,6 % |
| Goles 1T Menos 1,5 | 1,26 | | — | — | — | sin dato | 79,4 %* | 77,0 % |
| Goles 2T Más 0,5 / Menos 0,5 | 1,37 / 3,00 | | — | — | — | sin dato | 68,7 / 31,3 % | 68,7 / 31,3 % |
| Goles 2T Más 1,5 / Menos 1,5 | 2,62 / 1,47 | | — | — | — | sin dato | 35,9 / 64,1 % | 32,5 / 67,5 % |
| 1T/FT | cuotas 02:55 arriba | | — | — | — | sin dato | | 12–22 % c/u |
| Ambos anotan 1T | no leído en el BB | | — | — | — | sin dato | | |

\* una sola cara leída: es 1/cuota, incluye margen. No hay línea «Total 2-4» en el BB leído: no se usa.

## Las 3 mejores patas de goles/resultado (cuota ≥ 1,50) y apoyos
1. **Total Menos 2,5 goles @1,50.** L 6, V 6, D 5 de 6 (casi cumple). Colchón +0,55. p implícita 62,5 %, modelo 65,6 %. EV con modelo −1,6 %, con implícita −6,3 %. A favor: esperado 1,95; derbi decisivo; América bajando (1,3 en los 3 últimos); directos 5 de 6. En contra: Cali subiendo (3,3 en los 3 últimos, incluida la goleada 1-4 en Bucaramanga) y Cali necesita ganar (el 2T se puede abrir). **Línea una unidad más segura: Total Menos 3,5 @1,17 (cumple 8 y 9, D 6 de 6; cuota <1,30, apoyo; p implícita 79,9 %).** Guion que exige: 0-0, 1-0, 0-1, 1-1, 2-0 o 0-2.
2. **América o empate @1,57.** L 8, V 9, D 5 de 6 (cumple). p implícita 60,9 %, modelo 60,1 %. EV −4,4 % con implícita, −5,6 % con modelo. A favor: América perdió 1 de 10 (no perdió en 9), Cali sin victorias en el cuadrangular (2 pts) y ganó 2 de 10. En contra: es la doble oportunidad del equipo visitante, y América llega con 4 bajas; esta familia («X o empate» del equipo menor) fue 0 de 5 en BB. Aquí el equipo menor por tabla y forma es Cali (4.º, 2 de 10 victorias), no América; el mercado solo da ventaja de local a Cali (2,47 contra 3,15). Se muestra con esa advertencia. Sin línea más segura en el BB. Guion: Cali no gana, es decir, 0-0, 1-1 o gana América.
3. **Ambos marcan No @1,67.** L 5, V 5, D 5 de 6 (no cumple por la muestra de 10). p implícita 55,3 %, modelo 56,9 %. EV −7,6 % implícita, −5,0 % modelo. A favor: directos, 4 bajas de América, guion cerrado, la ficha da «-» a Sí. En contra: solo 5 y 5 en los 10; Cali y América son 5 de 10 en marcar los dos. Sin línea más segura. **Va junto con Menos 2,5 muy correlacionada** (ver abajo); funciona como pata propia si se descarta Menos 2,5.

**Alterna (guion que se abre):** Total Más 1,5 @1,52 (L 7, V 6, D 3 de 6; colchón +0,45; p 61,4 %): no cabe con Menos 2,5 (solo exactamente 2 goles, ≈ 27 %).
**Apoyos 1,30–1,49 (no entran al combo):** Cali Menos 1,5 @1,40 (cumple 7, 9, D 6 de 6; la mejor regularidad); Cali o empate @1,38 (8, 6, D 3); Cali Más 0,5 @1,40 (7, 6, D 2); Cali o América @1,37 (4, 5); Goles 2T Más 0,5 @1,37 y Menos 1,5 @1,47 (sin dato). Total Menos 3,5 @1,17 y Más 0,5 @1,12: cumplen pero pagan <1,30.
Otras ≥ 1,50 sin regularidad suficiente: América Más 0,5 @1,52 (5 y 6; marca el visitante con 4 bajas: en contra), 1T Más 0,5 @1,60 (sin dato), Total Más 2,5 @2,50, 1X2.

## Combos y reglas aprendidas (honestidad)
- **Correlación (Poisson independiente ajustado a las cuotas de las 17:05, cálculo mío, no es el súper modelo; λ 1,17 / 1,01):** Menos 2,5 + América o empate 42,0 % (producto de implícitas 38,1 %); Menos 2,5 + ambos marcan No 49,6 % (producto 34,6 %: casi superpuestas, el BB descontará el precio); Menos 2,5 + América o empate + ambos marcan No 28,6 %; América o empate + No 31,2 %.
- **X de 10 conjunto de los datos (Cali / América / directos de 6):** Menos 2,5 + América o empate 5 / 5 / 4; Menos 2,5 + No 4 / 5 / 5; las tres 3 / 4 / 4; América o empate + Cali Menos 1,5 (apoyo) 7 / 8 / 5. Es facilidad, no probabilidad.
- **Mejor par de goles/resultado por datos y contexto:** Total Menos 2,5 @1,50 + América o empate @1,57 (producto 2,36; 5 / 5 / 4 conjunto; 42 % por Poisson). No llega a 5,00 solo con goles/resultado: tres patas ≈ 1,50 × 1,57 × 1,67 = 3,93 antes del descuento de Betano por patas parecidas; el total se completa con otra familia (córners o tarjetas) que no analizo aquí.
- **Equipo débil:** «América o empate» queda en la familia que rindió 0 de 5; se explica arriba por qué aquí el equipo menor es Cali. Cali como pata de gol/resultado (Menos 1,5, Más 0,5, Cali o empate) es el equipo con 2 victorias en 10 y 3 goles en 4 partidos del cuadrangular: no se recomienda como pata a favor.
- **No mezclar espejo:** Menos 2,5 con Más 1,5; ambos marcan No con Cali Más 0,5 + América Más 0,5.

## Predicción comprobable para el `guion` (cuota ≥ 1,35 con mercado directo)
«Menos de 2,5 goles en 90 min» (@1,50, p implícita 62,5 %) y «América no pierde» (@1,57, p 60,9 %). Falla si hay 3+ goles o si Cali gana. La anterior del guion (no_pierde visitante @1,62) queda en 1,57.

## Límites
Sin goles por tiempo: 1T/2T sin X de 10. Once probable, no oficial (bajas de América y posición de cada uno sin leer). Modelo anclado al mercado de las 02:55 (casi vigente aquí). Directos n 6 con partidos de 2025; muestras de 10 pequeñas; 2 de los 10 de América son de Copa Colombia. Criterios de tipsters sin resultados verificados. Precio real del BB (mc-leg) no leído aquí; las patas parecidas lo bajan.
