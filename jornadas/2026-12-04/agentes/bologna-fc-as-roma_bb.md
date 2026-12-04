# BB Boost · Bologna FC – AS Roma (Serie A, ronda 14) · 4-dic-2026 14:45 Bogotá

Cuotas: `registro/lineas.csv`, lectura de Betano del 3-dic ~22:30 Bogotá (una sola lectura; el precio real del cupón `mc-leg` NO está leído). Contexto: `notas/` y `contexto/` (Sofascore/Flashscore/ValueStats del 3-dic noche). Sin onces oficiales (mercados de jugador fuera). Se leyeron `estrategias/` de córners, tarjetas/faltas, remates/tiros al arco, saques/fueras, goles y `lectura_usuario.md`, `combinadas.md`, `registro/aprendizaje_combos.json`.

## Límites y avisos que van primero
1. **Ninguna línea de este partido «cumple»** (≥ 7 de 10 en ambos equipos): `cumple_ficha = no` en las 100+ líneas de equipo. Los 5 combos se arman por contexto + regularidad parcial, como pide la regla del 26-nov para un BB de un partido concreto. La regla activa «todas las patas con cumple» (n 1.276: 71 % con cumple contra 52 % sin) **no se puede respetar aquí**; el que decide se entera de eso.
2. **Tasa histórica por tamaño** (`aprendizaje_combos.json`, combinadas enviadas/apostadas): 2 patas 56,9 % (n 216), 3 patas 28,7 % (n 254), 4+ patas 12,9 % (n 194). BB Boost exige 3+ y el 3-patas ya es «lotería»; los de 4 patas son más lotería aún.
3. **Pata de menor colchón** de cada combo marcada abajo. El colchón no predice cuál cae (lección vigente).
4. **Modelo:** `alertas` vacías (la simulación no se aleja del mercado). Los `builders` del modelo de este partido son otros (goles Menos 3,5 + hándicap, cuotas 1,5–1,8) y no cubren estas combinaciones: **no hay `p_sim` ni `p_stress` para ellas**. La «p conjunta» que doy es el producto de las p del modelo por pata, que ignora la correlación (aquí positiva: sube la p real un poco, pero también Betano baja el precio).
5. **Precio real:** el producto de cuotas es solo un techo. Con 4 patas del mismo guion (combos 2 y 3) el descuento de Betano puede dejar el total bajo 5,00; con 3 patas el combo 4 (5,25) y el 1 (5,51) están cerca del límite. Hay que releer `mc-leg` y comprobar que cada pata siga ≥ 1,50 (RmSot 1,50 y Remates total 26,5 a 1,52 caen fácil debajo).
6. **Líneas gemelas de córners:** Betano muestra «8,0 y 8,5 Más» a 1,60 y «9,0 y 9,5 Más» a 2,00 (mismo precio por pares). Usé las líneas .5 (8,5 y 9,5), la lectura prudente; si el cupón trae 9,0 (con devolución en 9) la pata mejora (p modelo 0,538 en vez de 0,475). Verificar en el cupón.
7. Regla 5 (dependencia): los 5 combos son del mismo partido; tres de ellos (1, 2, 5) comparten «partido abierto con goles + Roma ataca». No son cinco apuestas independientes: un 0-0 o un 1-0 trabado los cae todos.
8. No hay `p_resultado` útil para hándicap; no se usó. La ficha de goles existe (directos 3 de 6 con Más 2,5).

## Lectura del partido (base de las 5)
- **Tabla / qué se juega:** Roma 2.ª (33 pts, 40:11 en goles, 5 victorias seguidas, 9 de visitante invicta) necesita ganar; Bologna 9.º (19 pts, invicto en 6, 5 empates en 8 en casa) le sirve el empate. Guion escrito: domina Roma, ritmo abierto; predicciones ambos sí, goles Más 2,5, más remates Roma.
- **Previa Flashscore:** ambos marcan y más de 2,5 goles. Directos (6): Bologna 1, Roma 2, empates 3; ambos marcan 4 de 6; promedio 4,5 tarjetas, 25,8 remates (por debajo de la línea), 33,0 faltas.
- **Bajas:** Bologna El Azzouzi, Holm, Happonen, Vitik duda; Roma Rensch, Pellegrini, Malen duda. Sin onces.
- **Árbitro Marcenaro:** 4,74 amarillas por partido de carrera (87 partidos), 3,8 en los últimos 20; en esa muestra superó 3,5 tarjetas en 55 %. Es un dato medio, no «árbitro de muchas tarjetas».
- **Qué contradice:** Roma gana solo 2 de 6 directos y Bologna perdió 2 de sus últimos 10, así que se dejó fuera «Roma gana» (precio 1,75) y las patas de gol de Roma. Bologna ofensivo (corners/SoT/remates propios) choca con «le sirve el empate»; se dejó fuera. Los remates del partido en los directos (25,8) están bajo la línea 26,5/27,5.
- Cómo lo leería el usuario (regla 4 de `lectura_usuario.md`): Roma favorito dominante → tiros al arco/córners de Roma y atajadas del portero de Bologna. **Jugador/portero no entra:** no hay once, y no hay mercado de jugador recomendable sin él.

