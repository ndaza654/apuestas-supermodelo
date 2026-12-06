# Lectura de partido — Tottenham Hotspur - Arsenal FC (Inglaterra Premier League, 2026-12-06 11:30 Bogotá)

Jornada 2026-12-06 · especialista estadísticas de partido (remates, tiros al arco, fueras de juego, saques de meta, faltas) · insumo para «mini BB cuota 3» (3 patas de familias distintas, cuota por pata 1.30–1.55, sin boost).

**Fuentes y hora:** `fichas/ficha_tottenham-hotspur-arsenal-fc.json` (cuotas de la ficha leídas 05/12 21:51 Bogotá), `bb/cand3_tottenham-hotspur-arsenal-fc.json` (pool de patas con cumple; cuotas y p del modelo leídas 06/12 01:15 Bogotá; el pool manda para precio), `contexto/`, `notas/` (guion escrito 23:45 Bogotá), `arbitros/` (ValueStats). Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin historial de jugadores en esta jornada (solo equipo/partido); sin onces oficiales ni probables ni bajas leídas (contexto: «Sin alineación publicada»); los porteros no se recolectaron; muestra = últimos 10 de cada equipo en cualquier sede + directos (n indicado; con n pequeño son pistas); ValueStats no entrega faltas por partido del árbitro, solo tarjetas/penales; «saques de banda» sin estrategia propia y sin línea que cumpla; el guion del repo («domina/ritmo») sale de un generador de modelo (`guion_base.py`), no de una lectura humana, y se contrasta abajo con posesión/remates.

## Enfoque de mercados (este partido)

Pesan, por regularidad + contexto: fueras de juego Arsenal FC Menos 3.5; saques de meta total Menos 16.5; tiros al arco Tottenham Hotspur Más 2.5. Faltas: ninguna línea cumple 7 de 10 en ambos o Betano no la ofrece (ver abajo), así que no entra salvo como contexto. Pool de estas familias: tiros al arco 2, remates 1, fueras de juego 2, saques de meta 2 líneas (todas con cumple=sí y sin alerta del modelo).

## Lectura de partido (punto por punto de las fichas)

Marca: A FAVOR / EN CONTRA / SIN DATO se lee respecto de las líneas de abajo (Más o Menos según se indica).

