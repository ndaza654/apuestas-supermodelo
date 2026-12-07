# AC Fiorentina – Cagliari · goles y resultado (Serie A, 7-dic 14:45 Bogotá)

Agente goles-resultado. Datos: `fichas/ficha_ac-fiorentina-cagliari-calcio.json` (claves `goles`, `resultados`, `contexto`), `informes/..._resultado.json`, `betano/` (cuotas del 6-dic ≈ 21:32 Bogotá; **no se releyeron**, sin navegador), `notas/`, `contexto/`, `previas_flashscore/`, `sofascore/` (últimos 10 con sede y competición, leídos 6-dic 21:46 Bogotá) y `alineaciones_sofascore/` (onces **probables**, no oficiales). Estrategia leída: `estrategias/goles_resultado.md`.

## Enfoque de mercados
Pesa la línea de goles totales 2,5 (Más 1,72 / Menos 2,12; esperado 2,9), después ambos marcan (Sí 1,67) y el resultado (Fiorentina 1,75, pero con 6 empates en 9 de local). 1T/2T y descanso/final: solo modelo y mercado.

## Línea revisada: «goles totales Más 2,5» @1,72 (combo BB principal y alternativa)

| Criterio | Dato | Referencia | n | Fuente | Cumple |
|---|---|---|---|---|---|
| Regularidad (últimos 10, cualquier sede) | Fiorentina **8 de 10** (7 de 9 en Serie A); Cagliari **4 de 10** | ≥ 7 y ≥ 7 | 10 + 10 | ficha `goles` (Sofascore) | **No** (Cagliari) |
| Esperado vs línea | Fiorentina 1,6 = (1,5 + 1,7 que concede Cagliari)/2; Cagliari 1,3 = (0,8 + 1,8)/2; total **2,9** → colchón **+0,4** | informativo | 10 + 10 | ficha | n/a |
| Directos | **4 de 6** con más de 2,5 (3-0, 3-2, 1-0, 2-1, 1-1, 1-2 desde oct-2023; el último, 1-2 del 24-ene-2026) | pista | 6 | ficha (Sofascore) | n/a (no es un umbral) |
| Modelo vs mercado | p modelo **0,551** (sim. 0,548) · mercado sin margen **0,556** · equilibrio de la cuota 0,581 · EV **−5,2 %** | informativo | — | informe | no es argumento |
| Alertas del modelo | `alertas` vacías; goles: modelo y mercado difieren ≤ 1,3 pts, contexto mueve ≤ 0,8 pts | — | — | informe | se reporta |
| Cuota | 1,72 → p·cuota−1 = −5,2 % | — | — | informe | informa, no decide |

**Por qué Cagliari sale 4 de 10 (cálculo propio con el crudo `sofascore/`, n pequeños):**

| Corte | Fiorentina | Cagliari |
|---|---|---|
| Más de 2,5, últimos 10 | 8 de 10 | 4 de 10 |
| Con la sede de hoy | **En casa 4 de 5** (3 de 4 en Serie A: 2-2 Juve, 2-2 Atalanta, 1-3 Como, 1-1 Napoli; 3-0 Pisa en Copa) | **Fuera 4 de 6** (0-2 Como, 1-2 Lazio, 2-4 Roma, 0-4 Monza, 1-0 Udinese, 2-1 Atalanta) |
| Con la otra sede | Fuera 4 de 5 | **En casa 0 de 4** (0-1 Milan, 1-0 Frosinone, 0-2 Bologna, 1-1 Juve) |
| Goles por partido (a favor / en contra) | En casa (4 de liga) 1,5 / 2,0 | Fuera (6) 1,0 / 2,17 |
| xG por partido (a favor / en contra) | En casa (4) 1,71 / 1,61 | Fuera (6) 1,51 / 1,77 |

- El 4 de 10 del Cagliari lo ponen sus partidos en casa (0 de 4); fuera, que es su sede de hoy, es 4 de 6. Juntando «Fiorentina en casa + Cagliari fuera» da 8 de 11 (73 %), muestra chica y no es el criterio de la ficha.
- xG de ambos con sede de hoy: (1,71 + 1,77)/2 = 1,74 y (1,51 + 1,61)/2 = 1,56 → total ≈ 3,3; con los 10 sin sede ≈ 3,0 (Poisson simple P(≥3) ≈ 55–57 %, solo orientativo; coincide con el 55 % de modelo y mercado).

