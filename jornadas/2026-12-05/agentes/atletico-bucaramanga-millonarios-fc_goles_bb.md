# Goles y resultado para el BB Boost — Atlético Bucaramanga (L) – Millonarios (V)
Primera A, cuadrangulares Grupo B, fecha 5 de 6 · hoy 5-dic 19:00 Bogotá · análisis escrito 5-dic ~17:20 Bogotá.

**Fuentes y límites de lectura**
- Cuotas y mercados que valen: Bet Builder de Betano leído 17:05 (`bb/contexto_bb_1710.md`, id 96555353). La ficha y el modelo usan cuotas de las 02:55: se usan solo para X de 10 y p del modelo, y se avisa donde la cuota cambió.
- X de 10: calculado por mí con `sofascore/atletico-bucaramanga-millonarios-fc.json` (últimos 10 oficiales de cada equipo, cualquier sede; leído 4-dic ~20:43 Bogotá). Coincide con la ficha en todas las líneas que la ficha trae. **Directos: n = 6** (la ficha usa 5 porque excluye la Copa Colombia 2024 sin estadísticas; para goles el marcador sí existe y lo cuento).
- Cumple = ≥ 7 de 10 en AMBOS equipos (6 de 10 se muestra y no cumple). Sin goles por tiempo en la ficha: 1T/2T y 1T/FT solo modelo y mercado.
- Onces: probables (Sofascore 17:08), no confirmados; oficiales ≈ 18:00. Árbitro Carlos Andrés Márquez Ortega (Sofascore; ValueStats no cubre Colombia).
- «p implícita» = 1/cuota normalizada con el lado contrario (sin margen) a la cuota de las 17:05. «p modelo» = `p_resultado` del súper modelo, calculado con las cuotas de las 02:55.

## Enfoque de mercados
Pesan, en este orden: (1) goles totales Menos (partido parejo, decisivo, líder con la mejor defensa del grupo), pero el esperado de los datos es 2,5, igual que la línea: no hay colchón en 2,5; (2) goles por equipo Menos 1,5 de Bucaramanga y de Millonarios, las únicas líneas de goles ≥ 1,40 que cumplen o casi; (3) doble oportunidad; (4) ambos marcan queda neutro (7 de 10 en Bucaramanga, 5 de 10 en Millonarios). Hándicap y victoria directa: en contra (parejo, 1 y 2 sin regularidad). 1T/2T y 1T/FT: solo modelo y mercado.

