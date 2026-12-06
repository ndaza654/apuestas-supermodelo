# Lectura de partido — AFC Ajax - FC Utrecht (Países Bajos Eredivisie, 2026-12-06 08:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_afc-ajax-fc-utrecht.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_afc-ajax-fc-utrecht.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco FC Utrecht Más 2.5; remates FC Utrecht Más 8.5; remates total Menos 34.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 1, remates 6 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión AFC Ajax 58.7 % / FC Utrecht 51.2 %; remates a favor 17.1/14.9; al arco 7.2/5.4; xG 2.13/1.53. Guion repo: domina local, ritmo abierto. | Ajax 3.º (GF 36 GC 16) frente a Utrecht 14.º (GF 27, GC 40). Posesión Ajax 58.7 %, remates 17.1 a favor (concede 13.5), tiros al arco 7.2; Utrecht 51.2 %, 14.9 (concede 17.0), tiros al arco 5.4 (concede 6.6). Guion: «domina local, ritmo abierto». A favor de Ajax; Utrecht también remata. |
| R2 | Necesidad de ganar / empate / rotación | VriendenLoterij Eredivisie, Ronda 15. Tabla: «Eredivisie 26/27»: AFC Ajax 3.º (29 pts, 14 PJ, GF 36 GC 16) · FC Utrecht 14.º (15 pts, 14 PJ, GF 27 GC 40). Derbi: no; decisivo: no. | Sin urgencia (Ajax 3.º; Utrecht 14.º con 15 pts). Sin onces ni rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos AFC Ajax 13.5 / FC Utrecht 17.0; al arco concedidos 3.8 / 6.6. Esperado de remates: AFC Ajax 17.05, FC Utrecht 14.2, total 31.25; al arco total 11.5. | Utrecht concede 17.0 remates y 6.6 al arco: no se encierra. Ajax concede 13.5 y 3.8. A favor de totales Más y de Utrecht Más (mientras no se adelante Ajax pronto). |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Países Bajos Eredivisie; n local 10, visitante 10, directos 6. | Eredivisie: liga de goles y defensas abiertas, n=10; el esperado de remates (31.25) se apoya en una liga distinta a las de otros; confianza normal. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 1, remates 6; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: AFC Ajax 7.4/7.8, FC Utrecht 9.5/7.2; esperado AFC Ajax 7.3, FC Utrecht 8.65, total 15.95; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (AFC Ajax esperado de remates 17.05; FC Utrecht 14.2). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: AFC Ajax 1.7/1.8, FC Utrecht 1.3/1.6; esperado AFC Ajax 1.64, FC Utrecht 1.54, total 3.18 (n 10/7, directos 5); Betano NO ofrece fueras de juego en este partido (0 líneas en la ficha). | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 31.6; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Dennis Higler: últimos 20 partidos 2.80 amarillas y 0.15 rojas por partido, 3 penales en esos 20; historial de 124 partidos: 3.02 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro poco amarillero (≤3.5): EN CONTRA de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | VriendenLoterij Eredivisie, Ronda 15; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Sin urgencia (Ajax 3.º; Utrecht 14.º con 15 pts). Sin onces ni rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: AFC Ajax 10.9/11.4, FC Utrecht 16.0/11.2. | Faltas: Ajax 10.9/11.4, Utrecht 16.0/11.2 (Utrecht alto, esp 24.75); árbitro Higler poco amarillero (2.8 por partido). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo abierto, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado AFC Ajax 11.05, FC Utrecht 13.7, total 24.75. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 33,18,25,18,20,23 -> promedio 22.8; esperado 24.75. Derbi: no. | EN CONTRA de Más faltas (directos ≥1.5 bajo el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 0 líneas de faltas (el mercado no se ofrece); pool cand3: 0 líneas de faltas que cumplan. | SIN LÍNEA (mercado no ofrecido); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · FC Utrecht · Más 2.5 @1.47 → SÓLIDA

- **Datos:** esperado 4.6 (colchón 2.1) · p modelo 0.6464 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AFC Ajax, lo que concede] 8/10, fallos [1,1], al filo 0 · V [FC Utrecht, lo que hace] 9/10, fallos [2], al filo 1 · D [directos, lo que hizo FC Utrecht] 5/6, fallos [2], valores [4,6,6,5,5,2]
- **Apoya:** Utrecht ≥3 en 9/10 (5.4), Ajax concede ≥3 en 8/10, directos 5/6; esp 4.6; Utrecht «sube» (16.0 total en los últimos 3).
- **Contradice:** Ajax concede 3.8 y podría controlar si se adelanta; los fallos del rival de Ajax fueron 1 y 1.
- **Veredicto: sólida.**

### Remates · total · Más 27.5 @1.32 → MEDIA

- **Datos:** esperado 31.25 (colchón 3.75) · p modelo 0.718 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de AFC Ajax (totales)] 7/10, fallos [26,25,27], al filo 1 · V [partidos de FC Utrecht (totales)] 9/10, fallos [26], al filo 1 · D [directos (totales)] 3/6, fallos [26,20,20], valores [36,29,26,20,28,20]
- **Apoya:** Esp 31.25 (colchón 3.75), Utrecht 9/10, guion «ritmo abierto».
- **Contradice:** Ajax 7/10 con 26,25,27 (a uno de la línea); directos 3/6 (promedio 26.5).
- **Veredicto: media.**

