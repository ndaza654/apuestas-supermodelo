# Arsenal – Real Madrid (Champions, 9-dic 15:00 Bogotá) · agente `partido` con ONCES OFICIALES
Entrada: `onces_oficiales_arsenal_realmadrid_1353.md` (Sofascore confirmed, 13:53), `fichas/ficha_arsenal-fc-real-madrid.json/.md` (cuotas 02:18), `bb/catalogo_ars_1352.json` (Betano 13:52 Bogotá = 18:52Z; las cuotas de abajo son las del catálogo, no las de la ficha), `notas/`, `arbitros/`, `jugadores_sofascore/`. Fichas leídas antes: `estrategias/remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md` (faltas). No se excluye ninguna línea de Betano; el colchón es informativo.
Series de la ficha: n = 10 por equipo (cualquier sede), directos n = 2 (muy poco). «Ars» = últimos 10 del Arsenal; «RM» = últimos 10 del Real Madrid. En líneas de equipo: «hace» = lo que ese equipo produce; «concede» = lo que su rival suele permitir (Arsenal concede = lo que los rivales de Arsenal hicieron contra él).

## Enfoque de mercados
Pesan: fueras de juego (RM 10/10 con ≥2 fueras; Arsenal con línea alta), remates totales (muestra de 10 con 8 de 10 en ambos para ≥26 remates) y saques de meta totales (derivados de remates desviados). Tiros al arco: lo más sólido es Menos de Arsenal (cumple), pero cuenta como la única pata «Menos de un equipo». Faltas: sin ninguna línea que cumpla. **Saques de banda: Betano NO ofrece mercado** en este partido (solo existe el esperado 31,7 de la ficha); no hay pata posible.

## Efecto del once oficial (lo que cambia el guion)
- Madrid sin **Vinícius Jr.** (banca): su historial en la ficha es de 3,26 remates y 1,20 tiros al arco por 90 (muestra de 7 partidos, esperado 2,9 remates / 1,07 al arco). Lo reemplaza Diomande (sin historial leído; no está entre los 22 del historial). Estimación mía, no medida: el esperado de remates de RM baja ≈ 1–1,5 (de 15,45 a ≈ 14–14,5) y el de tiros al arco ≈ 0,4–0,5 (de 5,5 a ≈ 5,0–5,1); total remates ≈ 27,7–28,2; total al arco ≈ 9,3–9,4. **El mercado ya lo descontó:** Remates totales Más 26,5 pasó de 1,40 (02:18) a 1,55 (13:52) y Más 27,5 de 1,55 a 1,72.
- Madrid sin **Rüdiger** (Konaté, que en la previa «se perdió los dos últimos partidos», + Huijsen): defensa algo menos sólida/ritmo menos fiable → levemente a favor de más remates/tiros de Arsenal, en contra de Arsenal Menos al arco (efecto pequeño, sin dato).
- Valverde de lateral derecho + Güler de mediapunta + Diomande por izquierda: más mediocampo y menos desborde puro; Mbappé y Bellingham siguen (7–9 remates de Mbappé en varios partidos recientes).
- Arsenal: **Konsa por Saliba**, sin Saka ni Zubimendi (previa Flashscore), Havertz/Eze/Merino en banca; ataque Madueke–Tzolis–Gyökeres con Ødegaard. Efecto en remates de Arsenal: levemente negativo (sin Saka), sin dato de cuántos partidos de la muestra ya lo incluían. Línea defensiva con Konsa: sin dato para fueras.
- Madrid 2.º (15 pts) le sirve el empate, Arsenal 7.º necesita ganar (5 empates en los últimos 5): Arsenal domina la posesión (59,9 % vs 58,9 % de RM en sus muestras), RM más a la transición → fueras de juego de RM más probables.

## Lectura de partido

