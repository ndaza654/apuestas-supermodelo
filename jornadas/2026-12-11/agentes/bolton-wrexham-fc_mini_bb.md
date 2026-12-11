# Mini BB (cuota27) · Bolton – Wrexham FC · Championship, jornada 21 · 15:00 Bogotá · 11-dic-2026

**Límites:** sin once oficial (probable de Sofascore, leído 11-dic 00:06 Bogotá; sale ≈ 1 h antes); precio real del catálogo/`mc-leg` de las 12:30, una sola lectura, sin leer la cuota por pata del cupón de nuevo; tarjetas = solo amarillas (Betano cuenta puntos); sin previa de Flashscore para este partido; la nota del partido no trae `guion`; directos de 2024-25 en League One y Trofeo (otra categoría, otras plantillas). Criterios de tipsters sin resultados verificados; el «conjunto» y la p del modelo son facilidad, no probabilidad real.

**Aviso del pool:** partido de nivel C con pocas patas respaldadas. De los 14 tríos con precio real, **solo 1 tiene las 3 patas con 7 de 10 en ambos equipos**; los otros 13 llevan una pata del pool relajado (5-6 de 10: remates, tiros al arco, córners 10,5 o goles de un equipo). El principal es ese uno; la alternativa ya usa una pata relajada.

## Principal: calidad MEDIA · precio real 2,47 (producto de cuotas 2,44)
**Goles total Más 1,5 + Córners total Menos 11,5 + Tarjetas total Menos 4,5** (ids 10968448604 · 10974640868 · 11002487640)
**X de 10 conjunto: Bolton 5 de 10 · Wrexham 4 de 10** (en cuántos de sus últimos 10 se dieron las 3 patas a la vez; comprobado con `bb_conjunto.py`).
p del modelo 0,414 (producto de las tres; sin alertas) contra 0,405 que exige el precio; con cada pata 5 puntos peor: 0,336. EV del modelo p·cuota−1 ≈ +2 % (con stress ≈ −17 %): informativo, no decide. Histórico del repo: 3 patas 117 de 407 (28,7 %); formato cuota27 con 3 patas y «cumple» 38,4 % contra 35,5 % del precio, sin significancia. Calidad «media»: conjunto ≥ 5 en un solo equipo y p ≥ 1/precio.

