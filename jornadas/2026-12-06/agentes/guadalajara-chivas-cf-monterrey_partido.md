# Guadalajara Chivas – CF Monterrey · estadísticas de partido (agente `partido`)
Liga MX, Apertura, semifinal · 6-dic 21:07 Bogotá · análisis 19:1x Bogotá · cuotas Betano leídas 5-dic 21:52 Bogotá (`2026-12-06T02:52Z`; una sola lectura, sin relectura ni precio real `mc-leg`).
Fuentes leídas: estrategias/remates_tiros_arco.md, tarjetas_faltas.md, saques_fueras.md; ficha .md/.json; contexto/ y notas/ del partido; `registro/lineas.csv` (p del modelo).

## Enfoque de mercados
Pesan tiros al arco (total y visitante) y remates; son lo único de «estadísticas de partido» que Betano ofrece aquí. **Faltas, fueras de juego, saques de banda y saques de meta: Betano NO publica líneas en este partido** (`lineas` vacías en la ficha; 0 filas en `lineas.csv`). Solo hay esperado (faltas 24,8; fueras 3,9; banda 42,6; meta 17,05): no se inventa línea ni cuota. Tarjetas y córners no son de este agente (se citan solo como patas complementarias).

## Límites (declarar)
- Árbitro NO anunciado y sin historial recolectado (`arbitros/<clave>.json` no existe): sin dato para faltas/tarjetas.
- Sin onces: no hay jugadores; no se sabe si es ida o vuelta (el repo no lo dice; si Chivas, 1.º, juega con ventaja global el guion cambia).
- Tabla/forma reciente sin datos de resultados. Muestra: 10 + 10 + 6 directos (fueras: 9+9+5).
- Precio real del BB no leído: los productos de abajo son de catálogo; Betano lo baja si las patas se parecen (todas de tiros).

## Lectura de partido (ficha de estrategia → dato → veredicto)
**Remates y tiros al arco**
1. Dominio esperado: Chivas posesión 55,6 %, remates 14,5 a favor / 11,2 en contra; Monterrey 13,0 / 12,3, xG Monterrey 1,6 vs Chivas 1,3. Esperado remates 13,4–12,1 (25,5), tiros al arco 5,1–4,5 (9,6). → A favor de Más total: ambos generan; domina el local pero el visitante no es pasivo.
2. Necesidad de ganar: decisivo (alta importancia), ninguno marca «necesita ganar» ni rotación; ida/vuelta sin dato → sin dato.
3. Rival que se encierra/concede al arco: Chivas concede 4,3 al arco, Monterrey 4,7 → sin bloque bajo evidente; ambos conceden ≥ 4,3. → A favor de Más. En contra: el guion de la nota es «ritmo cerrado» (goles 2,35).
4. Marcador temprano: gol temprano de Chivas sube remates/tiros de Monterrey (favorece Más visitante); gol temprano de Monterrey haría que Chivas ataque (Más total también). 0-0 cerrado de playoff es lo que lo rompe. → mixto.
5. Portero rival y bajas: sin onces → sin dato.
6. Liga/nivel: Liga MX; ficha propia en Liga MX, mismo nivel (sin viaje). → neutro.
7. Regularidad ≥ 7 de 10 ambos: ver tabla.
Lecciones: Más de un equipo/total funciona; «Menos de un equipo» solo una por combo; «remates Menos < 1,50» y «tiros al arco Más 1,50–3,00» en el registro salieron en contra (vigilar: 2 de las patas de abajo caen en ese rango).

**Faltas / tarjetas (solo contexto, sin línea de faltas)**: árbitro sin anunciar → no se sugiere nada; faltas esperadas 24,8 (zona neutra 21–26); decisivo (+). Tarjetas total Más 4,5 @1,70: L 6/10, V 8/10 (no cumple), esperado 5,75, col +1,2; Chivas subiendo (7,3 en últimos 3). Sin árbitro: sin apoyo suficiente.
**Fueras**: esperado 3,94, sin línea. **Saques de banda**: 42,6, sin línea. **Saques de meta**: 17,05 (alto vs 12–16 típico), sin línea. Sin dato de mercado → sin lectura apostable.

