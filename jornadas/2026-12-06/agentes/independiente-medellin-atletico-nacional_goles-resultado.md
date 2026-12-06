# Goles y resultado — Independiente Medellín – Atlético Nacional (clásico, Grupo A, ronda 5)
Colombia Primera A, Finalización · 6-dic-2026 18:30 Bogotá · análisis escrito el 6-dic.
Cuotas: Betano, una sola lectura del 5-dic 21:52 Bogotá (2026-12-06T02:52Z), unas 20 h antes del partido; no se releyeron. Tabla leída en Sofascore el 5-dic ≈23:30. Sin alineaciones publicadas. Árbitro: ValueStats, 5-dic 22:35.
Fuentes de este archivo: ficha (`fichas/ficha_...json` y `.md`), `informes/..._resultado.json`, `contexto/`, `notas/`, `arbitros/`. No se abrieron los crudos de `betano/` ni `flashscore/`. Las cuotas salen de la ficha y de `lineas` del informe, que copian Betano.

## Enfoque de mercados
- Pesan los goles totales y por tiempo. Hay 52 líneas de goles, de 0.5 a 5.5 en el total y 0.5–2.5 en 1T y 2T. Betano ofrece también goles por equipo, 1X2, doble oportunidad, 1X2 del 1T y del 2T, «Descanso o final», descanso/final (9 combinaciones), ambos marcan Sí/No y hándicap europeo y asiático.
- El esperado es 2.6 y la línea principal 2.5, así que no hay margen por datos. La decisión la dan el contexto del clásico y quién no pierde.
- Regla del repo, equipo débil = Independiente Medellín (modelo 28 % de ganar, 2.º de grupo con GD −1). Quedan fuera como pata de BB: «Medellín gana», «Medellín o empate» @1.70, hándicap Medellín +0.5/+0.75, 1T Medellín, y «Medellín marca» @1.39. Esta última tampoco llega a 1.40.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Esperado de goles | Medellín 1.15 (1.2 a favor / 1.3 en contra), Nacional 1.45 (1.6 / 1.1), total 2.6, n 10+10. Modelo 2.51 y mercado 2.60. No es un partido muy desigual. | Sin dato a favor ni en contra: está pegado a la línea 2.5 (colchón +0.1 / −0.1) |
| 2 | Qué se juega y ritmo | Clásico. Ronda 5 del Grupo A, ambos con 6 pts y 4 PJ; Nacional 1.º (GF 5 GC 3), Medellín 2.º (GF 4 GC 5). Nota `decisivo: true`, importancia alta. Ninguno «necesita ganar» según las notas. | A favor de Menos, 1T cerrado y «sí llega tarde» (regla de tipster sin verificar). En contra: no hay ninguna presión por abrir el partido |
| 3 | Bajas y once | Sin once publicado. «Bajas: ninguna anotada» significa que no se leyó, no que no haya. Contexto: «sin datos de resultados recientes». | Sin dato (el delantero y el portero son desconocidos) |
| 4 | Alertas del modelo | `alertas` = [] y `historial_vs_mercado` = {}. Pero `p` está a menos de 2 pts de `p_mercado` en cada línea de goles y resultado, porque el modelo parte de las lambdas del mercado (1.139 / 1.448). | Sin alerta. El modelo no aporta información independiente y no se usa como argumento a favor |
| 5 | Ambos marcan | Sí @1.72: Medellín 5 de 10, Nacional 8 de 10, directos 4 de 6, no cumple (el local falla). No @2.00: 5 / 2 / 2 de 6. Medellín marcó en 9 de 10 y Nacional en 9 de 10 (suelo de cada uno en la ficha). Nacional encajó ≥1 en 8 de 10 y Medellín encajó ≥1 en 6 de 10. | A favor: Nacional 8/10 y directos 4/6. En contra: Medellín 5/10, la nota de primer tiempo cerrado, y el «Sí» depende de que marque el equipo débil |
| 6 | Resultado y doble oportunidad | Nacional no perdió en 10 de 10 (3 victorias y 7 empates) y en 6 de 6 directos (5 victorias, 1 empate). Medellín: 5 victorias, 5 derrotas, 0 empates (X cae en L 0 de 10, V 7 de 10). Directos: Medellín ganó 0 de 6. | A favor de X2 y de «Nacional no pierde». En contra de «Nacional gana» (3 de 10 partidos suyos y modelo 43 %) y del empate (Medellín 0/10 no empata) |
| 7 | Descanso/final y 1T/2T | No hay goles por tiempo en la ficha. Solo modelo y mercado: 1T 1.13 modelo / 1.11 Betano; 2T 1.38 modelo / 1.50 Betano. | Sin dato de regularidad (solo modelo y mercado) |
| 8 | Hándicap | Betano ofrece europeo (±1, ±2, ±3 con «empate» como selección) y asiático (0, ±0.25, ±0.5, ±0.75). No hay X de 10 para el hándicap en la ficha. | Sin dato propio; se lee con 1X2 y doble oportunidad |

