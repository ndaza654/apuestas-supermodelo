# Atlético Nacional – Once Caldas · Goles y resultado (agente goles-resultado)
Hecho 9-dic-2026 ~17:45 Bogotá. Partido 19:30 Bogotá, Primera A cuadrangular A, fecha 6 (Nacional 1.º 40 pts necesita ganar; Caldas 5.º 33 pts).

## Enfoque de mercados
Betano ofrece en este partido SOLO goles (total, por equipo, 1T, 2T, 1T/2T por equipo), resultado (1X2, doble oportunidad, 1T, hándicap vacío), ambos marcan, HT/FT, resultado+Más/Menos 2.5/3.5, resultado+ambos marcan y córners. No hay tarjetas, remates ni jugadores con línea (anotador sin líneas leídas). Para un Bet Builder de goles/resultado el problema es que las patas sostenidas por los datos son **de pocos goles y parejo**, mientras que el precio y el modelo ponen a Nacional como favorito claro; y esas patas están muy anidadas entre sí (el precio BB se comprime).

## Qué se leyó (y qué no)
- Cuotas: `bb/catalogo_col_1730.json`, leído 9-dic 17:20 Bogotá (22:20Z). **La ficha y el informe del modelo usan cuotas de la noche del 8-dic (~21:18 Bogotá)**: las cuotas de abajo son las del catálogo; los X de 10 salen de la ficha (Sofascore, `sofascore/…json` series gf-gc; recalculadas por mí desde las series).
- Onces: probables (Sofascore 9-dic ~17:33, `confirmed=false`), sin oficial (sale ~18:30). Releer antes de enviar.
- No hay goles por tiempo en la ficha (solo stats por tiempo de remates/xG): 1T/2T = solo modelo y mercado.
- No hay historial de jugadores de Nacional (`jugadores_sofascore` vacío): **no sé si la baja de Morelos/Cardona/Campuzano/Cabrera ya estaba en los últimos 10**, así que no puedo decir si el 1,4 de goles a favor ya la refleja.
- Previa de Flashscore: este partido no tiene Preview. Árbitro Ulloa (ValueStats): 7 penales en 20 partidos (0,35 por partido), 4,65 amarillas, 0,30 rojas.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
1. **Esperado de goles por equipo.** Dato: Nacional 1,2 (1,4 a favor propio / 1,3 concede Caldas), Caldas 1,1 (0,9 / 1,0), total 2,3 (ficha). Modelo/mercado: λ 1,82 – 0,92, total 2,67–2,74. Origen: ficha (usuario). **En contra de «Más»/neutral para «Menos 2.5»**: la ficha está 0,2 por debajo de 2,5 pero el mercado espera 2,74; los datos están más cerrados que el precio. Equipo desigual (sumar esperados): no aplica, la ficha los ve parejos (1,2 vs 1,1) y el mercado no (1,82 vs 0,92).
2. **Qué se juega y ritmo.** Dato: Nacional necesita ganar (regla por tabla, no leído de prensa), local; Caldas 5.º, no necesita. `decisivo: false`, `derbi: false`, importancia alta. Origen: tipster sin verificar (necesita ganar → 2T abierto; decisivo → primeros tiempos cerrados). **Mixto**: a favor de que se abra el 2T (en contra de Menos 2.5 y de 2T Menos 1.5); el factor «partido decisivo → 1T cerrado» que imprime `contexto/…json` contradice la nota (`decisivo: false`), lo trato como débil. En los 4 cruces de las últimas 5 semanas (10, 14, 17 y 21-nov) todo fue empate (1-1, 1-1, 2-2, 0-0): a favor de empate/pocos goles. Racha de Nacional: últimos 5 = 1G 3E 1P, 5 GF 5 GC; totales de los últimos 3 = 2,0 contra 2,7 de media (a favor de Menos).
3. **Bajas y once.** Nacional (4-2-3-1 probable): sin Morelos (9 de referencia), Cardona y Campuzano (creativo/recuperador) y E. Cabrera; Rengifo de 9 móvil con James, Sarmiento y M. Moreno. Caldas completo, 4-2-3-1 compacto con Barrios/Quiñones al contraataque. Efecto en el guion de gol: **a favor de Nacional marca menos** (más circulación y bandas que área, sin goleador puro: Menos 1.5 de Nacional, Menos 2.5 total, BTTS No de lado de Nacional) y **en contra de Nacional gana** y de «Nacional Más 1.5». Neutro para Caldas (sin cambios; Caldas con pegada de contragolpe: BTTS Sí sigue viva si se adelanta). Sin dato: si las bajas ya pesaban en los últimos 10.
4. **Alertas del modelo.** `alertas`: 3, todas de **córners** («equipo con más córners» 24 y 23 pts, y 16 pts en combinados con córners de Caldas). **Ninguna toca goles ni resultado.** Pero el modelo no es independiente: sus λ salen del mercado de la noche del 8-dic (`lambdas_mercado` 1,82-0,92) y sus p de goles/resultado coinciden con `p_mercado` a 1–2 puntos. No lo uso como argumento a favor de ninguna línea; sirve para ver el precio sin margen. `historial_vs_mercado` vacío (sin historial de calibración).
5. **Ambos marcan.** Dato: Nacional 8 de 10 con BTTS Sí, Caldas 4 de 10; directos 3 de 6 (Sí) y 3 de 6 (No). Cuota Sí 1,78 / No 1,93. **No cumple** (Caldas 4). A favor de Sí: Nacional casi siempre vive partidos con gol de los dos (y los 3 de los últimos 4 cruces). En contra de Sí: Caldas marca solo en 6 de 10 y Nacional sin 9 y sin creadores; en contra de No: Nacional 2 de 10 y Caldas 6 de 10. Sin dato claro; **no hay lado con regularidad**.
6. **Resultado / doble oportunidad.** Nacional ganó 2 de 10, empató 7, perdió 1 («1»: 2/10; Caldas perdió 3/10; directos 1/6). Caldas ganó 3, empató 4, perdió 3. «X»: Nacional 7/10, Caldas 4/10, directos 4/6 → no cumple. **X2 (Caldas o empate): Nacional no ganó 8/10, Caldas no perdió 7/10, directos 5/6 → cumple.** 1X: 9/7 (cuota 1,21, bajo 1,50). Contexto: necesita ganar, local, posesión 62,8 % y xG 1,5 vs 0,9 (a favor de «gana Nacional»); la conversión en empates y la baja de delanteros lo frenan. **Regla BB: patas «equipo débil o empate» 0 de 5 (Once Caldas o empate / Cali o empate…)**: X2 es del lado débil y por regla quedaría fuera aunque cumpla el 7 de 10 y el contexto (necesita ganar) lo contradiga.
7. **Descanso/final y 1T/2T.** Solo modelo y mercado (sin goles por tiempo). Modelo: 1T Empate .43 (mercado sin margen .415), 1T Nacional .41 (.393), 2T Menos 1.5 .555 (.543). Datos por tiempo disponibles solo de xG: 1T = 43–44 % del xG total del partido (Nacional 0,72 a favor en 1T de 1,57 total; Caldas 0,52 de 1,24), sin goles → no hay «X de 10» por tiempo. HT/FT: margen alto (≈ −19 % de EV sobre la probabilidad normalizada).
8. **Hándicap / asiáticas.** Hándicap Betano (europeo) sin selecciones en el catálogo (`Hándicap Resultado del Partido` vacío). Líneas asiáticas del catálogo: ninguna (solo x,5 y enteras de goles de los mercados; enteras sin media pegada: ninguna).

