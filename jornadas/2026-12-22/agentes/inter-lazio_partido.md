# Inter de Milán – SS Lazio · FINAL Supercoppa · 22-dic-2026 15:00 Bogotá · agente `partido`
Estadísticas de partido: faltas, fueras de juego, saques de banda, saques de meta, remates, tiros al arco.
Fuentes: `fichas/ficha_inter-de-milan-ss-lazio.md` (muestra 10 + 10 + 6 directos, Sofascore contrastado con Flashscore: 318/318 cifras iguales), `sofascore/…json` (series partido a partido, recalculadas aquí), `betano/…json` y `bb/catalogo_1330.json` (lectura Betano 13:12 Bogotá; una sola lectura), `registro/lineas.csv` (p del modelo), `arbitros/…json` (ValueStats), `notas/` y `contexto/`, previa Flashscore. Estrategias leídas: `estrategias/remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`.
Límites: once oficial NO publicado (once probable de Sofascore, 13:17); no se corrió `mc-leg` (precio real del cupón) en este agente; los mercados a 90 min; faltas Betano = faltas cometidas.

## Enfoque de mercados
- **Lo que Betano ofrece de mi bloque:** remates (total, Inter, Lazio), tiros al arco (total, Inter, Lazio), faltas (total, Inter, Lazio), fueras de juego (total, Inter, Lazio, hándicap 0,5) y sus versiones de jugador. **Saques de banda y saques de meta: Betano NO los ofrece en este partido** (revisados los 458 mercados del catálogo; no hay mercado ni de equipo ni de jugador). Solo se da el esperado como lectura del guion, sin línea ni cuota.
- **Qué pesa:** remates y tiros al arco de equipo son los mercados con más respaldo (cumplen 7 de 10 en ambos); faltas y fueras de juego quedan en 6 de 10 en algún equipo (no cumplen) aunque tienen colchón. Cada mercado tiene una sola línea principal + 2 alternas.
- **Sin línea de Betano no hay recomendación** (banda/meta). Los cuartos no existen aquí; todas las líneas son x,5.

## Contexto común (guion del partido)
- **Qué se juega:** final a partido único (prórroga/penales no cuentan: mercados a 90). Ambos «necesitan ganar», nadie rota. Lazio 1.º (W13 D3, invicto, 40-15), Inter 2.º (37 pts, 48-25). Inter favorito en cuota (1,83 contra 3,95), pero la previa humana de Flashscore va por Lazio.
- **Forma:** Inter encaja mucho (10 goles en los últimos 4; 5 de sus últimos 6 con +2,5 goles); Lazio marca 2+ en 13 de 14 y ambos marcan en 8 de 9. Directos: Inter 8 victorias y 2 empates en los últimos 10 (en los 6 con estadística: Inter 5 G, 1 E; los 6 con pocos remates, 19,7 de media entre los dos).
- **Estilo:** posesión parecida (Inter 57,7 %, Lazio 57,0 % cuando juegan); Inter 3-5-2 (Thuram + Lautaro, Dimarco/Spence carrileros), Lazio 4-3-3 (Isaksen, Noslin, Zaccagni). Inter concede 12,3 remates y 4,8 al arco; Lazio concede 12,7 y 4,3.
- **Once:** probable (Sofascore, sin oficial). Ausentes: Inter Carlos Augusto; Lazio Šutalo; duda Dele-Bashiru. Sin cambios probables para remates/tiros salvo que Inter pierda a Thuram/Lautaro o Lazio a Zaccagni/Isaksen. Releer ≈ 14:00 Bogotá.
- **Árbitro:** Guida M. (ValueStats, 103 partidos): amarillas 3,84 por partido, rojas 0,1, faltas Serie A 22,5 por partido (2026/27: 21,7 en 13), Champions 22,75; 2 penales en 20 partidos. Para faltas: media del árbitro ≈ 22 contra línea 23,5 (ligera ayuda al Menos del total).
- **Local en una final:** Inter en casa: remates 24, 14, 15, 20, 14 (media 17,4; supera 17,5 en 2 de 5); Lazio de visitante: 17, 20, 15, 16, 9 (media 15,4; supera 10,5 en 4 de 5). Se tienen en cuenta en cada línea.

## Lectura (punto por punto de las fichas)

