# Lectura de partido — Getafe CF - Valencia CF (España LaLiga, 2026-12-06 12:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_getafe-cf-valencia-cf.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_getafe-cf-valencia-cf.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:14 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: tiros al arco total Más 5.5; tiros al arco Getafe CF Más 2.5; remates total Más 21.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 2, fueras de juego 1 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Getafe CF 46.6 % / Valencia CF 46.2 %; remates a favor 13.2/11.8; al arco 4.2/3.7; xG 1.06/0.97. Guion repo: domina parejo, ritmo sin definir. | Sin dominador claro: posesión Getafe 46.6 % y Valencia 46.2 %; remates 13.2/11.8 a favor, tiros al arco 4.2/3.7, xG 1.06/0.97 (los dos más bajos del lote). Guion: «parejo», sin predicciones. Ambos 16.º/17.º con 13 pts. |
| R2 | Necesidad de ganar / empate / rotación | LaLiga, Ronda 15. Tabla: «LaLiga 26/27»: Getafe CF 17.º (13 pts, 14 PJ, GF 8 GC 21) · Valencia CF 16.º (13 pts, 14 PJ, GF 10 GC 21). Derbi: no; decisivo: no. | Partido de abajo: ambos con 13 pts en 14 jornadas; necesidad alta de puntos para los dos. Sin rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Getafe CF 13.6 / Valencia CF 15.8; al arco concedidos 5.6 / 5.2. Esperado de remates: Getafe CF 14.5, Valencia CF 12.7, total 27.2; al arco total 9.35. | Valencia concede 15.8 remates y Getafe 13.6; tiros al arco concedidos 5.2 y 5.6. Ninguno se encierra de forma especial; el bloque bajo de Getafe es conocido pero los datos de tiros concedidos son altos. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina parejo). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | España LaLiga; n local 10, visitante 10, directos 6. | LaLiga, n=10; sin ajuste. Los directos (6) son de bajo volumen y anulan varios Más. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 2, fueras de juego 1; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Getafe CF 8.4/8.7, Valencia CF 8.8/6.7; esperado Getafe CF 7.55, Valencia CF 8.75, total 16.3; Betano NO ofrece saques de meta en este partido (0 líneas en la ficha). | SIN LÍNEA (mercado no ofrecido por Betano aquí); el esperado es solo informativo. Sin dominador claro en el guion: neutro. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Getafe CF esperado de remates 14.5; Valencia CF 12.7). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Getafe CF 2.0/1.0, Valencia CF 2.7/2.0; esperado Getafe CF 2.0, Valencia CF 1.85, total 3.85 (n 10/10, directos 6); líneas en el pool: Getafe CF Menos 2.5 @1.42. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 34.0; Betano ofrece 0 líneas de saques de banda en este partido (el mercado no se ofrece). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Manuel Jesus Orellana Cid: últimos 20 partidos 6.65 amarillas y 0.25 rojas por partido, 6 penales en esos 20; historial de 77 partidos: 6.01 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro amarillero (≥4.5): A FAVOR de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | LaLiga, Ronda 15; derbi no, decisivo no, nada en juego no. | Neutro: sin derbi ni partido decisivo. Partido de abajo: ambos con 13 pts en 14 jornadas; necesidad alta de puntos para los dos. Sin rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Getafe CF 15.2/13.3, Valencia CF 15.3/10.8. | Alto volumen de faltas: Getafe 15.2/13.3, Valencia 15.3/10.8 (esp 27.3, por encima del umbral 26 que sube tarjetas); árbitro Orellana Cid muy amarillero. |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo sin definir, domina parejo. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Getafe CF 13.0, Valencia CF 14.3, total 27.3. | A FAVOR de Más faltas (≥26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 26,25,37,40,29,30 -> promedio 31.2; esperado 27.3. Derbi: no. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · total · Más 5.5 @1.33 → MEDIA

- **Datos:** esperado 9.35 (colchón 3.85) · p modelo 0.7265 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Getafe CF (totales)] 9/10, fallos [5], al filo 1 · V [partidos de Valencia CF (totales)] 9/10, fallos [5], al filo 2 · D [directos (totales)] 3/6, fallos [4,5,5], valores [4,5,9,5,8,6]
- **Apoya:** Esp 9.35 (colchón 3.85), 9/10 y 9/10; línea baja.
- **Contradice:** Directos 3/6 (promedio 6.2, tres partidos con 4-5); partido de bajo xG.
- **Veredicto: media.**

### Tiros al arco · Getafe CF · Más 2.5 @1.33 → MEDIA

