# Retroalimentación: Champions, Europa League y Conference League frente a ligas nacionales y Sudamérica

**Fecha y hora:** 8-dic-2026, 10:55 (Bogotá).
**Fuentes:** `registro/lineas.csv` + `lineas_archivo/` (297.038 líneas ya resueltas, 12-nov → 7-dic), `registro/sugerencias.csv`, `balance_bb.json`, `jornadas/*/balance/boletos_betano.json`, `jornadas/*/guion_calificado.json`, dashboard «Mando» (funciones reales `pasa`/`unoPor`, filtro «Prueba v1»). Cuotas: las leídas por el pipeline en cada jornada (una lectura).
**Cómo se midió:** ROI plano = media de (cuota−1 si se dio, −1 si no), una línea por mercado y partido (`uno`). IC95 por bootstrap por partido (las líneas de un mismo partido están correlacionadas). «Precio» = probabilidad implícita de la cuota.

## 0. Lo esencial
1. **Las copas europeas casi no tienen datos:** solo **4 jornadas** (24, 25 y 26-nov: 9 partidos de Champions por día, 18 de Europa y 18 de Conference el 26). Filtro v1: **85 líneas en 34 partidos**. Con eso el margen de error es de ±40 puntos de ROI.
2. **No hay diferencia demostrable entre competiciones.** Las comparaciones entre grupos tienen IC que cruza cero por todos lados (Copas vs ligas nacionales de Europa: +1,0 pts, IC −27/+30).
3. **Lo que sí se ve:** el filtro rinde por encima del precio en casi todas partes (acierto 58 % contra 53 % del precio) y **en ninguna competición el «sin filtro» gana** (−17 % plano). La única con IC95 que excluye el cero es **Sudamérica (+26,9 %, [+1, +50], 35 partidos)**, y desaparece si se relaja el filtro. Es una pista, no una conclusión.
4. **La IA (sugerencias, combinadas, BB Boost) y el modelo** rinden ≈ lo que dice el precio en todas las competiciones; el modelo no mejora al mercado en ninguna (Brier de modelo ≈ precio).

## 1. Filtro «Prueba v1» por competición (cuota 1,80–2,00 · ≥7/10 · colchón ≥10 % · una línea por mercado y partido)

| Competición | Líneas | Partidos | Se dio | Precio | ROI plano | IC95 |
|---|---|---|---|---|---|---|
| Champions League | 39 | 13 | 56,4 % | 52,4 % | +8,0 % | [−40, +53] |
| Europa League | 26 | 11 | 57,7 % | 53,5 % | +7,8 % | [−13, +32] |
| Conference League | 20 | 10 | 65,0 % | 53,1 % | +22,8 % | [−24, +76] |
| **Copas europeas (3)** | **85** | **34** | **58,8 %** | 52,9 % | **+11,4 %** | [−14, +37] |
| Top-5 ligas | 101 | 73 | 60,4 % | 53,6 % | +13,1 % | [−6, +32] |
| Otras primeras europeas | 58 | 37 | 55,2 % | 52,6 % | +5,1 % | [−22, +28] |
| Divisiones inferiores Europa | 23 | 19 | 52,2 % | 53,3 % | −2,0 % | [−44, +37] |
| Copas nacionales Europa | 16 | 11 | 68,8 % | 52,5 % | +30,6 % | [−48, +72] |
| **Sudamérica** | 62 | 35 | 67,7 % | 53,5 % | **+26,9 %** | **[+1, +50]** |
| Selecciones | 34 | 21 | 52,9 % | 52,4 % | +0,5 % | [−32, +33] |
| Norteamérica | 15 | 8 | 40,0 % | 53,9 % | −25,3 % | [−64, +7] |
| Asia/Oceanía/MO/África | 15 | 12 | 46,7 % | 53,4 % | −11,3 % | [−71, +42] |
| **TOTAL** | 411 | 252 | 58,2 % | 53,1 % | **+9,7 %** | [−1, +20] |

