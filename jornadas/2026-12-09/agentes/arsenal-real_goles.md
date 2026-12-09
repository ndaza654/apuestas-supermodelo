# Goles y resultado · Arsenal FC – Real Madrid (Champions fecha 6, 9-dic-2026, 15:00 Bogotá)
Agente goles-resultado. Fuentes: ficha `fichas/ficha_arsenal-fc-real-madrid.json` (Sofascore, últimos 10 de cada equipo, cualquier sede, + 2 directos), informe del modelo `informes/arsenal-fc-real-madrid_resultado.json`, cuotas Betano del catálogo `bb/catalogo_ars_1352.json` (leído 13:52 Bogotá), once OFICIAL `onces_oficiales_arsenal_realmadrid_1353.md` (Sofascore confirmed, 13:53), `notas/arsenal-fc-real-madrid.json`, previa Flashscore, `estrategias/goles_resultado.md`.

## Enfoque de mercados
Pesan goles (total y por equipo), ambos marcan y resultado/doble oportunidad. Betano ofrece todo esto: resultado, doble oportunidad, ambos marcan, goles totales / por equipo / 1T / 2T / por equipo en 1T y 2T, resultado 1T, descanso/final (y su doble oportunidad), resultado+Más/Menos (1.5/2.5/3.5), resultado+ambos marcan, marcador correcto, total de goles exactos, hándicap. Hay 1T y 2T, pero la ficha no trae goles por tiempo: solo modelo y mercado, sin regularidad. No hay líneas de cuarto (x,25/x,75) en el catálogo.

## Límites de los datos (leer antes de las cifras)
- **Cuotas 13:52 frente al modelo:** el informe del modelo se corrió con las cuotas de las 02:18 y con el once probable. Las cuotas se movieron (1X2 2,15/3,95/3,00 → 2,27/3,70/2,95; Más 2,5 1,57 → 1,65; BTTS Sí 1,52 → 1,53). No lo reejecuté: uso el modelo como referencia (con ese desfase) y la probabilidad implícita actual del catálogo (margen quitado, proporcional) como referencia principal.
- **El modelo no es independiente del mercado:** `lambdas_mercado` = [1,73; 1,43] salen de las cuotas, y su p_simulacion difiere del mercado ≤ 3 pts en todo lo de goles/resultado. `alertas` = [] y `historial_vs_mercado` = {} (sin alerta; tampoco hay historial de aciertos del modelo). Coincidir con el mercado no es una confirmación.
- No sé si las cuotas de 13:52 ya reflejan el once oficial (Betano sigue listando a Vinícius y a Rüdiger en mercados de jugador, así que probablemente no del todo). Releer el precio antes de apostar.
- Series de 10 mezclan rivales y competiciones (Arsenal: 6 empates y 0 derrotas en 10; Real Madrid: 8 victorias, 1 empate, 1 derrota, con goleadas). Sin ajuste por rival.
- Directos: n = 2 (8-abr y 16-abr-2025, Arsenal 3–0 y 2–1; hace 20 meses y con plantillas distintas). `ficha.h2h` viene vacío en el JSON de la ficha; los 2 directos salen de la serie `directos`/entrada.
- Árbitro (Jablonski, 3,83 amarillas/partido) no se usa en goles; penales no leídos.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
1. **Esperado de goles por equipo** (a favor propio + concedido por el rival)/2: Arsenal (1,4 + 0,9)/2 = **1,15**; Real Madrid (2,8 + 0,9)/2 = **1,85**; total **3,0**. El mercado piensa lo contrario en el reparto (λ Arsenal 1,73, Real 1,43; total 3,16). Para la ficha, el Real marca más; para Betano, el Arsenal. A favor de Más 2,5 / contra de «Arsenal Más 1,5»; el total de 3,0 queda cerca del 3,16 del mercado.
2. **Qué se juega y ritmo:** Arsenal 7.º necesita ganar (0 victorias y 5 empates en sus últimos 5; el modelo aplica «se vuelca después del 60′»); Real 2.º, le sirve el empate. No es partido decisivo ni derbi (`decisivo` false, importancia alta). A favor de un 2T más abierto (2T esperado 1,71 contra 1T 1,33 del modelo); en contra de un 1T con goles (tipster sin verificar: «los primeros tiempos son más cerrados»). Sin goles por tiempo en la ficha: el 1T/2T no tiene regularidad.
3. **Bajas y once (OFICIAL 13:53):** ver sección siguiente. Neto: ambas defensas con una pieza distinta (Konsa por Saliba; Konaté, que se perdió los 2 últimos partidos, por Rüdiger), Real sin Vinícius (Diomande a la izquierda), Arsenal sin Saka. A favor de ambos marcan; sin efecto claro en el total; leve contra de «Real Más 2,5» y de victoria amplia del Real.
4. **Alertas del modelo:** `alertas` = []. No hay señal de que el modelo esté mal; tampoco independencia (ver límites). Sin dato de historial modelo-contra-mercado.
5. **Ambos marcan:** BTTS Sí: Arsenal 7 de 10, Real 7 de 10 (cumple), directos 1 de 2. Cada equipo marcó en sus 10 últimos; lo que lo rompe es la valla en cero (Arsenal 3 de 10, Real 3 de 10, los dos dejaron 3 veces el arco rival a cero). A favor.
6. **Resultado / doble oportunidad (regularidad de «ganó / no perdió»):**

