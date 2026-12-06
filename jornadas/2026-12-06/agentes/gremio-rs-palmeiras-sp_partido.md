# Lectura de partido — Gremio RS - Palmeiras SP (Brasil Copa do Brasil, 2026-12-06 14:00 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_gremio-rs-palmeiras-sp.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_gremio-rs-palmeiras-sp.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: saques de meta Gremio RS Más 7.5; fueras de juego total Menos 3.5; remates total Más 24.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 2, fueras de juego 1, saques de meta 1 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Gremio RS 36.3 % / Palmeiras SP 51.7 %; remates a favor 12.3/17.5; al arco 4.1/5.0; xG 1.36/2.07. Guion repo: domina visitante, ritmo cerrado. | Palmeiras domina: posesión 51.7 % contra 36.3 % de Gremio, remates 17.5 contra 12.3 (concede 11.7 contra 16.0), xG 2.07 contra 1.36. En los 6 directos Palmeiras remató más (22.2 contra 10.2). Guion: «domina visitante, ritmo cerrado» (final). A favor de Palmeiras Más y de Gremio con muchos saques de meta. |
| R2 | Necesidad de ganar / empate / rotación | Copa do Brasil, Final. Tabla: sin tabla en Sofascore (partido a eliminación: final). Derbi: no; decisivo: sí. | Final de la Copa do Brasil (decisivo, importancia alta); no se leyó si es ida/vuelta ni formato. Sin rotación leída (sin onces). |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Gremio RS 16.0 / Palmeiras SP 11.7; al arco concedidos 4.8 / 4.1. Esperado de remates: Gremio RS 12.0, Palmeiras SP 16.75, total 28.75; al arco total 9.0. | Gremio concede 16.0 remates y 4.8 al arco y tiene solo 36 % de posesión (se encierra y despeja: 10.5 saques de meta por partido). Palmeiras concede 11.7 y 4.1. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina visitante). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Brasil Copa do Brasil; n local 10, visitante 10, directos 6. | Copa do Brasil: partido a eliminación; las X de 10 mezclan liga y copa. Sin tabla. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 2, fueras de juego 1, saques de meta 1; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Gremio RS 10.5/6.2, Palmeiras SP 8.1/11.7; esperado Gremio RS 11.1, Palmeiras SP 7.15, total 18.25; líneas en el pool: Gremio RS Más 7.5 @1.34. | EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Gremio RS esperado de remates 12.0; Palmeiras SP 16.75). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Gremio RS 1.0/0.8, Palmeiras SP 1.3/0.8; esperado Gremio RS 0.89, Palmeiras SP 1.06, total 1.94 (n 9/9, directos 5); líneas en el pool: total Menos 3.5 @1.44. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 33.15; Betano ofrece 3 líneas de saques de banda en este partido (ninguna cumple 7 de 10 en ambos en 1.25–1.62). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Bruno Arleu de Araujo: últimos 20 partidos 5.25 amarillas y 0.15 rojas por partido, 7 penales en esos 20; historial de 169 partidos: 5.77 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro amarillero (≥4.5): A FAVOR de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Copa do Brasil, Final; derbi no, decisivo sí, nada en juego no. | A FAVOR de más faltas (derbi/decisivo). Final de la Copa do Brasil (decisivo, importancia alta); no se leyó si es ida/vuelta ni formato. Sin rotación leída (sin onces). |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Gremio RS 12.4/11.7, Palmeiras SP 14.3/12.4. | Faltas: Gremio 12.4/11.7, Palmeiras 14.3/12.4 (esp 25.4, cerca del umbral 26; línea principal 29.5 muy por encima); árbitro Bruno Arleu 5.25 amarillas y 7 penales en 20. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo cerrado, domina visitante. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Gremio RS 12.4, Palmeiras SP 13.0, total 25.4. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 33,27,24,41,23,22 -> promedio 28.3; esperado 25.4. Derbi: no. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 6.5 @1.36 → MEDIA

- **Datos:** esperado 9.0 (colchón 2.5) · p modelo 0.7063 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Gremio RS (totales)] 7/10, fallos [4,6,6], al filo 0 · V [partidos de Palmeiras SP (totales)] 7/10, fallos [5,6,5], al filo 1 · D [directos (totales)] 5/6, fallos [6], valores [14,9,17,6,14,10]
- **Apoya:** Esp 9.0, directos 5/6 (promedio 11.7), 7/10 en ambos.
- **Contradice:** Final con guion «cerrado»; fallos de 4,6,6 y 5,6,5 (a uno de la línea).
- **Veredicto: media.**

### Tiros al arco · Palmeiras SP · Menos 6.5 @1.33 → FLOJA

- **Datos:** esperado 4.9 (colchón 1.6) · p modelo 0.7264 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Gremio RS, lo que concede] 7/10, fallos [7,8,8], al filo 1 · V [Palmeiras SP, lo que hace] 8/10, fallos [9,7], al filo 2 · D [directos, lo que hizo Palmeiras SP] 4/6, fallos [10,14], valores [10,4,6,3,14,5]
- **Apoya:** Palmeiras ≤6 en 8/10, directos 4/6.
- **Contradice:** Palmeiras hizo 10 y 14 en directos y 9,7 en dos partidos; xG 2.07; «Menos» del dominador del guion.
- **Veredicto: floja.**