## Cuotas y p (catálogo 17:20) · «p mercado» = implícita normalizando el margen; EV = p·cuota − 1
| Línea | Cuota | Esperado / colchón (ficha) | Nacional X de 10 | Caldas X de 10 | Directos | Cumple | p modelo* | p mercado | EV modelo* | EV mercado |
|---|---|---|---|---|---|---|---|---|---|---|
| Total Más 0.5 | 1,06 | 2,3 / +1,8 | 9 | 9 | 5/6 | sí | .934 | .936 | — | — |
| Total Más 1.5 | 1,28 | / +0,8 | 9 | 6 | 4/6 | no | .737 | .724 | −5,6 % | −7,3 % |
| Total Menos 1.5 | 3,35 | / −0,8 | 1 | 4 | 2/6 | no | .263 | .276 | | |
| **Total Menos 2.5** | **1,87** | / +0,2 | **7** | **7** | 5/6 | **sí** | .503 | .495 | −6,0 % | −7,4 % |
| Total Más 2.5 | 1,83 | / −0,2 | 3 | 3 | 1/6 | no | .497 | .505 | −9,0 % | −7,6 % |
| Total Menos 3.5 | 1,35 | / +1,2 | 7 | 9 | 5/6 | sí | .730 | .686 | −1,5 % | −7,4 % |
| Total Más 3.5 | 2,95 | / −1,2 | 3 | 1 | 1/6 | no | .270 | .314 | | |
| Total Menos 4.5 / 5.5 / 6.5 | 1,13 / 1,04 / 1,015 | +2,2 / +3,2 | 9 / 9 | 10 / 10 | 6/6 | sí | | | cuotas < 1,50 | |
| Total Más 4.5 / 5.5 / 6.5 | 5,10 / 8,25 / 10,75 | | 1 / 1 | 0 / 0 | 0/6 | no | | | | |
| Nacional Más 0.5 | 1,17 | +0,7 | 8 | 7 | 4/6 | sí | .837 | | cuota < 1,50 | |
| Nacional Más 1.5 | 1,80 | −0,3 | 3 | 2 | 2/6 | no | .534 | .520 | | |
| **Nacional Menos 1.5** | **1,95** | +0,3 | **7** | **8** | 4/6 | **sí** | .466 | .480 | −9,1 % | −6,4 % |
| Nacional Más 2.5 / Menos 2.5 | 3,40 / 1,29 | −1,3 / +1,3 | 2 / 8 | 1 / 9 | 0/6 / 6/6 | no / sí | .252 / .748 | | Menos 2.5 < 1,50 | |
| Nacional Más 3.5 / 4.5 | 6,70 / 11,00 | | 1 / | 0 / | 0/6 | no | | | | |
| Caldas Más 0.5 | 1,53 | +0,6 | 9 | 6 | 4/6 | no | .594 | .611 | −9,1 % | −6,5 % |
| Caldas Menos 0.5 | 2,40 | −0,6 | 1 | 4 | 2/6 | no | .406 | .389 | | |
| Caldas Más 1.5 / Menos 1.5 | 3,40 / 1,29 | −0,4 / +0,4 | 3 / 7 | 3 / 7 | 1/6 / 5/6 | no / sí | .221 / .779 | | Menos 1.5 < 1,50 | |
| Caldas Más 2.5 / Menos 2.5 / 3.5 | 7,90 / 1,06 / 1,01 | | | | | | | | | |
| Ambos marcan Sí | 1,78 | — | 8 | 4 | 3/6 | no | .499 | .520 | −11,2 % | −7,4 % |
| Ambos marcan No | 1,93 | — | 2 | 6 | 3/6 | no | .501 | .480 | −3,3 % | −7,4 % |
| 1 (Nacional gana) | 1,75 | — | 2 | 3 | 1/6 | no | .596 | .544 | **+4,3 %** | −4,8 % |
| X | 3,75 | — | 7 | 4 | 4/6 | no | .227 | .254 | −15,0 % | −4,7 % |
| 2 (Caldas gana) | 4,70 | — | 1 | 3 | 1/6 | no | .178 | .202 | | |
| 1X | 1,21 | — | 9 | 7 | 5/6 | sí | .822 | .788 | cuota < 1,50 | |
| **X2 (Caldas o empate)** | **2,10** | — | **8** | **7** | **5/6** | **sí** | .404 | .454 | −15,1 % | −4,7 % |
| 12 (no hay empate) | 1,26 | — | 3 | 6 | 2/6 | no | .773 | .758 | cuota < 1,50 | |