### Remates y tiros al arco (`estrategias/remates_tiros_arco.md`, 7 puntos)
1. **Dominio esperado:** xG Ars 2,1 a favor / 1,1 en contra; RM 2,7 / 1,0; remates Ars 17,2 a favor / 11,9 en contra, RM 19,0 / 10,4; al arco Ars 5,2/3,3, RM 7,7/3,5. Ninguno claramente dominador; modelo del repo 45–25–30. → **A favor de Más total** (ambos generan mucho); sin dato del nivel de rivales de cada muestra (RM 19 remates y 7,7 al arco son inflados por rivales débiles probablemente: sin leer).
2. **Necesidad:** Arsenal necesita ganar (sí), RM le sirve el empate (regla por tabla, no leída de prensa), rotación no anunciada. → **A favor de remates de Arsenal Más** / neutro para total; en contra de Arsenal Menos al arco (juega a ganar).
3. **Rival que se encierra / concede:** Arsenal concede 11,9 remates y 3,3 al arco (rivales); RM concede 10,4 y 3,5. Ninguno se encierra. Los rivales de RM hicieron más de 14,5 remates solo 2 de 10 veces (RM concede poco). → **En contra de Arsenal Más** y de RM al arco Más (Arsenal concede ≥4,5 al arco solo 2 de 10).
4. **Marcador temprano:** sin dato predictivo; partido abierto según guion_base. → sin dato.
5. **Portero y bajas ofensivas, once oficial:** Raya (atajadas Ars 2,3 hechas / 3,7 recibidas por partido) y Courtois; **Vinícius y Rüdiger fuera, Saka fuera** (ver arriba). → **En contra de Más de RM** (menos remates), **a favor de Menos total**, ya cotizado; Arsenal sin Saka → a favor de Arsenal Menos al arco.
6. **Liga/nivel:** Champions; las muestras mezclan Premier/LaLiga/Champions; sin ajuste por rival (feature en estudio, sin validar). → sin dato de ajuste.
7. **Regularidad ≥ 7 de 10 en ambos:** Remates total Más 26,5: 8 y 8 ✓; Más 27,5: 7 y 7 ✓; Menos 29,5: 7 y 5 ✗; al arco Ars Menos 5,5: 7 y 8 ✓; al arco total Más 9,5: 4 y 7 ✗. → ver tabla.
Lecciones propias: máximo UNA pata «Menos de un equipo»; remates espejo de los dos equipos no. «Remates Menos bajo 1,50» y «tiros al arco Más en 1,50–3,00» salieron en contra (vigilados): Arsenal Menos al arco @1,75 no es «Más», no está en esa señal.

### Faltas (`estrategias/tarjetas_faltas.md`, puntos que aplican a faltas)
1. **Árbitro (Jablonski, ValueStats):** 109 partidos; faltas por partido en Champions 22,5 (4 PJ, 26/27) y 20,5 (4 PJ, 25/26); Bundesliga 20,0 (6 PJ 26/27) y 21,6 (16 PJ 25/26); amarillas 3,83 total, 2,75 en Champions (n 4: confianza baja, < 6). → **Lean a Menos 22,5 total**, pero con n 4 en Champions es débil.
2. **Qué se juegan:** importancia alta, no derbi; Arsenal debe ganar. → leve a favor de más faltas del Madrid si se encierra; neutro.
3. **Estilo:** Arsenal posesión 60 %, el favorito comete menos faltas (Ars comete 9,7); RM comete 9,0 y le hacen 14,6 faltas a Arsenal rivales (14,4 a RM). → **A favor de Menos** de ambos equipos por esperado de equipo, pero la tabla de regularidad no sostiene (ver 7).
4. **Marcador:** sin dato; ritmo «abierto» (guion_base) → menos faltas en partidos abiertos (tipster) → leve a favor de Menos.
5. **Faltas esperadas (≥ 26 sube, ≤ 21 baja):** esperado 23,85 (Ars 12,05 / RM 11,8) → zona media; sin señal.
6. **Directos:** 2 partidos (15+18 y 8+9 faltas): 1 de 2 en cada lado de 22,5 → sin dato útil.
7. **Regularidad:** total Más 22,5: 6 y 5 ✗; Menos 22,5: 4 y 5 ✗; Ars Más 10,5: 4 y 7 ✗; Ars Menos 10,5: 6 y 3 ✗; RM Más 11,5: 9 (Ars concede) y 2 ✗; RM Menos 11,5: 1 y 8 ✗. **Ninguna línea de faltas cumple.** 
Efecto del once en faltas: Vinícius (desborde, recibe faltas) fuera → menos faltas recibidas por RM, Valverde de lateral puede sumar entradas; sin dato medible → sin efecto cuantificado.

