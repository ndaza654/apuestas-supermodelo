# Tarjetas · Cruz Azul – Deportivo Toluca FC (Liga MX, semifinal de VUELTA) · 5-dic-2026, 22:00 Bogotá

Cuotas: `bb/catalogo_cruz_2110.json` (Betano, leído 21:10 Bogotá). Series: `fichas/ficha_cruz-azul-deportivo-toluca-fc.json` → `tarjetas.series` (Sofascore, amarillas). Modelo: `informes/cruz-azul-deportivo-toluca-fc_resultado.json` → `medias`. Contexto: `bb/contexto_cruz_toluca_2135.md`.
Sin once oficial y **sin árbitro** (Sofascore no lo había anunciado; no existe `arbitros/` de este partido). Ficha leída antes: `estrategias/tarjetas_faltas.md` (regla del 25-nov).

## Enfoque de mercados (tarjetas)
Hay muchas líneas de tarjetas en Betano. El total ya se movió hacia arriba desde la lectura de la ficha (Más 4.5: 1,67 → **1,47**; la línea equilibrada es 5.5 con 1,87/1,87). El mercado espera ≈5,5 puntos; el modelo da 5,39 y la ficha 5,93. Ninguna línea de tarjetas cumple 7 de 10 en ambos equipos con cuota ≥ 1,50.

## Límites (siempre)
- Betano cuenta puntos (amarilla 1, roja 2). La fuente solo trae amarillas: **las series quedan por debajo** si hubo rojas. Betano ofrece roja Sí Cruz 5,60, Toluca 4,15 y «alguna roja» Más 0.5 a 2,95 (≈ 1 de cada 3 con margen): las rojas ayudan a los Más y perjudican a los Menos, sin dato para medirlo. Ajustado en Más 4.5 / Menos 5.5 / Menos 6.5.
- **Árbitro: sin dato.** No se inventa su promedio. La ficha dice que sin árbitro no se sugiere tarjetas; aquí se listan todas las líneas (instrucción de no excluir) con confianza baja.
- Toluca tiene n = 8 (no 10) en tarjetas: «6 de 8» no cumple (se pide ≥ 7 con n ≥ 7; 7 de 8 sí).
- Series sin emparejar por partido: la dependencia entre equipos no está modelada. «Más tarjetas que», hándicap y «ambos» se estiman con las medias del modelo y una simulación binomial negativa independiente; son aproximaciones, no el modelo oficial. La p del total es de esa simulación (modelo oficial en 4.5: Más 0,589).
- Líneas 1T: la ficha no tiene estadística por tiempo. Lo de 1T se saca de `forma[].stats_1t.y` de Sofascore (amarillas del 1T de los partidos de cada equipo): informativo, no cuenta para «cumple».
- Criterios de tipsters sin resultados verificados. EV = p·cuota − 1: se informa, no decide.

## Lectura de tarjetas (puntos de la ficha)
1. **Árbitro:** sin dato (no anunciado; sin historial en ValueStats leído). Sin dato: no se puede corregir una señal de Menos con su promedio. Confianza baja.
2. **Qué se juegan:** semifinal de vuelta, importancia alta, decisivo, Toluca +1 del global (2-1 en la ida). Cruz Azul debe ir; Toluca se cierra. A favor de Más.
3. **Estilo:** Toluca hizo 24 faltas y 5 amarillas en la ida (Cruz 11 y 3): a favor de Toluca Más y del total Más. Cruz es favorito (≈ 65 % modelo; cuota 1,57) y el favorito comete menos faltas: a favor de Cruz Menos. Pero Toluca bajó a 4,7 tarjetas en los últimos 3 (contra 6,2 de promedio): en contra. Cuidado: «faltas Más» de quien domina la pelota ya falló (Milan).
4. **Marcador:** goles esperados 3,2–3,5 (guion «abierto»): en contra de más tarjetas si Cruz marca pronto y hay goleada. Con 1-0 de Cruz y global parejo, partido cerrado y tardío: a favor. Sin dato de cuál sale; neutro.
5. **Faltas esperadas:** 24,5 (ficha) / 24,3 (modelo), entre el umbral 21 y 26: sin señal.
6. **Directos (n 6):** totales 8, 5, 3, 2, 6, 5 (media 4,8 amarillas; Más 4.5 en 4 de 6, Más 5.5 en 2 de 6, Menos 6.5 en 5 de 6). La ida: 8 puntos (Toluca 5, Cruz 3). A favor del Más 4.5, en contra del Más 5.5 y 6.5; media de directos por debajo del esperado 5,9.
7. **Regularidad / «ambos» / «más tarjetas»:** ver tablas. Total Más 4.5: Cruz-partidos 7 de 10, Toluca-partidos 6 de 8: **no cumple** por poco. Ambos reciben ≥ 1: 10 de 10 y 8 de 8 (cumple, cuota 1,11). Ambos ≥ 2: Cruz 6 de 10, Toluca 7 de 8 (no cumple). Equipo con más: no hay serie pareada; medias propias Cruz 2,4 (modelo 2,4) y Toluca 3,25 (modelo 2,98): ligera ventaja a Toluca, la ida también.
8. **Nivel europeo (× 1,04):** no aplica (Liga MX): sin dato.

