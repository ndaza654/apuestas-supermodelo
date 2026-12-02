# Análisis a fondo por partido · miércoles 2-dic-2026

**Hecho:** 2-dic-2026 (madrugada y mañana, Bogotá). **Cuotas:** Betano, una sola lectura 1-dic ~21:55 (sin relectura). **Fuentes:** fichas de 10 partidos, Sofascore, Flashscore, ValueStats, modelo. **Detalle completo:** `jornadas/2026-12-02/agentes/<partido>_{lectura,corners,partido,goles-resultado,tarjetas,jugadores}.md` (6 archivos por partido, 222 en total).

**Cómo leerlo:** «X de 10 L/V» = veces que se dio en los últimos 10 de local y visitante; «cumple» = ≥ 7 en ambos. Colchón informativo; ninguna línea de Betano se excluyó por él. Onces probables (no oficiales). Los agentes revisaron las tablas contra el CSV de líneas; las cifras del texto se contrastaron por muestreo (5 líneas de 5 partidos: coinciden), no una por una. Los criterios de tipsters no tienen resultados verificados y la p del modelo de jugador está inflada (no se usó como argumento).

**Avisos que cambian la lectura:**
- **Palmeiras–Coritiba:** Palmeiras ganó la final de la Libertadores el 28-nov; el once probable copia el de la derrota 0-3 del 24-nov y el goleador de Betano trae solo suplentes → rotación probable (nota actualizada a `rotacion: true`). Betano solo ofrece goleador de jugador.
- **Brasileirão:** «última fecha» deducido de la tabla (37 PJ; Flashscore marca «Round 38»), no de una fuente oficial.
- **Athletico–São Paulo:** 5 de los 10 partidos de Athletico son de Copa Paraná y 4 no tienen estadísticas: ninguna línea de estadística de Athletico llega a «cumple».
- **Toluca–Cruz Azul:** no se leyó si es ida o vuelta; la hora de la ficha (21:00) difiere de la del encargo (20:00): confirmar en Betano.
- **Sin árbitro anunciado:** AEK–Asteras y los 3 de MLS; Kalamata–PAOK sin historial → no se recomiendan tarjetas ahí. **Sin alineaciones:** Copa de Grecia y MLS → jugadores no se recomiendan.
- **Previa de Flashscore en contra de los datos:** Newcastle–United «Menos 2,5» (esperado 3,35); Brentford «gana Brentford» @3,80. A favor: Real Sociedad–Madrid «Más 2,5» y Liverpool «gana a cero».

## 14:30 · Chelsea FC – Crystal Palace FC (Inglaterra Premier League) · puntos de selección 9

**Mejores líneas**

| # | Línea | Cuota | L / V (X de 10) | Colchón | p modelo | Contexto a favor / en contra | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Tarjetas total Más 3,5 | 1,47 | 9 / 7 ✓ (D 5/6) | +2,2 | 71 % (EV +4 %) | + derbi, los dos necesitan ganar · − Kirk poca Premier | — |
| 2 | Palace marca (Más 0,5) | 1,40 | 8 / 7 ✓ (D 5/6) | +0,9 | 68 % | + Chelsea encaja siempre, penal en sus 3 últimos · − Palace no marcó en 4 de 6 salidas | goles Más |
| 3 | Tiros al arco total Más 7,5 | 1,27 | 9 / 7 ✓ (D 4/6) | +2,2 | 71 % | + los dos necesitan ganar · − Chelsea sin 2 atacantes | ✔ tiros al arco Más |
| 4 | Palace tiros al arco Más 2,5 | 1,40 | 9 / 8 ✓ (D 6/6) | +1,9 | 68 % | + necesita ganar, Chelsea concede 5,0 | ✔ tiros al arco Más |
| 5 | Palace córners Más 2,5 | 1,35 | 7 / 7 ✓ (D 4/6) | +1,6 | 70 % | + necesita ganar · − si Chelsea domina, Palace defiende | — |
| 6 | Pedro Neto tiros al arco 1+ | 1,29 | 8 de 10 ✓ (titular en los dos onces) | +0,7 | (inflada) | + Palace concede 5,8 al arco | ✔ |
| **Sencillas (1,50–1,99)** |
| 7 | Goles Más 2,5 | 1,50 | 5 / 6 (D 3/6) no cumple | +0,75 | 64 % | + esperado 3,25, previa Más 3,5, los dos necesitan ganar | ✔ goles Más |
| 8 | Ambos marcan Sí | 1,55 | 5 / 6 (D 5/6) no cumple | — | 61 % | + directos 5 de 6, Chelsea encaja siempre | — |
| 9 | Saques de meta total Menos 16,5 | 1,55 | 9 / 9 ✓ (D 5/6) | +3,5 | 59 % | + datos 13,0 contra 15,6 del precio · − los dos rematarán | (foco es saques Más) |
| 10 | Dean Henderson atajadas 4+ | 1,60 | 6 de 7 (n 7) | +0,6 | — | + Chelsea domina, Palace concede 5,8 al arco | lectura usuario (atajadas 70 %) |
| 11 | Palace saques de meta Menos 9,5 | 1,72 | 10 / 8 ✓ (D 3/6) | +2,0 | 54 % | + Chelsea remata poco desviado (6,0 a favor) · − Chelsea necesita ganar | — |
| 12 | Tiros al arco total Más 8,5 | 1,47 | 6 / 7 (D 4/6) no cumple | +1,25 | 64 % | + guion de ataque | ✔ |
| **≥ 2,00** — ninguna con respaldo completo (Goles Más 3,5 @2,22 de la previa: 4 / 5 de 10). |

**A evitar**

- **Faltas (todas):** alerta del modelo (25,5 contra 23,3), línea pegada al esperado, derbi; «faltas Menos» va contra la lectura del usuario en partidos físicos.
- **Remates totales Más 27,5 @1,87:** los datos esperan 25,15 y los directos 25,3 (2 y 4 de 10).
- **Chelsea goles Más 2,5 @2,47:** 1 de 10 en Chelsea.
- **Chelsea gana @1,62 como sencilla:** 3 de 10 victorias de Chelsea, 3 derrotas seguidas; mejor 1X.
- **Chelsea remates Menos 17,5 @1,82 ✓:** cumple, pero es «Menos del dominador» con contexto en contra; si se usa, que sea la única pata de ese tipo.

**Guion**

Se **confirma** el de `notas/`: Chelsea domina, partido abierto. Predicciones comprobables: `goles_mas 2.5` ✔, `mas_remates local` ✔, `mas_corners local` ✔, `no_pierde local` ✔. Se añaden: `tarjetas_mas_que 3.5`, `ambos_marcan si`, `atajadas Dean Henderson 4+`, saques de meta totales ≤ 15.

_Detalle: `agentes/chelsea-fc-crystal-palace-fc_*.md`_

## 14:30 · Manchester City – Leeds United (Inglaterra Premier League) · puntos de selección 8

**Mejores líneas**

| # | Línea | Cuota | L / V (X de 10) | Colchón | p modelo | Contexto | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Leeds tarjetas Más 1,5 | 1,35 | 8 / 7 ✓ (D 2/6) | +0,8 | 76 % (EV +3 %) | + Kavanagh (visitantes 3,05 amarillas), Leeds 13,2 faltas · − directos 2 de 6 | — |
| 2 | Tiros al arco total Más 7,5 | 1,35 | 9 / 8 ✓ (D 5/6) | +1,75 | 71 % | + directos 10,7, City necesita ganar | ✔ |
| 3 | Córners total Menos 11,5 | 1,36 | 8 / 9 ✓ (D 6/6) | +2,5 | 70 % | + Leeds concede 3,4 · − City empuja si no gana | — |
| 4 | Remates total Más 23,5 | 1,31 | 7 / 7 ✓ (D 5/6) | +2,7 | 73 % | + directos 29,2 | — |
| 5 | Leeds marca (Más 0,5) | 1,45 | 10 / 7 ✓ (D 3/6) | +1,25 | 65 % | + City encaja en 9 de 10 · − City 6 de 6 en directos | goles Más |
| 6 | Fueras total Menos 5,5 | 1,40 | 7 / 8 ✓ (D 4/6) | +1,15 | 67 % | + City viene bajando (3,0 en los últimos 3) | (fueras Menos) |
| 7 | Trafford atajadas 3+ | 1,24 | 7 de 9 ✓ | +0,6 | — | + City llega | lectura usuario |
| **Sencillas (1,50–1,99)** |
| 8 | Leeds tiros al arco Más 2,5 | 1,50 | 9 / 8 ✓ (D 2/6) | +1,85 | 62 % | + Leeds 4,7 al arco por partido · − directos 2 de 6 | ✔ |
| 9 | Goles Más 2,5 | 1,65 | 8 / 5 (D 5/6) no cumple | +0,9 | 59 % | + esperado 3,4, directos 4,0 | ✔ goles Más |
| 10 | Calvert-Lewin tiros al arco 1+ | 1,57 | 8 de 10 ✓ | +0,8 | (inflada) | + titular en los dos onces, Leeds centra 20,7 | ✔ |
| 11 | Leeds saques de meta Menos 8,5 | 1,91 | 8 / 10 ✓ (D 3/6) | +2,55 | 49 % | + datos 5,95 contra 8,9 del precio · − City remata 15,7 | — |
| 12 | Haaland tiros al arco 2+ | 1,60 | 5 de 8 | −0,4 | (inflada) | + delantero del dominador | ✔ |
| **≥ 2,00** — ninguna con respaldo completo (X2 @2,25 cumple 7 y 7 pero directos 0 de 6). |

**A evitar**

- **Tarjetas total Menos 4,5 @1,60 ✓ y Menos 5,5 @1,30 ✓:** cumplen en los equipos, pero Kavanagh superó 4,5 en el 80 % de sus últimos 20 partidos.
- **City remates Menos 17,5 @1,62 ✓:** directos 1 de 6 y City necesita ganar («Menos del dominador»).
- **City córners Más 5,5 @1,62:** Leeds no concedió más de 5,5 en 10 de 10.
- **City gana @1,67 / X2 @2,25:** forma y directos se contradicen.
- **Saques de banda** (cada equipo dice lo contrario; 1T con alerta del modelo).

**Guion**

Se **corrige** el de `notas/`: City domina la pelota ✔, pero los datos dan reparto parejo de remates (13,65 contra 12,55); `mas_remates local` y `mas_tiros_arco local` se mantienen con duda. `goles_mas 1.5` ✔. **`tarjetas_menos_que 5.5` se cambia** por «Leeds 2+ tarjetas» y total ≥ 4 (árbitro). Se añaden córners totales ≤ 10 y Leeds marca.

_Detalle: `agentes/manchester-city-leeds-united_*.md`_

## 14:30 · Hull City – Nottingham Forest (Inglaterra Premier League) · puntos de selección 5

**Mejores líneas**

| # | Línea | Cuota | L / V (X de 10) | Colchón | p modelo | Contexto | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Forest remates Más 12,5 | 1,30 | 7 / 7 ✓ (D 1/2) | +3,05 | 71 % | + Hull 36 % de pelota, concede 14,4 · − directos 20,5 | — |
| 2 | Goles Más 1,5 | 1,32 | 7 / 7 ✓ (D 2/2) | +1,05 | 74 % | + los dos vienen de 3-2; Forest marca 3+ cuando gana | ✔ goles Más |
| 3 | Hull marca (Más 0,5) | 1,45 | 7 / 9 ✓ (D 2/2) | +0,85 | 66 % | + Forest concede en 9 de 10 · − Hull sin Gelhardt | goles Más |
| 4 | Hull remates Menos 12,5 | 1,42 | 8 / 8 ✓ (D 2/2) | +1,95 | 67 % | + Hull 10,7 y cede la pelota · − «Menos de un equipo» | — |
| 5 | Tarjetas total Más 2,5 | 1,29 | 8 / 7 ✓ | +1,9 | — | protección de la #7 | — |
| 6 | Hull saques de meta Más 7,5 | 1,42 | 6 / 7 (D 2/2) no cumple | +1,6 | 65 % | + Forest remata 16,7 | ✔ saques de meta Más |
| **Sencillas (1,50–1,99)** |
| 7 | Tarjetas total Más 3,5 | 1,65 | 8 / 7 ✓ (D 1/2) | +0,85 | 55 % | + Hull 36 amarillas, Forest 14,2 faltas, Pawson 4,5 pts en Premier | — |
| 8 | Tzolakis atajadas 3+ | 1,50 | 7 de 9 ✓ | +1,55 | — | + Hull concede 5,9 al arco | lectura usuario (atajadas 70 %) |
| 9 | Gibbs-White remates 2+ | 1,50 | 7 de 9 ✓ (titular en los dos onces) | +0,5 | (inflada) | + Forest remata mucho | — |
| 10 | Córners total Más 8,5 | 1,52 | 9 / 5 (D 2/2) no cumple | +1,8 | 62 % | + Hull concede 6,2 · − Hull a la baja (9,3) | — |
| 11 | Ambos marcan Sí | 1,78 | 6 / 5 (D 2/2) no cumple | — | 53 % | + previa (ambos marcan 2T), directos 2 de 2 | — |
| 12 | Delap faltas 2+ | 1,55 | 7 de 10 ✓ | +0,7 | (inflada) | + Forest equipo de faltas · − Forest con la pelota | — |
| **≥ 2,00** — Tzolakis atajadas 4+ @2,22 (6 de 9, esperado 4,05): sin «cumple». |

**A evitar**

- **Faltas de Forest Más 11,5 @1,72:** la previa y la ficha dicen «equipo de faltas», pero con la pelota contra un Hull que la cede, sus rivales cometen poco (3 de 10).
- **Forest gana @1,98:** 4 y 3 de 10; favorito leve.
- **Tiros al arco Más:** sin «cumple» y directos 6,0.
- **Saques de meta total:** los dos equipos dicen lo contrario (L 2 / V 9).
- **Tarjetas Menos 4,5/5,5:** contra el estilo de los dos.

**Guion**

Se **corrige** en parte el de `notas/`: el partido no es del todo parejo: **Forest domina la pelota y los remates** (Hull 36 % de posesión). `tarjetas_mas_que 3.5` ✔ y `goles_mas 1.5` ✔ se mantienen. **`mas_faltas visitante` se deja como dudosa** (el favorito con la pelota comete menos; esperado 11,7 contra 11,05: casi igual). Se añaden `mas_remates visitante` y Tzolakis 3+ atajadas.

_Detalle: `agentes/hull-city-nottingham-forest_*.md`_

## 19:00 · New England Revolution – Philadelphia Union (EE. UU. MLS) · puntos de selección 5

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | PHI tiros al arco Más 3.5 | 1,25 | 9/8 (4 de 6) ✓ | +3,15 | 77 % | + domina y necesita ganar | ★ tiros al arco Más |
| 2 | Tiros al arco total Más 7.5 | 1,30 | 8/8 (3 de 6) ✓ | +3,0 | 74 % | + los dos necesitan ganar | ★ |
| 3 | PHI remates Más 12.5 | 1,39 | 8/9 (5 de 6) ✓ | +5,15 | 68 % | + | |
| 4 | Remates total Más 23.5 | 1,42 | 9/8 (5 de 6) ✓ | +4,05 | 68 % | + directos 27,8 de media | |
| 5 | PHI córners Más 4.5 | 1,44 | 7/8 (3 de 6) ✓ | +1,85 | 59 % (mercado 65 %) | + centros 24,6 | |
| 6 | Goles Más 1.5 | 1,22 | 7/7 (4 de 6) ✓ | +1,3 | 80 % | = decisivo cierra el 1T | ★ goles Más |
| 7 | PHI marca (Más 0.5) | 1,21 | 8/7 (5 de 6) ✓ | +1,1 | 80 % | + | |
| 8 | Damiani remates 2+ | 1,31 | 7 de 9 ✓ | +1,07 | (inflada) | + titular ambas fuentes | |
| 9 | NE remates Menos 13.5 | 1,32 | 9/10 (6 de 6) ✓ | +3,6 | 72 % | − NE necesita ganar en casa | «Menos de equipo»: máx. 1 por combo |
| **Sencillas 1,50–1,99** |
| 10 | PHI tiros al arco Más 4.5 | 1,55 | 8/8 (3 de 6) ✓ | +2,15 | 60 % | + | ★ |
| 11 | PHI remates Más 13.5 | 1,62 | 8/9 (5 de 6) ✓ | +4,15 | 58 % | + (el precio espera ~14,5, la ficha 17,65) | |
| 12 | PHI tarjetas Menos 2.5 | 1,55 | 7/8 (4 de 6) ✓ | +0,66 | 63 % | **condicionada: árbitro sin leer** | ★ tarjetas Menos |
| **≥ 2,00:** ninguna con respaldo (PHI remates Más 14.5 @1,93 7/8 ✓ es lo más cercano). |

**A evitar**

- **«Más córners: New England» @2,95** — alerta del modelo (16 pts del mercado) y PHI concede 3,0 córners.
- **Goles Más 2.5 @1,67 / Ambos marcan Sí @1,53** — 6/6 y 4/6; directos 2 de 6; NE viene de 1,3 goles por partido.
- **NE tiros al arco Más 3.5 @1,53** (8/5) y NE córners Más 3.5 @1,53 (7/3): PHI concede poco.
- **Tarjetas Más** — esperado 3,56, tendencia a la baja, sin árbitro.

**Guion**

- **Confirmo** `domina: visitante`, `ritmo: abierto` y `goles_mas 1.5`, `mas_remates visitante`.
- **Corrijo** el resumen: NE no «recibe poco»; NE concede 6,8 al arco y 17,3 remates (es PHI quien concede poco).
- **Añado:** `{"tipo":"mas_corners","equipo":"visitante"}`, `{"tipo":"al_arco_mas","equipo":"visitante","linea":4.5}`, `{"tipo":"tarjetas_menos","linea":4.5}`.

_Detalle: `agentes/new-england-revolution-philadelphia-union_*.md`_

## 20:30 · St. Louis City SC – Los Angeles FC (EE. UU. MLS) · puntos de selección 4

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | LAFC tiros al arco Más 3.5 | 1,44 | 7/7 (6 de 6) ✓ | +2,1 | 65 % | + LAFC llega más | ★ tiros al arco Más |
| 2 | LAFC marca (Más 0.5) | 1,22 | 7/9 (6 de 6) ✓ | +1,25 | 80 % | + | |
| 3 | Goles Más 2.25 | 1,45 | 6/7 (5 de 6) — no cumple | +1,1 | 67 % | + LAFC sube, directos | ★ goles Más |
| 4 | Bouanga al arco 1+ | 1,20 | 7 de 9 ✓ | +0,99 | (inflada) | + titular en ambas | |
| 5 | Córners Menos 13.5 | 1,18 | 9/7 (5 de 6) ✓ | +3,1 | 82 % | = sin centros | |
| 6 | Goles local Menos 2.5 | 1,22 | 8/8 (5 de 6) ✓ | +0,9 | 81 % | = | |
| **Sencillas 1,50–1,99** |
| 7 | Tiros al arco total Más 8.5 | 1,65 | 7/7 (5 de 6) ✓ | +1,25 | 56 % | + los dos necesitan ganar | ★ |
| 8 | Goles Más 2.5 | 1,62 | 6/7 (5 de 6) — no cumple | +0,85 | 59 % | + | ★ |
| 9 | STL tarjetas Más 1.5 | 1,52 | 7/7 (4 de 5) ✓ | +0,88 | 64 % | + 15,6 faltas; **árbitro sin leer** | |
| 10 | STL remates Menos 14.5 | 1,52 | 8/9 (5 de 6) ✓ | +3,6 | 61 % | − STL necesita ganar en casa | «Menos de equipo» |
| 11 | Ambos marcan Sí | 1,50 | 5/9 (4 de 6) — no cumple | — | 63 % | + LAFC 9 de 10 | |
| **≥ 2,00:** ninguna con respaldo. |

