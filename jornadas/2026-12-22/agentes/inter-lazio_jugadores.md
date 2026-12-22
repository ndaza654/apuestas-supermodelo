# Inter de Milán – SS Lazio · Supercoppa Italiana (final) · Lectura de jugadores

22-dic-2026, 15:00 Bogotá, San Siro. Mercados de Betano a 90 minutos. Cuotas Betano leídas 13:12 Bogotá (`betano/inter-de-milan-ss-lazio.json`).
Once: Sofascore, **probable**, leído ≈13:15 Bogotá (`alineaciones_sofascore/inter-de-milan-ss-lazio.json`). **No es el oficial** (sale ≈14:00); toda la tabla de abajo depende de él.
Historial: Sofascore, últimos ≤10 partidos jugados por jugador (`jugadores_sofascore/…json`). Cálculo propio de este agente; no usé la p del modelo de jugador (inflada 7–22 puntos). Ficha: titular 0,9 y 80 minutos fijos para todos, así que recalculé minutos y esperados con los minutos reales de cada jugador.
Lo que sigue lo escribí antes de leer el once oficial.

## Enfoque de mercados (jugadores)
- Partido abierto y de goles: Inter encaja 10 en sus últimos 4 y Lazio marcó 2+ en 13 de 14 (ver `notas/`). Las dos defensas conceden. Los mercados de jugador que más pesan son **tiros al arco de los tres de arriba de Lazio, anota-o-asiste y las atajadas de los dos porteros**.
- Árbitro Guida: 3,5 amarillas por partido en sus últimos 20 (3,84 en 103). La tarjeta de jugador no tiene un «cumple» en ningún jugador (ver abajo).
- Faltas y entradas: sin señal fuerte en jugadores del once, salvo entradas de Belahyane (Lazio) y faltas de Zaccagni.

## Regla del 25-nov (estrategias/jugadores.md): lectura punto por punto
| Punto de la ficha | Dato leído | A favor / en contra / sin dato |
|---|---|---|
| 1. Solo con once oficial o probable | Probable de Sofascore 13:15 Bogotá. Inter 3-5-2: Provedel; Bisseck, Akanji, Bastoni; Spence, Barella, Zieliński, Sučić, Dimarco; Thuram, Lautaro. Lazio 4-3-3: Mandas; Mussolini, Leite, Provstgaard, Tavares; Frattesi, Belahyane, Rovella; Isaksen, Noslin, Zaccagni. Bajas: Carlos Augusto (Inter), Šutalo (Lazio). Dudoso: Dele-Bashiru (Lazio, salió lesionado el viernes, según la previa de Flashscore). | A favor de las líneas del once; en contra de cualquiera fuera de él (sin historial guardado). |
| 2. Esperado = tasa/90 × minutos/90 × factor del rival | Calculado por jugador abajo. Factor del rival: Lazio concede 12,7 remates y 4,3 tiros al arco; Inter concede 12,3 remates y 4,8 tiros al arco (ficha). Lazio concede un poco menos a lo que Inter produce (5,7 al arco a favor). | Neutro: el factor no mueve más de ±0,5 sobre la tasa propia. |
| 3. Rival: qué concede al puesto/rol y portero rival | Inter encaja 1,4 goles por partido pero 10 en 4, con Provedel recién llegado (4 partidos); Lazio concede 1,1 goles por partido. Contra un Inter frágil, los de arriba de Lazio tienen guion a favor. | A favor de Isaksen, Zaccagni, Noslin y Frattesi (tiros al arco); sin dato del puesto específico (la ficha no trae lo que cada rival concede por posición). |
| 4. Guion | Partido abierto, los dos «necesitan ganar» (final). La previa de Flashscore va por Lazio ganador. | A favor de remates y tiros al arco de ambos y de las atajadas de los dos porteros. En contra de «Menos» de cualquier jugador ofensivo. |
| 5. Regularidad ≤10 partidos y minutos | En la tabla por jugador. Lautaro: 8 partidos, 59–90 min en los últimos 6 y 21/13 en los dos primeros (volvió de baja). Thuram: 64 min de media, sustituido antes del 70 en 5 de 9. | Lautaro y Thuram: minutos en contra para escalones altos. Resto del once: minutos buenos (Belahyane 88, Frattesi 80, Barella 80, Mandas 90). |
| 6. Goleador | Se calcula porque el usuario lo ofrece (anota, anota-o-asiste). «p mezcla» no se usa (sin validar). | Ver tabla. |

