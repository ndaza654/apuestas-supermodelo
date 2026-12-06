# Lectura de partido — AC Milan - Parma Calcio 1913 (Italia Serie A, 2026-12-06 14:45 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_ac-milan-parma-calcio-1913.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_ac-milan-parma-calcio-1913.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco Parma Calcio 1913 Más 1.5; remates Parma Calcio 1913 Más 7.5; tiros al arco total Más 7.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 4, remates 3, fueras de juego 1 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión AC Milan 55.4 % / Parma Calcio 1913 38.2 %; remates a favor 10.7/11.7; al arco 4.2/3.7; xG 1.68/1.02. Guion repo: domina local, ritmo abierto. | Milan favorito (4.º, 30 pts, GF 29) frente a Parma 19.º (8 pts, GF 10, GC 25). Posesión Milan 55.4 % contra 38.2 % de Parma; pero Milan remata solo 10.7 por partido (concede 14.7) y Parma concede 20.4 remates y 6.6 al arco. Guion: «domina local, ritmo abierto» (goles Más 2.25). A favor de Milan dominando; en contra de «Menos» de Milan. |
| R2 | Necesidad de ganar / empate / rotación | Serie A, Ronda 14 · Parma Calcio 1913 19.º de 20 (zona baja). Tabla: «Serie A 26/27»: AC Milan 4.º (30 pts, 13 PJ, GF 29 GC 14) · Parma Calcio 1913 19.º (8 pts, 13 PJ, GF 10 GC 25). Derbi: no; decisivo: no. | Parma en zona baja necesita puntos; Milan sin presión extra. Sin rotación leída (sin onces). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos AC Milan 14.7 / Parma Calcio 1913 20.4; al arco concedidos 5.3 / 6.6. Esperado de remates: AC Milan 15.55, Parma Calcio 1913 13.2, total 28.75; al arco total 9.9. | Parma (38 % de posesión) concede 20.4 remates (el peor) y 6.6 al arco: no se encierra bien. Milan concede 14.7 y 5.3. A favor de Parma Más moderado (concede Milan 14.7) y en contra de Milan Menos. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Italia Serie A; n local 10, visitante 10, directos 4. | Serie A, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 4, remates 3, fueras de juego 1; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: AC Milan 7.0/6.0, Parma Calcio 1913 10.9/6.9; esperado AC Milan 6.95, Parma Calcio 1913 8.45, total 15.4; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (AC Milan esperado de remates 15.55; Parma Calcio 1913 13.2). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: AC Milan 1.0/2.1, Parma Calcio 1913 1.8/3.0; esperado AC Milan 2.0, Parma Calcio 1913 1.95, total 3.95 (n 10/10, directos 4); líneas en el pool: total Menos 5.5 @1.31. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 36.65; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Daniele Chiffi: últimos 20 partidos 2.90 amarillas y 0.10 rojas por partido, 6 penales en esos 20; historial de 97 partidos: 3.74 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro poco amarillero (≤3.5): EN CONTRA de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Serie A, Ronda 14 · Parma Calcio 1913 19.º de 20 (zona baja); derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Parma en zona baja necesita puntos; Milan sin presión extra. Sin rotación leída (sin onces). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: AC Milan 10.3/13.5, Parma Calcio 1913 9.5/11.9. | Faltas: Milan 10.3/13.5, Parma 9.5/11.9 (esp 22.6). El favorito (Milan) comete pocas, Parma recibe pocas: sin sesgo; árbitro Chiffi poco amarillero. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo abierto, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado AC Milan 11.1, Parma Calcio 1913 11.5, total 22.6. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (4): faltas totales 23,24,21,22 -> promedio 22.5; esperado 22.6. Derbi: no. | Neutro (directos cerca del esperado); n=4 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 7.5 @1.32 → SÓLIDA

