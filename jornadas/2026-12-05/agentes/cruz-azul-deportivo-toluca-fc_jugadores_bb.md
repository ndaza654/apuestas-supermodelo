# Lectura de jugadores · Cruz Azul – Deportivo Toluca FC (BB Boost) · semifinal de vuelta, 5-dic 22:00 Bogotá

Elaborado ≈ 21:45 Bogotá del 5-dic. Ficha leída: `estrategias/jugadores.md`. Mercados de jugador del BB: catálogo Betano `bb/catalogo_cruz_2110.json` (leído 21:10 Bogotá). Cuotas de las escaleras sueltas (remates/tiros al arco/asistencias/anotar): lectura Betano del 4-dic 21:55 Bogotá (`recoleccion_tmp/betano_rel_5dic.txt`, más vieja: no son precio del cupón).
No se usa la p del modelo de jugador (inflada 17-19 pts). «Cumple» = ≥ 7 de 10 (regla del repo); también se da el X de 7 (cumple ≥ 5, regla del agente). Ninguna línea se descarta por colchón.

## 0. Qué datos hay (y cuáles no)
- `ficha.jugadores` = [] y `jugadores_sofascore/cruz-azul-deportivo-toluca-fc.json` = {} (vacío: el historial por jugador no se recolectó para este partido; `sofascore/<clave>.json` dice «sin once publicado: se guardó todo» pero `jugadores_n` = 0). No hay `alineaciones_sofascore/` de la jornada.
- El historial de los jugadores sale de lo ya guardado en el repo (reconstruido a mano para esta lectura):
  - Cruz Azul, últimos 4 partidos (22-nov Chivas, 26-nov León, 29-nov León, 2-dic Toluca): `jornadas/2026-11-22|2026-11-26-noche|2026-11-29|2026-12-02/resultados/jugadores_resultado.txt`.
  - Cruz Azul, 6 partidos previos (12-oct Pumas, 18-oct Juárez, 22-oct Pachuca, 26-oct Querétaro, 2-nov León, 8-nov Tigres): tablas Flashscore en `jornadas/2026-11-22/jugadores/crudo_flashscore_en.json`. Con eso salen los «últimos 10» (12-oct a 2-dic; no hay otros partidos oficiales entre el 8 y el 22-nov según ese archivo). Estas 6 filas no se contrastaron con Sofascore/Opta.
  - Toluca: solo 3 partidos recientes (25-nov y 28-nov Atlas, 2-dic ida) + el del 26-sep (Flashscore). **n = 3-4: ningún jugador de Toluca llega a «cumple»** (no hay historial de 10).
- No hay estadística por tiempo de jugadores: las escaleras de 1T no tienen regularidad (sin dato).
- Faltas recibidas no existen en Flashscore; «entradas» no se miraron (no hay mercado).
- Once: solo PROBABLE de Sofascore (leído ≈ 21:30, `bb/contexto_cruz_toluca_2135.md`), no oficial.

## 1. Titularidad (punto 1 de la ficha)
Probable Sofascore Cruz Azul: Gudiño; Márquez, Ditta, Piovi, Orozco, Rotondi; Lira, Palavecino, Montaño; Paradela, G. Fernández. Duda: Amaury García. **Nicolás Ibáñez no aparece.**
Minutos reales (de las tablas; titular/suplente inferido por el minuto de salida/entrada, no es un dato publicado):

| Jugador | 2-dic (ida) | 29-nov | 26-nov | 22-nov | Lectura |
|---|---|---|---|---|---|
| Ibáñez | 32 (entró) | 61 (titular, salió) | 65 (titular, salió) | 31 (entró) | titular 2 de 4; marcó de suplente en la ida |
| Montaño | 32 (entró) | 90 (titular) | 25 (entró) | 31 (entró) | titular 1 de 4; el probable lo pone de titular |
| G. Fernández | 90 (titular) | 29 (entró) | 25 (entró) | 59 (titular) | titular 2 de 4 |
| Paradela | 72 (titular) | 29 (entró) | 90 (titular) | 59 (titular) | titular 3 de 4 |
| Palavecino | 58 (titular) | 29 (entró) | 90 (titular) | 79 (titular) | titular 3 de 4 |