\* El modelo (`p_resultado` .599 / .229 / .172) se corrió con las cuotas del 8-dic (Nacional 1,67, X 3,90, Caldas 5,10). Hoy Betano pagó 1,75 / 3,75 / 4,70 (sin margen: 54,4 / 25,4 / 20,2 %): el mercado se movió de 58,2 % a 54,4 % para Nacional, hacia Caldas y el empate, y el modelo no lo vio. El EV del modelo sobre las cuotas de hoy está inflado en «Nacional gana» (+4,3 %) por esa diferencia; con la p del mercado actual da −4,8 %. Sin margen explícito del modelo, no lo uso a favor.

### Solo modelo y mercado (sin X de 10 por tiempo)
| Mercado | Selección | Cuota 17:20 | p modelo* | p mercado | EV modelo* / mercado |
|---|---|---|---|---|---|
| 1T total | Más 0.5 / Menos 0.5 | 1,39 / 2,80 | .675 / .325 | .668 / .332 | / |
| 1T total | Menos 1.5 / Más 1.5 | 1,42 / 2,65 | .684 / .316 | .651 / .349 | / |
| 1T Nacional / Caldas | Más 0.5 | 1,75 / 2,57 | — | .531 / .361 | sin p del modelo |
| 1T resultado | Nacional / Empate / Caldas | 2,30 / 2,18 / 4,70 | .410 / .430 / .159 | .393 / .415 / .192 | 1T Empate −6,2 % / −9,5 % |
| 2T total | Más 0.5 / Menos 1.5 / Más 1.5 | 1,23 / 1,70 / 2,02 | .781 / .555 / .445 | .751 / .543 / .457 | 2T Menos 1.5 −5,6 % / −7,7 % |
| 2T Nacional | Más 0.5 / Menos 0.5 | 1,50 / 2,40 | — | .615 / .385 | |
| 2T Caldas | Más 0.5 / Menos 0.5 | 2,15 / 1,62 | — | .430 / .570 | |
| Ambos marcan 1T | Sí / No | 4,10 / 1,20 | — | | |
| HT/FT | Nac/Nac 2,62 · X/Nac 4,35 · X/X 5,30 · Nac/X 14,50 · X/Cal 9,25 | | .355 / .209 / .142 / .043 / .078 | .307 / .185 / .152 / .055 / .087 | Nac/Nac −7,1 % / −19,6 % |
| HT/FT doble oportunidad | N-o-X/N-o-X 1,34 · N-o-X/12 1,57 · N-o-X/Cal-o-X 3,10 | | | | |
| Resultado + Más/Menos 2.5 | N y Menos 4,00 · N y Más 2,65 · X y Menos 4,50 · Cal y Menos 8,75 | | | N y Menos .212 · N y Más .320 · X y Menos .188 · Cal y Menos .097 | |
| Resultado + Más/Menos 3.5 | N y Menos 2,42 · N y Más 4,65 · X y Menos 4,50 | | | N y Menos .351 · N y Más .183 · X y Menos .189 | |
| Resultado / ambos | N-No 2,90 · N-Sí 3,55 · X-Sí 4,65 · X-No 7,50 · Cal-Sí 8,25 · Cal-No 7,90 | | | .282 · .230 · .176 · .109 · .099 · .104 | |
| Primer gol | Nacional 1,57 · Caldas 2,70 · Sin goles 7,50 | | | | |
Lectura rápida del mercado: «Nacional y Más 2.5» (32 %) pesa más que «Nacional y Menos 2.5» (21 %): el precio imagina a Nacional ganando con goles; los datos del equipo muestran lo contrario (sus 2 victorias recientes fueron 3-1 y 4-3, y las otras 8 veces empató o perdió con 0–2 goles).

