# Lectura de partido — FC Schalke 04 - Borussia Dortmund (Alemania Bundesliga, 2026-12-06 09:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_fc-schalke-04-borussia-dortmund.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_fc-schalke-04-borussia-dortmund.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: fueras de juego total Más 3.5; fueras de juego Borussia Dortmund Más 1.5; remates Borussia Dortmund Menos 18.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 1, remates 1, fueras de juego 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión FC Schalke 04 43.3 % / Borussia Dortmund 52.0 %; remates a favor 12.1/15.7; al arco 3.7/5.5; xG 1.23/1.73. Guion repo: domina visitante, ritmo sin definir. | Dortmund 4.º (24 pts, GF 18 GC 9) frente a Schalke 16.º (7 pts, GF 6 GC 19). Posesión Dortmund 52.0 % contra 43.3 %; remates 15.7 contra 12.1; xG 1.73 contra 1.23 (Schalke concede 2.28 de xG). Guion: «domina visitante». A favor de Dortmund; en contra del «Menos» de Dortmund. |
| R2 | Necesidad de ganar / empate / rotación | Bundesliga, Ronda 12 · FC Schalke 04 16.º de 18 (zona baja). Tabla: «Bundesliga 26/27»: FC Schalke 04 16.º (7 pts, 11 PJ, GF 6 GC 19) · Borussia Dortmund 4.º (24 pts, 11 PJ, GF 18 GC 9). Derbi: no; decisivo: no. | Schalke en zona baja necesita puntos; Dortmund sin urgencia. Sin onces ni rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos FC Schalke 04 14.7 / Borussia Dortmund 16.3; al arco concedidos 5.8 / 5.1. Esperado de remates: FC Schalke 04 14.2, Borussia Dortmund 15.2, total 29.4; al arco total 10.05. | Schalke concede 14.7 remates y 5.8 al arco; Dortmund 16.3 y 5.1. Schalke no tiene bloque que sostenga: a favor de Dortmund Más y de totales Más; en contra de los Menos de tiros. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina visitante). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Alemania Bundesliga; n local 10, visitante 10, directos 2. | Bundesliga, n=10 (9 de Schalke en fueras); sin ajuste. Solo 2 directos. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 1, remates 1, fueras de juego 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: FC Schalke 04 7.7/6.2, Borussia Dortmund 8.1/8.7; esperado FC Schalke 04 8.2, Borussia Dortmund 7.15, total 15.35; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (FC Schalke 04 esperado de remates 14.2; Borussia Dortmund 15.2). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: FC Schalke 04 2.3/3.7, Borussia Dortmund 2.4/2.3; esperado FC Schalke 04 2.32, Borussia Dortmund 3.03, total 5.35 (n 9/10, directos 2); líneas en el pool: total Más 3.5 @1.38, Borussia Dortmund Más 1.5 @1.32. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 43.3; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Sven Jablonski: últimos 20 partidos 3.40 amarillas y 0.15 rojas por partido, 3 penales en esos 20; historial de 107 partidos: 3.84 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro poco amarillero (≤3.5): EN CONTRA de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Bundesliga, Ronda 12 · FC Schalke 04 16.º de 18 (zona baja); derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Schalke en zona baja necesita puntos; Dortmund sin urgencia. Sin onces ni rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: FC Schalke 04 10.9/11.6, Borussia Dortmund 10.5/11.2. | Faltas: Schalke 10.9/11.6, Dortmund 10.5/11.2 (esp 22.1, zona neutra); Schalke «baja» (18.0 en los últimos 3). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo sin definir, domina visitante. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado FC Schalke 04 11.05, Borussia Dortmund 11.05, total 22.1. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (2): faltas totales 24,26 -> promedio 25.0; esperado 22.1. Derbi: no. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=2 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Menos 11.5 @1.3 → FLOJA

- **Datos:** esperado 10.05 (colchón 1.45) · p modelo 0.7396 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de FC Schalke 04 (totales)] 7/10, fallos [14,13,18], al filo 2 · V [partidos de Borussia Dortmund (totales)] 7/10, fallos [15,13,13], al filo 2 · D [directos (totales)] 1/2, fallos [12], valores [12,5]
- **Apoya:** Esp 10.05 (colchón 1.45), 7/10 en ambos.
- **Contradice:** Colchón estrecho; 3 fallos en cada equipo (14,13,18 | 15,13,13), Schalke «sube» (12.7 en 3); directos 1/2.
- **Veredicto: floja.**

