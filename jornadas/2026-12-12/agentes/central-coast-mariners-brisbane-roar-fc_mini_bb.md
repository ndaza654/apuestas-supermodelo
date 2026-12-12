# Mini BB · Central Coast Mariners – Brisbane Roar (A-League, sáb 12-dic, 01:00 Bogotá)

Fuentes: catálogo y precio real de Betano (`cand3`, leído 11-dic 19:44 Bogotá, mc-leg; una sola lectura ≈ 5 h antes del partido, cuota por pata del cupón no leída); ficha de 10 partidos de Sofascore (equipo primero en cada par; incluye 3 partidos de abril de 2026 del Mariners, 4 de Brisbane y 1 y 2 de la Copa de Australia; solo 4 de Brisbane y 6 del Mariners son de la liga actual); notas y contexto generados de Sofascore (tabla); modelo del repo. Las tarjetas son solo amarillas (Betano cuenta rojas como 2).

Límites: **sin once ni ausentes** (Sofascore no los publica; el oficial sale ≈ 1 h antes), **árbitro NO anunciado** (sin ValueStats ni Sofascore), sin previa de Flashscore, guion automático sin predicciones comprobables, sin cuota por pata del cupón. No hay jugadores en el combo.

## Principal: tarjetas totales Menos 5,5 + tiros al arco de Brisbane Más 3,5 + remates totales Menos 29,5
- **Precio real 2,50** (producto de cuotas 1,32 × 1,30 × 1,39 = 2,39: Betano paga más que el producto).
- **X de 10 conjunto: Central Coast Mariners 7 de 10 · Brisbane Roar 5 de 10** (en cuántos de sus últimos 10 se dieron las tres patas a la vez; `bb_conjunto.py`).
- **Calidad: media** (conjunto ≥ 5 en ambos, pero Brisbane 5 no llega a «buena» y la p del modelo 0,364 no alcanza 1/precio = 0,400; 91 % de lo que exige el precio, así que no es «precio bajo»).
- p del modelo: 0,7355 × 0,7281 × 0,6803 = 0,364 (producto de las p de cada pata; subestima o ignora la correlación). Sin alertas del modelo en las tres patas. El precio real por encima del producto (2,50 contra 2,39) indica que Betano ve estas patas como poco compatibles (tiros al arco Más de Brisbane contra remates totales Menos): lectura propia sin verificar.
- Historial: combinadas de 3 patas ≈ 28,5 % de acierto, 4+ patas 11,7 %; regla activa «todas las patas con cumple» respetada (71,3 % con cumple contra 51,6 % sin); formato cuota27 con cumple 38,4 % contra 35,5 % del precio, sin significancia. Una pata de remates Menos de un equipo: ninguna (el de remates es total).
- **Condición:** `estrategias/tarjetas_faltas.md` dice «si no hay árbitro, se dice y no se sugiere tarjetas». Aquí no hay árbitro, así que la pata 1 está **condicionada**: releer el árbitro con el once ≈ 1 h antes; si sale con 5+ amarillas por partido o no sale, usar la alternativa sin tarjetas. Se entrega marcada, no se baja el criterio en silencio.

### Pata 1 · Tarjetas totales Menos 5,5 @1,32 (respaldo: regularidad; contexto incompleto)
- Mariners 9/10, Brisbane 8/10, directos 4/6, esperado 4,15, colchón +1,35.
- Regularidad: solo 1 de 10 partidos del Mariners (6, en abril ante Auckland) y 2 de 10 de Brisbane (8 y 7) llegaron a 6+ amarillas; Mariners 2,2 a favor y 1,6 en contra, Brisbane 2,0 y 2,5.
- A favor: faltas esperadas 24,05 (zona neutra de la ficha); el favorito suele cometer menos faltas (tipster sin verificar); directos 4 de 6 por debajo de 5,5; los últimos 3 del Mariners bajan (3,0 contra 3,8 de media).
- En contra: árbitro no anunciado (el factor que más pesa según la ficha); los directos promedian 5,7 amarillas (12 en enero de 2025, 7 en 2024) y el contexto del repo lo marca a favor del Más; la serie no cuenta rojas (suman 2); no se sabe cuántas rojas hubo en los 20 partidos.
- Once: sin dato; depende más del árbitro que del once.

### Pata 2 · Tiros al arco de Brisbane Más 3,5 @1,30 (respaldo: ambos)
- Brisbane 7/10, Mariners concede 10/10, directos 4/6, esperado 4,85, colchón +1,35.
- Regularidad: el Mariners concedió 4+ tiros al arco en los 10 (5,5 de media); Brisbane hace 4,2 y 4+ en 7 de 10 (3 de sus últimos 4 de liga: 1, 4, 4, 6).
- A favor (contexto): Brisbane favorito (resultado 2 @2,05 contra 1 @3,45; modelo 48 % contra 26 %); Mariners 10º con 3 pts (3 empates, 3 derrotas) que ganó 1 de sus últimos 10; coincide con la lectura del usuario «el favorito que domina tira al arco» (`lectura_usuario.md`, sin validar).
- En contra: Brisbane hizo 1 tiro al arco en el 0-0 con Sydney (21-nov) y 3 o menos en 3 de 10; el Mariners concedió justo 4 en 2 partidos (línea de 4+); un gol temprano del favorito baja su volumen.
- Once: sin dato; una baja ofensiva de Brisbane la contradiría.