### Saques de meta, fueras de juego y saques de banda (`estrategias/saques_fueras.md`)
**Saques de meta**
- Son remates desviados del rival: Arsenal toma 6,1 por partido y le tocan 8,9 a sus rivales; RM toma 5,7 y 10,1 a rivales. Esperado Ars 8,1 / RM 7,3 / total 15,4; total típico del tipster 12–16 → a favor de Más 13,5.
- «No apostar muchos saques de meta TOTALES con dominador claro»: aquí NO hay dominador claro (45–25–30) → no aplica en contra. Pero el once resta un tirador desviador (Vinícius) → lo reduce ~0,5 saques de Arsenal: sutil en contra.
- Flashscore/Sofascore sí trae el dato (n 10 y 10, directos 2, no es inferido). Medición propia: Más 82 % en tus boletos (n 11) pero «Más en 1,50–3,00» salió en contra en el registro: vigilado (la línea 13,5 @1,62 cae en esa banda).
**Fueras de juego**
- «Equipo que ataca más con delanteros de profundidad ⇒ más fueras suyos; rival con línea alta ⇒ más fueras del rival»: RM con Mbappé + Diomande + Güler ⇒ RM hace 3,2 por partido (10/10 con ≥2) y Arsenal concede (rivales) 2,1; Arsenal defiende alto. → **A favor de RM Más 1,5**. Once: sin Vinícius (extremo que también corre al espacio) y con Konsa en lugar de Saliba (sin dato sobre altura de línea) → sin efecto / leve en contra, la media de RM (3,2) deja colchón.
- «Menos fueras funcionó» (lección propia, Leverkusen/Alavés) pero aquí Menos total 3,5 cumple solo 3/2 de 10 → no.
- Directos: RM Más 1,5 2/2; total Más 3,5 0/2 (en contra).
**Saques de banda**
- Sin estrategia guardada (la ficha lo dice) y **Betano no ofrece mercado**: no se recomienda nada; solo esperado 31,7 (Ars 16,3 / RM 15,4).

## Líneas de Betano (catálogo 13:52) con cuota ≥ 1,50 — total y por equipo
Esperados: remates 29,25 (Ars 13,8 / RM 15,45); al arco 9,85 (4,35 / 5,5); faltas 23,85 (12,05 / 11,8); fueras 4,55 (1,9 / 2,65); saques de meta 15,4 (8,1 / 7,3). Colchón = esperado − línea (Más) / línea − esperado (Menos), **sin corrección del once** (el efecto está en la columna final). «Ars/RM» = X de 10 de cada equipo (para equipo: hace / concede, ver arriba). D = directos de 2. ✓ = ≥ 7 en ambos.