## Qué cambió entre las 02:55 y las 17:05 (importante para leer el modelo)
- 1X2: Bucaramanga 2,65 → 2,42; Millonarios 2,77 → 3,05; empate 3,20 igual. Ambos marcan Sí 1,85 → 1,78. Menos 2,5 goles 1,65 → 1,72. Hay más goles y más Bucaramanga en el precio que a las 02:55 (coherente con las bajas de Millonarios: Contreras, Llinás, Ureña; su posición no está leída en el repo, es hipótesis).
- Por eso el modelo (anclado a las 02:55) queda viejo: Gana Bucaramanga 35,9 % (modelo) frente a 39,2 % (mercado actual); Millonarios 34,1 % frente a 31,1 %. No es señal propia: es movimiento de cuota.
- Goles 1T del BB: Más 0,5 pasó de 1,50 a 1,38 y **Más 1,5 de 3,15 a 2,35 / Menos 1,5 de 1,33 a 1,50**; ese último salto no es coherente con el resto del precio (Más 1,5 en 1T pasaría de 28 % a 39 %). Verificar en el cupón antes de usar cualquier pata de 1T de este partido.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
1. **Esperado de goles (dato; punto de la ficha = mío con sofascore):** Bucaramanga hace 1,7 y concede 1,3; Millonarios hace 1,4 y concede 0,6. Esperado: Bucaramanga (1,7 + 0,6)/2 = **1,15**, Millonarios (1,4 + 1,3)/2 = **1,35**, total **2,5**. Directos (6): media 2,5 goles. → **Sin dato a favor ni en contra** de Menos/Más 2,5 (colchón 0,0); a favor de Menos 3,5 (+1,0) y Más 1,5 (+1,0); a favor de Bucaramanga Menos 1,5 (+0,35); Millonarios Menos 1,5 +0,15 (casi nada). Bucaramanga lleva 4,0 goles por partido en sus 3 últimos contra 3,0 de media (contexto de la ficha) → en contra de Menos.
2. **Qué se juega y ritmo (tipster sin verificar + nota):** cuadrangular fecha 5 de 6, solo el líder pasa a la final; Millonarios 1.º con 8 pts (GC 1), Bucaramanga 2.º con 5, `decisivo: true`, no derbi. La regla del tipster dice primeros tiempos cerrados → **a favor** de 1T Menos y en contra de «ambos marcan Sí» (la ficha lo marca «-»). «Necesita ganar» no está en la nota de este partido (sin dato); por la tabla, Bucaramanga (3 pts detrás) tendría que ganar para alcanzar al líder: inferencia mía, no leída como hecho.
3. **Bajas y once (dato, probables 17:08):** Millonarios sin Contreras, Llinás, Ureña (duda Estupiñán), línea Burrai; S. Martín, Barreiro, S. Mosquera, Banguero; Millonarios juega 4-4-2 con L. Castro y S. Mosquera arriba. Bucaramanga 4-3-3 con Salazar, Pons, Batalla; solo baja Sambueza. → Bajas más numerosas en Millonarios: **a favor de Bucaramanga marcando y en contra de «Millonarios o empate» y de Millonarios Más**; posición de los tres no leída, no se afirma qué línea toca. Sin rotación declarada.
4. **Alertas del modelo (dato):** `alertas = []`, `historial_vs_mercado = {}`. No hay alejamiento 22–48 pts. Pero el modelo reproduce el mercado a ±1–2 pts en casi todas las líneas porque se ancla a él (lambdas 1,21 / 1,18 tomadas del mercado): **no es una segunda opinión independiente**. Se reporta la p del modelo y la implícita; ninguna de las dos se usa como argumento a favor.
5. **Ambos marcan (dato):** Sí: L 7 de 10, V 5 de 10, D 4 de 6 → no cumple (V 5). No: L 3, V 5, D 2 de 6. Millonarios deja el arco en cero en 5 de 10 (concede ≥ 1 en 5). → Sí: a favor por Bucaramanga (7) y directos (4/6); en contra por Millonarios (5) y por el punto 2.
6. **Resultado/doble oportunidad (dato):** 1: L 4, V 1 (Millonarios perdió 1 de 10), D 2 de 6; X: 3/5/2; 2: 3/4/2; L o X: 7/6/4; V o X: 6/9/4; L o V: 7/5/4 de 6. Nada cumple. «Millonarios o empate» llega a 6 y 9 de 10 (a una de cumplir). Precio sin margen: 1 39,2 %, X 29,7 %, 2 31,1 %.
7. **1T/2T y descanso/final (modelo/mercado, sin regularidad):** modelo y mercado dicen 1T más probable empate (46,7 % modelo; 1,98 a las 02:55). 1T/FT (cuotas 02:55, no releídas en el BB): Empate/Empate 4,50 (p modelo 19,4 %), Bucaramanga/Bucaramanga 4,40 (19,8 %), Millonarios/Millonarios 4,65 (18,3 %), Empate/Bucaramanga 5,80 (13,8 %), Empate/Millonarios 6,10 (13,6 %). Son los únicos «≥ 1,50» de 1T/FT; ninguno con respaldo de datos.
8. **Hándicap/asiáticas:** el catálogo BB leído no lista hándicap de goles (solo de córners y tarjetas): sin dato; no se usa. Las líneas asiáticas del mercado principal (p. ej. 1,75 / 2,25 totales) no aparecen en el BB.

## Tabla: todas las líneas de goles/resultado del BB (cuotas 17:05)
L = Bucaramanga (últimos 10), V = Millonarios (últimos 10), D = directos (n 6). En líneas de equipo, L y V son «ataque del equipo» y «lo que concede el rival» (misma lógica de la ficha). Cumple = ≥ 7 en L y V. «—» = sin dato leído.