### Pata 3 · Remates totales Menos 29,5 @1,39 (respaldo: regularidad)
- Mariners 7/10, Brisbane 8/10, directos 3/6, esperado 25,45 (Mariners 10,25, Brisbane 15,2), colchón +4,05.
- Regularidad: el Mariners hace 11,6 pero Brisbane concede solo 8,9; el Mariners hizo 13 o menos en 6 de 10; los directos de abril y febrero fueron de 20 y 18.
- En contra: 3 de 6 directos pasaron de 29,5 (30, 41, 30); los 30+ del Mariners fueron ante Auckland (39 y 34) y Newcastle (32), los de Brisbane ante Auckland y Sydney (32); Brisbane favorito empuja volumen; «remates Menos» bajo 1,50 salió en contra en el registro propio (vigilado) y su «real hasta hoy» (64 % contra 65 % dicho, n 1.506) es el más bajo de la tabla del enfoque.
- Once: sin dato; un once defensivo del Mariners apoya, un Mariners abierto o un Brisbane ofensivo lo contradice.

### Mejor y peor pata (por regularidad y contexto)
- **Mejor: pata 2 (tiros al arco de Brisbane Más 3,5).** Regularidad (7/10 y 10/10, directos 4/6) y contexto (favorito contra un equipo que concede 5,5 al arco) coinciden y no depende del árbitro.
- **Peor: pata 3 (remates totales Menos 29,5).** Menor regularidad real (directos 3 de 6 con 30+ en tres), colchón relativo más bajo (14 % de la línea) y el registro propio en contra. La pata 1 es la más incierta por un dato faltante (árbitro), pero su regularidad es la más alta.

### Contexto
A-League Men, jornada 8. Mariners 10º (3 pts, 6-12 en 6 partidos) en casa contra Brisbane 7º (8 pts, 5-3 en 4 partidos) de 12 equipos; nada decisivo ni derbi (notas de Sofascore, sin previa de Flashscore). Modelo: local 26 %, empate 26 %, visitante 48 %, goles esperados 2,9; el guion automático dice «domina el visitante, ritmo abierto». Directos: Mariners 3, Brisbane 2, 1 empate; ambos marcan en 5 de 6.

### Qué lo rompe
Brisbane se adelanta pronto y el Mariners se abre (remates y faltas suben: caen remates Menos y tarjetas Menos a la vez), un árbitro de tarjeta fácil o una roja, o Brisbane se queda en 3 tiros al arco o menos como en el 0-0 con Sydney.

### Por qué este trío y no otro
Es el único con las tres patas en «cumple» y precio real ≥ 2,50, con tres familias distintas. Los demás con precio leído ≥ 2,5 traen una pata que no llega al 7 de 10 (goles Menos 1,5 del Mariners, remates 28,5 o 13,5 Menos) o conjunto de 3-4 en un equipo (goles Más 0,5 + tiros al arco + remates Menos 29,5 a 2,52, conjunto 4/3). El de mejor conjunto (córners Menos 11,5 + tarjetas Menos 5,5 + remates Menos 29,5, 7 y 6 de 10, todo en cumple) paga solo 2,27 y es un único guion de partido cerrado.

## Alternativa sin tarjetas: córners totales Menos 11,5 + tiros al arco de Brisbane Más 3,5 + remates totales Menos 29,5
- Precio real **2,35** (producto 2,39), conjunto **Mariners 7 de 10 · Brisbane 4 de 10**, calidad floja (Brisbane bajo 5; p 0,355 contra 1/precio 0,426), todas con cumple.
- Córners Menos 11,5 @1,32: Mariners 9/10, Brisbane 7/10, directos 5/6, esperado 9,35, colchón +2,15; la más regular del partido, pero Brisbane tuvo 12, 10 y 10 córners propios en algunos partidos y 15 totales ante Auckland.
- Otras con precio leído: tarjetas Menos 5,5 + tiros al arco Brisbane Más 3,5 + remates Mariners Menos 13,5 @2,52 (conjunto 5/6; la de remates no cumple, Mariners 6/10); córners Menos 11,5 + tarjetas Menos 5,5 + remates Menos 28,5 @2,47 (conjunto 6/6, un solo guion cerrado, remates 28,5 no cumple); tarjetas Menos 5,5 + tiros al arco Brisbane Más 3,5 + remates Menos 28,5 @2,82 (conjunto 6/5, remates 28,5 no cumple).

## No pude evaluar
Once oficial y ausentes; árbitro; previa de Flashscore (no hay); cuota por pata del cupón (el precio se leyó una sola vez a las 19:44 Bogotá); rojas de los últimos 10 partidos; posesión y centros (no recolectados); jugadores (sin once).