| Selección | Cuota 13:52 | p implícita sin margen | Arsenal (L) | Real (V) | Directos | Cumple |
|---|---|---|---|---|---|---|
| 1 Arsenal gana | 2,27 | 42,0 % | ganó 4 de 10 | perdió 1 de 10 | 2 de 2 | No |
| X Empate | 3,70 | 25,7 % | empató 6 de 10 | empató 1 de 10 | 0 de 2 | No |
| 2 Real gana | 2,95 | 32,3 % | perdió 0 de 10 | ganó 8 de 10 | 0 de 2 | No (Arsenal 0) |
| 1X Arsenal o empate | 1,42 (< 1,50) | 67,7 % | no perdió 10 de 10 | no ganó 2 de 10 | 2 de 2 | No (Real 2) |
| X2 Real o empate | 1,67 | 58,0 % | no ganó 6 de 10 | no perdió 9 de 10 | 0 de 2 | No (Arsenal 6) |
| 12 | 1,27 (< 1,50) | 74,3 % | no empató 4 de 10 | no empató 9 de 10 | 2 de 2 | No (Arsenal 4) |

La previa de Flashscore (Ryan Fisher, tipster sin verificar) recomienda 1X («Arsenal rara vez cae en casa»): coincide con el 10 de 10 del Arsenal, pero al Real solo 2 de 10 lo deja sin ganar; y a 1,42 no sirve como pata de BB Boost.
7. **Descanso/final y 1T/2T:** solo modelo y mercado (tabla abajo). Sin estadística por tiempo no hay regularidad.
8. **Hándicap:** Betano lo ofrece en 3 resultados/asiático en el informe del modelo; no lo analizo como línea de gol (solo las medias para BB; los cuartos están fuera por regla).

## Efecto del once oficial en goles/resultado
- **Real Madrid sin Vinícius (banca) ni Rüdiger:** menos amenaza por la izquierda y menos remate de extremo; Diomande lo sustituye; Mbappé, Güler y Bellingham siguen. Konaté llega de dos partidos sin jugar y juega con Huijsen: defensa menos rodada. Efecto: leve contra de «Real Más 2,5» y de un Real goleador; no cambia que Real marque (Mbappé), así que **neutral o leve a favor de BTTS Sí**.
- **Arsenal con Konsa por Saliba, sin Saka (Madueke y Tzolis por fuera, Gyökeres arriba, Havertz y Eze en banca):** defensa un escalón menos fuerte y ataque con menos creación: leve a favor de que Real marque (BTTS Sí) y leve contra de «Arsenal Más 1,5».
- **Total:** dos defensas con suplente + dos ataques sin su extremo estrella: efecto neto ≈ cero sobre Más 2,5; algo a favor de Menos 3,5 (se recorta la cola alta del Real).
- Valverde de lateral deja el medio con Tchouaméni, Camavinga y Güler: Real con control, no necesariamente más goles.

## Todas las líneas de Betano de goles/resultado con cuota ≥ 1,50 (13:52)
Regularidad: L = Arsenal (últimos 10), V = Real Madrid (últimos 10); D = directos (n 2). «p mod» = p del informe del modelo con cuotas de las 02:18 (referencia, ver límites). EV = p mod × cuota − 1.