Lectura:
- **Champions es el eslabón más flojo de las tres copas** (+8 %, 56 % de acierto) y es donde más cayeron los «Menos» de remates/tiros al arco del favorito (Real Madrid–PSV, Sabah–Barça, Arsenal–Dortmund: el favorito remató más de lo previsto). Conference fue lo mejor (65 %), pero con 20 líneas.
- **Ligas nacionales de Europa (Top-5):** +13 %, parecido a las copas. Por liga: Bundesliga 75 % (n 16), LaLiga 68 % (n 22), Brasileirão 65 % (n 40), Premier 51,5 % (**−4,7 %**, n 33), Liga MX 40 %, MLS 45 %.
- **Sudamérica contra Europa:** +13,8 pts a favor de Sudamérica sobre Top-5, pero IC [−17,5; +43,6]; ≈ 20 % de los remuestreos lo contradicen. Con el filtro más suelto (solo 7/10, cuota 1,80–2,00) baja a +16 % con IC [−9, +40]; con la banda 1,40–2,50 y colchón ≥10 % queda en +0,5 %. **La ventaja vive en la banda 1,80–2,00** y no se generaliza.
- **Prueba de permutación** entre competiciones: p entre 0,56 y 0,94. Las diferencias entre grupos son compatibles con azar.
- **Filtro sin aplicar** (cuota 1,80–2,00 sin regularidad): −17 % plano en todas las competiciones (−12 % Conference, −19 % Champions). El filtro sí aporta; dónde se juega importa mucho menos.

### Por mercado en copas europeas (filtro v1, n pequeño)
Remates 61,5 % (equipo, n 26, +15 %), córners 71 % (n 7), tarjetas 75 % (n 4), faltas 60 % (n 5), goles 57 % (n 7), tiros al arco 50 % (n 20, −4 %), remates de jugador 40 % (n 5), saques de banda 33 % (n 3). Ninguno tiene n para concluir.

### Prueba hacia adelante (desde el congelamiento del 5-dic)
- 12-nov a 4-dic (donde se eligió el filtro): 361 líneas, 57,9 %, +9,4 %.
- 5-dic (día del congelamiento): 17 líneas, 52,9 %, −0,3 %.
- 6-dic en adelante: **33 líneas, 63,6 %, +18,1 %** (sin significancia; faltan ≥150 partidos nuevos). No hay todavía líneas de copas europeas en esa muestra.

## 2. Todas las líneas (no solo las del filtro): ¿el modelo acierta más en copas?

Calibración de la p del modelo contra el precio de Betano (Brier; menor = mejor; negativo = modelo mejor que el precio):

| Competición | Equipo: Brier modelo − precio | Jugador: Brier modelo − precio | Jugador: p modelo / se dio |
|---|---|---|---|
| Champions | −0,0013 (IC −0,0026/−0,0001) | −0,0022 | 23,0 % / 12,2 % |
| Europa League | −0,0002 | −0,0017 | 18,7 % / 12,2 % |
| Conference | −0,0002 | −0,0018 | 18,2 % / 11,8 % |
| Top-5 | −0,0003 | −0,0019 | 22,0 % / 14,0 % |
| Sudamérica | −0,0004 | −0,0021 | 22,7 % / 11,5 % |
| Selecciones | **+0,0019 (peor que el precio)** | −0,0018 | 22,5 % / 11,9 % |
| TODOS | −0,0002 | −0,0019 | 21,7 % / 12,6 % |

- En **equipo** el modelo es indistinguible del precio en todas las competiciones; en Champions el modelo queda marginalmente mejor (diferencia −0,0013, IC apenas fuera de cero) y en selecciones peor. En el resto es empate.
- En **jugador** el modelo está **inflado en todas partes** (dice ≈ 22 %, pasa ≈ 12,6 %): el «precio» también está inflado por el margen de la casa, pero el modelo no corrige. No es un problema de copas.

## 3. Lo que le enviamos al usuario (la IA: sugerencias, BB Boost, combinadas)

**Sugerencias sencillas (6.447 con partido ubicado; cruce corregido para excluir equipos Sub-19):**

| Competición | n | Se dio | Precio | p enviada | ROI plano |
|---|---|---|---|---|---|
| Champions | 283 | 74,6 % | 74,8 % | 70,7 % | +0,3 % |
| Europa League | 311 | 75,2 % | 75,9 % | 72,2 % | −1,1 % |
| Conference | 190 | 75,3 % | 73,9 % | 70,8 % | +1,6 % |
| **Copas europeas** | **784** | **75,0 %** | 75,0 % | 71,3 % | **+0,1 %** |
| Top-5 | 2.269 | 72,9 % | 76,2 % | 72,6 % | −4,3 % |
| Otras primeras europeas | 1.048 | 71,9 % | 75,0 % | 72,0 % | −4,4 % |
| Sudamérica | 820 | 73,8 % | 75,9 % | 72,5 % | −2,4 % |
| Selecciones | 370 | 71,4 % | 74,8 % | 71,6 % | −3,8 % |
| TODAS | 6.447 | 73,3 % | 75,6 % | 72,2 % | −3,0 % |

