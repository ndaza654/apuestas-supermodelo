# Mini BB (cuota27, 3 patas) del sábado 12-dic, 9:00–15:00 Bogotá — SOLO con lo que hay en el repo/Dash de la 1 a.m.

Tarea: para CADA partido que te toque, lee `bb/cand3o_<clave>.json` (campos: `pool` = todas las patas de equipo/partido con cuota 1,28–1,60; `trios` = hasta 60 tríos ya armados de 3 familias distintas, con las 3 patas «cumple», producto de cuotas 2,55–3,4, `conjunto` = X de 10 conjunto, `p_modelo` del trío cuando existe) y escoge el MEJOR trío. Escribe `agentes/<clave>_mini_bb3o.json` y `agentes/<clave>_mini_bb3o.md`.

NO hay precio real de Betano (no se releyó): el precio del combo es el PRODUCTO de las cuotas, estimado; el real suele ser algo menor (2–10 %) cuando las patas se parecen. Díselo en `limites`. Rango objetivo del producto: 2,6–3,3 (el mini BB ideal paga ≈2,5–3,2 real); evita tríos con las tres patas del mismo guion.

Reglas del usuario (dichas el 10-dic y vigentes):
1. PROBABILIDAD = buen CONTEXTO + buena REGULARIDAD que la respalden. Una cuota baja NO garantiza buena probabilidad. No uses «1/precio», «exige el precio» ni «p vs precio» para decidir calidad. La p del modelo y el EV (p·cuota − 1; con la p de los datos, no del precio) se muestran como cifras de apoyo, no mandan.
2. Los onces PROBABLES son solo contexto general ligero: NO escribas «a favor/en contra/sin efecto del once» por pata; el once describe una parte del partido y no pesa más que el contexto, la regularidad o la probabilidad. Las patas son de equipo/partido, no de jugador. Menciona el once (una línea en `contexto`) solo si cambia de verdad el guion (bajas grandes, rotación).
3. CADA pata debe llevar cuota, X de 10 local y visitante, directos, esperado, colchón, p modelo y EV (los trae el cand3o; si falta alguno, dilo).
4. Calidad (buena | media | floja | no_se_arma) = regularidad (X de 10 de ambos, conjunto) + contexto leído (tabla, qué se juega, árbitro, previa, bajas, guion, estilo). Un partido con buen contexto NO es «flojo» aunque falte regularidad; «flojo» solo si faltan las dos. Tarjetas: la serie de la ficha solo cuenta amarillas (Betano cuenta puntos).
5. Familias distintas y guion coherente (no «goles Más» con «tiros al arco Menos»; máximo una pata de «remates/tiros al arco Menos de un equipo»). Antes de elegir, lee muy breve `estrategias/<mercado>.md` de cada familia.
6. Fuentes por partido (lee solo lo necesario): `contexto/<clave>.json`, `notas/<clave>.json` (incl. `guion`), `arbitros/<clave>.json`, `previas_flashscore/<clave>.json` si existe, `fichas/<clave>*`, `cambios_cuotas.json` (cuotas que se movieron), `onces_lectura_0102.md` y `sofascore/<clave>.json` (once probable; solo contexto). Si algo no se leyó (árbitro sin anunciar, sin previa), dilo; nunca lo rellenes.
7. Si ningún trío tiene respaldo, di «no se arma» con el motivo y muestra el mejor con lo que le falta.

Formato JSON (campos exactos):
{"clave":..., "partido":..., "calidad":"buena|media|floja|no_se_arma",
 "principal":{"trio":N,   // índice 0-based dentro de `trios` del cand3o
   "patas":[{"respaldo":"regularidad|contexto|ambos","por_que":"UNA frase: qué la apoya (regularidad + contexto de ESTE partido)","debil":"UNA frase: qué la puede romper"}, {…}, {…}],   // en el mismo orden que las patas del trío
   "contexto":"2–3 líneas: qué se juega, guion esperado, árbitro/previa si hay",
   "mas_solida":"nombre de la pata","mas_debil":"nombre de la pata","rompe":"qué rompe el combo","prediccion":"predicción comprobable del guion"},
 "alternativa":{"trio":M,"por_que":"…"} o null, "no_arma":null o "motivo","limites":"qué no se leyó o es débil"}
El .md: el mismo contenido legible (≤ 20 líneas por partido). Devuelve al chat SOLO una línea por partido (combo, producto, calidad, límite principal). No hagas git ni toques otros archivos. Sé rápido: ≈ 3 minutos por partido.
