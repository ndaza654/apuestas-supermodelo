# Liverpool–Bournemouth · goles y resultado (EFL Cup cuartos, Anfield, 15:00 Bogotá, 16-dic-2026)

Fuentes y hora: once oficial 14:10 (Sofascore, `onces_oficiales_1410.md`); cuotas de Betano del catálogo 14:09 Bogotá (`bb/catalogo_1410.json`; son cuotas sencillas, no el precio `mc-leg` del combo); ficha de 10 partidos (Sofascore, contrastada con Flashscore) con cuotas de las 03:23 UTC (más viejas); modelo `informes/..._resultado.json` (hecho con esas cuotas viejas). Una sola lectura de Betano. Eliminatoria a partido único: todos los mercados liquidan a 90'.

## Enfoque de mercados
Pesan: goles totales (Menos 3,5 es la única línea de goles con «cumple» y cuota >= 1,50), 1X2/doble oportunidad (solo «12» cumple) y el 1T/2T como lectura sin regularidad. Pesan poco: ambos marcan (Sí 5 y 6 de 10, sin cumple) y resultado seco (rotación + eliminatoria).

## Qué cambió con el once oficial
Liverpool de segunda fila (Mamardashvili, Frimpong, Araújo, Gomez, Tsimikas; Mac Allister, Nyoni; Muñoz, McConnell, Ngumoha; Barcola) y Wirtz, Szoboszlai, Gakpo, Isak en banca; Van Dijk fuera. Bournemouth con base (Evanilson, Tavernier, Christie, Adams), sin Tóth. Efecto doble sobre goles: menos pegada local (Liverpool esperado baja), pero defensa local menos rodada (Liverpool concedió 7 en sus últimos 5). El total queda ambiguo. El mercado reaccionó: Liverpool 1X2 pasó de 1,87 (ficha 03:23) a 2,15; Bournemouth de 3,85 a 3,15; Más 2,5 de 1,62 a 1,53 y Menos 3,5 de 1,53 a 1,65. Es decir, el mercado ve MÁS goles y menos ventaja local que la ficha.

## Lectura de goles-resultado (punto por punto de `estrategias/goles_resultado.md`)
1. **Esperado por equipo:** (a favor propio + concedido por el rival)/2 con la ficha: Liverpool (1,6 + 1,3)/2 = 1,45; Bournemouth (1,6 + 1,2)/2 = 1,40; total 2,85 (modelo con contexto 2,89: Liverpool 1,71, Bournemouth 1,18; Betano 3,08). Pegado a la línea 2,5 y con +0,65 de colchón sobre Menos 3,5: **a favor** de Menos 3,5 (informativo), **sin margen** en 2,5. Los promedios del local son con titulares; el once oficial es otro.
2. **Qué se juega y ritmo:** cuartos a partido único, importancia alta, no derbi, sin tabla. «Decisivo: primeros tiempos más cerrados» (tipster) -> **a favor** de 1T Menos y de Menos 3,5; pero Liverpool rota (una tercera parte del once son juveniles) y mete 4 cambios de peso desde el 60': ritmo del 2T **en contra** de Menos. Liverpool últimos 5: E G P P E (4 GF, 7 GC); Bournemouth G E P P P (5 GF, 10 GC); partidos de Bournemouth subiendo (4,0 goles en los últimos 3 contra 2,9), de Liverpool bajando (2,0 contra 2,8).
3. **Bajas y once:** ver arriba. Sin Van Dijk/Ekitiké/Leoni (Liverpool) y Tóth/Juanlu (Bournemouth). Barcola y Mac Allister son lo único de peso en ataque local de inicio: **a favor** de Liverpool Menos 1,5/2,5; **en contra** del Liverpool 1 y de Liverpool Más.
4. **Alertas del modelo:** «la simulación sin contexto se aleja 23 pts del mercado». Además el modelo se calculó con cuotas de las 03:23 que ya cambiaron. **No lo uso como argumento**; lo reporto: p_resultado 49,6 / 25,8 / 24,6 contra implícita actual sin margen 44,3 / 25,4 / 30,2 (2,15 / 3,75 / 3,15). Diferencia en Liverpool 1: +5,3 pts a favor del modelo, justo la parte que el mercado ya movió tras el once. `historial_vs_mercado` vacío.
5. **Ambos marcan:** Sí 1,45 (<1,50) con Liverpool 5 de 10 y Bournemouth 6 de 10, directos 2 de 6: **no cumple, sin dato a favor**. No 2,62: 5 de 10 y 4 de 10, directos 4 de 6: no cumple y exige portería a cero de una defensa local rotada (en contra). Modelo Sí 59 % contra mercado 64,4 % (sin margen); alerta activa.
6. **Resultado/doble oportunidad:** «12 / no hay empate» @1,27: Liverpool 8 de 10, Bournemouth 9 de 10, directos 6 de 6, **cumple** (pero 1,27 < 1,50, no sirve de pata de BB). 1X @1,39: 6 y 4 de 10, no cumple. X2 @1,72: 6 y 7 de 10, directos 1 de 6, no cumple, y es resultado del equipo débil (regla de BB: fuera). 1 @2,15: 4 y 3 de 10, no cumple; 2 @3,15: 4 y 6 de 10, no cumple. Probabilidad implícita de empate a 90' 25,4 % (modelo 25,8 %).
7. **Descanso/final y 1T/2T:** Betano los ofrece (1X2 1T, goles 1T/2T, HT/FT, HT/FT doble oportunidad, ambos marcan 1T). **Sin estadística de goles por tiempo: solo modelo y mercado, sin regularidad.** Datos: 1T Menos 1,5 @1,62 (mercado 58,2 % sin margen, modelo 63,2 %); 1T Más 0,5 @1,29 (73,1 % / 72,5 %); 1T empate @2,35 (mercado 39,9 %, modelo 40,7 %: el resultado más probable al descanso); 2T Menos 2,5 @1,35 (69,6 % / 78,3 %); 2T Más 1,5 @1,72 (55 % / 47,1 %); HT/FT Empate/Liverpool 5,6, Liverpool/Liverpool 3,35 (modelo 30,4 % contra 29,9 % implícita). **Sin dato** de regularidad.
8. **Hándicap/asiáticas:** hándicap europeo; Betano ofrece -3 y 1T -2; líneas de cuarto no se muestran (regla del usuario).