## Alineaciones: qué cambia el once oficial
- Si **Thuram no juega** y entra Pio Esposito (Inter): Esposito **no tiene historial guardado** (omitido por la regla del once), no se recomienda ninguna línea suya. Quedan las de Lautaro, que sube en minutos.
- Si **Lautaro o Thuram juegan menos de 70 minutos**: las líneas de ambos pierden minutos. Entrada cara en un final: probable que jueguen 70–90.
- **Calhanoglu** no está en el once probable; sin historial guardado y sin línea de Betano. No entra.
- Lazio: cualquier cambio en el tridente (Gudmundsson, Cancellieri, Pinamonti, Taylor, Cataldi tienen línea de Betano pero **no historial** → no se recomiendan; si el oficial mete a uno, sin historial no se juega).
- Si **Dele-Bashiru** (dudoso) juega por Rovella o Frattesi: afecta entradas/faltas del medio, sin línea recomendada hoy.
- Inter: nota de nombres. Sofascore y Betano ponen a **Provedel** (no Sommer) como portero de Inter; Josep Martínez solo tiene línea de tarjeta. Atajadas de Inter = Provedel.

## Lectura por jugador (once probable, con línea de Betano)
Leyenda: «X de n» = veces que llegó al escalón en sus últimos n partidos jugados (n ≤ 10; entre paréntesis, en los últimos 7). «col» = esperado − (k − 0,5). Cumple = 7 de 10 (n mínimo 7). Entradas = entradas totales de Sofascore (Betano cuenta entradas totales; no son idénticas). Minutos esperados = media de sus minutos reales (Lautaro 78 y Thuram 70 si son titulares, por su recuperación/rotación).

