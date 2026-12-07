# Sevilla – Málaga · tarjetas (7-dic-2026, 15:00 Bogotá)

Enfoque de mercados: solo equipo y partido. Tarea: ¿hay una línea de tarjetas que encaje con el guion (Sevilla domina, Málaga último sin ganar)?

Fuentes: `fichas/ficha_sevilla-fc-malaga-cf.json` (Sofascore; Sevilla 10, Málaga 9 partidos: en Copa vs Coria Sofascore no trae tarjetas), `sofascore/<clave>.json` (h2h, sedes), `arbitros/` (ValueStats, 6-dic ~22:02), `notas/`, `contexto/`, `betano/` (cuotas 6-dic ~21:32 Bogotá, sin releer hoy; sin onces oficiales).

**Límite de la unidad:** Betano en puntos (amarilla 1, roja 2); la serie solo trae amarillas y queda por debajo si hubo rojas (Maeso: 0,12 rojas/partido en su historial). Sin estadística de tarjetas por tiempo: las líneas 1T (Más 1,5 @1,75; 2,5 @2,92) no tienen ficha.

## Líneas que ofrece Betano
Total 1,5–9,5; 1T 1,5 y 2,5; Sevilla 1,5/2,5/3,5; Málaga 1,5/2,5/3,5; «Ambos con N» (1: Sí 1,14; 2: Sí 1,70 / No 2,07); «Equipo con más tarjetas»: Sevilla 2,95, empate 4,35, **Málaga 1,88**.

## Lectura de tarjetas (cada punto de `estrategias/tarjetas_faltas.md`)
1. **Árbitro (Hernández Maeso, ValueStats).** La nota cita 4,53 amarillas: es de 101 partidos (incluye Segunda). En **LaLiga**: 65 partidos, 285 amarillas y 6 rojas = **4,38 amarillas, ≈ 4,57 puntos**; pero por temporada es muy irregular: 2026-27 4,50 (n 8, 2 rojas), 2025-26 **3,21** (n 19), 2024-25 5,11, 2023-24 4,79. Faltas LaLiga ≈ 25,0. Sus últimos 20 (todas): 3,70 amarillas + 0,15 rojas (≈ 4,0 puntos); superó 3,5 en 50 %, 4,5 en 35 %, 5,5 en 20 %; últimos 10: 4,20. Locales 1,95 amarillas, visitantes 1,75 (sin sesgo claro, no favorece la tesis «Málaga más»). → **Neutral hacia en contra de totales altos** (≈ 4,0–4,6 puntos frente a los 5,7 esperados de la ficha).
2. **Qué se juegan.** Sevilla 5.º (22 pts, un partido menos) `necesita_ganar`; Málaga 20.º (5 pts, 0 victorias en 14; 18 sin ganar en Primera) `necesita_ganar`; `derbi = true` (andaluz; la intensidad no está medida). `decisivo = false` en notas (el texto «partido decisivo» de `contexto/` no lo cuento). → **A favor (leve).**
3. **Estilo.** Sevilla domina (modelo 68 %/21 %/12 %). Pero «el favorito comete menos faltas» **no se ve en los datos**: Sevilla comete 15,1 faltas (la más alta de las dos series) y recibe 3,4 amarillas; Málaga 11,7 y 2,33. Faltas esperadas 25,05 (zona neutra, justo debajo de 26). → **En contra del guion, a favor de tarjetas del Sevilla.**
4. **Marcador.** Guion de ventaja local y ritmo abierto: si hay goleada tardía o temprana, tarjetas bajan (tipster); la nota de guion dice «goles esperados ≈ 3,6» pero el modelo da 2,72 y Betano 2,8 (inconsistencia mía que no resuelvo). → **Sin dato / en contra leve.**
5. **Faltas esperadas:** 25,05. → **Neutral.**
6. **Directos:** `ficha.h2h` = 0 (tarjetas n 0). Sofascore lista 6 de 2015-2018, de otra era; no se usan. → **Sin dato.**
7. **Regularidad (X de n por equipo, «ambos» = cumple ≥ 7 en los dos).**
8. **Nivel europeo:** no aplica. → **Sin dato.**

### Desglose por sede (n pequeño, informativo)
Sevilla **de local** (n 4): 7 (Betis), 1, 1, 1 → solo 1 de 4 con ≥ 2; **de visitante** (n 6): 4,4,5,1,2,8 → media 4,0. La media 3,4 de la ficha viene de partidos fuera. Málaga de visitante (n 5): 0,2,2,1,2 → media 1,4; los locales de Málaga reciben 6,2,5,2,4 (3,8). Con sede, total esperado ≈ 5,0 (Sevilla ≈ 3,15; Málaga ≈ 1,8) en lugar de 5,69.