**A evitar**

- **Resultado 1 / 2 / X y dobles** — parejo; ninguna cumple (1X 5/8, X2 7/6).
- **LAFC remates Más 13.5 @2,05 / 14.5 @2,55** — la ficha espera 16,75 pero LAFC solo 5 de 10 y el precio/modelo ven ~13.
- **Córners total Más 9.5+ y Menos 10.5–12.5** — pegados al esperado, 4–6 de 10.
- **Tarjetas total 4.5 (Más o Menos)** — pegado y sin árbitro.

**Guion**

- **Confirmo** `domina: visitante` (en llegada, no en pelota), `ritmo: abierto`, `goles_mas 1.5`, `mas_remates visitante`.
- **Añado:** `{"tipo":"al_arco_mas","linea":8.5}`, `{"tipo":"ambos_marcan","valor":"si"}`, `{"tipo":"tarjetas_equipo_mas","equipo":"local","linea":1.5}`.

_Detalle: `agentes/st-louis-city-sc-los-angeles-fc_*.md`_

## 22:00 · San Jose Earthquakes – Houston Dynamo FC (EE. UU. MLS) · puntos de selección 3

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco usuario |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Goles Más 1.5 | 1,26 | 10/7 (4 de 6) ✓ | +1,6 | 77 % | + SJ suben, HOU sin portero titular | ★ goles Más |
| 2 | HOU córners Más 3.5 | 1,44 | 9/8 (5 de 6) ✓ | +1,85 | 68 % | + si SJ se adelanta, HOU empuja | |
| 3 | HOU marca (Más 0.5) | 1,37 | 10/7 (4 de 6) ✓ | +1,0 | 71 % | + SJ recibió gol 10 de 10 | |
| 4 | SJ marca (Más 0.5) | 1,19 | 9/8 (5 de 6) ✓ | +1,1 | 82 % | + portero suplente en HOU | |
| 5 | 1X | 1,31 | 7/8 (5 de 6) ✓ | — | 73 % | + invicto en casa contra HOU | |
| 6 | Córners total Más 8.5 | 1,33 | 7/8 (4 de 6) ✓ | +1,8 | 71 % | = | |
| 7 | Córners total Menos 12.5 | 1,29 | 8/9 (4 de 6) ✓ | +2,2 | 74 % | = | |
| 8 | Goles Menos 4.5 | 1,17 | 9/8 (4 de 6) ✓ | +1,4 | 84 % | = | |
| 9 | Halter remates 1+ | 1,42 | 7 de 10 ✓ | +0,57 | (inflada) | = titular en ambas | |
| 10 | Tiros al arco total Más 7.5 | 1,42 | 8/5 (4 de 6) — no cumple | +1,75 | 67 % | + portero suplente | ★ tiros al arco Más |
| **Sencillas 1,50–1,99** |
| 11 | HOU córners Más 4.5 | 1,93 | 9/7 (5 de 6) ✓ | +0,85 | 52 % (mercado 48 %) | + | |
| 12 | Ambos marcan Sí | 1,62 | 9/6 (4 de 6) — no cumple | — | 58 % | + | |
| **≥ 2,00:** ninguna con respaldo. |

**A evitar**

- **Remates total Más 24.5–26.5** — directos 22,3 de media (1 de 6 y 0 de 6).
- **«2» Houston @3,65 / X2 @1,82** — SJ invicto en casa contra Houston; HOU ganó 2 de 10.
- **«Más córners: Houston» @2,90** — alerta del modelo.
- **Tarjetas** — sin árbitro y sin dirección.
- **Córners Menos 10.5–11.5** — 7/4, 7/6: no cumplen.

**Guion**

- **Corrijo** `ritmo: cerrado` → **medio/abierto** (SJ: ambos marcan 9 de 10; esperado 3,1) y `domina: local` → **ninguno claro** (SJ favorito por cuota; en datos parejo).
- **Mantengo** `goles_menos 4.5` (9/8 ✓). **Cambio** `mas_remates local` por algo con dato: `{"tipo":"corners_equipo_mas","equipo":"visitante","linea":3.5}`.
- **Añado:** `{"tipo":"goles_mas","linea":1.5}`, `{"tipo":"resultado","valor":"1X"}`.

_Detalle: `agentes/san-jose-earthquakes-houston-dynamo-fc_*.md`_

## 99:99 · Newcastle United – Manchester United (Inglaterra Premier League) · puntos de selección 9

**Mejores líneas**

Formato: L / V = Newcastle / United, X de 10. ★ = foco del usuario.

**Protección (< 1,50)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 1 ★ | Goles total Más 1,5 | 1,16 | 7 / 10 ✓ (D 4 de 6) | +1,9 | 85 % | a favor: United concede 2,8; en contra: previa «Menos 2,5» |
| 2 ★ | Tarjetas total Más 3,5 | 1,40 | 7 / 8 ✓ (D 2 de 6) | +1,9 | 73 % | a favor: árbitro 80 %, 13 de 13 en casa de Newcastle; en contra: directos |
| 3 | Newcastle Más 0,5 goles | 1,17 | 8 / 10 ✓ (D 5 de 6) | +1,4 | 83 % | United concede 2,8 |
| 4 ★ | United Más 3,5 tiros al arco | 1,40 | 9 / 7 ✓ (D 4 de 6) | +1,4 | 68 % | United 4,9 al arco; Newcastle concede 5,0 |
| 5 | Resultado 12 (sin empate) | 1,26 | 8 / 7 ✓ (D 6 de 6) | — | 77 % | los dos necesitan ganar |
| 6 | Córners total Menos 12,5 | 1,27 | 9 / 8 ✓ (D 4 de 6) | +3,3 | 75 % | ninguno concede más de 4,4 |
| 7 | Fueras total Más 2,5 | 1,42 | 8 / 8 ✓ (D 3 de 5) | +1,5 | 69 % | los dos «necesitan ganar» |
| 8 | Harvey Barnes tiros al arco 1+ | 1,32 | 8 de 10 ✓ | 0,95 | (no se usa) | United concede 6,1 |
| 9 | Bruno Fernandes remates 2+ | 1,23 | 8 de 9 ✓ | 3,2 | (no se usa) | |
| 10 | Saques de meta total Menos 19,5 | 1,31 | 8 / 8 ✓ (D 5 de 6) | +4,1 | 72 % | modelo espera 17,2 |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 11 | Córners total Menos 10,5 | 1,75 | 7 / 8 ✓ (D 4 de 6) | +1,3 | 53 % | modelo 10,5: moneda |
| 12 | Córners United Menos 5,5 | 1,50 | 8 / 8 ✓ (D 5 de 6) | +0,9 | 64 % | |
| 13 | Tarjetas total Más 4,5 | 1,80 | 7 / 4 | +0,9 | 57 % | árbitro 40 % en 4,5 |
| 14 | Goles total Más 2,5 | 1,50 | 5 / 7 | +0,9 | 65 % | no cumple en Newcastle |
| 15 | Newcastle Menos 16,5 remates | 1,55 | 7 / 8 ✓ | +3,0 | 60 % | |

**≥ 2,00:** Lammens atajadas 4+ @2,15 (3 de 10) y Bruno Fernandes remates 4+ @2,85 (4 de 9): sin respaldo.

**A evitar**

- **Tarjetas Menos** (cualquiera): árbitro y contexto en contra; y **Más 5,5 @2,47** (árbitro 20 %).
- **Faltas Menos / Más:** ninguna línea cumple; directos 20,8.
- **Goles Menos 2,5 de la previa @2,62:** serie en contra (Menos 2,5: 5 y 3 de 10).
- **Córners Más 9,5+:** 4 y 3 de 10.
- **Hándicap/1 de Newcastle @2,35:** 3 de 10 en su serie; modelo 41 %.
- **Saques de banda 1T** (alerta del modelo).

**Guion**

Confirmo `notas/` (Newcastle favorito leve, ritmo abierto, tarjetas Más 3,5, gana el local). Cambios:
- `{"tipo":"tarjetas_mas_que","linea":3.5}` — se mantiene.
- `{"tipo":"goles_mas","linea":1.5}` — se mantiene; añado `{"tipo":"goles_mas","linea":2.5}`.
- `{"tipo":"mas_remates","equipo":"local"}` — **en duda**: United remata más en la ficha (14,7 contra 13,6).
- `{"tipo":"gana","equipo":"local"}` — débil (modelo 41 %); más sólido `{"tipo":"no_empate"}`.
- Añado `{"tipo":"corners_menos","linea":11.5}` y `{"tipo":"al_arco_mas","equipo":"visitante","linea":3.5}`.

_Detalle: `agentes/newcastle-united-manchester-united_*.md`_

## 99:99 · Olympiacos Piraeus – Panathinaikos (Grecia Copa) · puntos de selección 7

**Mejores líneas**

Foco del historial del usuario marcado con ★ (tiros al arco Más, goles Más, tarjetas Menos, faltas Menos, saques de meta Más). p = p del modelo (anclada al precio).

| # | Línea | Cuota | L / V (X de 10) | D | Colchón | p | Contexto | Tipo |
|---|---|---|---|---|---|---|---|---|
| 1 | Goles total Menos 3,5 | 1,24 | 6 / 6 | 6 de 6 | +0,1 | 80 % | a favor: clásico decisivo, directos 1–2 goles; en contra: no cumple 7 de 10 | protección |
| 2 | ★ Tarjetas total Menos 8,5 | 1,22 | 10 / 8 de 9 ✓ | 5 de 6 | +4,1 | 80 % | a favor: árbitro 4,7 pts; en contra: clásico (oct-2026: 14 pts) | protección |
| 3 | Remates total Más 20,5 | 1,26 | 9 / 10 ✓ | 4 de 6 | +6,8 | 76 % | a favor: dos equipos que rematan 18 por partido; en contra: directos con media 20,8 | protección |
| 4 | ★ Saques de meta total Más 11,5 | 1,22 | 9 / 8 ✓ | 5 de 6 | +2,8 | 76 % | a favor: muchos remates (los desviados son saques de meta) | protección |
| 5 | Fueras total Más 2,5 | 1,32 | 8 / 8 ✓ | 5 de 5 | +1,3 | 72 % | nada en contra leído | protección |
| 6 | Córners Panathinaikos Más 2,5 | 1,29 | 7 / 9 ✓ | 4 de 6 | +2,2 | 77 % | a favor: Pana 5,9 córners a favor; en contra: Oly concede 3,5 | protección |
| 7 | Resultado «12» (no hay empate) | 1,42 | 8 / 10 ✓ | 5 de 6 | — | 70 % (mdo 66 %) | a favor: casi nunca empatan; en contra: el precio teme el empate (X 2,80) | protección |
| 8 | Goles total Menos 2,5 | 1,62 | 6 / 3 | 6 de 6 | −0,9 | 60 % | a favor: directos 6 de 6, partido decisivo; en contra: regularidad de 10 no cumple | sencilla 1,50–1,99 |
| 9 | Córners total Menos 10,5 | 1,52 | 7 / 7 ✓ | 5 de 6 | +1,1 | 62 % | a favor: directos 7,0, tendencia bajando; en contra: dos equipos de centros | sencilla 1,50–1,99 |
| 10 | ★ Tiros al arco total Más 6,5 | 1,38 | 8 / 8 ✓ | 3 de 6 | +2,2 | 69 % | a favor: 5,3 y 6,7 al arco a favor; en contra: directos 3 de 6 | protección |
| 11 | Ambos marcan No | 1,91 | 6 / 4 | 5 de 6 | — | 51 % | a favor: directos; en contra: no cumple, Pana marcó en 10 de 10 | sencilla 1,50–1,99 |

≥ 2,00: ninguna con respaldo (Tarjetas Menos 5,5 @2,15 cumple 7/7 de 9 pero va contra el clásico).

**A evitar**

- **Faltas (las 6 líneas):** alerta del modelo (se aleja hasta 18 pts del mercado por el ajuste de derbi); Menos va contra el clásico, Más no cumple (4 y 3 de 10).
- **Goles total Más 1,5 @1,44** pese a cumplir (8 y 9 de 10): directos 2 de 6 y el precio solo espera 2,3; la regularidad sale de goleadas contra débiles de la liga.
- **Córners del local Más 4,5/5,5:** alerta del modelo (reparte córners 50/50).
- **Tarjetas Más 6,5 @2,12 / Menos 5,5 @2,15:** extremos de un mercado donde datos y contexto chocan.
- Jugadores: sin once.

**Guion**

**Confirmo** el guion de la nota («clásico, tarjetas, pocos goles; parejo, cerrado»), con un matiz: la línea de tarjetas de Betano (6,5) no es baja para un clásico, pero la serie de 10 y el árbitro (4,7 pts) dicen que puede quedar por debajo; por eso la predicción de tarjetas se mantiene en «más de 3,5» y no más alta.
Predicciones comprobables: `tarjetas_mas_que 3.5` · `goles_menos 3.5` · `corners_menos 10.5` · `mas_corners local` · `mas_remates local` · `ambos_marcan no`.

_Detalle: `agentes/olympiacos-piraeus-panathinaikos_*.md`_

## 99:99 · Eintracht Frankfurt – Borussia Dortmund (Alemania DFB-Pokal) · puntos de selección 7

**Mejores líneas**

| # | Línea | Cuota | X de 10 L / V (directos) | Colchón | p modelo | A favor | En contra |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** | | | | | | | |
| 1 | Remates total Más 24,5 | 1,30 | 9 / 7 (5 de 6) ✓ | +6,2 | 74 % | Los dos conceden 16 | Directos 26,0 de media |
| 2 | Tarjetas total Más 2,5 | 1,29 | 8 / 8 de 9 (3 de 6) ✓ | +1,7 | 77 % | Zwayer, copa | Directos solo 3,0 |
| 3 | Goles total Menos 4,5 ★ | 1,37 | 9 / 9 (4 de 6) ✓ | +1,6 | 70 % | Datos 2,9 | Modelo 3,6 |
| 4 | Frankfurt Más 0,5 goles ★ | 1,22 | 8 / 7 (4 de 6) ✓ | +0,8 | — | Frankfurt marca en casa | Dortmund concede 1,6 |
| 5 | Dortmund tiros al arco Menos 6,5 | 1,44 | 8 / 9 (5 de 6) ✓ | +1,4 | 67 % | Dortmund 5,1 | Modelo 5,6 |
| 6 | Frankfurt tiros al arco Más 3,5 ★ | 1,50 | 7 / 7 (4 de 6) ✓ | +1,5 | 63 % | Local, 5,8 al arco por partido | Dortmund concede 4,2 |
| 7 | Remates total Más 25,5 | 1,42 | 9 / 7 (4 de 6) ✓ | +5,2 | 67 % | igual que la 1 | igual |
| 8 | Burkardt al arco 1+ / Ebnoutalib al arco 1+ | 1,42 / 1,45 | 7 / 8 de 10 | +0,9 / +0,8 | (inflada) | Delanteros titulares | Once probable |
| 9 | Nmecha remates 2+ | 1,44 | 9 de 10 | +1,0 | (inflada) | Mediocampista de llegada | — |
| **Sencillas (1,50–1,99)** | | | | | | | |
| 10 | Frankfurt Más 3,5 córners | 1,50 | 7 / 8 (2 de 6) ✓ | +1,6 | 63 % | Local, 5,4 córners | Directos 2 de 6 |
| 11 | Frankfurt tarjetas Más 1,5 | 1,50 | 9 / 7 de 9 (2 de 6) ✓ | +0,9 | 65 % | Local amonesta | Directos |
| 12 | Goles total Más 2,5 ★ | 1,40 | 7 / 6 (2 de 6) | +0,4 | 70 % | Copa, 2T abierto | No cumple |
| **≥ 2,00** | Frankfurt Más 4,5 córners @2,05 ✓ (7/7; directos 2 de 6; p 45 %) | | | | | | |

**A evitar**

- Córners total (cualquiera): 4–6 de 10, sin regularidad.
- Goles Más 3,5 @1,98 y ambos marcan Sí @1,37 (Frankfurt 6, Dortmund 7 de 10; directos 3 de 6).
- «2» (Dortmund gana) @2,00: sin ventaja frente al modelo (49 %).
- 1T goles/córners Más con «partido decisivo = 1T cerrado».
- Chaibi, Gadou, Bellingham, Ryerson (titularidad en duda).

**Guion**

La nota: parejo, ritmo abierto, `goles_mas 1,5`, `tarjetas_mas_que 3,5`.
- **Confirmo** `goles_mas 1,5` y `tarjetas_mas_que 3,5` (con Zwayer).
- **Añado:** `remates_mas 24,5`, `al_arco_equipo_mas local 3,5`, `goles_menos 4,5`, `marca_equipo local`.
- Ritmo: «abierto» en total, 1T cerrado, 2T abierto.

_Detalle: `agentes/eintracht-frankfurt-borussia-dortmund_*.md`_

## 99:99 · AFC Bournemouth – Brighton & Hove Albion (Inglaterra Premier League) · puntos de selección 7

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Brighton tarjetas Más 1,5 | 1,35 | 10 / 9 (6 de 6) ✓ | +1,7 | 69 % | + árbitro (2,10 al visitante), decisivo | — |
| Tarjetas Más 3,5 | 1,44 | 10 / 7 (5 de 6) ✓ | +2,1 | 65 % | + decisivo; − árbitro supera 3,5 en 45 % | — |
| Tarjetas Menos 5,5 | 1,47 | 4 / 6 (3 de 6) no | −0,1 | 68 % | + árbitro (15 % sobre 5,5) | ★ tarjetas Menos |
| Tiros al arco total Más 6,5 | 1,22 | 7 / 8 (6 de 6) ✓ | +2,2 | 78 % | + Brighton al alza (11,7); + bajas de Brighton | ★ tiros al arco Más |
| Córners Menos 11,5 | 1,30 | 9 / 9 (5 de 6) ✓ | +2,4 | 73 % | + los dos conceden poco | — |
| Goles Menos 3,5 | 1,47 | 9 / 7 (5 de 6) ✓ | +1,0 | 68 % | + previa, + defensas | — |
| Bournemouth saques de meta Más 6,5 | 1,47 | 8 / 9 (4 de 6) ✓ | +3,0 | 63 % | + Brighton remata desviado; − modelo 7,8 | ★ saques de meta Más |
| Brighton remates Más 9,5 | 1,17 | 7 / 9 (4 de 6) ✓ | +5,8 | 82 % | + posesión 62 %; − modelo 13,2 | — |
| Brighton fueras Más 0,5 | 1,24 | 8 / 10 (4 de 6) ✓ | +1,4 | 78 % | = | — |
| Evanilson tiros al arco 1+ | 1,42 | 7 de 8 ✓ (titular en ambas fuentes) | +0,6 | (inflada) | + defensa de Brighton sin Dunk/Boscagli | ★ |

