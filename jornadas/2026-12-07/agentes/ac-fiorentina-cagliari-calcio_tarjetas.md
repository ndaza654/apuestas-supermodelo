# Fiorentina – Cagliari · tarjetas (7-dic-2026, 14:45 Bogotá)

Enfoque de mercados: aquí solo equipo y partido (el «tarjeta Sí/No» de jugadores es del agente `jugadores`). Tarea: revisar la pata **«Cagliari tarjetas Más 1,5»** (visitante, Betano @1,57) del combo principal de `bb/bb_boost_resumen.json` (goles Más 2,5 + córners Menos 10,0 + tarjetas Cagliari Más 1,5; precio 5,72 ESTIMADO).

Fuentes: `fichas/ficha_ac-fiorentina-cagliari-calcio.json` (Sofascore, 10 partidos Fiorentina y **8** Cagliari: en Como y Atalanta Sofascore no trae tarjetas), `sofascore/<clave>.json` (h2h y desglose por sede), `arbitros/` (ValueStats, leído 6-dic ~22:02), `notas/`, `contexto/`, `betano/` (cuotas leídas 6-dic ~21:32 Bogotá; NO releídas hoy, sin onces oficiales).

**Límite de la unidad:** Betano cuenta puntos (amarilla 1, roja 2); la serie solo trae amarillas y queda POR DEBAJO si hubo rojas. «Más 1,5» = 2 o más puntos; una roja sola ya la cumple, así que el error de la serie va en contra de la pata, pero es pequeño (sin rojas visibles). No hay estadística de tarjetas por tiempo (las líneas 1T no tienen ficha).

## Líneas que ofrece Betano (tarjetas)
Total 0,5–7,5; 1T 0,5 y 1,5; Fiorentina 0,5/1,5/2,5; Cagliari 1,5/2,5/3,5; «Ambos con N» (N=1, 2); «Equipo con más tarjetas».

## Lectura de tarjetas (cada punto de `estrategias/tarjetas_faltas.md`)
Pata analizada: **Cagliari Más 1,5 @1,57**.

1. **Árbitro (Bonacina, ValueStats).** La nota del combo cita «4,12 amarillas y 0,13 rojas»: es el promedio de sus 84 partidos de **todas** las categorías (Serie B 4,8–5,4 y Serie C ≈ 4,6 lo suben). En **Serie A**: 20 partidos (2024-25 a 2026-27), 62 amarillas y 2 rojas = **3,10 amarillas, ≈ 3,30 puntos por partido** (2026-27: 4 partidos, 2,25 amarillas); faltas Serie A ≈ 26,2. Sus últimos 20 (todas las categorías): 3,45 amarillas + 0,15 rojas; **los últimos 10 promedian 2,40 tarjetas**; superó 3,5 en 60 %, 4,5 en 30 %. Reparto: **visitantes 2,05 amarillas contra 1,40 locales** (n 20, «no prueba favoritismo»). Lectura: nivel de liga bajo (en contra del total y de «Más» en general), pero el reparto sesgado al visitante apoya a Cagliari. Confianza baja (muestra de Serie A 20, cuatro de ellos esta temporada). → **Neutral** (en contra del total, a favor del lado visitante).
2. **Qué se juegan.** Serie A ronda 14; Fiorentina 16.ª (9 pts, GF 17 GC 29) sin ganar en 9 de local (6 E, 3 D) y `necesita_ganar`; Cagliari `le_sirve_empate`, 4 derrotas seguidas fuera. No es derbi; `notas.decisivo = false` (el texto de `contexto/` dice «partido decisivo»: no lo cuento, la nota no lo respalda). → **A favor (leve)**: el que necesita ganar presiona, el otro corta con faltas tácticas.
3. **Estilo.** Guion base: Fiorentina domina, ritmo abierto. Cagliari defiende y es el que recibe el partido; faltas esperadas del partido **23,2** (Cagliari 12,05; entre ≤ 21 que baja y ≥ 26 que sube: zona neutra). «El favorito comete menos faltas» (tipster) apunta al Cagliari. → **A favor (leve)**.
4. **Marcador.** El combo mismo exige goles Más 2,5. Con goleada tarjetas bajan (tipster); un 1-0 tardío las subiría. Dependencia entre las patas **no modelada** (conjunto de las 3 patas: Fiorentina 3 de 10, Cagliari 2 de 8). → **Sin dato / en contra leve** (tensión interna del combo).
5. **Faltas esperadas:** 23,2 total. → **Neutral**.
6. **Directos (n 6, Serie A 2023-10 a 2026-01, `ficha.h2h` de Sofascore).** Cagliari ≥ 2 amarillas en **5 de 6** (3,4,2,2,2,1: tres de los cinco con exactamente 2); total medio 4,7. → **A favor** (n pequeño, equipos de otras plantillas).
7. **Regularidad (Cagliari Más 1,5).** Fiorentina concede ≥ 2 a sus rivales en **6 de 10**; Cagliari recibe ≥ 2 en **6 de 8**. Cumple 7 de 10 en ambos: **NO cumple** (el combo ya lo declara). Esperado Cagliari = (2,38 a favor + 1,8 que concede Fiorentina)/2 = **2,09**, colchón **+0,6** (informativo). Detalle que matiza: la media 2,38 la sube un 6 en Lazio (resto: 0-3); la mediana es 2 y de los 6 aciertos propios 3 son exactamente 2 (margen de una tarjeta). **Por sede:** Cagliari de visitante (n 4 con dato) 6,1,2,0 → **2 de 4**; de local 2,3,3,2 → 4 de 4. Fiorentina de local concede ≥ 2 en 4 de 5. Últimos 3 de Cagliari con dato (2,3,6): los tres ≥ 2. → **En contra por conteo (no cumple); a favor por colchón y racha.**
   - «Ambos con N» (series propias, dependencia no modelada): N=1 «Sí» @1,38 (Fiorentina 10/10, Cagliari 7/8); N=2 «Sí» @2,82 / «No» @1,40: Fiorentina ≥ 2 en 8/10, Cagliari 6/8 (independientes 0,60; con esperado + Poisson 0,33).
   - «Equipo con más tarjetas»: Betano Cagliari **1,91**, Fiorentina 3,30, empate 3,60. Con esperados 1,77 vs 2,09 y Poisson: Cagliari 46 %, Fiorentina 33 %, empate 21 % (la Poisson ignora la dependencia entre equipos).
