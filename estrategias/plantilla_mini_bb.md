# Plantilla fija de entrega: mini BB de un partido (formato `cuota27`, cuota ≈ 3, sin boost)

Pedido del usuario el 5-dic-2026 23:45: «mucho más explicado el porqué de cada pata con lo que la apoya, siempre de la misma manera». Se genera con
`python3 recoleccion/mini_bb_informe.py jornadas/AAAA-MM-DD [HHMM]` desde `bb/bb_boost_resumen.json` (+ `bb/cand3_*.json`, `contexto/`, `notas/`, `previas_flashscore/`, `arbitros/`) y queda en `entregas/AAAA-MM-DD/HHMM_mini_bb_...md`.

## Orden fijo
1. **Cabecera:** fecha y hora de la entrega, pedido del usuario, hora del catálogo y del precio real (`mc-leg`), estado de los onces, límites, formato y monto sugerido.
2. **Enfoque de mercados** (regla del repo): qué familias pesan en este lote y por qué, y qué hizo el precio real frente al producto de cuotas.
3. **Resumen:** tabla con partido (hora Bogotá), precio real, conjunto («X de 10 juntos»), p del modelo y equilibrio (1/precio).
4. **Por partido**, siempre con estos bloques:
   - *Situación:* tabla, qué se juega, previa de Flashscore, bajas y dudas, árbitro, onces, guion.
   - *Pata 1, 2, 3:* **qué es** (línea y cuota) · **dato** (X de 10 del equipo y de lo que concede el rival, directos, esperado y colchón, p del modelo) · **qué la apoya** (hechos leídos: tabla, forma, contexto a favor) · **qué la contradice** (contexto en contra, lo que dice el modelo).
   - *Cómo se combinan:* precio real frente al producto de cuotas, conjunto, p del modelo frente al equilibrio.
   - *Qué lo rompe* y *alternativa* (con su precio real si se leyó).
5. **No se arma:** partidos descartados y por qué (precio < 2,5, conjunto bajo, sin tercera familia, pocos mercados).
6. **Cómo se califica:** `formato: cuota27` en `bb_boost_resumen.json`; `calificar_bb.py` pata por pata; `balance_bb3.py` lo mide aparte.

## Reglas
- Solo hechos leídos; lo que no se leyó se dice («sin onces», «sin árbitro anunciado»). El «X de 10 conjunto» y la p del modelo **no** son una probabilidad real ni una ventaja demostrada.
- Cada pata: cuota de catálogo 1,30–1,55 (preferida 1,35–1,50), familias distintas, las tres con «cumple» (≥ 7 de 10 en ambos equipos).
- Lectura de las dos series de una pata de equipo: «propia» = lo que el equipo de la línea hizo; «concede» = lo que su rival le dejó hacer al otro. En línea total: serie del partido de cada equipo.
- El texto explicativo (`lectura` por pata, `rompe`, `alternativa`) lo escribe quien arma el combo en `bb_boost_resumen.json` (campos `explicacion`, `rompe`, `alternativa`); las cifras salen solas de los datos.
