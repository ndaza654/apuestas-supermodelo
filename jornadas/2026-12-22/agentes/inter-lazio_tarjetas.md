# Inter de Milán – SS Lazio · Supercoppa (final) · Tarjetas y faltas
22-dic-2026 15:00 Bogotá · cuotas Betano leídas 22-dic ~13:12 y catálogo BB 13:30 (una sola lectura; sin once oficial) · ficha `fichas/ficha_inter-de-milan-ss-lazio.json` · árbitro ValueStats leído ~13:20.

## Enfoque de mercados (tarjetas)
Betano ofrece: total (3,5–7,5), por equipo (1,5–3,5), 1T total (1,5 / 2,5), «equipo con más tarjetas» (Inter 3,00 · empate 4,45 · Lazio 1,85), «ambos reciben 1 / 2+ tarjetas», tarjeta mostrada en ambos tiempos (Sí 1,25), rojas por equipo (Inter 6,40 · Lazio 5,20), tarjeta roja directa Sí 5,20. Los mercados «Hándicap - Tarjetas», «Tarjetas Totales Más/Menos» y los de 1T por equipo aparecen en el catálogo BB sin selecciones leídas: no los uso, no invento líneas. Los de jugador (Recibir una tarjeta, «cualquiera de…») son del agente `jugadores`; abajo solo un apunte.

## Límites que se dicen siempre
- Betano cuenta puntos (amarilla 1, roja 2; cuerpo técnico no); la serie de la ficha es de **amarillas** de Flashscore/Sofascore: queda por debajo si hubo rojas. Guida: 0,1 rojas por partido, así que el sesgo es pequeño pero en Menos 5,5 / 6,5 una roja directa (2 puntos) puede romper.
- De Guida solo hay promedios de ValueStats (amarillas, rojas, % sobre 3,5/4,5/5,5 y total de faltas por temporada); no hay su dato en finales ni cuántas faltas pita por partido en la muestra de 20.
- Muestra del local: **9 partidos** (no 10). Sin estadística por tiempo: el 1T no tiene ficha.
- La dependencia entre equipos no está modelada en la ficha; mis probabilidades «p» son Poisson sobre medias: aproximación propia, **sin validar**, solo para ordenar.
- Sin once oficial (Sofascore probable 13:15). Contexto y rivalidad: criterio de tipsters sin resultados verificados.

## Lectura de tarjetas (estrategias/tarjetas_faltas.md, punto por punto)