## Combo 1 — «Partido abierto, Roma ataca» (3 patas, techo 5,51)
| # | Pata (Betano) | Ámbito | Línea | Cuota | X de 10 Bol / Roma | Directos | Colchón | p modelo | Respalda | Contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Total de goles — Más de 2,5 | total | 2,5 | 1,67 | 5 / 9 | 3 de 6 | +1,15 | 0,550 | Ambos: esperado 3,65, previa Flashscore, Roma 21 goles en 5 | Bologna bajando (1,7 en los últimos 3); el 1T suele ser cerrado |
| 2 | Tiros de esquina — Más de 9,5 | total | 9,5 | 2,00 | 4 / 5 | 3 de 6 | +0,1 (**menor colchón**) | 0,475 | Contexto: Roma necesita ganar, Bologna sube (12,3 en los últimos 3) | Esperado 9,6 pegado a la línea; Bologna con empate no empuja; no cumple |
| 3 | Tiros al arco — Más de 8,5 | total | 8,5 | 1,65 | 5 / 8 | 3 de 6 | +1,45 | 0,574 | Ambos: Roma 7,0 al arco por partido, Bologna concede 3,7 | Bologna X de 10 solo 5; no cumple |
- Producto 1,67 × 2,00 × 1,65 = **5,51**; p producto ≈ **0,150** (cuota justa ≈ 6,7: el producto de cuotas queda por debajo; EV producto ≈ −17 %; con boost ≈ −9 %).
- **X de 10 conjunto:** Bologna 2/10, Roma 5/10 (con 9,0 en vez de 9,5 el conjunto es igual de bajo).
- Pata más frágil: **córners 9,5** (colchón 0,1, p 0,47). Alternativa una unidad más segura: córners Más 8,5 a 1,60 (pero el total baja a 4,4 y deja de ser BB Boost).
- Lo rompe: 1-0 o 0-0 con Roma ganando pronto y bajando el ritmo (gol temprano del favorito ≈ 40 % según el modelo).

## Combo 2 — «Mucho volumen» (4 patas, techo 6,70)
| # | Pata | Ámbito | Línea | Cuota | X de 10 Bol / Roma | Directos | Colchón | p | Respalda | Contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Total de goles — Más de 2,5 | total | 2,5 | 1,67 | 5 / 9 | 3 de 6 | +1,15 | 0,550 | ambos | ver combo 1 |
| 2 | Tiros de esquina — Más de 8,5 | total | 8,5 | 1,60 | 5 / 6 | 4 de 6 | +1,1 | 0,602 | ambos | esperado 9,6; Bologna no empuja |
| 3 | Remates — Más de 26,5 | total | 26,5 | 1,52 | 5 / 8 | 2 de 6 | +1,45 | 0,636 | regularidad | **directos 25,8 de promedio: por debajo de la línea** (contradicción de H2H) |
| 4 | Tiros al arco — Más de 8,5 | total | 8,5 | 1,65 | 5 / 8 | 3 de 6 | +1,45 | 0,574 | ambos | no cumple |
- Producto = **6,70**; p producto ≈ **0,121**. **Conjunto 2/10 y 6/10.** Pata más frágil: córners 8,5 o remates 26,5 (los dos con la cuota más baja y el precio del cupón puede dejarlos < 1,50; remates y tiros al arco son casi la misma lectura, Betano los descuenta).
- Es el de mejor conjunto del partido (6 de 10 de Roma), pero no se eligió solo por eso (n de tríos/cuartetos revisados ≈ 4.600).
- Lo rompe: partido trabado, goles no llegan (Más 2,5 cae) o remates desde lejos que no van al arco (remates sí, al arco no).

## Combo 3 — «Todo Roma» (4 patas, techo 6,59, sin goles)
| # | Pata | Ámbito | Línea | Cuota | X de 10 Bol / Roma | Directos | Colchón | p | Respalda | Contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Remates AS Roma — Más de 14,5 | visitante | 14,5 | 1,55 | 2 / 7 | 2 de 6 | +0,65 | 0,610 | contexto: necesita ganar, domina; esperado 15,15 | Bologna concede 11,8, solo 2 de 10 por encima de 14,5 |
| 2 | Tiros al arco AS Roma — Más de 4,5 | visitante | 4,5 | 1,50 | 3 / 7 | 2 de 6 | +0,85 | 0,627 | contexto + ficha (Roma 7,0 al arco; esperado 5,35) | Bologna concede 3,7 (solo 3 de 10 por encima); cuota 1,50 justa, sin margen |
| 3 | Tiros de esquina AS Roma — Más de 4,5 | visitante | 4,5 | 1,62 | 4 / 6 | 2 de 6 | +0,9 | 0,574 | contexto (necesita ganar, centra) | Roma poco centrador en directos (2 de 6) |
| 4 | Fueras de juego AS Roma — Más de 1,5 | visitante | 1,5 | 1,75 | 4 / 5 | 4 de 6 | +0,1 (**menor colchón**) | 0,546 | contexto (ataca más, más carreras al espacio) | esperado 1,6 pegado a la línea; Bologna puede replegarse |
- Producto **6,59**; p producto ≈ **0,120**. **Conjunto Bologna 1/10, Roma 4/10.** Pata más frágil: fueras de juego Roma 1,5.
- Un solo guion («Roma domina»): si se da, caen a favor las cuatro; si Bologna se adelanta y Roma gira, caen las cuatro. Por eso 4 patas muy correlacionadas: Betano puede bajar el precio hacia 4,8–5,5. Todo depende de Malen/Pellegrini (duda/baja) y del once de Roma, que no se leyó.
- Lo rompe: gol temprano de Roma y gestión (el favorito baja remates), o Roma sin Malen.