Contexto de este partido por mercado, solo hechos leídos:
- **Árbitro Wilmar Roldán** (ValueStats, últimos 20): 4.9 amarillas y 0.55 rojas por partido, 8 penales (0.40 por partido). En 231 partidos: 4.9 amarillas y 0.32 rojas. El repo no trae la media de penales de la liga, así que no sé si 0.40 es alto. Para goles, los penales son un camino extra hacia Más/ambos marcan. Una roja antes del 70′ la pone el modelo en 19 % de los guiones.
- **Quién domina:** Nacional. Posesión 62.7 % contra 46.3 %, xG 1.4 contra 0.9, remates esperados 15.3 contra 10.6, tiros al arco 5.4 contra 3.7. El juego de Medellín es de transición, y eso ayuda a Menos si Nacional se adelanta y se encierra.
- **Dato que pesa:** Nacional jugó 7 de sus 10 últimos con exactamente 2 goles en total (1-1 en 5 de ellos). Los directos son más abiertos: 4, 3, 5, 5, 1, 0 goles, media 3.0 por partido. Los directos pesan en contra de Menos 2.5 y 2.75.

## Tabla por línea (todas las ofrecidas por la ficha con cuota ≥ 1.30; EV = p modelo × cuota − 1, informativo)
L = Medellín, V = Nacional, D = directos (n 6). Las asiáticas cuentan solo victoria completa. p mkt = probabilidad del mercado sin margen (la del informe).

| Selección | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mkt | EV |
|---|---|---|---|---|---|---|---|---|---|---|
| Goles Más 1.5 | 1.32 | 2.6 | +1.1 | 7 | 9 | 4/6 | sí | .721 | .731 | −4.9 % |
| Goles Más 2.0 | 1.50 | 2.6 | +0.6 | 6 | 3 | 4/6 | no | .637 | .648 | −4.5 % |
| Goles Más 2.25 | 1.72 | 2.6 | +0.3 | 6 | 3 | 4/6 | no | .542 | .555 | −6.8 % |
| Goles Más 2.5 | 1.93 | 2.6 | +0.1 | 6 | 3 | 4/6 | no | .468 | .481 | −9.7 % |
| Goles Menos 2.5 | 1.80 | 2.6 | −0.1 | 4 | 7 | 2/6 | no | .532 | .519 | −4.2 % |
| Goles Menos 2.75 | 1.65 | 2.6 | +0.1 | 4 | 7 | 2/6 | no | .598 | .583 | −1.3 % |
| Goles Menos 3.0 | 1.45 | 2.6 | +0.4 | 4 | 7 | 2/6 | no | .685 | .668 | −0.7 % |
| Goles Menos 3.5 | 1.31 | 2.6 | +0.9 | 8 | 7 | 3/6 | sí | .755 | .737 | −1.2 % |
| Medellín Menos 1.5 | 1.40 | 1.15 | +0.3 | 8 | 8 | 4/6 | sí | .694 | .685 | −2.9 % |
| Medellín Más 0.5 (débil, fuera) | 1.39 | 1.15 | +0.7 | 9 | 8 | 4/6 | sí | .685 | .691 | −4.7 % |
| Nacional Más 0.5 | 1.26 | 1.45 | +0.9 | 6 | 9 | 5/6 | no | .765 | .770 | −3.6 % |
| Nacional Menos 1.5 | 1.65 | 1.45 | +0.1 | 5 | 6 | 2/6 | no | .582 | .573 | −3.9 % |
| Nacional Más 1.5 | 2.15 | 1.45 | −0.1 | 5 | 4 | 4/6 | no | .418 | .427 | −10.2 % |
| Ambos marcan Sí | 1.72 | sin colchón | — | 5 | 8 | 4/6 | no | .532 | .542 | −8.5 % |
| Ambos marcan No | 2.00 | sin colchón | — | 5 | 2 | 2/6 | no | .468 | .458 | −6.4 % |
| Gana Nacional (2) | 2.22 | sin colchón | — | 5 | 3 | 5/6 | no | .433 | .433 | −3.9 % |
| Empate (X) | 3.35 | sin colchón | — | 0 | 7 | 1/6 | no | .280 | .281 | −6.1 % |
| Gana Medellín (1, débil, fuera) | 3.30 | sin colchón | — | 5 | 0 | 0/6 | no | .287 | .286 | −5.3 % |
| Nacional o empate (X2) | 1.36 | sin colchón | — | 5* | 10 | 6/6 | no (formal) | .713 | .714 | −3.0 % |
| Medellín o empate (1X, débil, fuera) | 1.70 | sin colchón | — | 5 | 7 | 1/6 | no | .567 | .567 | −3.6 % |
| No hay empate (12) | 1.31 | sin colchón | — | 10 | 3 | 5/6 | no | .720 | .719 | −5.7 % |
| Hándicap Nacional 0 (empate = devolución) | 1.60 | — | — | sin dato | sin dato | sin dato | sin dato | .607 | .607 | −2.9 % |
| Hándicap Nacional −0.25 | 1.87 | — | — | sin dato | sin dato | sin dato | sin dato | .508 | .509 | −5.0 % |
| Hándicap Nacional +0.25 | 1.44 | — | — | sin dato | sin dato | sin dato | sin dato | .671 | .672 | −3.4 % |