**Sencillas 1,50–1,99**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Córners Menos 10,5 | 1,52 | 8 / 9 (5 de 6) ✓ | +1,4 | 63 % | + los dos conceden 3,6 y 3,8 |
| Bournemouth saques de meta Más 7,5 | 1,83 | 7 / 9 (3 de 6) ✓ | +2,0 | 50 % | + mecanismo de remates desviados; − modelo 7,8 |
| Tavernier tiros al arco 1+ | 1,57 | 7 de 10 ✓ | +0,7 | (inflada) | + titular en ambas fuentes |
| «12» (no hay empate) | 1,30 | 10 / 8 (5 de 6) ✓ | — | 74 % | + Bournemouth no empata (0 de 10) — protección |

Ninguna ≥ 2,00 reúne regularidad y contexto.

**A evitar**

- **Ambos marcan Sí @1,57 / No @2,32**: forma y directos se contradicen.
- **Brighton faltas Más 12,5 @1,93**: cumple 7 y 7 pero **directos 0 de 6** y el árbitro pita ≈ 21 faltas.
- **Saques de banda 1.er tiempo 19,5**: alerta del modelo.
- **Goles 1.er tiempo Menos 1,5 @1,52**: Brighton marca antes del 20′ en 5 de 6 y Bournemouth marca en 12 de 13 tiempos.
- **Petrović atajadas 2+ @1,28** (2 de 6).
- **Gana Bournemouth @2,20** como sencilla: va con la previa y la racha, pero Brighton ganó 5 de 10 y los directos dan 3 a Brighton.

**Guion**

Se **corrige en parte** el de `notas/afc-bournemouth-brighton-hove-albion.json`: «domina local» vale para el resultado, pero la pelota y los remates son de Brighton (la propia nota predice «más remates: visitante»). Se mantienen goles Menos 3,5 y «no pierde local», y se añaden:
`{"tipo":"corners_menos","linea":10.5}`, `{"tipo":"tarjetas_equipo_mas","equipo":"visitante","linea":1.5}`, `{"tipo":"tarjetas_menos_que","linea":5.5}`, `{"tipo":"saques_meta_equipo_mas","equipo":"local","linea":6.5}`, `{"tipo":"al_arco_entre","min":7,"max":10}`.

Detalle por mercado: `agentes/afc-bournemouth-brighton-hove-albion_corners.md`, `_partido.md`, `_goles-resultado.md`, `_tarjetas.md`, `_jugadores.md`.

_Detalle: `agentes/afc-bournemouth-brighton-hove-albion_*.md`_

## 99:99 · Gremio RS – Mirassol SP (Brasil Brasileirao - Serie A) · puntos de selección 7

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Tarjetas Menos 7,5 | 1,44 | 9/8 de 9 (6/6) ✓ | +2,5 | 66 % | árbitro 5,5+ en 30 %; en contra: rojas de Grêmio, descenso | tarjetas Menos ★ |
| Goles Menos 3,5 | 1,39 | 7/10 (4/6) ✓ | +1,4 | 70 % | partido decisivo, Mirassol fuera 3 goles en 5 | — |
| Grêmio marca (Más 0,5) | 1,18 | 9/6 (5/6) | +0,5 | 83 % | Mirassol fuera recibió en 5 de 5 | goles Más ★ |
| Remates total Más 25,5 | 1,23 | 8/7 (3/6) ✓ | +3,7 | 79 % | Grêmio casa 5 de 5, Mirassol fuera 4 de 5 | — |
| Grêmio remates Más 13,5 | 1,22 | 4/6 (3/6) | +1,7 | 78 % | obligado a atacar; Mirassol fuera concede 18–35 | — |
| Grêmio córners Más 4,5 | 1,24 | 5/4 (3/6); casa 4 de 5 | +0,7 | alerta | necesita ganar; Mirassol fuera concede 6,6 | — |
| Amuzu tiros al arco 1+ | 1,32 | 7 de 10 ✓ | +0,3 | (inflada) | extremo titular del que ataca | tiros al arco ★ |
| Mirassol goles Menos 1,5 | 1,33 | 7/6 (3/6) | +0,3 | 72 % | fuera marcó 0, 2, 0, 0, 1 | — |
| 1X | 1,24 | 7/6 (2/6) | — | 78 % | Grêmio casa 4 de 5 sin perder | — |

**Sencillas (1,50–1,99)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Tarjetas Menos 6,5 | 1,75 | 7/7 de 9 (4/6) ✓ | +1,5 | 53 % | igual que arriba, más justa ★ |
| Goles Menos 2,5 | 1,98 | 7/8 (3/6) ✓ | +0,3 | 47 % | datos 2,15 contra precio 2,76 |
| Mirassol tarjetas Menos 3,5 | 1,75 | 9/7 (5/6) ✓ | +1,1 | 53 % | en contra: con Abatti el visitante ve 2,75 |

★ = foco del historial del usuario.

**A evitar**

- **Mirassol córners Más 2,5 @1,23 y Mirassol remates Más 9,5 @1,17:** «cumplen» en los 10, pero fuera de casa Mirassol hizo 3+ córners solo en 2 de 5 y 10+ remates en 2 de 5; si juega al empate, caen.
- **Grêmio remates/tiros al arco Menos (17,5–19,5 / 5,5–6,5):** cumplen por el promedio bajo de Grêmio, pero el guion (obligado a ganar) va en contra.
- **Córners del local 5,5/6,5 y visitante 4,5/5,5:** alerta del modelo; sin respaldo extra.
- **Ambos marcan Sí 1,75 y Más 2,5 goles 1,83:** 3/2 de 10 en Más 2,5; Mirassol fuera casi no marca.
- **«12» @1,26:** cumple, pero si a Mirassol le sirve el empate es justo el resultado que buscará.

**Guion**

- La nota dice «parejo, cerrado». **Corrijo «domina»: local** (Grêmio tendrá la iniciativa por obligación; Mirassol se encierra), ritmo cerrado se mantiene.
- Predicciones comprobables: `goles_menos 3.5` (confirmo); `tarjetas_mas_que 3.5` (confirmo; añado `tarjetas_menos 7.5`); `mas_corners local`; `mas_remates local`; `equipo_marca local`; `jugador_al_arco Amuzu 1+`.

_Detalle: `agentes/gremio-rs-mirassol-sp_*.md`_

## 99:99 · Kalamata – PAOK (Grecia Copa) · puntos de selección 6

**Mejores líneas**

Foco del historial del usuario marcado con ★ (tiros al arco Más, goles Más, tarjetas Menos, faltas Menos, saques de meta Más). p = p del modelo (anclada al precio).

| # | Línea | Cuota | L / V | D | Colchón | p | Contexto | Tipo |
|---|---|---|---|---|---|---|---|---|
| 1 | ★ Goles total Más 1,5 | 1,27 | 8 / 9 ✓ | 3 de 3 | +1,65 | 77 % | a favor: PAOK recibe en 8 de 10 y marca en 10 de 10 | protección |
| 2 | PAOK marca (Más 0,5) | 1,14 | 9 / 10 | 3 de 3 | +1,3 | 87 % | a favor: necesita ganar, domina | protección |
| 3 | Córners total Más 7,5 | 1,20 | 9 / 9 ✓ | 2 de 3 | +1,8 | 80 % | a favor: totales estables 8–14 | protección |
| 4 | Córners total Más 8,5 | 1,37 | 7 / 7 ✓ | 1 de 3 | +0,8 | 69 % | a favor: PAOK centra y Kalamata concede 5,8 | protección |
| 5 | Córners total Menos 11,5 | 1,44 | 10 / 8 ✓ | 3 de 3 | +2,2 | 67 % | a favor: Kalamata nunca pasó de 11 | protección |
| 6 | ★ Tiros al arco total Más 6,5 | 1,28 | 7 / 8 ✓ | 1 de 1 | +2,3 | 75 % | a favor: los dos tiran 4–5 al arco | protección |
| 7 | Kalamata tiros al arco Más 2,5 | 1,44 | 7 / 9 ✓ | 1 de 1 | +1,75 | 65 % | a favor: PAOK concede 4,4 al arco; en contra: PAOK domina | protección |
| 8 | PAOK o empate (X2) | 1,15 | 7 / 7 ✓ | 2 de 3 | — | 85 % | en contra: el 3-1 de octubre | protección |
| 9 | Kalamata marca (Más 0,5) | 1,65 | 7 / 8 ✓ | 1 de 3 | +0,85 | 57 % | a favor: marcó en 7 de 10; en contra: PAOK favorito | sencilla 1,50–1,99 |
| 10 | Faltas total Más 28,5 | 1,95 | 8 / 8 ✓ | 0 de 1 | +1,7 | 48 % | en contra: árbitro sin leer; directo con 20 faltas | sencilla 1,50–1,99 |
| 11 | PAOK faltas Más 14,5 | 1,75 | 8 / 8 ✓ | 0 de 1 | +1,65 | 54 % | igual que la anterior | sencilla 1,50–1,99 |

Tarjetas: fuera por regla (árbitro sin historial), aunque Más 3,5 @1,40 y Menos 6,5 @1,28 ★ cumplen.

**A evitar**

- **Córners de equipo (PAOK Más 4,5/5,5/6,5 y Kalamata Más 4,5/5,5):** alerta del modelo (reparte 50/50) y PAOK Más 4,5 no cumple por su lado (5 de 10).
- **PAOK gana con hándicap / resultado exacto:** perdió 1-3 con este rival hace 7 semanas y ganó 6 de 10.
- **Tarjetas (todas):** sin historial del árbitro.
- Jugadores: sin once.

**Guion**

**Corrijo** el guion de la nota: (1) Kalamata no es «de categoría inferior»; (2) «gana visitante» → **«no pierde visitante»** (PAOK perdió 1-3 con Kalamata el 12-oct; Kalamata empató 4 de 10); (3) mantengo **PAOK con más remates y más córners**; (4) el ritmo no es «cerrado»: goles Más 1,5 en 8–9 de 10.
Predicciones: `no_pierde visitante` · `mas_remates visitante` · `mas_corners visitante` · `goles_mas 1.5` · `corners_mas 8.5` · `al_arco_mas 6.5`.

_Detalle: `agentes/kalamata-paok_*.md`_

## 99:99 · Como 1907 – US Cremonese (Italia Coppa Italia) · puntos de selección 6

**Mejores líneas**

| # | Tipo | Mercado / línea | Cuota | X de 10 L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|---|---|
| 1 | protección | Tiros al arco Como Más 4,5 | 1,27 | 7 / 6 (3 de 6) | +1,1 | 75 % | + favorito contra Serie B; Betano espera 6,4 | ★ tiros al arco Más |
| 2 | protección | Remates Cremonese Más 5,5 | 1,20 | 10 / 9 (6 de 6) ✓ | +5,7 | 79 % | = nivel en contra, línea baja | |
| 3 | protección | **Doble oportunidad 12 (Como o Cremonese gana a 90 min)** | 1,11 | 10 / 8 (5 de 6) ✓ | — | 89 % | + los dos necesitan ganar; a 90 min | |
| 4 | protección | Goles total Menos 4,5 | 1,33 | 8 / 9 (5 de 6) ✓ | +1,9 | 73 % | = mercado espera 3,5 | |
| 5 | protección | Tarjetas total Más 2,5 | 1,45 | 6 de 9 / 7 (6 de 6) | +1,8 | 64 % | + árbitro: 0–2 tarjetas solo en 25 % | |
| 6 | sencilla | **Faltas total Menos 24,5** | 1,78 | 9 / 8 (1 de 6) ✓ | +4,1 | 53 % | + Como comete poco; − eliminatoria y directos | ★ faltas Menos |
| 7 | sencilla | **Remates Como Menos 20,5** | 1,52 | 10 / 10 (6 de 6) ✓ | +5,4 | 62 % | − mercado y guion empujan arriba | |
| 8 | sencilla | **Fueras de juego total Más 3,5** | 1,70 | 8 / 8 (6 de 6) ✓ | +1,2 | 55 % | + los dos atacan | |
| 9 | sencilla | Ambos marcan No | 1,80 | 6 / 7 (1 de 6) | — | 51 % | + Cremonese marca poco, Como cero en 5 de 10; − directos | |
| 10 | sencilla | Córners Cremonese Más 1,5 | 1,62 | 8 / 7 (6 de 6) ✓ | +2,5 | ⚠ alerta | − Serie B frente a Como; mercado ≈ 2,3 | |
| 11 | jugador | Fulignati atajadas 3+ | 1,38 | 6 de 9 | +1,0 | (inflada) | + guion; − portero incierto | |
| 12 | jugador | Nasti remates 1+ | 1,22 | 9 de 10 ✓ | +2,7 | (inflada) | + titular en los dos onces | |

No hay líneas ≥ 2,00 con respaldo: la más cercana, remates de Como Menos 18,5 @2,05 (8 / 7, colchón +3,4), va contra el mercado y el guion.

**A evitar**

- **Goles Más 2,5 @1,44** y **Como Más 2,5 goles @1,80**: 5/3 y 5/1 de 10; Cremonese solo recibió 2+ goles una vez en 10 (en Serie B).
- **Córners de Como Más 4,5 / 5,5** (6/5 y 4/2 de 10) y todas las de córners por equipo con la p del modelo: alerta del modelo (15–47 pts del mercado).
- **Tarjetas Menos 4,5 @1,36**: Cremonese 4 de 10 y el árbitro pasa de 4,5 en 45 %.
- **Resultado «2» o «X2»**: Como ganó 9 de 10; los directos a favor de Cremonese son de Serie B.
- Líneas de jugador de Como (Diao, Liberali, Addai): sin historial o sin once firme.

**Guion**

- Se mantiene: **domina el local**; `mas_remates` local, `mas_corners` local, `no_pierde` local.
- Corrección del ritmo: la nota dice «cerrado» y el modelo «abierto»: lo leo **cerrado en el 1T, Como con la pelota y pocas faltas**; goles moderados (2–3).
- Predicciones comprobables añadidas: `{"tipo":"faltas_menos","linea":24.5}`, `{"tipo":"remates_equipo_menos","equipo":"local","linea":20.5}`, `{"tipo":"fueras_mas","linea":3.5}`, `{"tipo":"ambos_marcan","valor":"no"}`, `{"tipo":"tarjetas_mas","linea":2.5}`.

_Detalle: `agentes/como-1907-us-cremonese_*.md`_

## 99:99 · Brentford FC – Arsenal FC (Inglaterra Premier League) · puntos de selección 6

**Mejores líneas**

L / V = Brentford / Arsenal, X de 10. ★ = foco del usuario.

**Protección (< 1,50)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 1 ★ | Goles total Más 1,5 | 1,27 | 10 / 7 ✓ (D 5 de 6) | +1,3 | 76 % | a favor: Arsenal vienen subiendo; en contra: partido decisivo, 1T cerrado |
| 2 ★ | Tiros al arco total Más 6,5 | 1,29 | 8 / 8 ✓ (D 4 de 6) | +1,8 | 74 % | a favor: Arsenal 4,8 al arco |
| 3 | Remates total Más 23,5 | 1,35 | 8 / 9 ✓ (D 2 de 6) | +5,3 | 70 % | directos 21,0 en contra |
| 4 | Resultado X2 | 1,29 | 5 / 10 (D 6 de 6) | — | 76 % | Arsenal no pierde hace 10 |
| 5 | Córners Arsenal Más 3,5 | 1,22 | 7 / 8 ✓ (D 5 de 6) | +2,0 | 77 % | domina la pelota |
| 7 | Arsenal Menos 2,5 goles | 1,25 | 9 / 10 ✓ (D 5 de 6) | +1,2 | 78 % | |
| 8 ★ | Saques de meta total Más 13,5 | 1,33 | 9 / 7 ✓ (D 4 de 6) | +2,7 | 69 % | |
| 9 ★ | Tarjetas Menos 5,5 | 1,29 | 6 de 9 / 6 de 9 (D 5 de 6) | +0,8 | 78 % | árbitro >5,5 en 15 %; no cumple |
| 10 ★ | Kelleher atajadas 3+ | 1,50 | 4 de 8 | esp. 2,56 | (no se usa) | lectura del usuario |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 11 | Córners total Más 8,5 | 1,52 | 7 / 7 ✓ (D 5 de 6) | +1,4 | 62 % | |
| 12 | Córners Arsenal Más 4,5 | 1,50 | 6 / 7 | +1,3 | 62 % | no cumple por uno |
| 13 ★ | Faltas Arsenal Menos 10,5 | 1,67 | 7 / 8 ✓ (D 5 de 6) | +1,1 | 57 % | árbitro de faltas bajas |
| 14 ★ | Tarjetas Menos 4,5 | 1,57 | 6 / 4 de 9 | +0,3 | 64 % | árbitro 20 % en 4,5 |
| 15 | Remates total Más 24,5 | 1,50 | 8 / 9 ✓ (D 1 de 6) | +4,3 | 63 % | |
| 16 | Ambos marcan Sí | 1,67 | 5 / 6 | — | 56 % | |
| 17 | Fueras total Más 2,5 | 1,38 | 7 / 9 ✓ (D 4 de 4) | +1,2 | 69 % | (protección) |

**≥ 2,00:** Arsenal gana @1,98 (modelo 51 %, serie 5 de 10) y Kelleher atajadas 4+ @2,25 (3 de 8): sin respaldo suficiente.

**A evitar**

- **Brentford gana (@3,80) o X @3,60:** modelo 24–25 % y Arsenal invicto; la previa choca con los datos.
- **Goles Más 2,5 @1,82:** 7 de 10 / 4 de 10, directos 2 de 6; el contexto «decisivo» dice 1T cerrado.
- **Arsenal Menos de remates/tiros al arco (5,5/6,5):** cumplen, pero contradicen el guion de dominio.
- **Saques de banda 1T** (alerta del modelo); **total Menos 17,5 saques de meta** (4 de 10 de Brentford).
- **Faltas total Menos 22,5** (6 / 5, no cumple).

**Guion**

