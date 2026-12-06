# Lectura de partido — Juventus FC - Udinese Calcio (Italia Serie A, 2026-12-06 12:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_juventus-fc-udinese-calcio.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_juventus-fc-udinese-calcio.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: remates total Más 25.5; remates total Menos 31.5; remates Juventus FC Menos 20.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: remates 4, fueras de juego 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Juventus FC 52.9 % / Udinese Calcio 52.1 %; remates a favor 13.7/14.6; al arco 4.6/4.2; xG 1.45/1.18. Guion repo: domina local, ritmo abierto. | Juventus 8.º (21 pts) frente a Udinese 17.º (9 pts, GC 26). Posesión 52.9 % contra 52.1 % (parejas); remates 13.7 contra 14.6; xG Udinese concede 2.15. En los 6 directos Juventus remató mucho más (promedio 17.7 contra 8.0). Guion: «domina local, ritmo abierto». A favor de Juventus por directos y rival; los datos de 10 no muestran dominio. |
| R2 | Necesidad de ganar / empate / rotación | Serie A, Ronda 14. Tabla: «Serie A 26/27»: Juventus FC 8.º (21 pts, 13 PJ, GF 19 GC 15) · Udinese Calcio 17.º (9 pts, 13 PJ, GF 14 GC 26). Derbi: no; decisivo: no. | Udinese en zona baja necesita puntos; Juventus 8.º sin urgencia. Sin onces ni rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Juventus FC 15.4 / Udinese Calcio 14.2; al arco concedidos 3.8 / 5.8. Esperado de remates: Juventus FC 13.95, Udinese Calcio 15.0, total 28.95; al arco total 9.2. | Udinese concede 14.2 remates y 5.8 al arco; Juventus concede 15.4 y 3.8. Udinese no se encierra de forma sistemática; Juventus tampoco. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Italia Serie A; n local 10, visitante 10, directos 6. | Serie A, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: remates 4, fueras de juego 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Juventus FC 7.3/7.2, Udinese Calcio 7.0/9.3; esperado Juventus FC 8.3, Udinese Calcio 7.1, total 15.4; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Juventus FC esperado de remates 13.95; Udinese Calcio 15.0). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Juventus FC 2.0/1.2, Udinese Calcio 1.4/3.1; esperado Juventus FC 2.55, Udinese Calcio 1.3, total 3.85 (n 10/10, directos 5); líneas en el pool: Juventus FC Más 1.5 @1.31, Udinese Calcio Más 0.5 @1.31. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 34.4; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Rosario Abisso: últimos 20 partidos 4.25 amarillas y 0.40 rojas por partido, 6 penales en esos 20; historial de 71 partidos: 4.41 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro en la zona media (3.5–4.5): neutro. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Serie A, Ronda 14; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Udinese en zona baja necesita puntos; Juventus 8.º sin urgencia. Sin onces ni rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Juventus FC 11.7/10.0, Udinese Calcio 10.4/10.1. | Faltas: Juventus 11.7/10.0, Udinese 10.4/10.1 (esp 21.1, en el umbral bajo ≤21); Juventus «baja» (16.0 en 3); árbitro Abisso con rojas 0.4 por partido. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo abierto, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Juventus FC 10.9, Udinese Calcio 10.2, total 21.1. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 26,21,25,22,26,25 -> promedio 24.2; esperado 21.1. Derbi: no. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Remates · total · Más 25.5 @1.33 → MEDIA

- **Datos:** esperado 28.95 (colchón 3.45) · p modelo 0.7107 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Juventus FC (totales)] 7/10, fallos [24,25,24], al filo 1 · V [partidos de Udinese Calcio (totales)] 9/10, fallos [21], al filo 0 · D [directos (totales)] 3/6, fallos [14,22,22], valores [32,14,33,31,22,22]
- **Apoya:** Esp 28.95, Udinese 9/10, directos 3/6.
- **Contradice:** Juventus 7/10 con 24,25,24 (a uno de la línea); directos 3/6 (14, 22 y 22 no la pasan; promedio 25.7).
- **Veredicto: media.**

### Remates · total · Menos 31.5 @1.37 → MEDIA

- **Datos:** esperado 28.95 (colchón 2.55) · p modelo 0.6868 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Juventus FC (totales)] 8/10, fallos [36,40], al filo 1 · V [partidos de Udinese Calcio (totales)] 9/10, fallos [33], al filo 3 · D [directos (totales)] 4/6, fallos [32,33], valores [32,14,33,31,22,22]
- **Apoya:** Esp 28.95, 8/10 y 9/10, directos 4/6.
- **Contradice:** Colchón 2.55; directos con 32 y 33; «ritmo abierto» del guion; ventana con Más 25.5.
- **Veredicto: media.**

### Remates · Juventus FC · Menos 20.5 @1.42 → MEDIA