\* En X2 la columna L de la ficha cuenta cuántas veces Medellín perdió o empató en sus propios partidos (5 de 10). Eso mide el lado de Medellín, no el de Nacional. Por eso el «cumple» formal da no, aunque Nacional no perdió ninguno de 10.

Líneas por tiempo y descanso/final: solo modelo y mercado, sin regularidad (sin dato de goles por tiempo).

| Selección | Cuota | p modelo | p mkt | EV | Lectura |
|---|---|---|---|---|---|
| 1T Menos 1.5 | 1.39 | .692 | .692 | −3.9 % | Encaja con «primer tiempo cerrado»; cuota 1.39, un punto bajo 1.40 |
| 1T Menos 1.25 | 1.53 | .630 | .631 | −3.7 % | 1 gol en el 1T da media ganancia; 0 goles da ganancia completa |
| 1T Menos 1.0 | 1.82 | .528 | .530 | −3.9 % | 1 gol = devolución |
| 1T Más 0.5 | 1.44 | .670 | .665 | −3.6 % | |
| 1T Empate | 2.05 | .449 | .452 | −8.1 % | Sin dato por tiempo |
| 2T Menos 1.5 | 1.70 | .583 | .560 | −0.9 % | El modelo (media 1.38 de goles en el 2T) está por debajo de Betano (1.50): +2.3 pts, dentro del ruido |
| 2T Más 0.5 | 1.25 | .758 | .778 | −5.2 % | |
| 2T Empate | 2.47 | .386 | .371 | −4.6 % | |
| Descanso o final: Nacional | 1.78 | .516 | .525 | −8.2 % | |
| Descanso o final: Empate | 1.65 | .558 | .566 | −7.9 % | |
| Descanso/final Nacional/Nacional | 3.55 | .246 | .247 | −12.7 % | |
| Descanso/final Empate/Nacional | 5.20 | .164 | .163 | −14.8 % | |
| Descanso/final Empate/Empate | 4.90 | .174 | .174 | −14.8 % | |

## Modelo contra mercado
- 1X2: el modelo da Medellín 28.1 %, empate 28.3 % y Nacional 43.6 %. Betano sin margen da 28.6 %, 28.1 % y 43.3 % (el informe usa su propio método de quitar el margen; con una normalización simple salen 28.8 / 28.4 / 42.8). Diferencia ≤ 0.5 pts.
- `alertas` está vacío: no hay señal de que la simulación se aleje del mercado. Pero el modelo parte de las lambdas del mercado, así que coincidir con él no demuestra nada. No se usa como argumento a favor de ninguna línea.
- Todas las líneas de goles y resultado tienen EV entre −0.7 % y −15 %. Ninguna es positiva, y no es lo que decide.
- Tipo del partido según el informe: «Parejo · medio · caliente». Mejor guion para Menos: partido trabado. Peor guion para Más: empate (1-1, 0-0).