### Total (esperado 3,0 por ficha; 3,16 mercado)
| Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p sin margen | p mod | EV (mod) |
|---|---|---|---|---|---|---|---|---|---|---|
| Más 2,5 | 1,65 | 3,0 | +0,5 | 3 de 10 | 9 de 10 | 2 de 2 | No (Arsenal 3) | 57,9 % | 59,0 % | −2,7 % |
| Menos 2,5 | 2,27 | 3,0 | −0,5 | 7 de 10 | 1 de 10 | 0 de 2 | No | 42,1 % | 41,0 % | −7,0 % |
| Más 3,5 | 2,55 | 3,0 | −0,5 | 2 de 10 | 4 de 10 | 0 de 2 | No | 37,3 % | 36,4 % | −7,2 % |
| Menos 3,5 | 1,52 | 3,0 | +0,5 | 8 de 10 | 6 de 10 | 2 de 2 | No (Real 6) | 62,7 % | 63,6 % | −3,3 % |
| Más 4,5 | 4,45 | 3,0 | −1,5 | 0 de 10 | 3 de 10 | 0 de 2 | No | 21,4 % | 19,4 % | −13,8 % |
| Menos 1,5 | 4,40 | 3,0 | −1,5 | 2 de 10 | 0 de 10 | 0 de 2 | No | 21,6 % | 19,5 % | −14,3 % |
| Más 5,5 / 6,5 | 7,90 / 13 | 3,0 | −2,5 / −3,5 | 0 / 0 de 10 | 1 / 0 de 10 | 0 de 2 | No | 12,0 % / 7,3 % | sin cifra | — |
Bajo 1,50 (no sirven como pata BB): Más 0,5 @1,04, Más 1,5 @1,21 (L 8, V 10: cumple), Menos 4,5 @1,21 (L 10, V 7: cumple), Menos 5,5 @1,08, Menos 6,5 @1,03.
Los directos del total (3 y 3 goles) están en 2 de 2 para Más 2,5 y para Menos 3,5.

### Por equipo
| Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p sin margen |
|---|---|---|---|---|---|---|---|---|
| Arsenal Más 1,5 | 1,91 | 1,15 | −0,35 | 4 de 10 | 2 de 10 | 2 de 2 | No | 48,9 % |
| Arsenal Menos 1,5 | 1,83 | 1,15 | +0,35 | 6 de 10 | 8 de 10 | 0 de 2 | No (Arsenal 6) | 51,1 % |
| Arsenal Más 2,5 | 3,70 | 1,15 | −1,35 | 0 de 10 | 0 de 10 | 1 de 2 | No | 25,3 % |
| Arsenal Menos 0,5 | 4,20 | 1,15 | −0,65 | 0 de 10 | 3 de 10 | 0 de 2 | No | 22,2 % |
| Real Más 1,5 | 2,22 | 1,85 | +0,35 | 2 de 10 | 8 de 10 | 0 de 2 | No (Arsenal 2) | 42,2 % |
| Real Menos 1,5 | 1,62 | 1,85 | −0,35 | 8 de 10 | 2 de 10 | 2 de 2 | No (Real 2) | 57,8 % |
| Real Más 2,5 | 4,70 | 1,85 | −0,65 | 0 de 10 | 6 de 10 | 0 de 2 | No | 19,9 % |
| Real Menos 0,5 | 3,50 | 1,85 | −1,35 | 3 de 10 | 0 de 10 | 1 de 2 | No | 26,6 % |
Bajo 1,50: Arsenal Más 0,5 @1,20 (L 10, V 7: cumple), Real Más 0,5 @1,27 (L 7, V 10: cumple), Arsenal Menos 2,5 @1,25, Real Menos 2,5 @1,17.
(Los directos de equipo salen de la columna D de la ficha; «Real Menos 1,5 D 2 de 2» = el Real marcó ≤ 1 en las dos veces.)

### Ambos marcan
| Selección | Cuota | L | V | D | Cumple | p sin margen | p mod | EV (mod) |
|---|---|---|---|---|---|---|---|---|
| **Sí** | 1,53 | 7 de 10 | 7 de 10 | 1 de 2 | **Sí** | 61,1 % | 61,9 % | −5,3 % |
| No | 2,40 | 3 de 10 | 3 de 10 | 1 de 2 | No | 38,9 % | 38,1 % | −8,6 % |

