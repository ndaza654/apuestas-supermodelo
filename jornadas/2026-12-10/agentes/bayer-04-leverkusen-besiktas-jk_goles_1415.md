# Bayer 04 Leverkusen – Besiktas JK · Goles y resultado (Europa League, 10-dic-2026 15:00 Bogotá)

Hecho a las ≈14:15 Bogotá. Fuentes: `fichas/ficha_bayer-04-leverkusen-besiktas-jk.json` (goles y resultados; 10 + 10 partidos, 0 directos), `informes/..._resultado.json` (modelo, calibrado con las cuotas del 9-dic ≈21:55), `bb/catalogo_1410.json` (Betano, leído 10-dic 14:07 Bogotá: **cuotas frescas**), `contexto/`, `notas/` (guion), `previas_flashscore/`, `onces_oficiales_1415.md` (14:12) y `estrategias/goles_resultado.md`. No se navegó; nada fuera de lo leído en el repo.

## Enfoque de mercados (goles y resultado)
Betano ofrece en este partido: goles totales (0,5–8,5), goles por equipo, goles 1T y 2T (totales y por equipo), 1X2, doble oportunidad, resultado 1T, descanso/final (y su versión con doble oportunidad), ambos marcan (total y 1T), resultado + ambos marcan, resultado + Más/Menos (1,5–5,5), rangos de goles y goles exactos. El hándicap («Hándicap Resultado del Partido», «Hándicap Primer Tiempo») aparece en el catálogo BB **sin selecciones** a las 14:07: no hay cuota vigente; las del informe (9-dic) no se usan.
No hay ninguna línea de goles/resultado con cuota ≥ 1,50 que cumpla el 7 de 10 en ambos equipos. El valor de esta familia para el BB es de apoyo (Más 3,5 como pata débil, o un combo resultado+goles), no de pilar.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| 1 | Esperado de goles por equipo | Ficha (a favor + concedido)/2: Leverkusen 1,9 (hace 2,3, Besiktas concede 1,5), Besiktas 2,0 (hace 2,4, Leverkusen concede 1,6), total 3,9. Mercado fresco: total ≈ 3,85 (Más 2,5 1,34 · 3,5 1,82 · 4,5 2,80); por equipo el informe da Leverkusen 2,40 y Besiktas 1,13 (cuotas 9-dic) | **A favor** de goles totales Más 3,5 (colchón +0,4) y de Besiktas marca. **En contra / cuidado:** la ficha reparte 1,9–2,0 y el mercado 2,4–1,1; la ficha no ajusta por rival (los 10 partidos de Besiktas incluyen un 6-2 y rivales de otra liga). El total sí coincide (3,9 vs ≈3,85); el reparto no |
| 2 | Qué se juega y ritmo | Fase de liga jornada 6/8: Leverkusen 4º (12 pts, UEL 10-1), Besiktas 7º (10 pts, 13-9); ambos en zona de octavos. `necesita_ganar` del Besiktas sale de una regla de posición (a ≤3,5 puestos del corte), **no es un dato de la fuente** (así lo dice la nota). `decisivo`: no, `derbi`: no | **Mixto.** Ambos con algo en juego pero ninguno decisivo (no aplica «primeros tiempos cerrados» fuerte). La bandera «Besiktas necesita ganar → se abre el 2T» es débil (derivada). Sin datos de goles por tiempo |
| 3 | Bajas y once | Oficial 14:12: Leverkusen 4-2-3-1 con Schick de 9, Doué y Badé entran, Quansah/Gutiérrez/Diaby/Tillman al banco, sin Andrich. Besiktas 4-3-3 con Oh de 9, Poku, Trossard, Kökçü, Miretti; sin Vlahović, Murillo, Agbadou; sale Ndidi (sin pivote) | **A favor de goles Más / ambos marcan:** zaga local rotada y Besiktas con mediocampo más creativo y sin pivote defensivo. **A favor del Leverkusen** en calidad ofensiva (Schick). **En contra** de «Besiktas marca mucho»: pierde a Vlahović (su 9 titular habitual; no está en la ficha cuánto aportaba). Las cuotas de goles bajaron hoy (Más 3,5 2,00→1,82; Más 4,5 3,20→2,80): el mercado ya lee esto |
| 4 | Alertas del modelo | `alertas`: [] (lista vacía); `historial_vs_mercado`: vacío. **Pero** `lambdas_mercado` = 2,40/1,13 y `medias` del modelo = las de Betano (total 3,53 vs 3,54): el modelo está calibrado a la cuota y no aporta información independiente | **Sin alerta, sin valor añadido.** No se usa el modelo como argumento a favor de ninguna línea. Además `p` es del 9-dic: el mercado se movió (p Más 3,5 modelo 0,473 vs mercado fresco 0,524) |
| 5 | Ambos marcan | Sí @1,47 (<1,50). Marcaron los dos: Leverkusen 6 de 10, Besiktas 7 de 10; directos: sin dato. Ficha: no cumple. Contexto: Besiktas marcó en 9 de 10; Leverkusen concedió en 8 de 10 | **Mixto.** Sí 0,636 sin margen (modelo 0,627). Besiktas marca casi siempre (9 de 10 con ≥1 gol; Leverkusen concede en 8 de 10), pero «marcaron los dos» solo se dio 6 de 10 en el Leverkusen: no llega al 7. El Sí no entra en BB (1,47 < 1,50); «Leverkusen y Sí» 2,30 sí |
| 6 | Resultado / doble oportunidad | 1 @1,45 · X @5,10 · 2 @6,00 → sin margen 0,655 / 0,186 / 0,158 (modelo 0,667 / 0,187 / 0,146 con cuotas del 9-dic). Ficha: «1» Leverkusen ganó 6 de 10 y Besiktas perdió solo 2 de 10 (no cumple); X2 Leverkusen no ganó 4 de 10, Besiktas no perdió 8 (no cumple); 12: 9 y 7 (cumple, cuota 1,17). Previa Flashscore (tipster sin verificar, sin cuota): «Besiktas o empate (X2)» | **En contra del X2 y del 2** (el mercado le da 34 % a X2; cuota 2,80 → p·cuota−1 ≈ −0,04). **A favor suave del 1** (favorito, local, calidad), pero cuota 1,45 < 1,50 y sin «cumple». La previa contradice mercado y modelo; no hay cuota ni datos para respaldarla |
| 7 | Descanso/final y 1T/2T | Betano los ofrece. Ficha: «sin estadística por tiempo en la muestra». Solo modelo (calibrado al mercado) y mercado | **Sin dato** de regularidad. Solo precio: 1T Leverkusen 1,87 (sin margen 0,49), 1T X 2,80 (0,33), 1T Besiktas 5,10; 1T Más 1,5 @1,90 / Menos @1,88 (0,50/0,50); 2T Más 1,5 @1,53 (0,62) |
| 8 | Hándicap | Catálogo 1410: sin selecciones. Informe (9-dic, no vigente): Lev −1 @2,20; Lev −1,5 @2,22; Besiktas +1,5 @1,70 | **Sin cuota vigente.** Releer antes de usarlo |

