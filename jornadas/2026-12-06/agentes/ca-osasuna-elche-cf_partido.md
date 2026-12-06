# Lectura de partido — CA Osasuna - Elche CF (España LaLiga, 2026-12-06 08:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_ca-osasuna-elche-cf.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_ca-osasuna-elche-cf.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco total Más 6.5; remates total Más 22.5; tiros al arco CA Osasuna Menos 5.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión CA Osasuna 47.5 % / Elche CF 55.0 %; remates a favor 15.0/14.5; al arco 4.9/5.0; xG 1.42/1.33. Guion repo: domina local, ritmo sin definir. | Osasuna 14.º y Elche 19.º; Osasuna posesión 47.5 % (15.0 remates, concede 12.7) y Elche 55.0 % (14.5, concede 14.3); tiros al arco 4.9/3.3 contra 5.0/3.9. Guion: «domina local». Los datos no muestran dominio local claro. |
| R2 | Necesidad de ganar / empate / rotación | LaLiga, Ronda 15 · Elche CF 19.º de 20 (zona baja). Tabla: «LaLiga 26/27»: CA Osasuna 14.º (16 pts, 14 PJ, GF 14 GC 24) · Elche CF 19.º (11 pts, 14 PJ, GF 17 GC 24). Derbi: no; decisivo: no. | Elche en zona baja (11 pts) necesita ganar; Osasuna 16 pts. Sin rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos CA Osasuna 12.7 / Elche CF 14.3; al arco concedidos 3.3 / 3.9. Esperado de remates: CA Osasuna 14.65, Elche CF 13.6, total 28.25; al arco total 8.55. | Osasuna concede 3.3 al arco y 12.7 remates; Elche concede 3.9 y 14.3. Elche tiene buena pelota pero genera poco al arco rival. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | España LaLiga; n local 10, visitante 10, directos 5. | LaLiga, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: CA Osasuna 6.7/8.0, Elche CF 8.4/8.2; esperado CA Osasuna 7.45, Elche CF 8.2, total 15.65; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (CA Osasuna esperado de remates 14.65; Elche CF 13.6). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: CA Osasuna 2.3/1.3, Elche CF 1.2/3.8; esperado CA Osasuna 3.07, Elche CF 1.27, total 4.33 (n 9/10, directos 4); sin línea de fueras con cumple en 1.30–1.55 en el pool. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 33.0; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Mateo Busquets Ferrer: últimos 20 partidos 4.70 amarillas y 0.30 rojas por partido, 6 penales en esos 20; historial de 101 partidos: 5.36 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro amarillero (≥4.5): A FAVOR de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | LaLiga, Ronda 15 · Elche CF 19.º de 20 (zona baja); derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Elche en zona baja (11 pts) necesita ganar; Osasuna 16 pts. Sin rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: CA Osasuna 16.0/10.0, Elche CF 12.4/14.3. | Faltas: Osasuna 16.0/10.0 (muy alto), Elche 12.4/14.3 (esp 26.4, en el umbral alto ≥26); árbitro Busquets Ferrer 4.7 amarillas y 6 penales en 20. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo sin definir, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado CA Osasuna 15.15, Elche CF 11.2, total 26.35. | A FAVOR de Más faltas (≥26). |
| F6 | Rivalidad e historial entre los dos | Directos (5): faltas totales 31,32,22,28,31 -> promedio 28.8; esperado 26.35. Derbi: no. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=5 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 6.5 @1.36 → MEDIA

- **Datos:** esperado 8.55 (colchón 2.05) · p modelo 0.7046 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de CA Osasuna (totales)] 8/10, fallos [2,5], al filo 1 · V [partidos de Elche CF (totales)] 7/10, fallos [4,6,2], al filo 1 · D [directos (totales)] 4/5, fallos [6], valores [7,6,7,8,7]
- **Apoya:** Esp 8.55 (colchón 2.05), 8/10 y 7/10, directos 4/5.
- **Contradice:** los partidos de Osasuna «bajan» (5.7 al arco totales en los últimos 3 contra 8.2); Elche fallos 4,6,2; directos con un 6.
- **Veredicto: media.**

