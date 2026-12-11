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


## 3. Udinese – Frosinone (Serie A, 14:45 Bogotá) — once probable Sofascore 11:42

Once Udinese (3-5-2): Okoye; Abankwah, Kabasele, Solet; Vojvoda, Lovrić, Karlström, Alaba, Kamara; Zaniolo, Ekkelenkamp. Frosinone (4-2-3-1): Palmisani; Oyono, Calvani, Monterisi, Bracaglia; Masini, Calò; Ghedjemis, Schmid, Zerbin; Bobček. Bajas Udinese: Zanoli, Gueye, Piotrowski, Davis, Bertola; duda Ebosse. Frosinone: Bîrligea, Kvernadze. Árbitro Andrea Calzavara (Sofascore 5,17 amarillas y 0,18 rojas por partido; ValueStats últimos 20: 3,75 amarillas, 4 penales).

### Portero (atajadas)
- **Palmisani (Frosinone) 3+ @1,47: 10 de 10 y 7 de 7** (series 7-3-4-3-3-5-3-4-5-7, promedio 4,4 en 90 min; esperado 4,4, colchón +1,9). 4+ @2,15: 6 de 10; 5+ @3,60: 4 de 10. **Cumple con holgura**, cuota 1,47 (< 1,50 por poco). Contexto: Udinese juega en casa y «necesita ganar» (bandera mía de la tabla); Frosinone concede 6,7 tiros al arco por partido y Udinese hace 3,7, así que la mezcla da ≈ 5 tiros al arco contra Palmisani. En contra: Udinese es un ataque muy flojo (xG 1,14, 14,4 remates) y si Frosinone se adelanta temprano Udinese puede quedarse con la pelota sin hacer daño. Es el mejor encaje con la lectura del usuario («portero del rival del que ataca»), pero **no entra al Bet Builder (catálogo con 0 selecciones de atajadas)**: solo sencilla.
- **Okoye (Udinese) 4+ @1,52:** 3 de 10 (series 3-3-3-2-4-2-5-8-2-1, promedio 3,3). No cumple; no se recomienda aunque Frosinone tira mucho (7,5 al arco de media).

### Líneas de jugador

**Entradas (tackles totales)** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Oumar Solet (L, D, ~90) | 2+ @1.53 | 4 de 6 | 4 de 6 | 1.67 | +0.17 | no |
| Gabriele Bracaglia (V, D, ~74) | 3+ @1.75 | 3 de 7 | 4 de 8 | 3.0 | +0.5 | no |

**Faltas cometidas** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Patrizio Masini (V, M, ~78) | 2+ @1.72 | 6 de 7 | 7 de 8 | 2.38 | +0.88 | SÍ |
| Ilario Monterisi (V, D, ~75) | 3+ @1.95 | 4 de 7 | 5 de 9 | 3.05 | +0.55 | no |