| # | Punto de la ficha | Dato leído (fuente, n) | Lectura |
|---|---|---|---|
| 1 | Árbitro primero | Marco Guida (ValueStats, 103 partidos): 3,84 amarillas y 0,1 rojas por partido en su historial; **últimos 20 (21-mar a 12-dic-26): 3,50 amarillas + 0,10 rojas = 3,6 tarjetas**; superó 3,5 en 40 %, 4,5 en 25 %, 5,5 en 25 %; 25 % de sus partidos con 0–2, 50 % con 3–5, 25 % con 6+. Los 10 más recientes: 3,0. Temporada 26/27: 45 amarillas en 13 (3,46); Serie A 26/27 solo 2,83 (n 6); Champions 26/27 4,50 (n 4); Coppa Italia 25/26 5,00 (n 2). Local 2,05 / visitante 1,45 amarillas en los 20 (descripción, no prueba de sesgo). Faltas: 21,7 por partido en 26/27, 23,0 en 25/26. Penales: 2 en 20 (0,10 por partido). | **A FAVOR de Menos**: su media (3,5–3,8) está bien por debajo de la línea principal 5,5; solo 25 % de sus partidos pasó de 5,5. Ojo: n=20, y no trae una final. Regla de la ficha: «si el árbitro promedia mucho más que la línea, la señal de Menos no vale»: aquí es al revés, el árbitro promedia por debajo, así que la señal de Menos se sostiene. Confianza media (n ≥ 6 de nivel alto: sí, 20 y 103). |
| 2 | Qué se juegan | Final a partido único, primer título de la temporada para ambos; Inter 2º (37 pts), Lazio 1º (42 pts, invicto en liga); ambos «necesita ganar»; no derbi; importancia alta (`notas/`, Sofascore, Flashscore) | **EN CONTRA de Menos** (+ tarjetas): decisivo, tensión, faltas tácticas; prórroga y penales posibles pero los mercados son a 90 min (si hay prórroga NO cuenta). Matiz: no es derbi ni rivalidad de odio (H2H: Inter 8 victorias y 2 empates en los últimos 10 duelos). |
| 3 | Estilo | Posesión 57,7 % Inter / 57,0 % Lazio; Inter 3-5-2, Lazio 4-3-3 (probables). Faltas a favor: Inter 9,9 · Lazio 9,8; en contra 10,7 y 12,8 (n 10/10) | **Sin dato claro / ligeramente a favor de Menos**: dos equipos que quieren la pelota y cometen pocas faltas; «el favorito comete menos» (Inter 1,83). Lazio sí recibe faltas (12,8 en contra). Lazio es el que más cede tarjetas a rivales (2,8 por partido) y el menos que acumula (1,7). |
| 4 | Marcador | `contexto`: Inter encaja mucho (10 goles en 4 partidos), Lazio hizo 6-2 el viernes, ambos marcan en 8 de 9 de Lazio; 5 de 6 de Inter con +2,5 goles. Ficha: goles esperados 4,15 | **En contra de Menos** si se abre (goleada ⇒ menos tarjetas según tipsters; un partido abierto de ida y vuelta no es «cerrado y tardío»). Dato neutral: ritmo abierto = más contragolpes y faltas tácticas, pero también menos bloqueo; sin respaldo medido. |
| 5 | Faltas esperadas | 21,6 (local 11,35 · visitante 10,25); total Menos 23,5 @1,82: L 8/10, V 6/10, D 4/6; Guida ≈ 22 por partido | **Ligeramente a favor de Menos** (≤ 21 baja, ≥ 26 sube: 21,6 está pegado al piso). Directos: 26 faltas en un partido, 5 en otro (muy irregular). |
| 6 | Rivalidad e historial directo | 6 directos (ficha, totales de amarillas): 7, 5, 4, 4, 7, 6 → media **5,5** (Inter 4-3, 1-4, 3-1, 1-3, 2-5, 4-2). Total Menos 5,5 en 3 de 6 · Menos 6,5 en 4 de 6 · Menos 7,5 en 6 de 6 | **EN CONTRA** de Menos 5,5 (50 %): entre estos dos suele haber más que el promedio de cada uno por separado (3,75). Es la razón de peso para no pasar de 5,5 a 4,5. |
| 7 | Regularidad ≥ 7 de 10 y «ambos / más que» | Ver tabla. Series (amarillas, más reciente primero): Inter total partido 5,4,3,2,3,3,3,1,3; Lazio 5,10,7,1,3,4,7,4,2,2 (**últimos 3 de Lazio: 5, 10, 7 = 7,3 de media**; los 3 más recientes de Lazio como equipo: 3, 4, 3 amarillas propias) | Menos 5,5 y 6,5 y 7,5 **cumplen**; Lazio viene subiendo (en contra). Inter sube (4,0 en 3). |
| 8 | Nivel europeo | Puntos × 1,04 (tipster, sin verificar) | Sin efecto en las conclusiones; es competición doméstica de élite. |

## Esperados y colchones
- Total: Inter 2,18 + Lazio 1,57 = **3,75** (Inter: 1,56 a favor / Lazio concede 2,8 → 2,18; Lazio: 1,70 a favor / Inter concede 1,44 → 1,57). Árbitro: 3,6–3,8. Directos: 5,5. Media «mezcla» razonable para el guion ≈ **4,5** (hipótesis mía, no medida).
- Mercado: Betano pone 5,5 en el centro (Más 2,05 / Menos 1,72) y a Lazio como equipo con más tarjetas (1,85 contra 3,00): el precio ve ≈ 5–5,5 puntos y a Lazio con más; los datos de la ficha dicen 3,75 y ven a **Inter** con más tarjetas que Lazio (Inter recibe más que su rival en 5 de 9; Lazio recibe más que su rival en 2 de 10). Esa discrepancia no se resuelve con los datos que hay.