Confirmo parcialmente `notas/` (Arsenal domina, ritmo cerrado, tarjetas Menos 5,5, Más 1,5 goles, no pierde Arsenal). Predicciones:
- `{"tipo":"mas_remates","equipo":"visitante"}` — se mantiene.
- `{"tipo":"no_pierde","equipo":"visitante"}` — se mantiene (la más respaldada).
- `{"tipo":"goles_mas","linea":1.5}` — se mantiene.
- `{"tipo":"tarjetas_menos_que","linea":5.5}` — se mantiene.
- Añado `{"tipo":"mas_corners","equipo":"visitante"}`, `{"tipo":"faltas_menos","equipo":"visitante","linea":10.5}` y `{"tipo":"atajadas_mas","jugador":"Caoimhin Kelleher","linea":2.5}`.

_Detalle: `agentes/brentford-fc-arsenal-fc_*.md`_

## 99:99 · Flamengo RJ – Chapecoense SC (Brasil Brasileirao - Serie A) · puntos de selección 6

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V | Colchón | p modelo | Foco / nota |
|---|---|---|---|---|---|---|
| 1 | **Chapecoense tiros al arco Más 2,5** | 2,05 | 9 / 8 | +1,5 | 44 % | **foco**; directo 1/1; «tiros al arco Más» @1,50–3,00 vigilada |
| 2 | **Goles total Menos 4,5** | 1,65 | 8 / 9 | +1,7 | 59 % | datos a favor, contexto en contra (goleada) |
| 3 | **Corners total Menos 12,5** | 1,50 | 8 / 8 | +1,9 | 64 % | córners sin sesgo; dominador claro |
| 4 | **Flamengo goles Menos 3,5** | 1,80 | 9 / 8 | +1,5 | 53 % | choca con el precio (≈ 3,6) |
| 5 | **Flamengo remates Menos 22,5** | 1,82 | 9 / 8 | +5,0 | 52 % | contexto en contra |
| 6 | **Chapecoense remates Más 7,5** | 1,95 | 7 / 9 | +3,7 | 47 % | misma idea que la 1 |
| 7 | **Córners total Menos 11,5** | 1,82 | 7 / 8 | +0,9 | 52 % | ajustada |
| 8 | **Atajadas del portero de Chapecoense 4+** | 1,33 | serie 7/10 | — | — | lectura tipo usuario; exige once oficial |
| 9 | **Chapecoense córners Más 1,5** | 1,21 | 9 / 10 | +2,6 | 87 % (alerta) | protección |
| 10 | **Goles total Más 1,5** | 1,07 | 7 / 9 | +1,3 | 93 % | **foco**; protección |
| 11 | **Flamengo gana** | 1,11 | 6 / 8 | — | 91 % | protección |

**Protección (< 1,50):** 8, 9, 10, 11 y doble oportunidad 1X @1,025. **Sencillas 1,50–1,99:** 2–7. **≥ 2,00:** 1.
Marcadas del foco del historial: tiros al arco Más (1), goles Más (10).

**A evitar**

- **Flamengo córners Más (6,5 @1,31, 7,5 @1,55 …):** 4 y 4 de 10; alerta del modelo.
- **Goles Más 3,5 / 4,5 y totales de remates o tiros al arco** (4 y 2 de 10; esperado pegado a la línea).
- **Chapecoense córners Más 2,5 @1,65 / goles Más 0,5 @1,93:** no cumplen; modelo con alerta.
- **Flamengo Menos de remates + tiros al arco en la misma combinada:** caen juntas si el guion se invierte.
- **Ambos marcan Sí:** 6 y 4 de 10, Chapecoense no marcó en 4 partidos fuera.

**Guion**

Se confirma el `guion` de la nota: gana Flamengo, más remates y más córners, goles Más 1,5. **Predicciones comprobables añadidas:** goles Menos 4,5; Chapecoense con 3+ tiros al arco; atajadas del portero de Chapecoense 4+; córners totales ≤ 12; Chapecoense recibe más tarjetas que Flamengo. **Corrección:** el «ritmo abierto» de la nota contradice el esperado de córners; lo veo «dominio unilateral».

_Detalle: `agentes/flamengo-rj-chapecoense-sc_*.md`_

## 99:99 · AEK Atenas – Asteras Tripolis (Grecia Copa) · puntos de selección 5

**Mejores líneas**

Foco del historial del usuario marcado con ★ (tiros al arco Más, goles Más, tarjetas Menos, faltas Menos, saques de meta Más). p = p del modelo (anclada al precio).

| # | Línea | Cuota | L / V | D | Colchón | p | Contexto | Tipo |
|---|---|---|---|---|---|---|---|---|
| 1 | AEK o empate (1X) | 1,07 | 4 / 8 | 6 de 6 | — | 93 % | a favor: 5 victorias y 1 empate en directos; en contra: AEK perdió 6 de 10 (Europa) | protección |
| 2 | Córners total Menos 12,5 | 1,29 | 9 / 9 ✓ | 5 de 6 | +3,7 | 74 % | a favor: esperado 8,8 | protección |
| 3 | Tarjetas total Menos 7,5 (sin árbitro) | 1,20 | 10 / 8 ✓ | 6 de 6 | +2,7 | 80 % | en contra: árbitro no anunciado | protección |
| 4 | AEK tiros al arco Menos 8,5 | 1,30 | 9 / 10 ✓ | 5 de 6 | +4,2 | 74 % | a favor: AEK 4,8 al arco; en contra: favorito clarísimo | protección |
| 5 | AEK Menos 3,5 goles | 1,27 | 9 / 9 ✓ | 5 de 6 | +2,0 | 77 % | a favor: AEK marcó 3+ en 2 de 10 | protección |
| 6 | ★ Asteras tiros al arco Más 1,5 | 1,35 | 9 / 7 ✓ | 4 de 6 | +2,5 | 71 % | a favor: Asteras 3,7 al arco; en contra: si AEK se adelanta | protección |
| 7 | Asteras fueras Más 0,5 | 1,28 | 9 / 10 ✓ | 5 de 6 | +1,45 | 74 % | nada en contra | protección |
| 8 | Asteras remates Más 4,5 | 1,24 | 10 / 10 ✓ | 3 de 6 | +7,2 | 77 % | a favor: Asteras 9,2 por partido | protección |
| 9 | Córners total Menos 11,5 | 1,50 | 7 / 9 ✓ | 4 de 6 | +2,7 | 64 % | igual que la 2 | sencilla 1,50–1,99 |
| 10 | Asteras remates Más 5,5 | 1,50 | 9 / 9 ✓ | 3 de 6 | +6,2 | 63 % | igual que la 8 | sencilla 1,50–1,99 |
| 11 | AEK remates Menos 18,5 | 1,90 | 9 / 9 ✓ | 3 de 6 | +5,7 | 49 % | a favor: AEK 14,6 por partido; en contra: Betano espera ~18,5 | sencilla 1,50–1,99 |

**A evitar**

- **Córners de AEK Más (todas):** 13 alertas del modelo en córners por equipo; AEK 4,8 esperados contra líneas de 5,5+.
- **Goles Más 2,5/3,0, ambos marcan Sí:** no cumplen (7 y 5; 6 y 5).
- **Faltas y tarjetas «Más»:** sin árbitro; faltas no cumplen.
- **AEK gana @1,28:** protección insuficiente de datos (4 de 10 victorias de AEK).
- Jugadores: sin once, y AEK sale de Champions.

**Guion**

**Confirmo** el guion de la nota (AEK domina, gana, más remates) y **corrijo** el ritmo: «abierto» no lo respaldan los datos (esperado 3,0 y AEK marcó 16 en 10); lo dejo «moderado». Mantengo goles Más 1,5.
Predicciones: `gana local` · `mas_remates local` · `goles_mas 1.5` · `corners_menos 12.5` · `mas_corners local` · `tarjetas_menos 7.5` (solo medición).

_Detalle: `agentes/aek-atenas-asteras-tripolis_*.md`_

## 99:99 · Bayer 04 Leverkusen – RB Leipzig (Alemania DFB-Pokal) · puntos de selección 5

**Mejores líneas**

| # | Línea | Cuota | X de 10 L / V (directos) | Colchón | p modelo | A favor | En contra |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** | | | | | | | |
| 1 | Goles total Más 2,5 ★ | 1,34 | 7 / 9 (5 de 6) ✓ | +1,6 | 73 % | Ficha 4,05 y modelo 3,8 | Leverkusen 7 de 10 |
| 2 | Leipzig marca (Más 0,5) ★ | 1,20 | 7 / 10 (5 de 6) ✓ | +1,5 | — | Leipzig marcó en 5 de 6 directos | — |
| 3 | «12» (sin empate) | 1,23 | 10 / 9 (5 de 6) ✓ | — | 82 % | Eliminatoria única | 1 empate en 6 directos |
| 4 | Remates total Menos 32,5 | 1,40 | 7 / 8 (3 de 6) ✓ | +3,4 | 68 % | Ficha 29,15 | Directos 30,5 de media |
| 5 | Córners total Menos 12,5 | 1,26 | 7 / 8 (4 de 6) ✓ | +2,1 | 76 % | Datos 10,35 | Un directo con 20 |
| 6 | Tiros al arco total Más 8,5 ★ | 1,33 | 6 / 8 (6 de 6) | +2,85 | 71 % | Directos 12,0 | No cumple en el local |
| 7 | Schick tiros al arco 1+ | 1,20 | 8 de 10 | +1,1 | (inflada) | Delantero titular | Once probable |
| 8 | Tarjetas total Menos 4,5 ★ | 1,40 | 7 / 7 (4 de 6) ✓ | +0,1 | 68 % | Modelo 3,7 | Árbitro 4,55; directos 4,2 |
| 9 | Leverkusen córners Más 4,5 | 1,40 | 8 / 4 (5 de 6) | +1,6 | 66 % | Centros, posesión, local | Leipzig concede 4,9 |
| **Sencillas (1,50–1,99)** | | | | | | | |
| 10 | Schick remates 3+ | 1,35 | 7 de 10 ✓ | +1,1 | (inflada) | — | — |
| 11 | Tiros al arco total Más 9,5 ★ | 1,57 | 6 / 7 (5 de 6) | +1,85 | 59 % | Directos 12,0 | No cumple |
| 12 | Córners total Más 8,5–9,0 | 1,36–1,60 | 5 / 6 (6 de 6) | +1,4 a +1,9 | 66 % | Directos | No cumple |
| 13 | Ambos marcan Sí | 1,33 | 5 / 8 (5 de 6) | — | 73 % | Directos | Leverkusen 5 de 10 |
| **≥ 2,00** | ninguna con respaldo completo | | | | | | |

**A evitar**

- Remates Menos 29,5 @1,93 (colchón +0,3, directos 2 de 6) y tiros al arco Menos 11,5 @1,50 (directos 3 de 6).
- Leverkusen gana @1,95 (7 y 3 de 10) y goles Más 3,5 @1,83 (Leverkusen 3 de 10).
- Titularidades en duda: Tillman/Maza, Fernández, Lukeba/Esteve.

**Guion**

La nota: parejo, abierto, `goles_mas 1,5`, `mas_remates local`.
- **Confirmo** `mas_remates local` (Leverkusen 18,1 contra 16,0).
- **Subo** goles a `goles_mas 2,5`; añado `marca_equipo visitante`, `al_arco_mas 8,5`, `tarjetas_mas_que 3,5` y `mas_corners local`.
- Ritmo: abierto; 1T cerrado, 2T con más goles.

_Detalle: `agentes/bayer-04-leverkusen-rb-leipzig_*.md`_

## 99:99 · Liverpool FC – Sunderland (Inglaterra Premier League) · puntos de selección 5

**Mejores líneas**

Formato: mercado · línea · cuota · L/V (Liverpool / Sunderland, X de 10) · colchón · p modelo · contexto. ★ = foco del historial del usuario.

**Protección (< 1,50)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 1 | Goles total Más 1,5 | 1,20 | 9 / 7 ✓ (D 1 de 2) | +1,1 | 81 % | a favor: Liverpool 2,2 goles a favor; en contra: Sunderland ofensiva mínima |
| 2 | Remates total Más 25,5 | 1,23 | 9 / 7 ✓ (D 2 de 2) | +4,2 | 78 % | a favor: Liverpool necesita ganar, 18,7 remates propios |
| 3 | Córners total Menos 12,5 | 1,28 | 7 / 10 ✓ (D 1 de 2) | +2,5 | 74 % | a favor: Sunderland concede 4,2 y saca 3,5; en contra: Liverpool viene de 15,3 en los últimos 3 |
| 4 | Córners Liverpool Más 4,5 | 1,19 | 8 / 5 (D 2 de 2) | +1,6 | 79 % | a favor: dominio y centros; en contra: Sunderland concede poco (no cumple) |
| 5 ★ | Tiros al arco Liverpool Más 4,5 | 1,25 | 5 / 5 (D 0 de 2) | +0,7 | 76 % | a favor: guion de dominio, modelo 6,5; en contra: no cumple, directos 0 de 2. Versión que cumple: Más 3,5 @1,10 (8 / 10) |
| 6 | Sunderland goles Menos 1,5 | 1,15 | 8 / 9 ✓ (D 2 de 2) | +0,6 | 85 % | a favor: previa a cero, 8 goles en 12 PJ |
| 7 | Fueras total Más 2,5 | 1,36 | 10 / 7 de 9 ✓ (D 2 de 2) | +1,1 | 70 % | neutro; regularidad pura |
| 8 ★ | Tarjetas Menos 5,5 | 1,31 | 6 de 9 / 6 (D 2 de 2) | +0,8 | 73 % | a favor: árbitro >5,5 solo 30 %, favorito claro; en contra: no cumple |
| 9 | Roefs atajadas 3+ | 1,25 | 6 de 9 | esp. 3,16 | (no se usa) | lectura del usuario: portero del que sufre |
| 10 | Gana Liverpool | 1,30 | 6 / 4 (D 1 de 2) | — | 77 % | a favor: necesita ganar, invicto 21 en casa ante Sunderland |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| 11 | Saques de meta total Menos 16,5 | 1,55 | 8 / 8 ✓ (D 2 de 2) | +1,5 | 60 % | a favor: los dos vienen bajando (11,3 y 11,7 en los últimos 3); lección «no saques de meta totales altos con dominador» |
| 12 | Saques de meta Sunderland Menos 10,5 | 1,62 | 7 / 7 ✓ (D 1 de 2) | +2,0 | 58 % | modelo espera 10,1 (más que la ficha 8,45): ojo |
| 13 | Roefs atajadas 4+ | 1,65 | 5 de 9 | esp. 3,16 | (no se usa) | igual que la 9, más exigente |
| 14 | Ambos marcan No | 1,75 | 4 / 6 (D 1 de 2) | — | 54 % | previa a cero; no cumple |

**≥ 2,00:** ninguna con respaldo de serie. (El modelo ve valor en córners 1T Menos 5,0 @2,15, sin serie por tiempo: solo dato.)

**A evitar**

- **Goles Más 2,5 @1,60 y Liverpool goles Más 2,5:** Sunderland 2 de 10, directos 0 de 2; el contexto (Sunderland encerrado) va en contra.
- **Córners total Más 9,5 o más / Liverpool córners Más 5,5+:** la serie de Sunderland lo da en 1 de 10.
- **Remates de Liverpool Más 17,5+:** los rivales de Sunderland pasaron de 16,5 solo 2 de 10.
- **Faltas Menos (total 23,5 o de Liverpool):** árbitro de faltas altas en la Premier y Liverpool que comete 13,4 (regla del usuario: partido físico → no faltas Menos).
- **Saques de banda 1T:** alerta del modelo (22 pts del mercado).
- **Ambos marcan Sí @2,02** y **tarjetas de jugador** (cuotas 10–24 sin verificar qué mercado son).

**Guion**

Confirmo el de `notas/` (Liverpool domina, ritmo cerrado, Sunderland marca poco). Predicciones comprobables:
- `{"tipo":"mas_remates","equipo":"local"}` (Liverpool remata más) — se mantiene.
- `{"tipo":"mas_corners","equipo":"local"}` — se mantiene.
- `{"tipo":"gana","equipo":"local"}` — se mantiene.
- `{"tipo":"goles_menos","linea":4.5}` — se mantiene; añado `{"tipo":"goles_equipo_menos","equipo":"visitante","linea":1.5}`.
- Añado `{"tipo":"corners_menos","linea":12.5}`, `{"tipo":"tarjetas_menos_que","linea":5.5}` y `{"tipo":"atajadas_mas","jugador":"Robin Roefs","linea":2.5}`.

_Detalle: `agentes/liverpool-fc-sunderland_*.md`_

## 99:99 · Dundee FC – Celtic FC (Escocia Premiership) · puntos de selección 5

**Mejores líneas**

| # | Tipo | Mercado / línea | Cuota | X de 10 L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|---|---|
| 1 | protección | Goles total Más 2,5 | 1,44 | 9 / 8 (2 de 5) ✓ | +1,2 | 67 % | + esperado 3,7; − directos | ★ goles Más |
| 2 | protección | Tarjetas total Más 2,5 | 1,45 | 8 de 9 / 9 (4 de 5) ✓ | +1,8 | 68 % | + árbitro 5,2 amarillas esta temporada | |
| 3 | protección | Córners total Más 8,5 | 1,26 | 8 / 7 (3 de 5) ✓ | +2,5 | 76 % | = precio en su sitio | |
| 4 | protección | X2 (doble oportunidad) | 1,11 | 7 / 7 (4 de 5) ✓ | — | — | + Celtic favorito | |
| 5 | protección | Goles total Menos 4,5 | 1,33 | 9 / 7 (4 de 5) ✓ | +0,8 | 74 % | − Dundee concede 2,3; ya 8-0 | |
| 6 | sencilla | **Tiros al arco Dundee Más 2,5** | 1,52 | 8 / 8 (3 de 5) ✓ | +1,45 | 63 % | + necesita ganar, bloque que se vuelca | ★ tiros al arco Más |
| 7 | sencilla | **Remates Dundee Más 8,5** | 1,53 | 7 / 8 (2 de 5) ✓ | +3,7 | 61 % | = mismo guion | |
| 8 | sencilla | Dundee marca (Más 0,5) | 1,57 | 8 / 9 (2 de 5) ✓ | +0,9 | 60 % | − 3 de 6 duelos sin marcar | ★ goles Más |
| 9 | sencilla | Ambos marcan Sí | 1,70 | 8 / 8 (1 de 5) ✓ | — | 55 % | + Dundee concede, Celtic recibe en 8 de 10; − directos | |
| 10 | sencilla | Córners Dundee Más 2,5 | 1,40 | 8 / 8 (2 de 5) ✓ | +1,9 | ⚠ alerta | + Celtic concede 3,7 | |
| 11 | sencilla | Celtic goles Menos 2,5 | 1,75 | 9 / 7 (4 de 5) ✓ | +0,2 | 53 % | − Celtic mete 2,3 de esperado | |
| 12 | ≥ 2,00 | Tarjetas total Más 3,5 | 2,00 | 6 de 9 / 8 (3 de 5) | +0,8 | 48 % | + árbitro: > 3,5 en 55 % | |

**A evitar**

