# Lectura de córners · Independiente Santa Fe – Independiente Medellín (Primera A, cuadrangular, El Campín, 19:30 Bogotá)
Escrito 9-dic 17:40 Bogotá. Fuentes: `estrategias/corners.md`; ficha 10+10+6 directos (`fichas/ficha_...json|md`, Sofascore con Flashscore de respaldo); `sofascore/<clave>.json` (series con `stats_1t`); `notas/`, `contexto/`, `arbitros/`; `onces_probables_col_1735.md` (Sofascore, `confirmed=false`, leído ~17:33; sin once oficial); catálogo Betano `bb/catalogo_col_1730.json` (campo `leida` = 22:20Z = 17:20 Bogotá; una sola lectura). Origen de cada punto: **U** usuario · **T** tipster sin verificar · **L** lección · **M** medición.

## Límites (léelos primero)
- **Precio real de Betano (`mc-leg`) NO leído** (sin navegador): todos los precios BB de abajo son producto de cuotas; Betano lo baja cuando las patas se parecen (todas son córners y están muy correlacionadas).
- **1T/2T:** la ficha dice «sin estadística por tiempo», pero `sofascore/<clave>.json` sí trae `stats_1t` (córners al descanso) en 9 de 10 partidos de Santa Fe (falta la Copa Colombia del 1-nov), 10 de 10 de Medellín y 4 de 6 directos (faltan los 2 de Copa Colombia 2025). **2T = total − 1T** calculado por mí. Es informativo, **no está en la ficha ni en `lineas.csv`**; muestra de 9–10 y de 4 directos.
- El hándicap y «equipo con más córners» tampoco están en la ficha: sus «X de n» los calculé de las mismas series (margen de córners). Mismos límites de muestra. Cada serie es contra rivales distintos.
- Once solo probable. Posesión y centros sí están en la ficha (tabla «Estilo de juego»). No hay datos de córners por árbitro (ValueStats solo trae tarjetas, faltas y penales) ni de quién cobra los córners. Clima: no se recolecta (decisión del usuario).
- Cuotas del catálogo = ficha en córners salvo 2T Más 5.5 (2,32; ficha 2,35), 2T Menos 5.5 (1,57; ficha 1,55) y Menos 11.5 (1,31; ficha 1,30). Los p del modelo vienen de `registro/lineas.csv` (cuotas de las 02:18Z): p·cuota−1 solo informa.
- Ninguna línea ≥ 1,50 cumple 7 de 10 en ambos equipos. Solo cumple Más 7.5 total (1,28, bajo el piso de 1,50 del BB).