### Inter
- **Lautaro Martínez** (F, 8 partidos, min 62·90·90·83·70·59·21·13; goles 3, asistencias 5 en 8; amarillas 0). Remates 3,87/90 → esperado 3,3 (min 78) pero distribución: 2·6·2·4·2·2·3·0, así que **3+ @1,23 cae en 3 de 8** (no cumple), 4+ @1,60 2 de 8. Tiros al arco 1+ @1,21 4 de 8 (esperado 1,0). Faltas 1+ @1,25 3 de 8. **Anota @2,00: 3 de 8. Anota o asiste @1,55: 6 de 8** (no cumple 7 de 10: 75 %, n 8). Asiste 1+ @3,00: 5 de 8. Tarjeta @11,0: 0 de 8. Previa Flashscore: 9 goles a Lazio, los últimos 4 en el 1T. Tras la baja volvió a minutos largos: mínimo 59 en los últimos 6.
- **Marcus Thuram** (F, 9 partidos, min medio 64; goles 4, asistencias 1; amarillas 1). Remates 3+ @1,50: 4 de 9 (3 de 7), no. Tiros al arco 1+ @1,42: **6 de 9 (4 de 7)**, esperado 0,78·(70/64)=0,85, col +0,28 pero minutos irregulares. Anota @2,02: 4 de 9. Anota o asiste @1,75: 5 de 9. Faltas 1+ @1,17: 4 de 9. Tarjeta @15,0: 1 de 9.
- **Nicolò Barella** (M, 9, min 80; goles 2, asistencias 2; amarillas 2). Remates 1+ @1,18 8 de 9 (7 de 7), 2+ @1,88 5 de 9 (4 de 7), 3+ @3,70 2 de 9. Tiros al arco 1+ @2,10: 2 de 9 (no). Faltas 1+ @1,12 7 de 9, 2+ @1,62 3 de 9. Entradas 1+ @1,11 8 de 9, 2+ @1,60 4 de 9 (esperado 1,44, col −0,06). Anota @4,60: 2 de 9; anota o asiste @2,65: 3 de 9. Tarjeta @9,25: 2 de 9.
- **Federico Dimarco** (M/carrilero, 9, min 78). Remates 2+ @1,36 4 de 9 (2 de 7); 3+ @2,10 3 de 9. Tiros al arco 1+ @1,67: 5 de 9 (4 de 7), esperado 0,78. **Faltas cometidas: 0 en los 9** (1+ @1,57 es 0 de 9; dato raro, pero es lo que trae Sofascore; no entra). Entradas 1+ @1,19 7 de 9. Asistencias 1+ @2,90: 4 de 9 (xA 0,03–0,47). Anota o asiste @2,25: 5 de 9. Tarjeta @15,0: 0 de 9.
- **Djed Spence** (carrilero, 9, min 77). Remates 1+ @1,57 4 de 9 (3 de 7). Tiros al arco 1+ @2,50: 3 de 9. Entradas 1+ @1,18 7 de 9; 2+ @1,87 3 de 9. Faltas 1+ @1,52 3 de 9. Asiste 1+ @4,05: 2 de 9. Tarjeta @13,5: 1 de 9.
- **Petar Sučić** (M, 9, min medio 58: entra y sale, 4 de 9 con 12 min o menos). Remates 1+ @1,26 5 de 9. Tiros al arco 1+ @2,32 3 de 9. Entradas 2+ @1,40 2 de 9 (esperado 1,22; no). Anota @3,45: 3 de 9. Si es titular de 90, sube; sus minutos son ambiguos.
- **Manuel Akanji** (D, 9, min 82; amarillas 3 de 9). Entradas 1+ @1,11 6 de 9, 2+ @1,60 4 de 9 (3 de 7). Remates 1+ @1,67 4 de 9. **Tarjeta @13,5: 3 de 9** (la cuota implica 7 %; 33 % histórico, n 9, árbitro 3,5/partido; es un dato, no una recomendación).
- **Bisseck** (D, 6 partidos, 76–90 min): 2 tiros al arco en 6 partidos; sin línea que valga. **Bastoni** (D, solo 4 partidos, min 14·41·90·90): historial corto, sin línea recomendada. **Zieliński**: sin línea de Betano (no aparece en `betano`). **Provedel** (G, 4 partidos, 90 min cada uno): atajadas 7·5·3·3 (ver abajo).