| # | Punto de la ficha | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Tottenham Hotspur 64.0 % / Arsenal FC 59.3 %; remates a favor 16.0/17.6; al arco 5.1/5.3; xG 1.59/2.16. Guion repo: domina visitante, ritmo sin definir. | Ambos con la pelota en sus muestras: Tottenham 64.0 % (16.0 remates, concede 10.3), Arsenal 59.3 % (17.6, concede 11.9; xG 2.16). Arsenal líder 1.º (30 pts, GC 10), Tottenham 10.º. Guion del repo: «domina visitante», sin predicciones comprobables. Derbi del norte de Londres. A favor de Arsenal más volumen; en contra de «Menos» de Arsenal. |
| R2 | Necesidad de ganar / empate / rotación | Premier League, Ronda 14 · Arsenal FC 1.º de 20 (arriba). Tabla: «Premier League 26/27»: Tottenham Hotspur 10.º (19 pts, 13 PJ, GF 15 GC 12) · Arsenal FC 1.º (30 pts, 13 PJ, GF 20 GC 10). Derbi: sí; decisivo: no. | Arsenal líder sin necesidad urgente; Tottenham 10.º: nada decisivo; derbi. Sin onces ni rotación leída. |
| R3 | Rival que se encierra / concede al arco | Remates concedidos Tottenham Hotspur 10.3 / Arsenal FC 11.9; al arco concedidos 3.3 / 3.4. Esperado de remates: Tottenham Hotspur 13.95, Arsenal FC 13.95, total 27.9; al arco total 8.55. | Ninguno se encierra: Tottenham concede 10.3 remates y 3.3 al arco, Arsenal 11.9 y 3.4: dos defensas que dejan poco, lo que sostiene los Menos pero no los Más de remates del rival. |
| R4 | Marcador temprano | Sin dato: no se puede leer antes del partido. | SIN DATO. Efecto conocido (ficha): si el favorito marca pronto, bajan sus remates y suben los del rival; esto castiga los «Menos» del rival del favorito y los «Más» del favorito (guion repo: domina visitante). |
| R5 | Portero rival y bajas ofensivas; once oficial | Sin alineación publicada; sin bajas leídas; porteros no recolectados. | SIN DATO. No se descarta ni se respalda ninguna línea por esto; releer onces antes de jugar. |
| R6 | Liga / nivel | Inglaterra Premier League; n local 10, visitante 10, directos 6. | Premier League, n=10; sin ajuste. |
| R7 | Regularidad ≥7 de 10 en ambos | Pool cand3 en estas familias: tiros al arco 2, remates 1, fueras de juego 2, saques de meta 2; todas cumple=sí, sin alerta del modelo. | A FAVOR de las líneas listadas abajo; el X de 10 de cada una está en su bloque (con los fallos). Colchón informativo, no excluye. |
| S1 | Saques de meta (rival remata poco ⇒ dominador tiene pocos; no apostar muchos totales con dominador claro) | Saques de meta a favor/concedidos: Tottenham Hotspur 5.1/8.7, Arsenal FC 6.5/8.6; esperado Tottenham Hotspur 6.85, Arsenal FC 7.6, total 14.45; líneas en el pool: total Más 12.5 @1.32, total Menos 16.5 @1.44. | EN CONTRA de «saques de meta totales Más» (hay dominador en el guion: lección 4-nov); neutro o a favor de los Menos totales. Regla: los saques de meta de un equipo siguen los remates desviados del rival (Tottenham Hotspur esperado de remates 13.95; Arsenal FC 13.95). |
| S2 | Fueras de juego (ataca más + delanteros de profundidad ⇒ más suyos; línea alta rival ⇒ más del rival; «Menos» ha funcionado) | Fueras a favor/concedidos: Tottenham Hotspur 2.7/1.8, Arsenal FC 2.0/2.1; esperado Tottenham Hotspur 2.4, Arsenal FC 1.9, total 4.3 (n 10/10, directos 5); líneas en el pool: total Menos 5.5 @1.37, Arsenal FC Menos 3.5 @1.37. | Lectura por línea abajo. Los fueras no dependen del guion de remates tanto como de la línea defensiva y del arbitraje; el arbitraje/VAR no se pudo leer (SIN DATO). |
| S3 | Saques de banda | Esperado total 31.65; Betano ofrece 4 líneas de saques de banda en este partido (ninguna cumple 7 de 10 en ambos en 1.25–1.62). | SIN DATO de estrategia (la ficha dice que no hay: «falta una estrategia»); no se evalúa ninguna línea. |
| F1 | Árbitro primero | Michael Oliver: últimos 20 partidos 3.20 amarillas y 0.25 rojas por partido, 4 penales en esos 20; historial de 199 partidos: 3.9 amarillas por partido. Faltas por partido del árbitro: sin dato (ValueStats solo con cuenta). | SIN DATO de faltas del árbitro; como proxy, árbitro poco amarillero (≤3.5): EN CONTRA de más faltas/tarjetas. |
| F2 | Qué se juegan (derbi, decisivo, necesidad de puntos) | Premier League, Ronda 14 · Arsenal FC 1.º de 20 (arriba); derbi sí, decisivo no, nada en juego no. | A FAVOR de más faltas (derbi/decisivo). Arsenal líder sin necesidad urgente; Tottenham 10.º: nada decisivo; derbi. Sin onces ni rotación leída. |
| F3 | Estilo (presión alta, favorito comete menos) | Faltas a favor/en contra: Tottenham Hotspur 13.4/12.5, Arsenal FC 9.1/14.5. | Faltas: Tottenham 13.4/12.5, Arsenal 9.1/14.5 (Arsenal comete pocas, favorito; Tottenham concede mucho) -> esp 24.75. Derbi (nota del repo). |
| F4 | Marcador (cerrado y tardío ⇒ más tarjetas; goleada ⇒ menos) | Guion repo: ritmo sin definir, domina visitante. | SIN DATO del marcador; solo el guion de modelo (no verificable). |
| F5 | Faltas esperadas (≥26 sube, ≤21 baja) | Esperado Tottenham Hotspur 13.95, Arsenal FC 10.8, total 24.75. | Zona neutra (21–26). |
| F6 | Rivalidad e historial entre los dos | Directos (6): faltas totales 28,26,25,23,28,31 -> promedio 26.8; esperado 24.75. Derbi: sí. | A FAVOR de Más faltas (directos ≥1.5 sobre el esperado); n=6 (pista, no ley). |
| F7 | Regularidad ≥7 de 10 en ambos (faltas) | Betano ofrece 3 líneas de faltas (una por ámbito: total, local, visitante); pool cand3: 0 líneas de faltas que cumplan. | EN CONTRA de usar faltas en este partido (ninguna línea cumple 7 de 10 en ambos); ver tabla de faltas al final. |
| F8 | Nivel europeo (faltas ×1.06, tarjetas ×1.04) | Partido de liga/copa doméstica, no de competición europea. | No aplica (regla de tipster, sin verificar). |

