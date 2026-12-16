# Liverpool–Bournemouth (EFL Cup, 15:00 Bogotá, 16-dic-2026) · Jugadores

**Fuentes:** once OFICIAL Sofascore `/event/17434377/lineups` (confirmed), leído 14:10 Bogotá (`onces_oficiales_1410.md`); historial Sofascore `jugadores_sofascore/liverpool-fc-afc-bournemouth.json` (≤10 partidos por jugador); ficha `fichas/ficha_liverpool-fc-afc-bournemouth.json` (cuotas de jugador de Betano leídas el 15-dic ≈22:23 Bogotá, una sola lectura); catálogo Bet Builder `bb/catalogo_1410.json` (14:09 Bogotá). Árbitro: Tierney (3,87 amarillas/partido, ValueStats). Sin p del modelo de jugador (inflada): solo regularidad + contexto.

## Límites (declarados)
- Titulares oficiales SIN historial en el repo, no se recomiendan: Mamardashvili, Gomez, Muñoz, McConnell (Liverpool); Christie, Rayan, Kroupi (Bournemouth). Mamardashvili atajadas (2+ @1,30, 3+ @1,93) queda fuera por eso.
- La ficha se armó con el once PROBABLE: «titular 0,9/0,5» no está actualizado (Araújo y Adams figuran 0,5 y son titulares oficiales). Wirtz, Szoboszlai, Gakpo, Isak, Chiesa, Koumas, Jacquet están en banca: no cuentan como titulares.
- Muestra corta: Frimpong 5, Tsimikas 4, Soler 3, Di Gregorio 3 partidos. Muchos minutos de Liverpool son de suplente/cambio (Ngumoha 13–78, Mac Allister 17–90, Barcola 60–86, Nyoni 18–90): minutos esperados 65–80, no 90.
- «Entradas» Sofascore/Flashscore no son idénticas a «Tackles totales» de Betano. Faltas ganadas = faltas recibidas de Sofascore.
- **Catálogo BB 14:09:** los mercados de jugador de partido completo (Barcola Remates totales id 595, Barcola Tiros al Arco 596, Mamardashvili Atajadas 1000115, «Anotar en cualquier momento» 76) están en `allowed` pero el catálogo trae 0 selecciones (formato tabla). **No se puede asegurar que los remates/tiros al arco/atajadas de partido completo entren al Bet Builder; hay que confirmarlo con `mc-leg`.** Sí traen selecciones y entran: Remates y Tiros al arco de PRIMER TIEMPO por jugador, Faltas cometidas, Faltas ganadas, Tackles totales, Total de pases, Asistencias totales, «Anota o asiste», «Recibir una tarjeta», Fueras de juego. Di Gregorio atajadas (3+ @1,34, 4+ @1,83, 5+ @2,85) está en la lectura de Betano (15-dic) pero NO aparece en el catálogo BB y no salió en la ficha (nombre «di Gregorio»).
- Parejas «cualquiera de los jugadores…»: `parejas` = 0 en Betano. Lo más cercano es «Jugador que anota o da una asistencia» (una lista, cuotas individuales).

## Lectura de jugadores (puntos de `estrategias/jugadores.md`)
1. **Solo once oficial/probable:** a favor: once OFICIAL 14:10 (Sofascore, confirmed) para todos los analizados. En contra: 7 titulares sin historial (arriba); ficha con titularidad del probable.
2. **Esperado = tasa/90 × minutos/90:** se usa 80 min (ficha). Barcola 2,62 remates, Mac Allister 1,92, Hill 1,15, Evanilson 2,05, Tavernier 1,77, Ngumoha 2,28. A favor de Liverpool: nada claro; en contra: los minutos reales de los suplentes-titulares rondan 65–75, así que esos esperados están algo altos para Liverpool.
3. **Rival:** Liverpool concede 14,6 remates y 4,4 tiros al arco (Bournemouth: 12,1 y 3,4 concedidos). A favor de remates de Bournemouth (Tavernier, Evanilson). Liverpool de 2ª fila (Gomez, Araújo, Tsimikas, Frimpong atrás): no es el Liverpool de las cifras.
4. **Guion:** Liverpool domina (local 50 %, goles esperados ≈ 2,9; posesión 57 %, remates 19,6 vs 14,6), pero con juveniles; Bournemouth con base y sin Tóth. Cambios masivos en el 60' (Wirtz, Szoboszlai, Gakpo, Isak) suben remates de Liverpool en la 2ª parte, no los de los titulares actuales (que salen). A favor: Barcola/Mac Allister como únicos nombres. En contra: sus minutos se recortan en el 60–70'.
5. **Regularidad** (últimos ≤10, ficha; entre paréntesis, mis últimos 7 jugados): ver tabla.
6. **Goleador (no pedido):** no se analiza como pata; solo se anota la cuota.