### Lazio
- **Gustav Isaksen** (F, 10, min 77; goles 5 de 10, asistencias 4 de 10, 7 de 10 con gol o asistencia; amarillas 0). Tiros al arco 1+ @1,42 **7 de 10 (5 de 7) cumple**, esperado 1,10 (1,29/90 × 77/90), col +0,60; 2+ @2,92 3 de 10. Remates 3+ @1,53: 6 de 10 (4 de 7), col +0,10; 4+ @2,27 3 de 10. Faltas cometidas 1+ @1,42: 5 de 10. Anota @3,50: 5 de 10 (hot; goles de la temporada: 5 de 6 antes del descanso, según la previa). **Anota o asiste @2,72: 7 de 10 cumple.** Asiste 1+ @6,10: 4 de 10. Faltas recibidas 2,8 por partido (sin mercado).
- **Mattia Zaccagni** (F, 8, min 75; goles 4 de 8, asistencias 3 de 8; amarillas 2 de 8). Tiros al arco 1+ @1,55: **6 de 8 (6 de 7)**, esperado 0,88, col +0,38; remates 2+ @1,28 6 de 8, 3+ @1,82 3 de 8. Faltas 1+ @1,29 7 de 8 (6 de 7), 2+ @2,32 2 de 8. Entradas 1+ @1,22 5 de 8. **Anota o asiste @2,20: 6 de 8.** Anota @3,25: 4 de 8. Asiste 1+ @3,95: 3 de 8. Tarjeta @8,00: 2 de 8.
- **Tijjani Noslin** (F, 10, min 80; goles 3, asistencias 3; amarillas 0). Remates 3+ @1,24: 4 de 10 (no cumple, a esa cuota). Tiros al arco 1+ @1,55: 4 de 10 (3 de 7): **no cumple** (esperado 0,60, col +0,10). Faltas 1+ @1,50: 6 de 10 (4 de 7). Anota @2,80: 3 de 10. Anota o asiste @2,10: 6 de 10.
- **Davide Frattesi** (M, 10, min 80; goles 3, asistencias 1). **Tiros al arco 1+ @1,80: 7 de 10 (6 de 7) cumple**, esperado 0,80, col +0,30. Remates 1+ @1,09 8 de 10; 2+ @1,55 6 de 10 (5 de 7); 3+ @2,62 4 de 10. Entradas 1+ @1,14 6 de 10; 2+ @1,70 3 de 10. Faltas 1+ @1,42 5 de 10. Anota @3,95: 3 de 10; anota o asiste @3,30: 3 de 10.
- **Reda Belahyane** (M, 10, min 88). **Entradas 2+ @1,50: 6 de 10 (5 de 7)**, esperado 1,80, col +0,30; 1+ @1,09 8 de 10; 3+ @2,45 3 de 10. Remates 1+ @1,72: 2 de 10 (no). Faltas 1+ @1,47: 4 de 10. Tarjeta @7,9: 0 de 10.
- **Oliver Provstgaard** (D, 8, min 83; amarillas 2 de 8). Entradas 1+ @1,26 7 de 8; 2+ @2,15 4 de 8. Faltas 1+ @1,30 5 de 8. Tarjeta @6,70: 2 de 8.
- **Nuno Tavares** (D/carrilero, 7 partidos, min 73). Remates 1+ @1,50: 5 de 7 (71 %, n 7, 5 de 7). Entradas 2+ @1,34 4 de 7; 3+ @2,00 4 de 7. Faltas 1+ @1,47: 3 de 7.
- **Diogo Leite** (D, 8, min medio 57, no completo: 14·24·45·45): faltas 2+ @1,82 4 de 8; sin línea recomendada. **Mussolini**, **Rovella** (5 partidos, min medio 30; 1 titularidad completa): sin línea suya o historial insuficiente.

### Porteros: atajadas (Betano ofrece las dos)
Atajadas esperadas por Poisson de los tiros al arco rivales (ficha: Inter 5,0 al arco esperado, Lazio 5,05) menos goles esperados: ≈3,3–3,5 cada uno. Es una heurística propia, sin validar.
- **Mandas (Lazio), 10 partidos de 90 min**: atajadas 6·1·6·6·2·6·2·0·3·2 (media 3,4; distribución en dos grupos: o muy pocas o 6). Escalones: **3+ @1,31: 5 de 10 (4 de 7)**, col +0,90; 4+ @1,85: 4 de 10 (4 de 7), col −0,10; 5+ @2,70 y 6+ @4,45: 4 de 10. No cumple el 7 de 10 en ningún escalón. Lectura de contexto: Inter es el equipo que más tira al arco de los dos (5,7 a favor) y llega con 5 goles en el último partido. Si Inter domina, Mandas llega a 3+; si Lazio manda temprano, no. 3+ a 1,31 queda por debajo de 1,40.
- **Provedel (Inter), 4 partidos de 90 min** (acaba de llegar al once según Sofascore): atajadas 7·5·3·3. 2+ @1,30 4 de 4; **3+ @2,02: 4 de 4** (col +2,00 sobre la tasa propia, pero n = 4, no cumple por muestra); 4+ @3,20: 2 de 4; 5+ @5,80: 2 de 4; 6+ @10,50: 1 de 4. Lazio hace 2,9 goles por partido, tira 5,3 al arco y Inter encaja mucho: guion a favor de atajadas. Límite: 4 partidos no es historial; el 3+ @2,02 vale como lectura de contexto (Lazio ataca y marca), no como regularidad.
- Caso del usuario («Donnarumma atajadas 3+», 29-nov): ahí había favorito claro. Aquí el favorito de Betano es Inter (1,83; empate 3,95; Lazio 3,95) pero la previa va por Lazio y las dos defensas conceden, así que **las dos atajadas dependen del guion abierto** y no de un favorito.

