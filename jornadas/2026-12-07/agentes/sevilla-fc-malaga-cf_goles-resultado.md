# Sevilla FC – Málaga CF · goles y resultado (LaLiga, 7-dic 15:00 Bogotá)

Agente goles-resultado. Datos: `fichas/ficha_sevilla-fc-malaga-cf.json` (claves `goles`, `resultados`, `contexto`), `informes/..._resultado.json`, `betano/` (cuotas del 6-dic ≈ 21:32 Bogotá; **no se releyeron**, sin navegador), `notas/`, `contexto/`, `previas_flashscore/`, `sofascore/` (últimos 10 con sede y competición, leídos 6-dic 21:46 Bogotá) y `alineaciones_sofascore/` (onces **probables**, no oficiales). Estrategia leída: `estrategias/goles_resultado.md`.

## Enfoque de mercados
Pesan goles de equipo (Málaga marca), ambos marcan y resultado (Sevilla favorito 67 %). Goles totales: la línea principal de Betano es 2,5 (Más 1,80 / Menos 2,02) con 3,6 esperados en la ficha. 1T/2T y descanso/final: solo modelo y mercado.

## Línea revisada: «Málaga marca Más 0,5» @1,75 (combo BB principal y alternativa)

| Criterio | Dato | Referencia | n | Fuente | Cumple |
|---|---|---|---|---|---|
| Regularidad (últimos 10, cualquier sede) | Sevilla concedió ≥ 1 en **7 de 10**; Málaga marcó ≥ 1 en **8 de 10** | ≥ 7 y ≥ 7 | 10 + 10 | ficha `goles` (Sofascore) | **Sí** |
| Esperado vs línea | Málaga 1,55 = (1,4 a favor + 1,7 que concede Sevilla)/2 → colchón **+1,05** | informativo | 10 + 10 | ficha | n/a |
| Directos | La ficha trae **n = 0** (sin `ficha.h2h`). El crudo de Sofascore tiene 6 cruces de 2015–2018 (otra plantilla): no se usan | — | 0 | ficha / sofascore | sin dato |
| Modelo vs mercado | p modelo **0,547** (sim. 0,549) · mercado sin margen **0,540** · equilibrio de la cuota 0,571 · EV **−4,3 %** | informativo | — | informe | no es argumento |
| Alertas del modelo | 3 alertas: «el contexto mueve 13–18 pts sin hecho fresco» pero son de **faltas** (6 líneas con movimiento ≥ 10 pts, todas de faltas). En goles el contexto mueve ≤ 2,8 pts y ninguna línea de goles tiene `alerta`; modelo y mercado difieren ≤ 2,6 pts (no es el caso 22–48 pts) | — | — | informe | se reporta |
| Cuota | 1,75 → p·cuota−1 = −4,3 % (el modelo es casi el precio) | — | — | informe | informa, no decide |

**Cómo se descompone el 8 de 10 / 7 de 10 (cálculo propio con el crudo `sofascore/`, mismos 10 partidos; n pequeños, son pistas):**

| Corte | Málaga marcó ≥ 1 | Sevilla concedió ≥ 1 |
|---|---|---|
| Últimos 10 (ficha) | 8 de 10 | 7 de 10 |
| Solo LaLiga (8 + 8) | 6 de 8 | 6 de 8 |
| Solo LaLiga y sede de hoy (Málaga fuera / Sevilla en casa) | **2 de 4** (0-1 Osasuna, 1-2 Betis, 1-1 Alavés, 0-1 Getafe; 0,5 goles, xG a favor 0,70) | **2 de 4** (1-1 Betis, 0-0 Alavés, 2-0 Osasuna, 1-3 Barça; 1,0 goles, xG en contra 1,31) |

- Dos de los 8 de Málaga son Copa del Rey contra equipos de Tercera (2-0 y 3-0); Sevilla lleva 8-1 y 3-0 de Copa en su serie, que suben su «a favor» a 2,4 (en liga 1,6) pero no cambian lo que concede.
- Esperado con otros cortes (informativo, sin umbral): solo liga 1,56 (+1,06); liga con sede de hoy (0,5 + 1,0)/2 = **0,75 (+0,25)**; temporada de la tabla (Málaga GF 12 en 14 = 0,86; Sevilla GC 22 en 14 = 1,57) = **1,21 (+0,71)**. Con Poisson simple, solo orientativo: P(≥1) ≈ 79 % con 1,55, ≈ 70 % con 1,21, ≈ 53 % con 0,75. El 54–55 % de modelo y mercado queda cerca del corte más duro.