## Las 6 mejores patas para un BB (cuota ≥ 1,50, familia goles/resultado; orden por respaldo de datos + contexto)
| # | Pata | Cuota | X de 10 N / C · directos | p modelo* / mercado | Contexto a favor | Contexto en contra | Efecto del once | Regla BB |
|---|---|---|---|---|---|---|---|---|
| 1 | Total Menos 2.5 | 1,87 | 7 / 7 · 5/6 | .503 / .495 | cruces recientes 1-1, 1-1, 2-2, 0-0 (media 2,0); Nacional bajando (2,0 en 3) | necesita ganar → 2T abierto; mercado espera 2,74 | sin Morelos/Cardona/Campuzano: menos área → a favor | cumple; familia con 71 % en tus boletos para «Más», no para Menos |
| 2 | Nacional Menos 1.5 | 1,95 | 7 / 8 · 4/6 | .466 / .480 | Caldas concede ≥2 solo 2 de 10; Nacional marca ≥2 solo 3 de 10 | Nacional local, 62,8 % posesión, xG 1,5 | sin 9 puro y sin creador: a favor | cumple; es pata del favorito (permitida) |
| 3 | Gana Nacional | 1,75 | 2 / 3 · 1/6 | .596 / .544 | necesita ganar, local, posesión y xG | 7 empates en 10, cruces empatados, sin Morelos | en contra | no cumple; no es pata del débil. Usar solo si el once oficial da refuerzos; la regularidad la contradice |
| 4 | Ambos marcan Sí | 1,78 | 8 / 4 · 3/6 | .499 / .520 | Nacional casi siempre con gol de ambos; 3 de los últimos 4 cruces | Caldas marca 6/10; sin 9 en Nacional | en contra leve | no cumple (Caldas 4); contradice Menos 2.5 salvo 1-1 |
| 5 | Doble X2 (Caldas o empate) | 2,10 | 8 / 7 · 5/6 | .404 / .454 | empates, cruces, falta de gol de Nacional | Nacional necesita ganar y es local | a favor del X2 | cumple, pero **lado débil: regla 0 de 5**; por regla, fuera |
| 6 | 1T Empate | 2,18 | sin dato por tiempo | .430 / .415 | 1T cerrado (tipster), 1T = 44 % del xG, 7 empates | si Nacional marca pronto | sin 9: a favor | solo modelo y mercado, sin X de 10 |
Alternativas a vigilar: Empate 3,75 (7/10 N, 4/10 C, 4/6 directos, no cumple; el modelo da .227 contra .254 del mercado y la serie dice más), Empate y Menos 2.5 4,50 (N 6/10, C 3/10, directos 3/6), 2T Menos 1.5 1,70 (contradice «2T abierto»), Menos 3.5 1,35 (cumple 7/9, bajo 1,50: ya es el guion previo).