### Remates · Borussia Dortmund · Menos 18.5 @1.32 → FLOJA

- **Datos:** esperado 15.2 (colchón 3.3) · p modelo 0.7134 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [FC Schalke 04, lo que concede] 8/10, fallos [24,20], al filo 1 · V [Borussia Dortmund, lo que hace] 8/10, fallos [19,22], al filo 2 · D [directos, lo que hizo Borussia Dortmund] 1/2, fallos [20], valores [20,17]
- **Apoya:** Dortmund 8/10 y Schalke concede ≤18 en 8/10; esp 15.2, colchón 3.3.
- **Contradice:** Es un «Menos» del equipo que el guion pone dominando; fallos de 24, 20, 19 y 22; directos 1/2.
- **Veredicto: floja.**

### Fueras de juego · total · Más 3.5 @1.38 → MEDIA

- **Datos:** esperado 5.35 (colchón 1.85) · p modelo 0.6948 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de FC Schalke 04 (totales)] 9/9, fallos [—], al filo 2 · V [partidos de Borussia Dortmund (totales)] 7/10, fallos [3,2,2], al filo 1 · D [directos (totales)] 1/2, fallos [2], valores [2,6]
- **Apoya:** Schalke 9/9 (todos ≥4), esp 5.35 (colchón 1.85), Schalke concede 3.67 de fueras.
- **Contradice:** Dortmund 7/10 (fallos 3,2,2); directos 1/2 (n=2).
- **Veredicto: media.**

### Fueras de juego · Borussia Dortmund · Más 1.5 @1.32 → MEDIA

- **Datos:** esperado 3.03 (colchón 1.53) · p modelo 0.7287 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [FC Schalke 04, lo que concede] 8/9, fallos [0], al filo 2 · V [Borussia Dortmund, lo que hace] 7/10, fallos [1,1,1], al filo 3 · D [directos, lo que hizo Borussia Dortmund] 1/2, fallos [1], valores [1,3]
- **Apoya:** Dortmund ≥2 en 7/10 y el rival de Schalke ≥2 en 8/9; esp 3.03; dominador del guion que ataca profundidad.
- **Contradice:** Tres partidos de Dortmund en 1 y uno de los rivales de Schalke en 0; directos 1/2 (n=2).
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 22.1 (local 11.05, visitante 11.05). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 11.5 @1.85: esp 11.05, colchón -0.45, L 4/10, V 4/10, D 2 de 2, cumple no.
- local Menos 11.5 @1.88: esp 11.05, colchón +0.45, L 6/10, V 6/10, D 0 de 2, cumple no.
- total Más 22.5 @1.78: esp 22.1, colchón -0.4, L 3/10, V 5/10, D 2 de 2, cumple no.
- total Menos 22.5 @1.98: esp 22.1, colchón +0.4, L 7/10, V 5/10, D 0 de 2, cumple no.
- visitante Más 11.5 @1.98: esp 11.05, colchón -0.45, L 3/10, V 5/10, D 1 de 2, cumple no.
- visitante Menos 11.5 @1.78: esp 11.05, colchón +0.45, L 7/10, V 5/10, D 1 de 2, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Dortmund remates Menos 18.5 + tiros al arco totales Menos 11.5: mismo motor (pocos tiros) y los dos contra el guion «domina visitante».
- Dortmund fueras Más 1.5 + fueras totales Más 3.5: se pisan (si Dortmund hace ≥2 el total casi está); una de las dos.
- Dortmund remates Menos + Dortmund fueras Más: tensión (pocos remates, pocos fueras).
- Fueras totales Más 3.5 + tiros al arco totales Menos 11.5: partido de ataque vs poca llegada; poca tensión.

## Predicción comprobable para el `guion`

- Dortmund hace ≥2 fueras de juego.
- Fueras de juego totales ≥4.
- Dortmund remata más que Schalke.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Fueras de juego total Más 3.5 @1.38 (esp 5.35, colchón 1.85, p modelo 0.6948): Schalke 9/9, Dortmund 7/10, esp 5.35; media.
- Fueras de juego Borussia Dortmund Más 1.5 @1.32 (esp 3.03, colchón 1.53, p modelo 0.7287): 8/9 y 7/10, esp 3.03; media.
- Remates Borussia Dortmund Menos 18.5 @1.32 (esp 15.2, colchón 3.3, p modelo 0.7134): 8/10 y 8/10 pero contra el guion; floja.