- **Datos:** esperado 9.9 (colchón 2.4) · p modelo 0.7256 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de AC Milan (totales)] 7/10, fallos [7,7,7], al filo 1 · V [partidos de Parma Calcio 1913 (totales)] 8/10, fallos [7,7], al filo 1 · D [directos (totales)] 4/4, fallos [—], valores [9,9,10,10]
- **Apoya:** Directos 4/4 (9,9,10,10), esp 9.9, Parma concede 6.6 al arco; Parma «sube» (13.7 en los últimos 3).
- **Contradice:** Milan 7/10 con tres fallos en exactamente 7; guion abierto no estorba.
- **Veredicto: sólida.**

### Tiros al arco · AC Milan · Menos 7.5 @1.55 → FLOJA

- **Datos:** esperado 5.4 (colchón 2.1) · p modelo 0.6156 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que hace] 9/10, fallos [8], al filo 1 · V [Parma Calcio 1913, lo que concede] 7/10, fallos [10,9,10], al filo 1 · D [directos, lo que hizo AC Milan] 4/4, fallos [—], valores [6,5,5,5]
- **Apoya:** Milan 9/10 (4.2 de promedio), directos 4/4 (≤6).
- **Contradice:** Parma concede ≥9 en 3 de 10 (7/10) y 6.6 de promedio; Milan hizo 8 una vez; contra el guion «domina local».
- **Veredicto: floja.**

### Tiros al arco · AC Milan · Menos 8.5 @1.3 → MEDIA

- **Datos:** esperado 5.4 (colchón 3.1) · p modelo 0.7402 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que hace] 10/10, fallos [—], al filo 1 · V [Parma Calcio 1913, lo que concede] 7/10, fallos [10,9,10], al filo 0 · D [directos, lo que hizo AC Milan] 4/4, fallos [—], valores [6,5,5,5]
- **Apoya:** Milan 10/10, directos 4/4, colchón 3.1.
- **Contradice:** Visitante 7/10 (rivales de Parma hicieron 10,9,10); Parma concede mucho al arco; dominador del guion.
- **Veredicto: media.**

### Tiros al arco · Parma Calcio 1913 · Más 1.5 @1.31 → SÓLIDA

- **Datos:** esperado 4.5 (colchón 3.0) · p modelo 0.7267 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que concede] 10/10, fallos [—], al filo 0 · V [Parma Calcio 1913, lo que hace] 10/10, fallos [—], al filo 4 · D [directos, lo que hizo Parma Calcio 1913] 4/4, fallos [—], valores [3,4,5,5]
- **Apoya:** Parma ≥2 en 10/10, Milan concede ≥2 en 10/10, directos 4/4; esp 4.5.
- **Contradice:** Ninguno relevante: la línea es la más baja posible.
- **Veredicto: sólida.**

### Remates · AC Milan · Menos 21.5 @1.44 → FLOJA

- **Datos:** esperado 15.55 (colchón 5.95) · p modelo 0.6583 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que hace] 10/10, fallos [—], al filo 0 · V [Parma Calcio 1913, lo que concede] 7/10, fallos [22,33,29], al filo 1 · D [directos, lo que hizo AC Milan] 3/4, fallos [25], valores [25,9,14,17]
- **Apoya:** Milan 10/10 (máximo 19), directos 3/4, esp 15.55 (colchón 5.95).
- **Contradice:** Parma concede 22,33,29 (3 de 10) y 20.4 de promedio; un directo con 25; guion «domina local, abierto».
- **Veredicto: floja.**

### Remates · AC Milan · Menos 22.5 @1.3 → MEDIA

- **Datos:** esperado 15.55 (colchón 6.95) · p modelo 0.7259 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que hace] 10/10, fallos [—], al filo 0 · V [Parma Calcio 1913, lo que concede] 8/10, fallos [33,29], al filo 1 · D [directos, lo que hizo AC Milan] 3/4, fallos [25], valores [25,9,14,17]
- **Apoya:** Milan 10/10 y directos 3/4; colchón 6.95.
- **Contradice:** Rivales de Parma superaron con 33 y 29; Parma concede 20.4 de promedio; es un «Menos» del equipo que el guion pone dominando.
- **Veredicto: media.**

