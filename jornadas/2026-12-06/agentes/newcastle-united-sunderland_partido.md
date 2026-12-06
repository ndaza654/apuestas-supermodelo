# Lectura de partido — Newcastle United - Sunderland (Inglaterra Premier League, 2026-12-06 09:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_newcastle-united-sunderland.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_newcastle-united-sunderland.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: remates Newcastle United Menos 18.5; tiros al arco Newcastle United Menos 6.5; remates total Más 24.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 1, remates 4, fueras de juego 1, saques de meta 1 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Newcastle United 47.9 % / Sunderland 42.3 %; remates a favor 14.1/13.0; al arco 4.0/4.1; xG 1.57/1.59. Guion repo: domina local, ritmo cerrado. | Sin dominador claro por datos: Newcastle posesión 47.9 % (concede 52.1), remates 14.1 a favor y 15.3 en contra; Sunderland 42.3 %, 13.0 y 14.2. xG 1.57/1.55 contra 1.59/1.69. El guion dice «domina local, ritmo cerrado»; los números no muestran dominio local. Derbi Tyne-Wear. |
| R2 | Necesidad de ganar / empate / rotación | Premier League, Ronda 14 · Sunderland 19.º de 20 (zona baja). Tabla: «Premier League 26/27»: Newcastle United 11.º (19 pts, 13 PJ, GF 18 GC 19) · Sunderland 19.º (9 pts, 13 PJ, GF 9 GC 21). Derbi: sí; decisivo: no. | Sunderland en zona baja (9 pts) necesita puntos; Newcastle 11.º sin presión. Sin rotación anunciada (sin onces). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Newcastle United 15.3 / Sunderland 14.2; al arco concedidos 4.7 / 5.2. Esperado de remates: Newcastle United 14.15, Sunderland 14.15, total 28.3; al arco total 9.0. | Sunderland (19.º) concede 5.2 al arco y 14.2 remates; Newcastle concede 4.7 y 15.3: defensas permeables, ninguna se encierra de manera sistemática. En contra de los «Menos» de tiros al arco de Newcastle (6.5). |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Inglaterra Premier League; n local 10, visitante 10, directos 3. | Premier League, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 1, remates 4, fueras de juego 1, saques de meta 1; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Newcastle United 8.8/8.7, Sunderland 8.4/7.1; esperado Newcastle United 7.95, Sunderland 8.55, total 16.5; líneas en el pool: Sunderland Menos 10.5 @1.31. | EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Newcastle United esperado de remates 14.15; Sunderland 14.15). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Newcastle United 2.5/1.7, Sunderland 1.9/1.1; esperado Newcastle United 1.81, Sunderland 1.79, total 3.6 (n 10/9, directos 2); líneas en el pool: total Más 2.5 @1.42. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 37.8; Betano ofrece 4 líneas de saques de banda en este partido (ninguna cumple 7 de 10 en ambos en 1.25–1.62). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Paul Tierney: últimos 20 partidos 3.80 amarillas y 0.15 rojas por partido, 1 penales en esos 20; historial de 98 partidos: 3.86 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro en la zona media (3.5–4.5): neutro. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Premier League, Ronda 14 · Sunderland 19.º de 20 (zona baja); derbi sí, decisivo no, nada en juego no. | A FAVOR de más faltas (derbi/decisivo). Sunderland en zona baja (9 pts) necesita puntos; Newcastle 11.º sin presión. Sin rotación anunciada (sin onces). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Newcastle United 12.6/10.5, Sunderland 11.9/12.6. | Faltas: Newcastle 12.6/10.5, Sunderland 11.9/12.6 (esp 23.8). Derbi sube la fricción (nota del repo); sin faltas por árbitro (ValueStats no trae faltas sin cuenta). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo cerrado, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Newcastle United 12.6, Sunderland 11.2, total 23.8. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (3): faltas totales 27,20,29 -> promedio 25.3; esperado 23.8. Derbi: sí. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=3 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · Newcastle United · Menos 6.5 @1.36 → MEDIA

- **Datos:** esperado 4.6 (colchón 1.9) · p modelo 0.7038 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Newcastle United, lo que hace] 9/10, fallos [9], al filo 1 · V [Sunderland, lo que concede] 7/10, fallos [7,7,7], al filo 1 · D [directos, lo que hizo Newcastle United] 3/3, fallos [—], valores [4,2,4]
- **Apoya:** Newcastle ≤6 al arco en 9/10 (4.0), directos 3/3 (4,2,4), esp 4.6.
- **Contradice:** Sunderland concede 7 en 3 de 10 (visitante 7/10) y 5.2 de promedio; derbi.
- **Veredicto: media.**

### Remates · total · Más 24.5 @1.3 → MEDIA

- **Datos:** esperado 28.3 (colchón 3.8) · p modelo 0.7261 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Newcastle United (totales)] 9/10, fallos [20], al filo 2 · V [partidos de Sunderland (totales)] 7/10, fallos [17,19,23], al filo 0 · D [directos (totales)] 1/3, fallos [11,15], valores [33,11,15]
- **Apoya:** esp 28.3 (colchón 3.8), Newcastle 9/10 y Sunderland 7/10.
- **Contradice:** Directos 1/3 (33,11,15; promedio 19.7), guion «ritmo cerrado», esperado pegado a la línea principal; Sunderland fallos de 17,19,23.
- **Veredicto: media.**

### Remates · total · Más 25.5 @1.42 → FLOJA