Los delanteros y mediocampistas ofensivos de Cruz Azul salen casi siempre entre el 58 y el 72 (o entran al 58-61): **minutos esperados de un titular ≈ 65-70; de un suplente ≈ 30.** Calero, Castañeda, Gamboa, Levy: no figuran en ninguna de las 10 tablas: **sin historial** (Betano les da aoa 1,70 / 2,07 / 2,32 / 2,32: no se evalúan). Ebere sí (7 de 10, entra de suplente, 13-70 min).

**Toluca: el probable de Sofascore no coincide con lo que jugó.** Probable: H. González; Barbosa, Pereira, Briseño, B. García; Arce, V. Guzmán; Viñas, Angulo, P. Pérez; J. Díaz. En los 3 partidos recientes los titulares fueron Luis García (arquero, 90 min x3), Simón, Méndez, Gallardo, Romero, Gutiérrez/Luan, **Helinho, N. Castro, Alexis Vega, Paulinho** (63-90 min), y Viñas, Angulo, P. Pérez, J. Díaz, Arce entraron de suplentes (12-45 min, salvo Viñas 85 el 28-nov). Es decir, el once probable de Toluca parece desactualizado: Paulinho/Castro/Helinho/Vega son los titulares «de hecho», pero hasta el once oficial esto es inferencia.

## 2. Líneas de jugador disponibles en el BB (catálogo 21:10)
- «Jugador que anota o da una asistencia» (aoa): 64 selecciones con cuota.
- «Nicolas Ibanez Tiros al Arco» y «Nicolas Ibanez Remates totales» (partido completo) y «Anotar en cualquier momento»: **el catálogo las trae con 0 selecciones** (sin escalones ni cuota). No se puede armar pata ni precio con ellas desde ese catálogo; habría que releerlas en Betano/`mc-leg`. En la lectura suelta del 4-dic sí existían (Ibáñez: tiros al arco 1+ 1,15 / 2+ 1,72 / 3+ 3,05; remates 3+ 1,20 / 4+ 1,52 / 5+ 2,10; anota 1,83; aoa 1,50).
- Escaleras de 1T (tiros al arco y remates) para casi toda la plantilla (hay selecciones).
- **No hay mercado de asistencias por jugador** en el catálogo BB (solo en la lectura suelta: Montaño as 1+ 1,85; Ibáñez 2,52; Paradela 2,15).
- No hay parejas «cualquiera de los jugadores…» (`R|`) en este partido.

## 3. Regularidad por jugador (últimos 10 del equipo; «jugó n de 10»)
Tasa por 90 = total del rango ÷ minutos jugados × 90 (incluye apariciones de 11-30 min, puede inflar o desinflar).

### Cruz Azul (10 partidos)
| Jugador | jugó | minutos totales | remates/90 | al arco/90 | goles | asist | gol o asist (X de n) | X de 7 | cuota aoa |
|---|---|---|---|---|---|---|---|---|---|
| Montaño | 10 de 10 | 548 | 4,27 | 1,48 | 6 de 10 | 4 de 10 | **7 de 10** | 4 de 7 | **1,52** |
| Ibáñez | 9 de 10 (no figura 22-oct) | 535 | 4,04 | 1,51 | 3 de 9 | 2 de 9 | 5 de 9 | 4 de 7 | **1,50** |
| G. Fernández | 8 de 10 (no figura 8-nov ni 26-oct) | 466 | 3,86 | 1,35 | 3 de 8 | 0 de 8 | 3 de 8 | 3 de 7 | 1,67 |
| Paradela | 6 de 10 (no figura en los 4 más viejos) | 369 | 2,44 | 0,98 | 2 de 6 | 0 de 6 | 2 de 6 | 2 de 6 | 1,72 |
| Palavecino | 10 de 10 | 644 | 2,93 | 0,56 | 2 de 10 | 2 de 10 | 3 de 10 | 1 de 7 | 1,93 |
| Ebere | 7 de 10 | 229 | 2,36 | 1,18 | 2 de 7 | 0 de 7 | 2 de 7 | - | 1,95 |