- **Datos:** esperado 13.95 (colchón 6.55) · p modelo 0.6673 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Juventus FC, lo que hace] 9/10, fallos [23], al filo 0 · V [Udinese Calcio, lo que concede] 9/10, fallos [27], al filo 0 · D [directos, lo que hizo Juventus FC] 3/6, fallos [22,25,24], valores [22,10,25,24,11,14]
- **Apoya:** Juventus 9/10, Udinese concede ≤20 en 9/10, esp 13.95 (colchón 6.55).
- **Contradice:** Directos 3/6 (Juventus 22,25,24); es el favorito/dominador según el guion y dominó los directos.
- **Veredicto: media.**

### Remates · Udinese Calcio · Más 8.5 @1.4 → MEDIA

- **Datos:** esperado 15.0 (colchón 6.5) · p modelo 0.6694 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Juventus FC, lo que concede] 9/10, fallos [8], al filo 0 · V [Udinese Calcio, lo que hace] 9/10, fallos [6], al filo 0 · D [directos, lo que hizo Udinese Calcio] 2/6, fallos [4,8,7,8], valores [10,4,8,7,11,8]
- **Apoya:** Juventus concede ≥9 en 9/10, Udinese 9/10 con ≥9; esp 15.0.
- **Contradice:** Directos 2/6 (Udinese solo 10 y 11): la Juventus domina el cruce; guion «domina local».
- **Veredicto: media.**

### Fueras de juego · Juventus FC · Más 1.5 @1.31 → MEDIA

- **Datos:** esperado 2.55 (colchón 1.05) · p modelo 0.7199 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Juventus FC, lo que hace] 7/10, fallos [1,1,0], al filo 4 · V [Udinese Calcio, lo que concede] 7/10, fallos [0,0,1], al filo 2 · D [directos, lo que hizo Juventus FC] 4/5, fallos [1], valores [3,2,2,1,3]
- **Apoya:** Juventus ≥2 en 7/10, directos 4/5, Udinese cede ≥2 en 7/10.
- **Contradice:** Dos partidos de Juventus con 0-1 y cuatro en exactamente 2; colchón 1.05.
- **Veredicto: media.**

### Fueras de juego · Udinese Calcio · Más 0.5 @1.31 → MEDIA

- **Datos:** esperado 1.3 (colchón 0.8) · p modelo 0.7261 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Juventus FC, lo que concede] 7/10, fallos [0,0,0], al filo 3 · V [Udinese Calcio, lo que hace] 8/10, fallos [0,0], al filo 4 · D [directos, lo que hizo Udinese Calcio] 3/5, fallos [0,0], valores [0,2,0,1,1]
- **Apoya:** Udinese 8/10 con ≥1, Juventus cede ≥1 en 7/10; esp 1.3.
- **Contradice:** Directos 3/5 (Udinese 0 en dos); colchón 0.8; línea que cae con cero.
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 21.1 (local 10.9, visitante 10.2). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 10.5 @1.7: esp 10.9, colchón +0.4, L 6/10, V 6/10, D 4 de 6, cumple no.
- local Menos 10.5 @2.07: esp 10.9, colchón -0.4, L 4/10, V 4/10, D 2 de 6, cumple no.
- total Más 21.5 @1.87: esp 21.1, colchón -0.4, L 6/10, V 4/10, D 5 de 6, cumple no.
- total Menos 21.5 @1.88: esp 21.1, colchón +0.4, L 4/10, V 6/10, D 1 de 6, cumple no.
- visitante Más 10.5 @1.88: esp 10.2, colchón -0.3, L 5/10, V 5/10, D 5 de 6, cumple no.
- visitante Menos 10.5 @1.85: esp 10.2, colchón +0.3, L 5/10, V 5/10, D 1 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Juventus remates Menos 20.5 + remates totales Menos 31.5: dos «Menos» que dependen del mismo guion; Juventus remates Menos + Udinese remates Más 8.5: coherente pero contra «domina local» y contra los directos (Juventus 17.7 contra Udinese 8.0).
- Remates totales Más 25.5 + Juventus remates Menos 20.5: tensión media (el aporte de Udinese tendría que ser ≥6).
- Juventus fueras Más 1.5 + Juventus remates Menos: tensión.
- Remates totales Más 25.5 + Menos 31.5: ventana 26-31; no combinar.

## Predicción comprobable para el `guion`

- Remates totales entre 26 y 31.
- Juventus 11-20 remates y Udinese ≥9.
- Udinese ≥1 fuera de juego.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Remates total Más 25.5 @1.33 (esp 28.95, colchón 3.45, p modelo 0.7107): 7/10 y 9/10, directos 3/6; media.
- Remates total Menos 31.5 @1.37 (esp 28.95, colchón 2.55, p modelo 0.6868): 8/10 y 9/10, directos 4/6; media.
- Remates Juventus FC Menos 20.5 @1.42 (esp 13.95, colchón 6.55, p modelo 0.6673): 9/10 y 9/10 pero directos 3/6; media.
