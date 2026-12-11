# Jugadores · 11-dic-2026 · Elche – Sevilla y Udinese – Frosinone (para un BB Boost de un solo partido)

Agente `jugadores`. Fuentes y horas: onces PROBABLES de Sofascore leídos el 11-dic 11:42 Bogotá (`onces_probables_1145.md`; `confirmed=false`, oficial ≈ 13:45); líneas de jugador de Betano leídas 11:39 Bogotá (`betano/<clave>.json`); catálogo del Bet Builder 11:39–11:45 (`bb/catalogo_1145.json`); historial por jugador de Sofascore generado 00:06 Bogotá (`jugadores_sofascore/`, últimos 10 partidos del equipo; fila solo si el jugador sumó minutos). Todo sujeto a once oficial. Sin navegador ni red en esta pasada. No se usó la p del modelo de jugador (inflada).

Columnas del historial: min, remates, al arco, goles, asistencias, amarillas, rojas, faltas cometidas, entradas ganadas, atajadas, entradas totales, faltas recibidas, centros, xA, rating. «Entradas» = entradas TOTALES de Sofascore (Betano «Tackles totales», liquida con Opta: puede diferir en ±1). «X de n» = veces que llegó a k en los últimos n partidos jugados; X7 = últimos 7 (cumple ≥ 5 de 7); el esperado = tasa por 90 × minutos esperados (promedio de sus partidos con ≥ 45 min) / 90; colchón = esperado − (k − 0.5), informativo.

## 0. Hallazgos que condicionan todo (leer primero)

1. **El catálogo del BB NO trae remates, tiros al arco, atajadas ni «anotar en cualquier momento» de jugador** (en ambos partidos aparecen como mercados con 0 selecciones: `Grady Diangana Remates totales 0`, `Matias Dituro Atajadas de Portero 0`, `M. Okoye Atajadas de Portero 0`, `Anotar en cualquier momento 0`). Esas líneas existen en Betano como sencillas (`betano/<clave>.json`) pero **no se pueden meter en el Bet Builder**. Lo que sí entra al BB de jugador: faltas cometidas, entradas (tackles totales), faltas recibidas, asistencias, anota o asiste, recibir tarjeta, pases, fueras de juego y remates / tiros al arco solo del PRIMER TIEMPO. De estos, pases, fueras de juego y 1T no tienen historial en el repo (la fila de jugador no trae pases, offsides ni desglose por tiempo): **sin dato, no se recomiendan**.
2. **Pareja «cualquiera de los jugadores…»:** `parejas = []` en Betano en los dos partidos; no se ofrece, no se analiza.
3. **Jugadores del once probable de las 11:42 SIN historial** (el filtro del 4-dic se hizo con el once de las 00:05, que era otro): **Grady Diangana (Elche)** y **Gabriele Calvani (Frosinone)** están en `jugadores_omitidos`. Sus líneas no se recomiendan hasta releerlos. A la inversa, Aguado (Elche) y Cittadini (Frosinone) estaban en el once de las 00:05 y ya no están en el de las 11:42 (tienen historial, no se usan).
4. **Dudas:** Dituro (Elche) figuraba «duda» a las 00:05 y las notas de contexto lo mantienen como duda; el once de las 11:42 lo trae titular. Si el portero cambia, cualquier línea de Dituro cae. Boayar (Elche) duda; Ebosse (Udinese) duda.
5. **Minutos poco fiables:** Bobček (Frosinone, 4 partidos, 69-82-19-27 min: vuelve de lesión), Zerbin (Frosinone: solo 1 de 9 partidos de titular, el resto 10–25 min), Lovrić y Alaba (Udinese, 4 partidos, Alaba 3–45 min), Bigas (Elche, 4 partidos, 12–120 min), Lemar (Elche, 24–87 min). No se recomiendan líneas que dependan de 90 minutos de ellos.
6. El `contexto/<clave>.json` aún dice «Sin alineación publicada» (se generó antes de los onces de las 11:42): está desactualizado en ese punto; las notas sí traen el once de las 00:06.

## 1. Lectura de jugadores (puntos de `estrategias/jugadores.md`)