## Lectura de córners (los 11 puntos de la ficha)
| # | Dato leído | Signo | Origen |
|---|---|---|---|
| 1 Quién tiene la pelota | Posesión 44,6 % (Santa Fe) y 44,7 % (Medellín): ninguno domina. 1X2: Santa Fe 1,98 · X 3,70 · Medellín 3,70; modelo 48/27/25. Remates esperados 13,7 vs 12,0, xG ≈ 1,25 vs 0,95 (ventaja pequeña local). | Sin dominador claro: **en contra** de «córners del dominador»; leve a favor de Santa Fe por ser local | T + L 4-nov |
| 2 Estilo / centros | Centros: Santa Fe 15,4 (concede 15,5), Medellín 14,0 (concede 18,4) → esperado ≈ 16,9 y 14,8. Ambos lejos de los > 20 del filtro del video. Toques en el área: Santa Fe 14,3 (concede 15,3); Medellín 18,3 (concede 20,9). Pases largos 47–56. | **En contra** del filtro de centros; Medellín crea más en el área que Santa Fe | T (@ingenieroanalista10) |
| 3 Rival concede | Santa Fe concede 4,6 córners (bajo); Medellín concede 5,9 (alto). Esperado propio: Santa Fe 5,50 · Medellín 5,05 · total 10,55. Ajuste por rival (`ficha_ajustada.py`): no corrido. | A favor de Santa Fe (rival concede mucho); Medellín enfrenta un rival que concede poco | T |
| 4 Marcador y gol temprano | Guion en notas: ritmo «cerrado», goles_menos 3.5. Pero el catálogo de hoy 17:20 pagó Más 2,5 a 1,70 (ficha de la mañana: 1,83) y Ambos Sí a 1,60 (mañana 1,70): el mercado se movió hacia más goles. Gol temprano de Santa Fe (favorito) baja ritmo; si Medellín queda atrás empuja. | Mixto / **sin efecto neto** | T |
| 5 Partido desigual | No es desigual (Santa Fe 1,98 vs Medellín 3,70; empate 3,70). Se suman esperados: 10,55. Total Más tiene sentido, no depende de un dominador. | **A favor** del total; en contra de «córners de un solo equipo» | L 4-nov |
| 6 Alineación | Ver «Efecto del once». | ver abajo | T |
| 7 Qué se juega | Cuadrangular, fecha 6: Santa Fe 7.º (29 pts), Medellín 11.º (26). Importancia «alta», no decisivo, sin derbi. `necesita_ganar` y `le_sirve_empate` salen de la regla de posición, **no leídos de prensa**. Sin rotación. Forma últimos 5: Santa Fe 2G 2E 1P, Medellín 3G 0E 2P. | Sin dato fuerte | U + T |
| 8 Clima y cancha | No se recolecta. | Sin dato | T |
| 9 Liga y nivel | Primera A vs Primera A: los promedios de ambos son de la misma liga; no hay viaje de nivel. Dato de córners por liga: no está en el repo. | Sin efecto | L 8-nov |
| 10 Regularidad y directos | Total: Más 8,5 = Santa Fe 6/10, Medellín 9/10 (no cumple por 1); Más 9,5 = 5/10 y 7/10. Directos (n 6, totales 10, 12, 12, 2, 6, 20; media 10,3): Más 8,5 en 4 de 6, Más 9,5 en 4 de 6. En directos **Medellín sacó más córners 5 de 6** (Santa Fe 0 de 6; media 3,7 vs 6,7). | Total: a favor moderado. Santa Fe «equipo con más»: **en contra** | U |
| 11 Línea y cuota | Esperado 10,55 vs principal 9,5: colchón +1,05 (informativo). Poisson sobre 10,55 (referencia mía, no del repo): ≥9 → 73 %, ≥10 → 61 %, ≥11 → 49 %. Muestra real 20 equipo-partidos: ≥9 en 15, ≥10 en 12, ≥11 en 9. Modelo del repo: Más 8,5 p 0,625; Más 9,5 p 0,496. | informar | — |
Árbitro (Carlos Ortega): ValueStats trae amarillas (5,35 pp), rojas (0,55 pp), 12 penales en 20 partidos y faltas por partido de liga ≈ 22; **sin dato de córners por árbitro**; ficha espera 22,05 faltas (partido cortado = leve contra del ritmo, sin cuantificar).

## Efecto del once probable (sin once oficial; sale ≈ 18:30)
- **Medellín sin Fabra (lateral titular), Escorcia ni Hayen Palacios; 4-4-2 con J. Mena de lateral.** Sin Fabra y sin Escorcia hay menos recorrido y centros por la izquierda y menos recambio. El repo **no dice quién cobra los córners ni cuántos centros daba Fabra**: efecto sobre «Medellín Más 4,5» y sobre hándicap Medellín +1,5 = **en contra, pequeño y sin cuantificar**. Su ventaja reciente viene de toques en el área (18,3) más que de centros (14,0), lo que amortigua el efecto.
- **Santa Fe 4-4-2 con doble punta (Bustos/Fagúndez), laterales largos y 4 mediocampistas** (solo falta M. Puerta, rol no leído): dos puntas fijan centrales y favorecen balones largos y centros desde L. Palacios/H. Palacios; es **a favor** del total y de Santa Fe Más 5,5, pero Santa Fe sacó 5,75 de local (n 4) y solo 3 de 10 veces ≥ 6.
- Dos 4-4-2 espejo: duelos y balón dividido, bloques medios; refuerza posesión pareja (~45/45) y un partido cortado. Total: **sin efecto neto, ligera contra para handicaps y equipo-con-más.**
- Sede (muestras chicas): Santa Fe de local 5,75 a favor / 4,50 en contra (n 4); Medellín de visitante 5,5 / 5,83 (n 6). Con sede: Santa Fe 5,79 + Medellín 5,0 = 10,8 (vs 10,55).