### Líneas de jugador de Betano sin historial guardado (no se recomiendan)
Inter: Pio Esposito, Bonny, Mkhitaryan, Curtis Jones, Luis Henrique, Pavard, Stones, Bovo, Marello, Stanković, Josep Martínez, Di Gennaro, Farronato. Lazio: Gudmundsson, Pinamonti, Cancellieri, Taylor, Cataldi, Serra, Marušić, Lazzari, Floriani, Farcomeni, Doekhi, Pellegrini, Farès, Patric, Bordon, Renzetti, Motta. Si el once oficial pone a alguno de titular, su línea sigue sin recomendarse hasta releer el historial.

## Tabla: las líneas de jugador más sólidas (cuota ≥ 1,40, once probable)
Orden por solidez (regularidad, minutos, contexto). Datos: Sofascore, últimos ≤10 partidos jugados. «Cumple» = 7 de 10. Dependen de que el jugador sea titular.

| # | Jugador (equipo) | Línea @cuota | X de n (últimos 7) | Esperado | Col | Min | Titular | Cumple | Qué lo afecta |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Isaksen (Lazio) | Tiros al arco 1+ @1,42 | 7 de 10 (5 de 7) | 1,10 | +0,60 | 77 | Probable (Sofascore 13:15) | Sí | Inter encaja mucho; Isaksen es el que más tira al arco de Lazio (1,29/90). Si el oficial lo deja en banca, cae. Dependiente del guion de Lazio. |
| 2 | Frattesi (Lazio) | Tiros al arco 1+ @1,80 | 7 de 10 (6 de 7) | 0,80 | +0,30 | 80 | Probable | Sí | Mediocampista que llega: 8 de 10 con remate. Cuota 1,80 implica 56 %, su 7 de 10 es 70 %. Si juega Dele-Bashiru o Taylor en su lugar, no hay historial. |
| 3 | Zaccagni (Lazio) | Tiros al arco 1+ @1,55 | 6 de 8 (6 de 7) | 0,88 | +0,38 | 75 | Probable | No (6 de 8, 75 %) | Mismo guion que Isaksen/Frattesi. Los tres en un combo son la misma apuesta (Lazio tira al arco): se cuentan como una sola. |
| 4 | Lautaro (Inter) | Anota o asiste @1,55 | 6 de 8 | n/a | n/a | 78 | Probable (vuelve de baja, 62 min el último) | No (6 de 8) | 3 goles + 5 asistencias en 8; histórico contra Lazio a favor (9 goles, 1T). El riesgo es de minutos y de que juegue Thuram solo en lo ofensivo. |
| 5 | Isaksen (Lazio) | Anota o asiste @2,72 | 7 de 10 | n/a | n/a | 77 | Probable | Sí | Los 5 goles y 4 asistencias en 10; la cuota implica 37 %, su historia 70 %. Racha reciente de Lazio (6-2 el viernes). |
| 6 | Mandas (Lazio) | Atajadas 3+ @1,31 (4+ @1,85) | 5 de 10 (4 de 7) | 3,4 | +0,90 (3+) / −0,10 (4+) | 90 | Seguro (10 de 10 titular) | No | Cuota < 1,40. Cumple solo si Inter tira al arco; Inter va a necesitar ganar. 4+ @1,85 es 4 de 10. |
| 7 | Provedel (Inter) | Atajadas 3+ @2,02 | 4 de 4 | 4,5 (n 4) | +2,0 | 90 | Probable | No (n 4) | Lazio marca 2+ en 13 de 14 y ambos marcan en 8 de 9; con n 4 es lectura, no regularidad. 2+ @1,30 4 de 4. |
| 8 | Belahyane (Lazio) | Entradas 2+ @1,50 | 6 de 10 (5 de 7) | 1,80 | +0,30 | 88 | Probable | No (6 de 10) | Su partido depende de cuánto defienda Lazio sin balón; si Lazio domina, baja. Entradas Betano ≠ Sofascore. |