- **Tarjetas Menos 4,5 @1,37**: cumple en equipos, pero el árbitro tiene 5,2 amarillas esta temporada y pasa de 4,5 en 50 %.
- **Celtic remates Más / Dundee Menos** en 17,5–19,5: Celtic cumple solo 3 de 10 sobre 19,5.
- **Córners de Celtic Más 6,5 y 7,5** (3 y 4 de 10; alerta del modelo).
- **Resultado 1 @7,60 y 1X @3,30**: Dundee ganó 3 de 10.
- Goles Más 3,5 @2,07 (3 y 5 de 10).

**Guion**

- Se mantienen: Celtic gana, Celtic más remates, Celtic más córners, goles Más 1,5. El ritmo «abierto» encaja con ambos marcan Sí.
- Añado: `{"tipo":"goles_mas","linea":2.5}`, `{"tipo":"tarjetas_mas","linea":2.5}`, `{"tipo":"ambos_marcan","valor":"si"}`, `{"tipo":"tiros_arco_equipo_mas","equipo":"local","linea":2.5}`.

_Detalle: `agentes/dundee-fc-celtic-fc_*.md`_

## 99:99 · Aston Villa – Everton FC (Inglaterra Premier League) · puntos de selección 5

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Córners total Más 8,5 | 1,40 | 8 / 7 de 10 (4 de 6) ✓ | +1,9 | 68 % | + previa (Everton fuera 8 de 8 > 8,5); − total pegado a 10 | — |
| Tiros al arco total Más 6,5 | 1,22 | 8 / 9 (4 de 6) ✓ | +2,8 | 79 % | + modelo 9,1; − directos 6,8 | ★ tiros al arco Más |
| Everton tiros al arco Más 2,5 | 1,32 | 7 / 8 (3 de 6) ✓ | +2,2 | 72 % | + Villa concede 4,8; − 1T cerrado | ★ |
| Everton remates Más 9,5 | 1,28 | 8 / 7 (4 de 6) ✓ | +4,1 | 74 % | + Villa concede 14,6; − modelo 12,0 (cerca) | — |
| Goles Más 1,5 | 1,25 | 7 / 7 (2 de 6) ✓ | +1,2 | 78 % | + Everton subiendo; − directos 1,7 de media | ★ goles Más |
| Tarjetas Más 2,5 | 1,28 | 8 de 9 / 8 de 10 (6 de 6) ✓ | +2,6 | 77 % | + directos 4,8; − Bramall 2,5 esta temporada | — |
| Tarjetas Menos 5,5 | 1,31 | 4 de 9 / 6 de 10 (4 de 6) no | +0,4 | 74 % | + Bramall (supera 5,5 en 35 %), Everton bajando | ★ tarjetas Menos |
| Fueras total Menos 5,5 | 1,27 | 9 / 10 (4 de 6) ✓ | +2,2 | 75 % | − directos 4,8 y modelo 4,2 | — |
| Barry tiros al arco 1+ | 1,34 | 9 de 10 ✓ (titular en ambas fuentes) | +1,0 | (inflada) | + Villa concede 4,8 al arco | ★ |
| Pickford atajadas 3+ | 1,42 | 5 de 10 | — | 64 % | + Villa remata más (lectura tipo usuario) | — |

**Sencillas 1,50–1,99**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Everton córners Más 3,5 | 1,60 | 9 / 7 (5 de 6) ✓ | +1,3 | 59 % | + centros de Everton y Villa concede 5,3 |
| Everton o empate (X2) | 1,85 | 7 / 7 (4 de 6) ✓ | — | 51 % | + previa (empate); − modelo y precio con Villa |
| Goles 1.er tiempo Menos 1,5 | 1,50 | sin X de 10 | — | 64 % | + Villa 8 vallas en blanco en 1T, Everton sin gol en 1T fuera |

Ninguna línea ≥ 2,00 reúne regularidad y contexto.

**A evitar**

- **Córners Más 9,5 / 10,5** (5 y 5 de 10): el total está justo en la línea.
- **Ambos marcan Sí @1,62** (5 y 4 de 10, directos 2 de 6) aunque el informe del modelo lo marque «enfoque a favor».
- **Gana Villa @1,98**: Villa ganó 3 de sus últimos 10 y la previa ve empate.
- **Faltas total Más 23,5 @2,00**: Bramall pita 21,5 en la Premier.
- **Saques de banda 1.er tiempo Menos 15,5 @2,00**: alerta del modelo (22 pts lejos del mercado).
- **Everton saques de meta Menos 8,5 @1,80**: cumple 8 y 8, pero el modelo espera 8,7 para Everton (Villa remata más): señales cruzadas.
- Jugadores con titular 0,5 hasta el once oficial.

**Guion**

Se **confirma** el de `notas/aston-villa-everton-fc.json` (parejo, cerrado; córners Más 8,5; goles Menos 3,5; tarjetas Menos 5,5) y se añaden predicciones comprobables:
`{"tipo":"corners_equipo_mas","equipo":"visitante","linea":3.5}`, `{"tipo":"mas_remates","equipo":"local"}`, `{"tipo":"al_arco_mas","linea":6.5}`, `{"tipo":"goles_mas","linea":1.5}`, `{"tipo":"tarjetas_mas","linea":2.5}`, `{"tipo":"goles_1t_menos","linea":1.5}`.

Detalle por mercado: `agentes/aston-villa-everton-fc_corners.md`, `_partido.md`, `_goles-resultado.md`, `_tarjetas.md`, `_jugadores.md`.

_Detalle: `agentes/aston-villa-everton-fc_*.md`_

## 99:99 · FC Barcelona – Atlético Madrid (España LaLiga) · puntos de selección 5

**Mejores líneas**

| # | Línea | Cuota | X de 10 L / V (directos) | Colchón | p modelo | Contexto a favor | En contra |
|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** | | | | | | | |
| 1 | No hay empate («12») | 1,16 | 10 / 9 (6 de 6) ✓ | — | 86 % | Los dos necesitan ganar; 1 empate en 20 partidos entre ambos | Cuota mínima |
| 2 | Atlético marca (Más 0,5) ★ | 1,35 | 9 / 9 (5 de 6) ✓ | +1,1 | 71 % | El Barça encaja 1,5 por partido; Atlético marcó en 5 de 6 directos | Sin Sørloth ni Lookman |
| 3 | Atlético tiros al arco Más 2,5 ★ | 1,27 | 8 / 10 (4 de 6) ✓ | +2,4 | 75 % | El Barça concede 4,5 al arco; el Atlético necesita ganar | Dos directos con solo 2 |
| 4 | Lamine Yamal remates 4+ | 1,26 | 9 de 9 | +1,1 | (inflada) | Dominador; 86′ de media; 5 remates contra el Atlético el 8-nov | Once probable |
| 5 | Tarjetas Menos 6,5 ★ | 1,22 | 8 / 7 de 9 (3 de 6) ✓ | +1,8 | 85 % | Árbitro: 3,3 tarjetas en sus últimos 20 | Directos 12 y 10 |
| 6 | Fueras de juego total Menos 6,5 | 1,34 | 9 / 10 (4 de 6) ✓ | +2,0 | 70 % | Los dos bajan en los últimos 3 | Modelo espera 5,5 |
| 7 | Remates total Más 26,5 (o Menos 31,5 @1,50 ✓, directos 6 de 6) | 1,34 | 7 / 8 (4 de 6) ✓ | +2,1 | 71 % | Los dos atacan; directos 23–30 | Franja estrecha |
| 8 | Oblak atajadas 4+ (lectura usuario) | 1,45 | 4 de 10 (directos 5 de 6) | −0,9 | — | Modelo espera 4,5 atajadas del portero del Atlético | Su muestra no cumple |
| 9 | Tarjetas Menos 5,5 ★ | 1,42 | 7 / 5 de 9 (3 de 6) | +0,8 | 75 % (EV +7 %) | Árbitro: solo 15 % de sus últimos 20 pasó de 5,5 | No cumple; directos en contra |
| **Sencillas (1,50–1,99)** | | | | | | | |
| 10 | Córners del Atlético Menos 4,5 | 1,50 | 8 / 7 (5 de 6) ✓ | +0,5 | 64 % | El Barça tiene la pelota y concede 3,4 córners | Si el Barça marca pronto el Atlético empuja |
| 11 | Julián Álvarez tiros al arco 1+ | 1,50 | 8 de 10 | +0,8 | (inflada) | Contragolpe; 74′ de media | Barça concede 4,5 al arco en total |
| 12 | Córners total Menos 10,5 | 1,60 | 7 / 8 (4 de 6) ✓ | +1,8 | 59 % | Datos 8,7 contra 10,0 del precio | Últimos directos 15 y 13 |
| 13 | Yamal remates 5+ | 1,62 | 7 de 9 | +0,1 | (inflada) | Igual que la 4 | Escalón alto |
| 14 | Tarjetas 1T Menos 1,5 ★ | 1,80 | 5 / 8 de 9 (1T Sofascore) | — | 57 % | Partido decisivo: 1T cerrado; árbitro de pocas tarjetas | Sin ficha de 1T; Barça 5 de 10 |
| **≥ 2,00** | ninguna con respaldo completo | | | | | | |

Del foco del historial del usuario: **tiros al arco Más** (Atlético Más 2,5), **goles Más** (Atlético Más 0,5; Más 2,5 no cumple), **tarjetas Menos** (Menos 6,5 ✓ / 5,5). **Faltas Menos y saques de meta Más:** faltas Menos sale en contra en este partido; saques de meta no se ofrecen.

**A evitar**

- **Faltas del Atlético Menos 12,5 @1,90 ✓**: cumple el 7 de 10, pero en los directos el Atlético hizo 14, 15, 17, 15, 7 y 17 faltas (1 de 6 por debajo) y el árbitro pita 23–27. Faltas total Menos 23,5 @1,95 igual (3 de 6 en directos).
- **Barça tiros al arco Más 5,5 @1,31 / 6,5 @1,60**: el Atlético no concedió más de 5 en ninguno de sus 10 (V 0 de 10).
- **Tarjetas Más 3,5/4,5**: el árbitro va en contra (3,3 por partido en sus últimos 20).
- **Córners total Más** (Más 8,5 @1,44: 5 y 3 de 10) y **ambos marcan Sí @1,42** (Atlético 3 de 10).
- Jugadores con titularidad en duda (Koke, Barrios, Cardoso, Hjulmand) y Olmo (40′ de media).

**Guion**

La nota dice: domina el local, ritmo cerrado, predicciones `mas_remates local`, `mas_corners local`, `goles_mas 1,5`, `tarjetas_mas_que 3,5`.
- **Confirmo** `mas_remates local` y `mas_corners local`.
- **Subo** goles a `goles_mas 2,5` (10 de 10 del Barça y 5 de 6 directos) y añado `marca_equipo visitante`.
- **Corrijo** tarjetas: con Munuera (3,3 por partido en sus últimos 20) mi predicción es `tarjetas_menos 5,5`, no «más de 3,5».
- **Añado:** `corners_equipo_menos visitante 4,5`, `remates_menos 31,5`, `jugador_remates Lamine Yamal 4`, `atajadas Jan Oblak 4`, `faltas_equipo_mas visitante 11,5` (el Atlético con más faltas que la línea del Barça).
- Ritmo: «cerrado» solo en el 1T (partido decisivo); en el 2T el que vaya perdiendo empuja.

_Detalle: `agentes/fc-barcelona-atletico-madrid_*.md`_

## 99:99 · Cruzeiro – Internacional RS (Brasil Brasileirao - Serie A) · puntos de selección 5

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Córners Más 9,5 | 1,37 | 7/8 (4/6) ✓ | +3,2 | 69 % | centros > 20 ambos; Inter obligado; en contra: Cruzeiro viene bajando | — |
| Cruzeiro córners Más 4,5 | 1,38 | 8/8 (4/6) ✓ | +1,8 | 65 % | en casa 4 de 4 | — |
| Cruzeiro marca | 1,21 | 10/7 (3/6) ✓ | +1,25 | 81 % | Inter fuera recibió en 5 de 5 | goles Más ★ |
| Córners 1T Más 3,5 | 1,22 | 10/7¹ (6/6¹) | — | 75 % | 1T de Sofascore | — |
| 1X | 1,45 | 9/6 (3/6) | — | 66 % | Inter fuera 0 de 5 ganados | — |
| Kaio Jorge tiros al arco 1+ | 1,26 | 9 de 9 ✓ | +1,3 | (inflada) | delantero titular del que más tira | tiros al arco ★ |
| Matheus Pereira remates 2+ | 1,22 | 8 de 9 ✓ | +1,6 | (inflada) | en los dos onces | — |
| Vitinho remates 2+ | 1,24 | 8 de 9 ✓ | +1,4 | (inflada) | Inter obligado a atacar | — |

**Sencillas (1,50–1,99)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Tarjetas Más 4,5 | 1,87 | 5/7 (4/6) | +1,65 | 51 % | árbitro, faltas 30,2, descenso, directos 6,7 (no cumple) |
| Inter goles Menos 1,5 | 1,65 | 7/7 (4/6) ✓ | +0,35 | 57 % | fuera marcó ≤ 1 en 5 de 5; en contra: obligado |
| Cruzeiro tiros al arco Más 4,5 | 1,98 | 9/4 (3/6) | +1,15 | 47 % | casa 4 de 4; en contra: posible rotación ★ |
| Kaio Jorge anota o asiste | 1,70 | 7 de 9 ✓ | — | (inflada) | depende del once |
| Kauan atajadas 3+ | 1,72 | 4 de 7 | — | — | lectura «tipo usuario» |

**≥ 2,00**
| Línea | Cuota | X de 10 L/V (D) | p modelo | Contexto |
|---|---|---|---|---|
| Cruzeiro gana (1) | 2,40 | 9/5 (2/6) | 42 % | forma muy superior; el precio descuenta una rotación no confirmada |
| Inter tarjetas Más 2,5 | 2,07 | 4/7 (4/6) | 45 % | Inter faltero, árbitro tarjetero |

★ = foco del historial del usuario. ¹ = 1T de Sofascore (dato extra).

**A evitar**

- **Tarjetas Menos 4,5 @1,87:** árbitro, faltas y descenso en contra.
- **Empate X @3,55:** Cruzeiro 0 empates en 10, Inter 1.
- **Inter gana (2) @2,85:** Inter fuera 0 de 5; solo el contexto (obligado) lo sostiene.
- **Córners Menos 12,5–14,5:** cumplen por el lado de Cruzeiro (8 de 10) pero Inter 4 de 10 y el esperado (12,7) está arriba.
- **Jugadores con titular 0,5** (Marquinhos, Viña, Matheus Henrique, Ronaldo, Juninho, Victor Gabriel) hasta ver el once oficial; Cássio atajadas sin historial.

**Guion**

- Nota: «domina local, ritmo abierto». **Confirmo**, con la salvedad de la rotación de Cruzeiro.
- Predicciones: `gana local` (confirmo, confianza media); `tarjetas_mas_que 3.5` (confirmo; añado `tarjetas_mas 4.5`); `mas_remates local` (confirmo con confianza baja; prefiero `mas_al_arco local`); `corners_mas 8.5` (confirmo); añado `equipo_marca local` y `jugador_al_arco Kaio Jorge 1+`.

_Detalle: `agentes/cruzeiro-internacional-rs_*.md`_

## 99:99 · EC Bahia BA – Clube Atletico MG (Brasil Brasileirao - Serie A) · puntos de selección 5

**Mejores líneas**

L/V = regularidad en la ficha (local / visitante). ★ = foco del historial del usuario.

**Protección (< 1,50)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Tarjetas total | Más 3,5 | 1,27 | 8 de 10 / 10 de 10 (5 de 6) | +1,7 | 76 % | + árbitro 80 % > 3,5 |
| Remates total | Más 25,5 | 1,27 | 8 / 8 (4 de 6) | +5,3 | 75 % | + sede: 8 de 9 |
| Tiros al arco Bahia | Menos 6,5 | 1,47 | 10 / 7 (6 de 6) | +2,9 | 65 % | + Bahia máx. 5 en 10; «Menos de equipo» (máx. 1 por combo) |
| Goles total | Menos 3,5 | 1,47 | 8 / 9 (5 de 6) | +1,4 | 66 % | + Atlético sin gol en 7 de 10 |
| Doble oportunidad | 1X | 1,28 | 5 / 10 (5 de 6) | — | 76 % | + Atlético 0 victorias en 10 (0 de 5 fuera) |
| Córners total | Más 8,5 | 1,18 | 9 / 7 (4 de 6) | +3,8 | 81 % | = ficha y precio de acuerdo en el total |
| Ronaldo atajadas | 2+ | 1,33 | 10 de 10 (propio, por mí) | — | (no se usa) | + Atlético ≥ 2 al arco en 9 de 10 |

**Sencillas (1,50–1,99)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Remates Bahia | Menos 17,5 | 1,75 | 10 / 8 (4 de 6) | +3,5 | 54 % | + Bahia máx. 16; − si Bahia va perdiendo |
| Tarjetas total | Más 4,5 | 1,55 | 7 / 6 (2 de 6) | +0,7 | 61 % | + árbitro 65 %, últimos 10 a 6,2; no cumple por Atlético |
| Empate no válido | Bahia | 1,42 | — | — | — | + Atlético sin ganar en 10 (protección) |
| Atlético goles | Menos 1,5 | 1,44 | 6 / 9 (5 de 6) | +0,6 | 67 % | + marca 0,4; no cumple por Bahia |
| Cuello remates | 2+ | 1,40 | 6 de 7 (propio) | +1,2 | (no se usa) | + titular en 2 fuentes; Bahia concede 18,4 |

**≥ 2,00**
| Mercado | Línea | Cuota | Regularidad | Contexto |
|---|---|---|---|---|
| Ronaldo atajadas | 3+ | 2,02 | 9 de 10 propio; Atlético ≥ 3 al arco 6 de 10 | precio cerca de lo justo |
| Equipo con más córners | Atlético | 2,57 | ficha 5 de 10 + 2 empates; directos 5 de 6 | − sede (1 de 5) y precio en contra: apuesta contra el mercado |

**A evitar**

- **Tarjetas Menos 5,5 @1,75 y Menos 6,5 @1,42:** el árbitro promedia 6,2 en sus últimos 10 (6+ en la mitad de sus partidos); la regla de `tarjetas_faltas.md` dice que la señal de Menos no vale.
- **Atlético córners Más 4,5+ y Atlético remates Más 12,5+:** la ficha mezcla sus partidos de casa; de visita sacó 4,4 córners y 11,6 remates.
- **Everson atajadas 3+ @1,25:** 1 de 6 en su historial.
- **Goles Más 2,5 @1,72 y ambos marcan Sí @1,60:** 5 / 1 de 10 y 5 / 3 de 10.
- **Goleadores** (cualquier «anota»): Atlético sin gol en 7 de 10.

**Guion**