## Todas las líneas de córners de Betano (catálogo 17:20), con «X de n»
Local = serie de Santa Fe; Visitante = serie de Medellín; D = directos. En líneas de equipo, L = lo que Santa Fe concede, V = lo que Medellín saca (y al revés). Esperado: total 10,55; Santa Fe 5,50; Medellín 5,05. `*` = calculado de `stats_1t`/márgenes (no en ficha).

| Línea | Lado @cuota | Esperado | Colchón | L | V | D | Cumple 7 en ambos | p modelo / p·cuota−1 |
|---|---|---|---|---|---|---|---|---|
| Total 7,5 | Más @1,28 | 10,55 | +3,05 | 7/10 | 10/10 | 4/6 | **sí** (cuota < 1,50) | 0,745 / −4,6 % |
| | Menos @3,45 | | −3,05 | 3 | 0 | 2/6 | no | 0,255 / −12,2 % |
| Total 8,5 | Más @1,52 | | +2,05 | 6/10 | 9/10 | 4/6 | no (L 6) | 0,625 / −5,1 % |
| | Menos @2,45 | | −2,05 | 4 | 1 | 2/6 | no | 0,375 / −8,0 % |
| Total 9,5 | Más @1,87 | | +1,05 | 5 | 7 | 4/6 | no | 0,496 / −7,2 % |
| | Menos @1,87 | | −1,05 | 5 | 3 | 2/6 | no | 0,504 / −5,8 % |
| Total 10,5 | Más @2,42 | | +0,05 | 4 | 5 | 3/6 | no | 0,373 / −9,7 % |
| | Menos @1,52 | | −0,05 | 6 | 5 | 3/6 | no | 0,627 / −4,7 % |
| Total 11,5 | Más @3,30 | | −0,95 | 3 | 4 | 3/6 | no | 0,267 / −11,8 % |
| | Menos @1,31 | | +0,95 | 7 | 6 | 3/6 | no | 0,733 / −4,0 % (ficha 1,30) |
| Santa Fe 5,5 | Más @2,02 | 5,50 | 0,0 | 3 | 6 | 1/6 | no | 0,416 / −15,9 % |
| Medellín 4,5 | Más @2,20 | 5,05 | +0,55 | 5 | 5 | 4/6 | no | 0,460 / +1,3 % |
| 1T total 3,5 * | Más @1,39 | 4,99* | +1,49 | 7/9 | 9/10 | 3/4 | no (n 9) | 0,659 / −8,4 % |
| | Menos @2,82 | | −1,49 | 2/9 | 1/10 | 1/4 | no | 0,341 / −3,9 % |
| 1T total 4,5 * | Más @1,87 | | +0,49 | 4/9 | 8/10 | 1/4 | no | 0,468 / −12,0 % |
| | Menos @1,87 | | −0,49 | 5/9 | 2/10 | 3/4 | no | 0,532 / −0,5 % |
| 1T total 5,5 * | Más @2,77 | | −0,51 | 3/9 | 5/10 | 1/4 | no | 0,299 / −17,3 % |
| | Menos @1,42 | | +0,51 | 6/9 | 5/10 | 3/4 | no | 0,701 / −0,4 % |
| 1T Santa Fe 2,5 * | Más @1,88 | 2,21* | −0,29 | 3/9 | 6/10 | 1/4 | no | sin dato |
| | Menos @1,85 | | +0,29 | 6/9 | 4/10 | 3/4 | no | sin dato |
| 1T Medellín 1,5 * | Más @1,60 | 2,78* | +1,28 | 6/9 | 9/10 | 3/4 | no (L 6/9) | sin dato |
| | Menos @2,25 | | −1,28 | 3/9 | 1/10 | 1/4 | no | sin dato |
| 2T total 3,5 * | Más @1,30 | 5,27* | +1,77 | 6/9 | 9/10 | 3/4 | no | 0,751 / −2,4 % |
| | Menos @3,30 | | −1,77 | 3/9 | 1/10 | 1/4 | no | 0,249 / −17,8 % |
| 2T total 4,5 * | Más @1,67 | | +0,77 | 4/9 | 8/10 | 3/4 | no | 0,585 / −2,3 % |
| | Menos @2,12 | | −0,77 | 5/9 | 2/10 | 1/4 | no | 0,415 / −12,0 % |
| 2T total 5,5 * | Más @2,32 | | −0,23 | 3/9 | 6/10 | 2/4 | no | 0,413 / −4,2 % |
| | Menos @1,57 | | +0,23 | 6/9 | 4/10 | 2/4 | no | 0,587 / −7,8 % |
| Hándicap córners −1,5 / +1,5 * | Santa Fe −1,5 @1,88 | margen esp. Santa Fe +0,45 | −1,05 | 3/10 | 5/10 | **0/6** | no | sin dato |
| | **Medellín +1,5 @1,70** | | +1,05 | 7/10 | 5/10 | **6/6** | no (V 5) | sin dato |
| Equipo con más córners * | Santa Fe @1,57 | | | 6/10 | 5/10 | 0/6 | no | sin dato |
| | Empate @6,40 | | | 1/10 | 1/10 | 1/6 | no | sin dato |
| | Medellín @2,82 | | | 3/10 | 4/10 | 5/6 | no | sin dato |
| 1T equipo con más * | Santa Fe @1,70 | | | 2/9 | 4/10 | 0/4 | no | sin dato |
| | Empate @4,05 | | | 3/9 | 1/10 | 0/4 | no | sin dato |
| | Medellín @2,77 | | | 4/9 | 5/10 | 4/4 | no | sin dato |
| «Tiros de esquina – Triple» (h 8) | Betano lo lista sin selecciones/cuotas en el catálogo | — | — | — | — | — | — | no analizable |
Nota de líneas: todas son medias (x,5); no hay cuartos ni enteras; el hándicap ±1,5 es media.