### Remates y tiros al arco (ficha `remates_tiros_arco.md`)
| Punto de la ficha | Dato leído | Lectura |
|---|---|---|
| 1. Dominio esperado | xG: Inter 2,2 a favor / 1,4 en contra; Lazio 1,8 / 1,4. xGOT 2,5 / 1,6 y 2,2 / 1,3. Ocasiones claras 4,5 / 3,2. Remates en el área: 12,5 / 9,3. Toques en el área 35,1 / 29,1. | **A favor de Inter** como ataque más voluminoso, pero **parejo**; no hay dominador claro (posesión 57,7 / 57,0). Sin dato de xG en 1 partido de cada equipo. |
| 2. Necesidad de ganar | Los dos necesitan ganar, ninguno rota. | A favor de remates Más de ambos, **en contra de** «Menos» de equipo si el partido se abre tras un gol. |
| 3. Rival que se encierra / concede | Lazio concede 12,7 remates y 4,3 al arco (8 de 10 partidos ≤ 17 remates concedidos; 7 de 10 ≤ 6 al arco). Inter concede 12,3 remates y 4,8 al arco (7 de 10 con > 10 remates de rival). | A favor de Inter Menos remates (rival no los concede) y de Lazio Más remates (Inter concede > 10 en 7 de 10). |
| 4. Marcador temprano | Previa: Lautaro marcó en el 1T sus últimos 4 a Lazio; Isaksen marca 5 de 6 goles antes del descanso. Un gol temprano de Inter baja sus remates y sube los de Lazio; un gol temprano de Lazio, al revés. | Sin dato predictivo; se declara como riesgo bilateral de las patas «Menos de un equipo». |
| 5. Portero rival y bajas ofensivas | Once probable: Provedel (Inter), Mandas (Lazio); Inter con Thuram y Lautaro, Lazio con Isaksen, Noslin, Zaccagni. Sin bajas ofensivas conocidas; Dele-Bashiru duda (no pesa en remates). | Sin efecto hasta el once oficial. Porteros: sin dato de atajadas por portero en la ficha de partido (Inter 2,8 / Lazio 3,4 atajadas por partido a favor). |
| 6. Liga/nivel | Serie A con muestra mayormente en Serie A (Champions/Coppa Italia entran en el 10 de Inter). Rivales débiles inflan a Inter: 24 y 30 remates contra Torino y Frosinone. | Cuidado: la media de Inter (16,3) está inflada por esos dos; el rival de hoy es el líder. Directos: Inter 11, 14, 8, 10, 4, 12 remates contra Lazio. |
| 7. Regularidad ≥ 7 de 10 | Ver tablas por línea. | Cumplen: Inter Menos 16,5/17,5 remates, Lazio Más 10,5 remates, Inter Menos 6,5 al arco, Lazio Más 2,5 al arco. |

**Lecciones de la ficha aplicadas:** (a) máximo una pata «Menos de un equipo» (remates o tiros al arco de Inter, no las dos, y no el total además); (b) «tiros al arco Más» a cuota 1,50–3,00 y «remates Menos» bajo 1,50 están vigilados en contra: Lazio al arco Más 3,5 @1,78 queda con aviso; los remates Menos de Inter @1,70 están sobre 1,50.

