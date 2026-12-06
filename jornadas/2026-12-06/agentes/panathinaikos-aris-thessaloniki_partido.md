# Lectura de partido — Panathinaikos - Aris Thessaloniki (Grecia Super League 1, 2026-12-06 10:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_panathinaikos-aris-thessaloniki.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_panathinaikos-aris-thessaloniki.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco total Menos 10.5; tiros al arco Panathinaikos Menos 7.5; fueras de juego Aris Thessaloniki Más 0.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 4, fueras de juego 2, saques de meta 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Panathinaikos 56.7 % / Aris Thessaloniki 55.7 %; remates a favor 15.5/15.3; al arco 5.9/4.3; xG 1.86/1.57. Guion repo: domina local, ritmo abierto. | Panathinaikos líder (1.º, 33 pts, GF 28 GC 5) con posesión 56.7 %, 15.5 remates a favor y solo 8.8 en contra; Aris también tiene pelota (55.7 %, 15.3 a favor, 10.4 en contra). Guion: «domina local, ritmo abierto». A favor de Panathinaikos como dominador; en contra de los «Menos» de sus remates/tiros al arco (línea contra el guion). |
| R2 | Necesidad de ganar / empate / rotación | Stoiximan Super League, Ronda 13 · Panathinaikos 1.º de 14 (arriba). Tabla: «Super League 26/27»: Panathinaikos 1.º (33 pts, 12 PJ, GF 28 GC 5) · Aris Thessaloniki 5.º (22 pts, 12 PJ, GF 17 GC 19). Derbi: no; decisivo: no. | Líder (11 puntos sobre Aris 5.º) sin urgencia; sin rotación anunciada (sin onces: sin dato). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Panathinaikos 8.8 / Aris Thessaloniki 10.4; al arco concedidos 2.8 / 3.3. Esperado de remates: Panathinaikos 12.95, Aris Thessaloniki 12.05, total 25.0; al arco total 8.15. | Panathinaikos concede apenas 8.8 remates y 2.8 al arco; Aris concede 10.4 y 3.3: ambos defienden bien, el esperado de remates (25.0) queda por debajo de los 26.5 de Betano. A favor de los Menos de totales y de Aris Más bajo. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina local). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Grecia Super League 1; n local 10, visitante 10, directos 5. | Liga griega: «promedios de ligas débiles no viajan» (ficha de remates): las X de 10 vienen de una liga de nivel menor y con rivales muy desiguales (Panathinaikos concede 2-3 al arco por partido); confianza algo menor. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 4, fueras de juego 2, saques de meta 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Panathinaikos 5.0/8.3, Aris Thessaloniki 6.6/9.3; esperado Panathinaikos 7.15, Aris Thessaloniki 7.45, total 14.6; líneas en el pool: total Menos 16.5 @1.44, Aris Thessaloniki Menos 10.5 @1.39. | EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Panathinaikos esperado de remates 12.95; Aris Thessaloniki 12.05). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Panathinaikos 1.6/2.2, Aris Thessaloniki 1.9/1.2; esperado Panathinaikos 1.41, Aris Thessaloniki 2.04, total 3.46 (n 10/9, directos 6); líneas en el pool: Panathinaikos Menos 2.5 @1.47, Aris Thessaloniki Más 0.5 @1.33. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 40.75; Betano ofrece 3 líneas de saques de banda en este partido (ninguna cumple 7 de 10 en ambos en 1.25–1.62). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Christos Vergetis: últimos 20 partidos 5.00 amarillas y 0.20 rojas por partido, 5 penales en esos 20; historial de 59 partidos: 5.58 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro amarillero (≥4.5): A FAVOR de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Stoiximan Super League, Ronda 13 · Panathinaikos 1.º de 14 (arriba); derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Líder (11 puntos sobre Aris 5.º) sin urgencia; sin rotación anunciada (sin onces: sin dato). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Panathinaikos 16.9/14.3, Aris Thessaloniki 15.2/14.6. | Alto volumen de faltas: Panathinaikos 16.9/14.3, Aris 15.2/14.6 (esp 30.5, muy por encima del umbral 26 que sube tarjetas). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo abierto, domina local. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Panathinaikos 15.75, Aris Thessaloniki 14.75, total 30.5. | A FAVOR de Más faltas (≥26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 30,25,28,30,24,23 -> promedio 26.7; esperado 30.5. Derbi: no. | EN CONTRA de Más faltas (directos ≥1.5 bajo el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Menos 10.5 @1.36 → SÓLIDA

- **Datos:** esperado 8.15 (colchón 2.35) · p modelo 0.7073 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Panathinaikos (totales)] 9/10, fallos [17], al filo 2 · V [partidos de Aris Thessaloniki (totales)] 8/10, fallos [12,13], al filo 1 · D [directos (totales)] 5/6, fallos [11], valores [10,4,11,7,8,6]
- **Apoya:** esp 8.15 (colchón 2.35), Panathinaikos 9/10, Aris 8/10, directos 5/6; ambos concedidos bajos (2.8 y 3.3).
- **Contradice:** Guion de ritmo abierto; Panathinaikos hace 5.9 por partido; fallos de 17 (outlier), 12 y 13.
- **Veredicto: sólida.**

### Tiros al arco · Panathinaikos · Menos 7.5 @1.3 → SÓLIDA

- **Datos:** esperado 4.6 (colchón 2.9) · p modelo 0.7483 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que hace] 8/10, fallos [8,12], al filo 2 · V [Aris Thessaloniki, lo que concede] 10/10, fallos [—], al filo 0 · D [directos, lo que hizo Panathinaikos] 6/6, fallos [—], valores [6,3,7,4,2,5]
- **Apoya:** Aris concede ≤6 en 10/10 y Panathinaikos 8/10; directos 6/6; esp 4.6.
- **Contradice:** Panathinaikos ataca 5.9 al arco y llegó a 8 y 12; es un «Menos» del dominador del guion.
- **Veredicto: sólida.**