## Tabla de líneas (cuotas catálogo 14:09; X de 10 de la ficha: local = Liverpool, visitante = Bournemouth, D = directos; p implícita sin margen calculada por mí en el mercado de 2 vías o 3 vías; p sim = modelo, con alerta)
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p implícita | p sim (alerta) | EV con p implícita |
|---|---|---|---|---|---|---|---|---|
| Goles Más 1,5 | 1,17 | 2,85 | +1,35 | 8 / 9 / 5 de 6 | sí | 81,0 % | 78,3 % | -5 % |
| Goles Más 2,5 | 1,53 | 2,85 | +0,35 | 7 / 6 / 4 de 6 | no (6 de 10) | 62,2 % | 55,1 % | -5 % |
| Goles Menos 2,5 | 2,52 | 2,85 | -0,35 | 3 / 4 / 2 de 6 | no | 37,8 % | 44,9 % | -5 % |
| Goles Más 3,5 | 2,27 | 2,85 | -0,65 | 3 / 3 / 3 de 6 | no | 42,1 % | 33,0 % | -4 % |
| **Goles Menos 3,5** | **1,65** | 2,85 | **+0,65** | **7 / 7 / 3 de 6** | **sí** | 57,9 % | 67,1 % | -4,5 % |
| Goles Menos 4,5 | 1,27 | 2,85 | +1,65 | 9 / 8 / 4 de 6 | sí | 75,0 % | 83,6 % | -5 % |
| Liverpool Más 0,5 | 1,16 | 1,45 | +0,95 | 7 / 7 / 6 de 6 | sí | 80,7 % | 83,2 % | -6 % |
| Liverpool Más 1,5 | 1,75 | 1,45 | -0,05 | 5 / 3 / 5 de 6 | no | 53,4 % | 51,8 % | -7 % |
| Liverpool Menos 1,5 | 2,02 | 1,45 | +0,05 | 5 / 7 / 1 de 6 | no | 46,4 % | 48,2 % | -6 % |
| Liverpool Menos 2,5 | 1,31 | 1,45 | +1,05 | 7 / 8 / 3 de 6 | sí | 71,3 % | 76,2 % | -7 % |
| Bournemouth Más 0,5 | 1,25 | 1,40 | +0,90 | 7 / 8 / 2 de 6 | sí | 74,8 % | 70,3 % | -6 % |
| Bournemouth Menos 1,5 | 1,67 | 1,40 | +0,10 | 7 / 3 / 4 de 6 | no | 55,9 % | 67,0 % | -7 % |
| Ambos marcan Sí | 1,45 | n/a | n/a | 5 / 6 / 2 de 6 | no | 64,4 % | 59,1 % | -7 % |
| Ambos marcan No | 2,62 | n/a | n/a | 5 / 4 / 4 de 6 | no | 35,6 % | 40,9 % | -7 % |
| 1X2: 1 / X / 2 | 2,15 / 3,75 / 3,15 | n/a | n/a | 1: 4/3, X: 2/1, 2: 4/6 | no | 44,3 / 25,4 / 30,2 % | 49,6 / 25,8 / 24,6 % | -5 % |
| Doble op. 1X / X2 / 12 | 1,39 / 1,72 / 1,27 | n/a | n/a | 6/4, 6/7, 8/9 (12: directos 6 de 6) | solo 12 | 68,9 / 55,7 / 75,4 % | 75,4 / 50,4 / 74,2 % | -4 a -5 % |
| 1T Menos 1,5 | 1,62 | sin dato | sin dato | sin estadística por tiempo | sin dato | 58,2 % | 63,2 % | -6 % |
| 1T Más 0,5 | 1,29 | sin dato | sin dato | sin estadística por tiempo | sin dato | 73,1 % | 72,5 % | -6 % |
| 2T Menos 2,5 | 1,35 | sin dato | sin dato | sin estadística por tiempo | sin dato | 69,6 % | 78,3 % | -6 % |
| 2T Más 1,5 | 1,72 | sin dato | sin dato | sin estadística por tiempo | sin dato | 55,0 % | 47,1 % | -5 % |
Nota: el EV con p implícita es negativo por construcción (margen de la casa); el EV con la p del modelo no se usa por la alerta. Las p sim vienen del modelo con las cuotas viejas.