## Combo 4 — «Partido tenso» (3 patas, techo 5,25, sin goles)
| # | Pata | Ámbito | Línea | Cuota | X de 10 Bol / Roma | Directos | Colchón | p | Respalda | Contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Total de tarjetas — Más de 3,5 | total | 3,5 | 1,65 | 6 / 3 (de 9) | 4 de 6 | +0,53 | 0,567 | contexto: Roma necesita ganar, Bologna corta contragolpes, esperado 4,0, directos 4,5 | árbitro 3,8 en sus últimos 20; Roma bajando (2,0 en los últimos 3) |
| 2 | Total de faltas — Más de 23,5 | total | 23,5 | 1,93 | 8 / 1 | **6 de 6** (33,0 de promedio) | **−0,65** (**menor colchón; negativo**) | 0,525 | contexto + directos | esperado 22,9 bajo la línea; Roma solo 1 de 10; el favorito comete menos faltas |
| 3 | Tiros al arco — Más de 8,5 | total | 8,5 | 1,65 | 5 / 8 | 3 de 6 | +1,45 | 0,574 | ambos | no cumple |
- Producto **5,25**; p producto ≈ **0,171** (cuota justa ≈ 5,8; es el que menos pierde por la cuota en el producto). **Conjunto Bologna 3/10, Roma 1/9** (el equipo débil en regularidad del conjunto es Roma por faltas).
- Pata más frágil: **faltas Más 23,5** (colchón negativo; solo se sostiene por los 6 de 6 en directos y por Bologna 8/10). Cuidado: tarjetas y faltas del mismo partido se mueven juntas (árbitro); el precio real puede bajar de 5,00.
- Lo rompe: partido fluido y favorito con la pelota (pocas faltas), árbitro permisivo.

## Combo 5 — «Previa de Flashscore» (3 patas, techo 5,44)
| # | Pata | Ámbito | Línea | Cuota | X de 10 Bol / Roma | Directos | Colchón | p | Respalda | Contradice |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ambos equipos marcan — Sí | total | — | 1,65 | 7 / 6 | 4 de 6 | n.d. | 0,564 | Ambos: previa de Flashscore, Bologna 5 partidos seguidos en casa con ambos marcando, directos | Bologna puede cerrarse; el 1T cerrado; Roma concede solo 11 goles en 13 |
| 2 | Tiros de esquina — Más de 9,5 | total | 9,5 | 2,00 | 4 / 5 | 3 de 6 | +0,1 (**menor colchón**) | 0,475 | contexto | como combo 1 |
| 3 | Tiros al arco — Más de 8,5 | total | 8,5 | 1,65 | 5 / 8 | 3 de 6 | +1,45 | 0,574 | ambos | no cumple |
- Producto **5,44**; p producto ≈ **0,154**. **Conjunto con «ambos marcan» (los dos ≥ 1 gol) + córners 9,5 + al arco 8,5:** Bologna 2/10, Roma 4/10. «Ambos marcan Sí» es la pata con regularidad más cerca del 7 de 10 (Bologna 7, Roma 6; la regla en observación pide ambos ≥ 7: no cumple por uno).
- Es la variante del combo 1 con el pick de la previa; **mismo guion, no jugar con el 1 a la vez** (apuesta repetida).
- Lo rompe: 1-0 / 0-1 / 0-0.

## Orden por «honestidad» (no por cuota)
Por probabilidad conjunta aproximada y cuota justa: combo 4 (0,171) > combo 5 (0,154) > combo 1 (0,150) > combo 2 (0,121) ≈ combo 3 (0,120). Con 3 patas y producto cerca de 5,0 (4 y 1), el riesgo es que el cupón real salga < 5,00; en 4 patas (2 y 3) el riesgo es el descuento por semejanza. El EV de todos con el producto es negativo (p·cuota − 1 ≈ −10 a −20 %); el bono +25 % lo acerca, no lo vuelve positivo, salvo que el precio real sea mejor que el producto (no se espera).

## Qué no se pudo evaluar
Precio real de cupón (`mc-leg`), onces oficiales (Malen, Vitik), `p_sim`/`p_stress`/robustez de estos combos (el modelo no los calculó), la ficha de córners por posesión/centros, historial de patas de jugador (excluidas por falta de alineación), % del bono leído en el cupón (suponer +25 %).