## Tabla de líneas (X de n = veces que se cumplió la línea; L = Inter, V = Lazio, cualquier sede; D = directos)
p = Poisson aproximada, media total 4,5 (escenario datos 3,75 / mercado 5,3 en la columna rango); EV = p·cuota − 1, solo informativo.

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple 7/10 | p (central; rango) | EV central | A favor / en contra |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Total 3,5 | Menos | 3,45 | 3,75 | −0,25 | 7 de 9 | 4 de 10 | 0 de 6 | No | 0,34 (0,23–0,48) | −0,17…+0,65 | Árbitro (60 % ≤3) a favor; V y D en contra |
| Total 3,5 | Más | 1,28 | 3,75 | +0,25 | 2 de 9 | 6 de 10 | 6 de 6 | No | 0,66 | −0,16 | <1,50: no entra al BB; D 6/6 a favor, final a favor |
| Total 4,5 | Menos | 2,30 | 3,75 | +0,75 | 8 de 9 | 6 de 10 | 2 de 6 | No (V 6) | 0,53 (0,39–0,68) | +0,22 | Árbitro (75 % ≤4) a favor; D 2/6 y Lazio al alza en contra |
| Total 4,5 | Más | 1,57 | 3,75 | −0,75 | 1 de 9 | 4 de 10 | 4 de 6 | No | 0,47 | −0,26 | Solo D y contexto a favor |
| **Total 5,5** | **Menos** | **1,72** | 3,75 | **+1,75** | **9 de 9** | **7 de 10** | 3 de 6 | **Sí** | **0,70 (0,56–0,82)** | **+0,21** | A favor: ambos cumplen, árbitro (75 % ≤5), faltas bajas. En contra: D 3/6, final decisiva, Lazio 7,3 en 3, 1 roja = 2 puntos |
| Total 5,5 | Más | 2,05 | 3,75 | −1,75 | 0 de 9 | 3 de 10 | 3 de 6 | No | 0,30 | −0,39 | Solo D |
| Total 6,5 | Menos | 1,40 | 3,75 | +2,75 | 9 de 9 | 7 de 10 | 4 de 6 | Sí | 0,83 (0,72–0,91) | +0,16 | Sólida pero cuota <1,50 (no sirve como pata BB) |
| Total 7,5 | Menos | 1,22 | 3,75 | +3,75 | 9 de 9 | 9 de 10 | 6 de 6 | Sí | 0,91 (0,83–0,96) | +0,11 | Muy sólida, cuota baja (protección) |
| Inter 1,5 | Más | 1,38 | 2,18 | +0,68 | 4 de 9 | 7 de 10 | 4 de 6 | No | 0,64 | −0,12 | <1,50 |
| Inter 2,5 | Menos | 1,67 | 2,18 | +0,32 | 8 de 9 | 5 de 10 | 3 de 6 | No (V 5) | 0,63 (0,57–0,68) | +0,05 | Inter propio 8/9, pero Lazio cede tarjetas (V 5/10) |
| Inter 2,5 | Más | 2,12 | 2,18 | −0,32 | 1 de 9 | 5 de 10 | 3 de 6 | No | 0,37 | −0,22 | — |
| Inter 3,5 | Menos | 1,25 | 2,18 | +1,32 | 9 de 9 | 7 de 10 | 4 de 6 | Sí | 0,82 | +0,02 | <1,50 |
| Lazio 1,5 | Más | 1,22 | 1,57 | +0,07 | 3 de 9 | 4 de 10 | 5 de 6 | No | 0,53 | −0,35 | <1,50, no cumple |
| **Lazio 2,5** | **Menos** | **2,15** | 1,57 | **+0,93** | 8 de 9 | 7 de 10 | 2 de 6 | **Sí** | **0,65 (0,54–0,79)** | **+0,40** | A favor: cumple, colchón +0,93, Inter concede 1,44. En contra: **últimos 3 de Lazio con 3, 4, 3 amarillas propias (0 de 3 en Menos 2,5)**, D 2/6, mercado ve a Lazio con más tarjetas |
| Lazio 2,5 | Más | 1,65 | 1,57 | −0,93 | 1 de 9 | 3 de 10 | 4 de 6 | No | 0,35 | −0,42 | — |
| Lazio 3,5 | Menos | 1,47 | 1,57 | +1,93 | 8 de 9 | 9 de 10 | 4 de 6 | Sí | 0,84–0,93 | +0,2…+0,3 | **Cuota 1,47 <1,50: no sirve como pata BB** |
| 1T total 1,5 / 2,5 | Más 1,70 · Menos 2,07 / Más 2,80 · Menos 1,40 | — | — | — | — | — | — | **sin estadística por tiempo** | no calculada | — | No hay dato de 1T en la ficha ni en Guida; no recomiendo |
| Ambos reciben ≥ 2 | **No** | 2,20 | — | — | Inter ≥2: 4 de 9 | Lazio ≥2: 4 de 10 | 3 de 6 (ambos ≥2) | n/a | 0,57–0,70 (D: 0,50) | +0,25…+0,54 | Ver nota abajo |
| Ambos reciben ≥ 2 | Sí | 1,62 | — | — | — | — | 3 de 6 | n/a | 0,30–0,43 | −0,51…−0,30 | Contra |
| Ambos reciben ≥ 1 | Sí | 1,12 | — | — | Inter ≥1: 9 de 9 | Lazio ≥1: 9 de 10 | 6 de 6 | n/a | 0,70–0,93 | | <1,50; protección |
| Más tarjetas | Inter | 3,00 | 2,18 vs 1,57 | — | Inter más que su rival: 5 de 9 | Lazio más que su rival: 2 de 10 | Inter más: 3 de 6 | n/a | 0,31–0,52 | −0,07…+0,56 | Datos favorecen a Inter, el precio a Lazio |
| Más tarjetas | Lazio | 1,85 | | | | | Lazio más: 3 de 6 (Inter 3, empate 0) | n/a | 0,28–0,50 | −0,48…−0,07 | Precio la favorece; datos no |
| Más tarjetas | Empate | 4,45 | | | | | | n/a | 0,19–0,21 | −0,15…−0,07 | — |