## Tabla de líneas con cuota ≥ 1,50 (cuotas del catálogo 14:07; 1,50 justo cuenta)
Convención: «L/V» = X de 10 de Leverkusen / Besiktas. Para líneas de **total**, L y V son en cuántos de sus últimos 10 partidos el marcador total pasó la línea; para línea de un equipo, L/V = goles del propio equipo o goles que concede el otro (ver `registro/lineas.csv`: `reg_local`/`reg_visitante`). Esperado de la ficha: total 3,9, Leverkusen 1,9, Besiktas 2,0. `p mod` = informe (cuotas del 9-dic, no actualizado), `p sm` = probabilidad implícita sin margen con las cuotas frescas, `EV` = p sm × cuota − 1 (informativo). Muestra: n = 10 por equipo; **n pequeño y sin ajuste por rival**.

### Goles totales
| Selección | Cuota | Esperado / colchón | L/V | Cumple | p mod | p sm | EV (p sm) | Veredicto |
|---|---|---|---|---|---|---|---|---|
| Más 3,5 | 1,82 | 3,9 / +0,4 | 5 / 5 | no | 0,473 | 0,524 | −0,05 | **Moneda al aire**; único goles-Más ≥1,50 con colchón positivo y guion «abierto» (42 % del modelo) a favor; sin 7 de 10. Pata de apoyo, no pilar |
| Menos 3,5 | 2,00 | 3,9 / −0,4 | 5 / 5 | no | 0,527 | 0,476 | −0,05 | En contra: colchón negativo, el mercado se movió hacia Más |
| Más 4,5 | 2,80 | 3,9 / −0,6 | 3 / 3 | no | 0,277 | 0,340 | −0,05 | No: colchón negativo y 3 de 10 |
| Más 5,5 | 4,65 | 3,9 / −1,6 | 3 / 2 | no | 0,141 | ≈0,21 | −0,03 | No |
| Menos 2,5 | 3,30 | 3,9 / −1,4 | 2 / 3 | no | 0,309 | 0,289 | −0,05 | No |
| Menos 1,5 | 6,90 | 3,9 / −2,4 | 1 / 0 | no | 0,128 | ≈0,13 | −0,07 | No |
Debajo de 1,50 (solo informativo, no pueden ser pata del BB): Más 1,5 @1,10 (9/10 cumple), **Más 2,5 @1,34 (8 / 7, cumple, colchón +1,4, p sm 0,711)**, Menos 4,5 @1,44 (7 / 7, cumple, +0,6, p sm 0,660), Menos 5,5 @1,20 (7 / 8 cumple).