## Tabla de líneas (cuota 21:10)
Esperado total: ficha 5,93 · modelo 5,39. Colchón con ambos (ficha / modelo). L = partidos de Cruz Azul, V = partidos de Toluca (cualquier sede, el total de cada partido), D = directos n 6. p = simulación NB del modelo (aprox.).

### Total del partido
| Lado | Línea | Cuota | Colchón | L | V | D | p | EV | Cumple |
|---|---|---|---|---|---|---|---|---|---|
| Más | 3.5 | 1,23 | +2,4 / +1,9 | 8 de 10 | 6 de 8 | 4 de 6 | 0,76 | −0,06 | no |
| Más | 4.5 | 1,47 | +1,4 / +0,9 | 7 de 10 | 6 de 8 | 4 de 6 | 0,59–0,61 | −0,11 | no |
| Más | 5.5 | 1,87 | +0,4 / −0,1 | 4 de 10 | 5 de 8 | 2 de 6 | 0,44 | −0,17 | no |
| Más | 6.5 | 2,50 | −0,6 / −1,1 | 4 de 10 | 4 de 8 | 1 de 6 | 0,30 | −0,25 | no |
| Más | 7.5 | 3,50 | −1,6 / −2,1 | 3 de 10 | 3 de 8 | 1 de 6 | 0,19 | −0,34 | no |
| Menos | 3.5 | 3,95 | −2,4 / −1,9 | 2 de 10 | 2 de 8 | 2 de 6 | 0,24 | −0,07 | no |
| Menos | 4.5 | 2,57 | −1,4 / −0,9 | 3 de 10 | 2 de 8 | 2 de 6 | 0,39 | +0,01 | no |
| Menos | 5.5 | 1,87 | −0,4 / +0,1 | 6 de 10 | 3 de 8 | 4 de 6 | 0,56 | +0,04 | no |
| Menos | 6.5 | 1,50 | +0,6 / +1,1 | 6 de 10 | 4 de 8 | 5 de 6 | 0,70 | +0,05 | no |
| Menos | 7.5 | 1,28 | +1,6 / +2,1 | 7 de 10 | 5 de 8 | 5 de 6 | 0,81 | +0,04 | no |

### Primer tiempo (sin estadística por tiempo en la ficha; serie informativa de `forma`)
Total 1T esperado del modelo 1,83 (Betano 1,79); ida: 3 amarillas en el 1T (2 Cruz, 1 Toluca). Series 1T de los partidos: Cruz 10, Toluca 8, directos 6.
| Lado | Línea | Cuota | Colchón (modelo) | L | V | D | p | EV | Cumple |
|---|---|---|---|---|---|---|---|---|---|
| Más | 1.5 | 1,62 | +0,3 | 8 de 10 | 4 de 8 | 3 de 6 | 0,53 | −0,14 | no |
| Menos | 1.5 | 2,22 | −0,3 | 2 de 10 | 4 de 8 | 3 de 6 | 0,47 | +0,04 | no |
| Más | 2.5 | 2,57 | −0,7 | 5 de 10 | 2 de 8 | 1 de 6 | 0,28 | −0,28 | no |
| Menos | 2.5 | 1,47 | +0,7 | 5 de 10 | 6 de 8 | 5 de 6 | 0,72 | +0,06 | no |
Por equipo 1T (Cruz Más 0.5 @1,60; Toluca Más 0.5 @1,38; Toluca Más 1.5 @2,65; Cruz Más 1.5 @3,70): sin series por equipo y tiempo en la ficha; no analizadas.

### Por equipo (esperado Cruz 2,7 / modelo 2,4; Toluca 3,23 / modelo 2,98)
L = equipo propio; V = lo que concede el rival (misma regla de la ficha).
| Equipo | Lado | Línea | Cuota | L | V | p | EV | Cumple |
|---|---|---|---|---|---|---|---|---|
| Cruz | Más | 1.5 | 1,37 | 6 de 10 | 5 de 8 | 0,67 | −0,08 | no |
| Cruz | Menos | 1.5 | 2,95 | 4 de 10 | 3 de 8 | 0,33 | −0,03 | no |
| Cruz | Más | 2.5 | 2,07 | 5 de 10 | 5 de 8 | 0,42 | −0,12 | no |
| Cruz | Menos | 2.5 | 1,70 | 5 de 10 | 3 de 8 | 0,58 | −0,02 | no |
| Cruz | Más | 3.5 | 3,60 | 3 de 10 | 2 de 8 | 0,23 | −0,17 | no |
| Cruz | Menos | 3.5 | 1,26 | 7 de 10 | 6 de 8 | 0,77 | −0,03 | no |
| Toluca | Más | 2.5 | 1,50 | 7 de 10 (Cruz concede) | 5 de 8 (Toluca propias) | 0,56 | −0,16 | no |
| Toluca | Menos | 2.5 | 2,50 | 3 de 10 | 3 de 8 | 0,44 | +0,10 | no |
| Toluca | Más | 3.5 | 2,20 | 5 de 10 | 4 de 8 | 0,35 | −0,23 | no |
| Toluca | Menos | 3.5 | 1,62 | 5 de 10 | 4 de 8 | 0,65 | +0,05 | no |
| Toluca | Más | 4.5 | 3,55 | 3 de 10 | 2 de 8 | 0,19 | −0,32 | no |
| Toluca | Menos | 4.5 | 1,27 | 7 de 10 | 6 de 8 | 0,81 | +0,03 | no |