## Las 5 mejores patas de córners con cuota ≥ 1,50 (por respaldo, no por cuota)
1. **Total Más 8,5 @1,52** — 6/10 · 9/10 · D 4/6 · esperado 10,55 (colchón +2,05) · p modelo 0,625 (EV −5,1 %). Contexto: sin dominador pero partido de duelos y doble punta (a favor). Once: sin efecto neto. Es la que menos se cae (≥ 9 córners en 15 de 20 equipo-partidos), pero **no cumple** por un partido en Santa Fe (6 de 10).
2. **Hándicap Medellín +1,5 @1,70** — Santa Fe gana por ≥ 2 córners solo 3/10 y en 0/6 directos; Medellín no pierde por 2 o más 5/10 en lo suyo (7/10 en el lado Santa Fe) y 6/6 directos. Esperado: Santa Fe +0,45 → colchón ≈ +1,05. Contexto: posesión pareja, Santa Fe local con xG algo mayor (contra), Medellín sin Fabra (contra leve). Mejor dato directo del partido, pero la V cae a 5 de 10 y la muestra directa son 6 partidos, 3 de ellos de ≥ 2025.
3. **Total Más 9,5 @1,87** — 5/10 · 7/10 · D 4/6 · colchón +1,05 · p 0,496 (EV −7,2 %). Línea principal; esperado por encima por 1,05 solamente; no cumple.
4. **Medellín Más 4,5 @2,20** — 5/10 · 5/10 · D 4/6 (6, 7, 6, 15 córners de Medellín en 4 de 6) · esperado 5,05 (+0,55) · p 0,460 (**+1,3 %**, único EV positivo). Contexto: Medellín crea más toques en el área (18,3) que Santa Fe; en contra: Santa Fe concede poco (4,6) y sin Fabra/Escorcia.
5. **Medellín 1T Más 1,5 @1,60 \*** — 9/10 en Medellín; Santa Fe concede ≥ 2 en el 1T 6/9; D 3/4; esperado 2,78 (+1,28). Todo calculado de `stats_1t`, sin modelo y sin ficha; muestra n 9–10 / 4. Suplente razonable: 2T Más 4,5 @1,67 (4/9 · 8/10 · D 3/4 · +0,77).
Quedan fuera: Más 10,5 (colchón 0,05), Menos 10,5 @1,52 (−0,05), Santa Fe −1,5, Santa Fe más córners @1,57 y Santa Fe 1T @1,70 (el mercado paga a Santa Fe como favorito de córners; en los datos solo 6/10 y 5/10 y 0/6 directos: **en contra**).