**Faltas recibidas (ganadas)** (catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Giacomo Calò (V, M, ~84) | 2+ @1.53 | 4 de 7 | 5 de 10 | 1.7 | +0.2 | no |

**Remates** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Oumar Solet (L, D, ~90) | 1+ @1.6 | 5 de 6 | 5 de 6 | 1.0 | +0.5 | SÍ |
| Farès Ghedjemis (V, M, ~85) | 4+ @2.12 | 5 de 7 | 5 de 10 | 3.7 | +0.2 | SÍ |
| Giacomo Calò (V, M, ~84) | 3+ @2.15 | 4 de 7 | 5 de 10 | 2.9 | +0.4 | no |
| Mërgim Vojvoda (L, M, ~80) | 1+ @1.53 | 4 de 7 | 5 de 10 | 0.94 | +0.44 | no |

**Tiros al arco** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Farès Ghedjemis (V, M, ~85) | 1+ @1.62 | 7 de 7 | 9 de 10 | 1.5 | +1.0 | SÍ |
| Giacomo Calò (V, M, ~84) | 1+ @1.87 | 4 de 7 | 6 de 10 | 1.1 | +0.6 | no |
| Sandi Lovrić (L, M, ~72) | 1+ @1.9 | 2 de 4 | 2 de 4 | 0.63 | +0.13 | no |

**Atajadas** (SOLO sencilla: no está en el catálogo BB)

| Jugador (lado, pos, min esp.) | Línea @cuota | X7 | X de n jugados (≤10) | Esperado | Colchón | Cumple ≥5/7 |
|---|---|---|---|---|---|---|
| Lorenzo Palmisani (V, G, ~90) | 4+ @2.15 | 3 de 7 | 6 de 10 | 4.4 | +0.9 | no |

**Tarjeta (catálogo BB):** Monterisi @2,07 4 de 9 (el único con tasa cercana al precio; faltas cometidas 5-1-4-5-3-2-0-3-2, central de un equipo que defiende fuera); Bracaglia @2,52 3 de 8; Zaniolo @2,30 2 de 8; Masini @2,90 2 de 8; Karlström @3,50 3 de 10. Árbitro: Sofascore 5,17 amarillas por partido pero ValueStats en sus últimos 20 solo 3,75; los datos del equipo esperan 3,0 tarjetas contra la línea 3,5: contexto en contra. Ninguna cumple.

**Anota o asiste (catálogo BB):** Zaniolo @2,18 3 de 8; Ghedjemis @2,35 4 de 10 (X7 4 de 7); Calò @2,42 5 de 10 (anotó en 5 de 10; X7 3 de 7); Schmid @2,22 3 de 10; Bobček @2,02 2 de 4 (solo 4 partidos, minutos 69-82-19-27); Zerbin @2,40 2 de 9 (rol de suplente). Ninguna llega a 5 de 7. **Calvani: sin historial.**

**Líneas bajo 1,50 con buen respaldo (no sirven al BB):** Ghedjemis remates 3+ @1,47 (8 de 10, esperado 3,7) y tiros al arco 1+ @1,62 (9 de 10; ver abajo, sencilla); Calò remates 2+ @1,40 (8 de 10); Masini faltas 1+ @1,14 (8 de 8).

### Las líneas que destaco (Udinese – Frosinone)
1. **Masini (Frosinone, mediocentro, titular) faltas cometidas 2+ @1,72 (catálogo BB id 10994515694):** **cumple, 6 de 7 (7 de 8)**, esperado 2,38 con ~78 min, colchón +0,88. Serie 3-2-2-4-2-2-1-3 (solo 1 partido con 1 falta). Es el pivote de un equipo que defiende fuera contra un Udinese que necesita ganar y que Frosinone, según el contexto, «cortará con faltas tácticas». En contra: sus minutos son ~78 (sale antes del 70 en 3 de 8'), Udinese comete pocas faltas (10,0) y recibe pocas, ritmo de faltas del partido esperado 22,8 contra una línea de 23,5 (sin margen). **Única pata de jugador del catálogo BB que cumple en este partido.**
2. **Monterisi (Frosinone, central) faltas cometidas 3+ @1,95 (id 10994515658):** 4 de 7 (5 de 9), esperado 3,05 con ~75 min, colchón +0,55; serie 5-1-4-5-3-2-0-3-2. No cumple por una; es un central con muchas faltas y tarjeta 4 de 9; su 2+ @1,31 sirve de tope más seguro pero la cuota queda corta.
3. **Solet (Udinese, central) entradas 2+ @1,53 (id 10994516011):** 4 de 6 partidos jugados (X7 = X10), esperado 1,67, colchón +0,17; no cumple y colchón mínimo.
4. **Calò faltas recibidas 2+ @1,53 (id 10994515840):** 5 de 10 (4 de 7); no cumple. Mediocentro que recibe en un partido con 22,8 faltas esperadas, pero 50 %.
5. **Solo sencillas (no BB):** **Palmisani atajadas 3+ @1,47 (10 de 10)**, **Ghedjemis tiros al arco 1+ @1,62 (9 de 10, X7 7 de 7; esperado 1,5, ~85 min, colchón +1,0)** y remates 3+ @1,47 (8 de 10; 4+ @2,12 5 de 10), Solet remates 1+ @1,60 (5 de 6, central de 3), Calò tiros al arco 1+ @1,87 (6 de 10). Ghedjemis es el extremo derecho de Frosinone con series de remates 5-2-4-3-5-5-6-3-1-3 y de tiros al arco 3-1-1-1-3-1-3-1-0-1: la regularidad más limpia del par de partidos, pero **solo se puede jugar fuera del BB**; si el usuario quiere remates en el BB, solo se ofrece «primer tiempo», para el que no hay historial por tiempo.

### Lectura tipo usuario (Udinese – Frosinone)
Frosinone tiene el mejor ataque (7,5 tiros al arco, xG 2,05) pero Udinese, 19º y con técnico nuevo, está obligado a ganar y jugará a empujar en casa: el usuario miraría al portero de Frosinone (**Palmisani atajadas 3+**, 10 de 10) y a Ghedjemis; el obstáculo es que Betano no deja las atajadas dentro del Bet Builder, así que en el BB la pata de jugador que sostiene la lectura es **Masini faltas 2+** (el pivote que corta a un Udinese que ataca), con Monterisi 3+ como alternativa de más cuota que no cumple.

### Predicción comprobable para el `guion` (Udinese – Frosinone)
- Palmisani 3 o más atajadas (Opta) — @1,47.
- Frosinone con más remates que Udinese (21,5 contra 14,4 de media).
- Masini 2 o más faltas cometidas — @1,72.
- Ghedjemis 1 o más tiros al arco — @1,62.

## 4. Resumen de lo que cumple (≥ 5 de 7 con cuota ≥ 1,50)

| Partido | Línea | Cuota | X7 / X10 | Esperado, colchón | ¿Entra al BB? |
|---|---|---|---|---|---|
| Elche – Sevilla | Agoumé entradas 3+ | 1,72 | 5/7 · 6/8 | 3,38 · +0,88 | Sí (catálogo) |
| Elche – Sevilla | Suazo entradas 4+ | 2,07 | 5/7 · 5/8 | 3,25 · −0,25 | Sí, pata de riesgo |
| Elche – Sevilla | Agoumé entradas 4+ | 2,72 | 5/7 · 5/8 | 3,38 · −0,12 | Sí, pata de riesgo |
| Elche – Sevilla | Suazo remates 1+ / Correia 2+ / Revivo 1+ / Salas 1+ / Vargas al arco 1+ | 1,65–1,78 | 5–6 de 7 | — | NO (sencilla) |
| Udinese – Frosinone | Masini faltas 2+ | 1,72 | 6/7 · 7/8 | 2,38 · +0,88 | Sí (catálogo) |
| Udinese – Frosinone | Palmisani atajadas 3+ | 1,47 | 7/7 · 10/10 | 4,4 · +1,9 | NO (sencilla; cuota < 1,50) |
| Udinese – Frosinone | Ghedjemis tiros al arco 1+ / remates 3+ ; Solet remates 1+ | 1,47–1,62 | 6–7 de 7 | — | NO (sencilla) |

Nada de lo anterior es probabilidad calibrada ni una recomendación de apostar: el usuario decide. Para un BB Boost (≥ 3 patas, cada una ≥ 1,50, total real ≥ 5,00) las patas de jugador que cumplen y están en el catálogo son solo **Agoumé entradas 3+** (Elche – Sevilla) y **Masini faltas 2+** (Udinese – Frosinone); el resto de las patas del combo tendrían que ser de equipo. El precio real (`mc-leg`) y el «X de 10 conjunto» los calcula `combinadas` con las patas elegidas (no se calcularon aquí porque no hay combo armado).

## 5. Límites
- Once PROBABLE (Sofascore 11:42): oficial ≈ 13:45; todas las líneas «sujeto a once oficial». Releer el once y el precio real antes de enviar.
- Historial Sofascore (00:06) filtrado con el once de las 00:05: Diangana y Calvani sin historial. Muchos jugadores tienen 6-9 partidos (no 10) porque no jugaron todos; se muestra «X de n jugados».
- «Entradas» = tackles totales de Sofascore vs «Tackles totales» de Betano/Opta: pueden diferir en ±1. Faltas cometidas/recibidas también Sofascore vs Opta.
- Las bajas/dudas vienen de Sofascore sin motivo; la bandera «necesita ganar» es lectura mía de la tabla.
- Sin historial por tiempo, pases ni fueras de juego por jugador: esas líneas del catálogo (1T, pases, offsides) no se analizan.
- Cuotas leídas a las 11:39 Bogotá; pueden moverse. El `contexto/<clave>.json` conserva «Sin alineación publicada» (anterior a los onces de las 11:42).