Escalones de remates / tiros al arco (X de jugados) con la escalera suelta del 4-dic (no están en el catálogo BB; se anotan para completar):
- Ibáñez: remates 3+ 6 de 9 (cuota 1,20, bajo 1,50), **4+ 2 de 9 @1,52**; tiros al arco 1+ 6 de 9 (@1,15), **2+ 3 de 9 @1,72**. Esperado si titular (65 min): remates 2,9 / al arco 1,09; si entra de suplente (31 min): 1,4 / 0,52. Colchón (esperado − (k − 0,5)): remates 4+ −0,6; al arco 2+ −0,4 (titular). No cumple.
- Montaño: remates 4+ 3 de 10 @1,52 (esperado 3,3 a 70 min, colchón −0,2); tiros al arco 2+ 2 de 10 @2,02 (esperado 1,15, colchón −0,35). No cumple.
- G. Fernández: tiros al arco 2+ 1 de 8 @1,52 (esperado 1,05, colchón −0,45); remates 4+ 2 de 8 @1,34 (bajo 1,50), 5+ 0 de 8 @1,75. No cumple.
- Palavecino: tiros al arco 1+ 4 de 10 @1,52 (esperado 0,47, colchón −0,03). No cumple.
- Paradela: remates 3+ 2 de 6 @1,62; tiros al arco 2+ 1 de 6 @2,22. No cumple (n 6).

### Toluca (n 3-4, no evaluable)
| Jugador | jugó | min | remates | al arco | gol | asist | gol o asist | cuota aoa |
|---|---|---|---|---|---|---|---|---|
| Paulinho | 4 de 4 | 83/45/75/90 | 5,1,6,2 | 3,1,1,0 | 1 | 2 | 2 de 4 | 2,40 |
| N. Castro | 4 de 4 | 90/84/90/90 | 4,6,3,6 | 1,2,0,1 | 1 | 2 | 3 de 4 | 3,20 |
| Helinho | 4 de 4 | 63/90/78/89 | 2,3,3,4 | 0,1,2,3 | 4 | 1 | 3 de 4 | 2,35 |
| A. Vega | 4 de 4 | 63/63/75/82 | 1,2,1,3 | 1,1,1,3 | 3 | 0 | 2 de 4 | 3,10 |
| Viñas | 3 de 4 | 27/85/15 | 1,2,1 | 0,1,0 | 0 | 0 | 0 de 3 | 2,42 |

Cualquier cosa con ≥ 1,50 de estos queda en «n 4: sin respaldo» (p. ej. Vega tiros al arco 1+ 4 de 4 @1,72 de la escalera suelta; Helinho remates 3+ 3 de 4 @1,87; Castro remates 3+ 4 de 4 @2,25; Paulinho remates 3+ 2 de 4 @1,67). Se anotan como pista, no cumplen (n < 7).

