# Tarjetas · CF Monterrey – Guadalajara Chivas (Liga MX, semifinal de ida, jue 3-dic 22:00 Bogotá)

Fuentes: `fichas/ficha_cf-monterrey-guadalajara-chivas.json` (sección `tarjetas` y `faltas`, ficha de 10 por equipo + 6 directos, Sofascore/Flashscore), `informes/..._informe.md` (medias del modelo), `notas/` y `contexto/` (guion, árbitro), `arbitros/` (ValueStats, leído 2-dic ~22:19 Bogotá), `betano/` (cuotas leídas 2-dic ~22:03 Bogotá; **una sola lectura, sin relectura ni once oficial**). Ficha de estrategia leída antes: `estrategias/tarjetas_faltas.md`.

## Enfoque de mercados (tarjetas)
Betano ofrece para este partido SOLO: total 4,5; 1T 1,5; local 2,5; visitante 2,5; «equipo con más tarjetas» (mas_que); «ambos con 1 tarjeta» y «ambos con 2 tarjetas»; y 52 líneas de tarjeta de jugador (cuotas 12,5–37). No hay 3,5 ni 5,5 ni 2,5 de 1T. No inventé ninguna.

## Límites que se declaran
1. **Puntos vs amarillas:** Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha (Flashscore/Sofascore) solo trae amarillas, así que **queda por debajo** si hubo rojas. Con el árbitro: 0,31 rojas por partido en 149 partidos (0,62 puntos extra) → la línea total 4,5 (≥5 puntos) está en la zona donde eso importa.
2. **1T:** no hay estadística de tarjetas por tiempo en la ficha; solo el modelo (1T esperado 1,6) y el precio. No hay «X de 10» para 1T.
3. **Árbitro:** el modelo lo marcó «árbitro sin dato / tarjetas en neutro» (el informe dice «sin media de la liga»), así que **la media del modelo (4,8) no incorpora a Ramos Palazuelos**. Su ficha sí existe en `arbitros/` y se usa abajo. El árbitro no estaba anunciado en Sofascore (dato de ValueStats/Flashscore, sin confirmar).
4. **Directos:** la orientación de los pares [x, y] de `series.directos` no está etiquetada en la ficha; solo uso lo que no depende de ella (total por partido).
5. Dependencia entre equipos (tarjetas de uno y otro, y entre patas) **no modelada** en la ficha; las p de «ambos» y «más que» son aproximaciones con Poisson independiente y con las series, no del modelo.
6. Once oficial y bajas: probable (Sofascore) Monterrey sin Andrada, dudas Rossi, Cuypers, Pineda, Guzmán; Chivas sin ausentes. Sin oficial.
7. Lado (local/visitante) de varios jugadores en las líneas de tarjeta de jugador de Betano no coincide con los onces probables (p. ej. Salcedo figura «local» y en las dudas aparece entre los once de Chivas): no confiar en el lado de esas líneas sin revisar.

## Datos clave
- Ficha: esperado tarjetas **local 3,0 / visitante 2,65 / total 5,65** (Monterrey hace 3,1 y concede 3,1; Chivas hace 2,2 y concede 2,9). Modelo (con contexto, sin árbitro): 4,8 total (local 2,3/2,4; visitante 2,5), 1T 1,6; Betano también 4,8.
- Series por equipo (a favor, en contra), últimos 10: Monterrey totales por partido 6,8,8,11,8,5,4,2,6,4 → >4,5 en **7 de 10**; Chivas 7,10,5,5,1,4,1,4,10,4 → >4,5 en **5 de 10**. Directos (6): totales 4,4,5,6,7,5 (media 5,17) → >4,5 en **4 de 6**.
- Árbitro César Ramos Palazuelos (ValueStats): 149 partidos, 4,44 amarillas y 0,31 rojas por partido (≈ 5,06 puntos Betano); Liga MX 26/27: 4,33 amarillas + 0,33 rojas en 9 (≈ 5,0 pts); Liga MX 25/26: 5,20 amarillas en 20; **últimos 20 partidos: 3,80 amarillas + 0,15 rojas (≈ 4,1 pts), superó 4,5 tarjetas en 40 %**, 5,5 en 20 %; 0,70 penales por partido en esos 20; local 1,90 y visitante 1,90 amarillas (no favorece a ninguno). Faltas por partido en Liga MX 26/27: 24,3.
- Faltas (indicio): esperado local 11,85 + visitante 12,3 = **24,15** (zona neutra: la ficha dice ≥26 sube, ≤21 baja). Monterrey comete 10,3 y concede 13,5; Chivas comete 11,1 y concede 13,4. Chivas lleva 58 % de posesión (el favorito comete menos faltas, tipster).