### Goles por equipo
| Selección | Cuota | Esperado / colchón | L/V | Cumple | p mod | p sm | EV | Veredicto |
|---|---|---|---|---|---|---|---|---|
| Leverkusen Más 2,5 | 1,95 | 1,9 / −0,6 | 4 / 1 | no | 0,430 | 0,480 | −0,06 | No: ficha 1,9 vs mercado 2,4; Besiktas concede ≥3 solo 1 de 10 |
| Leverkusen Menos 2,5 | 1,80 | 1,9 / +0,6 | 6 / 9 | no | 0,570 | 0,520 | −0,07 | **No recomendada:** 6 de 10 no llega, el mercado espera 2,4 al favorito, el once trae a Schick, y el guion es abierto; el pool del BB la usa pero va contra el guion |
| Leverkusen Más 3,5 | 3,35 | 1,9 / −1,6 | 2 / 0 | no | 0,209 | 0,28 | −0,07 | No |
| Leverkusen Menos 1,5 | 3,20 | 1,9 / −0,4 | 2 / 4 | no | 0,296 | ≈0,29 | −0,07 | No |
| Besiktas Más 1,5 | 2,62 | 2,0 / +0,5 | 4 / 8 | no | 0,322 | 0,356 | −0,07 | No: Leverkusen concede ≥2 solo 4 de 10; ficha 2,0 vs mercado 1,13; falta Vlahović |
| Besiktas Menos 0,5 | 2,92 | 2,0 / −1,5 | 2 / 1 | no | 0,320 | ≈0,32 | −0,06 | No |
Debajo de 1,50: Besiktas Más 0,5 @1,37 (8 / 9 cumple, +1,5, p sm 0,68), Leverkusen Más 1,5 @1,32 (8 / 6 no), Besiktas Menos 1,5 @1,45 (6 / 2 no), Leverkusen Más 0,5 @1,06.
Regla del usuario: no se incluye pata de gol/resultado del equipo débil sin respaldo; Besiktas Más 1,5 y Besiktas ganar/X2 no lo tienen (ni 7 de 10, ni modelo independiente, ni once).

