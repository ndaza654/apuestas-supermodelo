# Lectura de partido — Everton FC - Fulham (Inglaterra Premier League, 2026-12-06 09:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_everton-fc-fulham.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_everton-fc-fulham.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco Fulham Más 2.5; saques de meta Fulham Menos 9.5; remates Everton FC Menos 16.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 3, remates 3, fueras de juego 2, saques de meta 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Everton FC 45.6 % / Fulham 55.9 %; remates a favor 12.4/11.6; al arco 4.3/4.5; xG 1.33/1.33. Guion repo: domina parejo, ritmo cerrado. | Fulham con más pelota (55.9 % contra 45.6 % de Everton) pero poco remate propio (11.6) y Everton concede 17.6 remates (muchos). Everton 12.4 remates, 4.3 al arco; xG 1.33 ambos. Guion: «domina parejo, ritmo cerrado». A favor de Fulham Más (sobre todo por lo que Everton concede) y de Everton Menos. |
| R2 | Necesidad de ganar / empate / rotación | Premier League, Ronda 14. Tabla: «Premier League 26/27»: Everton FC 13.º (17 pts, 13 PJ, GF 14 GC 17) · Fulham 16.º (12 pts, 13 PJ, GF 13 GC 16). Derbi: no; decisivo: no. | Posiciones 13.º y 16.º sin urgencia extrema; sin rotación anunciada (sin onces). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Everton FC 17.6 / Fulham 12.5; al arco concedidos 4.9 / 3.4. Esperado de remates: Everton FC 12.45, Fulham 14.6, total 27.05; al arco total 8.55. | Everton concede 17.6 remates y 4.9 al arco (el más permeable); Fulham concede 12.5 y 3.4. Fulham no necesita encerrarse: a favor de Fulham al arco Más 2.5 y remates Más; en contra del «Menos» de Everton solo por el rival débil atrás. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina parejo). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Inglaterra Premier League; n local 10, visitante 10, directos 6. | Premier League, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 3, remates 3, fueras de juego 2, saques de meta 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Everton FC 7.8/6.3, Fulham 5.8/6.6; esperado Everton FC 7.2, Fulham 6.05, total 13.25; líneas en el pool: Everton FC Más 5.5 @1.38, Fulham Menos 9.5 @1.34. | Sin dominador claro en el guion: neutro. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Everton FC esperado de remates 12.45; Fulham 14.6). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Everton FC 1.7/0.8, Fulham 2.4/1.9; esperado Everton FC 1.8, Fulham 1.6, total 3.4 (n 10/10, directos 5); líneas en el pool: total Menos 4.5 @1.33, Everton FC Menos 2.5 @1.42. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 34.45; Betano ofrece 4 líneas de saques de banda en este partido (ninguna cumple 7 de 10 en ambos en 1.25–1.62). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Samuel Barrott: últimos 20 partidos 3.55 amarillas y 0.05 rojas por partido, 4 penales en esos 20; historial de 158 partidos: 3.63 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro en la zona media (3.5–4.5): neutro. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Premier League, Ronda 14; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Posiciones 13.º y 16.º sin urgencia extrema; sin rotación anunciada (sin onces). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Everton FC 9.8/11.2, Fulham 10.9/10.1. | Faltas: Everton 9.8/11.2, Fulham 10.9/10.1 (esp 21.0, en el umbral bajo ≤21 que baja tarjetas); partido de pocas faltas por datos. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo cerrado, domina parejo. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Everton FC 9.95, Fulham 11.05, total 21.0. | EN CONTRA de Más faltas / a favor de Menos (≤21). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 23,25,24,16,19,26 -> promedio 22.2; esperado 21.0. Derbi: no. | Neutro (directos cerca del esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 6.5 @1.3 → MEDIA

- **Datos:** esperado 8.55 (colchón 2.05) · p modelo 0.7396 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Everton FC (totales)] 9/10, fallos [6], al filo 4 · V [partidos de Fulham (totales)] 7/10, fallos [5,5,6], al filo 2 · D [directos (totales)] 4/6, fallos [6,3], valores [6,9,13,8,10,3]
- **Apoya:** esp 8.55 (colchón 2.05), Everton 9/10, Fulham 7/10; ambos ~4.4 al arco.
- **Contradice:** Directos 4/6 (fallos 6 y 3); fallos de 5,5,6 en Fulham; guion cerrado.
- **Veredicto: media.**