#### Tablas (X de 10 recalculado desde las series; «L» = lo que dice el local, «V» = visitante; para una línea de equipo se cuenta lo que hace el equipo en sus 10 partidos y lo que concede el rival en sus 10)
Remates (esperado local 14,5 · visitante 13,15 · total 27,65)
| Línea | Cuota | Esperado | Colchón | Inter | Lazio | Directos | Cumple | p modelo | Frec. de las 20 | A favor / en contra |
|---|---|---|---|---|---|---|---|---|---|---|
| **Inter Menos 17,5** | **1,70** | 14,5 | +3,0 | 7 de 10 (propios) | 8 de 10 (concede Lazio) | 6 de 6 (Inter ≤ 14 siempre) | **Sí** | 55,8 % | 15 de 20 | A favor: Lazio concede 12,7; Inter ≤ 14 en los 6 directos. En contra: en casa Inter 24 y 20 remates (2 de 5 sobre 17,5), cualquier ventaja de Lazio lo hace perseguir. |
| Inter Menos 16,5 | 2,02 | 14,5 | +2,0 | 7 | 8 | 6 de 6 | Sí | 47,6 % | 15 de 20 | Misma lectura; mejor cuota, menos colchón. |
| Inter Menos 15,5 | 2,47 | 14,5 | +1,0 | 6 | 8 | 6 de 6 | No | 38,9 % | 14 de 20 | — |
| **Lazio Más 10,5** | **1,50** | 13,15 | +2,65 | 7 de 10 (concede Inter) | 7 de 10 (propios) | 2 de 6 (en contra) | **Sí** | 63,0 % | 14 de 20 | A favor: de visitante 4 de 5 sobre 10,5; Lazio necesita ganar. En contra: contra Inter solo 12 y 13 remates en 2 de 6 directos; Roma (18-6) mostró cómo se le apaga a Lazio. |
| Lazio Más 11,5 | 1,82 | 13,15 | +1,65 | 5 | 6 | 2 de 6 | No | 52,6 % | 11 de 20 | — |
| Lazio Más 12,5 | 2,27 | 13,15 | +0,65 | 4 | 6 | 1 de 6 | No | 42,0 % | — | — |
| Total Menos 29,5 | 1,70 | 27,65 | +1,85 | 6 | 6 | 6 de 6 (19,7 de media) | No | 54,2 % | 12 de 20 | A favor: directos 16–23 totales; esperado bajo la línea. En contra: Inter 36 y 49 totales en dos partidos recientes (partidos abiertos). |
| Total Menos 28,5 | 1,93 | 27,65 | +0,85 | 6 | 5 | 6 de 6 | No | 47,5 % | — | — |
| Total Más 27,5 | 1,60 | 27,65 | +0,15 | 4 | 5 | 0 de 6 | No | 59,7 % | — | Colchón ≈ 0 y directos 0 de 6: sin respaldo. |

Tiros al arco (esperado local 5,0 · visitante 5,05 · total 10,05)
| Línea | Cuota | Esperado | Colchón | Inter | Lazio | Directos | Cumple | p modelo | Frec. de las 20 | A favor / en contra |
|---|---|---|---|---|---|---|---|---|---|---|
| **Inter Menos 6,5** | **1,47** | 5,0 | +1,5 | 7 de 10 | 7 de 10 | 5 de 6 | **Sí** | 66,1 % | 14 de 20 | A favor: Lazio concede 4,3; Inter en casa 7, 2, 5, 5, 4. En contra: cuota < 1,50 (no sirve de pata BB Boost); Inter sacó 11 contra Frosinone y 7 contra Lecce. |
| Inter Más 4,5 | 1,42 | 5,0 | +0,5 | 7 | 4 | 2 de 6 | No | 65,5 % | — | Lazio concede solo 4,3: 4 de 10. |
| Inter Menos 5,5 | 1,88 | 5,0 | +0,5 | 5 | 6 | 5 de 6 | No | 51,3 % | — | — |
| **Lazio Más 2,5** | **1,32** | 5,05 | +2,55 | 7 de 10 (concede Inter) | 9 de 10 (propios) | 4 de 6 | **Sí** | 72,8 % | 16 de 20 | A favor: Lazio al arco 5,3 por partido, de visitante 10, 4, 6, 8, 3; Inter concede 4,8. En contra: cuota 1,32 (< 1,50 y < 1,35 en guion). |
| Lazio Más 3,5 | 1,78 | 5,05 | +1,55 | 5 de 10 | 8 de 10 | 4 de 6 | No (Inter concede > 3 al arco en 5 de 10) | 53,3 % | 13 de 20 | Cuota 1,78 en la banda vigilada «tiros al arco Más 1,50–3,00». |
| Lazio Más 4,5 | 2,67 | 5,05 | +0,55 | 5 | 6 | 3 de 6 | No | 34,7 % | — | — |
| Total Menos 10,5 | 1,47 | 10,05 | +0,45 | 6 | 6 | 6 de 6 | No (6 de 10) | 64,4 % | 12 de 20 | Cuota < 1,50. Señal vigilada: «tiros al arco Menos con cumple a 1,50–3,00» (aquí no cumple y cuesta 1,47). |
| Total Menos 9,5 | 1,80 | 10,05 | -0,55 | 6 | 6 | 5 de 6 | No | 51,9 % | — | Colchón negativo: el esperado supera la línea. |
| Total Más 8,5 | 1,57 | 10,05 | +1,55 | 5 | 6 | 2 de 6 | No | 60,6 % | — | Directos 7,7 de media: en contra. |