### Pata 1 · Goles Más 1,5 @1,42 (respaldo: regularidad)
- Bolton 8/10 · Wrexham 7/10 (partidos con ≥ 2 goles) · directos 0/3 · esperado 2,75 · colchón +1,25 · p modelo 0,719.
- A favor: Bolton juega partidos de goles (3,5 por partido, concede 1,9; subió a 4,3 en los últimos 3); modelo 2,5 goles; nadie se encierra (mitad de tabla, sin derbi ni decisivo).
- En contra: Wrexham es de 1-0/1-1 (2,0 goles por partido en sus 10, concede 0,7) y está justo en el 7; directos 0/3 (0-0, 0-1, 0-0, pero de 2024-25); bajas de ataque en ambos (Hardie y Dalby en Bolton; O'Hare y S. Smith en Wrexham; el archivo no trae posiciones, no afirmo que sean goleadores).
- Efecto del once probable: en contra leve (esas bajas).

### Pata 2 · Córners Menos 11,5 @1,32 (respaldo: ambos)
- Bolton 7/10 · Wrexham 7/10 (≤ 11 córners) · directos 2/3 (11, 8, 16) · esperado 9,95 · colchón +1,55 · p modelo 0,731.
- A favor: Wrexham viene bajando (7,3 córners en los últimos 3 contra 9,4), juega 3-4-2-1 con 45,6 % de posesión y 4,7 córners propios; modelo 9,7 (rango 6-14); ritmo normal.
- En contra: Bolton estuvo en 17, 15 y 14 córners en 3 de sus 10; el modelo da «partido abierto» como peor guion (robustez 70 %); la media de directos (11,7) la sube un partido de 16.
- Efecto del once: sin efecto (mismas formaciones que usa la ficha).

### Pata 3 · Tarjetas Menos 4,5 @1,30 (respaldo: regularidad; árbitro mixto)
- Bolton 9/10 · Wrexham 7/10 (≤ 4 amarillas) · directos 1/3 (5, 5, 3) · esperado 3,3 · colchón +1,2 · p modelo 0,789.
- A favor: la serie más regular del trío; faltas esperadas 20,4 (bajas); Wrexham bajando (2,3 amarillas en los últimos 3 contra 3,2); modelo 3,0 puntos. Árbitro Gavin Ward (ValueStats, 139 partidos): 3,7 amarillas y 0,07 rojas por partido, 3,6 puntos en sus últimos 20, por debajo de la línea; la liga promedia 4,0.
- En contra: Ward superó 4,5 en el 45 % de sus últimos 20 y sus últimos 10 promedian 4,3 (sube); 2 de 3 directos pasaron de 4,5; Bolton tuvo exactamente 4 amarillas en 4 de sus 10 (una roja o una amarilla extra lo rompe) y la serie no cuenta rojas. 4 penales en 20 partidos del árbitro: sin efecto directo en tarjetas.
- Efecto del once: sin efecto (no hay once oficial ni datos de tarjeteros).

### Mejor y peor pata (por regularidad y contexto, no por probabilidad del modelo)
- **Mejor: pata 2, córners Menos 11,5.** Cumple justo (7 y 7) pero con el mayor margen absoluto (+1,55), directos 2/3 y contexto sin nada claro en contra salvo los picos de Bolton.
- **Peor: pata 1, goles Más 1,5.** Wrexham en el límite del 7, directos 0/3, equipo de marcadores cortos y bajas de ataque en ambos lados. Su guion «abierto» es además el que más daña los córners Menos.
- Segunda más frágil: tarjetas, aunque tenga la mejor serie, por el árbitro (4,3 en sus últimos 10). Según el repo el colchón no predice cuál pata cae.

### Dependencia y qué lo rompe
Córners Menos y tarjetas Menos comparten guion («partido normal y poco cortado»), y si el contexto del árbitro se cumple a la baja chocan con goles; goles Más 1,5 tira hacia otro lado, así que es difícil que las tres caigan juntas pero también que se cumplan sin un partido normal. Lo rompe: 1-0 o 0-0 trabado; un partido abierto con 12+ córners; una roja o 5 amarillas de Ward.

### Por qué este y no otro
Es el único trío con precio real cuyas 3 patas cumplen 7 de 10 en ambos (regla activa del repo), con familias distintas y precio 2,47. Los demás de 2,4–3,2 cambian una pata por una de 5-6 de 10 (o sin cumplir). Sin ninguna pata de Wrexham que dependa de su ataque con bajas (por eso no el trío 1).

## Alternativa · calidad MEDIA · precio real 2,52
**Córners total Menos 11,5 @1,32 + Tarjetas total Menos 4,5 @1,30 + Remates de Bolton Más 11,5 @1,40** (ids 10974640868 · 11002487640 · 11002487683)
**X de 10 conjunto: Bolton 4 de 10 · Wrexham 4 de 10.** p modelo 0,404 (stress 0,327) contra 0,397 que exige el precio.
- Cambia la pata más floja (goles Más 1,5) por remates de Bolton Más 11,5: Bolton 8/10 (≥ 12 remates) · Wrexham concede ≥ 12 en 6/10 (**no cumple 7 de 10**) · directos sin dato · esperado 14,15 · colchón +2,65 · p 0,701.
- A favor: Bolton local con 15,3 remates y 1,6 xG por partido; Wrexham 3-4-2-1 con 45,6 % de posesión que concede 12,7 remates; el repo dice que remates Más de un equipo funciona (cae el Menos de un equipo).
- En contra: rompe la regla activa «todas con cumple» (51,5 % contra 71,4 % de acierto en el histórico); más remates de Bolton empuja los córners (tensión suave con Menos 11,5); bajas de ataque de Bolton; conjunto 4/4, peor que el principal.
- También miré: tarjetas + Wrexham Más 0,5 + Wrexham remates Menos 13,5 (2,57; conjunto 5/5, el más parejo), pero dos patas dependen de un Wrexham con bajas ofensivas y una no cumple.

## Insumos usados
`bb/cand3_bolton-wrexham-fc.json` (14 tríos con precio real; el resto sin precio, no elegibles), ficha 10 partidos (Sofascore), informe del modelo, `contexto/` y `notas/`, `arbitros/` (ValueStats), `alineaciones_sofascore/` (probable), `sofascore/` (últimos 10 y directos), `estrategias/{corners,tarjetas_faltas,goles_resultado,remates_tiros_arco,combinadas,plantilla_mini_bb}.md`, `registro/aprendizaje_combos.json` (reglas activas: todas las patas con cumple; máximo 2 patas de preferencia, 3 solo como cuota27/lotería).