### Remates · total · Más 24.5 @1.38 → MEDIA

- **Datos:** esperado 28.75 (colchón 4.25) · p modelo 0.6883 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Gremio RS (totales)] 7/10, fallos [20,13,24], al filo 0 · V [partidos de Palmeiras SP (totales)] 8/10, fallos [23,24], al filo 2 · D [directos (totales)] 5/6, fallos [15], valores [38,26,41,15,39,35]
- **Apoya:** Directos 5/6 (promedio 32.3), esp 28.75 (colchón 4.25), Palmeiras genera 17.5.
- **Contradice:** Gremio 7/10 (20,13,24) y baja (21.0 en los últimos 3 contra 28.3); final con guion cerrado.
- **Veredicto: media.**

### Remates · total · Menos 30.5 @1.31 → FLOJA

- **Datos:** esperado 28.75 (colchón 1.75) · p modelo 0.7253 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Gremio RS (totales)] 7/10, fallos [39,36,35], al filo 3 · V [partidos de Palmeiras SP (totales)] 7/10, fallos [34,36,35], al filo 3 · D [directos (totales)] 2/6, fallos [38,41,39,35], valores [38,26,41,15,39,35]
- **Apoya:** Esp 28.75, 7/10 y 7/10.
- **Contradice:** Directos 2/6 (38,41,39,35 por encima); tres fallos por lado ≥34; contradice Más 24.5.
- **Veredicto: floja.**

### Fueras de juego · total · Menos 3.5 @1.44 → SÓLIDA

- **Datos:** esperado 1.94 (colchón 1.56) · p modelo 0.6587 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Gremio RS (totales)] 9/9, fallos [—], al filo 3 · V [partidos de Palmeiras SP (totales)] 8/9, fallos [5], al filo 2 · D [directos (totales)] 4/5, fallos [8], valores [2,2,1,1,8]
- **Apoya:** Gremio 9/9 y Palmeiras 8/9 (≤3), directos 4/5, esp 1.94 (colchón 1.56); ambos 1.0-1.3 por partido.
- **Contradice:** Un directo con 8 y un partido con 5; poca información de árbitro/VAR.
- **Veredicto: sólida.**

### Saques de meta · Gremio RS · Más 7.5 @1.34 → SÓLIDA

- **Datos:** esperado 11.1 (colchón 3.6) · p modelo 0.6817 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Gremio RS, lo que hace] 8/10, fallos [5,6], al filo 3 · V [Palmeiras SP, lo que concede] 9/10, fallos [5], al filo 2 · D [directos, lo que hizo Gremio RS] 5/6, fallos [7], valores [12,11,7,10,19,11]
- **Apoya:** Gremio ≥8 en 8/10 (10.5), Palmeiras concede ≥8 en 9/10, directos 5/6, esp 11.1 (colchón 3.6); 36 % de posesión y el rival remata 17.5.
- **Contradice:** Fallos de 5 y 6 en Gremio; un directo con 7; si el partido se juega cerrado sin remates de Palmeiras baja.
- **Veredicto: sólida.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 25.4 (local 12.4, visitante 13.0). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 14.5 @1.95: esp 12.4, colchón -2.1, L 3/10, V 3/10, D 3 de 6, cumple no.
- local Menos 14.5 @1.8: esp 12.4, colchón +2.1, L 7/10, V 7/10, D 3 de 6, cumple sí.
- total Más 29.5 @1.8: esp 25.4, colchón -4.1, L 2/10, V 4/10, D 2 de 6, cumple no.
- total Menos 29.5 @1.93: esp 25.4, colchón +4.1, L 8/10, V 6/10, D 4 de 6, cumple no.
- visitante Más 15.5 @1.91: esp 13.0, colchón -2.5, L 2/10, V 4/10, D 1 de 6, cumple no.
- visitante Menos 15.5 @1.83: esp 13.0, colchón +2.5, L 8/10, V 6/10, D 5 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Palmeiras tiros al arco Menos 6.5 + Gremio saques de meta Más 7.5: tensión (si Palmeiras tira poco, Gremio tiene menos saques); además Menos contradice «domina visitante».
- Remates totales Más 24.5 + Gremio saques de meta Más 7.5: alineadas (los remates de Palmeiras desviados son saques de Gremio); se pisan pero en la misma dirección.
- Remates totales Más 24.5 + Menos 30.5: ventana 25-30; no combinar. Remates totales Menos + tiros al arco Más: tensión.
- Fueras totales Menos 3.5 es independiente del volumen; compatible con las demás.

## Predicción comprobable para el `guion`

- Gremio ≥8 saques de meta.
- Fueras totales ≤3.
- Remates totales ≥25 (directos 32.3).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Saques de meta Gremio RS Más 7.5 @1.34 (esp 11.1, colchón 3.6, p modelo 0.6817): 8/10 y 9/10, directos 5/6, colchón 3.6; sólida.
- Fueras de juego total Menos 3.5 @1.44 (esp 1.94, colchón 1.56, p modelo 0.6587): 9/9 y 8/9, directos 4/5; sólida.
- Remates total Más 24.5 @1.38 (esp 28.75, colchón 4.25, p modelo 0.6883): 7/10 y 8/10, directos 5/6; media.