**Contexto leído (solo hechos de `notas/` y `contexto/`):**
- A favor: Málaga última (5 pts, GC 28 en 14, 0 victorias, «18 sin ganar» según Flashscore) **necesita ganar** → se abre; Sevilla también necesita ganar (5.º, 22 pts, un partido menos) y encaja 1,57 por partido en la temporada y 2,0 en sus 8 de liga; la simulación pone «Partido abierto (ambos marcan y 3+ goles)» como el guion más probable (29 %); Sevilla tiene ausentes González y Carmona y Málaga Dotor, Lobete y Garrido (Sofascore, once probable).
- En contra: Málaga marca 0,86 por partido en la temporada; fuera de casa 2 de 4 en liga; la previa de Flashscore anota que **ninguno de los últimos 5 de Málaga de visitante se decidió por más de 1 gol** (partidos cerrados); Sevilla en casa solo concede 1,0 en la muestra; la previa **no recomienda esta línea** (va por «2.ª parte con más goles», sin cuota).
- Discrepancia de fuentes: la previa de Flashscore pone Carmona y González en las bajas de **Málaga**; Sofascore los pone como ausentes de **Sevilla**. No se resolvió; sin once oficial.

**Veredicto de la pata: NEUTRAL.** La regularidad (7 y 8 de 10) y el colchón apoyan; el corte por sede y competición, el precio (equilibrio 57,1 % contra 54–55 % del modelo y del mercado) y la previa no lo confirman. Probabilidad honesta de la línea: entre ≈ 53 % y ≈ 70 % según el corte; el mercado dice 54 %.

## Ambos marcan y resultado: ¿qué encaja mejor con el guion?
Guion del repo (`notas/`): domina el local, ritmo abierto; la simulación: gana Sevilla 67,5 % · empate 19,9 % · Málaga 12,6 %; primer gol Sevilla 69 %, Málaga 25 %.

| Selección | Cuota | p modelo | p mercado s/margen | Local (Sevilla) | Visitante (Málaga) | Directos | Cumple |
|---|---|---|---|---|---|---|---|
| Ambos marcan: Sí | 1,95 | 0,473 | 0,475 | 7 de 10 | 6 de 10 | sin dato (n 0) | No |
| Ambos marcan: No | 1,78 | 0,527 | 0,525 | 3 de 10 | 4 de 10 | sin dato | No |
| Gana Sevilla (1) | 1,47 | 0,667 | 0,665 | 4 de 10 | 6 de 10 | sin dato | No |
| Empate (X) | 4,45 | 0,198 | 0,206 | 3 de 10 | 2 de 10 | sin dato | No |
| Gana Málaga (2) | 6,90 | 0,135 | 0,129 | 3 de 10 | 2 de 10 | sin dato | No |
| Sevilla o empate (1X) | 1,13 | 0,865 | 0,871 | 7 de 10 | 8 de 10 | sin dato | Sí |
| Málaga o empate (X2) | 2,75 | 0,333 | 0,335 | 6 de 10 | 4 de 10 | sin dato | No |
| No hay empate (12) | 1,20 | 0,802 | 0,794 | 7 de 10 | 8 de 10 | sin dato | Sí |

Lectura: con este guion encaja mejor «Málaga marca» que «ambos marcan»: la duda no es que Sevilla marque (modelo 87 % de que marque al menos 1), así que BTTS Sí paga más (1,95) pero con la misma probabilidad base más un requisito que ya casi se da y no cumple el 7 de 10 (Málaga 6). La victoria de Sevilla (1,47) no cumple (4 de 10) y 1X/12 cumplen pero pagan 1,13–1,20 (polvo de leche). Las tres confirman que el guion «Sevilla domina, Málaga marca de contra» es coherente, no que alguna sea más segura que el 54–55 % de la línea.