## Tabla de líneas (Betano @6-dic; esperado ficha: Sevilla 3,42 · Málaga 2,27 · total 5,69)
| Línea | Cuota | Esperado | Colchón | L / V (X de n) | Cumple | p aprox. (frecuencias · Poisson) | EV |
|---|---|---|---|---|---|---|---|
| Total Más 3,5 | 1,33 | 5,69 | +2,2 | 8/10 · 7/9 | **Sí** | 0,79 · 0,82 | +5 % a +9 % |
| Total Más 4,5 | 1,65 | 5,69 | +1,2 | 5/10 · 5/9 | No | 0,53 · 0,67 | −13 % a +11 % |
| Total Menos 5,5 | 1,62 | 5,69 | −0,2 | 6/10 · 4/9 | No | 0,52 · 0,50 | −15 % a −20 % |
| Total Menos 6,5 | 1,34 | 5,69 | +0,8 | 6/10 · 6/9 | No | 0,63 · 0,66 | −15 % a −12 % |
| Sevilla Más 1,5 | 1,42 | 3,42 | +1,9 | 6/10 · 9/9 | No (L 6/10) | 0,80 · 0,86 | +14 % a +21 % (en casa solo 1 de 4) |
| Sevilla Más 2,5 | 2,20 | 3,42 | +0,9 | 5/10 · 5/9 | No | — | no calculado |
| Málaga Más 1,5 | 1,25 | 2,27 | +0,8 | 8/10 · 5/9 | No (V 5/9) | 0,68 · 0,66 | −15 % a −17 % |
| Málaga Más 2,5 | 1,75 | 2,27 | −0,2 | 4/10 · 2/9 | No | — | no calculado |
| **Málaga Menos 3,5** | **1,40** | 2,27 | **+1,2** | **9/10 · 7/9** | **Sí** | 0,84 · 0,81 | +13 % a +18 % |
Convención: en las filas de equipo, «L» es lo que el local suma/concede según la línea (ver ficha), «V» la serie del otro; EV = p·cuota − 1, solo informativo; p por frecuencias = promedio de la serie propia y la concedida por el rival; Poisson con el esperado (ignora sobredispersión y dependencia entre equipos).
- «Ambos con 2»: Sí 1,70 (frecuencias: Sevilla ≥ 2 en 6/10 propio · 8/10 concedido; Málaga 5/9 · 9/9; mezcla 0,54; Poisson 0,57; EV −8 % a −4 %); No 2,07 (EV ≈ −5 %). Dependencia no modelada.
- «Equipo con más tarjetas»: Betano da a **Málaga 1,88** (≈ 53 % menos margen). Los esperados dan **Sevilla más tarjetas ≈ 60 %** y Málaga ≈ 24 % (Poisson independiente): el mercado y la ficha **se contradicen**; el mercado puede saber cosas (árbitro, estilo, presión por ganar) que la ficha no recoge.

## ¿Línea que encaje con el guion (Sevilla domina, Málaga último)?
- **La lectura «Sevilla domina → el rival se encierra y recibe tarjetas» NO está respaldada por las series**: Sevilla recibe más que Málaga (3,4 contra 2,3; faltas 15,1 contra 11,7) y Málaga de visitante recibe poco (1,4). Las líneas «narrativas» (Málaga Más 1,5 @1,25, Málaga más tarjetas @1,88) no cumplen ni tienen EV.
- **Encajan con el guion y con la regularidad (cumple en ambos):** **Málaga Menos 3,5 @1,40** (9/10 y 7/9; colchón +1,2; Málaga de visitante 1,4 de media; Sevilla domina y no necesita cortar el juego; Málaga con ≥ 4 puntos solo 2 de 9 propias) y **Total Más 3,5 @1,33** (8/10 y 7/9; colchón +2,2; derbi y los dos necesitan ganar; en contra: el árbitro superó 3,5 solo el 50 % y 1,33 queda bajo el 1,35 que pide el guion).
- Si el guion fuese goleada: Total Menos 6,5 @1,34 (árbitro lo apoya, 80–85 % de sus partidos ≤ 5; la ficha no: 6/10 y 6/9, EV negativo).
- **Veredicto del guion de tarjetas: NEUTRAL.** La línea más defendible para el guion es **Málaga Menos 3,5 @1,40** (apoya regularidad + contexto de dominio local, EV +13 % a +18 %, pero n de sede 5 y la variabilidad de Málaga en Racing con 8 muestra que un partido caliente la rompe); **Sevilla Más 1,5 @1,42** tiene colchón +1,9 pero va en contra del guion (favorito) y en casa solo 1 de 4.

## Predicción comprobable para el `guion`
«Málaga suma **3 o menos puntos de tarjetas** (Betano visitante Menos 3,5 @1,40; ≥ 1,35 ✓).» Alternativa: total ≥ 4 puntos (Más 3,5 @1,33). Se califica con las tarjetas del partido (Sofascore incidents, sin cuerpo técnico).

## Límites
Cuotas 6-dic ~21:32 sin releer, sin onces oficiales, solo amarillas, 9 de 10 partidos de Málaga con tarjetas, Sevilla y Málaga jugaron partidos de Copa contra rivales de categorías bajas dentro de las series, sin directos recientes, árbitro con rachas muy distintas por temporada, sedes con n 4–6, Poisson y mezclas informativas (dependencia entre equipos no modelada).