## 4. Las líneas del BB, una por una (cuota actual, X de n, titularidad)
| Línea (BB, 21:10) | Cuota | X de n | Cumple | Depende del once |
|---|---|---|---|---|
| **Montaño anota o asiste** | **1,52** | **7 de 10** (4 de 7; 1 de los últimos 4) | **sí (≥ 7 de 10)**, con tendencia a la baja | **Sí: solo con él de titular** (probable Sofascore sí; en la práctica 1 de 4 como titular) |
| Ibáñez anota o asiste | 1,50 | 5 de 9 (4 de 7) | no | Sí: no está en el probable; titular 2 de 4 (si entra de suplente, ~30 min) |
| G. Fernández anota o asiste | 1,67 | 3 de 8 | no | titular en el probable; 2 de 4 |
| Paradela anota o asiste | 1,72 | 2 de 6 | no (n 6) | titular en el probable; 3 de 4 |
| Palavecino anota o asiste | 1,93 | 3 de 10 | no | titular probable |
| Ebere / Calero / Castañeda anota o asiste | 1,95 / 1,70 / 2,07 | Ebere 2 de 7; Calero y Castañeda sin historial | no | suplentes; sin dato |
| Paulinho / Helinho / Castro / Vega anota o asiste | 2,40 / 2,35 / 3,20 / 3,10 | 2, 3, 3, 2 de 4 | no (n 4) | sí: no están en el probable de Toluca, sí en los 3 últimos once reales |
| Ibáñez tiros al arco / remates (partido) | sin selecciones en el catálogo | 6 de 9 (1+), 3 de 9 (2+) / 6 de 9 (3+), 2 de 9 (4+) | no | sí: no está en el probable |
| Anotar en cualquier momento (cualquiera) | sin selecciones | Montaño 6 de 10, Ibáñez 3 de 9, Fernández 3 de 8, Paradela 2 de 6 | solo Montaño pasaría el conteo, sin cuota BB | sí |
| Escaleras 1T (tiros al arco / remates) | p. ej. Ibáñez sot 1T 1+ 1,60; Montaño sot 1T 1+ 1,78; Paradela sot 1T 1+ 1,87; Fernández remates 1T 3+ 1,87; Palavecino remates 1T 2+ 1,72 | **sin dato por tiempo** | no evaluable | sí |

Chequeo grueso de las 1T de tiros al arco 1+ (Poisson sobre la tasa del partido completo × 45 min si es titular; **no es regularidad ni dato por tiempo**): Ibáñez ≈ 53 % frente a 62 % implícito (1,60), Montaño ≈ 52 % frente a 56 % (1,78), Paradela ≈ 39 % frente a 53 % (1,87), Fernández ≈ 49 % frente a 68 % (1,47). Ninguna iguala el precio de la casa; no sustituye la lectura del partido.

Pista de mercado: Betano pone «Remates totales 1T 1+» de Ibáñez a 1,06 y de Montaño a 1,07 (casi seguro que tiran): Betano los precia como titulares. Es un indicio de que podría iniciar, no una confirmación.

## 5. Lectura de jugadores según la ficha (dato leído → a favor / en contra / sin dato)
1. **Solo once oficial o probable (fuente y hora):** probable Sofascore ≈ 21:30, sin oficial. Montaño titular probable (a favor); Ibáñez no está (en contra / depende del once); once de Toluca probable inconsistente con los 3 últimos (en contra para todo lo de Toluca).
2. **Esperado = tasa × minutos × factor rival:** tasas calculadas arriba; minutos titular ≈ 65-70 / suplente ≈ 30 (a favor para Montaño y Fernández si inician, en contra: ninguna escalera a ≥ 1,50 tiene colchón positivo). Factor rival: sin dato (no se recolectó qué concede Toluca por posición).
3. **Rival:** en la ida (contexto 21:30) Cruz Azul remató 20 veces con solo 2 al arco; Toluca 16 con 6 al arco, y Toluca cometió 24 faltas contra 11: a favor de volumen de remates de Cruz Azul, en contra de sus tiros al arco. Sin dato de qué concede Toluca por posición. Portero rival: Luis García en los 3 últimos (el probable pone a H. González: dato contradictorio).
4. **Guion:** Cruz Azul obligada a ganar (global 1-2, le sirve ganar por la mínima por posición en la tabla; confirmar regla), Toluca puede cerrarse y salir de contra. A favor de remates/tiros de los delanteros locales (Fernández, Montaño, Ibáñez si entra) y de Paulinho/Castro/Helinho a la contra; en contra: si Cruz Azul se adelanta, el ritmo y los remates de Cruz Azul bajan (sin dato propio de este partido).
5. **Regularidad:** solo Montaño aoa llega a 7 de 10; nada más. Ninguna escalera de remates o tiros al arco ≥ 1,50 de Cruz Azul cumple (la mejor, Montaño remates 4+, 3 de 10).
6. **Goleador (el usuario lo pidió en este BB):** goles/90 Montaño 0,99, Paradela 0,73, Fernández 0,58, Ibáñez 0,50. En los últimos 4 partidos Montaño 0 goles y 1 asistencia; el 6 de 10 viene de las 6 filas viejas de Flashscore. «Anota en cualquier momento» no está en el BB (0 selecciones). «P mezcla» no se calcula (heurística sin validar).