| Selección | Cuota | Esperado / colchón | L | V | D | Cumple | p implícita | p modelo (02:55) |
|---|---|---|---|---|---|---|---|---|
| Total Más 0,5 | 1,08 | 2,5 / +2,0 | 10 | 7 | 6 de 6 | sí | 86,6 % | 89,8 % |
| Total Menos 0,5 | 7,00 | | 0 | 3 | 0 | no | 13,4 % | 10,2 % |
| Total Más 1,5 | 1,36 | 2,5 / +1,0 | 8 | 6 | 5 | no | 68,8 % | 68,3 % |
| Total Menos 1,5 | 3,00 | | 2 | 4 | 1 | no | 31,2 % | 31,7 % |
| Total Más 2,5 | 2,05 | 2,5 / 0,0 | 6 | 3 | 2 | no | 45,6 % | 42,2 % |
| **Total Menos 2,5** | **1,72** | 2,5 / 0,0 | 4 | 7 | 4 | no (L 4) | 54,4 % | 57,8 % |
| Total Más 3,5 | 3,50 | 2,5 / −1,0 | 4 | 2 | 1 | no | 26,8 % | 21,5 % |
| Total Menos 3,5 | 1,28 | 2,5 / +1,0 | 6 | 8 | 5 | no (L 6) | 73,2 % | 78,5 % |
| Total Más/Menos 4,5 y 5,5 | cuota no leída | | Menos 4,5: 8 y 8 (D 5); Menos 5,5: 10 y 10 (D 6) | | | Menos cumple | | |
| Bucaramanga Más 0,5 | 1,30 | 1,15 / +0,65 | 9 | 5 | 5 | no (V 5) | 76,9 %* | 70,5 % |
| Bucaramanga Más 1,5 | 2,37 | / −0,35 | 4 | 1 | 1 | no | 39,5 % | 34,2 % |
| **Bucaramanga Menos 1,5** | **1,55** | 1,15 / +0,35 | 6 | 9 | 5 | no (L 6) | 60,5 % | 65,8 % |
| Bucaramanga Menos 2,5 | 1,14 | / +1,35 | 8 | 10 | 6 | sí | 87,7 %* | 88,3 % |
| Millonarios Más 0,5 | 1,39 | 1,35 / +0,85 | 8 | 7 | 5 | sí | 71,9 %* | 70,1 % |
| Millonarios Más 1,5 | 2,75 | / −0,15 | 3 | 3 | 2 | no | 34,0 % | 32,2 % |
| Millonarios Menos 1,5 | 1,42 | 1,35 / +0,15 | 7 | 7 | 4 | sí | 66,0 % | 67,8 % |
| Millonarios Menos 2,5 | 1,10 | / +1,15 | 9 | 8 | 5 | sí | 90,9 %* | 89,4 % |
| Ambos marcan Sí | 1,78 | sin colchón | 7 | 5 | 4 | no (V 5) | 52,0 % | 50,4 % |
| Ambos marcan No | 1,93 | | 3 | 5 | 2 | no | 48,0 % | 49,6 % |
| 1 (gana Bucaramanga) | 2,42 | | 4 | 1 | 2 | no | 39,2 % | 35,9 % |
| X | 3,20 | | 3 | 5 | 2 | no | 29,7 % | 30,0 % |
| 2 (gana Millonarios) | 3,05 | | 3 | 4 | 2 | no | 31,1 % | 34,1 % |
| Bucaramanga o empate | 1,40 | | 7 | 6 | 4 | no (V 6) | 68,5 % | 65,9 % |
| Millonarios o empate | 1,60 | | 6 | 9 | 4 | no (L 6) | 59,9 % | 64,1 % |
| Bucaramanga o Millonarios (no empate) | 1,34 | | 7 | 5 | 4 | no | 71,6 % | 70,0 % |
| Goles 1T Más 0,5 / Menos 0,5 | 1,38 / 2,87 | sin ficha 1T | — | — | — | sin dato | 67,5 / 32,5 % | 64,2 / 35,8 % |
| Goles 1T Más 1,5 / Menos 1,5 | 2,35 / 1,50 | | — | — | — | sin dato | 39,0 / 61,0 % | 27,6 / 72,4 % (a 3,15/1,33) |
| Goles 2T Más 0,5 | 1,34 | | — | — | — | sin dato | 74,6 %* | 73,6 % |
| Goles 2T Más 1,5 / Menos 1,5 | 2,50 / 1,52 | | — | — | — | sin dato | 37,8 / 62,2 % | 39,1 / 60,9 % |
| 1T/FT | cuotas 02:55 arriba | | — | — | — | sin dato | | 13–20 % c/u |
| Ambos anotan 1T | no leído en el BB | | — | — | — | sin dato | | |

\* una sola cara leída: es 1/cuota, incluye margen. No hay línea «Total 2-4» en el BB leído: no se usa.

## Las 3 mejores patas de goles/resultado (cuota ≥ 1,50) y apoyos
Ninguna línea ≥ 1,50 de goles o resultado cumple 7 de 10 en ambos. Se ordenan por lo más cerca de cumplir + contexto; se dice qué falta.