## Líneas del pool de estas familias (una por una)

Orden: lo que cumple 7 de 10 en ambos; «L/V» = cuántas veces de las últimas 10 se cumplió la línea en cada equipo, con los valores que **fallaron** y cuántos aciertos quedaron al filo (a ≤0.5 de la línea); «D» = directos (n).

### Tiros al arco · Tottenham Hotspur · Más 2.5 @1.32 → MEDIA

- **Datos:** esperado 4.25 (colchón 1.75) · p modelo 0.7268 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Tottenham Hotspur, lo que hace] 9/10, fallos [1], al filo 1 · V [Arsenal FC, lo que concede] 7/10, fallos [2,0,2], al filo 2 · D [directos, lo que hizo Tottenham Hotspur] 3/6, fallos [2,2,2], valores [5,2,2,5,2,5]
- **Apoya:** Tottenham ≥3 en 9/10 (5.1 de promedio), esp 4.25.
- **Contradice:** Directos 3/6 (2,2,2); Arsenal concede ≤2 en 3 de 10 (el que mejor defiende: GC 10).
- **Veredicto: media.**

### Tiros al arco · Arsenal FC · Menos 5.5 @1.47 → FLOJA

- **Datos:** esperado 4.3 (colchón 1.2) · p modelo 0.6536 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Tottenham Hotspur, lo que concede] 9/10, fallos [6], al filo 1 · V [Arsenal FC, lo que hace] 7/10, fallos [6,10,7], al filo 3 · D [directos, lo que hizo Arsenal FC] 3/6, fallos [7,8,6], valores [7,8,4,4,3,6]
- **Apoya:** Tottenham concede ≤5 en 9/10, esp 4.3.
- **Contradice:** Arsenal hizo 6,10,7 en 3 de 10 y 7,8,6 en 3 de 6 directos; guion «domina visitante»; colchón 1.2.
- **Veredicto: floja.**

### Remates · Tottenham Hotspur · Más 10.5 @1.47 → MEDIA

- **Datos:** esperado 13.95 (colchón 3.45) · p modelo 0.6429 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Tottenham Hotspur, lo que hace] 8/10, fallos [10,7], al filo 0 · V [Arsenal FC, lo que concede] 7/10, fallos [7,3,8], al filo 0 · D [directos, lo que hizo Tottenham Hotspur] 3/6, fallos [6,3,10], valores [6,3,10,15,15,13]
- **Apoya:** Tottenham 8/10 (16.0 de promedio, 64 % de posesión), esp 13.95.
- **Contradice:** Directos 3/6 (6,3,10); Arsenal concede ≤10 en 3 de 10 (7,3,8) y solo 10.3 de promedio.
- **Veredicto: media.**

### Fueras de juego · total · Menos 5.5 @1.37 → MEDIA

- **Datos:** esperado 4.3 (colchón 1.2) · p modelo 0.6765 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Tottenham Hotspur (totales)] 7/10, fallos [8,7,7], al filo 0 · V [partidos de Arsenal FC (totales)] 8/10, fallos [6,6], al filo 3 · D [directos (totales)] 4/5, fallos [7], valores [4,4,5,7,5]
- **Apoya:** Esp 4.3, Arsenal 8/10, directos 4/5.
- **Contradice:** Tottenham 7/10 (8,7,7 de fallos), un directo con 7; ambos 2.7 y 2.0 por partido: colchón 1.2.
- **Veredicto: media.**

### Fueras de juego · Arsenal FC · Menos 3.5 @1.37 → SÓLIDA

- **Datos:** esperado 1.9 (colchón 1.6) · p modelo 0.6888 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [Tottenham Hotspur, lo que concede] 9/10, fallos [5], al filo 0 · V [Arsenal FC, lo que hace] 9/10, fallos [4], al filo 4 · D [directos, lo que hizo Arsenal FC] 4/5, fallos [4], valores [3,3,3,4,2]
- **Apoya:** Arsenal ≤3 en 9/10 y Tottenham cede ≤3 en 9/10; directos 4/5; esp 1.9 (colchón 1.6).
- **Contradice:** 4 partidos de Arsenal al filo (exactamente 3); un directo con 4.
- **Veredicto: sólida.**