### Tiros al arco · Everton FC · Menos 5.5 @1.45 → MEDIA

- **Datos:** esperado 3.85 (colchón 1.65) · p modelo 0.66 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que hace] 8/10, fallos [7,7], al filo 3 · V [Fulham, lo que concede] 8/10, fallos [6,6], al filo 2 · D [directos, lo que hizo Everton FC] 5/6, fallos [7], valores [3,5,7,5,4,2]
- **Apoya:** Everton ≤5 en 8/10 (4.3), Fulham concede ≤5 en 8/10, directos 5/6.
- **Contradice:** Everton hizo 7 en dos partidos y 3 partidos al filo; colchón 1.65.
- **Veredicto: media.**

### Tiros al arco · Fulham · Más 2.5 @1.33 → SÓLIDA

- **Datos:** esperado 4.7 (colchón 2.2) · p modelo 0.7173 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que concede] 9/10, fallos [2], al filo 1 · V [Fulham, lo que hace] 10/10, fallos [—], al filo 2 · D [directos, lo que hizo Fulham] 5/6, fallos [1], valores [3,4,6,3,6,1]
- **Apoya:** Fulham ≥3 en 10/10, Everton concede ≥3 en 9/10; directos 5/6; Everton concede 4.9.
- **Contradice:** Directos tuvo un 1; si Fulham no remata no cae, pero el piso es alto.
- **Veredicto: sólida.**

### Remates · Everton FC · Menos 15.5 @1.53 → MEDIA

- **Datos:** esperado 12.45 (colchón 3.05) · p modelo 0.6245 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que hace] 8/10, fallos [16,21], al filo 2 · V [Fulham, lo que concede] 8/10, fallos [16,29], al filo 1 · D [directos, lo que hizo Everton FC] 4/6, fallos [16,21], valores [16,14,11,10,21,12]
- **Apoya:** Everton 8/10, Fulham concede ≤15 en 8/10, esp 12.45.
- **Contradice:** Everton hizo 16 y 21; colchón 3.05 con cuota 1.53 pero mismas muestras que 16.5; Fulham concedió 29 una vez.
- **Veredicto: media.**

### Remates · Everton FC · Menos 16.5 @1.35 → SÓLIDA

- **Datos:** esperado 12.45 (colchón 4.05) · p modelo 0.7055 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que hace] 9/10, fallos [21], al filo 1 · V [Fulham, lo que concede] 9/10, fallos [29], al filo 1 · D [directos, lo que hizo Everton FC] 5/6, fallos [21], valores [16,14,11,10,21,12]
- **Apoya:** Everton 9/10, Fulham concede ≤16 en 9/10, directos 5/6, colchón 4.05.
- **Contradice:** Un rival hizo 29 contra Fulham y Everton hizo 21; Everton tiene 45.6 % de posesión.
- **Veredicto: sólida.**

### Remates · Fulham · Más 10.5 @1.37 → MEDIA

- **Datos:** esperado 14.6 (colchón 4.1) · p modelo 0.6904 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que concede] 9/10, fallos [9], al filo 0 · V [Fulham, lo que hace] 7/10, fallos [9,8,5], al filo 1 · D [directos, lo que hizo Fulham] 4/6, fallos [8,6], valores [13,8,18,14,25,6]
- **Apoya:** Everton concede ≥11 en 9/10 (17.6 de promedio), esp 14.6.
- **Contradice:** Fulham solo 11.6 de promedio: 7/10 con fallos de 9,8,5; directos 4/6 (8 y 6).
- **Veredicto: media.**

### Fueras de juego · total · Menos 4.5 @1.33 → FLOJA

- **Datos:** esperado 3.4 (colchón 1.1) · p modelo 0.7073 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Everton FC (totales)] 8/10, fallos [5,5], al filo 1 · V [partidos de Fulham (totales)] 7/10, fallos [8,8,6], al filo 3 · D [directos (totales)] 2/5, fallos [6,6,5], valores [4,6,6,5,3]
- **Apoya:** Everton 8/10, esp 3.4.
- **Contradice:** Directos 2/5 (6,6,5), Fulham 7/10 con 8,8,6 y «sube» (6.7 en los últimos 3).
- **Veredicto: floja.**

### Fueras de juego · Everton FC · Menos 2.5 @1.42 → FLOJA