- Las sugerencias aciertan **justo lo que paga el precio** en copas (75,0 % contra 75,0 %) y 2–3 puntos menos que el precio en ligas nacionales. Es la única familia donde la IA «no pierde» frente a la casa, pero con +0,1 % no hay ventaja.
- Por banda de cuota: <1,50 las copas rinden +0,8 % (Conference +5 %), 1,50–1,79 Champions +8,3 % (n 73, 68,5 %), Europa/Conference −9 %/−6 %. Todo con n de 60–250.
- **Nota de método:** el cruce de nombres entre sugerencias y partidos tiene 19 de 655 partidos únicos sin ubicar (3 %) y ~11 discrepancias entre dos métodos, casi todas por equipos Sub-19 con el mismo nombre del primer equipo; se corrigió excluyéndolos.

**BB Boost principal por partido (precio real, 64 partidos, ROI con boost +25 %):**

| Grupo | Partidos | Ganó | Acierto | Precio dice | ROI sin boost | ROI con boost |
|---|---|---|---|---|---|---|
| Copas europeas (4) | 4 | 2 | 50,0 % | 18,3 % | +170 % | +225 % |
| Europa clubes, nacional | 35 | 7 | 20,0 % | 17,5 % | +5,7 % | +27,1 % |
| Sudamérica | 21 | 5 | 23,8 % | 18,4 % | +29,0 % | +55,4 % |
| Norteamérica | 4 | 1 | 25,0 % | 19,5 % | +40 % | +68,8 % |
| TODOS | 64 | 15 | 23,4 % | 18,0 % | +25,8 % | +51,4 % |

- En copas: Arsenal–Dortmund falló (2 de 4 patas), **PSG–Roma cumplió (5,7)**, **Crystal Palace–Real Sociedad cumplió (5,1)** y Olympiacos–Milan falló (1 de 3). Dos aciertos en cuatro es llamativo, pero con 4 partidos no significa nada (un solo partido más cambia 25 puntos).
- **Sudamérica es donde más BB hay (21) y donde mejor rinde con volumen** (5 de 21 contra ≈ 18 % esperado). El BB en ligas nacionales de Europa: 7 de 35 (20 %), apenas sobre el precio; sin boost sería ≈ 0 %. **El boost de +25 % sigue siendo lo que pone la ganancia, no el análisis.**
- BB enviados (todas las variantes, 255): Sudamérica +9,9 % (88; 20,5 % contra 19,3 %), Top-5 −26,6 % (107; 15,9 % contra 22,3 %), Otras europeas −45,5 % (27), Norteamérica −26,7 % (15). **El BB enviado rinde mejor en Sudamérica que en Europa** (IC no calculado: la diferencia depende de pocos combos grandes).
- Combinadas del mismo partido enviadas (201): Top-5 +3,0 % (47), Sudamérica +5,3 % (29), Otras europeas −23,7 % (23), **Selecciones −42,9 % (46; 28 % contra 48 % del precio)**. No hay copas europeas en esta lista.

**Boletos del propio usuario (287 boletos, 164 con todos los partidos ubicados, neto +$310.110, ROI +5,9 %):**

| Tipo | Boletos | Ganados | Apostado | Neto | ROI |
|---|---|---|---|---|---|
| Solo copas europeas | 12 | 3 | $315.000 | +$98.546 | +31,3 % |
| Solo Europa clubes (nacional) | 43 | 8 | $999.019 | +$364.113 | +36,4 % |
| Solo Sudamérica | 41 | 9 | $822.513 | +$161.075 | +19,6 % |
| Solo selecciones | 26 | 0 | $362.536 | −$356.000 | −98,2 % |
| Mezclas / otras | 41 | 5 | $680.592 | −$298.865 | −43,9 % |
| Sin ubicar todos los partidos | 123 | 31 | $2.046.091 | +$359.941 | +17,6 % |

- **El usuario ganó con copas europeas (+31 %), pero con 3 de 12 boletos** y casi todo viene de un par de cuotas altas: combinada de 3 a 4,27 (Real Madrid–PSV, City–Napoli, Leipzig–Lens, +$73.546) y el BB de Kairat–Mjallby a 3,00 (misión, +$60.000). Son 12 boletos con 4–5 acertados: suerte y habilidad no se separan.
- **Selecciones: 0 de 26** (−$356.000). Es la señal más fuerte de todo el análisis, en negativo: el modelo es peor que el precio en selecciones (Brier +0,0019), el filtro rinde +0,5 % y las combinadas de un partido pierden −43 %. **No hay evidencia para jugar selecciones.**

## 4. Guion (lectura del partido antes de que se juegue)
Predicciones cumplidas y «quién domina» (guiones calificados desde el 26-nov):