### Saques de meta · total · Más 12.5 @1.32 → MEDIA

- **Datos:** esperado 14.45 (colchón 1.95) · p modelo 0.6966 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Tottenham Hotspur (totales)] 8/10, fallos [11,11], al filo 2 · V [partidos de Arsenal FC (totales)] 8/10, fallos [11,12], al filo 1 · D [directos (totales)] 4/6, fallos [10,12], valores [14,14,16,10,12,14]
- **Apoya:** Esp 14.45, 8/10 y 8/10.
- **Contradice:** Directos 4/6 (10 y 12 no pasan); fallos de 11,11 (Tottenham) y 11,12 (Arsenal).
- **Veredicto: media.**

### Saques de meta · total · Menos 16.5 @1.44 → SÓLIDA

- **Datos:** esperado 14.45 (colchón 2.05) · p modelo 0.6581 · alerta del modelo: ninguna · cumple 7 de 10 en ambos: sí.
- **X de 10:** L [partidos de Tottenham Hotspur (totales)] 10/10, fallos [—], al filo 3 · V [partidos de Arsenal FC (totales)] 8/10, fallos [21,19], al filo 2 · D [directos (totales)] 6/6, fallos [—], valores [14,14,16,10,12,14]
- **Apoya:** Tottenham 10/10, Arsenal 8/10, directos 6/6 (10-16); esp 14.45.
- **Contradice:** Fallos de 21 y 19 en Arsenal; excluyente con Más 12.5 (ventana 13-16).
- **Veredicto: sólida.**

## Faltas (referencia; ninguna línea entra al pool)

Esperado de faltas 24.75 (local 13.95, visitante 10.8). Betano ofrece solo 3 líneas (una por ámbito):
- local Más 14.5 @1.98: esp 13.95, colchón -0.55, L 5/10, V 5/10, D 3 de 6, cumple no.
- local Menos 14.5 @1.78: esp 13.95, colchón +0.55, L 5/10, V 5/10, D 3 de 6, cumple no.
- total Más 26.5 @1.98: esp 24.75, colchón -1.75, L 5/10, V 3/10, D 3 de 6, cumple no.
- total Menos 26.5 @1.78: esp 24.75, colchón +1.75, L 5/10, V 7/10, D 3 de 6, cumple no.
- visitante Más 11.5 @1.78: esp 10.8, colchón -0.7, L 6/10, V 1/10, D 3 de 6, cumple no.
- visitante Menos 11.5 @1.95: esp 10.8, colchón +0.7, L 4/10, V 9/10, D 3 de 6, cumple no.

Veredicto faltas: **no entra** (ninguna línea cumple 7 de 10 en ambos; el árbitro no aporta faltas por partido).

## Parejas que se contradicen o se pisan

Regla del proyecto: máximo una pata de «remates / tiros al arco Menos de un equipo» por combo; no mezclar remates Menos de un equipo con tiros al arco Más del mismo equipo; no dos «Menos» del mismo equipo.

- Arsenal tiros al arco Menos 5.5 + Arsenal fueras Menos 3.5: dos «Menos» del mismo equipo, mismo guion (Arsenal ataca poco); además contradicen el guion «domina visitante».
- Tottenham remates Más 10.5 + Tottenham tiros al arco Más 2.5: mismo guion (Tottenham genera); una de las dos.
- Saques de meta totales Más 12.5 + Menos 16.5: ventana 13-16, no combinar.
- Tottenham tiros al arco Más 2.5 + Arsenal tiros al arco Menos 5.5: coherentes solo si Tottenham domina; contradice el guion.

## Predicción comprobable para el `guion`

- Arsenal ≤3 fueras de juego (esp 1.9).
- Saques de meta totales entre 13 y 16.
- Tottenham ≥3 tiros al arco (esp 4.25).

(Se califica con las estadísticas finales de Sofascore/Flashscore; no se calcula sin resultados.)

## Mejores patas de estas familias (2–3)

- Fueras de juego Arsenal FC Menos 3.5 @1.37 (esp 1.9, colchón 1.6, p modelo 0.6888): 9/10 y 9/10, directos 4/5; sólida.
- Saques de meta total Menos 16.5 @1.44 (esp 14.45, colchón 2.05, p modelo 0.6581): 10/10 y 8/10, directos 6/6; sólida.
- Tiros al arco Tottenham Hotspur Más 2.5 @1.32 (esp 4.25, colchón 1.75, p modelo 0.7268): 9/10 y 7/10, directos 3/6 y rival líder defensivo; media.