### Faltas (ficha `tarjetas_faltas.md`)
| Punto de la ficha | Dato leído | Lectura |
|---|---|---|
| 1. Árbitro primero | Guida: faltas por partido ≈ 22 (Serie A 22,5; 2026/27 21,7 en 13; Champions 22,75), 3,84 amarillas, 0,1 rojas. Muestra de 103 partidos; los 20 recientes: 3,5 amarillas. | Neutro, apenas favorece el Menos del total (23,5). |
| 2. Qué se juegan | Final, los dos necesitan ganar (`notas/`). | A favor del Más (tensión, faltas tácticas). **Contradice** el Menos. |
| 3. Estilo | Inter faltas 9,9 hechas / 10,7 recibidas; Lazio 9,8 / 12,8. El favorito comete menos faltas: en esta final es Inter. | Inter cometiendo menos que 12,5 y Lazio menos que 11,5 es coherente con ambos esperados (11,35 y 10,25). |
| 4. Marcador | Partido a 90 minutos con Inter defensa frágil: abierto = menos faltas. | Neutro. |
| 5. Faltas esperadas | Esperado 21,6 (≤ 21 baja tarjetas; ≥ 26 sube); línea 23,5. | Ligero a favor del Menos. |
| 6. Directos | Faltas totales 20, 18, 37, 24, 16, 21 (media 22,7; el 37 es atípico). Lazio de 9, 10, 11, 10, 11, 7. | Lazio Menos 11,5 6 de 6 en directos. |
| 7. Regularidad | Ver tabla. Ninguna línea cumple 7 de 10 en ambos. | — |
| 8. Nivel europeo | Faltas × 1,06 (tipster, sin verificar): esperado 22,9 contra 23,5. | Sin cambio material. |

| Línea | Cuota | Esperado | Colchón | Inter | Lazio | Directos | Cumple | p modelo | A favor / en contra |
|---|---|---|---|---|---|---|---|---|---|
| **Lazio Menos 11,5** | **1,72** | 10,25 | +1,25 | 6 de 10 (Lazio comete ≤ 11 en los partidos de Inter) | 8 de 10 (propios) | 6 de 6 | No (6 de 10) | 51,7 % | A favor: Lazio ≤ 11 en 8 de 10, de visitante 4 de 5; directos 6 de 6. En contra: final con tensión; si Lazio defiende lead, sube. |
| Lazio Más 11,5 | 2,05 | 10,25 | -1,25 | 4 | 2 | 0 de 6 | No | 48,3 % | — |
| Inter Menos 12,5 | 1,72 | 11,35 | +1,15 | 8 de 10 (propios) | 4 de 10 (rivales de Lazio suman > 12 faltas en 6) | 3 de 6 | No (4 de 10) | 51,1 % | Lazio recibe 12,8 faltas por partido: en contra. |
| Inter Más 12,5 | 2,05 | 11,35 | -1,15 | 2 | 6 | 3 de 6 | No | 48,9 % | — |
| Total Menos 23,5 | 1,82 | 21,6 | +1,9 | 8 de 10 | 6 de 10 | 4 de 6 | No (6 de 10 en Lazio) | 46,8 % | A favor: árbitro ≈ 22 y esperado bajo. En contra: contexto de final (+) y el tamaño de los partidos de Lazio (22,6). |
| Total Más 23,5 | 1,93 | 21,6 | -1,9 | 2 | 4 | 2 de 6 | No | 53,2 % | Sin respaldo de regularidad. |

### Fueras de juego (ficha `saques_fueras.md`)
Esperado: Inter 2,4 · Lazio 2,2 · total 4,6. «Menos fueras» funcionó en boletos del usuario (pista, no ley); equipo que ataca más y delanteros de profundidad ⇒ más fueras suyos; línea defensiva alta del rival ⇒ más del rival.
| Línea | Cuota | Esperado | Colchón | Inter | Lazio | Directos | Cumple | p modelo | A favor / en contra |
|---|---|---|---|---|---|---|---|---|---|
| Lazio Menos 2,5 | 1,53 | 2,2 | +0,3 | 6 de 10 (concede Inter) | 7 de 10 (propios) | 6 de 6 (1, 0, 0, 0, 1, 1) | No (6 en Inter) | 62,9 % | A favor: directos 6 de 6; Lazio 7 de 10. En contra: Noslin/Isaksen son delanteros de profundidad; Inter 3-5-2 con línea de tres sube poco. |
| Inter Menos 2,5 | 1,53 | 2,4 | +0,1 | 6 | 6 | 6 de 6 | No | 63,5 % | Colchón mínimo; una racha 8 (Como) mueve la media. |
| Total Menos 4,5 | 1,72 | 4,6 | -0,1 | 6 | 5 | 6 de 6 (1,7 de media) | No | 55,8 % | Colchón negativo: el esperado ya está sobre la línea. |
| Total Más 4,5 / Inter Más 2,5 / Lazio Más 2,5 | 2,05 / 2,40 / 2,40 | | -0,1 / -0,1 / -0,3 | 4–5 | 3–5 | 0 de 6 | No | 37–44 % | Sin respaldo. |
Hay también un hándicap de fueras 0,5 y un fueras 1T 2,5 @1,57 (1T sin estadística por tiempo: sin ficha).