## Descanso/final y 1T/2T (solo modelo y mercado; sin regularidad por tiempo)
Betano ofrece resultado 1T (1: 1,98 · X: 2,37 · 2: 6,30), resultado 2T (1,78 · 2,75 · 5,80) y descanso/final (1/1 @2,12, X/1 @4,10, 1/X, 1/2, X/X, X/2, 2/1, 2/X, 2/2 más largos). Modelo vs mercado: 1T Sevilla 0,465 / 0,475; 1T empate 0,408 / 0,391; 2T Sevilla 0,519 / 0,529; 1/1 0,418 / 0,431; X/1 0,218 / 0,206. Goles 1T Más 0,5 @1,36 (0,695 / 0,711); 2T Más 1,5 @2,02 (0,452 / 0,466). Diferencias ≤ 2,5 pts (la mayor, 1T empate 40,8 % contra 39,1 %): el modelo no aporta nada distinto del precio. La previa de Flashscore sí va por «2.ª parte con más goles» (argumento de la previa: «Sevilla 44 goles en liga, 30 en segundas partes»; no cuadra con la tabla de Sofascore, GF 22 en 14, así que no se usa; la ficha no tiene goles por tiempo). Hay un mercado «htft_o» (1 @1,34 · X @1,91 · 2 @4,00) cuyo significado no está en el repo: no se interpreta.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
1. **Esperado de goles por equipo:** Sevilla 2,05 · Málaga 1,55 · total 3,6 (ficha); modelo 2,72 contra 2,80 de Betano. Con solo liga el total es ≈ 3,4; con sede de hoy cae mucho. → **a favor** de goles Más y de «Málaga marca», con la salvedad de los cortes por sede.
2. **Qué se juega y ritmo:** ambos necesitan ganar (`necesita_ganar` true en los dos) → partido que se abre en el 2T si nadie va por delante: **a favor**. `contexto/` añade «partido decisivo → primeros tiempos más cerrados» como «=», aunque en `notas/` `decisivo` es false (viene de importancia «alta»): se trata como neutral. Derbi: true.
3. **Bajas y once:** onces probables, sin oficial. Sevilla: ausentes González y Carmona; Málaga: Dotor, Lobete, Garrido (posiciones no están en el repo). → **sin dato** para juzgar el efecto en goles.
4. **Alertas del modelo:** goles sin alerta; las 3 alertas del partido son de faltas. Modelo ≈ mercado en goles: **no es argumento a favor ni en contra** (el modelo hereda el precio).
5. **Ambos marcan:** Sevilla 7 de 10, Málaga 6 de 10, directos sin dato: **no cumple**; equipo que no deja el arco en cero: Sevilla concede en 7 de 10 (6 de 8 en liga). → **neutral/en contra** de BTTS Sí como mejor vehículo.
6. **Resultado/doble oportunidad:** 1 → 4 de 10 y 6 de 10 (no cumple); 1X y 12 cumplen (7 y 8 de 10) a 1,13 y 1,20. Precio sin margen: Sevilla 66,5 %. → **neutral**.
7. **Descanso/final y 1T/2T:** solo modelo y mercado (arriba). → **sin dato** de regularidad.
8. **Hándicap de Betano (europeo):** no se revisó; no es parte de la tarea. → **sin dato**.

## Predicción comprobable para el `guion`
- **«Málaga marca al menos 1 gol en los 90 minutos»** (Málaga Más 0,5 @1,75; p modelo 0,55; ≥ 1,35 ✓). Falla con 0-0 o con victoria de Sevilla sin recibir gol (1-0, 2-0, 3-0); en la serie de Málaga pasó fuera en 0-1 Osasuna y 0-1 Getafe.
- Complementaria sin cuota propia: «Sevilla marca primero» (modelo 69 %, sin mercado directo leído).

#### Líneas de goles de Betano (de la ficha, todas)
_Los goles de la muestra son del partido completo (90 min + descuento); sin goles por tiempo no hay ficha de 1T/2T._
Muestra: local 10, visitante 10, directos 0. Esperado: local 2.05, visitante 1.55, **total 3.6** (local 2.4 a favor / 1.7 en contra; visitante 1.4 / 1.7).