| Grupo | Partidos | Predicciones cumplidas | «Domina» acertado |
|---|---|---|---|
| Top-5 | 91 | 73,1 % (201) | 54,9 % |
| Otras primeras europeas | 58 | 71,7 % (113) | 43,9 % |
| **Sudamérica** | 42 | **59,5 %** (84) | **31,7 %** (13/41) |
| Copas nacionales Europa | 21 | 65,0 % (60) | 55,6 % |
| Europa League | 7 | 80,0 % (20) | 100 % (7/7) |
| Conference League | 5 | 92,3 % (13) | 40,0 % |
| Champions | — | **sin guion calificado** (las jornadas de Champions 24 y 25-nov no lo traen) | — |

- La IA **lee mejor los partidos europeos que los sudamericanos** (73 % contra 59,5 % de predicciones; quién domina 55 % contra 32 %: en Sudamérica el favorito que «dominaba» en el guion lo hizo menos de una vez de cada tres). Las copas europeas tienen solo 12 partidos con guion: demasiado poco.
- Ojo: cuotas del guion bajas (la mayoría «polvo de leche») inflan el acierto; lo que paga ≥ 1,40 acierta lo que dice el precio.

## 5. Conclusiones honestas

**¿Le va mejor en Champions/Europa/Conference que en ligas nacionales?** No de forma demostrable. En filtro: copas +11,4 % vs Top-5 +13,1 % (diferencia −1,7 pts, IC amplísimo). En sugerencias: copas +0,1 % vs Top-5 −4,3 %. En BB: 2 de 4 en copas contra 7 de 35 en Europa nacional. Todo es compatible con «igual». Hay cuatro jornadas de copas contra ≈ 25 días de ligas.

**¿Mejor en Europa que en Sudamérica?**
- **Filtro:** Sudamérica mejor (+26,9 % contra +10,4 % para Europa clubes en torneos nacionales; Brasileirão +21 %). Es la única competición con IC95 positivo, pero con 35 partidos y un filtro elegido mirando esos mismos datos (≈1.400 combos probados): puede ser selección de ganadores.
- **BB y combinadas enviadas:** Sudamérica mejor (+9,9 % contra −26,6 % en Top-5 en BB enviados).
- **Guion (lectura del partido):** Europa mejor (73 % contra 59,5 %).
- **Sugerencias sencillas:** igual (−2,4 % contra −4,3 %).
- **Modelo:** igual en ambas (≈ precio).
- Resumen: **el filtro y el BB tienen su mejor rendimiento en Sudamérica; la lectura del partido, en Europa.** Pensar que esto es una propiedad de la liga y no de la muestra sería apresurado.

**Qué parece sólido**
1. El filtro tiene ventaja sobre las líneas sin filtrar en TODAS las competiciones (≈ +26 pts de ROI).
2. Selecciones: no jugar (0 de 26 boletos; modelo peor que el precio; −43 % en combinadas).
3. El boost de +25 % del BB Boost es la ventaja estructural; el análisis aporta poco por encima del precio.
4. El modelo ≈ precio en todas las competiciones; en jugador sobrestima ≈ 9 puntos (22 % contra 12,6 %).

**Qué NO está demostrado**
- Que las copas europeas sean un mejor o peor terreno que las ligas.
- Que Sudamérica sea mejor (IC lo apoya solo en la versión estricta del filtro).
- Cualquier cifra de BB por competición con < 10 partidos.

**Qué hacer**
1. Mantener v1 congelado y acumular ≥ 150 partidos nuevos del filtro antes de decidir.
2. Para copas europeas: recoger las próximas jornadas de Champions (hay 9 partidos el 8-dic) y reportar de nuevo cuando haya ≥ 8–10 jornadas (≈ 70 partidos).
3. Vigilar Sudamérica como hipótesis: separar en el dashboard la línea «Sudamérica» de la prueba hacia adelante.
4. Calificar el guion también en Champions (hoy no hay).

## Límites
- Cruce de nombres boleto/sugerencia → partido: ≈ 97 % ubicado en sugerencias; en boletos solo 164 de 287 tienen todos sus partidos ubicados (los otros 123 van en «sin ubicar»).
- Una sola lectura de cuotas por jornada; la cuota de cierre no se usó.
- Líneas de jugador 22–25-nov pudieron estar contaminadas (ver `CLAUDE.md`).
- El filtro v1 se eligió con datos del 12-nov al 4-dic: lo anterior a 5-dic está dentro de la muestra de ajuste.
- Escalera 1+/2+/3+ de un mismo jugador cuenta como una línea (`uno`); los boletos y las combinadas comparten partidos (correlación).
- No hubo lectura nueva de Betano/Flashscore para este análisis: todo sale del repo.
