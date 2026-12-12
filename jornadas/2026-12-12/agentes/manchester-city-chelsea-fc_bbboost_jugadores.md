# BB Boost · Manchester City – Chelsea · Lectura de jugadores
Generado 12-dic-2026 (Bogotá) a partir de lo que hay en el repo; no se abrió navegador ni se releyó Betano.

## Lectura de jugadores (ficha `estrategias/jugadores.md`, punto por punto)
| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Solo con once oficial o probable (fuente y hora) | Sofascore `/lineups` «Alineaciones probables», leído 12-dic ≈ 01:02 Bogotá (`alineaciones_sofascore/`, `entradas/`), 1 fuente (1/1), titular 0,90 y 80 min esperados para los 22. Sin once oficial (sale ≈ 1 h antes). City: Kovačić duda (no está en el once probable, no cambia nada). Chelsea sin João Pedro, Hato, James, Anselmino. Once Chelsea: Martínez E.; Palestra, Acheampong, Colwill, Chavarría; Lavia, Caicedo; Palmer, Rogers, Neto; Emegha. | A favor (probable; hay que releer el oficial). |
| 2 | Esperado = tasa/90 × min/90 × factor del rival | Tasa por 90 de los últimos ≤ 10 partidos jugados de `jugadores_sofascore/`, × 80/90. Factor de rival no aplicado (sin dato por puesto); solo contexto de equipo: City concede 11,5 remates, Chelsea hace 14,5 (la ficha lo marca «algo tiene que ceder»). | Esperado propio; sin ajuste de rival. |
| 3 | Rival: qué concede al puesto/rol; portero rival | Ficha: Chelsea sot visitante Más 3,5 @1,91 con 7 de 10 (Chelsea) y 8 de 10 (City concede); directos solo 2 de 6. No hay desglose por puesto del City. Portero rival: Donnarumma 2,7 atajadas/partido en sus 9 últimos. | Sin dato por puesto. |
| 4 | Guion: delantero del que domina; mediocampista del que defiende | Guion de las notas: City domina (60 %), ritmo abierto, goles esperados ≈ 3,1. Para jugadores de Chelsea el guion «City domina» juega en contra de remates altos y a favor de entradas/faltas de sus mediocampistas. | Mixto. |
| 5 | Regularidad ≤ 10 partidos jugados y minutos | Ver tabla. Rogers y Palmer son los únicos del once de Chelsea con 9–10 partidos; Emegha 6 (260 min en total: casi todo de suplente, solo 1 vez 90'), Martínez E. 6, Semenyo (City) 3. | Ver tabla. |
| 6 | Goleador | No pedido por el usuario. Betano ofrece anota Emegha @3,10, Palmer @3,75, Rogers @4,20 (sin historial de «X de 10» de gol: no se evalúa). | Sin dato / fuera. |

Advertencia sobre la p del modelo de jugador: está inflada 7–26 pts (mediciones previas) y aquí además no es independiente: en `lineas.csv` la `p_modelo` de cada línea de jugador de este partido es casi idéntica a `p_mercado` (p. ej. Rogers remates 2+: p modelo 0,561, p mercado 0,576, EV −13 %), o sea, replica el precio. No se usa como evidencia; manda la regularidad + contexto. Límite de fuente: «remates»/«entradas» son los de Sofascore, Betano liquida con Opta (no son idénticos). Las «entradas» son entradas totales de Sofascore.

## Escalones de los titulares probables con cuota ≥ 1,50 que importan (x de n = veces que llegó a k en los últimos ≤ 10 jugados; colchón = esperado − (k − 0,5))
| Jugador (titular 0,90) | Línea @cuota | Esperado | Colchón | X de n | Cumple (≥ 7 de 10) | Nota |
|---|---|---|---|---|---|---|
| **Morgan Rogers** (Chelsea) | Remates 2+ @1,55 | 2,42 | +0,92 | **8 de 10** (últimos 7: 6 de 7) | **Sí** | 90' en 9 de 10; serie 4,2,2,5,2,1,6,1,2,2 |
| **Morgan Rogers** | Tiros al arco 1+ @1,95 | 0,98 | +0,48 | **7 de 10** (últimos 7: 6 de 7) | **Sí (justo)** | serie 3,2,0,1,1,1,2,0,0,1 |
| Emanuel Emegha (Chelsea) | Tiros al arco 1+ @1,72 | 2,15 | +1,65 | 4 de 6 | No (n 6 < 7) | 260' en 6 partidos; tasa inflada por minutos cortos de suplente; jugaría de 9 por la baja de João Pedro |
| Emanuel Emegha | Remates 2+ @1,55 | 3,38 | +1,88 | 3 de 6 | No | idem |
| Cole Palmer (Chelsea) | Tiros al arco 1+ @1,65 | 0,81 | +0,31 | 6 de 9 | No | |
| Cole Palmer | Remates 2+ @1,62 | 2,33 | +0,83 | 5 de 9 | No | |
| Pedro Neto (Chelsea) | Entradas 2+ @1,72 | 1,52 | +0,02 | 5 de 10 | No | |
| Pedro Neto | Tiros al arco 1+ @2,22 | 1,02 | +0,52 | 6 de 10 | No | |
| Romeo Lavia / Caicedo (Chelsea) | Entradas 3+ @1,50 / @1,60 | 2,48 / 2,23 | −0,02 / −0,27 | 2 de 9 / 5 de 10 | No | |
| Erling Haaland (City) | Tiros al arco 2+ @1,52 | 1,38 | −0,12 | 4 de 9 | No | 1+ @1,09 cumple (9 de 9) pero la cuota es de relleno |
| Erling Haaland | Remates 4+ @1,62 | 2,37 | −1,13 | 4 de 9 | No | |
| Enzo Fernández (City) | Remates 2+ @1,65 | 1,91 | +0,41 | 4 de 10 | No | |
| Joško Gvardiol (City) | Entradas 2+ @1,65 | 2,46 | +0,96 | 6 de 8 | No (n 8, 6 < 7) | |
| Marc Guehi (City) | Entradas 2+ @1,95 | 1,99 | +0,49 | 5 de 9 | No | |
| Gianluigi Donnarumma (City) | Atajadas 3+ @2,07 | 2,37 | −0,13 | 5 de 9 (serie 4,3,1,4,1,3,2,4,2) | No | 2+ @1,35 cumple 7 de 9 (col +0,9) pero cuota < 1,50 |
| «Dibu» Martínez (Chelsea) | Atajadas 5+ @1,98 | 2,74 | −2,26 | 0 de 6 | No | 4+ @1,44 (< 1,50) 4 de 6; la ficha no casó el nombre («Martínez E.»), leído a mano de `jugadores_sofascore` |

Semenyo (City) solo tiene 3 partidos con minutos (118'): sin historial suficiente, no se evalúa. Dias (5 partidos) y Chavarría (7) idem para entradas/remates; quedan fuera.

## Hasta 3 patas de jugador para el guion (Chelsea con más tiros al arco / remates; City domina pero con pocos remates)
1. **Morgan Rogers remates 2+ @1,55** · esperado 2,42 · colchón +0,92 · 8 de 10 · cumple · titular probable 0,90 (Sofascore 12-dic 01:02). Contexto a favor: es el jugador de Chelsea con más volumen estable y sin João Pedro y con James/Hato fuera el ataque de Chelsea se apoya en Palmer–Rogers–Neto; la ficha del equipo dice que City concede 11,5 remates y Chelsea hace 14,5. En contra: línea mínima (si hace 1 remate, cae); con City dominando, Chelsea puede tener pocos remates (directos: solo 23 remates totales por partido). **Veredicto: SÍ** (es la única pata de jugador que cumple 7 de 10 con cuota ≥ 1,50 y colchón > 0 con volumen decente).
2. **Morgan Rogers tiros al arco 1+ @1,95** · esperado 0,98 · colchón +0,48 · 7 de 10 · cumple justo. Es redundante con «Chelsea tiros al arco Más 3,5 @1,91» (Rogers sería parte de ese total): no ponerlas juntas; sirve como **alternativa** a la de equipo si se quiere una pata de jugador. **Veredicto: CON CUIDADO** (justa en regularidad; mismo guion que la pata de equipo).
3. **Emanuel Emegha tiros al arco 1+ @1,72** · esperado 2,15 (inflado) · colchón +1,65 · 4 de 6 · NO cumple (n 6). Encaja en el guion «Chelsea más tiros al arco» porque sería el 9 titular por la baja de João Pedro, pero el historial es de minutos cortos de suplente y solo uno de 90'. **Veredicto: NO para el principal; solo variante sin cumple, a ojos abiertos.**

Portero: ni Donnarumma atajadas 3+ @2,07 (colchón −0,13, 5 de 9, y City domina) ni «Dibu» Martínez atajadas 5+ @1,98 (0 de 6, esperado 2,74) respaldan una pata. **NO** en ambos. Las líneas más bajas (Donnarumma 2+ @1,35, Martínez 4+ @1,44) cumplen/rinden pero quedan bajo 1,50 y no sirven al BB Boost.

## ¿Entra alguna a un BB Boost?
- Solo **Rogers remates 2+ @1,55** merece entrar, como una de las 3 patas, no como pata de partido y combinada con familias distintas: p. ej. Tiros al arco Chelsea Más 3,5 @1,91 + Remates City Menos 16,5 @1,82 + Rogers remates 2+ @1,55 (producto 5,39; con ≥ 5,00 de techo, pero el precio real BB bajará porque las tres patas hablan de remates/tiros; ver `mc-leg`). Ojo con la regla de «remates espejo»: City Menos + Chelsea Más es la misma idea de guion (City encerrado y sin remates), no un espejo literal, pero comparte el riesgo: si City presiona y Chelsea no pisa área, caen las dos a la vez.
- Combinada con «Tiros al arco City Menos 6,5 @1,88» + «Goles City Menos 2,5 @1,53» da producto 4,46 < 5,00: no alcanza.
- Más seguro: **dejar fuera** todo lo demás de jugadores (Emegha, Palmer, Neto, Haaland, porteros). El historial de jugador de los once probables no pasa el 7 de 10 en casi ninguno y el modelo de jugador no aporta (replica el precio).

## Predicción comprobable para el `guion`
- Morgan Rogers hace ≥ 2 remates (Opta/Sofascore) y ≥ 1 tiro al arco; Chelsea tiene ≥ 4 tiros al arco entre todos; Donnarumma ≤ 2 atajadas (City domina). Fallará si City domina de forma total (Rogers 0–1 remates).
- A releer ≈ 1 h antes: onces oficiales (¿Emegha de 9? ¿Rogers titular?). Si Rogers no es titular, la pata cae. Límites: once solo probable (1 fuente), historial Sofascore sin Opta, Emegha/Semenyo/Dias sin historial largo.