### Resultado (1X2 y doble oportunidad: ver tabla del punto 6; p mod 45,7 / 23,7 / 30,6 con cuotas viejas; informe: 45,2 / 25,0 / 29,8)
EV con p del modelo de las 02:18 (ya desactualizada): 1 @2,27 → 0,452×2,27−1 = +2,6 % (pero la p sin margen actual es 42,0 %, el modelo la tiene 3 pts por encima: no es ventaja medible, es el desfase de precio); X2 @1,67 → 0,5435×1,67−1 = −9,2 % (p sin margen actual 58,0 %, el modelo antiguo 54,4 %). El EV no decide; el objetivo es la probabilidad.

### Descanso, 1T y 2T (sin regularidad: solo modelo y mercado)
| Selección | Cuota | p sin margen | p mod (02:18) |
|---|---|---|---|
| 1T Menos 1,5 | 1,57 | 59,9 % | 61,8 % |
| 1T Más 1,5 | 2,35 | 40,1 % | 38,2 % |
| 1T Menos 0,5 (0–0 al descanso) | 3,35 | 28,3 % | 26,8 % |
| 2T Más 1,5 | 1,87 | 50,5 % | 51,7 % |
| 2T Menos 1,5 | 1,91 | 49,5 % | 48,3 % |
| 2T Más 2,5 | 3,55 | 26,5 % | 25,2 % |
| Arsenal 1T Más 0,5 / Menos 0,5 | 1,80 / 1,93 | 51,7 / 48,3 % | — |
| Real 1T Más 0,5 / Menos 0,5 | 2,00 / 1,75 | 46,7 / 53,3 % | — |
| Arsenal 2T Más 0,5 | 1,57 | 59,4 % | — |
| Real 2T Más 0,5 / Menos 0,5 | 1,72 / 2,05 | 54,4 / 45,6 % | — |
| Resultado 1T: Arsenal / Empate / Real | 2,77 / 2,32 / 3,35 | 33,1 / 39,5 / 27,4 % | 33,4 / 40,8 / 25,8 % |
| Descanso/final: Arsenal/Arsenal | 3,50 | 23,8 % | 25,8 % |
| Descanso/final: Empate/Arsenal · Empate/Empate · Empate/Real | 5,80 · 5,90 · 7,10 | 14,4 · 14,1 · 11,7 % | 16,3 % (Empate/Arsenal) |
| Descanso/final: Real/Real | 4,70 | 17,7 % | 17,1 % |
| Descanso/final: Arsenal/Empate · Real/Empate | 13,50 · 14,00 | 6,2 · 6,0 % | — |
| Descanso/final doble oportunidad (p. ej. Arsenal o empate / Arsenal o empate) | 1,62 | sin cifra (margen 9 %+) | — |
Lectura: 2T esperado mayor que 1T (modelo 1,71 contra 1,33; mercado 1,79 contra 1,39). Las patas de descanso/final con victoria de uno de los dos son «gol/resultado de un equipo» sin ficha ni regularidad: quedan fuera por la regla del equipo débil (abajo).

### Resultado + Más/Menos y resultado + ambos marcan (solo mercado, margen 18–21 %; el modelo no las lista)
Arsenal y Más 1,5 @2,57 (32,4 %) · Arsenal y Más 2,5 @3,10 (27,4 %) · Real y Más 1,5 @3,40 (24,5 %) · Real y Más 2,5 @4,10 (20,7 %) · Empate y Más 1,5 @4,15 (20,0 %) · Arsenal y Menos 3,5 @3,35 (25,3 %) · Real y Menos 3,5 @4,15 (20,5 %) · Arsenal/Sí @3,70 (22,4 %) · Empate/Sí @4,15 (20,0 %) · Real/Sí @4,70 (17,6 %). Sin ficha: la regularidad «ganó + marcaron N» no la trae. El margen de la casa es 3–4 veces el del 1X2: son las más caras del partido.