**total**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.05 · col +3.1 · L 9 de 10 · V 10 de 10 ✓ | @10.0 · col -3.1 · L 1 de 10 · V 0 de 10 |
| 1.5 | @1.27 · col +2.1 · L 9 de 10 · V 8 de 10 ✓ | @3.8 · col -2.1 · L 1 de 10 · V 2 de 10 |
| 2.0 | @1.4 · col +1.6 · L 7 de 10 · V 5 de 10 | @3.05 · col -1.6 · L 1 de 10 · V 2 de 10 |
| 2.25 | @1.62 · col +1.4 · L 7 de 10 · V 5 de 10 | @2.37 · col -1.4 · L 1 de 10 · V 2 de 10 |
| 2.5 | @1.8 · col +1.1 · L 7 de 10 · V 5 de 10 | @2.02 · col -1.1 · L 3 de 10 · V 5 de 10 |
| 2.75 | @2.02 · col +0.8 · L 6 de 10 · V 2 de 10 | @1.83 · col -0.8 · L 3 de 10 · V 5 de 10 |
| 3.0 | @2.4 · col +0.6 · L 6 de 10 · V 2 de 10 | @1.6 · col -0.6 · L 3 de 10 · V 5 de 10 |
| 3.25 | @2.7 · col +0.3 · L 6 de 10 · V 2 de 10 | @1.5 · col -0.3 · L 3 de 10 · V 5 de 10 |
| 3.5 | @2.95 · col +0.1 · L 6 de 10 · V 2 de 10 | @1.4 · col -0.1 · L 4 de 10 · V 8 de 10 |
| 4.5 | @5.4 · col -0.9 · L 4 de 10 · V 2 de 10 | @1.16 · col +0.9 · L 6 de 10 · V 8 de 10 |
| 5.5 | @9.75 · col -1.9 · L 3 de 10 · V 2 de 10 | @1.06 · col +1.9 · L 7 de 10 · V 8 de 10 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.12 · col +1.6 · L 9 de 10 · V 8 de 10 ✓ | @5.6 · col -1.6 · L 1 de 10 · V 2 de 10 |
| 1.5 | @1.57 · col +0.6 · L 5 de 10 · V 4 de 10 | @2.3 · col -0.6 · L 5 de 10 · V 6 de 10 |
| 2.5 | @2.7 · col -0.5 · L 4 de 10 · V 2 de 10 | @1.42 · col +0.5 · L 6 de 10 · V 8 de 10 |
| 3.5 | @5.1 · col -1.4 · L 2 de 10 · V 2 de 10 | @1.14 · col +1.4 · L 8 de 10 · V 8 de 10 ✓ |
| 4.5 | @9.0 · col -2.5 · L 1 de 10 · V 1 de 10 | @1.04 · col +2.5 · L 9 de 10 · V 9 de 10 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.75 · col +1.1 · L 7 de 10 · V 8 de 10 ✓ | @2.02 · col -1.1 · L 3 de 10 · V 2 de 10 |
| 1.5 | @4.35 · col +0.1 · L 5 de 10 · V 4 de 10 | @1.19 · col -0.1 · L 5 de 10 · V 6 de 10 |
| 2.5 | @9.75 · col -0.9 · L 4 de 10 · V 2 de 10 | @1.03 · col +0.9 · L 6 de 10 · V 8 de 10 |

## Límites
- Cuotas del 6-dic ≈ 21:32 Bogotá, una sola lectura (no se releyó Betano ni se leyeron onces oficiales); onces probables de Sofascore del 6-dic 21:46 Bogotá.
- Muestra de 10 por equipo en cualquier sede; los cortes por sede y competición son cálculos propios del agente sobre el mismo crudo (n de 4 a 6): son pistas, no criterios de la ficha, y no tienen respaldo medido.
- Los criterios de la estrategia vienen de tipsters sin resultados verificados; el modelo hereda el precio (difiere ≤ 3 pts en goles) y no aporta una segunda opinión independiente.
- Sin goles por tiempo no hay regularidad 1T/2T; el significado de «htft_o» de Betano no está en el repo.
- Posición de los ausentes no leída; discrepancias de bajas entre previa de Flashscore y Sofascore sin resolver.