Extras cerca del corte (no entran a la tabla): Thuram tiros al arco 1+ @1,42 (6 de 9, 4 de 7; minutos 64), Noslin faltas 1+ @1,50 (6 de 10), Tavares remates 1+ @1,50 (5 de 7), Isaksen remates 3+ @1,53 (6 de 10), Frattesi remates 2+ @1,55 (6 de 10), Dimarco tiros al arco 1+ @1,67 (5 de 9), Akanji entradas 2+ @1,60 (4 de 9).
Líneas con cuota < 1,40 que sí cumplen (por si ayuda al equilibrio de un BB): Barella remates 1+ @1,18 (8 de 9), Barella entradas 1+ @1,11 (8 de 9), Frattesi remates 1+ @1,09 (8 de 10), Belahyane entradas 1+ @1,09 (8 de 10), Zaccagni faltas 1+ @1,29 (7 de 8), Provstgaard entradas 1+ @1,26 (7 de 8), Spence entradas 1+ @1,18 (7 de 9), Dimarco entradas 1+ @1,19 (7 de 9).

## Parejas «cualquiera de los jugadores…» (Betano las ofrece)
Probabilidad de la unión con las frecuencias de cada uno (independencia; **no sumar a ciegas**: hay dependencia por el partido y el equipo, y las dos muestras son de pocos partidos). «Impl» = 1/cuota. Solo con los dos jugadores en el once probable y con historial.

| Pareja (stat) | Cuota | Impl | Hist. de cada uno | Unión indep. | Lectura |
|---|---|---|---|---|---|
| Lautaro o Isaksen (anota) | 1,57 | 64 % | 3 de 8 · 5 de 10 | 69 % | Cada uno por separado no cumple (3 de 8) o es la racha de Isaksen; la unión sale ligeramente por encima del precio, con un solo partido de ventaja de 5 puntos. |
| Lautaro o Zaccagni (anota) | 1,55 | 65 % | 3 de 8 · 4 de 8 | 69 % | Igual. |
| Lautaro o Noslin (anota) | 1,50 | 67 % | 3 de 8 · 3 de 10 | 56 % | Por debajo del precio. |
| Isaksen o Zaccagni (anota) | 2,02 | 50 % | 5 de 10 · 4 de 8 | 75 % | Parece caro de sobra; Lazio marcó 2+ en 13 de 14, pero ambos juntos por encima de 70 % es lo que dicen 18 partidos de los dos, con goleadas contra rivales débiles. Dependen del mismo guion. |
| Lautaro o Noslin (anota o asiste) | 1,24 | 81 % | 6 de 8 · 6 de 10 | 90 % | Cuota baja (< 1,40). |
| Lautaro o Zaccagni (anota o asiste) | 1,25 | 80 % | 6 de 8 · 6 de 8 | 94 % | Cuota baja. |
| Isaksen o Barella (anota o asiste) | 1,70 | 59 % | 7 de 10 · 3 de 9 | 80 % | La más interesante por precio: Isaksen aporta casi todo (70 %); Barella suma poco. |
| Isaksen o Spence (anota o asiste) | 1,78 | 56 % | 7 de 10 · 2 de 9 | 77 % | Igual: es Isaksen con un acompañante. |
| Noslin o Zaccagni (anota o asiste) | 1,57 | 64 % | 6 de 10 · 6 de 8 | 90 % | Los dos de Lazio: dependientes del mismo guion; 90 % independiente es optimista. |
| Zaccagni o Dimarco (anota o asiste) | 1,47 | 68 % | 6 de 8 · 5 de 9 | 89 % | Equipos distintos: menos dependiente. |
| Noslin o Dimarco (anota o asiste) | 1,44 | 69 % | 6 de 10 · 5 de 9 | 82 % | Igual. |
| Dimarco o Lautaro (asiste) | 1,88 | 53 % | 4 de 9 · 5 de 8 | 79 % | Asistencias: Lautaro 5 de 8 es un dato alto para un delantero (n 8). |
| Lautaro o Zaccagni (asiste) | 2,15 | 47 % | 5 de 8 · 3 de 8 | 77 % | Mismo comentario. |