### Remates · total · Menos 29.5 @1.39 → MEDIA

- **Datos:** esperado 25.0 (colchón 4.5) · p modelo 0.6798 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Panathinaikos (totales)] 8/10, fallos [33,31], al filo 1 · V [partidos de Aris Thessaloniki (totales)] 7/10, fallos [30,33,34], al filo 1 · D [directos (totales)] 5/5, fallos [—], valores [22,23,28,24,25]
- **Apoya:** esp 25.0 (colchón 4.5), directos 5/5 (22-28), ambas defensas concedidas bajas.
- **Contradice:** Visitante 7/10 con 30,33,34; guion «ritmo abierto» en contra; liga menor.
- **Veredicto: media.**

### Remates · Panathinaikos · Menos 18.5 @1.47 → MEDIA

- **Datos:** esperado 12.95 (colchón 5.55) · p modelo 0.6426 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que hace] 7/10, fallos [20,24,23], al filo 0 · V [Aris Thessaloniki, lo que concede] 10/10, fallos [—], al filo 0 · D [directos, lo que hizo Panathinaikos] 5/5, fallos [—], valores [13,10,14,11,15]
- **Apoya:** Aris concede ≤16 en 10/10, directos 5/5 (13,10,14,11,15), esp 12.95.
- **Contradice:** Panathinaikos hizo 20, 24 y 23 en 3 de 10 (7/10); dominador del guion; «Menos de un equipo» cae si el guion se invierte.
- **Veredicto: media.**

### Remates · Panathinaikos · Menos 19.5 @1.31 → MEDIA

- **Datos:** esperado 12.95 (colchón 6.55) · p modelo 0.7187 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que hace] 7/10, fallos [20,24,23], al filo 0 · V [Aris Thessaloniki, lo que concede] 10/10, fallos [—], al filo 0 · D [directos, lo que hizo Panathinaikos] 5/5, fallos [—], valores [13,10,14,11,15]
- **Apoya:** Mismos datos que 18.5 (7/10, 10/10, directos 5/5), colchón 6.55.
- **Contradice:** Mismos 3 fallos (20,24,23); cuota 1.31 en lugar de 1.47: más barata con idéntica regularidad.
- **Veredicto: media.**

### Remates · Aris Thessaloniki · Más 8.5 @1.44 → MEDIA

- **Datos:** esperado 12.05 (colchón 3.55) · p modelo 0.6579 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que concede] 7/10, fallos [7,3,3], al filo 4 · V [Aris Thessaloniki, lo que hace] 9/10, fallos [5], al filo 1 · D [directos, lo que hizo Aris Thessaloniki] 5/5, fallos [—], valores [9,13,14,13,10]
- **Apoya:** Aris 9/10 (mínimo 5 una vez), directos 5/5 (9-14), Aris 15.3 de promedio.
- **Contradice:** Panathinaikos concede solo 8.8 (la línea está en su promedio): 4 de 10 de sus partidos terminaron justo en 9; fallos de 7,3,3.
- **Veredicto: media.**

### Fueras de juego · Panathinaikos · Menos 2.5 @1.47 → MEDIA

- **Datos:** esperado 1.41 (colchón 1.09) · p modelo 0.6564 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que hace] 8/10, fallos [4,3], al filo 3 · V [Aris Thessaloniki, lo que concede] 8/9, fallos [3], al filo 2 · D [directos, lo que hizo Panathinaikos] 5/6, fallos [3], valores [0,0,1,3,0,0]
- **Apoya:** Panathinaikos ≤2 en 8/10, esp 1.41.
- **Contradice:** Colchón 1.09 y cuota 1.47: hizo 4 y 3 en dos partidos y 3 en un directo; es el dominador y ataca en profundidad.
- **Veredicto: media.**