## Escaleras de los titulares con historial (cuota Betano 15-dic; «cumple» = ≥7 de 10 en el propio jugador; colchón = esperado − (k − 0,5), informativo)
| Jugador (min esp.) | Línea @cuota | X de n (ficha) | Últimos 7 | Esperado / colchón | Cumple | Lectura |
|---|---|---|---|---|---|---|
| **James Hill** (CB, 90) | Remates 1+ @2,07 | **7 de 10** | 4/7 (2,3,2,0,0,1,0) | 1,15 / +0,65 | **Sí** | única ≥1,50 que cumple; defensa que remata a pelota parada; ojo: 3 de los 7 viene de un lote anterior |
| Bradley Barcola (80) | Remates 2+ @1,33 | 7 de 9 | 6/7 | 2,62 / +1,12 | Sí | cuota < 1,50 |
| Bradley Barcola | Remates 3+ @2,00 | 5 de 9 | 5/7 (3,1,3,2,2,3,3) | 2,62 / +0,12 | No | contexto a favor (único atacante de peso del local), pero los minutos bajan |
| Bradley Barcola | Tiros al arco 1+ @1,67 | 3 de 9 | 2/7 | 0,50 / 0,00 | No | |
| Barcola | Anota o asiste @1,75–1,80 | 4 de 9 | 4/7 | — | No | implícito 57 % contra 44 % |
| Mac Allister (80) | Remates 1+ @1,19 | 7 de 9 | 5/7 | 1,92 / +1,42 | Sí | cuota < 1,50 |
| Mac Allister | Remates 2+ @1,93 | 5 de 9 | 4/7 | 1,92 / +0,42 | No | |
| Mac Allister | Tackles 2+ @1,28 / 3+ @1,85–1,95 | 6 de 9 / 3 de 9 | 2/7 en 3+ | 2,05 / −0,45 en 3+ | No | |
| Evanilson (80) | Remates 1+ @1,11 | 8 de 9 | 5/7 | 2,05 / +1,55 | Sí | cuota < 1,50 |
| Evanilson | Remates 2+ @1,60 | 3 de 9 | 3/7 | 2,05 / +0,55 | No | |
| Evanilson | Tiros al arco 1+ @1,75 | 5 de 9 | 3/7 | 0,90 / +0,40 | No | |
| Evanilson | Anota o asiste @2,05–2,12 | 5 de 9 | 3/7 | — | No | |
| Evanilson | Faltas ganadas 2+ @1,55 | — | 2/7 | — | No | |
| Marcus Tavernier (80) | Remates 2+ @1,78 | 4 de 9 | 4/7 (0,5,0,3,0,2,1) | 1,77 / +0,27 | No | |
| Tavernier | Tiros al arco 1+ @1,80 | 5 de 9 | 4/7 | 1,09 / +0,59 | No | |
| Tavernier | Anota o asiste @2,37–2,42 | 3 de 9 | 3/7 | — | No | |
| Rio Ngumoha (80) | Remates 2+ @1,50 | 4 de 10 | 2/7 | 2,28 / +0,78 | No | minutos 13–78: riesgo de cambio |
| Ngumoha | Faltas ganadas 2+ @1,33, 3+ @2,00 | — | 0/7 en 3+ | — | No | |
| Trey Nyoni (80) | Faltas 1+ @1,26 | 7 de 10 | 5/7 | 1,44 / +0,94 | Sí | cuota < 1,50 |
| Nyoni | Tackles 3+ @1,83–1,95 | 2 de 10 | 2/7 | 2,16 / −0,34 | No | |
| Tyler Adams (80) | Faltas 1+ @1,27 | 7 de 9 | 6/7 | 1,19 / +0,69 | Sí | cuota < 1,50 |
| Adams | Tackles 3+ @1,90–2,00 | 2 de 9 | 2/7 | 1,55 / −0,45 | No | |
| Adams | Tarjeta @2,87 (BB) / 10,0 | 2 de 9 | 1/7 | — | No | árbitro 3,87 amarillas/partido |
| Jeremie Frimpong (80) | Faltas 2+ @1,75 | 1 de 5 | 1/5 | 2,19 / +0,69 | No | 5 partidos, minutos 10–74 |
| Frimpong | Remates 1+ @1,72 | 1 de 5 | 1/5 | 0,44 / −0,06 | No | |
| Ronald Araújo (CB) | Remates 1+ @1,40 / Faltas 1+ @1,53 | 6 de 9 / 5 de 9 | 4/7 · 3/7 | — | No | |
| Tsimikas | Entradas 2+ @1,62 / Faltas 2+ @1,93 | 0 de 4 / 0 de 4 | — | — | No | solo 4 partidos |
| Adam Smith | Faltas 1+ @1,37 / Entradas 2+ @1,67 | 6 de 9 / 3 de 9 | 4/7 · 3/7 | — | No | |
| Julio Soler | Faltas 2+ @2,42 / Entradas 2+ @1,60 | 0 de 3 | — | — | No | solo 3 partidos |
| Hill | Entradas 2+ @1,45 | 5 de 10 | 3/7 | 1,53 / +0,03 | No | |
| Hill | Faltas 1+ @1,57 | 6 de 10 | 3/7 | 0,76 / +0,26 | No | |
| Diakité | todo | **sin historial** | — | — | — | no se recomienda (en la ficha figura sin titularidad) |
| Michele Di Gregorio (GK) | Atajadas 3+ @1,34 · 4+ @1,83 · 5+ @2,85 | 3 partidos: 1, 4, 2 atajadas | 1/3 (3+ y 4+) | ≈ 2,9 (Liverpool tiros al arco (5,5+3,4)/2 ≈ 4,4 menos ≈1,5 goles; ficha de equipo: atajadas Bournemouth 2,1, rival concede 3,6 → 2,85) | No (3 partidos) | 3+ está bajo 1,50; 4+ necesitaría 4 atajadas con esperado 2,9 (colchón −0,6) |

