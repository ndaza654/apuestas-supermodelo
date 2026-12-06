# Lectura de partido — Atlético Madrid - Real Betis Balompié (España LaLiga, 2026-12-06 15:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_atletico-madrid-real-betis-balompie.json` (cuotas de la ficha leídas 05/12 21:52 Bogotá), `bb/cand3_atletico-madrid-real-betis-balompie.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: remates Real Betis Balompié Más 9.5; tiros al arco Real Betis Balompié Más 2.5; remates Atlético Madrid Menos 20.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 3, remates 4, fueras de juego 3 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Atlético Madrid 51.3 % / Real Betis Balompié 57.7 %; remates a favor 14.2/18.3; al arco 5.3/6.3; xG 1.61/1.43. Guion repo: domina local, ritmo cerrado. | Betis domina pelota y volumen (posesión 57.7 % contra 51.3 % del Atlético en sus 10; remates 18.3 contra 14.2; xG 1.43 contra 1.61). El guion del repo dice «domina local, ritmo cerrado», pero los datos de remates/posesión apuntan a Betis con la pelota. A favor de Betis Más y de Atlético Menos; en contra del guion «domina local». |
| R2 | Necesidad de ganar / empate / rotación | LaLiga, Ronda 15. Tabla: «LaLiga 26/27»: Atlético Madrid 3.º (34 pts, 15 PJ, GF 30 GC 14) · Real Betis Balompié 4.º (27 pts, 14 PJ, GF 21 GC 17). Derbi: no; decisivo: no. | Sin necesidad especial: Atlético 3.º (34 pts) y Betis 4.º (27 pts) se miran en la tabla; ningún equipo anunciado con rotación (sin onces: sin dato). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Atlético Madrid 14.4 / Real Betis Balompié 13.7; al arco concedidos 3.9 / 3.7. Esperado de remates: Atlético Madrid 13.95, Real Betis Balompié 16.35, total 30.3; al arco total 9.6. | Atlético concede 14.4 remates y 3.9 al arco (el que menos concede de los dos: Betis concede 13.7 y 3.7). Ninguno se encierra de forma clara; Atlético en casa suele ceder la pelota (a favor de Betis Más, de Atlético Menos). |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | España LaLiga; n local 10, visitante 10, directos 6. | LaLiga, n=10 por equipo; sin ajuste de liga débil. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 3, remates 4, fueras de juego 3; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Atlético Madrid 9.3/6.8, Real Betis Balompié 6.2/9.7; esperado Atlético Madrid 9.5, Real Betis Balompié 6.5, total 16.0; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Atlético Madrid esperado de remates 13.95; Real Betis Balompié 16.35). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Atlético Madrid 2.5/1.0, Real Betis Balompié 2.1/2.5; esperado Atlético Madrid 2.5, Real Betis Balompié 1.55, total 4.05 (n 10/10, directos 6); líneas en el pool: total Más 2.5 @1.38, Atlético Madrid Más 1.5 @1.32, Atlético Madrid Menos 3.5 @1.31. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 31.4; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Adrian Cordero Vega: últimos 20 partidos 4.40 amarillas y 0.10 rojas por partido, 3 penales en esos 20; historial de 97 partidos: 5.13 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro en la zona media (3.5–4.5): neutro. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | LaLiga, Ronda 15; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Sin necesidad especial: Atlético 3.º (34 pts) y Betis 4.º (27 pts) se miran en la tabla; ningún equipo anunciado con rotación (sin onces: sin dato). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Atlético Madrid 10.3/10.1, Real Betis Balompié 10.8/14.4. | Faltas a favor/en contra: Atlético 10.3/10.1, Betis 10.8/14.4 (Betis concede mucho). Favorito (Atlético) comete pocas: coherente con esp 22.8; sin sesgo claro. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo cerrado, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Atlético Madrid 12.35, Real Betis Balompié 10.45, total 22.8. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 15,22,27,21,12,21 -> promedio 19.7; esperado 22.8. Derbi: no. | EN CONTRA de Más faltas (directos ≥1.5 bajo el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Menos 11.5 @1.38 → MEDIA

- **Datos:** esperado 9.6 (colchón 1.9) · p modelo 0.7018 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Atlético Madrid (totales)] 9/10, fallos [12], al filo 1 · V [partidos de Real Betis Balompié (totales)] 8/10, fallos [15,12], al filo 1 · D [directos (totales)] 4/6, fallos [18,18], valores [9,8,9,18,6,18]
- **Apoya:** esp 9.6 con colchón 1.9; Atlético 9/10 y Betis 8/10; guion de ritmo cerrado.
- **Contradice:** Betis es el equipo que más tira al arco de la muestra (6.3 por partido) y en los directos hubo 18 y 18 (promedio 11.3 > 9.6); fallos de 15 y 12 en Betis.
- **Veredicto: media.**

### Tiros al arco · Atlético Madrid · Menos 7.5 @1.33 → MEDIA