## 6. Veredicto
- **Líneas que valen: ninguna sin condición.**
- **Única candidata con respaldo de regularidad: Montaño anota o asiste @1,52 (7 de 10, cumple).** Depende del once oficial: solo si sale de titular. Si no está en el once, no; si entra al 58-60, ~30 minutos: tampoco. Límites: el 7 de 10 sale de 6 filas viejas de Flashscore sin contrastar y se apoya en 6 partidos con gol; en los últimos 4 solo 1 de 4 (4 de 7); su precio implica ~66 %, lo mismo que su 7 de 10 (sin ventaja); en la tabla de minutos aparece titular solo 1 de 4.
- **Ibáñez** (la línea que pidió el usuario): aoa @1,50 5 de 9; tiros al arco / remates sin selecciones en el catálogo BB y sin cumple; no está en el probable. No va salvo que el once oficial lo traiga y el precio real (`mc-leg`) exista. Su escalera de partido completo es la menos «dura» (1 tiro al arco 6 de 9) pero cuota 1,15 (< 1,50).
- Toluca (Paulinho, Helinho, Castro, Vega): n 3-4, no hay regularidad; si Betano ofreciera esas patas habría que marcarlas «sin cumple».
- 1T: sin historial por tiempo; no se recomiendan.
- Dependencia con el resto del combo: aoa de Montaño o Ibáñez está correlacionada con goles de Cruz Azul / «Cruz Azul gana» / «ambos anotan»; no son patas independientes.

## 7. Predicciones comprobables para el `guion`
1. Montaño, si es titular, interviene en gol (anota o asiste): se da / no se da (una sola oportunidad; antes 1 de los últimos 4).
2. Ibáñez, si juega, remata al menos 2 veces (lo hizo en 6 de 9 partidos con minutos; de suplente el esperado es ~1,4): comprobable con la tabla de jugadores del partido.
3. El once oficial de Toluca trae a Paulinho, N. Castro, Helinho y Vega como titulares (y no a Viñas/Angulo/P. Pérez/J. Díaz como dice el probable de Sofascore).
4. El once oficial de Cruz Azul trae a Fernández, Paradela, Palavecino y Montaño de titulares, e Ibáñez de suplente.

## 8. Límites que se declaran
- Once PROBABLE (Sofascore ≈ 21:30), sin oficial; el de Toluca parece desactualizado. El once oficial (≈ 1 h antes, ya debería estar publicado) puede cambiar todo lo de este archivo: releerlo antes de apostar.
- Historial de Cruz Azul: 4 partidos de `jugadores_resultado.txt` + 6 filas Flashscore sin contrastar; Toluca solo 3-4 partidos. `jugadores_sofascore/` del partido vacío.
- Cuotas de escaleras sueltas con ≈ 24 h; cuotas aoa y 1T del catálogo de 21:10; precio del cupón BB (`mc-leg`) no leído por este agente.
- Minutos titular/suplente inferidos del minuto de salida/entrada, no de alineaciones publicadas.
- Los datos de remates de Flashscore y Sofascore/Opta pueden diferir de lo que cuenta Betano al liquidar.
- No se usó la p del modelo de jugador (inflada 17-19 puntos); no hay EV calculado.