## Pregunta del encargo: ¿alguna línea de jugador merece entrar al BB?
**Recomendación: dejar los jugadores FUERA del combo principal.** Razones:
1. Solo UNA línea reúne cuota ≥1,50 + «cumple» 7 de 10 + colchón > 0: **Hill remates 1+ @2,07 (7 de 10, esperado 1,15, colchón +0,65)**. Pero (a) en sus últimos 7 va 4/7; (b) es un central; (c) el mercado de remates de partido completo NO consta en el catálogo BB (0 selecciones): no se sabe si entra ni a qué precio sin `mc-leg`; (d) la regla de foco: remates de jugador con cuidado (57 % histórico) y solo con once oficial (aquí sí lo hay).
2. Las que sí tienen buena regularidad (Barcola 2+ remates 7/9, Evanilson 1+ remates 8/9, Mac Allister 1+ 7/9, Nyoni/Adams faltas 1+ 7/n) pagan 1,11–1,33: por debajo de 1,50 no cuentan como pata del BB Boost.
3. Las de cuota ≥1,50 con contexto razonable no cumplen: Barcola remates 3+ @2,00 (5/9; 5/7 recientes; colchón +0,12), Tavernier al arco 1+ @1,80 (5/9), Evanilson al arco 1+ @1,75 (5/9). Regularidad < 7 y minutos recortados (cambios del 60') en Liverpool.
4. Portero: Mamardashvili sin historial (fuera); Di Gregorio con 3 partidos y esperado 2,85 (3+ @1,34 < 1,50; 4+ no cumple y no consta en el catálogo BB).
5. Once oficial rotado de Liverpool + eliminatoria a partido único + prórroga/penales (Betano cuenta 90'): más varianza en jugadores que en equipo.

**Si el usuario quiere una pata de jugador:** (1) Hill remates 1+ @2,07 (cumple; verificar precio real y que entre al BB); (2) Barcola remates 3+ @2,00 (no cumple por X de 10, contexto a favor; mismas dudas). Ninguna con «a favor» completo de regularidad + contexto. Para BB son preferibles las patas de equipo (remates/tiros al arco/córners/goles del partido) con las regularidades de la ficha.

## Predicciones comprobables para el `guion`
- Hill (Bournemouth) hace ≥1 remate (cuota 2,07; hipótesis: 7 de 10 + balón parado).
- Barcola hace ≥2 remates (cuota 1,33; 7 de 9) y ≥3 remates con probabilidad algo > 50 % (cuota 2,00).
- Ningún jugador de Liverpool llega a 2 tiros al arco (todos con esperado ≤0,5 y 2+ a cuota ≥4,25).
- Evanilson ≥1 remate (cuota 1,11; 8 de 9).