## Lectura de tarjetas (punto por punto de `estrategias/tarjetas_faltas.md`)
| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| 1 | Árbitro primero | Carrera 5,06 pts/partido, Liga MX 26/27 ≈ 5,0 (n 9), últimos 20 ≈ 4,1 pts y 40 % sobre 4,5 tarjetas. Muestra de la liga ≥ 6 (9 en 26/27, 20 en 25/26: confianza media) | **Mixto:** a favor de Más 4,5 por carrera y temporada; en contra por los últimos 20. El modelo no lo usó (4,8): no hay señal de Menos que refutar, pero tampoco el árbitro «empuja» fuerte a Más |
| 2 | Qué se juegan | Semifinal de ida de liguilla, cuotas parejas (`decisivo` sí; `derbi` False en las notas; no se leyó tabla ni fecha de la vuelta) | **A favor** (tensión) con matiz: una ida suele ser cauta. La rivalidad «de clásicos» no está respaldada en las notas: se declara, no se asume |
| 3 | Estilo | Chivas 58 % posesión, comete 11,1 faltas y recibe 13,3; Monterrey 52 % y comete 10,3 | **En contra** de tarjetas de Chivas (domina la pelota, 2,2 tarjetas de promedio); **a favor** de Monterrey con más tarjetas que lo esperado por el modelo |
| 4 | Marcador | Guion: partido trabado, goles Menos 3,5; goles esperados 2,5–2,6 | **A favor** de tarjetas (cerrado); si hay goleada (poco probable) bajaría |
| 5 | Faltas esperadas | 24,15 | **Sin dato de empuje** (zona neutra 21–26) |
| 6 | Rivalidad e historial | Directos 6: 5,17 tarjetas de media, >4,5 en 4 de 6; total Menos 4,5 en 2 de 6 | **A favor** de Más 4,5 (n 6) |
| 7 | Regularidad ≥ 7 de 10 en ambos | Total Más 4,5: L 7 / V 5; ninguna otra línea cumple en ambos | **No cumple** en ninguna línea; Más 4,5 cumple solo en el local |
| 8 | Nivel europeo (×1,04) | No aplica: Liga MX | Sin dato |

## Tabla por línea (Betano 2-dic ~22:03 Bogotá; p ref = Poisson independiente con el esperado de la ficha / del modelo; EV = p·cuota − 1 con p del modelo)
| Línea | Lado | Cuota | Esperado (ficha / modelo) | Colchón | L / V / D | Cumple 7 de 10 | p modelo | p datos (ficha) | EV modelo |
|---|---|---|---|---|---|---|---|---|---|
| Total 4,5 (≥5 pts) | Más | 1,83 | 5,65 / 4,8 | +1,15 | 7 de 10 / 5 de 10 / 4 de 6 | No (solo L) | 0,510 | 0,67 (0,52 con 4,8) | −0,067 |
| Total 4,5 | Menos | 1,91 | 5,65 | −1,15 | 3 / 5 / 2 de 6 | No | 0,490 | 0,33 | −0,063 |
| 1T 1,5 (≥2) | Más | 1,88 | sin dato por tiempo / modelo 1,6 | n/d | n/d | n/d | 0,484 | n/d | −0,090 |
| 1T 1,5 | Menos | 1,87 | sin dato / 1,6 | n/d | n/d | n/d | 0,516 | n/d | −0,035 |
| Monterrey 2,5 (≥3) | Más | 2,22 | 3,0 / 2,4 | +0,5 | 6 / 5 / 3 de 6 | No | 0,408 | 0,58 | −0,095 |
| Monterrey 2,5 | Menos | 1,62 | 3,0 | −0,5 | 4 / 5 / 3 de 6 | No | 0,592 | 0,42 | −0,040 |
| Chivas 2,5 (≥3) | Más | 2,05 | 2,65 / 2,5 | +0,15 | 6 / 3 / 3 de 6 | No | 0,452 | 0,49 | −0,075 |
| Chivas 2,5 | Menos | 1,72 | 2,65 | −0,15 | 4 / 7 / 3 de 6 | No (L 4) | 0,549 | 0,51 | −0,057 |
| Ambos con 1+ | Sí | 1,17 | 3,0 y 2,65 | n/a | Monterrey 10/10 (propias) y 10/10 (concede Chivas); Chivas 7/10 y 8/10 (concede Monterrey) | No (Chivas 7 y 8: cumple solo en rival) | — | 0,84–0,88 | ≈ −0,02 a +0,03 (cuota < 1,50: no sirve para BB) |
| Ambos con 2+ | Sí | 1,82 | 3,0 y 2,65 | n/a | Monterrey 9/10 y 8/10; Chivas 6/10 (propias) y 7/10 (concede Monterrey) | No (Chivas 6 de 10) | — | 0,49 (modelo) – 0,59 (ficha); series ≈ 0,55 | ≈ −0,10 a +0,08 |
| Ambos con 2+ | No | 1,93 | — | — | — | — | — | 0,41–0,51 | ≈ −0,2 a −0,02 |
| Más tarjetas: Monterrey | 1 | 2,62 | 3,0 vs 2,65 | n/a | Monterrey más que su rival 4 de 10 (2 empates); Chivas 2 de 10 (2 empates); directos 3-3 | No | — | 0,39 (modelo) – 0,47 (ficha) | −0,02 a +0,24 (muy sensible) |
| Más tarjetas: empate | X | 4,05 | — | n/a | — | No | — | 0,17–0,19 | ≈ −0,25 |
| Más tarjetas: Chivas | 2 | 2,20 | — | n/a | Chivas más que su rival 2 de 10 | No | — | 0,36 (ficha) – 0,43 (modelo) | −0,21 a −0,05 |

