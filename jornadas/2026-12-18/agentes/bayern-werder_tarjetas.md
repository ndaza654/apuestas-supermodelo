# Bayern München – Werder Bremen · Tarjetas (18-dic-2026, lectura ≈13:40 Bogotá, para BB Boost)

Fuentes: ficha `ficha_fc-bayern-munchen-werder-bremen.json` (Sofascore, contraste Flashscore 318/318), informe del modelo, `arbitros/` (ValueStats leído 17-dic 22:55), `notas/`, `contexto/`, Betano `betano/…json`. Once: `onces_oficiales_1328.md` (13:27, `confirmed=false`, probable).
**Límites:** Betano cuenta puntos (amarilla 1, roja 2); la serie solo trae amarillas y queda por debajo si hubo rojas (para «Más» eso juega a favor). Sin estadística por tiempo: 1T sin ficha. Árbitro: solo ValueStats (promedios y % de superación de líneas; no hay faltas por partido propias del árbitro salvo la tabla por temporada). Dependencia entre equipos no modelada.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`)
1. **Árbitro (Timo Gerach):** 4,21 amarillas y 0,15 rojas por partido en 71 partidos (liga base 4,32 tarjetas: es un árbitro promedio). Muestra de 20 (20-sep-2025 → 11-dic-2026): 4,15 A + 0,20 R = 4,35 tarjetas (4,55 puntos Betano); superó 3,5 en 65 %, 4,5 en 45 %, 5,5 en 25 %; 0–2 tarjetas solo en 20 % → **≥3 en ≈80 % (n 20)**. Últimos 10: 3,90 (baja frente a 4,35). Bundesliga 2026/27 (3 partidos): 4,00 amarillas; 2025/26: 4,67 (9); 2024/25: 4,30 (10). Faltas pitadas en Bundesliga ≈ 20–21 por partido. 11 penales en 20 partidos (0,55). → **A favor** del Más 2,5 (límite: muestra 20, confianza media).
2. **Qué se juegan:** Bundesliga J14, Bayern 4º (26 pts), Werder 7º (19 pts); importancia normal, no derbi, sin necesidad de ganar. → **Sin dato a favor/en contra** (ni sube ni baja).
3. **Estilo:** Bayern posesión 64 %, comete 7,1 faltas (concede 7,6), tarjetas 1,3 a favor / 1,3 en contra: el favorito dominante recibe pocas tarjetas → **en contra**. Werder 9,5 faltas, 2,4 puntos por partido (1,6 en contra), sube en los últimos 3 (5,3 contra 4,0 de promedio) → **a favor** (Werder lleva el peso de las tarjetas, presumiblemente defendiendo mucho: despejes 29,6).
4. **Marcador:** previa de Flashscore: Bayern anota en el 1T y gana; modelo p_primer_gol local 73 %, lambdas 2,8–1,1 (goleada posible) → las goleadas traen menos tarjetas → **en contra** (matiz). Bayern sin Kane/Musiala/Kimmich/Pavlović: menos dominio, podría ser algo más cerrado (leve a favor); sin efecto concluyente.
5. **Faltas esperadas:** 17,2 (≤ 21 baja tarjetas; línea Betano 18,5) → **en contra**.
6. **Directos (n 6):** puntos totales 4,2,4,3,3,3 → ≥3 en 5 de 6; promedio 3,17 → **a favor** (n pequeño).
7. **Regularidad:** ver tabla. Esperado 3,33 (Bayern 1,47 + Werder 1,87).
8. **Nivel europeo:** no aplica (liga doméstica).

## Tabla (líneas ofrecidas por Betano, todas leídas en `betano/`)
Series de la ficha: total por partido L = 3,3,2,5,1,3,1,3,3 (n 9; cinco de ellos justo en 3); V = 7,4,5,6,3,3,4,3,2,3 (n 10); D = 4,2,4,3,3,3.

| Línea | Lado | Cuota | Esperado | Colchón | L / V / D | p modelo | EV | Cumple 7 de 10 | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| Total 2,5 | Más | 1,60 (1,62 en cupón) | 3,33 | +0,8 | 6 de 9 / 9 de 10 / 5 de 6 | 0,598 | −4,3 % (−3,1 % a 1,62) | No (local 6 de 9, n 9 < 10 y < 7 de 10) | **aceptable** |
| Total 3,5 | Menos | 1,57 | 3,33 | +0,2 | 8 de 9 / 5 de 10 / 4 de 6 | 0,604 | −5,2 % | No (V 5) | floja |
| Visitante (Werder) 1,5 | Más | 1,65 | 1,87 | +0,4 | 3 de 9 (lo que concede Bayern) / 7 de 10 / 3 de 6 | 0,575 | −5,2 % | No (L 3) | floja |
| Bayern 1,5 | Menos | 1,50 | 1,47 | +0,0 | 5 de 9 / 4 de 10 / 3 de 6 | 0,638 | −4,4 % | No | floja |
| 1T total 0,5 | Más | 1,50 | sin dato por tiempo | — | sin estadística por tiempo | 0,653 (modelo, sin ficha) | −2,1 % | No evaluable | floja (no verificable) |
| Total 1,5 / 0,5 · Local 0,5 · Werder 0,5 · Menos 4,5+ | — | 1,05–1,33 | — | — | — | — | — | — | < 1,50: no sirve como pata BB |

(Ámbito local = Bayern, visitante = Werder; «L» en líneas de equipo es el historial del rival que concede.) Ninguna otra línea de tarjetas a ≥ 1,50 tiene mejor respaldo que Total Más 2,5.

## Veredicto Total Más 2,5 @1,60–1,62: ACEPTABLE (no sólida)
- **A favor:** árbitro con ≥3 tarjetas en ≈80 % de sus últimos 20; Werder V 9 de 10, directos 5 de 6, colchón +0,8 (3,33 contra 2,5), Werder en alza (5,3 últimos 3), la serie no cuenta rojas (el real es ≥).
- **En contra:** el local no cumple (6 de 9; cinco de sus seis aciertos en exactamente 3: margen de una tarjeta); faltas esperadas 17,2 (bajas); Bayern favorito con 64 % de posesión y 1,3 tarjetas en contra; riesgo de goleada que apaga el partido; modelo dice 59,8 % (equilibrio del precio 61,7 %; EV ligeramente negativo), distinto del 80 % que sugiere la tasa bruta del árbitro (el modelo la encoge a la liga y a las 3,3 de los equipos). Últimos 10 del árbitro bajan a 3,90.
- Se puede bajar a una unidad más segura en el combo (Más 1,5 @1,22), pero no llega a 1,50. No hay predicción garantizada: **predicción comprobable para el `guion`:** «Total de tarjetas (puntos) ≥ 3, con Werder ≥ Bayern en tarjetas (Werder 2+; Bayern 0–1)».