### 1T y 2T (sin estadística por tiempo: solo modelo y mercado)
| Selección | Cuota | p mod | p sm | EV (p sm) | Veredicto |
|---|---|---|---|---|---|
| 1T Más 1,5 | 1,90 | 0,461 (cuota 9-dic 2,05) | 0,497 | −0,06 | Sin regularidad. Solo precio |
| 1T Menos 1,5 | 1,88 | 0,539 | 0,503 | −0,05 | Idem |
| 1T Más 2,5 | 3,65 | 0,207 | ≈0,25 | −0,08 | No |
| 1T Menos 0,5 (0-0 al descanso) | 4,35 | 0,213 | 0,22 | −0,05 | No |
| 2T Más 1,5 | 1,53 | 0,593 | 0,618 | −0,05 | Sin regularidad; coherente con total ≈3,9 y con el 2T más goleador (2T 1,9–2,0 vs 1T 1,5–1,6 del modelo) |
| 2T Menos 2,5 | 1,50 | 0,686 | 0,630 | −0,06 | Sin regularidad |
| 2T Menos 1,5 | 2,47 | 0,407 | 0,405 | −0,05 | Sin regularidad |
| 2T Más 2,5 | 2,55 | 0,314 | 0,370 | −0,06 | Sin regularidad |
| Leverkusen 1T Más 1,5 / Menos 0,5 | 2,82 / 2,80 | sin p | ≈0,34 | — | Sin ficha ni modelo para el 1T por equipo |
| Besiktas 1T Menos 0,5 / Más 0,5 | 1,62 / 2,22 | sin p | ≈0,57 / ≈0,42 | — | Idem |
| Leverkusen 2T Más 1,5 / Menos 1,5 | 2,15 / 1,65 | sin p | ≈0,44 / ≈0,57 | — | Idem |
| Besiktas 2T Más 0,5 / Menos 0,5 | 1,90 / 1,85 | sin p | ≈0,49 / ≈0,51 | — | Idem |
(«≈» = 1/cuota normalizada con el margen del par; para 1T/2T por equipo el modelo no devolvió líneas.)

### Resultado, doble oportunidad, ambos marcan, descanso/final y combos
| Selección | Cuota | L/V (ficha) | Cumple | p mod | p sm | EV (p sm) | Veredicto |
|---|---|---|---|---|---|---|---|
| X (empate) | 5,10 | 1 / 3 | no | 0,186 | 0,186 | −0,05 | No: 1 de 10 el Leverkusen |
| 2 (Besiktas) | 6,00 | 3 / 5 | no | 0,156 | 0,158 | −0,05 | No: sin respaldo (regla del equipo débil) |
| X2 | 2,80 | 4 / 8 | no | 0,342 | 0,345 | −0,03 | No: previa de Flashscore sin verificar contra mercado/ficha, Leverkusen no gana solo 4 de 10 |
| Ambos marcan No | 2,57 | 4 / 3 | no | 0,373 | 0,364 | −0,06 | No |
| Resultado 1T: Leverkusen | 1,87 | — | sin dato | 0,495 | 0,492 | −0,08 | Solo precio; la ventaja del favorito al descanso es moneda al aire |
| Resultado 1T: X | 2,80 | — | sin dato | 0,346 | 0,328 | −0,08 | Idem |
| Descanso/final Leverkusen/Leverkusen | 2,07 | — | sin dato | 0,435 | ≈0,46 | −0,05 | Solo precio; Leverkusen gana y va ganando al descanso: ambas cosas pesan |
| Descanso/final X/Leverkusen | 4,60 | — | sin dato | 0,186 | ≈0,19 | −0,15 | No |
| Hándicap | — | — | — | — | — | — | Sin selecciones en 1410 |
| Leverkusen y Más 1,5 | 1,53 | combos: sin ficha | sin dato | sin p | ≈0,61 (estimada: 1/1,53 con margen ≈7 %) | — | **El mejor combo del bloque:** es el 1 con ≥2 goles (cae solo con 1-0 o empate/derrota). Depende de resultado (6/2 de 10) |
| Leverkusen y Más 2,5 | 1,75 | idem | sin dato | sin p | ≈0,53 | — | Moderado; exige gol del Besiktas o 3 del Leverkusen |
| Leverkusen y Más 3,5 | 2,40 | idem | sin dato | sin p | ≈0,39 | — | No |
| Leverkusen / Ambos marcan Sí | 2,30 | idem | sin dato | sin p | ≈0,41 | — | Posible pata de guion «abierto»; mezcla resultado y BTTS (6 de 10 + 7 de 10, no cumplen) |
Debajo de 1,50 y sin entrar al BB: 1 @1,45 (L 6 / V 2 de 10, p sm 0,655), 1X @1,15, 12 @1,17 (9 / 7, cumple), Ambos marcan Sí @1,47 (6 / 7, no cumple, p sm 0,636).
Los combos «resultado + goles/BTTS» no están en el modelo ni en la ficha: sus p son mi estimación desde la cuota, no una medición.