### Tiros al arco · CA Osasuna · Menos 5.5 @1.38 → FLOJA

- **Datos:** esperado 4.4 (colchón 1.1) · p modelo 0.6906 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [CA Osasuna, lo que hace] 7/10, fallos [6,12,7], al filo 3 · V [Elche CF, lo que concede] 8/10, fallos [9,6], al filo 2 · D [directos, lo que hizo CA Osasuna] 4/5, fallos [6], valores [2,2,6,4,3]
- **Apoya:** Elche concede ≤5 en 8/10, directos 4/5, esp 4.4.
- **Contradice:** Colchón 1.1, Osasuna 7/10 con 6,12,7 y 3 partidos justos; es «Menos» de un local que el guion pone dominando.
- **Veredicto: floja.**

### Remates · total · Más 22.5 @1.34 → FLOJA

- **Datos:** esperado 28.25 (colchón 5.75) · p modelo 0.7154 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de CA Osasuna (totales)] 9/10, fallos [16], al filo 0 · V [partidos de Elche CF (totales)] 7/10, fallos [22,21,20], al filo 0 · D [directos (totales)] 2/5, fallos [21,21,20], valores [23,21,29,21,20]
- **Apoya:** Esp 28.25 (colchón 5.75), Osasuna 9/10, Elche 7/10.
- **Contradice:** Directos 2/5 (23,21,29,21,20: promedio 22.8, tres de cinco no la pasan); Elche con 22,21,20 al filo.
- **Veredicto: floja.**

### Remates · total · Más 23.5 @1.5 → FLOJA

- **Datos:** esperado 28.25 (colchón 4.75) · p modelo 0.6418 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de CA Osasuna (totales)] 9/10, fallos [16], al filo 0 · V [partidos de Elche CF (totales)] 7/10, fallos [22,21,20], al filo 1 · D [directos (totales)] 1/5, fallos [23,21,21,20], valores [23,21,29,21,20]
- **Apoya:** Mismo esperado, colchón 4.75, cuota 1.50.
- **Contradice:** Directos 1/5; Elche 7/10 (22,21,20); 23.5 es más difícil que 22.5 con la misma muestra.
- **Veredicto: floja.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 26.35 (local 15.15, visitante 11.2). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 14.5 @1.88: esp 15.15, colchón +0.65, L 7/10, V 4/10, D 4 de 5, cumple no.
- local Menos 14.5 @1.87: esp 15.15, colchón -0.65, L 3/10, V 6/10, D 1 de 5, cumple no.
- total Más 26.5 @1.83: esp 26.35, colchón -0.15, L 5/10, V 4/10, D 4 de 5, cumple no.
- total Menos 26.5 @1.91: esp 26.35, colchón +0.15, L 5/10, V 6/10, D 1 de 5, cumple no.
- visitante Más 12.5 @2.05: esp 11.2, colchón -1.3, L 1/10, V 4/10, D 4 de 5, cumple no.
- visitante Menos 12.5 @1.72: esp 11.2, colchón +1.3, L 9/10, V 6/10, D 1 de 5, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Remates totales Más 22.5/23.5: son la misma pata con dos líneas; no combinar las dos.
- Osasuna tiros al arco Menos 5.5 + tiros al arco totales Más 6.5: compatible solo si Elche aporta ≥3; tensión.
- Osasuna tiros al arco Menos 5.5 + guion «domina local»: contradicción de lectura.

## Predicción comprobable para el `guion`

- Remates totales ≥22 (esp 28.25; directos 22.8, vigilar).
- Tiros al arco totales ≥7.
- Osasuna ≥4 tiros al arco.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco total Más 6.5 @1.36 (esp 8.55, colchón 2.05, p modelo 0.7046): 8/10 y 7/10, directos 4/5; media.
- Remates total Más 22.5 @1.34 (esp 28.25, colchón 5.75, p modelo 0.7154): 9/10 y 7/10 pero directos 2/5; floja.
- Tiros al arco CA Osasuna Menos 5.5 @1.38 (esp 4.4, colchón 1.1, p modelo 0.6906): 7/10 y 8/10 con colchón 1.1; floja.