### Saques de banda y saques de meta (sin línea en Betano)
- **Saques de banda:** esperado Inter 17,05 · Lazio 17,6 · total 34,65 (series de saques de banda hechos: Inter 17, 29, 17, 21, 17, 16, 16, 13, 9, 17; Lazio 30, 24, 16, 18, 22, 16, 24, 15, 20, 10). `saques_fueras.md` no tiene estrategia de saques de banda. **Betano no ofrece el mercado**: sin recomendación.
- **Saques de meta:** esperado Inter 8,6 · Lazio 7,25 · total 15,85 (sobre el 12–16 típico, tipster). Regla de la ficha: los saques de meta de un equipo son los remates desviados del rival + centros que salen; Inter 7,4 propios por partido y Lazio 8,5 (los rivales de Lazio sacan 9,8 de meta, los de Inter 6,0). **No hay mercado en Betano**. Regla de no apostar saques de meta TOTALES con dominador claro: aquí no hay dominador claro, pero no aplica porque no hay línea.

## Las líneas más sólidas (6–8) para un combo BB Boost (cada pata ≥ 1,50)
Orden por regularidad + contexto + probabilidad. «BB» = pata utilizable en BB Boost según la cuota de catálogo (el cupón `mc-leg` puede variar: releer antes de armar).
| # | Línea | Cuota | X de 10 (Inter / Lazio / D) | Esperado · colchón | p modelo (frec. 20) | Respaldo | ¿BB? |
|---|---|---|---|---|---|---|---|
| 1 | **Inter Menos 17,5 remates** | 1,70 | 7 / 8 / 6 de 6 | 14,5 · +3,0 | 55,8 % (75 %) | Regularidad + directos + Lazio concede poco; contexto neutro (final, ambos buscan gol) | Sí |
| 2 | **Lazio Más 10,5 remates** | 1,50 | 7 / 7 / 2 de 6 | 13,15 · +2,65 | 63,0 % (70 %) | Regularidad + necesidad de ganar + Inter concede 12,3; directos en contra | Sí, justo en 1,50 (si el cupón da 1,49 se cae) |
| 3 | Inter Menos 6,5 tiros al arco | 1,47 | 7 / 7 / 5 de 6 | 5,0 · +1,5 | 66,1 % (70 %) | Regularidad + directos; casi el mismo guion que el #1 (no combinar con el #1) | No (1,47) |
| 4 | Lazio Más 2,5 tiros al arco | 1,32 | 7 / 9 / 4 de 6 | 5,05 · +2,55 | 72,8 % (80 %) | La más probable de todas; cuota baja | No (1,32) |
| 5 | Lazio Menos 11,5 faltas | 1,72 | 6 / 8 / 6 de 6 | 10,25 · +1,25 | 51,7 % (70 %) | Respaldo en Lazio y directos; falla el 7 de 10 por Inter; el contexto de final empuja a más faltas | Sí, con aviso |
| 6 | Remates total Menos 29,5 | 1,70 | 6 / 6 / 6 de 6 | 27,65 · +1,85 | 54,2 % (60 %) | Directos y esperado; 6 de 10 | Sí, con aviso (se solapa con #1 y #2) |
| 7 | Lazio Más 3,5 tiros al arco | 1,78 | 5 / 8 / 4 de 6 | 5,05 · +1,55 | 53,3 % (65 %) | Lazio 8 de 10 propios; Inter 5 de 10: no cumple y es banda vigilada | Sí, solo si se acepta no cumplir |
| 8 | Lazio Menos 2,5 fueras | 1,53 | 6 / 7 / 6 de 6 | 2,2 · +0,3 | 62,9 % (65 %) | Directos 6 de 6; colchón mínimo | Sí, con aviso |

**Solo las 2 primeras de la lista cumplen 7 de 10 en ambos y llegan a 1,50 (#1, #2).** Si el combo exige 3 patas de este bloque, la tercera tiene que ser #5, #6 o #8 (no cumplen) o venir de otros agentes (córners, tarjetas, goles). Los demás cumplen pero con cuota < 1,50 (#3, #4).

**X de 10 conjunto** (calculado con `recoleccion/bb_conjunto.py`; facilidad, no probabilidad; las series de cada equipo con rivales distintos):
- #1 + #2 (Inter Menos 17,5 remates + Lazio Más 10,5 remates): Inter de Milán 4 de 10 · SS Lazio 6 de 10.
- #1 + #5 (Inter Menos 17,5 remates + Lazio Menos 11,5 faltas): Inter 5 de 10 · Lazio 7 de 10.
- #1 + #2 + #5: Inter 3 de 10 · Lazio 5 de 10.
- #2 + #5 (Lazio Más 10,5 remates + Lazio Menos 11,5 faltas): Inter 4 de 10 · Lazio 6 de 10.
- #1 + #4 (Inter Menos 17,5 remates + Lazio Más 3,5 tiros al arco): Inter 3 de 10 · Lazio 7 de 10.
- #2 + #3 (Lazio Más 10,5 remates + Inter Menos 6,5 al arco): Inter 4 de 10 · Lazio 4 de 10.
- #1 + #2 + Lazio Menos 2,5 fueras: Inter 3 de 10 · Lazio 4 de 10.
- #2 + total Menos 29,5: Inter 3 de 10 · Lazio 3 de 10 (descartado: las dos patas se estorban).
- #1 + #2 + faltas total Menos 23,5: Inter 4 de 10 · Lazio 4 de 10.
(Los conjuntos son bajos como en cualquier combo de 3 patas; los más «fáciles» de este bloque son #1 + #5 y #1 + #4.)

**Correlaciones y reglas:** #1, #3 y #6 son el mismo guion (Inter remata poco): máximo una. #2 y #4 son el mismo guion (Lazio llega) y pueden ir juntas. Si el partido lo domina Inter desde temprano, #1, #2, #3 y #4 caen casi juntas: **combo «Lazio llega, Inter se apaga»**, no una combinación independiente. Con Lazio marcando primero, #2 y #4 suben y #1/#3 son probables; con Inter marcando primero, #2 y #4 siguen probables (Lazio persigue) y #1 se rompe si Inter se desploma sobre el área. Combo mixto de menor dependencia: #1 (Inter Menos 17,5 remates) + #5 (Lazio Menos 11,5 faltas) + una pata de otro bloque.

## Predicción comprobable para el `guion` (cuotas ≥ 1,35 con mercado directo)
1. **Inter ≤ 17 remates** (Menos 17,5 @1,70; en los 6 directos Inter hizo ≤ 14).
2. **Lazio ≥ 11 remates** (Más 10,5 @1,50).
3. Opcional, respaldo de lectura: **Lazio ≥ 3 tiros al arco** (Más 2,5 @1,32 está bajo el 1,35; para el guion se pone Más 3,5 @1,78, con aviso de que no cumple) o **total de tiros al arco ≤ 10** (Menos 10,5 @1,47).
4. Faltas: **Lazio ≤ 11 faltas** (Menos 11,5 @1,72).
Falla el guion si Inter domina desde temprano (≥ 18 remates) o hay goleada.
Sin mercado: saques de banda (esperado 34-35) y saques de meta (esperado ≈ 16).

## Límites
- Muestra n = 10 + 10 con rivales de nivel muy distinto (Frosinone, Lecce, Torino contra Dortmund, Atalanta); 6 directos de 1 a 2 años, con entrenadores/plantillas distintas; los directos de Inter dominando pesan (Lazio solo ganó 0 de 6).
- No se leyó once oficial ni el precio real del cupón (`mc-leg`) ni se releyeron cuotas a otra hora (una sola lectura 13:12). La ficha cuenta faltas Betano = faltas cometidas; remates, tiros al arco y fueras de Sofascore pueden diferir ±1 de Opta (liquidación de Betano).
- Saques de banda y de meta: sin mercado, sin recomendación.
- El modelo de equipo ≈ el precio (p modelo ≈ p del mercado en cada línea; EV de −3 % a −15 % en todas): no se demuestra ventaja de precio; los criterios de tipsters no están verificados.