| # | Punto de la ficha | Dato leído | Elche – Sevilla | Udinese – Frosinone |
|---|---|---|---|---|
| 1 | Solo con once oficial o probable (fuente y hora) | Sofascore 11:42, probable, no oficial | A favor (hay once probable); en contra: no es oficial, Dituro en duda y Diangana sin historial | A favor (once probable); en contra: no oficial, Calvani sin historial, Ebosse duda |
| 2 | Esperado = tasa/90 × minutos | calculado por línea (tablas abajo) | Los titulares fijos tienen 85–90 min esperados (Agoumé ~85, Suazo ~90, Iglesias ~87); Vargas ~68, Correia ~74 y Lemar ~75 son de cambio temprano | Okoye/Palmisani 90; Masini ~78, Calò ~84, Ghedjemis ~85; Zerbin ~90 en la cuenta pero es un promedio engañoso (1 titularidad en 9) |
| 3 | Rival: qué concede al puesto | Sevilla concede 11,3 remates y 4,4 al arco; Elche concede 13,2 y 3,9; Frosinone concede 17,9 remates y 6,7 al arco; Udinese 13,1 y 5,2 | Mixto: Elche concede poco al arco (3,9) y Sevilla concede poco remate (11,3): sin ventaja clara para delanteros | A favor de los atacantes de Udinese (Frosinone concede 6,7 al arco) y de los de Frosinone (21,5 remates propios); en contra: Udinese concede pocos remates (13,1) |
| 4 | Guion: quién domina | xG 10 partidos: Sevilla 1,95 a favor / 1,05 en contra; Elche 1,30 / 1,78; posesión Elche 58,8 %. Cuotas 1X2: Elche 4,10 · X 3,55 · Sevilla 1,91. Frosinone xG 2,05 / 2,02, Udinese 1,14 / 1,97; cuotas Udinese 2,95 · X 3,70 · Frosinone 2,27 | Sevilla es el mejor por llegadas y xG; Elche tendrá la pelota y «necesita ganar» (técnico interino, 19º, pierde 6 de 7 en casa; esa bandera es lectura mía de la tabla, no de la fuente). Sin dominador claro: partido de duelos (27,6 faltas esperadas, árbitro 4,55 amarillas por partido) | Frosinone es más peligroso (mejor ataque de la liga, 21,5 remates, 7,5 al arco) pero Udinese (19º, técnico nuevo) necesita ganar y juega en casa; Betano espera goles (ambos marcan Sí 1,52). Dominio de Frosinone en llegadas, no en pelota |
| 5 | Regularidad ≤10 partidos y minutos | ver tablas por jugador | Pocas líneas con ≥ 5 de 7 en el mercado BB | Una línea BB con cumple fuerte (Masini) y una sencilla excelente (Palmisani) |
| 6 | Goleador (solo si el usuario lo pide) | Betano trae `anota`/`anota o asiste` | Mencionado solo como dato (Correia 5 de 8 anota o asiste) | Calò anotó en 5 de 10 (@4,45); Ghedjemis 4 de 10 anota o asiste @2,35. Sin validar |

Tasa de referencia del usuario (`lectura_usuario.md`, n pequeño, sin validar): atajadas ≈ 70 %, tiros al arco de jugador 5 de 7, anota o asiste 6 de 6; goleador «anota» 40 %. La medición general de líneas de jugador es mala (acierto 12,4 % en ofrecidas, ROI plano −61,6 %) y las que él elige salen mejor por selección propia: son pistas, no leyes.


## 2. Elche – Sevilla (LaLiga, 15:00 Bogotá) — once probable Sofascore 11:42

Once Elche (4-3-3): Dituro; Sangaré, Chust, Bigas, Revivo; Villar, Lemar, Morcillo; Diangana, Niño, Valera. Sevilla (4-2-3-1): Vlachodimos; Iglesias, Castrin, Salas, Suazo; Agoumé, Kochorashvili; Vargas, Fofana, Correia; Stassin. Bajas: Elche Buonanotte (suspendido), R. Sánchez; Sevilla A. González, Carmona. Árbitro Jon Ander González Esteban (Sofascore 4,54 amarillas y 0,24 rojas por partido; ValueStats: últimos 20, 4,55 amarillas, 7 penales).

### Portero (atajadas)
- **Dituro (Elche) 3+ @1,44:** 3 de 8 (series 2-1-1-7-2-4-5-0, promedio 2,75), 4+ @2,05 3 de 8, 5+ @3,35 2 de 8. No cumple, cuota < 1,50 en 3+, y es duda (00:05). El contexto lo respaldaría a medias: Sevilla es quien más llega (6,8 al arco) pero Elche concede solo 3,9 al arco; estimo ≈ 3-4 atajadas, justo en la línea.
- **Vlachodimos (Sevilla) 3+ @1,55:** 3 de 8 (1-7-2-2-2-2-3-5, promedio 3,0), 2+ @1,16 7 de 8 (cuota inútil). No cumple. Elche tiene la pelota y «necesita ganar» pero tira poco al arco en casa-liga (4,9 al arco de media).
- **Veredicto portero: sin pata de portero en este partido** (ninguna cumple) **y además no entran al BB** (catálogo vacío). Solo existiría como sencilla.