### Fueras de juego · Aris Thessaloniki · Más 0.5 @1.33 → SÓLIDA

- **Datos:** esperado 2.04 (colchón 1.54) · p modelo 0.7104 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que concede] 8/10, fallos [0,0], al filo 1 · V [Aris Thessaloniki, lo que hace] 8/9, fallos [0], al filo 5 · D [directos, lo que hizo Aris Thessaloniki] 6/6, fallos [—], valores [5,3,1,5,2,1]
- **Apoya:** Aris ≥1 en 8/9, Panathinaikos cede ≥1 en 8/10, directos 6/6, esp 2.04; línea mínima.
- **Contradice:** Solo cae con 0 fueras (2 de 19 partidos).
- **Veredicto: sólida.**

### Saques de meta · total · Menos 16.5 @1.44 → MEDIA

- **Datos:** esperado 14.6 (colchón 1.9) · p modelo 0.6546 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Panathinaikos (totales)] 8/10, fallos [19,20], al filo 1 · V [partidos de Aris Thessaloniki (totales)] 7/10, fallos [20,20,21], al filo 3 · D [directos (totales)] 5/5, fallos [—], valores [12,15,14,8,14]
- **Apoya:** Directos 5/5 (8-15), esp 14.6, ambos 8 y 7 de 10.
- **Contradice:** Visitante 7/10 con 20,20,21; 3 partidos justos en 16; «ritmo abierto» del guion.
- **Veredicto: media.**

### Saques de meta · Aris Thessaloniki · Menos 10.5 @1.39 → MEDIA

- **Datos:** esperado 7.45 (colchón 3.05) · p modelo 0.6792 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Panathinaikos, lo que concede] 8/10, fallos [15,18], al filo 0 · V [Aris Thessaloniki, lo que hace] 9/10, fallos [13], al filo 1 · D [directos, lo que hizo Aris Thessaloniki] 4/5, fallos [11], valores [7,6,11,5,6]
- **Apoya:** Aris ≤10 en 9/10 (promedio 6.6), esp 7.45 (colchón 3.05), directos 4/5.
- **Contradice:** Panathinaikos remata 15.5 por partido: sus remates desviados son los saques de meta de Aris; fallos de 15 y 18 en los rivales de Panathinaikos.
- **Veredicto: media.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 30.5 (local 15.75, visitante 14.75). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 15.5 @1.75: esp 15.75, colchón +0.25, L 4/10, V 3/10, D 1 de 6, cumple no.
- local Menos 15.5 @2.0: esp 15.75, colchón -0.25, L 6/10, V 7/10, D 5 de 6, cumple no.
- total Más 30.5 @1.8: esp 30.5, colchón +0.0, L 4/10, V 3/10, D 0 de 6, cumple no.
- total Menos 30.5 @1.93: esp 30.5, colchón +0.0, L 6/10, V 7/10, D 6 de 6, cumple no.
- visitante Más 14.5 @1.75: esp 14.75, colchón +0.25, L 5/10, V 6/10, D 2 de 6, cumple no.
- visitante Menos 14.5 @2.0: esp 14.75, colchón -0.25, L 5/10, V 4/10, D 4 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Panathinaikos remates Menos 18.5/19.5 + Panathinaikos tiros al arco Menos 7.5: dos «Menos» del mismo equipo (máximo una) y ambos contra el guion del dominador.
- Panathinaikos remates Menos + Aris saques de meta Menos 10.5: mismo motor (que Panathinaikos tire poco); se pisan.
- Remates totales Menos 29.5 + tiros al arco totales Menos 10.5 + saques de meta totales Menos 16.5: los tres son «partido de poco volumen»; caen juntos si el ritmo es abierto como dice el guion.
- Aris fueras Más 0.5 + Panathinaikos fueras Menos 2.5: coherentes (Panathinaikos domina, Aris contragolpea) pero ambas dependen de un solo guion.
- Aris remates Más 8.5 + Panathinaikos remates Menos 18.5: coherentes entre sí; chocan con «domina local».

## Predicción comprobable para el `guion`

- Aris cobra al menos 1 fuera de juego.
- Tiros al arco totales ≤10 (esp 8.15).
- Panathinaikos ≤19 remates (esp 12.95; directos 10-15).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco total Menos 10.5 @1.36 (esp 8.15, colchón 2.35, p modelo 0.7073): 9/10 y 8/10, directos 5/6; sólida.
- Tiros al arco Panathinaikos Menos 7.5 @1.3 (esp 4.6, colchón 2.9, p modelo 0.7483): Aris concede ≤6 en 10/10, directos 6/6; sólida pero «Menos» del dominador.
- Fueras de juego Aris Thessaloniki Más 0.5 @1.33 (esp 2.04, colchón 1.54, p modelo 0.7104): 8/9 y 8/10, directos 6/6; sólida (línea mínima).
