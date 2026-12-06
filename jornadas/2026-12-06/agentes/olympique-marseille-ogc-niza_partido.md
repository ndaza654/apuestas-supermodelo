# Lectura de partido — Olympique Marseille - OGC Niza (Francia Ligue 1, 2026-12-06 14:45 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_olympique-marseille-ogc-niza.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_olympique-marseille-ogc-niza.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: remates total Menos 29.5; remates OGC Niza Más 9.5; tiros al arco total Menos 11.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 3 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Olympique Marseille 56.0 % / OGC Niza 50.7 %; remates a favor 13.0/11.6; al arco 4.4/4.9; xG 1.66/1.61. Guion repo: domina local, ritmo abierto. | Marseille 5.º (21 pts, GF 26) y Niza 8.º (20 pts, GF 21): parejos. Posesión Marseille 56.0 % contra 50.7 %; remates 13.0 contra 11.6; tiros al arco 4.4 contra 4.9; xG 1.66 contra 1.61. Guion: «domina local, ritmo abierto». Sin dominio claro por datos. |
| R2 | Necesidad de ganar / empate / rotación | Ligue 1, Ronda 13. Tabla: «Ligue 1 26/27»: Olympique Marseille 5.º (21 pts, 12 PJ, GF 26 GC 17) · OGC Niza 8.º (20 pts, 12 PJ, GF 21 GC 16). Derbi: no; decisivo: no. | Ninguno con necesidad extrema (5.º y 8.º); sin rotación leída (sin onces). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Olympique Marseille 13.5 / OGC Niza 12.9; al arco concedidos 4.9 / 5.3. Esperado de remates: Olympique Marseille 12.95, OGC Niza 12.55, total 25.5; al arco total 9.75. | Ninguno se encierra: remates concedidos 13.5 (Marseille) y 12.9 (Niza); tiros al arco concedidos 4.9 y 5.3. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Francia Ligue 1; n local 10, visitante 10, directos 6. | Ligue 1, n=10; sin ajuste. Los partidos de Niza «bajan» en fueras de juego totales (2.7 en los últimos 3 contra 4.0). |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 3; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Olympique Marseille 6.6/7.8, OGC Niza 7.3/6.9; esperado Olympique Marseille 6.75, OGC Niza 7.55, total 14.3; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Olympique Marseille esperado de remates 12.95; OGC Niza 12.55). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Olympique Marseille 1.6/1.8, OGC Niza 2.9/1.1; esperado Olympique Marseille 1.36, OGC Niza 2.33, total 3.69 (n 8/10, directos 6); sin línea de fueras con cumple en 1.30–1.55 en el pool. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 35.25; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Ruddy Buquet: últimos 20 partidos 3.40 amarillas y 0.05 rojas por partido, 3 penales en esos 20; historial de 101 partidos: 3.69 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro poco amarillero (≤3.5): EN CONTRA de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Ligue 1, Ronda 13; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Ninguno con necesidad extrema (5.º y 8.º); sin rotación leída (sin onces). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Olympique Marseille 11.6/13.1, OGC Niza 9.8/9.9. | Faltas: Marseille 11.6/13.1, Niza 9.8/9.9 (esp 22.2, entre 21 y 26); árbitro Buquet 3.4 amarillas por partido. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo abierto, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Olympique Marseille 10.75, OGC Niza 11.45, total 22.2. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 21,19,21,22,24,19 -> promedio 21.0; esperado 22.2. Derbi: no. | Neutro (directos cerca del esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 8.5 @1.47 → FLOJA

- **Datos:** esperado 9.75 (colchón 1.25) · p modelo 0.6378 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Olympique Marseille (totales)] 7/10, fallos [6,5,6], al filo 2 · V [partidos de OGC Niza (totales)] 8/10, fallos [8,5], al filo 4 · D [directos (totales)] 3/6, fallos [8,8,3], valores [8,18,11,9,8,3]
- **Apoya:** Esp 9.75; Niza 8/10.
- **Contradice:** Colchón 1.25 (el más estrecho del lote); Marseille 7/10 con 6,5,6; directos 3/6; 4 partidos de Niza justos.
- **Veredicto: floja.**

### Tiros al arco · total · Menos 11.5 @1.34 → MEDIA