1. **Bucaramanga Menos 1,5 goles @1,55.** X de 10: L 6, V 9, D 5 de 6. Colchón +0,35. p implícita 60,5 %, modelo 65,8 % (viejo). EV con p modelo +2,0 %; con la implícita −6,2 %. Falta 1 de cumplir (L 6). A favor: Millonarios concede 0,6 y es el mejor GC del grupo. En contra: Bucaramanga hace 1,7 y viene de 4 goles en su último partido; modelo dice 34 % de que haga 2+. **Línea una unidad más segura: Bucaramanga Menos 2,5 @1,14 (cumple, 8 y 10; apoyo).** Guion que exige: Millonarios cierra y Bucaramanga marca 0 o 1.
2. **Total Menos 2,5 goles @1,72.** L 4, V 7, D 4 de 6. Colchón 0,0 (esperado 2,5). p implícita 54,4 %, modelo 57,8 %. EV −0,6 % con modelo, −6,4 % con implícita. No cumple porque Bucaramanga (6 de 10 con 3+ goles en sus partidos). A favor: partido decisivo, Millonarios 7 de 10 con ≤ 2 goles en sus partidos; directos 4 de 6. En contra: precio se movió hacia más goles; Bucaramanga con 4,0 en los últimos 3. **Línea una unidad más segura: Total Menos 3,5 @1,28 (6, 8, D 5; apoyo, p implícita 73,2 %).** Guion que exige: partido trabado, 1-0, 1-1, 0-0 o 2-0.
3. **Millonarios o empate @1,60.** L 6, V 9, D 4 de 6. p implícita 59,9 %, modelo 64,1 % (viejo). EV +2,6 % con modelo, −4,2 % con implícita. Falta 1 de cumplir. A favor: líder con 8 pts al que le sirve el empate, mejor defensa. En contra: es la doble oportunidad del equipo que el mercado ya ve como no favorito (2,42 contra 3,05) y tres bajas; esta familia (X o empate del equipo menor, incluida «Bucaramanga o empate» y «Cali o empate» del 1-dic) fue 0 de 5 en BB. Millonarios no es un equipo débil por tabla ni por forma (1.º, perdió 1 de 10), por eso se muestra, pero con esa advertencia. Sin línea más segura en el BB (no hay hándicap de goles). Guion: Millonarios no pierde.

**Apoyos 1,30–1,49 (no entran al combo, <1,50):** Millonarios Menos 1,5 @1,42 (cumple 7, 7, D 4; la que mejor regularidad tiene); Millonarios Más 0,5 @1,39 (cumple 8, 7, D 5); Bucaramanga o empate @1,40 (7, 6, D 4); Total Más 1,5 @1,36 (8, 6, D 5); Bucaramanga Más 0,5 @1,30 (9, 5); Goles 2T Más 0,5 @1,34 (sin dato); Total Menos 3,5 @1,28 queda apenas por debajo de 1,30.
Otras ≥ 1,50 sin regularidad suficiente: ambos marcan Sí @1,78 (7/5/4), 1 @2,42, Total Más 2,5 @2,05, goles 1T Menos 1,5 @1,50 (inconsistente, verificar), 2T Menos 1,5 @1,52 (sin dato).

## Combos y reglas aprendidas (honestidad)
- **Correlación:** Total Menos 2,5 + Millonarios o empate dejan redundante a Bucaramanga Menos 1,5 (si total ≤ 2 y Bucaramanga no gana, ella marca 0 o 1). Con Poisson independiente ajustado a las cuotas de las 17:05 (cálculo mío, no es el súper modelo; λ 1,33 / 1,17): Menos 2,5 + Millonarios o empate 36,1 % (producto de implícitas 32,6 %); Bucaramanga Menos 1,5 + Millonarios o empate 50,6 %; Menos 2,5 + Bucaramanga Menos 1,5 47,1 %.
- **X de 10 conjunto de los datos (L / V / D de 6):** Bucaramanga Menos 1,5 + Millonarios o empate 5 / 9 / 4; Menos 2,5 + Millonarios o empate 3 / 7 / 3; Menos 2,5 + Bucaramanga Menos 1,5 4 / 7 / 4. Es facilidad, no probabilidad.
- **Mejor par de goles/resultado por datos y contexto:** Bucaramanga Menos 1,5 @1,55 + Millonarios o empate @1,60 (producto 2,48; 5 / 9 / 4 conjunto). No llega a 5,00: el total del BB se completa con otra familia (córners o tarjetas) que no analizo aquí; tres patas de goles/resultado dan producto ≈ 4,27 antes del descuento de Betano por patas parecidas, así que no alcanzan solas.
- **No mezclar espejo:** no combinar ambos marcan Sí con Menos 2,5 (solo 1-1 los cumple a la vez) ni Menos 2,5 con Más 1,5 de equipo.
- **Equipo débil:** la única pata de resultado/gol de un equipo que el mercado ve como menor es «Millonarios o empate»; tómese como riesgo conocido.

## Predicción comprobable para el `guion` (cuota ≥ 1,35 con mercado directo)
«Menos de 2,5 goles en 90 min» (@1,72, p implícita 54 %). Si el guion pide algo más protegido: «Bucaramanga marca como máximo 1 gol» (@1,55, p 60 %). Falla si hay 3+ goles o si Bucaramanga marca 2+. No es predicción fuerte: es un volado ligeramente a favor de pocos goles por contexto; colchón 0,0 y L 4 de 10 lo desmienten por datos.

## Límites
Sin goles por tiempo: 1T/2T sin X de 10. Once probable, no oficial. Modelo anclado a las cuotas de las 02:55 (viejo para 1X2, ambos marcan y 1T). Directos n 6 con marcador de partidos de hasta 2024; muestras de 10 son pequeñas. Criterios de tipsters sin resultados verificados. Cuotas del BB pueden cambiar en el cupón (precio real mc-leg no leído aquí).