- **Datos:** esperado 28.3 (colchón 2.8) · p modelo 0.6608 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Newcastle United (totales)] 7/10, fallos [25,25,20], al filo 0 · V [partidos de Sunderland (totales)] 7/10, fallos [17,19,23], al filo 3 · D [directos (totales)] 1/3, fallos [11,15], valores [33,11,15]
- **Apoya:** mismo esperado, 7/10 y 7/10.
- **Contradice:** Directos 1/3, tres fallos por lado (25,25,20 | 17,19,23) y guion cerrado.
- **Veredicto: floja.**

### Remates · Newcastle United · Menos 17.5 @1.53 → MEDIA

- **Datos:** esperado 14.15 (colchón 3.35) · p modelo 0.6225 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Newcastle United, lo que hace] 8/10, fallos [28,19], al filo 1 · V [Sunderland, lo que concede] 8/10, fallos [27,19], al filo 0 · D [directos, lo que hizo Newcastle United] 3/3, fallos [—], valores [16,6,10]
- **Apoya:** Newcastle 8/10 y Sunderland concede ≤17 en 8/10; directos 3/3 (16,6,10); esp 14.15.
- **Contradice:** Newcastle hizo 28 y 19 en dos partidos; cuota 1.53 con los mismos fallos que 18.5; el guion lo da dominando.
- **Veredicto: media.**

### Remates · Newcastle United · Menos 18.5 @1.36 → SÓLIDA

- **Datos:** esperado 14.15 (colchón 4.35) · p modelo 0.6982 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Newcastle United, lo que hace] 8/10, fallos [28,19], al filo 0 · V [Sunderland, lo que concede] 8/10, fallos [27,19], al filo 0 · D [directos, lo que hizo Newcastle United] 3/3, fallos [—], valores [16,6,10]
- **Apoya:** Mismas muestras 8/10 y 8/10, directos 3/3, colchón 4.35; cuota 1.36.
- **Contradice:** Los mismos dos fallos (28 y 19); el 19 está pegado a la línea.
- **Veredicto: sólida.**

### Fueras de juego · total · Más 2.5 @1.42 → FLOJA

- **Datos:** esperado 3.6 (colchón 1.1) · p modelo 0.67 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Newcastle United (totales)] 8/10, fallos [2,2], al filo 2 · V [partidos de Sunderland (totales)] 7/9, fallos [2,2], al filo 6 · D [directos (totales)] 0/2, fallos [1,2], valores [1,2]
- **Apoya:** Newcastle 8/10, Sunderland 7/9; esp 3.6.
- **Contradice:** Directos 0/2 (1 y 2); 6 de los 7 aciertos de Sunderland son exactamente 3 (al filo); «ritmo cerrado».
- **Veredicto: floja.**

### Saques de meta · Sunderland · Menos 10.5 @1.31 → FLOJA

- **Datos:** esperado 8.55 (colchón 1.95) · p modelo 0.7183 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Newcastle United, lo que concede] 7/10, fallos [13,12,11], al filo 1 · V [Sunderland, lo que hace] 7/10, fallos [16,12,11], al filo 0 · D [directos, lo que hizo Sunderland] 1/3, fallos [12,11], valores [12,5,11]
- **Apoya:** Esp 8.55, colchón 1.95; modelo p 0.72.
- **Contradice:** 7/10 en ambos con 3 fallos cada uno (13,12,11 | 16,12,11), directos 1/3 (12 y 11).
- **Veredicto: floja.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 23.8 (local 12.6, visitante 11.2). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 13.5 @1.93: esp 12.6, colchón -0.9, L 4/10, V 5/10, D 1 de 3, cumple no.
- local Menos 13.5 @1.82: esp 12.6, colchón +0.9, L 6/10, V 5/10, D 2 de 3, cumple no.
- total Más 25.5 @1.87: esp 23.8, colchón -1.7, L 4/10, V 4/10, D 2 de 3, cumple no.
- total Menos 25.5 @1.87: esp 23.8, colchón +1.7, L 6/10, V 6/10, D 1 de 3, cumple no.
- visitante Más 12.5 @2.07: esp 11.2, colchón -1.3, L 2/10, V 4/10, D 2 de 3, cumple no.
- visitante Menos 12.5 @1.7: esp 11.2, colchón +1.3, L 8/10, V 6/10, D 1 de 3, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Newcastle remates Menos 17.5/18.5 + Newcastle tiros al arco Menos 6.5: dos «Menos» del mismo equipo (máximo una).
- Newcastle remates Menos + Sunderland saques de meta Menos 10.5: mismo motor (si Newcastle remata poco, Sunderland tiene pocos saques); se pisan.
- Remates totales Más 24.5/25.5 + Newcastle remates Menos: el aporte tendría que salir de Sunderland (13.0 de promedio): tensión; y Más total + Sunderland saques de meta Menos: contradicción (más remates de Newcastle = más saques de meta de Sunderland).
- Fueras totales Más 2.5 + remates Newcastle Menos: pocos remates y más fueras de juego tiran en sentidos distintos.

## Predicción comprobable para el `guion`

- Newcastle remata ≤18 veces (esp 14.15).
- Tiros al arco de Newcastle ≤6.
- Remates totales entre 20 y 30 (partido sin dominador claro).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Remates Newcastle United Menos 18.5 @1.36 (esp 14.15, colchón 4.35, p modelo 0.6982): 8/10 y 8/10, directos 3/3, colchón 4.35; sólida moderada (los directos son solo 3).
- Tiros al arco Newcastle United Menos 6.5 @1.36 (esp 4.6, colchón 1.9, p modelo 0.7038): 9/10 y 7/10, directos 3/3; media.
- Remates total Más 24.5 @1.3 (esp 28.3, colchón 3.8, p modelo 0.7261): 9/10 y 7/10 pero directos 1/3 y guion cerrado; media.