### Líneas de jugador (titulares del once probable; X7 = últimos 7, cumple ≥ 5)

**Entradas (tackles totales)** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Lucien Agoumé (V, M, ~85) | 4+ @2.72 | 5 de 7 | 5 de 8 | 3.38 | -0.12 | SÍ |
| Gabriel Suazo (V, D, ~90) | 4+ @2.07 | 5 de 7 | 5 de 8 | 3.25 | -0.25 | SÍ |
| Lucien Agoumé (V, M, ~85) | 3+ @1.72 | 5 de 7 | 6 de 8 | 3.38 | +0.88 | SÍ |
| Buba Sangaré (L, D, ~85) | 3+ @2.15 | 4 de 6 | 4 de 6 | 3.5 | +1.0 | no |
| Gabriel Suazo (V, D, ~90) | 5+ @3.4 | 4 de 7 | 4 de 8 | 3.25 | -1.25 | no |
| Juan Iglesias (V, D, ~87) | 4+ @1.95 | 4 de 7 | 5 de 8 | 4.5 | +1.0 | no |
| Víctor Chust (L, D, ~90) | 2+ @1.6 | 3 de 7 | 4 de 8 | 1.62 | +0.12 | no |

**Faltas cometidas** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Lucas Stassin (V, F, ~73) | 2+ @1.78 | 4 de 7 | 4 de 7 | 1.55 | +0.05 | no |
| Gonzalo Villar (L, M, ~74) | 2+ @1.72 | 4 de 7 | 4 de 8 | 1.59 | +0.09 | no |
| Pedro Bigas (L, D, ~102) | 2+ @3.0 | 2 de 4 | 2 de 4 | 2.23 | +0.73 | no |
| Juan Iglesias (V, D, ~87) | 2+ @1.57 | 3 de 7 | 4 de 8 | 2.0 | +0.5 | no |

**Faltas recibidas (ganadas)** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Buba Sangaré (L, D, ~85) | 1+ @1.5 | 4 de 6 | 4 de 6 | 0.67 | +0.17 | no |
| Youssouf Fofana (V, M, ~88) | 1+ @1.6 | 4 de 7 | 5 de 8 | 1.0 | +0.5 | no |
| Kike Salas (V, D, ~90) | 1+ @1.57 | 4 de 7 | 4 de 8 | 0.88 | +0.38 | no |

**Remates** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Gabriel Suazo (V, D, ~90) | 1+ @1.78 | 6 de 7 | 6 de 8 | 0.88 | +0.38 | SÍ |
| Félix Correia (V, M, ~74) | 2+ @1.72 | 5 de 7 | 6 de 8 | 2.0 | +0.5 | SÍ |
| Roy Revivo (L, D, ~87) | 1+ @1.67 | 5 de 7 | 6 de 8 | 1.25 | +0.75 | SÍ |
| Kike Salas (V, D, ~90) | 1+ @1.65 | 5 de 7 | 5 de 8 | 1.12 | +0.62 | SÍ |
| Youssouf Fofana (V, M, ~88) | 2+ @1.98 | 4 de 7 | 5 de 8 | 2.12 | +0.62 | no |
| Juan Iglesias (V, D, ~87) | 1+ @1.65 | 4 de 7 | 5 de 8 | 1.12 | +0.62 | no |
| Gonzalo Villar (L, M, ~74) | 1+ @1.57 | 4 de 7 | 5 de 8 | 0.66 | +0.16 | no |
| Víctor Chust (L, D, ~90) | 1+ @2.37 | 3 de 7 | 4 de 8 | 0.5 | +0.0 | no |

**Tiros al arco** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Rubén Vargas (V, M, ~68) | 1+ @1.65 | 5 de 7 | 5 de 8 | 1.37 | +0.87 | SÍ |
| Roy Revivo (L, D, ~87) | 1+ @3.05 | 4 de 7 | 4 de 8 | 0.5 | +0.0 | no |
| Youssouf Fofana (V, M, ~88) | 1+ @1.95 | 4 de 7 | 5 de 8 | 0.75 | +0.25 | no |
| Félix Correia (V, M, ~74) | 1+ @1.9 | 4 de 7 | 5 de 8 | 0.75 | +0.25 | no |

**Atajadas** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|