Notas: p de «ambos» y «más que» = Poisson independiente (dependencia no modelada). Los EV de «ambos/más que» son orientativos; EV no manda. Ninguna línea de equipo o total cumple 7 de 10 en ambos; el colchón se informa sin umbral y no excluye nada.

## Tarjetas de jugador (informativo; las analiza `jugadores`)
52 líneas, cuotas 12,5–37 (p modelo 2–7 %, EV −0,15 a −0,25). Más cercanas a «valer» por regularidad: Daniel Aguirre @14,5 (3 de 10), Richard Ledezma @15 (3 de 10, once no confirmado), Fernando González @15,5 (3 de 10): ninguna llega a 7 de 10 ni a 4 de 10. Ninguna sirve para BB Boost en la práctica (no por cuota, que sobra, sino por probabilidad de 3–7 %).

## Contexto: a favor y en contra de tarjetas Más en este partido
- A favor: liguilla (decisivo); partido parejo y trabado (guion); Monterrey 7 de 10 sobre 4,5 y 3,1 de promedio; directos 5,17 pts por partido; Chivas con 7,3 tarjetas en sus últimos 3 (contexto del repo, «subiendo»); árbitro con ≈5 pts en carrera y en 26/27; 0,70 penales por partido (polémica) en los últimos 20.
- En contra: árbitro últimos 20 ≈ 4,1 pts y solo 40 % sobre 4,5; modelo 4,8 (línea justa); Chivas 5 de 10 y domina la pelota; ida de semifinal tiende a cautela; faltas esperadas 24,15 neutras; Monterrey con 8 bajas (menos intensidad?); series de amarillas por debajo de puntos (sesgo favorable a Más si hay roja).

## Candidatas para BB Boost (cada pata ≥ 1,50; total ≥ 5,00): precio real NO leído (sin navegador)
Ninguna pata de tarjetas cumple el 7 de 10 en ambos equipos. Cuota ≥ 1,50 y el contexto la respalda o no:
1. **Total Más 4,5 @1,83** (L 7 / V 5 / D 4 de 6; col +1,15; p 0,51–0,60): respaldada por contexto (decisivo, directos, carrera del árbitro); no cumple (Chivas 5 de 10).
2. **Chivas Menos 2,5 @1,72** (L 4 / V 7 / D 3 de 6; col −0,15; p 0,55): respaldada por estilo (posesión, 2,2 promedio); no cumple (Monterrey concede ≤2 en solo 4 de 10). Consistente con la pata 1 si las tarjetas las pone Monterrey.
3. **Ambos con 2+ tarjetas Sí @1,82** (Monterrey 9 y 8 de 10; Chivas 6 y 7 de 10; p ≈ 0,5–0,59): contexto a favor; no cumple por Chivas (6 de 10).
4. **Monterrey Más 2,5 @2,22** (L 6 / V 5 / D 3 de 6; col +0,5; p 0,41–0,58): contexto a favor (Monterrey atrás y comete 3,1; Chivas domina); no cumple (6 y 5 de 10); modelo (2,4) y ficha (3,0) discrepan.
5. **Monterrey con más tarjetas @2,62**: datos a favor (ficha) y precio en contra (Betano pone a Chivas favorito 2,20); sin «cumple»; tres resultados, alta varianza.
Advertencias: (a) un BB de varias patas de tarjetas del mismo partido hará que Betano baje el precio real; hay que leerlo con `mc-leg`. (b) 1T 1,5 @1,88 no tiene respaldo de datos (n/d); solo precio. (c) Menos 4,5 y Chivas Menos 2,5 chocan con el guion «partido trabado».

## Predicción comprobable para el `guion`
- **Total de tarjetas del partido ≥ 5 puntos** (Más 4,5): lo esperado es 5,2–5,65 pts por ficha y árbitro de carrera; falla si hay ≤ 4 (el 40–50 % de los últimos 20 del árbitro).
- **Monterrey recibe ≥ Chivas** (tarjetas de Monterrey ≥ las de Chivas): lo respaldan la ficha (3,0 vs 2,65) y el estilo; no lo respalda el precio ni el modelo.
- La nota actual del `guion` pide «tarjetas más que 3,5»: Betano no ofrece 3,5 (la línea es 4,5); conviene reescribirla como «total ≥ 5 puntos».

## Resumen en una línea
Más 4,5 con contexto respaldado y datos a medias; nada pasa el 7 de 10 en ambos; tarjetas de jugador sin valor. Árbitro mixto (carrera alta, últimos 20 baja) y el modelo no lo usó.
