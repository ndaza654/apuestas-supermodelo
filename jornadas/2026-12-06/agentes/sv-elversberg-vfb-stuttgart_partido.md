# Lectura de partido — SV Elversberg - VfB Stuttgart (Alemania Bundesliga, 2026-12-06 11:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_sv-elversberg-vfb-stuttgart.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_sv-elversberg-vfb-stuttgart.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:15 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco total Menos 12.5; tiros al arco VfB Stuttgart Menos 7.5; fueras de juego VfB Stuttgart Menos 2.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 1, fueras de juego 3 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión SV Elversberg 51.7 % / VfB Stuttgart 53.2 %; remates a favor 13.6/16.6; al arco 4.0/5.1; xG 1.36/1.79. Guion repo: domina visitante, ritmo sin definir. | Stuttgart 11.º (14 pts) frente a Elversberg 15.º (13 pts): parejos. Posesión Elversberg 51.7 %, Stuttgart 53.2 %; remates 13.6 contra 16.6 (concede 16.6 y 17.8); tiros al arco 4.0 contra 5.1. Guion: «domina visitante». Sin directos (n=0). A favor de Stuttgart por volumen. |
| R2 | Necesidad de ganar / empate / rotación | Bundesliga, Ronda 12. Tabla: «Bundesliga 26/27»: SV Elversberg 15.º (13 pts, 11 PJ, GF 17 GC 24) · VfB Stuttgart 11.º (14 pts, 11 PJ, GF 17 GC 17). Derbi: no; decisivo: no. | Ninguno con necesidad extrema; sin rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos SV Elversberg 16.6 / VfB Stuttgart 17.8; al arco concedidos 4.4 / 5.3. Esperado de remates: SV Elversberg 15.7, VfB Stuttgart 16.6, total 32.3; al arco total 9.4. | Ninguno se encierra: remates concedidos 16.6 (Elversberg) y 17.8 (Stuttgart); xG concedido 2.03 y 1.71. Defensas permeables: sostiene los Más de totales, no los Menos. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina visitante). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Alemania Bundesliga; n local 10, visitante 10, directos 0. | Bundesliga, n=10; sin ajuste; sin directos en la muestra (n=0). |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 1, fueras de juego 3; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: SV Elversberg 6.9/8.3, VfB Stuttgart 7.6/9.1; esperado SV Elversberg 8.0, VfB Stuttgart 7.95, total 15.95; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (SV Elversberg esperado de remates 15.7; VfB Stuttgart 16.6). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: SV Elversberg 2.2/1.8, VfB Stuttgart 1.4/1.2; esperado SV Elversberg 1.71, VfB Stuttgart 1.62, total 3.33 (n 10/9, directos 0); líneas en el pool: total Menos 4.5 @1.33, SV Elversberg Menos 2.5 @1.3, VfB Stuttgart Menos 2.5 @1.3. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 37.8; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Max Burda: últimos 20 partidos 4.95 amarillas y 0.10 rojas por partido, 10 penales en esos 20; historial de 63 partidos: 4.52 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro amarillero (≥4.5): A FAVOR de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Bundesliga, Ronda 12; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Ninguno con necesidad extrema; sin rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: SV Elversberg 11.4/11.5, VfB Stuttgart 11.7/10.1. | Faltas: Elversberg 11.4/11.5, Stuttgart 11.7/10.1 (esp 22.35); árbitro Burda con 10 penales en 20 partidos (muy alto). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo sin definir, domina visitante. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado SV Elversberg 10.75, VfB Stuttgart 11.6, total 22.35. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Sin directos en la muestra (n=0). | SIN DATO. |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Menos 12.5 @1.39 → SÓLIDA

- **Datos:** esperado 9.4 (colchón 3.1) · p modelo 0.689 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de SV Elversberg (totales)] 8/10, fallos [13,16], al filo 1 · V [partidos de VfB Stuttgart (totales)] 9/10, fallos [15], al filo 1 · D [directos (totales)] 0/0 (sin directos)
- **Apoya:** Esp 9.4 (colchón 3.1), 8/10 y 9/10; ambos concedidos ~4.4-5.3.
- **Contradice:** Sin directos; Elversberg fallos de 13 y 16; Stuttgart hace 5.1.
- **Veredicto: sólida.**

### Tiros al arco · VfB Stuttgart · Menos 7.5 @1.3 → SÓLIDA

- **Datos:** esperado 4.75 (colchón 2.75) · p modelo 0.7383 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [SV Elversberg, lo que concede] 9/10, fallos [8], al filo 0 · V [VfB Stuttgart, lo que hace] 9/10, fallos [8], al filo 1 · D [directos, lo que hizo VfB Stuttgart] 0/0 (sin directos)
- **Apoya:** Stuttgart ≤7 en 9/10 (5.1), Elversberg concede ≤7 en 9/10; esp 4.75 (colchón 2.75).
- **Contradice:** Es un «Menos» del equipo que el guion pone dominando; fallos de 8; sin directos.
- **Veredicto: sólida.**