**Notas:** (a) «Ambos ≥2»: por las series, cada equipo tiene ≥ 2 amarillas de forma independiente con probabilidad ≈ 0,57 (Inter) × 0,31 (Lazio) = 0,18; con Poisson de medias del mercado 0,43; en directos 3 de 6. La dependencia (partido tenso sube a los dos) no está modelada: **No @2,20 sale con valor en el papel pero es una hipótesis**, rango amplio. (b) Líneas con cuartos no existen en esta oferta; todas son medias, no hay enteras. (c) Hándicap de tarjetas: no hay líneas leídas.

## Faltas (misma ficha), por si el combo lleva una pata de faltas
- Total Menos 23,5 @1,82: esperado 21,6, colchón +1,9, L 8/10, V 6/10, D 4/6 → **no cumple** (V 6). Guida ≈ 22 faltas por partido: a favor. Inter Menos 12,5 @1,72: L 8/10, V 4/10; Lazio Menos 11,5 @1,72: L 6/10, V 8/10, D 6/6 (no cumplen). Más: Inter Más 12,5 @2,05 (L 2/10); no. Faltas Menos tiene lección favorable en tus boletos (n pequeño), pero aquí ninguna cumple en ambos.

## Jugadores en el once probable con más tarjetas (apunte para `jugadores`)
Once probable Sofascore 13:15 (Inter 3-5-2, Lazio 4-3-3; bajas Carlos Augusto y Šutalo). Amarillas propias en sus últimos partidos jugados (ficha): **Akanji 3 de 9**, Barella 2 de 9 (Betano «recibir tarjeta» 2,67), Zaccagni 2 de 8 (2,30), Provstgaard 2 de 8 (1,91), Leite 1 de 8 (2,35), Rovella 1 de 5 (2,00), Spence 1 de 9, Sučić 1 de 9, Thuram 1 de 9; Lautaro, Dimarco, Belahyane, Frattesi, Isaksen, Noslin, Tavares 0. Los favoritos de Betano con precios más bajos (Pellegrini 1,85, Farcomeni 2,00, Cancellieri 2,02, Cataldi 2,18) **no están en el once probable de Sofascore** (sin historial). Discrepancia a revisar: la ficha trae `tj` de Provstgaard a 6,70 y Akanji 13,50 pero el catálogo BB «Recibir una tarjeta» trae 1,91; no usar la cuota de la ficha para esas líneas hasta aclarar. Guida pitó más a los locales (2,05 contra 1,45) en su muestra.