**Contexto leído (solo hechos de `notas/` y `contexto/`):**
- A favor: Fiorentina 16.ª (9 pts, GF 17, **GC 29 en 13** = 2,2 por partido) **necesita ganar**; Cagliari lleva 4 derrotas seguidas fuera y en esos 4 hubo 2, 3, 6 y 4 goles totales; la previa de Flashscore va por **Más 2,5** («Fiorentina: 11 partidos de Serie A con más de 2,5 goles, máximo compartido»; «Cagliari encaja en ambas partes en sus últimos 4 de visitante»), sin cuota anotada; ausentes Fiorentina: Croci, Pongračić, Viery (Sofascore) y Cagliari: Felici, Kofler, Mina (las posiciones no están en el repo); el «partido abierto (ambos marcan y 3+ goles)» es el guion más probable de la simulación (32,8 %).
- En contra: a Cagliari **le sirve el empate** (no tiene por qué arriesgar); Cagliari marca 0,8 por partido y los partidos del Cagliari traen 1,3 goles en los últimos 3 contra 2,5 de promedio; Fiorentina lleva 6 empates y 3 derrotas en 9 de local (marcadores como 1-1 y 0-0 quedan bajo la línea); «partido decisivo → primeros tiempos más cerrados» («=», viene de importancia «alta»; en `notas/` `decisivo` es false); De Gea en duda según Flashscore aunque está en el once probable de Sofascore.
- Discrepancia de fuentes en bajas: la previa de Flashscore lista Fiorentina: Parisi, Pongračić, Sottil, Viery y Cagliari: Felici, Kofler, Literta, Mina; Sofascore trae Croci en vez de Parisi y Sottil, y no trae a Literta. Sin once oficial.

**Veredicto de la pata: APOYA, con respaldo de contexto y sede, no de la regularidad.** El conteo de la ficha no cumple (Cagliari 4 de 10) y esa cifra es engañosa por el corte de sede; el contexto (encaja 2,2, 4 derrotas fuera, previa por Más 2,5) y el corte por sede lo respaldan. Pero el precio ya lo sabe: 55,1–55,6 % contra equilibrio 58,1 %. Probabilidad honesta ≈ 55 % (modelo y mercado), quizá algo más por sede; **no es una pata sólida**: el combo la marca con solidez 0,0.

## Ambos marcan y resultado: ¿qué encaja mejor con el guion?
Guion del repo (`notas/`): domina el local, ritmo abierto; la simulación: gana Fiorentina 57,6 % · empate 23,4 % · Cagliari 19,0 %; primer gol Fiorentina 62 %, Cagliari 33 %.

| Selección | Cuota | p modelo | p mercado s/margen | Local (Fiorentina) | Visitante (Cagliari) | Directos (n 6) | Cumple |
|---|---|---|---|---|---|---|---|
| Ambos marcan: Sí | 1,67 | 0,563 | 0,564 | 7 de 10 | 4 de 10 | 4 de 6 | No |
| Ambos marcan: No | 2,10 | 0,437 | 0,436 | 3 de 10 | 6 de 10 | 2 de 6 | No |
| Gana Fiorentina (1) | 1,75 | 0,569 | 0,556 | 2 de 10 | 6 de 10 | 4 de 6 | No |
| Empate (X) | 3,85 | 0,236 | 0,244 | 3 de 10 | 1 de 10 | 1 de 6 | No |
| Gana Cagliari (2) | 4,65 | 0,196 | 0,200 | 5 de 10 | 3 de 10 | 1 de 6 | No |
| Fiorentina o empate (1X) | 1,22 | 0,805 | 0,800 | 5 de 10 | 7 de 10 | 5 de 6 | No |
| Cagliari o empate (X2) | 2,15 | 0,431 | 0,444 | 8 de 10 | 4 de 10 | 2 de 6 | No |
| No hay empate (12) | 1,25 | 0,764 | 0,756 | 7 de 10 | 9 de 10 | 5 de 6 | Sí |

Lectura: «ambos marcan Sí» (1,67) y «Más 2,5» (1,72) tienen casi la misma probabilidad (56,3 % y 55,1 %) y encajan igual de bien con el guion abierto; BTTS Sí cumple en la Fiorentina (7 de 10; en casa 4 de 5) pero no en Cagliari (4 de 10, 3 de 6 fuera, y marcó en 4 de 6 fuera; no marcó en Como ni en Monza). BTTS Sí paga menos pero exige menos (basta 1-1) y se da 4 de 6 en los directos. El resultado encaja peor: «Fiorentina gana» solo 2 de 10 en la serie (6 empates en 9 de local según la previa) y no cumple; «no hay empate» (1,25) cumple, pero choca con esos empates en casa. Si se quiere un vehículo del guion «abierto», BTTS Sí y Más 2,5 son equivalentes en probabilidad; Más 2,5 exige 3 goles (no sirve el 1-1 ni 2-0 sin respuesta) y BTTS Sí no sirve el 3-0 (como los 0-3 de Monza y 3-0 de Pisa de la serie).