### Remates · total · Menos 33.5 @1.4 → FLOJA

- **Datos:** esperado 31.25 (colchón 2.25) · p modelo 0.6679 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de AFC Ajax (totales)] 7/10, fallos [37,34,37], al filo 0 · V [partidos de FC Utrecht (totales)] 8/10, fallos [34,40], al filo 2 · D [directos (totales)] 5/6, fallos [36], valores [36,29,26,20,28,20]
- **Apoya:** Esp 31.25; directos 5/6; Utrecht 8/10.
- **Contradice:** Ajax 7/10 (37,34,37), ritmo abierto del guion, colchón solo 2.25; se contradice con Más 27.5.
- **Veredicto: floja.**

### Remates · total · Menos 34.5 @1.3 → MEDIA

- **Datos:** esperado 31.25 (colchón 3.25) · p modelo 0.7223 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de AFC Ajax (totales)] 8/10, fallos [37,37], al filo 1 · V [partidos de FC Utrecht (totales)] 9/10, fallos [40], al filo 1 · D [directos (totales)] 5/6, fallos [36], valores [36,29,26,20,28,20]
- **Apoya:** Ajax 8/10, Utrecht 9/10, directos 5/6, colchón 3.25.
- **Contradice:** Ritmo abierto; fallos de 37,37 y 40; se contradice con Más 27.5.
- **Veredicto: media.**

### Remates · AFC Ajax · Menos 22.5 @1.45 → FLOJA

- **Datos:** esperado 17.05 (colchón 5.45) · p modelo 0.647 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AFC Ajax, lo que hace] 8/10, fallos [28,24], al filo 0 · V [FC Utrecht, lo que concede] 8/10, fallos [24,23], al filo 1 · D [directos, lo que hizo AFC Ajax] 5/6, fallos [24], valores [24,15,10,7,11,14]
- **Apoya:** Ajax 8/10, Utrecht concede ≤22 en 8/10, directos 5/6.
- **Contradice:** Es el dominador del guion y la cuota 1.45 con 28 y 24 de fallos; Utrecht concede 17.0.
- **Veredicto: floja.**

### Remates · AFC Ajax · Menos 23.5 @1.31 → MEDIA

- **Datos:** esperado 17.05 (colchón 6.45) · p modelo 0.7176 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AFC Ajax, lo que hace] 8/10, fallos [28,24], al filo 0 · V [FC Utrecht, lo que concede] 9/10, fallos [24], al filo 1 · D [directos, lo que hizo AFC Ajax] 5/6, fallos [24], valores [24,15,10,7,11,14]
- **Apoya:** Ajax 8/10, Utrecht 9/10, directos 5/6, colchón 6.45.
- **Contradice:** Ajax hizo 28 y 24; es un «Menos» del equipo que domina (guion y posesión 58.7 %).
- **Veredicto: media.**

### Remates · FC Utrecht · Más 8.5 @1.38 → MEDIA

- **Datos:** esperado 14.2 (colchón 5.7) · p modelo 0.6812 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [AFC Ajax, lo que concede] 9/10, fallos [4], al filo 1 · V [FC Utrecht, lo que hace] 7/10, fallos [8,8,5], al filo 0 · D [directos, lo que hizo FC Utrecht] 5/6, fallos [6], valores [12,14,16,13,17,6]
- **Apoya:** Ajax concede ≥9 en 9/10; Utrecht 14.9 por partido; directos 5/6; esp 14.2 (colchón 5.7).
- **Contradice:** Utrecht 7/10 con 8,8,5; si Ajax se adelanta pronto, Utrecht suma más (a favor), pero si Ajax manda todo el partido, baja.
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 24.75 (local 11.05, visitante 13.7). Betano no ofrece faltas en este partido (0 líneas).

Veredicto faltas: **no entra** (el mercado no se ofrece; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Remates totales Más 27.5 + Ajax remates Menos 22.5/23.5: compatibles solo si Utrecht aporta ≥5; tensión media.
- Remates totales Menos 33.5/34.5 + remates totales Más 27.5: ventana, no combinar. Remates totales Menos + guion «ritmo abierto»: en contra.
- Utrecht remates Más 8.5 + Utrecht tiros al arco Más 2.5: mismo guion; una de las dos.
- Ajax remates Menos + Utrecht remates Más: coherente entre sí pero contradice «domina local» y la posesión de Ajax (58.7 %).

## Predicción comprobable para el `guion`

- Utrecht ≥3 tiros al arco (esp 4.6).
- Remates totales entre 27 y 34.
- Ajax tiros al arco ≥5 (7.2 de promedio): no apostar su Menos.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco FC Utrecht Más 2.5 @1.47 (esp 4.6, colchón 2.1, p modelo 0.6464): 9/10 y 8/10, directos 5/6, cuota 1.47; sólida.
- Remates FC Utrecht Más 8.5 @1.38 (esp 14.2, colchón 5.7, p modelo 0.6812): 9/10 y 7/10, directos 5/6; media.
- Remates total Menos 34.5 @1.3 (esp 31.25, colchón 3.25, p modelo 0.7223): 8/10 y 9/10, directos 5/6; media (contra el ritmo abierto).