- **Datos:** esperado 4.7 (colchón 2.2) · p modelo 0.7177 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Getafe CF, lo que hace] 7/10, fallos [1,1,1], al filo 1 · V [Valencia CF, lo que concede] 8/10, fallos [1,2], al filo 2 · D [directos, lo que hizo Getafe CF] 5/6, fallos [1], valores [3,1,3,4,5,6]
- **Apoya:** Getafe 7/10, Valencia concede ≥3 en 8/10, directos 5/6; esp 4.7.
- **Contradice:** Getafe hizo 1 en tres partidos; Valencia concede 5.2 pero a veces encierra a los rivales; xG propio 1.06.
- **Veredicto: media.**

### Remates · total · Más 21.5 @1.4 → FLOJA

- **Datos:** esperado 27.2 (colchón 5.7) · p modelo 0.6791 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Getafe CF (totales)] 8/10, fallos [21,18], al filo 0 · V [partidos de Valencia CF (totales)] 9/10, fallos [21], al filo 1 · D [directos (totales)] 1/6, fallos [21,18,20,17,11], valores [21,18,20,17,25,11]
- **Apoya:** Esp 27.2 (colchón 5.7), Getafe 8/10 y Valencia 9/10.
- **Contradice:** Directos 1/6 (21,18,20,17,11; promedio 18.7): los dos equipos juntos suelen quedar por debajo; ambos con xG bajo.
- **Veredicto: floja.**

### Remates · Valencia CF · Más 8.5 @1.34 → FLOJA

- **Datos:** esperado 12.7 (colchón 4.2) · p modelo 0.7014 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Getafe CF, lo que concede] 10/10, fallos [—], al filo 1 · V [Valencia CF, lo que hace] 7/10, fallos [6,4,5], al filo 1 · D [directos, lo que hizo Valencia CF] 2/6, fallos [7,7,2,3], valores [7,7,10,2,10,3]
- **Apoya:** Getafe concede ≥9 en 10/10; Valencia 11.8 de promedio.
- **Contradice:** Valencia 7/10 (6,4,5 de fallos) y directos 2/6 (Valencia hizo 7,7,10,2,10,3).
- **Veredicto: floja.**

### Fueras de juego · Getafe CF · Menos 2.5 @1.42 → FLOJA

- **Datos:** esperado 2.0 (colchón 0.5) · p modelo 0.6703 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Getafe CF, lo que hace] 7/10, fallos [3,7,3], al filo 2 · V [Valencia CF, lo que concede] 9/10, fallos [5], al filo 6 · D [directos, lo que hizo Getafe CF] 2/6, fallos [3,5,5,3], valores [3,5,5,3,2,2]
- **Apoya:** Valencia cede ≤2 en 9/10, esp 2.0.
- **Contradice:** Getafe 7/10 (3,7,3 fallos), directos 2/6 (3,5,5,3), «sube» (4.7 en 3); colchón 0.5.
- **Veredicto: floja.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 27.3 (local 13.0, visitante 14.3). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 13.5 @1.88: esp 13.0, colchón -0.5, L 6/10, V 2/10, D 4 de 6, cumple no.
- local Menos 13.5 @1.87: esp 13.0, colchón +0.5, L 4/10, V 8/10, D 2 de 6, cumple no.
- total Más 27.5 @1.98: esp 27.3, colchón -0.2, L 6/10, V 2/10, D 4 de 6, cumple no.
- total Menos 27.5 @1.78: esp 27.3, colchón +0.2, L 4/10, V 8/10, D 2 de 6, cumple no.
- visitante Más 13.5 @1.88: esp 14.3, colchón +0.8, L 3/10, V 7/10, D 5 de 6, cumple no.
- visitante Menos 13.5 @1.87: esp 14.3, colchón -0.8, L 7/10, V 3/10, D 1 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Remates totales Más 21.5 + Valencia remates Más 8.5: mismo guion (volumen); ambas con directos en contra: comparten el riesgo.
- Tiros al arco totales Más 5.5 + Getafe tiros al arco Más 2.5: Getafe aporta parte del total; casi redundantes.
- Getafe fueras Menos 2.5 + remates totales Más: tensión (más volumen suele traer más fueras).

## Predicción comprobable para el `guion`

- Remates totales ≤22 si el partido repite los directos (promedio 18.7).
- Tiros al arco totales ≥6.
- Getafe ≥2 tiros al arco.

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Tiros al arco total Más 5.5 @1.33 (esp 9.35, colchón 3.85, p modelo 0.7265): 9/10 y 9/10, colchón 3.85 pero directos 3/6; media.
- Tiros al arco Getafe CF Más 2.5 @1.33 (esp 4.7, colchón 2.2, p modelo 0.7177): 7/10 y 8/10, directos 5/6; media.
- Remates total Más 21.5 @1.4 (esp 27.2, colchón 5.7, p modelo 0.6791): 8/10 y 9/10 pero directos 1/6; floja.
