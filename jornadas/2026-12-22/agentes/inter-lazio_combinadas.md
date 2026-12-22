# Inter de Milán – SS Lazio · Final Supercoppa · 22-dic-2026 15:00 Bogotá · agente `combinadas` (crítica de combos BB Boost)

Fuentes: los 5 informes de `agentes/inter-lazio_*.md`, `registro/lineas.csv` (jornada 22-dic, `cumple_ficha` = sí, cuota ≥ 1,50), `informes/..._resultado.json` (alertas del modelo = [] ), `notas/` y `contexto/`, `registro/aprendizaje_combos.json`, `estrategias/combinadas.md`. Los precios reales (mc-leg, 13:30), las p del modelo, el stress y los conjuntos de A–E los dio quien me llamó; el «X de 10 conjunto» lo **recalculé** con `recoleccion/bb_conjunto.py` y coincide con lo dado (A 5/9·5/10, B y C 6/9·7/10).
Límites: once solo PROBABLE (oficial ≈ 14:00 Bogotá); una sola lectura de cuotas; **no pude leer mc-leg** de las combinaciones nuevas (F–J abajo): sus precios son estimaciones, no datos; el boost +25 % hay que verificarlo en el cupón (el 21-nov un cupón cobró +50 %).
Aviso técnico: `bb_conjunto.py` solo entiende `mas`/`menos` en minúscula; con «Más» lo lee como Menos y da cifras falsas. Lo usé en minúscula.

## 0. Lo que dice el repo antes de armar
- `aprendizaje_combos.json`: reglas **activas**: todas las patas con «cumple» en ambos equipos (aquí las 3 de A, B, C cumplen; D también) y **máximo 2 patas** (hit real 56 %; 3 patas 30 %; 4+ 13,6 %). Un BB Boost exige ≥ 3 patas: es lotería de stake mínimo y se dice sin sermón. «Pata de menor colchón» no predice cuál cae (en observación).
- Modelo: `alertas` vacías, pero **el modelo toma goles, córners y tarjetas del mercado** (`fuente_objetivos` = mercado): su p no es evidencia independiente; coincide con lo que cobra Betano. El EV de cada pata suelta es −2 a −8 %. Lo que hace positivo el EV de los combos es el boost, no el análisis (autocrítica 25-nov).
- Discrepancia a la vista: p de la pata **Tarjetas total Menos 5,5** = 56,7 % en el modelo (CSV) frente a 70 % en el agente de tarjetas (Poisson propia, sin validar); **Lazio Menos 2,5** = 44,3 % modelo contra 65 % del agente. El precio (1,72 → 58 %; 2,15 → 46,5 %) está del lado del modelo. Por eso las cuentas de abajo usan la p del modelo.

## 1. Guion del partido (qué dicen los agentes, sin inventar)
- Final a partido único, ambos «necesitan ganar», sin rotación; Inter favorito en cuota (1,83 / X 3,95 / Lazio 3,95), previa humana por Lazio; datos parejos (xG 2,2–1,4 contra 1,8–1,4; posesión 57,7 / 57,0).
- Hay dos guiones que **invierten** casi todas las patas: (G-I) **Inter marca primero** (Lautaro marcó en el 1T sus últimos 4 goles a Lazio): Inter baja remates y córners, Lazio empuja (córners y remates Lazio suben). (G-L) **Lazio marca primero** (Isaksen, 5 de 6 goles antes del descanso; Lazio ganó 8 de 9 fuera): Lazio contragolpea (≤ 3 córners en sus victorias a la contra: Roma, Cagliari, Sassuolo) e Inter empuja (córners, remates y tarjetas de Lazio suben).
- Home split de Inter (agente corners/partido): en San Siro Inter promedia **6,6 córners propios** (línea 6,5) y **17,4 remates** (línea 16,5 / 17,5; supera 17,5 en 2 de 5, con 24 y 20). Las patas «Inter Menos» tienen la regularidad a favor (7 de 10, directos 6 de 6) pero **el desglose en casa en contra**: ese es su punto débil real.
- Tarjetas: Guida 3,5–3,8 amarillas/partido (solo 25 % de sus partidos pasan de 5,5) a favor del Menos; final decisiva, directos con media 5,5 (3 de 6 Menos 5,5) y Lazio con 7,3 de media en sus últimos 3 (5, 10, 7) en contra. Los precios de «recibir tarjeta» más bajos en Betano (Pellegrini 1,85, Farcomeni 2,00, Cancellieri 2,02, Cataldi 2,18) son jugadores que **no están en el once probable de Sofascore**: señal de que Betano espera otro once de Lazio (más mediocampo de contención) y empuja contra las patas de tarjetas de Lazio.