- **Confirmo:** «parejo, ritmo cerrado», goles Menos 3,5, tarjetas Más 3,5.
- **Corrijo con matiz:** «Atlético con más córners» se mantiene como predicción pero con confianza baja (precio y sede en contra; sirve para medir).
- **Añado:** córners total Más 8,5; Bahia remates Menos 17,5; total remates Más 25,5; 1X; tarjetas Más 4,5; Ronaldo atajadas 2+; Cuello remates 2+.

_Detalle: `agentes/ec-bahia-ba-clube-atletico-mg_*.md`_

## 99:99 · Palmeiras SP – Coritiba PR (Brasil Brasileirao - Serie A) · puntos de selección 5

**Mejores líneas**

L / V = regularidad (local / visitante). ★ = foco del usuario.

**Protección (< 1,50)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Goles total ★ | Menos 4,5 | 1,20 | 9 / 9 (5 de 5) cumple | +2,25 | 82 % | + Coritiba 0 goles de visita |
| Coritiba goles | Menos 2,5 | 1,27 | 9 / 10 (5 de 5) cumple | +1,7 | 76 % | + marca 0,2 de visita |
| Doble oportunidad | 12 | 1,28 | 8 / 8 (5 de 5) cumple | — | 75 % | = |
| Palmeiras goles | Más 0,5 | 1,31 | 7 / 8 (5 de 5) cumple | +0,95 | 73 % | − rotación; + defensa rival sin Gómez/Melo |
| Córners total | Más 8,5 | 1,19 | 5 / 7 (5 de 5) | — | 81 % | + Coritiba concede 7,8 |
| Córners total | Más 9,5 | 1,34 | 5 / 7 (4 de 5) | +1,85 | 71 % | + directos 12,8 |
| Ambos con 1+ tarjeta | Sí | 1,35 | 9 de 10 / 7 de 10 (por mí) | — | — | árbitro de muestra corta |

**Sencillas (1,50–1,99)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Goles total ★ | Menos 3,5 | 1,50 | 9 / 7 (2 de 5) cumple | +1,2 | 65 % | − directos 2 de 5 |
| Tarjetas Coritiba | Más 1,5 | 1,57 | 9 / 7 (3 de 5) cumple | +1,65 | 61 % | + más amarillas que el rival 7 de 10 |
| Córners total | Más 10,5 | 1,57 | 5 / 7 (4 de 5) | +0,85 | 60 % | + directos 12,8; − no cumple en Palmeiras |
| Remates Coritiba | Menos 13,5 | 1,80 | 7 / 7 (4 de 5) cumple | +1,9 | 52 % | + remata 8,4 de visita; «Menos de un equipo» |
| Tiros al arco Palmeiras | Más 4,5 | 1,70 | 5 / 8 (5 de 5) | +1,2 | 54 % | − rotación |
| Coritiba goles | Menos 1,5 | 1,90 | 7 / 8 (5 de 5) cumple | +0,7 | 49 % | + 4 de 5 salidas sin gol |

**≥ 2,00:** Coritiba equipo con más tarjetas @2,00 (por mí: más amarillas que el rival 7 de 10; Betano no da p); ambos marcan No @2,35 (6/10 · 8/10, directos 3 de 5, p 39 %).

**A evitar**

- **Palmeiras 1X2 / «Palmeiras gana» @3,35 y Coritiba @2,12:** datos y precio en sentidos opuestos, sin once oficial.
- **Palmeiras Más remates/córners/tiros al arco de equipo** (ficha de gala sobreestima): solo con once oficial de titulares.
- **Goles Más 2,5 @1,67** (4/10 · 3/10) y **ambos marcan Sí @1,55** (4/10 · 2/10).
- **Total tarjetas Más 3,5 @1,93:** Coritiba 5/10 y árbitro con 1 partido de Série A; **Menos 3,5** va contra la ficha.

**Guion**

- **Corrijo:** «Palmeiras gana» y «más remates / córners del local» **bajan a confianza baja** (rotación). Nuevo guion: `no_pierde local` (baja), `goles_visitante_menos 1.5`, `goles_menos 3.5`, `corners_mas 9.5`, `tarjetas_mas_que 3.5`.
- **Mantengo** la predicción «ritmo cerrado» solo para el lado visitante.

_Detalle: `agentes/palmeiras-sp-coritiba-pr_*.md`_

## 99:99 · Santos SP – Botafogo RJ (Brasil Brasileirao - Serie A) · puntos de selección 5

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Botafogo remates Más 10,5 | 1,37 | 8/9 (6/6) ✓ | +4,3 | 67 % | obligado; fuera 4 de 5 | remates Más (equipo) |
| Botafogo córners Más 3,5 | 1,45 | 8/9 (5/6) ✓ | +2,5 | 69 % | centra 25,6; en contra: Santos casa 2 de 4 | — |
| Santos goles Menos 2,5 | 1,42 | 9/8 (6/6) ✓ | +1,0 | 68 % | en casa marcó 0, 0, 1, 2 | — |
| Tiros al arco total Más 7,5 | 1,24 | 9/7 (4/6) ✓ | +2,25 | 77 % | Santos casa 4 de 4 | tiros al arco ★ |
| Córners Menos 12,5 | 1,34 | 7/7 (6/6) ✓ | +1,2 | 71 % | ningún directo pasó de 12 | — |
| 1X | 1,22 | 7/8 (3/6) ✓ | — | 79 % | Botafogo fuera 0 de 5 | — |
| Tarjetas Más 3,5 | 1,32 | 9/4 (6/6) | +1,25 | 74 % | directos 6,8, descenso; en contra: Botafogo 1,5 tarjetas | — |
| Neymar tiros al arco 1+ | 1,10 | 6 de 6 | +1,2 | (inflada) | n corto | tiros al arco ★ |

**Sencillas (1,50–1,99)**
| Línea | Cuota | X de 10 L/V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Goles Menos 3,5 | 1,62 | 8/9 (4/6) ✓ | +1,0 | 60 % | datos 2,5 contra precio 3,2 |
| Santos remates Menos 17,5 | 1,82 | 8/10 (5/6) ✓ | +3,1 | 52 % | precio 17,7, datos 14,4; en contra: en casa 22 y 23 |
| Diógenes atajadas 3+ | 1,82 | 8 de 10 ✓ | +0,6 | — | Botafogo obligado a atacar |
| Neymar tiros al arco 2+ | 1,53 | 4 de 6 | — | (inflada) | n corto |
| Tarjetas 1T Más 1,5 | 1,75 | 10/2¹ (4/6¹) | — | 53 % | lado Santos muy fuerte, Botafogo muy débil |

**≥ 2,00**
| Línea | Cuota | X de 10 L/V (D) | p modelo | Contexto |
|---|---|---|---|---|
| Santos tarjetas Más 2,5 | 2,15 | 7/3 (5/6) | 42 % | Santos tarjetero; Botafogo concede pocas |
| X2 | 2,15 | 6/4 (6/6) | 44 % | Santos 0 de 4 en casa, 0 de 6 directos |

★ = foco del historial del usuario. ¹ = 1T de Sofascore.

**A evitar**

- **Santos gana (1) @1,75:** 0 victorias en casa en 4 y 0 en 6 directos; el precio no lo explican los datos.
- **Santos córners Más 5,5 @1,57:** alerta del modelo y 3/3 de 10.
- **Goles Más 2,5 @1,55 / Más 3,0:** 6/5 y 2/1 de 10; el precio ya pone 3,2.
- **Botafogo marca @1,36:** cumple por los directos (6/6), pero fuera marcó en 2 de 5; no como base de combinada.
- **Santos remates Más 14,5–16,5:** el precio está muy por encima de lo que hace Santos en el resto de la muestra; y no juntar Santos Menos 17,5 con otra «Menos de un equipo».

**Guion**

- Nota: «parejo, abierto». **Corrijo el ritmo a «cerrado/medio»** (datos 2,5 goles, Santos en casa 1,5 por partido) y precizo «domina»: parejo en juego, con **Botafogo con más iniciativa de remates y córners** de lo que dice el precio.
- Predicciones: `tarjetas_mas_que 3.5` (confirmo); `goles_mas 1.5` (confirmo); `corners_mas 8.5` (la mantengo, débil: 8/6 de 10); añado `goles_menos 3.5`, `remates_equipo_mas visitante 10.5`, `corners_equipo_mas visitante 3.5`, `atajadas Diógenes 3+`.

_Detalle: `agentes/santos-sp-botafogo-rj_*.md`_

## 99:99 · Vasco da Gama RJ – Vitoria BA (Brasil Brasileirao - Serie A) · puntos de selección 5

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V | Colchón | p modelo | Nota |
|---|---|---|---|---|---|---|
| 1 | **Córners total Más 8,5** | 1,26 | 8 / 8 | +2,7 | 76 % | córners sin sesgo; directos 2/6 en contra |
| 2 | **Córners total Más 9,5** | 1,45 | 7 / 7 | +1,7 | 65 % | |
| 3 | **Córners total Menos 12,5** | 1,37 | 7 / 7 | +1,3 | 69 % | choca con el Más |
| 4 | **Goles total Más 1,5** | 1,23 | 8 / 10 | +1,8 | 80 % | **foco** |
| 5 | **Vitória tiros al arco Más 2,5** | 1,52 | 9 / 8 | +2,0 | 62 % | **foco** |
| 6 | **Vitória remates Más 9,5** | 1,57 | 9 / 8 | +4,2 | 59 % | |
| 7 | **Leo Jardim atajadas 2+** | 1,42 | 9 de 10 | — | — | once oficial |
| 8 | **Goles total Menos 4,5** | 1,19 | 8 / 8 | — | 82 % | |
| 9 | **Doble oportunidad 12** | 1,20 | 10 / 8 | — | 79 % | directos 6/6 |
| 10 | **Tarjetas total Más 3,5** | 1,72 | 8 / 6 | +1,9 | 55 % | sin «cumple» por Vitória; árbitro a favor |
| 11 | **Vitória córners Más 2,5** | 1,27 | 10 / 8 | +3,2 | 80 % (alerta) | |
**Protección (< 1,50):** 1–4, 7–9, 11. **Sencillas 1,50–1,99:** 5, 6, 10. **≥ 2,00:** ninguna con respaldo.

**A evitar**

- **Vasco córners Más (4,5+)** y **Vitória Más 4,5+:** alertas del modelo, 3 y 6 de 10 o menos.
- **Remates y tiros al arco de Vasco Más** y totales (esperados por debajo de la línea: 27,9 y 8,8).
- **Tarjetas Menos y Más 4,5** (55 % del árbitro, directos mixtos).
- **Ambos marcan Sí / No** (sin «cumple»).

**Guion**

La nota dice parejo, ritmo cerrado, córners Más 8,5, goles Menos 3,5, tarjetas > 3,5. Se **confirma** córners Más 8,5 y tarjetas > 3,5. «Cerrado» **choca** con el esperado (3,25 goles; 11,2 córners; rachas de 14 córners). **Añadidas:** Vitória con 3+ tiros al arco; goles ≥ 2; 12 se da.

_Detalle: `agentes/vasco-da-gama-rj-vitoria-ba_*.md`_

## 99:99 · OFI Creta – Volos NFC (Grecia Copa) · puntos de selección 4

**Mejores líneas**

Foco del historial del usuario marcado con ★ (tiros al arco Más, goles Más, tarjetas Menos, faltas Menos, saques de meta Más). p = p del modelo (anclada al precio).

| # | Línea | Cuota | L / V | D | Colchón | p | Contexto | Tipo |
|---|---|---|---|---|---|---|---|---|
| 1 | Tarjetas total Más 3,5 | 1,23 | 9 / 9 ✓ | 6 de 6 | +2,7 | 78 % | a favor: Volos 4,6 pts por partido; en contra: árbitro con 2 partidos | protección |
| 2 | OFI o empate (1X) | 1,21 | 5 / 10 | 5 de 6 | — | 81 % | a favor: Volos 0 victorias en 10; en contra: OFI perdió 5 de 10 | protección |
| 3 | Volos Menos 1,5 goles | 1,23 | 6 / 9 | 6 de 6 | +0,55 | 78 % | a favor: Volos 6 goles en 10 | protección |
| 4 | Córners OFI Más 4,5 | 1,35 | 7 / 8 ✓ | 2 de 6 | +1,6 | 61 % (mdo 69 %, alerta: reparto 50/50 del modelo) | a favor: local que centra contra rival que concede 6,2 | protección |
| 5 | Córners total Más 7,5 | 1,24 | 7 / 8 ✓ | 3 de 6 | +2,65 | 77 % | en contra: directos en 6–8 | protección |
| 6 | Remates total Menos 27,5 | 1,30 | 7 / 9 ✓ | 3 de 6 | +3,3 | 73 % | a favor: OFI 10 remates por partido | protección |
| 7 | ★ Tarjetas total Menos 7,5 | 1,27 | 10 / 7 ✓ | 5 de 6 | +1,3 | 77 % | en contra: rojas de Volos | protección |
| 8 | Remates OFI Menos 15,5 | 1,42 | 9 / 8 ✓ | 4 de 6 | +3,4 | 66 % | a favor: OFI remata poco; en contra: Volos se encierra y el precio espera 14 | protección |
| 9 | Tarjetas total Más 4,5 | 1,47 | 7 / 8 ✓ | 4 de 6 | +1,7 | 64 % | a favor: Volos | protección |
| 10 | Fueras total Menos 4,5 | 1,52 | 7 / 8 ✓ | 3 de 5 | +1,3 | 62 % | nada en contra leído | sencilla 1,50–1,99 |
| 11 | ★ Volos tiros al arco Más 2,5 | 1,44 | 8 / 7 ✓ | 4 de 6 | +1,9 | 65 % | en contra: OFI en casa concede menos que en Europa | protección |
| 12 | Remates OFI Menos 14,5 | 1,65 | 9 / 7 ✓ | 3 de 6 | +2,4 | 57 % | igual que la 8 | sencilla 1,50–1,99 |

**A evitar**

- **OFI gana @1,70 / hándicaps de OFI:** OFI ganó 4 de 10 y Volos, aunque no gana, empata o pierde por poco.
- **Córners de Volos Más 2,5/3,5:** Volos saca 2,7; la regularidad del lado OFI sale de Europa.
- **Faltas total Más 30,5:** no cumple (4 y 6 de 10) y árbitro sin muestra.
- **Ambos marcan Sí @1,98:** OFI 3 de 10.
- Jugadores: sin once.

**Guion**

**Confirmo** el guion de la nota (OFI domina leve, cerrado; más córners de OFI; OFI no pierde; goles Menos 3,5) y **añado** tarjetas: Volos es el equipo más tarjeteado.
Predicciones: `mas_corners local` · `no_pierde local` · `goles_menos 3.5` · `tarjetas_mas_que 3.5` · `mas_tarjetas visitante` · `mas_remates local`.

_Detalle: `agentes/ofi-creta-volos-nfc_*.md`_

## 99:99 · Real Sociedad – Real Madrid (España LaLiga) · puntos de selección 4

**Mejores líneas**

**Protección (< 1,50)**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|
| Goles Más 2,5 | 1,30 | 7 / 10 (4 de 6) ✓ | +1,6 | 76 % | + previa, + esperado 4,05, + defensas | ★ goles Más |
| Ambos marcan Sí | 1,44 | 8 / 8 (4 de 6) ✓ | — | 67 % | + Sociedad 27 goles en contra | — |
| Tarjetas Más 3,5 | 1,47 | 7 / 7 (3 de 5) ✓ | +1,2 | 66 % | + árbitro (70 %), decisivo | — |
| Sociedad tarjetas Más 1,5 | 1,34 | 7 / 8 (3 de 5) ✓ | +1,1 | 74 % | + presión de Sociedad | — |
| Mbappé tiros al arco 2+ | 1,44 | 8 de 10 ✓ (titular en ambas fuentes) | +0,8 | (inflada) | + Sociedad concede 4,4 al arco | ★ |
| Remates total Más 26,5 | 1,29 | 7 / 8 (3 de 6) ✓ | +3,3 | 74 % | + modelo 30,6 | — |
| Madrid tiros al arco Menos 8,5 | 1,33 | 10 / 7 (4 de 6) ✓ | +2,2 | 72 % | − modelo 7,0 (por debajo); Madrid con bajas | — |
| Madrid córners Menos 7,5 | 1,36 | 10 / 7 (3 de 6) ✓ | +2,0 | 69 % | − Madrid domina (esperado 5,45) | — |
| Sociedad fueras Menos 2,5 | 1,23 | 10 / 7 (6 de 6) ✓ | +1,1 | 78 % | = | — |
| Madrid gana | 1,42 | 4 / 9 de 10 (5 de 6) | — | 71 % | + modelo y precio | — |

**Sencillas 1,50–1,99**
| Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|
| Córners Menos 11,5 | 1,52 | 7 / 7 (2 de 6) ✓ | +2,0 | 62 % | − directos 14,0 |
| Tarjetas Más 4,5 | 1,95 | 4 / 3 (3 de 5) no | +0,2 | 50 % | + árbitro 65 %, decisivo, Sociedad subiendo |
| Madrid tiros al arco Más 5,5 | 1,36 | 3 / 9 (4 de 6) | +0,8 | 70 % | no cumple por Sociedad (3 de 10) |

Ninguna ≥ 2,00 reúne regularidad y contexto.

**A evitar**

- **Tarjetas Menos 5,5 @1,42 y Menos 6,5 @1,22**: cumplen la ficha, pero el árbitro pasa de 5,5 en 60 % de su muestra y 6,4 en los últimos 10 (contexto manda).
- **Faltas Menos** (23,5 @1,82; Madrid 10,5 @1,70): no cumplen y el árbitro pita 28 faltas en LaLiga esta temporada.
- **Córners total Más 10,5 @1,88 y Menos 10,5 @1,85**: ni regularidad ni dirección clara (ficha 9,45; directos 14,0).
- **Goles Más 3,5 @1,75**: 4 y 5 de 10, solo directos 3 de 6.
- **Sociedad Más 3,5 córners @1,52 / Madrid Más 4,5 @1,30**: Sociedad no genera.
- **Atajadas del portero de Sociedad** hasta confirmar quién juega (Remiro 1 de 6).
- **Saques de banda**: el modelo (39,7) y la ficha (34,25) discrepan.

**Guion**

Se **confirma** el de la nota (domina visitante, ritmo abierto, goles Más 1,5, más remates visitante, tarjetas Más 3,5, no pierde Madrid) y se afina:
`{"tipo":"goles_mas","linea":2.5}`, `{"tipo":"ambos_marcan","lado":"si"}`, `{"tipo":"mas_corners","equipo":"visitante"}`, `{"tipo":"tarjetas_mas_que","linea":4.5}`, `{"tipo":"jugador_al_arco","jugador":"Kylian Mbappé","linea":2}`.

Detalle por mercado: `agentes/real-sociedad-real-madrid_corners.md`, `_partido.md`, `_goles-resultado.md`, `_tarjetas.md`, `_jugadores.md`.

_Detalle: `agentes/real-sociedad-real-madrid_*.md`_