### Remates · Parma Calcio 1913 · Más 7.5 @1.36 → SÓLIDA

- **Datos:** esperado 13.2 (colchón 5.7) · p modelo 0.7044 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AC Milan, lo que concede] 10/10, fallos [—], al filo 0 · V [Parma Calcio 1913, lo que hace] 8/10, fallos [6,5], al filo 1 · D [directos, lo que hizo Parma Calcio 1913] 4/4, fallos [—], valores [9,14,12,9]
- **Apoya:** Milan concede ≥8 en 10/10, Parma 8/10 (11.7), directos 4/4, esp 13.2 (colchón 5.7).
- **Contradice:** Parma hizo 6 y 5 en dos partidos; 38 % de posesión.
- **Veredicto: sólida.**

### Fueras de juego · total · Menos 5.5 @1.31 → MEDIA

- **Datos:** esperado 3.95 (colchón 1.55) · p modelo 0.7299 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de AC Milan (totales)] 9/10, fallos [6], al filo 2 · V [partidos de Parma Calcio 1913 (totales)] 7/10, fallos [9,8,6], al filo 3 · D [directos (totales)] 4/4, fallos [—], valores [2,5,5,2]
- **Apoya:** Milan 9/10, directos 4/4, esp 3.95.
- **Contradice:** Parma 7/10 (9,8,6 de fallos); Parma concede 3.0 de fueras de juego y hace 1.8; colchón 1.55.
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 22.6 (local 11.1, visitante 11.5). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 10.5 @1.75: esp 11.1, colchón +0.6, L 5/10, V 6/10, D 3 de 4, cumple no.
- local Menos 10.5 @2.02: esp 11.1, colchón -0.6, L 5/10, V 4/10, D 1 de 4, cumple no.
- total Más 21.5 @1.93: esp 22.6, colchón +1.1, L 8/10, V 6/10, D 3 de 4, cumple no.
- total Menos 21.5 @1.82: esp 22.6, colchón -1.1, L 2/10, V 4/10, D 1 de 4, cumple no.
- visitante Más 10.5 @1.95: esp 11.5, colchón +1.0, L 8/10, V 4/10, D 1 de 4, cumple no.
- visitante Menos 10.5 @1.8: esp 11.5, colchón -1.0, L 2/10, V 6/10, D 3 de 4, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Milan remates Menos 21.5/22.5 + Milan tiros al arco Menos 7.5/8.5: dos «Menos» del mismo equipo (máximo una) y los dos contra el guion.
- Parma remates Más 7.5 + Parma tiros al arco Más 1.5: mismo guion (Parma genera lo mínimo); casi redundantes.
- Tiros al arco totales Más 7.5 + Milan tiros al arco Menos 7.5: el total exige que Parma ponga ≥1; compatible pero tensiona. Tiros al arco totales Más 7.5 + Milan Menos 8.5: sin tensión.
- Milan Menos (remates o tiros al arco) + guion «domina local, abierto»: contradicción de lectura; preferir las patas de Parma.

## Predicción comprobable para el `guion`

- Parma ≥8 remates y ≥2 tiros al arco.
- Tiros al arco totales ≥8.
- Milan ≤22 remates (el máximo de la muestra es 19).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco Parma Calcio 1913 Más 1.5 @1.31 (esp 4.5, colchón 3.0, p modelo 0.7267): 10/10 y 10/10, directos 4/4; sólida (línea mínima).
- Remates Parma Calcio 1913 Más 7.5 @1.36 (esp 13.2, colchón 5.7, p modelo 0.7044): 10/10 y 8/10, directos 4/4; sólida.
- Tiros al arco total Más 7.5 @1.32 (esp 9.9, colchón 2.4, p modelo 0.7256): 7/10 y 8/10, directos 4/4, Parma concede 6.6; sólida.