### Ambos, más que, hándicap
| Mercado | Cuota | Dato | p | EV | Cumple |
|---|---|---|---|---|---|
| Ambos reciben tarjeta Sí | 1,11 | Cruz 10 de 10, Toluca 8 de 8; ida ✓ | ≈ 0,84 (indep.); empírico ≈ 0,9+ | ≈ −0,07 a 0,00 | sí (cuota < 1,50) |
| Ambos reciben tarjeta No | 6,00 | — | ≈ 0,16 | ≈ −0,04 | no |
| Ambos reciben ≥ 2 Sí | 1,55 | Cruz 6 de 10, Toluca 7 de 8; ida 3 y 5 ✓ | 0,52 | −0,19 | no |
| Ambos reciben ≥ 2 No | 2,35 | — | 0,48 | +0,13 | no |
| Equipo con más: Toluca | 1,67 | medias 3,25 vs 2,4; ida 5-3 | 0,51 | −0,15 | no pareable |
| Equipo con más: Cruz | 3,60 | — | 0,33 | +0,18 (empate cuenta como ninguno) | no pareable |
| Empate | 4,80 | — | 0,16 | −0,21 | — |
| Hándicap Cruz +0,5 | 2,10 | gana con igual o más que Toluca | 0,49 | +0,03 | no pareable |
| Hándicap Toluca −0,5 | 1,67 | exige estrictamente más | 0,51 | −0,15 | no pareable |
| Hándicap Cruz +1,5 | 1,50 | — | 0,66 | −0,02 | no pareable |
| Hándicap Toluca −1,5 | 2,47 | — | 0,34 | −0,15 | no pareable |
La p de «más tarjetas» y «ambos» supone equipos independientes; en la ida, Toluca recibió 2 más. EV positivos aquí son ruido del supuesto.
Rojas (sin serie): Cruz Sí 5,60 / No 1,12; Toluca Sí 4,15 / No 1,21; total rojas Más 0.5 @2,95, Menos 0.5 @1,36: sin dato histórico; no analizadas.
Tarjetas de jugadores («Recibir una tarjeta»): las analiza el agente `jugadores` (sin once).

## Las 5 mejores líneas (cuota actual, para BB: cada pata ≥ 1,50)
Orden por respaldo (regularidad + contexto + p). Ninguna cumple el 7 de 10 en ambos: la pata de tarjetas es la parte floja del partido.
1. **Total Más 4.5 @1,47:** L 7/10, V 6/8, D 4/6, colchón +1,4. La mejor de las líneas, pero **1,47 < 1,50: no sirve como pata BB**. Si bajara/subiera a ≥ 1,50 sería la candidata.
2. **Toluca Más 2.5 @1,50 (justo en el límite):** Cruz concede ≥ 3 en 7 de 10 (cumple ahí), Toluca propias 5/8; ida: Toluca 5. Contexto: Toluca con ventaja se cierra y corta juego; p ≈ 0,56, EV −0,16; no cumple.
3. **Ambos reciben ≥ 2 @1,55:** Toluca 7/8, Cruz 6/10; ida 3 y 5. p ≈ 0,52. No cumple por Cruz (el local, favorito, comete pocas faltas).
4. **Total Menos 6.5 @1,50 (límite):** p ≈ 0,70, D 5/6, L 6/10, V 4/8, EV +0,05; es la de mayor probabilidad con cuota ≥ 1,50, pero ninguno de los dos equipos llega a 7 y choca con el contexto de «liguilla con tarjetas». Rojas la perjudican.
5. **Total Más 5.5 @1,87 (alternativa de precio):** necesita 6 puntos (la ida dio 8); p ≈ 0,44, L 4/10, V 5/8, D 2/6, colchón +0,4/−0,1. Solo lotería.
Otras ≥ 1,50 con p ≥ 0,55: Cruz Menos 2.5 @1,70 (p 0,58, 5/10 y 3/8; favorito, pocas faltas), Toluca Menos 3.5 @1,62 (p 0,65, 5/10 y 4/8; choca con el Más total), 1T Menos 2.5 @1,47 (<1,50).

## Lectura corta
- Total Más 4.5 es la línea mejor respaldada (7/10, 6/8, contexto de liguilla, ida 8 puntos) pero paga 1,47: no entra en un BB. Con ≥ 1,50 solo hay patas de 5–6 de 10; ninguna cumple el 7 de 10 en ambos.
- Sin árbitro y sin once, confianza baja; las rojas sin medir empujan hacia el Más.
- Predicción para el `guion`: «Tarjetas totales (puntos de Betano) ≥ 5 y Toluca recibe ≥ tarjetas que Cruz Azul»; comprobable con el acta (Betano cuenta puntos).