| Mercado | Línea | Cuota | Esperado | Colchón | Ars / RM | D | Cumple | Efecto del once |
|---|---|---|---|---|---|---|---|---|
| Remates total | Más 26,5 | 1,55 | 29,25 | +2,75 | 8 / 8 | 1 de 2 | ✓ | en contra leve (Vinícius), cuota ya sube; colchón queda ≈ +1,5 |
| Remates total | Más 27,5 | 1,72 | 29,25 | +1,75 | 7 / 7 | 1 de 2 | ✓ | en contra (colchón ≈ +0,5) |
| Remates total | Más 28,5 | 1,98 | 29,25 | +0,75 | 4 / 6 | 1 de 2 | ✗ | en contra |
| Remates total | Menos 29,5 | 1,57 | 29,25 | +0,25 | 7 / 5 | 1 de 2 | ✗ | a favor (pero no cumple) |
| Remates Arsenal | Más 14,5 | 1,72 | 13,8 | −0,7 | 5 / 2 | 0 de 2 | ✗ | en contra (sin Saka) |
| Remates Arsenal | Menos 15,5 | 1,70 | 13,8 | +1,7 | 5 / 8 | 2 de 2 | ✗ | a favor leve |
| Remates RM | Más 12,5 | 1,72 | 15,45 | +2,95 | 6 / 8 | 1 de 2 | ✗ (Ars concede 6) | en contra leve |
| Remates RM | Menos 13,5 | 1,70 | 15,45 | −1,95 | 7 / 2 | — | ✗ | a favor |
| Tiros al arco total | Más 9,5 | 1,60 | 9,85 | +0,35 | 4 / 7 | 1 de 2 | ✗ | en contra |
| Tiros al arco total | Menos 10,5 | 1,75 | 9,85 | +0,65 | 8 / 4 | 1 de 2 | ✗ | a favor |
| Tiros al arco Arsenal | **Menos 5,5** | 1,75 | 4,35 | +1,15 | **7 / 8** | 0 de 2 | ✓ | a favor (sin Saka) / leve en contra (RM sin Rüdiger) = sin efecto neto |
| Tiros al arco Arsenal | Más 4,5 | 1,50 | 4,35 | −0,15 | 5 / 4 | 2 de 2 | ✗ | — |
| Tiros al arco RM | Más 4,5 | 1,72 | 5,5 | +1,0 | 2 / 9 | 1 de 2 | ✗ (Ars concede 2) | en contra (Vinícius) |
| Tiros al arco RM | Menos 5,5 | 1,53 | 5,5 | 0,0 | 9 / 2 | — | ✗ | a favor |
| Hándicap al arco | Ars −0,5 / RM +0,5 | 1,87 / 1,87 | — | — | Ars gana el duelo 6 y 2; RM ≥ Ars 8 y 4 | — | ✗ | sin dato |
| Faltas total | Más 22,5 | 1,85 | 23,85 | +1,35 | 6 / 5 | 1 de 2 | ✗ | sin efecto |
| Faltas total | Menos 22,5 | 1,88 | 23,85 | −1,35 | 4 / 5 | 1 de 2 | ✗ | sin efecto (árbitro a favor de Menos) |
| Faltas Arsenal | Más 10,5 / Menos 10,5 | 1,78 / 1,98 | 12,05 | +1,55 / −1,55 | 4,7 / 6,3 | 1 de 2 | ✗ | sin efecto |
| Faltas RM | Más 11,5 / Menos 11,5 | 1,78 / 1,95 | 11,8 | +0,3 / −0,3 | 9,2 / 1,8 | 1 de 2 | ✗ | sin efecto |
| Fueras total | Más 3,5 | 1,75 | 4,55 | +1,05 | 7 / 8 | **0 de 2** | ✓ (directos en contra) | sin efecto / leve en contra |
| Fueras total | Más 4,5 | 2,62 | 4,55 | +0,05 | 6 / 6 | 0 de 2 | ✗ | — |
| Fueras total | Menos 3,5 | 2,00 | 4,55 | −1,05 | 3 / 2 | 2 de 2 | ✗ | — |
| Fueras Arsenal | Más 1,5 / Menos 1,5 | 1,75 / 2,00 | 1,9 | +0,4 / −0,4 | 6 y 5 / 4 y 5 | 0 / 2 de 2 | ✗ | sin dato |
| Fueras RM | **Más 1,5** | 1,57 | 2,65 | +1,15 | **7 (Ars concede) / 10** | **2 de 2** | ✓ | sin efecto / leve en contra |
| Fueras RM | Más 2,5 / Menos 1,5 | 2,65 / 2,32 | 2,65 | +0,15 / −1,15 | 4 y 7 / 3 y 0 | — | ✗ | — |
| Hándicap fueras | Ars +0,5 / RM −0,5 | 1,70 / 2,07 | — | — | RM más: RM 8, Ars concede 4 | — | ✗ | — |
| Saques de meta total | **Más 13,5** | 1,62 | 15,4 | +1,9 | **7 / 7** | 1 de 2 | ✓ | en contra leve (menos remates desviados), colchón ≈ +1,4 |
| Saques de meta total | Más 14,5 | 1,93 | 15,4 | +0,9 | 5 / 7 | 1 de 2 | ✗ | en contra |
| Saques de meta total | Menos 14,5 / Menos 15,5 | 1,82 / 1,53 | 15,4 | −0,9 / +0,1 | 5-6 / 3-4 | 1 de 2 | ✗ | a favor |
| Saques de meta Arsenal | Más 6,5 / Menos 7,5 | 1,83 / 1,50 | 8,1 | +1,6 / −0,6 | 4 y 9 / 7 y 3 | — | ✗ | — |
| Saques de meta RM | Más 7,5 / Menos 8,5 | 1,83 / 1,52 | 7,3 | −0,2 / +1,2 | 6 y 3 / 5 y 8 | — | ✗ | — |
| Hándicap saques de meta | Ars +0,5 / RM −0,5 | 2,07 / 1,70 | — | — | RM más: 2 y 7 | — | ✗ | — |
| Saques de banda | — | **sin mercado en Betano** | 31,7 | — | — | — | — | — |

Notas de la tabla: no se listan las líneas < 1,50 (por ejemplo RM Más 11,5 remates @1,45, fueras total Más 2,5 @1,31, GK total Más 12,5 @1,39), que cumplen pero no sirven para el BB Boost. Los X de 10 de líneas que la ficha no trae (Remates total Más 24,5 y 25,5, los hándicaps y las líneas de equipo nuevas) los calculé de `ficha.partido.<mercado>.series`.