## 2. Los cinco combos dados (con cuentas propias)
Pago con boost = 1 + 1,25 × (precio − 1); equilibrio = 1 / pago; EV = p·cuota − 1. Informativo, no decide.

| Combo | Patas | Precio real | p modelo | stress | p equilibrio con boost | EV sin boost | EV con boost | Conjunto (Inter · Lazio) |
|---|---|---|---|---|---|---|---|---|
| **A** | Córners Lazio Más 3,5 @1,57 · Tarjetas total Menos 5,5 @1,72 · Remates Inter Menos 16,5 @2,02 | 5,50 (producto 5,46) | 17,0 % | 15,2 % | 15,1 % | −6,5 % | +12,6 % (con stress +0,7 %) | 5/9 · 5/10 |
| **B** | Córners Inter Menos 6,5 @1,62 · Tarjetas Lazio Menos 2,5 @2,15 · Remates Inter Menos 16,5 @2,02 | 5,90 (producto 7,04) | 15,4 % | n/d | 14,0 % | −9,1 % | +9,7 % | 6/9 · 7/10 |
| **C** | B con Remates Inter Menos 17,5 @1,70 | 5,00 justo (producto 5,92) | 17,6 % | n/d | 16,7 % | −12,0 % | +5,6 % | 6/9 · 7/10 |
| **D** | Córners Inter Menos 6,5 · Córners Lazio Más 3,5 · Tarjetas total Menos 5,5 · Remates Lazio Más 10,5 @1,50 (4 patas) | 5,70 (producto 6,56) | 15,5 % | n/d | 14,5 % | −11,7 % | +6,6 % | 3/9 · 4/10 |
| **E** | Goles Más 2,5 @1,50 + Córners Inter Menos + Córners Lazio Más + Remates Lazio Más | 4,60 (producto 5,72) | — | — | — | — | **no llega a 5,00: queda fuera (4 patas)** | 4/10 · 4/10 |

Lo que revela el precio: Betano descuenta el producto en proporción a cuánto cree que las patas se mueven juntas (precio/producto): A ≈ 1,00 (las ve casi independientes), B 0,84, C 0,84, D 0,87, E 0,80. B, C, D y E llevan **dos patas del mismo guion** (córners Inter Menos + remates Inter Menos, o los dos córners + remates Lazio); A no.
Margen del modelo sobre el equilibrio: A +1,9 pt (con stress +0,1), B +1,4, D +1,0, C +0,9. Todos son márgenes finos y la p del modelo está anclada al mercado: el «EV con boost» es el boost, no una ventaja del análisis.
Probabilidad de caer «a una pata» (independencia aproximada con la p del modelo por pata): A ≈ 41 %, B ≈ 38 % (la de tarjetas Lazio es la que más pesa: 56 % de caer).

## 3. Orden y razones
**1.º A — Lazio córners Más 3,5 + Tarjetas total Menos 5,5 + Remates Inter Menos 16,5 (5,50).**
- Tres familias con motores distintos: córners de Lazio (Inter concede 5,2; 9 de 10 rivales le sacaron ≥ 4; Lazio 7 de 10), tarjetas (árbitro Guida + faltas bajas: ambos cumplen, 9/9 y 7/10) y remates de Inter (Lazio concede 12,7; Inter ≤ 14 en los 6 directos). Es el único del grupo donde Betano no descuenta el precio (ve patas independientes) y tiene la p modelo más alta de los tres con precio holgado (17,0 %, margen +1,9 pt).
- Guion: **«Inter no cae por detrás / Inter marca primero o empate»**: Lazio con el balón y centros (córners), Inter sin volumen excesivo, partido sin demasiadas tarjetas. Si Inter marca primero (Lautaro 1T) las tres patas suben a la vez.
- Se rompe junto con (G-L): Lazio marca primero → Lazio contragolpea (córners ≤ 3) e Inter remata más. Dos de tres patas caen en ese mismo guion (córners Lazio y remates Inter) y la tercera (tarjetas) sube con el partido tenso.
- **Pata más frágil: Remates Inter Menos 16,5 @2,02** (p modelo 47,6 %, la más baja; Inter en casa 17,4 de media, supera 17,5 en 2 de 5 y tuvo 24 y 20; a 16,5 la distancia es de solo 1 remate). Segunda: córners Lazio Más 3,5 (3 de 6 directos; sus partidos con ≤ 3 son victorias a la contra).
- Conjunto 5/9 · 5/10: el más bajo de los tres primeros, el precio de estar «descorrelacionado».