Parejas con Pio Esposito, Taylor, Stanković: **sin historial**, no se calculan.
**Parejas «tarjeta»: problema de datos.** Betano da Provstgaard o Belahyane @1,39 (impl 72 %) y Lautaro o Sučić @1,98, pero sus tarjetas individuales pagan @6,70 / @7,90 y @11,0 / @11,5 (la unión sería ≈ 26 % y ≈ 17 %). Los precios de pareja no cuadran con los individuales; el extractor las etiqueta como «tarjeta» (tipo 1001136) y probablemente sea otro mercado. No las analizo hasta releer qué son.

La mayor parte de la «ventaja» de las parejas sale de lo mismo: los números de Isaksen, Zaccagni y Lautaro en 8–10 partidos son altos porque Lazio y Inter vienen de goleadas. En balances anteriores el modelo estaba inflado y las líneas de jugador ofrecidas acertaron 12 % (ROI −62 %); las que el usuario elige salen mejor. Son lectura, no predicción.

## Tarjetas de jugador (sin «cumple»)
Ningún jugador del once llega a 7 de 10 amarillas (la tasa más alta: Akanji 3 de 9, Zaccagni 2 de 8, Provstgaard 2 de 8, Barella 2 de 9). Cuotas: Provstgaard 6,70 · Zaccagni 8,00 · Barella 9,25 · Belahyane 7,90 · Akanji 13,50. Árbitro Guida 3,5 amarillas por partido (últimos 20), 3,84 en 103 partidos, 2 penales en 20. Sin línea de tarjeta recomendada; la lectura de tarjeta de equipo es del agente de tarjetas.

## Predicciones comprobables para el `guion` (escritas antes del once oficial)
1. **Isaksen y Zaccagni tienen al menos 1 tiro al arco cada uno** (cuotas 1,42 y 1,55; 7 de 10 y 6 de 8). Probabilidad aproximada del par: ≈ 50 %, no es un hecho: si Lazio no domina, no se da.
2. **Frattesi tira al arco al menos una vez** (1,80; 7 de 10).
3. **Lautaro participa en un gol (anota o asiste)** (1,55; 6 de 8), con la condición de que juegue ≥ 70 minutos. Falla si sale tocado o por rotación.
4. **Mandas hace ≥ 3 atajadas y Provedel hace ≥ 3 atajadas** (cada una en su equipo; 5 de 10 y 4 de 4). Ninguna de las dos tiene 7 de 10. Mi estimación (Poisson, sin validar): las dos llegan a 3 ≈ 40 %; al menos una ≈ 80 %.
5. **Ningún jugador del once recibe roja** (sin cuota; lo normal con Guida: 0,1 rojas por partido).

## Límites
- Once solo probable (Sofascore 13:15). Si el oficial cambia el tridente, el mediocampo o los porteros, recalcular.
- Historial Sofascore: Provedel 4 partidos, Bastoni 4, Rovella 5, Bisseck 6, Zieliński 6; Lautaro 8, Zaccagni 8, Thuram 9. Con n < 10 el «cumple» (7 de 10) no se puede alcanzar en sentido estricto; reporto X de n y lo declaro.
- «Entradas»: totales de Sofascore; Betano usa entradas totales (pueden diferir). «Faltas recibidas»: tiene Sofascore pero Betano no las ofrece por jugador.
- La competición de cada fila del historial no está indicada en el archivo (mezcla de Serie A, Copas y Europa): no ajusté por nivel del rival.
- Esperado = tasa/90 × minutos reales medios; con la distribución sesgada (Lautaro remates 3,3 esperado, pero 3+ solo en 3 de 8) la media sobreestima el escalón: por eso leo X de n, no el colchón.
- No usé la p del modelo de jugador (inflada 7–22 puntos). No se valida la heurística de atajadas por Poisson.
- Dos o tres jugadores de Lazio con tiros al arco (Isaksen, Frattesi, Zaccagni) en un combo cuentan casi como una sola apuesta (mismo guion de Lazio). Mandas 3+ atajadas apuesta a que Inter tire al arco; choca con un guion «Lazio domina y Inter apenas llega».