- **Datos:** esperado 9.75 (colchón 1.75) · p modelo 0.7199 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Olympique Marseille (totales)] 8/10, fallos [14,12], al filo 2 · V [partidos de OGC Niza (totales)] 7/10, fallos [13,17,12], al filo 1 · D [directos (totales)] 5/6, fallos [18], valores [8,18,11,9,8,3]
- **Apoya:** Marseille 8/10, directos 5/6, esp 9.75 (colchón 1.75).
- **Contradice:** Niza 7/10 (13,17,12); un directo de 18; contradice Más 8.5 (ventana 9-11) y el guion abierto.
- **Veredicto: media.**

### Remates · total · Menos 29.5 @1.37 → MEDIA

- **Datos:** esperado 25.5 (colchón 4.0) · p modelo 0.6923 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Olympique Marseille (totales)] 7/10, fallos [30,33,32], al filo 2 · V [partidos de OGC Niza (totales)] 8/10, fallos [35,31], al filo 2 · D [directos (totales)] 5/6, fallos [32], valores [29,28,32,22,21,19]
- **Apoya:** Esp 25.5 (colchón 4.0), directos 5/6, Niza 8/10.
- **Contradice:** Marseille 7/10 (30,33,32), ritmo abierto del guion; Niza fallos de 35 y 31.
- **Veredicto: media.**

### Remates · Olympique Marseille · Menos 17.5 @1.39 → MEDIA

- **Datos:** esperado 12.95 (colchón 4.55) · p modelo 0.6817 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Olympique Marseille, lo que hace] 9/10, fallos [21], al filo 0 · V [OGC Niza, lo que concede] 8/10, fallos [18,21], al filo 0 · D [directos, lo que hizo Olympique Marseille] 4/6, fallos [24,18], valores [24,13,18,10,11,9]
- **Apoya:** Marseille 9/10 (13.0), Niza concede ≤17 en 8/10, esp 12.95.
- **Contradice:** Directos 4/6 (24 y 18); es el local que el guion pone dominando; Niza concede 18 y 21 en dos.
- **Veredicto: media.**

### Remates · OGC Niza · Más 9.5 @1.4 → MEDIA

- **Datos:** esperado 12.55 (colchón 3.05) · p modelo 0.6644 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Olympique Marseille, lo que concede] 8/10, fallos [8,9], al filo 1 · V [OGC Niza, lo que hace] 7/10, fallos [4,9,8], al filo 1 · D [directos, lo que hizo OGC Niza] 5/6, fallos [5], valores [5,15,14,12,10,10]
- **Apoya:** Niza 7/10 (11.6), Marseille concede ≥10 en 8/10, directos 5/6.
- **Contradice:** Niza 7/10 con 4,9,8; esperado 12.55 por encima de lo suyo (11.6).
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 22.2 (local 10.75, visitante 11.45). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 12.5 @1.95: esp 10.75, colchón -1.75, L 4/10, V 1/10, D 2 de 6, cumple no.
- local Menos 12.5 @1.78: esp 10.75, colchón +1.75, L 6/10, V 9/10, D 4 de 6, cumple no.
- total Más 24.5 @1.93: esp 22.2, colchón -2.3, L 5/10, V 2/10, D 0 de 6, cumple no.
- total Menos 24.5 @1.82: esp 22.2, colchón +2.3, L 5/10, V 8/10, D 6 de 6, cumple no.
- visitante Más 11.5 @1.72: esp 11.45, colchón -0.05, L 5/10, V 4/10, D 3 de 6, cumple no.
- visitante Menos 11.5 @2.05: esp 11.45, colchón +0.05, L 5/10, V 6/10, D 3 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Remates totales Menos 29.5 + tiros al arco totales Menos 11.5: mismo motor (partido de poco volumen) y ambos contra el guion «ritmo abierto»; no combinar con tiros al arco totales Más 8.5.
- Marseille remates Menos 17.5 + Niza remates Más 9.5: coherentes entre sí; contra «domina local».
- Tiros al arco totales Más 8.5 + remates totales Menos 29.5: tensión leve (llegada sin volumen).

## Predicción comprobable para el `guion`

- Remates totales ≤29 (esp 25.5).
- Niza ≥10 remates.
- Tiros al arco totales entre 8 y 11.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Remates total Menos 29.5 @1.37 (esp 25.5, colchón 4.0, p modelo 0.6923): 7/10 y 8/10, directos 5/6; media.
- Remates OGC Niza Más 9.5 @1.4 (esp 12.55, colchón 3.05, p modelo 0.6644): 8/10 y 7/10, directos 5/6; media.
- Tiros al arco total Menos 11.5 @1.34 (esp 9.75, colchón 1.75, p modelo 0.7199): 8/10 y 7/10, directos 5/6; media.