## Compatibilidad entre patas (X de 10 conjunto Nacional / Caldas · directos)
Convención de `bb_conjunto.py` (pata de equipo «a favor» en su serie y «en contra» en la del otro). Calculado con las series de goles de la ficha; `bb_conjunto.py` no cubre resultado ni BTTS, así que usé el mismo método.
- Menos 2.5 + Nacional Menos 1.5 → **7 / 7 · 4/6** (casi la misma pata: solo cambia cuando Caldas mete 2 y Nacional 0 o 1); el precio BB se comprime.
- Menos 2.5 + X2 → 7 / 5 · 4/6 · con Nacional Menos 1.5: 7 / 5 · 4/6. Escenarios que cubre: 0-0, 1-1, 0-1, 0-2 (p mercado ≈ 28,5 % = Empate y Menos 2.5 .188 + Caldas y Menos 2.5 .097). Precio justo ≈ 3,5; **con el margen del BB lo normal es 3,0–3,4 aunque el producto de cuotas sea 7,7**: no llega a 5,00 con solo estas patas.
- Menos 2.5 + BTTS Sí → 5 / 2 · 2/6 = solo 1-1 (marcador 1-1 a 7,00, ≈ 13 %). BTTS Sí + Menos 3.5 → 5 / 3 · 2/6. Anida el empate.
- Gana Nacional + Menos 2.5 (solo 1-0 o 2-0) → 0 / 2 · 1/6; Gana Nacional + BTTS No → 0 / 3 · 1/6. **La combinación contradice las dos últimas semanas**: Nacional ganó 2 de 10 y ambas victorias tuvieron 4+ goles.
- Gana Nacional + Más 2.5 + BTTS Sí (2-1, 3-1, 3-2…) → 2 / 0 · 0/6: contra Más 2.5 3 de 10 en ambos.
- Empate + Menos 2.5 → 6 / 3 · 3/6; Empate + BTTS Sí → 6 / 3 · 3/6.
- X2 + BTTS No → 2 / 3 · 2/6: incompatible (necesita 0-0, 0-1, 0-2…).
Combinaciones coherentes entre sí: {Menos 2.5, Nacional Menos 1.5, X2, Empate, Empate y Menos 2.5, 1T Empate}. Coherentes en el otro sentido (Nacional gana con goles): {Gana Nacional, Más 2.5, BTTS Sí, Nacional Más 1.5}: ninguna cumple el 7 de 10.
**Consecuencia para el BB Boost (3 patas, cada una ≥1,50, total real ≥5,00):** con goles/resultado solos, la historia que respaldan los datos (parejo, pocos goles) es una sola pata repetida tres veces y el precio real cae por debajo de 5,00; para llegar a 5,00 hay que sumar una pata de otra familia (córners) o incluir una pata contra los datos (Nacional gana). Hay que leer el precio real con `mc-leg`; yo no lo leí. Mejor ensayo para precio real: {Menos 2.5, Nacional Menos 1.5, + córners Más 8.5 (1,50, la otra agente)}: producto 5,47, pero el par de goles está anidado, así que se espera un precio más bajo.