## Líneas (equipo/total) con X de 10 local/visitante · directos · esperado · colchón · cuota · p modelo
| Mercado | Línea | Cuota | Local | Visit. | Direct. | Esperado | Colchón | p modelo | Cumple |
|---|---|---|---|---|---|---|---|---|---|
| Tiros al arco total | Más 7.5 | 1,44 | 8 | 8 | 5/6 | 9,6 | +2,1 | 0,652 | sí |
| Tiros al arco total | **Más 8.5** | **1,78** | 7 | 8 | 5/6 | 9,6 | +1,1 | 0,522 | sí |
| Tiros al arco total | Más 9.5 | 2,30 | 6 | 6 | 5/6 | 9,6 | +0,1 | 0,393 | no |
| Tiros al arco visit. | Más 2.5 | 1,27 | 10 | 8 | 5/6 | 4,5 | +2,0 | 0,744 | sí (<1,40) |
| Tiros al arco visit. | **Más 3.5** | **1,67** | 7 | 8 | 5/6 | 4,5 | +1,0 | 0,556 | sí |
| Tiros al arco visit. | Más 4.5 | 2,45 | 5 | 7 | 5/6 | 4,5 | 0,0 | 0,371 | no |
| Tiros al arco local | Más 3.5 | 1,34 | 8 | 7 | 5/6 | 5,1 | +1,6 | 0,698 | sí (<1,40) |
| Tiros al arco local | Más 4.5 | 1,75 | 8 | 4 | 4/6 | 5,1 | +0,6 | 0,517 | no |
| Tiros al arco local | Menos 5.5 | 1,50 | 4 | 7 | 4/6 | 5,1 | +0,4 | 0,648 | no |
| Remates total | Más 22.5 | 1,57 | 6 | 6 | 4/6 | 25,5 | +3,0 | 0,595 | no |
| Remates total | Más 23.5 | 1,80 | 5 | 5 | 3/6 | 25,5 | +2,0 | 0,514 | no |
| Remates local | Más 11.5 | 1,47 | 7 | 5 | 3/6 | 13,4 | +1,9 | 0,623 | no |
| Remates visit. | Más 9.5 | 1,50 | 6 | 8 | 4/6 | 12,1 | +2,6 | 0,628 | no |
| Remates visit. | Más 10.5 | 1,80 | 6 | 8 | 4/6 | 12,1 | +1,6 | 0,519 | no |
(Las demás líneas de remates/tiros: ≤ 5 de 10 en algún equipo o colchón ≤ 0.) Nota: la ficha tiene a la vez «tiros al arco visitante Más» y «Menos 4.5» etc.; los lados Menos no superan 7 de 10 en ambos.

## Las 5 mejores para el BB
1. **Tiros al arco visitante (Monterrey) Más 3,5 @1,67** — 7/10 · 8/10 · D 5/6 · esperado 4,5 · col +1,0. A favor: Chivas concede 4,3 al arco; Monterrey remates subiendo (31,3 totales en últimos 3 vs 25,3); xG visitante 1,6. En contra: Chivas fuerte en casa y 0,8 goles concedidos; si Chivas se adelanta y cierra, Monterrey tira más pero si es 0-0 de bloque bajo, menos. Rompe: Monterrey con ≤ 3 al arco.
2. **Tiros al arco total Más 8,5 @1,78** — 7/10 · 8/10 · D 5/6 · esperado 9,6 · col +1,1. A favor: directos 10,7 de promedio, ambos conceden ≥ 4,3. Rompe: partido cerrado de eliminatoria (ritmo «cerrado» de la nota; goles esperados 2,35). Cae junto con la pata 1 (misma familia, el precio BB bajará).
3. **Tiros al arco total Más 7,5 @1,44** (marca ≥ 1,40, < 1,50 en cupón) — 8/10 · 8/10 · D 5/6 · col +2,1. La más segura de la familia pero no sirve como pata BB (< 1,50) salvo que el cupón la deje mayor.
4. **Remates visitante Más 9,5 @1,50** — 6/10 · 8/10 · D 4/6 · esperado 12,1 · col +2,6. NO cumple (Chivas concede 11,2 → solo 6/10 en casa-equivalente); el colchón y el contexto (Monterrey subiendo) la apoyan, el 7 de 10 no. En límite 1,50: puede quedar < 1,50 en cupón.
5. **Remates total Más 22,5 @1,57** — 6/10 · 6/10 · D 4/6 · esperado 25,5 · col +3,0; no cumple; remates espejo prohibidos junto con otra pata de remates de equipo.

Faltas, fueras, saques de banda y de meta: ninguna línea que analizar.

## Armado sugerido (solo patas de este agente; reglas del repo)
- La familia «tiros al arco» da 1,78 × 1,67 = 2,97 (catálogo) y no llega a 5,00; con una tercera de remates sería espejo (no). Para ≥ 5,00 hay que sumar patas de otros agentes: **córners Menos 12,0 @1,50** (7/8, D 5/6, col +1,1), **goles local Menos 1,5 @1,83** (8/8, col +0,2, apretada) o tarjetas total Más 4,5 @1,70 (sin árbitro, no cumple).
- Ejemplo: TA visitante Más 3,5 (1,67) + TA total Más 8,5 (1,78) + córners Menos 12,0 (1,50) = 4,46; con goles local Menos 1,5 (1,83) = 8,16 en catálogo (4 patas, precio real menor por correlación). 3 patas: TA total Más 8,5 + córners Menos 12,0 + goles local Menos 1,5 = 4,89 (< 5,00: no sirve sin cupón).
- Conflicto de guion: «tiros al arco Más» pide partido abierto; «córners Menos»/«goles Menos» piden cerrado. Elegir uno; mejor: TA visitante Más + goles/córners Menos solo si Chivas domina y Monterrey tira de lejos (poco coherente). Decidir con onces y precio real.

## Predicciones comprobables para el `guion`
- Tiros al arco totales ≥ 9 (línea 8,5) y Monterrey ≥ 4 al arco.
- Remates totales ≥ 24; Chivas más remates que Monterrey (esperado 13,4–12,1, ventaja pequeña).
- Sin línea (solo seguimiento): faltas totales 22–27; fueras ≤ 4; saques de meta totales ≥ 15.