- **Datos:** esperado 1.8 (colchón 0.7) · p modelo 0.6737 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que hace] 8/10, fallos [4,4], al filo 2 · V [Fulham, lo que concede] 8/10, fallos [3,4], al filo 5 · D [directos, lo que hizo Everton FC] 3/5, fallos [5,4], valores [2,5,4,2,2]
- **Apoya:** Everton ≤2 en 8/10, esp 1.8.
- **Contradice:** Colchón 0.7, 5 de las 9 muestras del lado de Fulham al filo (exactamente 2), directos 3/5 (5 y 4 fallos).
- **Veredicto: floja.**

### Saques de meta · Everton FC · Más 5.5 @1.38 → MEDIA

- **Datos:** esperado 7.2 (colchón 1.7) · p modelo 0.6741 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que hace] 8/10, fallos [4,3], al filo 1 · V [Fulham, lo que concede] 7/10, fallos [1,1,3], al filo 1 · D [directos, lo que hizo Everton FC] 4/6, fallos [4,5], valores [10,4,12,11,16,5]
- **Apoya:** Everton ≥6 en 8/10 (7.8), esp 7.2.
- **Contradice:** Fulham tira poco (11.6) y los partidos de Fulham «bajan» (8.0 saques de meta totales en los últimos 3 contra 12.4); visitante 7/10; directos 4/6.
- **Veredicto: media.**

### Saques de meta · Fulham · Menos 9.5 @1.34 → SÓLIDA

- **Datos:** esperado 6.05 (colchón 3.45) · p modelo 0.7065 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Everton FC, lo que concede] 8/10, fallos [10,11], al filo 1 · V [Fulham, lo que hace] 9/10, fallos [11], al filo 0 · D [directos, lo que hizo Fulham] 5/6, fallos [12], valores [7,7,4,2,7,12]
- **Apoya:** Fulham ≤9 en 9/10 (5.8 de promedio), Everton lo permite en 8/10, directos 5/6, esp 6.05 (colchón 3.45); Everton remata poco.
- **Contradice:** Fallos de 10 y 11 en rivales de Everton; en directos hubo un 12.
- **Veredicto: sólida.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 21.0 (local 9.95, visitante 11.05). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 9.5 @1.95: esp 9.95, colchón +0.45, L 4/10, V 5/10, D 4 de 6, cumple no.
- local Menos 9.5 @1.8: esp 9.95, colchón -0.45, L 6/10, V 5/10, D 2 de 6, cumple no.
- total Más 20.5 @1.8: esp 21.0, colchón +0.5, L 5/10, V 5/10, D 4 de 6, cumple no.
- total Menos 20.5 @1.95: esp 21.0, colchón -0.5, L 5/10, V 5/10, D 2 de 6, cumple no.
- visitante Más 11.5 @1.93: esp 11.05, colchón -0.45, L 5/10, V 3/10, D 3 de 6, cumple no.
- visitante Menos 11.5 @1.8: esp 11.05, colchón +0.45, L 5/10, V 7/10, D 3 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Everton remates Menos 15.5/16.5 + Everton tiros al arco Menos 5.5: dos «Menos» del mismo equipo (máximo una).
- Everton remates Menos + Fulham saques de meta Menos 9.5: mismo motor (Everton tira poco); se pisan.
- Fulham remates Más 10.5 + Fulham tiros al arco Más 2.5: mismo guion; una de las dos. Fulham remates Más + Everton saques de meta Más 5.5: alineadas (los desviados de Fulham son saques de Everton) pero también se pisan.
- Everton remates Menos + Fulham remates Más: coherentes pero apostadas a un solo guion (Fulham tiene la pelota).
- Tiros al arco totales Más 6.5 + Everton tiros al arco Menos 5.5: compatibles solo si Fulham aporta ≥2; menor tensión que con remates.

## Predicción comprobable para el `guion`

- Fulham 3 o más tiros al arco (esp 4.7).
- Everton ≤16 remates (esp 12.45).
- Fulham saques de meta ≤9 (esp 6.05).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco Fulham Más 2.5 @1.33 (esp 4.7, colchón 2.2, p modelo 0.7173): Fulham ≥3 al arco, 10/10 y 9/10, directos 5/6; sólida.
- Saques de meta Fulham Menos 9.5 @1.34 (esp 6.05, colchón 3.45, p modelo 0.7065): 9/10 y 8/10, directos 5/6, colchón 3.45; sólida.
- Remates Everton FC Menos 16.5 @1.35 (esp 12.45, colchón 4.05, p modelo 0.7055): 9/10 y 9/10, directos 5/6; sólida.