## Contraste cuota/modelo y tabla: lo que no se puede decir
- Sin ninguna línea con EV positivo robusto: todas las líneas de arriba tienen EV negativo a la probabilidad de mercado (−5 a −9 %: el margen de la casa). El único EV positivo (Nacional gana +4,3 %) viene de un modelo que usó la cuota del 8-dic.
- «Cumple» no separó acierto/fallo en las patas del usuario (66 % contra 67 %; CLAUDE.md): se muestra, no se promete.
- Ficha con cuotas de la noche anterior: la línea y cuota de la ficha (p. ej. Menos 2.5 @1,90, X2 @2,22) cambió; mi tabla usa las del 17:20.

## Predicción comprobable para el `guion` (a registrar antes del partido; cuotas ≥ 1,35 directas)
1. **Total de goles ≤ 2** (Menos 2.5 @1,87; X de 10: 7 y 7). Se comprueba con el marcador final de 90 min.
2. **Nacional marca como máximo 1 gol** (Menos 1.5 de Nacional @1,95; 7 y 8 de 10).
3. **Nacional no gana por 2 o más y, si no gana, no pierde de más de 1** (lectura: empate o diferencia de 1; si hay 2 goles de Nacional o 3+ totales, la lectura falla). El guion ya tiene registrado «Menos 3.5 @1,35» (7/9, ritmo cerrado): es una predicción más débil y compatible con las anteriores.
Falla si: Nacional marca 2+ goles, o hay 3+ goles, o Caldas gana por 2+.

Qué rompe la lectura: gol temprano de Nacional (el partido se abre), once oficial con alguno de los cuatro ausentes (o un delantero nuevo), gol de penal (Ulloa 0,35 penales/partido: 7 en 20).