8. **Nivel europeo (×1,04 / ×1,06):** no aplica (Serie A, no competición UEFA). → **Sin dato.**

## Probabilidad y cuota de la pata (informa, no decide)
Cuota 1,57 → equilibrio 63,7 %. p del modelo 0,59 (EV −7,4 %); Poisson con 2,09: 0,62 (EV −3 %); mezcla de frecuencias (6/8 y 6/10) 0,675 (EV +6 %); si se quita el 6 de Lazio el esperado baja a ≈ 1,9 y Poisson a 0,57. Rango razonable 0,57–0,67: **EV entre −10 % y +6 %, alrededor del equilibrio**. La cuota no es una ventaja ni un error; la pata vale lo que dice el precio. La pata cumple la condición de BB de ≥ 1,50 con 1,57 (cuota de 6-dic, sin relectura hoy).

## Veredicto sobre la pata «Cagliari Más 1,5»: **NEUTRAL**
- Apoya: esperado 2,09 (+0,6), racha (3 de 3 ≥ 2), directos 5/6, árbitro reparte más al visitante (2,05 contra 1,40), Fiorentina necesita ganar y Cagliari defiende, Betano mismo lo ve el equipo con más tarjetas (1,91).
- Contradice: no cumple el 7 de 10 (6/10 y 6/8), de visitante 2 de 4, tres aciertos con margen de una sola tarjeta, Serie A del árbitro ≈ 3,1 amarillas (no 4,12) y 2,40 en sus últimos 10, faltas esperadas 23,2, y el combo pide goles Más 2,5 (una goleada baja tarjetas).
- Corrección a la nota del combo: el 4,12 del árbitro es de todas las categorías; en Serie A son ≈ 3,1 amarillas por partido. La pata se sostiene por contexto y colchón, no por el árbitro.

## Predicción comprobable para el `guion`
«Cagliari suma **2 o más puntos de tarjetas** (Betano visitante Más 1,5 @1,57; ≥ 1,35 ✓). Se da si Cagliari ve ≥ 2 amarillas (o una roja).» Se califica con las tarjetas del equipo (Sofascore incidents, sin cuerpo técnico). Si falla, lo más probable es partido de pocas tarjetas (árbitro bajo) o goleada temprana.

## Límites
Cuotas del 6-dic ~21:32 (no releídas), sin onces oficiales (De Gea en duda), Cagliari con 8 de 10 partidos con tarjetas, solo amarillas, sin tarjetas por tiempo, sin estadística de árbitro por equipo ni de rojas por sede, árbitro con 4 partidos de Serie A esta temporada, dependencia entre equipos y entre las patas del combo no modelada.