**Tarjeta (recibir una tarjeta, catálogo BB, sin cumple):** Iglesias @2,55 3 de 8; Morcillo @2,92 3 de 9; Castrin @3,10 3 de 8; Agoumé @2,35 2 de 8; Kochorashvili @1,88 solo 1 de 7 (precio bajo sin respaldo en el historial; además sus minutos son irregulares: 90-66-29-31-10-67-88). Con árbitro de ≈ 4,5 amarillas y ≈ 27 faltas esperadas el contexto de tarjetas es bueno, pero la tasa individual (≈ 35 %) no llega a cumplir.

**Anota o asiste (catálogo BB):** Correia @2,12 5 de 8 (X7 4 de 7, no cumple por poco; goles 3 + asistencias 2 en 8 partidos, ~74 min); Vargas @2,07 3 de 8 (min ~68); Fofana @2,62 4 de 8; Stassin @1,90 2 de 7; Valera @3,15 2 de 8. **Diangana @3,10: sin historial, no se recomienda.**

**Líneas bajo 1,50 que respaldan el guion pero no sirven al BB:** Iglesias entradas 3+ @1,39 7 de 8 (esperado 4,5); Salas entradas 2+ @1,38 7 de 8; Suazo entradas 3+ @1,45 5 de 8; Agoumé faltas 2+ @1,40 5 de 8.

### Las líneas que destaco (Elche – Sevilla)
1. **Agoumé (Sevilla, mediocentro, titular en el 4-2-3-1) entradas 3+ @1,72 (catálogo BB id 11001079850):** cumple, 5 de 7 y 6 de 8; esperado 3,38 con ~85 min, colchón +0,88. Serie de entradas 4-4-2-2-4-4-4-3; es el pivote de un equipo que recupera sin la pelota ante un Elche que tendrá 59 % de posesión. A favor: rol, posesión rival, 27,6 faltas esperadas (partido de duelos). En contra: la serie incluye dos partidos de 2; si Sevilla se adelanta pronto y Elche se vuelca, sube; si Elche juega directo, baja; depende de su once oficial. **Única pata de jugador que cumple 5 de 7 con cuota ≥ 1,50 en el catálogo BB.**
2. **Iglesias (lateral derecho Sevilla) entradas 4+ @1,95 (id 11001079870):** 4 de 7 (5 de 8), esperado 4,5, colchón +1,0; no cumple (el 3+ @1,39 sí: 7 de 8 pero cuota < 1,50). Alternativa si se quiere más cuota que la 3+; es una pata que hay que declarar como «no cumple».
3. **Suazo (lateral izq. Sevilla) entradas 4+ @2,07 (id 11001079896):** cumple 5 de 7 pero colchón −0,25 (esperado 3,25): serie 5-5-1-4-5-1-5-0, muy irregular. Pata de riesgo.
4. **Correia anota o asiste @2,12 (id 10987275011):** 5 de 8 en total, 4 de 7: casi cumple; es el extremo del lado donde Sevilla ataca. Más probable que la media por la cuota, pero depende de que juegue ≥ 70 min (promedio 74).
5. **Solo como sencillas (no BB):** Suazo remates 1+ @1,78 (6 de 7 cumple; defensa lateral con 6 de 8 partidos con remate), Revivo remates 1+ @1,67 (5 de 7), Correia remates 2+ @1,72 (5 de 7, 6 de 8), Vargas tiros al arco 1+ @1,65 (5 de 7; ~68 min, cambio temprano).

### Lectura tipo usuario (Elche – Sevilla)
Sevilla genera más (xG 1,95 vs 1,05; 6,8 tiros al arco) pero Elche tendrá la pelota y está obligado a ganar, así que el partido va a ser de duelos y faltas con árbitro de 4,5 amarillas; ningún portero cumple y el BB ni siquiera los ofrece, de modo que el usuario se quedaría con el pivote visitante que corta las salidas de Elche: **Agoumé entradas 3+**. Es una lectura de contexto con un respaldo moderado (una sola línea de jugador cumple); el resto del combo tendría que venir de equipo (faltas/tarjetas/goles) y no de más jugadores.

### Predicción comprobable para el `guion` (Elche – Sevilla)
- Agoumé 3 o más entradas totales (Betano/Opta) — a la cuota 1,72.
- Sevilla con más tiros al arco que Elche (esperado 6,8 vs 4,9 de sus medias).
- Ningún portero llega a 5 atajadas (Dituro/Vlachodimos promedian 2,8–3,0).

(Ver también `udinese-calcio-frosinone_jugadores.md`.)