- **Datos:** esperado 4.5 (colchón 3.0) · p modelo 0.7275 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que hace] 8/10, fallos [9,10], al filo 0 · V [Real Betis Balompié, lo que concede] 10/10, fallos [—], al filo 0 · D [directos, lo que hizo Atlético Madrid] 4/6, fallos [11,12], valores [5,6,4,11,3,12]
- **Apoya:** Betis concede ≤6 al arco en 10/10 (3.7 de promedio); Atlético 5.3 por partido y 8/10.
- **Contradice:** Atlético hizo 11 y 12 al arco en 2 de los 6 directos y 9-10 en 2 de sus últimos 10; el guion lo pone dominando.
- **Veredicto: media.**

### Tiros al arco · Real Betis Balompié · Más 2.5 @1.31 → SÓLIDA

- **Datos:** esperado 5.1 (colchón 2.6) · p modelo 0.7234 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que concede] 7/10, fallos [1,1,2], al filo 0 · V [Real Betis Balompié, lo que hace] 9/10, fallos [2], al filo 1 · D [directos, lo que hizo Real Betis Balompié] 5/6, fallos [2], valores [4,2,5,7,3,6]
- **Apoya:** Betis 9/10 con al menos 3 al arco (6.3 de promedio); directos 5/6; línea baja contra un esperado de 5.1.
- **Contradice:** Atlético concede ≤2 en 3 de 10 (1,1,2) y el guion es de partido cerrado; solo se cae si Betis no llega.
- **Veredicto: sólida.**

### Remates · total · Más 26.5 @1.32 → MEDIA

- **Datos:** esperado 30.3 (colchón 3.8) · p modelo 0.712 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Atlético Madrid (totales)] 8/10, fallos [23,24], al filo 0 · V [partidos de Real Betis Balompié (totales)] 9/10, fallos [26], al filo 2 · D [directos (totales)] 3/6, fallos [18,20,26], valores [18,20,26,32,34,29]
- **Apoya:** esp 30.3, ambos equipos 8-9 de 10; Betis genera 18.3 remates.
- **Contradice:** Directos 3/6 (promedio 26.5 = la línea; 18 y 20 en dos); guion de ritmo cerrado; Atlético concede solo 14.4.
- **Veredicto: media.**

### Remates · total · Más 27.5 @1.44 → FLOJA

- **Datos:** esperado 30.3 (colchón 2.8) · p modelo 0.6527 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Atlético Madrid (totales)] 8/10, fallos [23,24], al filo 3 · V [partidos de Real Betis Balompié (totales)] 7/10, fallos [27,26,27], al filo 0 · D [directos (totales)] 3/6, fallos [18,20,26], valores [18,20,26,32,34,29]
- **Apoya:** mismo esperado 30.3 y colchón 2.8.
- **Contradice:** Visitante 7/10 con tres fallos en 26-27 (a un remate de la línea), 3 partidos del local justos, directos 3/6 y guion cerrado.
- **Veredicto: floja.**

### Remates · Atlético Madrid · Menos 20.5 @1.4 → SÓLIDA

- **Datos:** esperado 13.95 (colchón 6.55) · p modelo 0.6692 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que hace] 10/10, fallos [—], al filo 3 · V [Real Betis Balompié, lo que concede] 9/10, fallos [25], al filo 0 · D [directos, lo que hizo Atlético Madrid] 6/6, fallos [—], valores [10,12,9,20,10,17]
- **Apoya:** Atlético 10/10 (máximo 20 en 10 partidos), directos 6/6 (≤20), Betis concede solo 13.7 de promedio, colchón 6.55.
- **Contradice:** Tres partidos del Atlético en exactamente 20 (al borde) y un rival superó con 25; el guion lo coloca dominando en casa; Betis con más posesión no lo confirma.
- **Veredicto: sólida.**

### Remates · Real Betis Balompié · Más 9.5 @1.36 → SÓLIDA

- **Datos:** esperado 16.35 (colchón 6.85) · p modelo 0.6854 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que concede] 9/10, fallos [9], al filo 2 · V [Real Betis Balompié, lo que hace] 9/10, fallos [6], al filo 0 · D [directos, lo que hizo Real Betis Balompié] 4/6, fallos [8,8], valores [8,8,17,12,24,12]
- **Apoya:** Betis 9/10 (mínimo 6 una vez), Atlético concede ≥10 en 9/10; esperado 16.35 (colchón 6.85); Betis tiene la pelota.
- **Contradice:** Directos 4/6 (Betis 8 y 8 en dos); si Atlético se adelanta, Betis aún tira más.
- **Veredicto: sólida.**

### Fueras de juego · total · Más 2.5 @1.38 → MEDIA