## Dónde queda cada línea para un BB Boost (cada pata ≥ 1.50 en el cupón, total ≥ 5.00)
- **Ninguna línea de goles o resultado con cuota ≥ 1.50 cumple 7 de 10 en ambos equipos.** Las que cumplen están por debajo de 1.50 (Más 1.5 @1.32, Menos 3.5 @1.31, Medellín Menos 1.5 @1.40) y no valen como pata del BB.
- Con tres patas de goles/resultado a unos 1.65 el producto es ≈ 4.5, y el precio real de Betano baja cuando las patas se parecen. Esta familia sirve como una pata, no como el combo.
- Sí hay contexto fuerte pero fuera de esta familia: derbi, importancia alta, Roldán con 4.9 amarillas y 0.55 rojas, y tarjetas Más 6.5 @1.70 con colchón +0.5 (Medellín 3 de 10, Nacional 6 de 10: tampoco cumple en la ficha). Lo ve el especialista de tarjetas.
- Combinaciones incoherentes que conviene evitar: Menos 2.5/2.75 con ambos marcan Sí (solo cabe el 1-1), y Nacional gana con Menos 1.5 de Nacional.

## Las 5 mejores líneas (cuota ≥ 1.50 preferida; ≥ 1.40 para marca)
1. **Goles Menos 2.75 @1.65.** Medellín 4 de 10, Nacional 7 de 10, directos 2 de 6. Esperado 2.6, colchón +0.1. p modelo .598 contra .583 del mercado. No cumple porque falla el local. Contexto: clásico decisivo, importancia alta, primer tiempo cerrado. Lo rompen: 3 o más goles. Medellín jugó 6 de 10 con 3+ y los directos promedian 3.0. Con exactamente 3 goles es media pérdida.
2. **Nacional hándicap 0 (devolución en empate) @1.60.** Sin X de 10 propio. Nacional no perdió en 10 de 10 y en 6 de 6 directos. p modelo .607. Pierde solo si Medellín gana (Medellín 5 de 10 en general, 0 de 6 en directos). Riesgo: en el cupón la devolución puede sacar la pata del BB; hay que comprobar si Betano la acepta. La alternativa con la misma idea es X2 @1.36, que queda bajo 1.50.
3. **Ambos marcan Sí @1.72.** Medellín 5 de 10, Nacional 8 de 10, directos 4 de 6. No cumple por el local. p modelo .532 contra .542 del mercado. Contexto: Nacional encaja gol en 8 de 10 y Roldán da 0.40 penales por partido. Lo rompe el 0-0 o 1-0 de un clásico decisivo, y depende de que marque el equipo débil.
4. **2T Menos 1.5 @1.70.** Solo modelo y mercado. p .583 contra .560 (sim .599). Encaja con el guion cerrado si Nacional se adelanta. Lo rompe el empate abierto y un gol de penal.
5. **1T Menos 1.25 @1.53 (alternativa 1T Menos 1.5 @1.39).** Solo modelo y mercado, p .630. Regla de tipster sin verificar: partido decisivo, primeros tiempos cerrados. Lo rompen un gol temprano de Nacional (el modelo da 32 % de gol temprano del favorito).

Las dos más sólidas con datos, pero bajo 1.50 (no sirven como pata de BB): Nacional o empate @1.36 (10 de 10, directos 6 de 6) y Goles Más 1.5 @1.32 (7 / 9, directos 4 de 6).

## Predicciones comprobables para el `guion` (todas con mercado directo ≥ 1.35 y sin onces)
1. Atlético Nacional no pierde (gana o empata): X2 @1.36. Pasa con 1-1, 0-0, 0-1, 1-2, etc.
2. Goles totales ≤ 2: Menos 2.75 @1.65 (alternativa más segura, Menos 3.5 @1.31 para ≤ 3, pero bajo 1.35).
3. No más de 1 gol en el primer tiempo: 1T Menos 1.5 @1.39 (aceptable, 1.35–1.39).
`notas/<clave>.json` trae `predicciones: []` y `domina: visitante`. Estas tres no están escritas allí (este agente no edita las notas); las añade quien arma el guion.

## Límites
- La ficha usa el partido completo y cualquier sede; no separa casa y fuera. Medellín es local hoy y Nacional visita, pero el 7 de 10 mezcla sedes.
- Los directos son 6, sin fechas ni sede en la ficha.
- Cuotas de ≈ 20 h antes, una sola lectura. Sin once, sin bajas leídas, sin forma reciente en las notas.
- Los criterios de tipsters (decisivo = 1T cerrado, derbi = empate gana peso) están sin resultados verificados.
- La muestra de 10 partidos es pequeña: «Nacional 10 de 10» no es una probabilidad del 100 %. El mercado le da 71 % a X2.
- Sin estadística de goles por tiempo no hay ficha de 1T/2T ni de descanso/final: solo modelo y mercado.