## Las 2 patas más sólidas (de goles/resultado) y la verdad sobre ≥ 1,50
- **Pata 1: Goles totales Menos 3,5 @1,65** — única línea de goles con «cumple» (Liverpool 7 de 10, Bournemouth 7 de 10), colchón +0,65, p implícita 57,9 %, modelo 67 % (con alerta, no cuenta). Respaldo de contexto: partido decisivo (primeros tiempos cerrados), Liverpool rota y su ataque baja. **La rompe:** un 4-1/3-2/2-2: los 6 incumplimientos de la muestra (4, 4, 5 goles en Liverpool; 5, 5, 4 en Bournemouth) salen de partidos con defensa local o visitante frágil, y hoy defensa local rotada + cambios ofensivos desde el 60' + Bournemouth con 4,0 goles/partido en sus últimos 3; directos 3 de 6; el mercado subió su cuota (1,53 -> 1,65), lo que indica más goles esperados que hace unas horas. Prórroga no cuenta.
- **Pata 2: no hay una segunda de goles/resultado que sea sólida Y ≥ 1,50.** La más sólida de la familia es «12 (no hay empate)» @1,27 (8 y 9 de 10, directos 6 de 6, p 75 %), pero queda bajo 1,50 y no entra al BB. Entre las ≥ 1,50: Más 2,5 @1,53 (7 y 6 de 10: no cumple, p 62 %, colchón +0,35, contexto dividido) y 1T Menos 1,5 @1,62 (sin estadística por tiempo, solo modelo/mercado). Si el combo necesita otra pata de esta familia, la menos mala es **Más 2,5 @1,53**, pero choca en espíritu con Menos 3,5 (solo valen 3 goles exactos entre las dos) y no cumple.
- **Fuera por regla / sin respaldo:** Bournemouth marca/Más 0,5 y X2 (equipo débil: 0 de 5 en BB; además Más 0,5 @1,25 < 1,50), Liverpool 1 @2,15 (no cumple, once de segunda fila, el mercado ya le bajó), ambos marcan Sí @1,45 (< 1,50, sin cumple) y No @2,62 (no cumple, defensa local rotada), Liverpool Menos 1,5 @2,02 (5 de 10).

## Predicción comprobable para el `guion` (a 90 minutos)
- «Menos de 3,5 goles en el partido» (cuota 1,65; el guion anterior de las 23:40 decía 1,53, hoy ya no es 1,53). Se califica con el marcador a 90'.
- Segunda, sin estadística propia: «1T con 1 gol o menos» (Menos 1,5 1T @1,62). Se califica con el marcador al descanso.
Ambas son lectura de contexto (decisivo + Liverpool rota); no tienen ventaja medida.

## Límites
n = 10 por equipo y 6 directos; el 7 de 10 es borde (cumple justo, 3 de 6 en directos); promedios hechos con otro once de Liverpool; cuotas de la ficha de las 03:23 más viejas que las del catálogo 14:09; precio real del BB (`mc-leg`) no leído por mí; modelo con alerta de 23 pts y cuotas viejas; sin estadística de goles por tiempo; sin tabla (copas); `historial_vs_mercado` vacío.