### Remates · VfB Stuttgart · Menos 19.5 @1.34 → MEDIA

- **Datos:** esperado 16.6 (colchón 2.9) · p modelo 0.6981 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [SV Elversberg, lo que concede] 8/10, fallos [29,28], al filo 3 · V [VfB Stuttgart, lo que hace] 9/10, fallos [26], al filo 2 · D [directos, lo que hizo VfB Stuttgart] 0/0 (sin directos)
- **Apoya:** Stuttgart 9/10, Elversberg concede ≤19 en 8/10, esp 16.6.
- **Contradice:** Stuttgart 16.6 por partido y dominador del guion; rivales de Elversberg 29 y 28; 3 y 2 partidos al filo; sin directos.
- **Veredicto: media.**

### Fueras de juego · total · Menos 4.5 @1.33 → MEDIA

- **Datos:** esperado 3.33 (colchón 1.17) · p modelo 0.7183 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de SV Elversberg (totales)] 7/10, fallos [6,5,10], al filo 2 · V [partidos de VfB Stuttgart (totales)] 8/9, fallos [5], al filo 2 · D [directos (totales)] 0/0 (sin directos)
- **Apoya:** Esp 3.33, Stuttgart 8/9, Elversberg 7/10.
- **Contradice:** Elversberg con 6,5,10; sin directos; colchón 1.17.
- **Veredicto: media.**

### Fueras de juego · SV Elversberg · Menos 2.5 @1.3 → MEDIA

- **Datos:** esperado 1.71 (colchón 0.79) · p modelo 0.7377 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [SV Elversberg, lo que hace] 7/10, fallos [4,3,7], al filo 3 · V [VfB Stuttgart, lo que concede] 9/9, fallos [—], al filo 4 · D [directos, lo que hizo SV Elversberg] 0/0 (sin directos)
- **Apoya:** Stuttgart cede ≤2 en 9/9, esp 1.71.
- **Contradice:** Elversberg 7/10 (4,3,7); colchón 0.79; sin directos.
- **Veredicto: media.**

### Fueras de juego · VfB Stuttgart · Menos 2.5 @1.3 → MEDIA

- **Datos:** esperado 1.62 (colchón 0.88) · p modelo 0.7384 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [SV Elversberg, lo que concede] 9/10, fallos [3], al filo 7 · V [VfB Stuttgart, lo que hace] 8/9, fallos [3], al filo 4 · D [directos, lo que hizo VfB Stuttgart] 0/0 (sin directos)
- **Apoya:** Stuttgart ≤2 en 8/9, Elversberg cede ≤2 en 9/10; esp 1.62.
- **Contradice:** 7 partidos al filo (exactamente 2); colchón 0.88.
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 22.35 (local 10.75, visitante 11.6). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 10.5 @1.75: esp 10.75, colchón +0.25, L 5/10, V 3/10, D sin directos, cumple no.
- local Menos 10.5 @2.02: esp 10.75, colchón -0.25, L 5/10, V 7/10, D sin directos, cumple no.
- total Más 22.5 @1.93: esp 22.35, colchón -0.15, L 6/10, V 3/10, D sin directos, cumple no.
- total Menos 22.5 @1.82: esp 22.35, colchón +0.15, L 4/10, V 7/10, D sin directos, cumple no.
- visitante Más 11.5 @1.93: esp 11.6, colchón +0.1, L 4/10, V 5/10, D sin directos, cumple no.
- visitante Menos 11.5 @1.8: esp 11.6, colchón -0.1, L 6/10, V 5/10, D sin directos, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Stuttgart tiros al arco Menos 7.5 + Stuttgart remates Menos 19.5: dos «Menos» del mismo equipo (máximo una); ambos contra el guion «domina visitante».
- Tiros al arco totales Menos 12.5 + Stuttgart tiros al arco Menos 7.5: el total contiene al equipo; casi redundantes.
- Fueras totales Menos 4.5 + fueras Menos de equipo 2.5: se pisan (si uno hace 3, el total se acerca).
- Tiros al arco Menos + remates esperados altos (32.3 en total): tensión leve; el volumen propio sí llega.

## Predicción comprobable para el `guion`

- Tiros al arco totales ≤12.
- Stuttgart ≤7 tiros al arco.
- Fueras totales ≤4.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco total Menos 12.5 @1.39 (esp 9.4, colchón 3.1, p modelo 0.689): 8/10 y 9/10, colchón 3.1; sólida (sin directos).
- Tiros al arco VfB Stuttgart Menos 7.5 @1.3 (esp 4.75, colchón 2.75, p modelo 0.7383): 9/10 y 9/10, colchón 2.75; sólida pero «Menos» del dominador.
- Fueras de juego VfB Stuttgart Menos 2.5 @1.3 (esp 1.62, colchón 0.88, p modelo 0.7384): 9/10 y 8/9; media (7 partidos al filo).