## Descanso/final y 1T/2T (solo modelo y mercado; sin regularidad por tiempo)
Betano ofrece resultado 1T (1: 2,25 · X: 2,30 · 2: 4,75), resultado 2T (2,05 · 2,67 · 4,20) y descanso/final (1/1 @2,62, X/1 @4,60, X/X @5,80, 2/2 @7,60, X/2 @10,00, otros más largos). Modelo vs mercado: 1T empate 0,412 / 0,404 (el resultado más probable al descanso); 1T Fiorentina 0,407 / 0,413; 2T Fiorentina 0,455 / 0,454; 1/1 0,342 / 0,345; X/1 0,193 / 0,185. Goles 1T Más 0,5 @1,35 (0,715 / 0,716); 2T Más 1,5 @1,93 (0,480 / 0,489). Diferencias ≤ 2 pts: el modelo repite el precio. Un 1T más cerrado (empate al descanso lo más probable) es coherente con el punto 2 de la estrategia, y con un 2T más abierto. Mercado «htft_o» (1 @1,50 · X @1,78 · 2 @3,00) sin significado en el repo: no se interpreta.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
1. **Esperado de goles por equipo:** Fiorentina 1,6 · Cagliari 1,3 · total 2,9 (ficha); modelo 2,86 contra 2,90 de Betano; con xG y sede de hoy ≈ 3,3. → **a favor** leve (+0,4 de colchón).
2. **Qué se juega y ritmo:** Fiorentina necesita ganar (si no va por delante, se abre en el 2T) → a favor; a Cagliari le sirve el empate → en contra; «partido decisivo/primeros tiempos cerrados» como neutral. Resultado neto: **neutral**, con 2T más abierto que 1T.
3. **Bajas y once:** Fiorentina sin Croci, Pongračić, Viery; Cagliari sin Felici, Kofler, Mina; once probable (no oficial); De Gea en duda. Posiciones no están en el repo: **sin dato** del efecto en goles, aunque son 3 y 3 ausentes.
4. **Alertas del modelo:** `alertas` vacías; modelo ≈ mercado. **No es argumento a favor ni en contra.**
5. **Ambos marcan:** Fiorentina 7 de 10, Cagliari 4 de 10, directos 4 de 6: **no cumple**; Cagliari marcó en 6 de 10 (no marcó en Como ni en Monza fuera) y Fiorentina concedió en 9 de 10. → **neutral**.
6. **Resultado/doble oportunidad:** 1 → 2 de 10 y 6 de 10 (no cumple; directos 4 de 6); 12 cumple (7 y 9) a 1,25; 1X no cumple (5 de 10 en Fiorentina). Precio sin margen: Fiorentina 55,6 %, empate 24,4 %. → **en contra** de apoyar a la Fiorentina por regularidad; la X pesa por los empates en casa.
7. **Descanso/final y 1T/2T:** solo modelo y mercado (arriba). → **sin dato** de regularidad.
8. **Hándicap de Betano (europeo):** no se revisó. → **sin dato**.

## Predicción comprobable para el `guion`
- **«Más de 2,5 goles en los 90 minutos»** (@1,72; p modelo 0,55; ≥ 1,35 ✓). Falla con 0-0, 1-0, 0-1, 1-1, 2-0, 0-2 (en la serie: 1-1 con el Napoli, 0-1 con el Udinese).
- Complementaria: «ambos marcan Sí» (@1,67; p 0,56): falla con cualquier 1-0, 2-0, 3-0 o 0-0. Si el guion abierto se cumple, ambas se dan juntas con 2-1, 2-2, 1-2; no se dan con 3-0.

#### Líneas de goles de Betano (de la ficha, todas)
_Los goles de la muestra son del partido completo (90 min + descuento); sin goles por tiempo no hay ficha de 1T/2T._
Muestra: local 10, visitante 10, directos 6. Esperado: local 1.6, visitante 1.3, **total 2.9** (local 1.5 a favor / 1.8 en contra; visitante 0.8 / 1.7).