## Regla del equipo débil (patas de gol/resultado del equipo sin respaldo, fuera)
No hay un «débil» claro: por precio el no favorito es Real (2,95), por forma lo es Arsenal (0 victorias y 5 empates en 5, ganó 4 de 10; Real ganó 8 de 10). Aplico la regla a las patas de cada equipo por su respaldo, no por el precio:
- **Fuera, sin respaldo de la ficha:** Arsenal gana (4 de 10 y el Real perdió 1 de 10), Arsenal Más 1,5 (4 y 2), Arsenal Más 2,5, Real gana (Arsenal perdió 0 de 10), Real Más 1,5 (Arsenal concedió ≥ 2 solo 2 de 10), Real Más 2,5, Real Menos 1,5 (el Real marcó ≥ 2 en 8 de 10), Arsenal Menos 1,5 (6 de 10 en Arsenal), descanso/final de victoria de cualquiera de los dos y todo resultado+goles.
- **X2 «Real o empate» @1,67: fuera como pata principal.** Es del tipo «no favorito o empate» que cayó 0 de 5 en BB; además Arsenal solo no ganó 6 de 10 (no cumple) aunque el Real no perdió 9 de 10. Es la versión «aguantable» del Real, pero no pasa los criterios.
- **1X @1,42:** no llega a 1,50; sería la jugada de la previa de Flashscore, pero no es pata de BB Boost y el Real no lo respalda (2 de 10).
- Lo que sí queda en pie son las patas **sin equipo**: ambos marcan y total de goles.

## Las 3 mejores patas de goles/resultado (para el BB Boost, cuota ≥ 1,50)
1. **Ambos marcan Sí @1,53** — única línea de este bloque que cumple: Arsenal 7 de 10, Real 7 de 10 (n 10 cada uno), directos 1 de 2. p sin margen 61,1 %; modelo 61,9 %; EV −5,3 % (el precio es justo menos margen, la casa gana 5 %). Contexto: Arsenal necesita ganar y se abre en el 2T; el Real marcó en sus 10 últimos y el Arsenal también. **Once:** a favor (Konsa por Saliba, Konaté acaba de volver, Vinícius fuera no quita el gol de Mbappé/Diomande). Lo rompe: 1–0/0–1 trabado por un partido cerrado (3 de 10 de cada uno terminó con vallas invictas).
2. **Total Menos 3,5 @1,52** — Arsenal 8 de 10, Real 6 de 10 (no cumple por 1), directos 2 de 2; colchón +0,5 (3,0 esperado). p sin margen 62,7 %; modelo 63,6 %; EV −3,3 %. **Once:** a favor (menos filo en la izquierda del Real, defensas menos rodadas pero sin Vinícius ni Saka). Lo rompe: un 4–1/3–2 como los que el Real firmó 4 de 10 veces.
3. **Total Más 2,5 @1,65** (alternativa a la anterior; **no se combinan**: juntas piden exactamente 3 goles, conjunto 1 de 10 y 5 de 10) — Arsenal 3 de 10 (no cumple), Real 9 de 10, directos 2 de 2; colchón +0,5. p sin margen 57,9 %; modelo 59,0 %; EV −2,7 %. **Once:** sin efecto neto. Es la pata con más precio de las tres pero con la mitad del Arsenal en contra (sus partidos son de pocos goles).

Conjuntos (en cuántos de sus 10 últimos se dieron las dos patas a la vez; facilidad, no probabilidad): BTTS Sí + Más 2,5 → Arsenal 3 de 10 · Real 6 de 10. BTTS Sí + Menos 3,5 → Arsenal 5 de 10 · Real 4 de 10. BTTS Sí + Menos 4,5 → Arsenal 7 de 10 · Real 4 de 10. Ninguna pareja de goles alcanza 7 de 10 en los dos equipos; si se busca combo de BB con goles, BTTS Sí es la base y el resto debe venir de otra familia (córners, tarjetas, remates).

## Predicción comprobable para el guion (con mercado directo y cuota ≥ 1,35)
- **Ambos equipos marcan (Sí) @1,53.**
- **Menos de 3,5 goles @1,52** (esperado 3,0 por ficha).
- Sin ficha (solo modelo): menos de 1,5 goles en el 1T @1,57 (el modelo 61,8 %, el mercado 59,9 %); se registra como predicción de lectura, no como línea con regularidad.
- Lectura de ritmo: «abierto» en el guion actual; con el once oficial lo bajaría a «equilibrado/abierto en el 2T» (1T esperado 1,3 goles, 2T 1,7).

## Resumen de cifras no verificables o ausentes
Sin goles por tiempo → 1T/2T sin regularidad; sin directos suficientes (n 2, de 2025); modelo con cuotas de las 02:18 y once probable; no verifico que las cuotas de 13:52 ya recojan el once oficial; resultado+goles y descanso/final sin ficha; EV con p del modelo antiguo.