## 99:99 · Falkirk – Motherwell FC (Escocia Premiership) · puntos de selección 4

**Mejores líneas**

★ = foco del historial del usuario. «L/V» = X de 10 del local / visitante. EV = p modelo × cuota − 1 (informativo).

**Protección (< 1,50)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto a favor / en contra |
|---|---|---|---|---|---|---|---|
| 1 | ★ Tiros al arco total Más 7,5 | 1,32 | 10 / 8 (3 de 5) | +3,0 | 73 % | −3,1 % | + los dos conceden 5,8; − directos 7,0 de media |
| 2 | Resultado 1X (Falkirk o empate) | 1,44 | 8 / 8 (5 de 5) | — | 67 % | −3,0 % | + Falkirk 4 de 5 en casa, invicto 7 en casa vs Motherwell; Motherwell 0 victorias fuera |
| 3 | ★ Motherwell tiros al arco Más 3,5 | 1,42 | 8 / 8 (3 de 5) | +1,8 | 67 % | −4,8 % | + más pelota, Falkirk concede 5,8; − Falkirk se encierra (remates bloqueados) |
| 4 | Motherwell córners Más 3,5 | 1,29 | 9 / 8 (3 de 5) | +2,9 | 73 % | −5,8 % | + 50,7 % de posesión, Falkirk concede 8,2 en casa |
| 5 | ★ Goles Más 1,5 | 1,24 | 9 / 9 (2 de 5) | +1,4 | 79 % | −1,8 % | + Falkirk en casa 4 de 5 con 3+; − directos 2 de 5 |
| 6 | Goles Menos 3,5 | 1,47 | 9 / 7 (4 de 5) | +0,6 | 67 % | −2,2 % | + esperado 2,95, directos |
| 7 | ★ Tarjetas Menos 5,5 | 1,31 | 4 de 9 / 8 (3 de 5) — **no cumple** | +0,9 | 77 % | +1,2 % | + árbitro 85 % bajo 5,5; − Falkirk 6 amarillas en 2 visitas recientes, directos 5,2 |
| 8 | Falkirk marca (Más 0,5) | 1,22 | 10 / 8 (3 de 5) | +1,4 | 80 % | −2,4 % | + Motherwell concede 1,8 |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto |
|---|---|---|---|---|---|---|---|
| 9 | ★ Tiros al arco total Más 8,5 | 1,57 | 7 / 8 (3 de 5) | +1,9 | 61 % | −4,4 % | igual que la 1, un escalón más arriba |
| 10 | Motherwell córners Más 4,5 | 1,65 | 7 / 7 (3 de 5) | +1,9 | 58 % | −4,7 % | + Motherwell sacó 6,8 de visita |
| 11 | Motherwell goles Menos 1,5 | 1,60 | 7 / 7 (4 de 5) | +0,5 | 60 % | −4,2 % | + sin Said; Motherwell marcó ≥ 2 en 3 de 10 |
| 12 | ★ Tarjetas Menos 4,5 | 1,60 | 4 de 9 / 7 (2 de 5) — **no cumple** | −0,1 | 63 % | +1,2 % | + árbitro 80 %; − regularidad de Falkirk y directos |
| 13 | Remates total Más 25,5 | 1,50 | 7 / 7 (2 de 5) | +3,4 | 63 % | −5,1 % | + esperado 28,85; − directos 25,2 |

**≥ 2,00:** ninguna con respaldo completo. «Gana Falkirk» (2,35) se dio 7 y 6 de 10 (no cumple; p modelo 43 %, EV +0,9 %).

**A evitar**

- **Ambos marcan Sí (1,57):** 7 y 5 de 10, directos 2 de 5.
- **Falkirk remates Menos 16,5 (1,28):** cumple 9/7, pero choca con «Falkirk necesita ganar» y con un Motherwell que concede 15,9.
- **Tarjetas Más 3,5 (1,65):** directos y Falkirk a favor, pero el árbitro solo pasó de 3,5 en 45 % y Motherwell 4 de 10.
- **Córners total Más 9,5+ / Menos 10,5–:** sin regularidad (5–6 de 10) y directos 7,6 contra esperado 11,45: el total está partido.
- **Gana Motherwell (2,90):** 2 y 2 de 10, 0 de 5 directos.

**Guion**

La nota decía «domina el local, ritmo abierto». **Corrección:** Falkirk gana o empata, pero **sin dominar la pelota**: Motherwell tendrá más posesión, más córners y más remates; ritmo medio (2–3 goles).
Predicciones comprobables: `no_pierde local` · `goles_mas 1.5` · `goles_menos 3.5` · `tarjetas_menos_que 5.5` · `mas_corners visitante` · `corners_mas 8.5` · `al_arco_mas 7.5` · `mas_remates visitante`.

_Detalle: `agentes/falkirk-motherwell-fc_*.md`_

## 99:99 · Heart of Midlothian FC – Aberdeen FC (Escocia Premiership) · puntos de selección 4

**Mejores líneas**

★ = foco del historial del usuario.

**Protección (< 1,50)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto a favor / en contra |
|---|---|---|---|---|---|---|---|
| 1 | ★ Goles Más 1,5 | 1,19 | 10 / 7 (2 de 5) | +2,4 | 82 % | −2,5 % | + forma (4,7 goles en partidos de Hearts); − directos 1,4 |
| 2 | Aberdeen córners Más 2,5 | 1,30 | 9 / 8 (5 de 5) | +2,9 | 79 % | +2,5 % | + 23,2 centros; Hearts necesita ganar y Aberdeen empuja si va abajo |
| 3 | Resultado 12 (no empate) | 1,22 | 9 / 9 (4 de 5) | — | 80 % | −2,1 % | + empates 1 de 10 en cada uno; − directos con un 0-0 |
| 4 | Córners total Más 8,5 | 1,31 | 7 / 8 (3 de 5) | +2,1 | 73 % | −5,0 % | + esperado 10,65; − directos 8,6 |
| 5 | Hearts remates Menos 19,5 | 1,40 | 8 / 7 (3 de 5) | +3,6 | 67 % | −6,0 % | + Hearts hace 16,0 (14,4 en casa); − Aberdeen fuera concede 19,0 |
| 6 | Hearts marca (Más 0,5) | 1,11 | 9 / 9 (3 de 5) | +1,4 | 89 % | −0,9 % | + Braga en racha |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto |
|---|---|---|---|---|---|---|---|
| 7 | Remates total Más 25,5 | 1,57 | 8 / 8 (2 de 5) | +4,5 | 61 % | −4,5 % | + esperado 30,05; − directos 24,6 |
| 8 | Aberdeen remates Más 8,5 | 1,60 | 9 / 10 (2 de 5) | +5,7 | 59 % | −5,0 % | + Nisbet 3,7 remates; 12,6 fuera |
| 9 | Hearts goles Menos 2,5 | 1,50 | 8 / 7 (5 de 5) | +0,6 | 64 % | −3,7 % | + directos; − Hearts hizo 8 a Dundee |
| 10 | Hearts tiros al arco Menos 6,5 | 1,62 | 8 / 8 (4 de 5) | +1,4 | 60 % | −3,4 % | + previa: defensa que menos concede; directos 5,6 total |
| 11 | ★ (contexto) Tarjetas Más 3,5 | 1,50 | 9 / 4 (4 de 5) — **no cumple** | +1,1 | 67 % | +0,1 % | + árbitro 57 %, directos 6,0, faltas 25,9; − Aberdeen 4 de 10, árbitro n 7 |
| 12 | Gana Hearts | 1,57 | 3 / 6 (2 de 5) — **no cumple** | — | 65 % | +1,9 % | + tabla, 3-1 a Celtic, invicto en casa vs Aberdeen; − muestra 3 de 10 |
| 13 | Nisbet remates 3+ (jugador) | 1,95 | 8 de 10 | +1,2 | (inflada) | — | + titular en los dos onces, 9 de 10 de Aberdeen con 8,5+ remates |

**≥ 2,00:** Remates total Más 27,5 a 2,05 (8 y 8 de 10, D 1 de 5) y Aberdeen remates Más 9,5 a 2,00 (9 y 8 de 10, D 2 de 5): «buena cuota» con regularidad pero con los directos en contra.

**A evitar**

- **Tiros al arco total Más 7,5 (1,37) y 8,5:** cumplen 8/8 pero **0 de 5 directos** y la previa dice que Hearts concede poco al arco.
- **Ambos marcan Sí (1,60) y goles Más 2,5 (1,57):** directos 1 de 5.
- **Tarjetas Menos 4,5/5,5:** árbitro de extremos (43 % con 6+), directos 6,0.
- **Aberdeen córners Más 3,5+ por la p del modelo:** alerta del modelo; si se juega, que sea por regularidad (9/7).
- **Gana Aberdeen (5,70) / X2 (2,45):** sin respaldo de contexto.

**Guion**

Nota: «domina local, ritmo cerrado; gana local; más remates local». **Se mantiene** «gana Hearts» y «Hearts remata más»; **se matiza el ritmo**: medio, con muchos remates (30) pero pocos al arco y goles entre 2 y 3.
Predicciones comprobables: `gana local` · `mas_remates local` · `remates_mas 25.5` · `goles_mas 1.5` · `goles_equipo_menos local 2.5` · `corners_equipo_mas visitante 2.5` · `tarjetas_mas_que 3.5`.

_Detalle: `agentes/heart-of-midlothian-fc-aberdeen-fc_*.md`_

## 99:99 · Rangers FC – Dundee United FC (Escocia Premiership) · puntos de selección 4

**Mejores líneas**

| # | Tipo | Mercado / línea | Cuota | X de 10 L / V (D) | Colchón | p modelo | Contexto | Foco |
|---|---|---|---|---|---|---|---|---|
| 1 | protección | Tiros al arco total Más 8,5 | 1,20 | 9 / 10 (6 de 6) ✓ | +3,3 | 80 % | + los dos tiran | ★ tiros al arco Más |
| 2 | protección | Goles total Menos 5,5 | 1,23 | 10 / 9 (5 de 6) ✓ | +2,2 | 80 % | + | |
| 3 | protección | Córners total Más 8,5 | 1,17 | 8 / 10 (5 de 6) ✓ | +4,45 | 82 % | + Rangers concede poco pero saca 7,5 | |
| 4 | protección | 1X (doble oportunidad) | 1,08 | 10 / 6 (6 de 6) | — | — | + Rangers líder | |
| 5 | protección | Tiros al arco Rangers Menos 10,5 | 1,18 | 9 / 10 (6 de 6) ✓ | +4,1 | 82 % | = | |
| 6 | sencilla | **Tiros al arco total Más 9,5** | 1,35 | 7 / 7 (5 de 6) ✓ | +2,3 | 71 % | + los dos tiran 7+ | ★ tiros al arco Más |
| 7 | sencilla | **Córners total Más 9,5** | 1,31 | 7 / 9 (4 de 6) ✓ | +3,5 | 73 % | + 12,95 esperados | |
| 8 | sencilla | Tarjetas total Más 2,5 | 1,37 | 8 / 8 (5 de 6) ✓ | +1,85 | 68 % | + árbitro supera 2,5 en ≈ 75 % | |
| 9 | sencilla | Remates total Más 28,5 | 1,30 | 8 / 8 (5 de 6) ✓ | +4,0 | 73 % | + Rangers 22 remates | |
| 10 | sencilla | Goles total Menos 4,5 | 1,52 | 9 / 8 (5 de 6) ✓ | +1,2 | 63 % | − Rangers marca fácil | |
| 11 | sencilla | Rangers goles Menos 3,5 | 1,47 | 9 / 9 (5 de 6) ✓ | +1,6 | 65 % | − | |
| 12 | ≥ 2,00 | Tiros al arco total Más 10,5 | 1,60 | 7 / 7 (4 de 6) ✓ | +1,3 | 59 % | + (no llega a 2,00; la más cercana con cumple) | ★ |

Líneas ≥ 2,00 con respaldo: ninguna (tiros al arco United Más 3,5 @1,90 tiene 6/9 de 10).

**A evitar**

- **Goles Más 2,5 @1,29 y Más 3,25 @1,57**: 7/6 y 5/4 de 10.
- **Rangers Más 19,5 remates @1,32** (5 y 5; directos 5 de 6): no cumple.
- **Tarjetas Más 3,5 @1,83**: el árbitro pasa de 3,5 en 40 %.
- **Córners por equipo con alerta del modelo** (todas); Rangers Más 7,5 y 8,5 (4 y 4; 4 y 3 de 10).
- **Resultado 2 @9,50 y X2 @4,00**: United 4 y 8 de 10.
- Ambos marcan No @2,25: directos 0 de 6.

**Guion**

- Se mantienen: Rangers gana, más remates, más córners y más tiros al arco del local.
- Añado: `{"tipo":"tiros_arco_mas","linea":9.5}`, `{"tipo":"corners_mas","linea":9.5}`, `{"tipo":"goles_menos","linea":4.5}`, `{"tipo":"tarjetas_mas","linea":2.5}`, `{"tipo":"ambos_marcan","valor":"si"}` (6 de 6 directos).

_Detalle: `agentes/rangers-fc-dundee-united-fc_*.md`_

## 99:99 · Remo PA – Corinthians SP (Brasil Brasileirao - Serie A) · puntos de selección 4

**Mejores líneas**

| # | Línea | Cuota | X de 10 L/V | Colchón | p modelo | Nota |
|---|---|---|---|---|---|---|
| 1 | **Remo tiros al arco Más 2,5** | 1,33 | 8 / 7 | +2,2 | 72 % | **foco**; casa 5 de 5 |
| 2 | **Remo tarjetas Más 2,5** | 1,85 | 7 / 7 | +0,8 | 51 % | árbitro + necesidad |
| 3 | **Goles Más 1,5** | 1,31 | 8 / 9 | +1,6 | 74 % | **foco**; directos 3/3 |
| 4 | **Remo tiros al arco Más 3,5** | 1,82 | 7 / 7 | +1,2 | 52 % | foco; vigilada |
| 5 | **Total tiros al arco Más 7,5** | 1,42 | 7 / 7 | +2,2 | 68 % | |
| 6 | **Córners total Menos 12,5** | 1,30 | 7 / 7 | +2,3 | 73 % | directos 3/3 |
| 7 | **Ambos marcan Sí** | 1,91 | 7 / 7 | — | 49 % | directos 0/3 |
| 8 | **Hugo Souza atajadas 3+** | 1,70 | 7 de 10 | +0,2 | — | once oficial |
| 9 | **Marcelo Rangel atajadas 3+** | 1,45 | 6 de 9 | — | — | lectura usuario |
| 10 | **Corinthians goles Menos 2,5** | 1,33 | 7 / 8 | +0,8 | 73 % | |
| 11 | Remo goles Más 0,5 | 1,67 | 8 / 7 | +0,8 | 56 % | |
**Protección (< 1,50):** 1, 3, 5, 6, 9, 10. **Sencillas 1,50–1,99:** 2, 4, 7, 8, 11. **≥ 2,00:** ninguna con respaldo.

**A evitar**

- **Resultado** (Remo @6,10; 1X @2,40): no cumplen.
- **Tarjetas Menos y total Más 4,5** sin respaldo conjunto; **1T tarjetas Más 1,5 @1,90** (3 y 6 de 10).
- **Córners Más 9,5–10,5** (5 y 6 de 10 o menos) y córners de Remo Más 4,5+.
- **Corinthians tiros al arco Menos de equipo + Remo al arco Más:** una sola de «Menos de un equipo».

**Guion**

La nota dice domina visitante, ritmo abierto, tarjetas > 3,5, córners > 8,5, más remates Corinthians. Se **confirma** tarjetas y goles Más; se **matiza** córners (el esperado 10,2 está pegado a la línea; 8,5 se da en 7 y 6 de 10) y remates (Corinthians 15,85 contra Remo 13,55 pero con baja en la racha). **Añadidas:** Remo con 3+ tiros al arco; Rangel 3+ atajadas; goles ≥ 2.

_Detalle: `agentes/remo-pa-corinthians-sp_*.md`_

## 99:99 · St Johnstone FC – St Mirren FC (Escocia Premiership) · puntos de selección 3

**Mejores líneas**

| # | Línea | Cuota | L / V (X de 10) | D | Colchón | p modelo | Contexto a favor / en contra | Foco usuario |
|---|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Remates St Mirren Más 9,5 | 1,38 | 9 / 7 ✓ | 4 de 6 | +3,7 | 69 % | + St Johnstone concede 16 y cede la pelota / − St Mirren sin Agrafiotis | — |
| 2 | Tarjetas Más 2,5 | 1,30 | 8 / 8 ✓ | 6 de 6 | +1,9 | 74 % | + St Mirren más amonestado, árbitro ≤ 2 solo 20 % / − racha baja de los dos | — |
| 3 | Goles Más 1,5 | 1,23 | 8 / 8 ✓ | 3 de 6 | +1,7 | 79 % | + esperado 3,2, tendencia al alza / − directos 3 de 6 | goles Más ★ |
| 4 | Tiros al arco Más 6,5 | 1,22 | 9 / 8 ✓ | 4 de 6 | +3,2 | 79 % | + defensas porosas / − directos 7,2 de media | tiros al arco Más ★ |
| 5 | Remates Más 22,5 | 1,37 | 9 / 8 ✓ | 1 de 6 | +4,2 | 70 % | + series y necesidad local / − directos 20,0 | — |
| 6 | Córners Menos 12,5 | 1,36 | 6 / 10 | 6 de 6 | +1,6 | 70 % | + directos 7,8, centros < 20 / − St Johnstone 6 de 10 | — |
| 7 | St Johnstone marca (Más 0,5) | 1,18 | 8 / 10 ✓ | 4 de 6 | +1,6 | 83 % | + St Mirren encajó 10 de 10, Campbell / − | goles ★ |
| 8 | Remates 1+ Calvin Ramsay | 1,22 | 8 de 10 ✓ | — | +0,6 | (inflada) | + titular en las dos fuentes, 86 min / − once no oficial | jugador |
| **Sencillas 1,50–1,99** |
| 9 | Tarjetas Menos 4,5 | 1,57 | 7 / 5 | 6 de 6 | +0,1 | 61 % | + árbitro > 4,5 solo 35 %, directos / − St Mirren muy amonestado; no cumple | tarjetas Menos ★ |
| 10 | Tarjetas Más 3,5 | 1,67 | 7 / 7 ✓ | 1 de 6 | +0,9 | 57 % | + árbitro 70 % / − directos y racha reciente | — |
| 11 | Goles Más 2,25 (asiática) | 1,50 | 6 / 6 | 2 de 6 | +0,9 | 64 % | + esperado 3,2 / − no cumple; con 2 goles devuelve media | goles Más ★ |
| 12 | Remates Más 23,5 | 1,53 | 8 / 7 ✓ | 1 de 6 | +3,2 | 62 % | igual que la 5, más exigente | — |
| **≥ 2,00:** ninguna con respaldo (Más 25,5 remates @2,00 5/7 y córners Más 11 @2,27 sin regularidad) |