**2.º B — Córners Inter Menos 6,5 + Tarjetas Lazio Menos 2,5 + Remates Inter Menos 16,5 (5,90).**
- Conjunto más fácil (6/9 · 7/10; pares: córners Inter + remates Inter 7/10 · 8/10; tarjetas Lazio + remates Inter 6/9 · 7/10) y precio con colchón sobre 5,00 (+0,90). Guion limpio «Inter contenido, Lazio sin tarjetas».
- Pero dos patas son el mismo motor (volumen de Inter: córners + remates) y la tercera depende de que Lazio no se cargue de tarjetas. Caen juntas con (G-L) (Lazio por delante: Inter empuja y Lazio defiende con faltas) y con cualquier partido en el que Inter domine en casa (6,6 córners y 17,4 remates de media en San Siro: ambas líneas quedan en la mediana del desglose en casa).
- **Pata más frágil: Tarjetas Lazio Menos 2,5 @2,15**: modelo 44,3 % (precio 46,5 %; el agente de tarjetas 65 % con Poisson sin validar), últimos 3 de Lazio con 3, 4, 3 amarillas propias (0 de 3), directos 2 de 6, y Betano espera un once con jugadores tarjeteros que Sofascore no trae. Es la pata sobre la que no hay acuerdo entre modelo y datos.

**3.º C — B con Remates Inter Menos 17,5 (5,00 justo).**
- Cambia 1 remate de margen (línea una unidad más segura, p de esa pata 55,8 % contra 47,6 %) y paga 0,90 menos. Misma estructura y mismas patas frágiles que B; la mejora es real pero el precio queda **exactamente en 5,00**: cualquier relectura a 4,98–4,99 deja de ser BB Boost (≥ 5,00). Margen del modelo sobre el equilibrio +0,9 pt, el más fino.
- Pata más frágil: la misma de B (Tarjetas Lazio Menos 2,5). Solo para usar si el cupón sigue en ≥ 5,00 antes de apostar.

**Descartados.** D: 4 patas (regla activa: 4+ patas dieron 13,6 %), conjunto 3/9 · 4/10, y Remates Lazio Más 10,5 está en el límite de 1,50 (si el cupón da 1,49 se cae y los directos la contradicen: 2 de 6); su guion («Lazio protagonista») es coherente pero choca con el favorito de Betano. Frágil: Remates Lazio Más 10,5. E: 4,60 < 5,00, no cumple.