- **Datos:** esperado 4.05 (colchón 1.55) · p modelo 0.682 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Atlético Madrid (totales)] 7/10, fallos [2,1,2], al filo 2 · V [partidos de Real Betis Balompié (totales)] 9/10, fallos [2], al filo 2 · D [directos (totales)] 6/6, fallos [—], valores [7,3,8,3,4,3]
- **Apoya:** Directos 6/6 (7,3,8,3,4,3); Betis 9/10; esp 4.05, colchón 1.55.
- **Contradice:** Atlético 7/10 con fallos de 2,1,2 y dos partidos al filo; Betis «viene bajando» (3.7 en los últimos 3 contra 4.6); mercado ajeno al guion y dependiente del arbitraje.
- **Veredicto: media.**

### Fueras de juego · Atlético Madrid · Más 1.5 @1.32 → MEDIA

- **Datos:** esperado 2.5 (colchón 1.0) · p modelo 0.717 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que hace] 7/10, fallos [0,1,0], al filo 2 · V [Real Betis Balompié, lo que concede] 8/10, fallos [1,1], al filo 3 · D [directos, lo que hizo Atlético Madrid] 5/6, fallos [1], valores [6,3,4,2,1,3]
- **Apoya:** Atlético hace 2.5 de promedio, directos 5/6 y Betis cede ≥2 en 8/10.
- **Contradice:** Atlético hizo 0 en 2 partidos y 1 en uno de 10; si Atlético ataca poco cae.
- **Veredicto: media.**

### Fueras de juego · Atlético Madrid · Menos 3.5 @1.31 → FLOJA

- **Datos:** esperado 2.5 (colchón 1.0) · p modelo 0.7316 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Atlético Madrid, lo que hace] 7/10, fallos [5,5,4], al filo 2 · V [Real Betis Balompié, lo que concede] 8/10, fallos [4,4], al filo 3 · D [directos, lo que hizo Atlético Madrid] 4/6, fallos [6,4], valores [6,3,4,2,1,3]
- **Apoya:** Atlético ≤3 en 7/10; Betis cede ≤3 en 8/10.
- **Contradice:** Atlético hizo 5,5,4 en 3 de 10 y 6 y 4 en 2 de 6 directos; se pisa con «Atlético fueras Más 1.5» (ventana 2-3).
- **Veredicto: floja.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 22.8 (local 12.35, visitante 10.45). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 12.5 @1.7: esp 12.35, colchón -0.15, L 3/10, V 5/10, D 1 de 6, cumple no.
- local Menos 12.5 @2.07: esp 12.35, colchón +0.15, L 7/10, V 5/10, D 5 de 6, cumple no.
- total Más 23.5 @1.78: esp 22.8, colchón -0.7, L 2/10, V 5/10, D 1 de 6, cumple no.
- total Menos 23.5 @1.98: esp 22.8, colchón +0.7, L 8/10, V 5/10, D 5 de 6, cumple no.
- visitante Más 10.5 @1.75: esp 10.45, colchón -0.05, L 4/10, V 5/10, D 2 de 6, cumple no.
- visitante Menos 10.5 @2.0: esp 10.45, colchón +0.05, L 6/10, V 5/10, D 4 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Atlético remates Menos 20.5 + Atlético tiros al arco Menos 7.5: dos «Menos» del mismo equipo, caen juntos si Atlético domina; regla: máximo una.
- Betis remates Más 9.5 + Betis tiros al arco Más 2.5: mismo guion (Betis genera), no se contradicen pero son casi una sola apuesta; elegir una.
- Atlético fueras Más 1.5 + Atlético fueras Menos 3.5: ventana 2-3, excluyentes entre sí en la práctica; tampoco conviene Atlético remates Menos 20.5 + fueras Atlético Más 1.5 (si Atlético ataca poco, hace menos fueras).
- Remates totales Más 26.5/27.5 + tiros al arco totales Menos 11.5: volumen alto sin llegada; tensión (se cumplen a la vez solo si hay muchos remates lejanos).
- Remates totales Más + Atlético remates Menos 20.5: compatibles solo si Betis pone ≥7; en la misma dirección que Betis Más 9.5.

## Predicción comprobable para el `guion`

- Betis remata 10 o más veces (esp 16.4; mínimo 6 en 10 partidos).
- Atlético remata 20 o menos veces (esp 13.95; máximo 20 en 10 partidos).
- Fueras de juego totales ≥3 (esp 4.05; directos 6/6).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Remates Real Betis Balompié Más 9.5 @1.36 (esp 16.35, colchón 6.85, p modelo 0.6854): Betis 9/10 y Atlético concede ≥10 en 9/10; sólida.
- Tiros al arco Real Betis Balompié Más 2.5 @1.31 (esp 5.1, colchón 2.6, p modelo 0.7234): Betis ≥3 al arco, 9/10 y directos 5/6; sólida (línea baja).
- Remates Atlético Madrid Menos 20.5 @1.4 (esp 13.95, colchón 6.55, p modelo 0.6692): Atlético ≤20, 10/10 y directos 6/6; sólida pero 3 partidos en 20 justos.