**A evitar**

- **Córners St Johnstone Más** (cualquier escalón): saca 3,7 y llega a 4+ solo 4 de 10; el precio lo favorece contra los datos.
- **Tarjetas Más 4,5 @2,32 / remates Más 25,5+**: sin regularidad y con directos 0 de 6.
- **Ambos marcan Sí @1,60**: St Mirren 5 de 10, directos 2 de 6.
- **1X @1,32 como «segura»**: cumple en la forma pero St Mirren ganó 4 de los 6 directos.
- **Tiros al arco St Mirren Menos 5,5** como pata de combinada: «Menos de un equipo» cae cuando el guion se invierte (lección BB).
- Jugadores de St Johnstone en duda (Fowler, Steven, Stanton, Chalmers) hasta el once oficial.

**Guion**

- `domina: local` → **corregido a «sin dominador claro»**: St Johnstone favorito en precio y en pegada, St Mirren con la pelota y el volumen de remates.
- `ritmo: abierto` → se confirma.
- Predicciones: `mas_remates local` se mantiene con confianza baja (ficha 13,55 contra 13,2; modelo 14,0 contra 11,4); `tarjetas_mas_que 3.5` → **se corrige a 2,5** (+ banda Menos 4,5); `goles_mas 1.5` se confirma. Nuevas: `remates_mas 22.5`, `remates_equipo_mas visitante 9.5`, `corners_menos 12.5`, `mas_corners visitante`, `marca local`, Ramsay remates 1+.

_Detalle: `agentes/st-johnstone-fc-st-mirren-fc_*.md`_

## 99:99 · Athletico PR – Sao Paulo SP (Brasil Brasileirao - Serie A) · puntos de selección 3

**Mejores líneas**

L / V = regularidad (local / visitante). Ninguna línea de estadística de Athletico alcanza n 7; solo goles. ★ = foco del usuario.

**Protección (< 1,50)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Goles total ★ | Más 1,5 | 1,27 | 8 / 7 (5 de 6) cumple | +0,95 | 76 % | + 5 de 5 en Série A de Athletico |
| Ambos con 1+ tarjeta | Sí | 1,21 | por mí: 6 de 6 / 10 de 10 | — | — | + árbitro 75 % > 3,5 |
| Doble oportunidad | 12 | 1,19 | 8 / 7 (5 de 6) cumple | — | 82 % | = ambos no se parecen en empates (2 y 3 de 10) |
| Goles total | Menos 3,5 | 1,40 | 8 / 8 (6 de 6) cumple | +1,05 | 70 % | − Série A de Athletico 3,6 de media; 3 de 5 ≤ 3 |
| Athletico goles | Menos 2,5 | 1,47 | 9 / 9 (6 de 6) cumple | +1,35 | 66 % | − mezcla con Copa Paraná |
| Tiros al arco Athletico | Menos 7,5 | 1,33 | 4/5 / 9/10 (6 de 6) | +3,15 | 74 % | n 5 |
| Córners total | Más 7,5 | 1,17 | 4/6 / 8/10 (4 de 6) | +3,4 | 82 % | directos 7,8 → justo |
| Mycael atajadas | 2+ | 1,21 | 4 de 5 (por mí) | — | (no se usa) | + rival 4,8 al arco de visita |

**Sencillas (1,50–1,99)**
| Mercado | Línea | Cuota | L / V (D) | Colchón | p modelo | Contexto |
|---|---|---|---|---|---|---|
| Tarjetas total | Más 4,5 | 1,87 | 4/6 / 5/10 (4 de 6) | +1,1 | 50 % | + árbitro, faltas 27,4 |
| Córners total | Menos 11,5 | 1,53 | 4/6 / 4/10 (6 de 6) | +0,57 | 62 % | + directos 7,8 |
| Tiros al arco total | Menos 10,5 | 1,55 | 4/5 / 7/10 (5 de 6) | +1,55 | 62 % | n 5 |
| São Paulo goles | Más 0,5 | 1,83 | 7 / 7 (5 de 6) cumple | +0,8 | 50 % | + marcó en 7 de 10 |
| Goles total ★ | Más 2,5 | 1,80 | 5 / 4 (4 de 6) | −0,05 | 52 % | + Série A 4 de 5; − ficha |
| Mycael atajadas | 3+ | 1,70 | 3 de 5 (por mí) | — | (no se usa) | precio cercano a lo justo |

**≥ 2,00:** Ambos marcan Sí @2,05 (5/10 · 6/10 · directos 5 de 6, p 45 %); Rafael atajadas 4+ @1,67 (3 de 8) no se recomienda.

**A evitar**

- **Athletico 1 @1,40 y 1X @1,09:** 4 derrotas en 5 de Série A; regularidad 3/10 y 5/10.
- **Rafael atajadas 3+ @1,26** (50 % en 8 partidos) y todo jugador de São Paulo que figure en una sola fuente (Calleri, Lucca Marques, Bobadilla).
- **Córners de Athletico Más 4,5–7,5 y São Paulo Más 4,5–5,5:** alerta del modelo (≥ 15 pts del mercado).
- **Tarjetas Menos 4,5 @1,88:** va contra el árbitro.

**Guion**

- **Corrijo:** goles Menos 3,5 sigue como medición, pero el partido de Série A de Athletico dice 3,6 de media → añado `goles_mas 1.5` (Más 2,5 como línea de medición del contexto «necesita ganar»).
- **Corrijo:** tarjetas Más 3,5 no existe en Betano → `tarjetas_mas_que 4.5`.
- **Mantengo:** córners total Más 7,5; **añado** Menos 11,5; remates total Menos 28,5; Mycael atajadas 2+.

_Detalle: `agentes/athletico-pr-sao-paulo-sp_*.md`_

## 99:99 · Deportivo Toluca FC – Cruz Azul (México Liga MX) · puntos de selección 3

**Mejores líneas**

| # | Línea | Cuota | L / V (X de 10) | D | Colchón | p modelo | Contexto a favor / en contra | Foco usuario |
|---|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Goles Más 1,5 | 1,18 | 10 / 9 ✓ | 5 de 6 | +2,3 | 83 % | + esperado 3,8, ambos marcan / − liguilla, racha a la baja | goles Más ★ |
| 2 | Córners Más 8,5 | 1,26 | 9 / 8 ✓ | 5 de 6 | +3,1 | 77 % | + Toluca 61 % y centros / − directos 9,7 | — |
| 3 | Tiros al arco Cruz Azul Más 3,5 | 1,36 | 9 / 9 ✓ | 6 de 6 | +2,8 | 69 % | + xGOT 1,9, Toluca concede 6,5 / − once incierto | tiros al arco Más ★ |
| 4 | Ambos marcan Sí | 1,45 | 7 / 7 ✓ | 5 de 6 | — | 66 % | + los dos marcan, directos / − liguilla cerrada | — |
| 5 | Córners Menos 13,5 | 1,22 | 7 / 8 ✓ | 6 de 6 | +1,9 | 78 % | + directos 9,7 / − esperado 11,65 | — |
| 6 | Córners Cruz Azul Más 3,5 | 1,38 | 8 / 9 ✓ | 5 de 6 | +1,6 | 71 % | + estilo / − Toluca posee | — |
| 7 | Goles Toluca Menos 2,5 | 1,30 | 8 / 8 ✓ | 5 de 6 | +0,8 | 75 % | + defensa del rival / − | — |
| 8 | Cruz Azul marca (Más 0,5) | 1,25 | 8 / 9 ✓ | 6 de 6 | +1,6 | 78 % | + 2,7 goles a favor / − | goles ★ |
| 9 | Helinho tiros al arco 1+ | 1,16 | 9 de 9 ✓ | — | +1,1 | (inflada) | + titular en las dos fuentes, 5 goles y 6 asistencias en 9 / − | jugador |
| **Sencillas 1,50–1,99** |
| 10 | Tiros al arco total Más 9,5 | 1,65 | 9 / 7 ✓ | 4 de 6 | +2,5 | 57 % | + esperado 12,0 / − sin directos fuertes | tiros al arco Más ★ |
| 11 | Tiros al arco Cruz Azul Más 4,5 | 1,80 | 8 / 8 ✓ | 5 de 6 | +1,8 | 51 % | igual que la 3, más exigente | tiros al arco Más ★ |
| 12 | Toluca X2 (doble oportunidad) | 1,70 | 8 / 9 ✓ | 6 de 6 | — | 55 % | + forma de Cruz Azul, directos 4 empates / − precio favorece Toluca | — |
| 13 | Remates Cruz Azul Más 13,5 | 1,67 | 7 / 9 ✓ | 3 de 6 | +2,6 | 54 % | + / − | — |
| 14 | Goles Más 2,5 | 1,55 | 6 / 9 | 3 de 6 | +1,3 | 63 % | + esperado 3,8 / − no cumple | goles Más ★ |
| **≥ 2,00:** Ambos marcan No @2,62 y 1 @2,18 sin respaldo; Remates Cruz Azul Más 14,5 @2,05 (7/9) es la única con cumple. |

**A evitar**

- **Toluca gana @2,18**: Toluca solo ganó 2 de 10 y 0 de 6 directos; es lectura del precio.
- **Tarjetas Menos 4,5 @1,93** y **Más 5,5+**: esperado 5,6 contra árbitro moderado; no hay 3,5 en Betano.
- **Córners Más 10,5 / 11** (directos 9,7; Toluca 7 de 10 pero Cruz Azul 3).
- **Cualquier línea de jugador con titularidad 0,5** hasta el once oficial (Montaño, Viñas, Paulinho, Palavecino, Angulo).
- **Remates Toluca Más 16,5+**: 7 de 10 propio pero 2 de 10 lo concedido por Cruz Azul.

**Guion**

- `domina: parejo`, `ritmo: abierto` → se confirma con reservas: en liguilla el 1T suele ser cerrado y el ritmo depende de ida/vuelta (sin leer).
- Predicciones: `goles_mas 1.5` ✓; `corners_mas 8.5` ✓.
- Nuevas: `ambos_marcan sí`, `al_arco_equipo_mas visitante 3.5`, `al_arco_mas 9.5`, `mas_corners local`, `no_pierde visitante`, Helinho tiros al arco 1+.

_Detalle: `agentes/deportivo-toluca-fc-cruz-azul_*.md`_

## 99:99 · FC Slovan Liberec – FC Banik Ostrava (República Checa 1. liga) · puntos de selección 2

**Mejores líneas**

| # | Línea | Cuota | L / V | D | Colchón | p modelo | Contexto a favor / en contra | Foco usuario |
|---|---|---|---|---|---|---|---|---|
| **Protección (< 1,50)** |
| 1 | Tiros al arco Liberec Más 4,5 | 1,35 | 7 / 6 | 4 de 6 | +1,1 | 72 % | + dominio, Ostrava concede 5,4 / − sin Krollis; 6 de 10 en lo concedido | tiros al arco Más ★ |
| 2 | Tiros al arco Liberec Más 3,5 | 1,15 | 9 / 9 ✓ | 4 de 6 | +2,1 | 85 % | igual, más segura | tiros al arco Más ★ |
| 3 | Tarjetas Más 2,5 | 1,22 | 8 / 9 de 9 ✓ | 6 de 6 | +1,7 | 80 % | + directos 6,3, rojas del árbitro | — |
| 4 | Córners Más 8,5 | 1,36 | 9 / 8 ✓ | 5 de 6 | +2,3 | 69 % | + 26 centros de Liberec, directos 11,8 | — |
| 5 | Remates Ostrava Más 7,5 | 1,23 | 7 de 8 / 8 de 8 ✓ | 6 de 6 | +4,8 | 76 % | + Ostrava remata 14,1 / − Liberec concede poco (10,5) | — |
| 6 | Goles Liberec Menos 2,5 | 1,50 | 8 / 8 ✓ | 5 de 6 | +1,0 | 63 % | + esperado 1,5, sin Krollis / − Ostrava concede 1,6 | — |
| 7 | Gana Liberec (1) | 1,47 | 6 / 5 | 3 de 6 | — | 69 % | + tabla, racha, necesidad, bajas largas del rival / − no cumple | — |
| 8 | Goles Más 1,5 | 1,21 | 6 / 8 | 4 de 6 | +0,9 | 81 % | + partidos al alza / − Liberec 6 de 10 | goles Más ★ |
| 9 | Córners Ostrava Más 2,5 | 1,32 | 9 / 8 ✓ | 6 de 6 | +1,9 | 77 % | + Liberec concede 4,3 / − dominio de Liberec | — |
| **Sencillas 1,50–1,99** |
| 10 | Tarjetas Más 3,5 | 1,52 | 6 / 6 de 9 | 6 de 6 | +0,7 | 64 % | + directos, árbitro 65 %, rojas / − no cumple | — |
| 11 | Goles Menos 3,5 | 1,53 | 8 / 6 | 4 de 6 | +1,1 | 63 % | + esperado 2,45, Liberec 11 encajados / − partidos al alza | — |
| 12 | Faltas Menos 24,5 | 1,95 | 5 de 9 / 7 | 3 de 6 | +2,0 | 47 % | + esperado 22,5, árbitro 22,6 / − serie floja, p < precio | faltas Menos ★ |
| **≥ 2,00** |
| 13 | Ambos marcan No | 2,02 | 7 / 4 | 4 de 6 | — | 46 % | + Liberec deja el arco en cero / − Ostrava 4 de 10 | — |
| 14 | Tarjetas Más 4,5 | 2,02 | 3 / 4 de 9 | 5 de 6 | −0,3 | 47 % | + directos / − series y árbitro 35 % | — |

**A evitar**

- **Tarjetas Menos** (4,5 / 5,5): directos 1 y 2 de 6, árbitro con 0,50 rojas por partido.
- **Córners Liberec Más 6,5+** y **Ostrava Más 3,5+ como argumento del modelo**: alerta del modelo (se aleja ~10 pts del mercado); Liberec Más 6,5 @1,95 solo 6/3.
- **Goles Más 2,5 / 2,75**: esperado 2,45 y Liberec 4 de 10.
- **Remates Liberec Más 16,5+**: 5 de 8 / 2 de 8.
- **Ostrava gana / X2**: 2 de 10 victorias, bajas largas.
- Jugadores en duda: Kusej, Buzek, Kohut, Boula.

**Guion**

- `domina: local`, `ritmo: abierto` → domina local **confirmado**; ritmo: «dominio con pocos goles» (2,45 esperados) más que abierto.
- `gana local` ✓, `mas_remates local` ✓, `mas_corners local` ✓ (con alerta del modelo en córners por equipo), `goles_mas 1.5` ✓.
- Nuevas: `corners_mas 8.5`, `al_arco_equipo_mas local 4.5`, `tarjetas_mas_que 3.5`, `mas_tarjetas visitante`, `goles_menos 3.5`, `faltas_menos 24.5`, Masek tiros al arco 1+.

_Detalle: `agentes/fc-slovan-liberec-fc-banik-ostrava_*.md`_

## 99:99 · Kilmarnock FC – Hibernian FC (Escocia Premiership) · puntos de selección 1

**Mejores líneas**

★ = foco del historial del usuario.

**Protección (< 1,50)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto |
|---|---|---|---|---|---|---|---|
| 1 | ★ Goles Más 1,5 | 1,21 | 8 / 9 (4 de 6) | +1,6 | 80 % | −2,7 % | + defensas flojas; ritmo abierto |
| 2 | ★ Goles Más 2,25 | 1,47 | 7 / 7 (3 de 6) | +0,9 | 66 % | −2,7 % | + xGA Kilmarnock 2,03, directos 2,5 |
| 3 | Kilmarnock córners Más 3,5 | 1,38 | 7 / 7 (6 de 6) | +2,5 | 70 % | −3,9 % | + 7,8 en casa, Hibernian concede 5,9 |
| 4 | Kilmarnock tiros al arco Más 2,5 | 1,20 | 8 / 8 (3 de 6) | +2,1 | 80 % | −3,5 % | + 5,2 en casa; − Hibernian concede 4,5 |
| 5 | Kilmarnock remates Más 10,5 | 1,37 | 7 / 7 (3 de 6) | +2,7 | 68 % | −6,2 % | + 15,8 en casa |
| 6 | ★ Tarjetas Menos 5,5 | 1,36 | 8 / 8 (4 de 6) | +1,4 | 70 % | −4,7 % | + árbitro 75 % bajo 5,5; − 35 amarillas de Kilmarnock |
| 7 | Hibernian marca (Más 0,5) | 1,18 | 9 / 7 (5 de 6) | +1,1 | 83 % | −2,5 % | + Kilmarnock concede 2,0 |
| 8 | 12 (no empate) | 1,28 | 8 / 8 (4 de 6) | — | 76 % | −3,1 % | + empates 2 y 2 de 10 |

**Sencillas (1,50–1,99)**
| # | Línea | Cuota | L / V (D) | Colchón | p modelo | EV | Contexto |
|---|---|---|---|---|---|---|---|
| 9 | ★ Goles Más 2,5 | 1,65 | 7 / 7 (3 de 6) | +0,7 | 59 % | −3,4 % | igual que la 2 |
| 10 | Kilmarnock córners Más 4,5 | 1,82 | 7 / 7 (5 de 6) | +1,6 | 53 % | −2,7 % | + directos y casa |
| 11 | Tiros al arco total Menos 9,5 | 1,70 | 6 / 8 (4 de 6) — **no cumple** | +0,5 | 56 % | −5,4 % | + precisión 24 % de Hibernian |
| 12 | Tarjetas Más 3,5 | 1,55 | 5 / 8 (4 de 6) — **no cumple** | +0,6 | 62 % | −3,7 % | + árbitro 75 %, nota de 35 amarillas |

**≥ 2,00:** ninguna con respaldo completo; Gana Hibernian 2,20 (5 y 3 de 10, p 45 %, EV −1,9 %).

**A evitar**

- **Ambos marcan Sí (1,53):** 7/6, directos 3 de 6: sin «cumple».
- **Córners total Más 9,5+ y Menos 10,5:** Kilmarnock/Hibernian divididos (7/4 y 4/6) y directos 12,8.
- **Hibernian córners Más 3,5 y 4,5:** 6 y 7 de 10; hace 4,2 fuera.
- **Tiros al arco total Más 7,5 (1,37):** 9/5 y directos 8,2 (cumple solo el local).
- **Kilmarnock gana (3,15):** 3 y 5 de 10, directos 1 de 6.

**Guion**

Nota: «parejo, ritmo abierto; goles Más 1,5 y tarjetas Más 3,5». **Se mantiene** goles Más 1,5; **se añade** que Kilmarnock tendrá más córners y tiros en casa; tarjetas Más 3,5 queda sin respaldo de regularidad (se sustituye por «menos que 5,5»).
Predicciones comprobables: `goles_mas 1.5` · `goles_mas 2.25` · `mas_corners local` · `al_arco_equipo_mas local 2.5` · `tarjetas_menos_que 5.5`.

_Detalle: `agentes/kilmarnock-fc-hibernian-fc_*.md`_