## 4. ¿Hay un combo mejor que los cinco con patas ≥ 1,50 que cumplen?
Las 8 patas que cumplen con cuota ≥ 1,50 (CSV): córners Inter Menos 6,5 @1,62, córners Lazio Más 3,5 @1,57, remates Inter Menos 16,5 @2,02 / 17,5 @1,70, remates Lazio Más 10,5 @1,50, goles total Más 2,5 @1,50, tarjetas total Menos 5,5 @1,72, tarjetas Lazio Menos 2,5 @2,15. Restricciones del usuario: 1 sola de Inter-Menos remates, 1 de tarjetas, ≤ 2 de córners, sin remates espejo. Resultado de buscar combinaciones de 3 patas:
- **Sin las patas de 2,02 o 2,15 no llega a 5,00**: Goles Más 2,5 + córners Lazio + tarjetas total = producto 4,05; córners Lazio + remates Lazio + tarjetas total = 4,05; goles + córners Lazio + remates Lazio = 3,53. Las combinaciones de goles tampoco son buenas en conjunto (goles + córners Lazio + tarjetas total 6/9 · 5/10 pero producto 4,05; goles + remates Inter 17,5 + tarjetas total 2/9 · 1/10).
- Combos con producto ≥ 5 que **no están entre los cinco** (conjuntos calculados; **precio real no leído**, el estimado usa el cociente precio/producto visto arriba y es solo orientación):
 - **M** = córners Inter Menos 6,5 + Tarjetas **total** Menos 5,5 + Remates Inter Menos 16,5 (producto 5,63; conjunto **6/9 · 6/10**). Es B con la pata de tarjetas más sólida (cumple 9/9 y 7/10, modelo 56,7 % en vez de 44,3 %). Mismo defecto de B (Inter volumen ×2). Estimación: 4,7–5,1, **puede quedar bajo 5,00**. Es el único que mejora a B en la pata más frágil: **vale pedir mc-leg**.
 - **H** = córners Lazio Más 3,5 + Tarjetas Lazio Menos 2,5 + Remates Inter Menos 16,5 (producto 6,82; conjunto 5/9 · 5/10, igual que A). Es A con la tarjeta de Lazio (la pata discutida) y con más pago (probable ≈ 6 si Betano lo ve independiente); no es mejor que A en probabilidad (usa la pata del 44 % en vez de la del 57 %).
 - **K3** = córners Inter Menos + córners Lazio Más + Tarjetas Lazio Menos 2,5 (producto 5,47; 5/9 · 5/10) y **K** = córners ×2 + remates Inter 16,5 (producto 5,14; 6/10 · 6/10): dos córners + algo del mismo guion; el precio real probablemente baja de 5 (E y D muestran descuentos de 0,80–0,87). No llegan, salvo sorpresa.
 - Remates Lazio Más 10,5 + remates Inter Menos 16,5/17,5: **remates espejo** (y el conjunto de ese par es 4/10 · 6/10): descartado por regla.
- Conclusión: **no hay un combo claramente mejor que A**. Lo más útil es pedir `mc-leg` de **M** (misma estructura que B con mejor pata de tarjetas) y de **H**, y decidir con el precio.

## 5. Qué cambiaría el once oficial (≈ 14:00)
- **Lazio con Cataldi, Pellegrini, Cancellieri o Farcomeni de titular** (Betano los cotiza bajo para tarjeta; Sofascore no los trae): más tarjetas y menos extremos de ataque → daña **B/C** (Lazio Menos 2,5) y baja el córners de Lazio (A); la tarjeta total de A sufre menos. Si pasa, B/C se descartan.
- **Isaksen, Zaccagni o Noslin fuera / Tavares no juega** (extremos y centros): córners Lazio Más 3,5 (A) y remates Lazio Más 10,5 (D) caen.
- **Lautaro y/o Thuram fuera (Pio Esposito sin historial guardado):** menos remates de Inter (a favor de Inter Menos 16,5 en A/B/C) pero menos goles y menos peligro; sin dato para medirlo (Esposito no tiene historial).
- **Inter sin Dimarco o Spence de carrileros** (o cambio de esquema): menos centros de Inter → a favor de córners Inter Menos 6,5 (B/C/D). Con Calhanoglu de titular (no está en el probable) sube el volumen de pase de Inter.
- **Dele-Bashiru** (duda): no está en el once probable; sin efecto en remates o córners.
- Rotación fuerte en cualquiera de los dos: improbable (final, `rotacion: false`).
- Regla del repo: el once se lee antes de enviar cualquier combo; si el oficial toca alguna de las patas de arriba, esa pata se reevalúa y, si cambia el guion, el combo se rehace.

## 6. Lo que no pude evaluar
- Precio real (mc-leg) de M, H, K, K3 y el % de boost del cupón; el stress de B, C y D (solo A lo trae); p modelo de M y H (el modelo no las calculó); estadística de córners y tarjetas por tiempo; el desglose de Lazio en los partidos recientes con el once que Betano parece esperar; la directa «a una unidad más segura» de cada pata con precio real (solo la tengo de remates Inter 17,5 @1,70, de B a C). No hay clima. Todo el análisis depende de un once probable y una sola lectura de cuotas.