## Las 3 más sólidas para el combo (solo tarjetas; ninguna garantizada)
1. **Total Menos 5,5 @1,72**: cumple en ambos (9/9 y 7/10), colchón +1,75, árbitro 75 % ≤ 5, conjunto con (3) 9 de 9 y 7 de 10. Contra: directos 3 de 6, final decisiva, Lazio al alza; se cae con 6 puntos (p. ej. 5 amarillas + roja o 6 amarillas). p ≈ 0,70 (0,56–0,82).
2. **Lazio Menos 2,5 @2,15**: única línea de equipo ≥ 1,50 que cumple (8/9 y 7/10), colchón +0,93, EV central +0,40 (informativo). Es la pata **más frágil**: Lazio acumula 3, 4, 3 amarillas en sus últimos tres, el mercado lo ve con más tarjetas y los directos solo la dan 2 de 6. p ≈ 0,65 (0,54–0,79).
3. **Inter Menos 2,5 @1,67**: 8 de 9 propio, pero **no cumple** (Lazio rivales, 5 de 10) y colchón +0,32; la alternativa más fuerte en datos pero sin cuota ni regularidad es **Total Menos 4,5 @2,30** (6 de 10 en Lazio, no cumple). Si hay que elegir una tercera tarjeta con «cumple» y ≥ 1,50: no hay; solo con «ambos ≥2 No @2,20» (sin X de 10; p dependiente de la correlación). Las patas <1,50 que sí cumplen (Total Menos 6,5 @1,40, Lazio Menos 3,5 @1,47, Inter Menos 3,5 @1,25) no valen como pata de BB Boost aunque sean las más seguras.
- **Correlación**: Total Menos 5,5 e Inter/Lazio Menos 2,5 se parecen mucho (Inter ≤2 + Lazio ≤2 ⇒ total ≤ 4): Betano suele bajar el precio BB cuando las patas se solapan; leer `mc-leg`. X de 10 conjunto: **Total Menos 5,5 + Lazio Menos 2,5: Inter 8 de 9 · Lazio 6 de 10**; con Inter Menos 2,5 también: Inter 7 de 9 · Lazio 4 de 10 (`bb_conjunto.py`). Un solo mercado de tarjetas en el combo es lo razonable.

## Predicción comprobable para el `guion`
- **Tarjetas totales (puntos Betano) ≤ 5** (Menos 5,5 @1,72); media esperada ≈ 4–4,5, árbitro Guida con 3–5 amarillas. Cuota ≥ 1,35: sirve.
- Secundaria: **Lazio ≤ 2 puntos** (Menos 2,5 @2,15) y **ninguna tarjeta roja** (No roja Inter 1,09 / Lazio 1,14 no pagan). Falla si hay roja o si el partido se parte (goleada con prórroga no cuenta).
- Si el guion de goles (partido abierto, +2,5) se da, la lectura es «tarjetas normales a bajas»; si el partido se traba 0-0/1-1, subir a 5–7 puntos.

## Resumen en una línea
Tarjetas Menos tiene respaldo de árbitro y de regularidad (Total Menos 5,5 @1,72 con cumple en ambos); el contexto de final y los directos (media 5,5) pesan en contra y por eso solo una pata de tarjetas debe ir al combo.