## Las 3 mejores patas para el BB Boost (≥ 1,50, ≥ 7 de 10 en ambos)
1. **Fueras de juego Real Madrid Más 1,5 @ 1,57** — RM 10 de 10 (mínimo 2 fueras en todos), Arsenal concede ≥2 en 7 de 10, directos 2 de 2, esperado 2,65, colchón +1,15. Razón: delanteros de profundidad (Mbappé, Diomande) contra línea alta y RM a la contra. Once: sin efecto / leve en contra (sin Vinícius, Konsa por Saliba); la media de 3,2 deja margen.
2. **Remates totales Más 26,5 @ 1,55** — Arsenal 8 de 10, RM 8 de 10, directos 1 de 2, esperado 29,25, colchón +2,75 (≈ +1,5 con el once). Once: **en contra leve** (Vinícius ≈ 3 remates/90) y la cuota ya subió de 1,40 a 1,55; a favor: Arsenal necesita ganar y Rüdiger fuera. Reserva: Más 27,5 @1,72 (7 y 7; colchón ≈ +0,5 con el once: más frágil).
3. **Saques de meta totales Más 13,5 @ 1,62** — Arsenal 7 de 10, RM 7 de 10, directos 1 de 2, esperado 15,4, colchón +1,9 (≈ +1,4 con el once). Razón: derivado de remates desviados de ambos; no hay dominador claro. Once: en contra leve. Corre junto a la pata 2 (misma causa: remates): Betano puede bajar el precio BB por similitud.
Reservas: **Tiros al arco Arsenal Menos 5,5 @ 1,75** (7 y 8 de 10, colchón +1,15, directos 0 de 2; ocupa el cupo único de «Menos de un equipo»; en tensión suave con Remates total Más porque pide menos al arco de Arsenal) y **Fueras total Más 3,5 @ 1,75** (7 y 8 de 10, colchón +1,05, directos 0 de 2 en contra; pata «fueras» repetida con la 1).
Productos de referencia (NO es el precio BB, que Betano baja cuando las patas se parecen; leer `mc-leg`): 1+2+3 = 1,57 × 1,55 × 1,62 = 3,94 (< 5,00: no basta con estas tres); 1 + Remates Más 27,5 + Arsenal Menos 5,5 = 1,57 × 1,72 × 1,75 = 4,73. Para llegar a ≥ 5,00 hace falta una pata con cuota mayor de otro mercado (goles, tarjetas, córners; otros agentes) o 4 patas.

## Predicciones comprobables para el `guion` (todas con cuota ≥ 1,35 en Betano 13:52)
- Real Madrid con **2 o más fueras de juego** (Más 1,5 @1,57).
- **Más de 26 remates totales** (Más 26,5 @1,55).
- **Más de 13 saques de meta totales** (Más 13,5 @1,62).
- Arsenal con **5 o menos tiros al arco** (Menos 5,5 @1,75).
- Madrid con menos remates que su media 15,45 (cae de 15 o menos) por la baja de Vinícius: sin cuota directa (RM Menos 14,5 @1,45 < 1,50, no se pone como pata).

## Límites
- n = 10 por equipo y solo 2 directos; los de Arsenal/RM no están ajustados por el nivel de los rivales (RM 19 remates a favor y 7,7 al arco son probablemente inflados).
- Efecto del once: estimación mía a partir de Vinícius 3,26 remates/90 y 1,2 al arco/90 (7 partidos); NO hay historial de Diomande (no está en `jugadores_sofascore`, solo los 22 del once probable, y Vinícius/Saka quedaron fuera por ser banca/baja) ni dato de cuántos partidos de la muestra incluían a Saka o a Rüdiger.
- Cuotas de catálogo 13:52 (una lectura); el precio real BB se lee con `mc-leg`; las cuotas de la ficha (02:18) quedaron viejas (Más 26,5 remates 1,40 → 1,55).
- Jablonski: 4 partidos de Champions por temporada, bajo el mínimo de 6; solo orienta (Menos faltas) y no hay pata de faltas que cumpla.
- Saques de banda: sin mercado en Betano y sin estrategia guardada.
- Hándicaps y líneas de equipo nuevas (RM Más 1,5 fueras, etc.): X de 10 calculados por mí de las series; la dependencia entre equipos no está modelada.
- Estrategias por mercado son criterios de tipsters sin verificar, salvo las lecciones propias marcadas.