## Compatibilidad / correlación en un BB
Tres patas de córners dependen del mismo motor (cuántos córners saca Medellín y cuánta presión haya): Betano baja el precio real. Conjuntos de los últimos 10 (todas las patas a la vez; facilidad, no probabilidad):
- Más 8,5 + Medellín Más 4,5 — Santa Fe 5/10 · Medellín 5/10 (`bb_conjunto.py`); directos 4/6.
- Más 8,5 + Medellín +1,5 — 5/10 · 5/10; directos 4/6.
- **Más 8,5 + Medellín +1,5 + Medellín Más 4,5 — 4/10 · 5/10; directos 4/6.** Producto 1,52 × 1,70 × 2,20 = **5,68**; real, sin leer.
- Más 9,5 + Medellín +1,5 + 1T Medellín Más 1,5 * — 4/9 · 5/10. Producto 5,09 (rozaría el 5,00: con la rebaja del precio real casi seguro queda < 5,00).
- Más 8,5 + Medellín Más 4,5 + 1T Medellín Más 1,5 * — 4/9 · 5/10; producto 5,35.
- Más 8,5 + Más 2T 4,5 + hándicap: no llega a 5,00 (producto 4,32).
- Incompatibles / de poca utilidad: Santa Fe −1,5 con Medellín Más 4,5 (Santa Fe ≥ 2 de margen exige ≥ 12 córners totales; 1/10 y 0/10 juntas); Más 8,5 + Menos 10,5 (ventana de 9–10: 2/10 y 4/10); hándicap Medellín +1,5 con Santa Fe más córners (se contradicen en lo que dicen del guion); 1T y 2T en la misma línea que el total (misma señal tres veces).
- Combinación más sana: **1 pata de córners total + 1 de hándicap/Medellín**, y el resto del BB de otra familia (goles Menos 3,5 del guion, tarjetas); tres patas de córners dan conjunto 4–5 de 10 y precio real incierto.

## Calidad y contexto resumidos
- Regularidad: floja (ninguna ≥ 1,50 cumple en ambos). Contexto: neutro con dos signos a favor del total (doble punta, mercado que subió a Más goles) y uno en contra de los centros (ambos < 17 esperados, filtro del video no se cumple). El partido no es «flojo» en contexto pero tampoco fuerte: faltan banderas leídas de prensa, once oficial y relectura de precio.
- Cuotas que se movieron frente a la ficha de la mañana: en córners ninguna relevante; sí 1X2 (X 3,55→3,70, 2 3,80→3,70), Más 2,5 goles 1,83→1,70.

## Predicción comprobable (para el `guion`)
- `{"tipo":"corners_mas","linea":8.5}` — total de córners ≥ 9 (esperado 10,55; Poisson ≈ 73 %, 15/20 en muestra).
- Complementaria: **Medellín no pierde por ≥ 2 el duelo de córners** (Santa Fe − Medellín ≤ 1; hándicap +1,5). El tipo no existe en `calificar_guion.py` (solo `mas_corners` por equipo): se califica a mano con el resultado.
- Si la quieres como «equipo con más córners»: **Medellín ≥ Santa Fe no se predice** (3–4/10 en sus series); el guion de domina «local» se contrasta mal con córners: calificar solo el total.