## Contexto, guion y once (resumen)
- **A favor de goles:** zaga local rotada (Quansah, Gutiérrez fuera), Besiktas sin pivote (sin Ndidi), árbitro con 9 penales en sus últimos 20 (Schnyder, ValueStats; es el dato de penales, que suman goles), mercado que subió goles durante el día, modelo asigna 42 % al guion «abierto (ambos marcan y 3+ goles)».
- **En contra / cuidado:** Besiktas sin Vlahović; Leverkusen 10-1 en la liga de Europa (en 5 partidos), así que el 0 atrás del favorito es plausible y el gol del Besiktas no está asegurado (ambos marcan 6 de 10 en el Leverkusen); la ficha no separa local/visitante ni ajusta por rival.
- **Límites:** 0 directos; sin goles por tiempo; modelo calibrado al mercado del 9-dic; `necesita_ganar` del Besiktas es mi lectura de la tabla; hándicap sin cuotas vigentes; combos resultado+goles sin p del modelo.

## Predicción comprobable para el `guion` (solo mercados con cuota directa ≥ 1,35; el guion actual solo dice «Menos 4,5 @1,35», ahora 1,44)
1. **Leverkusen gana en los 90'** (1 @1,45; p sm 0,655).
2. **Besiktas marca al menos 1** (Más 0,5 @1,37; Besiktas marca en 9 de 10 + Leverkusen concede en 8 de 10; ambos 'cumple' pero cuota 1,37 < 1,50).
3. **Total ≥ 3 goles** (Más 2,5 @1,34, queda 0,01 por debajo del 1,35 de la regla; ficha 8 / 7 de 10, p sm 0,711) y **≤ 4 goles** (Menos 4,5 @1,44, 7 / 7).
Lectura: «favorito local gana con gol visitante, 3–4 goles» (probabilidad del marcador 3-4 goles ≈ 0,37; no es una apuesta, es el guion a medir).

## Para el BB Boost (solo goles/resultado)
- Ninguna línea de este bloque cumple a la vez cuota ≥1,50 y 7 de 10 en ambos equipos. Si el combo necesita una pata de goles: **Más 3,5 @1,82** (colchón +0,4, 5 y 5 de 10, p sm 0,52) o **Leverkusen y Más 1,5 @1,53** (p estimada ≈0,61, depende del 1) o **2T Más 1,5 @1,53** (p sm 0,62, sin regularidad). No usar Leverkusen Menos 2,5 ni nada del Besiktas ganar/X2/Más 1,5.
- Coherencia de guion: Más 3,5 / Leverkusen y Más 1,5 son compatibles con «Besiktas Más remates / tiros al arco», porque el partido abierto da más tiros a los dos; Leverkusen Menos 2,5 no (es el guion contrario) y las patas de remates/tiros del Besiktas pierden sentido si el Leverkusen gana por goleada temprana.
- Cuotas frescas movieron los goles hacia arriba (≈ −9 % en el precio de Más 3,5 desde ayer): si se arma con `mc-leg`, comprobar que las patas sigan ≥1,50.