**total**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.05 · col +2.4 · L 10 de 10 · V 10 de 10 · D 6 de 6 ✓ | @10.25 · col -2.4 · L 0 de 10 · V 0 de 10 · D 0 de 6 |
| 1.5 | @1.25 · col +1.4 · L 9 de 10 · V 7 de 10 · D 5 de 6 ✓ | @4.05 · col -1.4 · L 1 de 10 · V 3 de 10 · D 1 de 6 |
| 2.0 | @1.36 · col +0.9 · L 8 de 10 · V 4 de 10 · D 4 de 6 | @3.3 · col -0.9 · L 1 de 10 · V 3 de 10 · D 1 de 6 |
| 2.25 | @1.55 · col +0.7 · L 8 de 10 · V 4 de 10 · D 4 de 6 | @2.52 · col -0.7 · L 1 de 10 · V 3 de 10 · D 1 de 6 |
| 2.5 | @1.72 · col +0.4 · L 8 de 10 · V 4 de 10 · D 4 de 6 | @2.12 · col -0.4 · L 2 de 10 · V 6 de 10 · D 2 de 6 |
| 2.75 | @1.93 · col +0.1 · L 4 de 10 · V 2 de 10 · D 1 de 6 | @1.91 · col -0.1 · L 2 de 10 · V 6 de 10 · D 2 de 6 |
| 3.0 | @2.22 · col -0.1 · L 4 de 10 · V 2 de 10 · D 1 de 6 | @1.7 · col +0.1 · L 2 de 10 · V 6 de 10 · D 2 de 6 |
| 3.25 | @2.52 · col -0.3 · L 4 de 10 · V 2 de 10 · D 1 de 6 | @1.55 · col +0.3 · L 2 de 10 · V 6 de 10 · D 2 de 6 |
| 3.5 | @2.77 · col -0.6 · L 4 de 10 · V 2 de 10 · D 1 de 6 | @1.45 · col +0.6 · L 6 de 10 · V 8 de 10 · D 5 de 6 |
| 4.5 | @4.9 · col -1.6 · L 1 de 10 · V 1 de 10 · D 1 de 6 | @1.18 · col +1.6 · L 9 de 10 · V 9 de 10 · D 5 de 6 ✓ |
| 5.5 | @8.75 · col -2.6 · L 1 de 10 · V 1 de 10 · D 0 de 6 | @1.07 · col +2.6 · L 9 de 10 · V 9 de 10 · D 6 de 6 ✓ |

**local**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.15 · col +1.1 · L 8 de 10 · V 8 de 10 · D 6 de 6 ✓ | @4.9 · col -1.1 · L 2 de 10 · V 2 de 10 · D 0 de 6 |
| 1.5 | @1.7 · col +0.1 · L 4 de 10 · V 5 de 10 · D 3 de 6 | @2.07 · col -0.1 · L 6 de 10 · V 5 de 10 · D 3 de 6 |
| 2.5 | @3.05 · col -0.9 · L 2 de 10 · V 2 de 10 · D 2 de 6 | @1.34 · col +0.9 · L 8 de 10 · V 8 de 10 · D 4 de 6 ✓ |
| 3.5 | @6.0 · col -1.9 · L 1 de 10 · V 2 de 10 · D 0 de 6 | @1.11 · col +1.9 · L 9 de 10 · V 8 de 10 · D 6 de 6 ✓ |
| 4.5 | @10.25 · col -2.9 · L 0 de 10 · V 0 de 10 · D 0 de 6 | @1.03 · col +2.9 · L 10 de 10 · V 10 de 10 · D 6 de 6 ✓ |

**visitante**

| Línea | Más | Menos |
|---|---|---|
| 0.5 | @1.45 · col +0.8 · L 9 de 10 · V 6 de 10 · D 4 de 6 | @2.62 · col -0.8 · L 1 de 10 · V 4 de 10 · D 2 de 6 |
| 1.5 | @3.1 · col -0.2 · L 7 de 10 · V 2 de 10 · D 2 de 6 | @1.34 · col +0.2 · L 3 de 10 · V 8 de 10 · D 4 de 6 |
| 2.5 | @7.2 · col -1.2 · L 2 de 10 · V 0 de 10 · D 0 de 6 | @1.07 · col +1.2 · L 8 de 10 · V 10 de 10 · D 6 de 6 ✓ |

## Límites
- Cuotas del 6-dic ≈ 21:32 Bogotá, una sola lectura (no se releyó Betano ni se leyeron onces oficiales); onces probables de Sofascore del 6-dic 21:46 Bogotá.
- Muestra de 10 por equipo en cualquier sede; los cortes por sede y competición son cálculos propios del agente sobre el mismo crudo (n de 4 a 6): son pistas, no criterios de la ficha, y no tienen respaldo medido.
- Los criterios de la estrategia vienen de tipsters sin resultados verificados; el modelo hereda el precio (difiere ≤ 3 pts en goles) y no aporta una segunda opinión independiente.
- Sin goles por tiempo no hay regularidad 1T/2T; el significado de «htft_o» de Betano no está en el repo.
- Posición de los ausentes no leída; discrepancias de bajas entre previa de Flashscore y Sofascore sin resolver.
