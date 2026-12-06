# Lectura de partido para BB Boost — Tottenham Hotspur - Arsenal FC (Premier League, dom 6-dic-2026 11:30 Bogotá)

Especialista estadísticas de partido: remates, tiros al arco, fueras de juego, saques de meta, saques de banda y faltas. Formato: BB Boost (mismo partido, mínimo 3 patas, cada pata cuota >= 1,50, total >= 5,00, +25 %). Rango de patas leído: 1,50-2,10.

**Fuentes y hora:** catálogo Betano BB leído 6-dic 08:37 Bogotá (`bb/tabla_bbboost_tot_ars_0840.md`; cuotas de catálogo, NO del cupón); `fichas/ficha_tottenham-hotspur-arsenal-fc.md` (cuotas de la ficha leídas 05-dic 21:51 Bogotá; muestra 10 + 10 + directos 6, Sofascore); `notas/` (guion escrito 23:45 del 5-dic), `contexto/`, `arbitros/` (ValueStats, leído 5-dic ~22:36); lectura previa `agentes/tottenham-hotspur-arsenal-fc_partido.md`. Fichas de estrategia leídas: `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`, `combinadas.md`.

**Límites:** sin onces oficiales ni probables ni bajas ni porteros; sin precio real de cupón (`mc-leg`) ni «X de 10 conjunto» (no se pudo correr `bb_conjunto.py` ni `bb_ficha.py`: solo lectura); la p del modelo sale de la tabla del 08:40, no recalculada; el `guion` del repo viene de `guion_base.py` (modelo), no de una lectura humana, y no trae predicciones; ValueStats no da faltas por partido del árbitro; saques de banda sin estrategia propia; n = 10/10 y 6 directos (pistas, no leyes); la serie de tarjetas/faltas de Flashscore-Sofascore puede diferir de lo que cuenta Betano/Opta.

## Enfoque de mercados (este partido, familias de esta lectura)
Pesan, por regularidad + contexto: saques de meta total Menos 16.5 (única «sólida»), remates de Tottenham Más (11.5) y fueras de Tottenham Más 1.5. Las demás líneas en 1,50-2,10 no pasan 7 de 10 en ambos equipos. Faltas y saques de banda quedan fuera (ninguna línea cumple y no hay estrategia/dato de árbitro). Respaldo de cada pata: regularidad (las tres cumplen) + contexto (derbi, Arsenal líder sin necesidad urgente, Tottenham 10.º, defensas que dejan poco).

## Lectura de partido (punto por punto de las fichas)

### Remates y tiros al arco (`remates_tiros_arco.md`)
| # | Punto | Dato leído | Lectura |
|---|---|---|---|
| R1 | Dominio esperado | Posesión Tottenham 64,0 % / Arsenal 59,3 %; remates 16,0 / 17,6; al arco 5,1 / 5,3; xG 1,59 / 2,16; concede remates 10,3 / 11,9. Guion repo: domina visitante; modelo 23 / 26 / 50 % | Mixto. A favor de volumen de Tottenham (más remates si va por detrás); en contra de «Menos» de Arsenal. El guion «domina visitante» es de modelo, no verificable |
| R2 | Necesidad de ganar / rotación | Arsenal 1.º (30 pts), Tottenham 10.º (19 pts); derbi sí, decisivo no; sin onces | Neutro. Sin dato de rotación |
| R3 | Rival que se encierra / concede al arco | Tottenham concede 10,3 remates y 3,3 al arco; Arsenal 11,9 y 3,4 | En contra de los Más de remates/tiros al arco de CUALQUIER equipo en cifras altas (dos defensas que dejan poco); a favor de los Menos totales |
| R4 | Marcador temprano | Sin dato (no se lee antes del partido) | SIN DATO. Si Arsenal marca pronto, Tottenham remata más (apoya Tottenham Más); si Tottenham marca pronto, sus remates bajan |
| R5 | Portero rival, bajas, once | Sin alineación, sin bajas, porteros no recolectados | SIN DATO |
| R6 | Liga / nivel | Premier League, n 10/10, directos 6 | Sin ajuste |
| R7 | Regularidad >= 7 de 10 en ambos | Ver tablas: cumplen Tottenham remates Más 11.5 (8/7); tiros al arco Tottenham Más 2.5 (9/7, cuota 1,32 fuera de rango) | A favor solo de esas líneas |

### Saques de meta, fueras de juego, saques de banda (`saques_fueras.md`)
| # | Punto | Dato leído | Lectura |
|---|---|---|---|
| S1 | Saques de meta (rival remata poco => dominador pocos; no apostar Más totales con dominador) | A favor / concedidos: Tottenham 5,1 / 8,7; Arsenal 6,5 / 8,6; esperado 6,85 / 7,6, total 14,45; directos promedio 13,3 (10-16) | EN CONTRA de totales Más (hay dominador en el guion; lección 4-nov); A FAVOR de total Menos 16.5 (esperado 14,45, directos 6/6 por debajo) |
| S2 | Fueras (ataca más + delantero de profundidad => más suyos; «Menos» ha funcionado) | A favor / concedidos: Tottenham 2,7 / 1,8; Arsenal 2,0 / 2,1; esperado 2,4 / 1,9, total 4,3; directos 5 | A favor de Tottenham Más 1.5 (2,7 de promedio; Arsenal concede 2,1); neutro para Arsenal Menos 2.5 (Arsenal hace 2,0: ≤2 solo en 5 de 10 y 1 de 5 directos). Arbitraje/VAR: SIN DATO |
| S3 | Saques de banda | Esperado 31,65 (16,25 / 15,4); 6 líneas en 1,82-1,95, colchones <= 0,25 | SIN DATO de estrategia (ficha: «falta una estrategia»); ninguna línea cumple; no se valoran como candidatas |

### Faltas (`tarjetas_faltas.md`)
| # | Punto | Dato leído | Lectura |
|---|---|---|---|
| F1 | Árbitro primero | Michael Oliver: últimos 20 -> 3,20 amarillas y 0,25 rojas pp, 4 penales; historial 199 partidos 3,9 amarillas pp; faltas pp: sin dato | SIN DATO de faltas; como proxy, árbitro poco amarillero: en contra de más faltas |
| F2 | Qué se juegan | Derbi sí, decisivo no, Arsenal líder sin urgencia | A favor de más faltas (derbi) |
| F3 | Estilo | Faltas a favor / en contra: Tottenham 13,4 / 12,5; Arsenal 9,1 / 14,5 | Arsenal (favorito) comete pocas: apoya Arsenal Menos 11.5; Tottenham Más 14.5 en contra (domina la pelota: «Más» de equipo que domina falló en Milan) |
| F4 | Marcador | Sin dato | SIN DATO |
| F5 | Faltas esperadas | Esperado 24,75 (13,95 / 10,8); zona neutra 21-26 | Neutro; ligeramente a favor de total Menos 26.5 |
| F6 | Rivalidad / directos | Directos faltas: 28, 26, 25, 23, 28, 31 (promedio 26,8) | En contra de Menos 26.5 (3 de 6 superan 26,5); a favor de «Más» solo débilmente |
| F7 | Regularidad >= 7/10 en ambos | 6 líneas de faltas, ninguna cumple | EN CONTRA de usar faltas. Además el modelo da p 0,35 a Menos 26.5 (Más 0,65) mientras la ficha espera 24,75: discrepancia sin resolver |
| F8 | Nivel europeo | No es competición europea | No aplica |

## Valoración línea por línea (cuota 1,50-2,10)
Formato: línea · cuota · esperado · colchón · L / V / D (X de n) · cumple · p modelo · veredicto. L/V = «de 10» como en la tabla (local propio o lo que concede el rival; ver ficha). El colchón es informativo y no excluye.

### Saques de meta
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p | Veredicto |
|---|---|---|---|---|---|---|---|
| Total Menos 16.5 | 1,55 | 14,45 | +2,05 | 10/10 · 8/10 · 6/6 | sí | 0,658 | **SÓLIDA** |
| Total Menos 15.5 | 1,82 | 14,45 | +1,05 | 7 · 6 · 5/6 | no | 0,572 | media-floja |
| Total Más 14.5 | 1,62 | 14,45 | -0,05 | 3 · 5 · 1/6 | no | 0,521 | floja (contra lección dominador) |
| Total Más 15.5 | 1,93 | 14,45 | -1,05 | 3 · 4 · 1/6 | no | 0,428 | floja |
| Tottenham Menos 8.5 | 1,60 | 6,85 | +1,65 | 8 · 5 · 4/6 | no | 0,730 | media (p alta; el V 5/10 depende de cuántos remates dé Arsenal) |
| Tottenham Menos 7.5 | 2,05 | 6,85 | +0,65 | 7 · 5 · 2/6 | no | 0,618 | floja-media |
| Tottenham Más 7.5 | 1,72 | 6,85 | -0,65 | 3 · 5 · 4/6 | no | 0,382 | floja |
| Arsenal Más 6.5 | 1,53 | 7,6 | +1,10 | 7 · 5 · 3/6 | no | 0,662 | media (motor «Tottenham remata», contradice guion «domina visitante») |
| Arsenal Más 7.5 | 1,95 | 7,6 | +0,10 | 7 · 4 · 2/6 | no | 0,539 | floja |
| Arsenal Menos 7.5 | 1,78 | 7,6 | -0,10 | 3 · 6 · 4/6 | no | 0,461 | floja |

### Remates
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p | Veredicto |
|---|---|---|---|---|---|---|---|
| Tottenham Más 11.5 | 1,75 | 13,95 | +2,45 | 8 · 7 · 3/6 | sí | 0,532 | **MEDIA** |
| Tottenham Menos 12.5 | 1,65 | 13,95 | -1,45 | 4 · 4 · 3/6 | no | 0,572 | floja |
| Tottenham Menos 11.5 | 2,00 | 13,95 | -2,45 | 2 · 3 · 3/6 | no | 0,468 | floja |
| Arsenal Más 12.5 | 1,50 | 13,95 | +1,45 | 2 · 8 · 4/6 | no | 0,624 | media-floja (Tottenham concede >= 13 solo 2 de 10) |
| Arsenal Más 13.5 | 1,75 | 13,95 | +0,45 | 2 · 6 · 3/6 | no | 0,529 | floja |
| Arsenal Menos 14.5 | 1,65 | 13,95 | +0,55 | 8 · 5 · 4/6 | no | 0,569 | floja (en contra de guion; Arsenal hace 17,6) |
| Arsenal Menos 13.5 | 2,00 | 13,95 | -0,45 | 8 · 4 · 3/6 | no | 0,471 | floja |
| Total Más 24.5 | 1,57 | 27,9 | +3,4 | 5 · 10 · 2/6 | no | 0,605 | media-floja (muestra de 10 a favor; directos en contra: promedio 23,7) |
| Total Más 25.5 | 1,78 | 27,9 | +2,4 | 5 · 9 · 2/6 | no | 0,530 | floja |
| Total Más 26.5 | 2,07 | 27,9 | +1,4 | 5 · 9 · 0/6 | no | 0,452 | floja (directos 0/6) |
| Total Menos 25.5 / 26.5 / 27.5 | 1,95 / 1,70 / 1,52 | 27,9 | -2,4 / -1,4 / -0,4 | V 1 · 1 · 3 de 10; D 4 · 6 · 6 de 6 | no | 0,470 / 0,548 / 0,620 | floja (muestras y directos se contradicen) |

### Tiros al arco
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p | Veredicto |
|---|---|---|---|---|---|---|---|
| Tottenham Más 3.5 | 1,78 | 4,25 | +0,75 | 8 · 5 · 3/6 | no | 0,526 | media-floja (Arsenal concede >= 4 solo en 5 de 10; directos [5,2,2,5,2,5]) |
| Tottenham Menos 3.5 | 1,95 | 4,25 | -0,75 | 2 · 5 · 3/6 | no | 0,474 | floja |
| Total Más 7.5 | 1,52 | 8,55 | +1,05 | 6 · 7 · 4/6 | no | 0,627 | media |
| Total Menos 9.5 | 1,50 | 8,55 | +0,95 | 6 · 5 · 3/6 | no | 0,636 | media-floja |
| Total Más 8.5 / Menos 8.5 | 1,90 / 1,83 | 8,55 | +0,05 / -0,05 | 4·6·4/6 / 6·4·2/6 | no | 0,493 / 0,508 | floja (en la línea) |
| Arsenal Más 4.5 | 1,80 | 4,3 | -0,2 | 2 · 6 · 3/6 | no | 0,513 | floja |
| Arsenal Menos 4.5 | 1,95 | 4,3 | +0,2 | 8 · 4 · 3/6 | no | 0,487 | floja |

(Tottenham Más 2.5 @1,32 y Arsenal Menos 5.5 @1,47 cumplen pero quedan por debajo de 1,50: fuera de este rango.)

### Fueras de juego
| Línea | Cuota | Esperado | Colchón | L / V / D | Cumple | p | Veredicto |
|---|---|---|---|---|---|---|---|
| Tottenham Más 1.5 | 1,72 | 2,4 | +0,9 | 7 · 7 · 3/5 | sí | 0,531 | **MEDIA** |
| Tottenham Menos 1.5 | 2,05 | 2,4 | -0,9 | 3 · 3 · 2/5 | no | 0,469 | floja |
| Total Más 3.5 | 1,50 | 4,3 | +0,8 | 5 · 6 · 5/5 | no | 0,666 | media-floja (directos 5/5 pero las muestras de 10 en 5-6) |
| Total Menos 4.5 | 1,70 | 4,3 | +0,2 | 7 · 5 · 2/5 | no | 0,512 | floja |
| Total Más 4.5 | 2,07 | 4,3 | -0,2 | 3 · 5 · 3/5 | no | 0,488 | floja |
| Arsenal Menos 2.5 | 1,78 | 1,9 | +0,6 | 9 · 5 · 1/5 | no | 0,480 | floja (Arsenal ≤ 2 en 5 de 10; directos [3,3,3,4,2]) |
| Arsenal Más 2.5 | 1,98 | 1,9 | -0,6 | 1 · 5 · 4/5 | no | 0,520 | floja |

(Arsenal Menos 3.5 @1,37, sólida 9/9 y 4/5, y total Menos 5.5 @1,37 quedan por debajo de 1,50: no sirven para este formato.)

### Saques de banda y faltas (todas «floja», ninguna cumple)
- Saques de banda (esperado 31,65): local Menos 16.5 @1,85 (L4 V7 D1/6, col +0,25), local Más 16.5 @1,88 (6/3/5 de 6, col -0,25), visitante Menos 15.5 @1,91 (7/3/2 de 6, col +0,1), visitante Más 15.5 @1,82 (3/7/4 de 6, col -0,1). Colchones <= 0,25, p 0,47-0,53: sin dato de estrategia; no entran.
- Faltas (esperado 24,75): total Menos 26.5 @1,78 (5/7/3 de 6, col +1,75, p 0,354), total Más 26.5 @1,98 (5/3/3, col -1,75, p 0,646), local Menos 14.5 @1,78 (5/5/3, +0,55), local Más 14.5 @1,98 (5/5/3, -0,55), visitante Menos 11.5 @1,95 (4/9/3, +0,7, p 0,354), visitante Más 11.5 @1,78 (6/1/3, -0,7). Ninguna pasa 7 de 10 en ambos; el árbitro no aporta faltas; el modelo contradice la ficha. Veredicto: fuera.

## Parejas que se pisan (reglas: máximo una «Menos de un equipo» remates/tiros al arco; sin espejos)
- Tottenham remates Más + Tottenham tiros al arco Más (2.5 / 3.5): mismo motor; usar una sola.
- Tottenham remates Más + Arsenal remates Más: remates espejo de los dos equipos (Brentford-Everton 0 de 5); no.
- Tottenham remates Más + Arsenal saques de meta Más 6.5: los saques de meta de Arsenal son remates desviados de Tottenham; mismo motor.
- Tottenham remates Más + tiros al arco total Más 7.5 / remates total Más: mismo motor de volumen.
- Tottenham fueras Más 1.5 + fueras total Más 3.5: pata duplicada.
- Tottenham remates Más + Tottenham fueras Más: ataque de Tottenham en ambos, pero miden cosas distintas (volumen frente a línea defensiva de Arsenal); solapamiento parcial, no espejo estricto.
- Saques de meta total Menos 16.5 frente a remates Más: tensión baja (a 27,9 remates esperados el esperado de saques de meta es 14,45; 16.5 deja 2 de margen). Si el partido se abre y los remates pasan de 30, esa pata sufre.
- Saques de meta total Menos + Menos 15.5 o Más 12.5: la ventana 13-16 es excluyente con Más; no combinar los dos lados.

## Recomendación para el BB Boost (estas familias)

**Patas que recomiendo (3 núcleo, en este orden de respaldo):**
1. **Saques de meta total Menos 16.5 @1,55 (sólida).** Cumple 10/10 y 8/10, directos 6/6 (10-16), esperado 14,45. Contra: fallos de Arsenal en 21 y 19; el catálogo la daba a 1,44 en la ficha de anoche y 1,55 a las 08:37 (la cuota se movió: verificar en el cupón que siga >= 1,50, margen 0,05). Línea una unidad más segura: Menos 17.5 @1,29 (cumple; rompería el mínimo de 1,50 por pata).
2. **Tottenham remates Más 11.5 @1,75 (media, cumple).** 8/10 y 7/10, esperado 13,95, directos 3/6 (fallos con 6, 3 y 10). A favor: 64 % de posesión y 16,0 remates por partido; si Arsenal marca pronto, Tottenham persigue. Contra: Arsenal concede solo 10,3-11,9 y el guion del repo dice «domina visitante». Una unidad más segura: Más 10.5 @1,47 (bajo 1,50).
3. **Tottenham fueras Más 1.5 @1,72 (media, cumple).** 7/10 y 7/10, directos 3/5, esperado 2,4; hace 2,7 por partido y Arsenal concede 2,1. Contra: depende del arbitraje/VAR y del mismo ataque de Tottenham que la pata 2. Una unidad más segura: Más 0.5 @1,18 (10/10 y 9/10, directos 5/5; muy por debajo de 1,50).

**Problema de precio:** el producto de catálogo de las 3 es 1,55 x 1,75 x 1,72 = 4,67, por debajo de 5,00; y Betano suele bajar el precio real cuando las patas se parecen (las patas 2 y 3 comparten motor). Hace falta una 4.ª pata de otra familia (córners, goles o tarjetas, con su propio respaldo) que no sea espejo, o aceptar la variante con saques de meta total Menos 15.5 @1,82 en lugar de la 16.5 (producto 5,48, pero esa pata no cumple: Arsenal 6/10). El precio real se confirma solo con `mc-leg`.

**Alternativa de reserva dentro de estas familias:** Tottenham saques de meta Menos 8.5 @1,60 (p 0,73, L 8/10, V 5/10, no cumple) en lugar de la pata 3, si se quiere quitar el segundo motor «Tottenham ataca»; contra: sube si Arsenal remata mucho.

**Patas que NO recomiendo:** todo faltas y saques de banda; remates totales Más o Menos (muestras y directos se contradicen); Arsenal remates Más 12.5 (Tottenham concede >= 13 solo 2 de 10) y espejo con la pata 2; Arsenal remates Menos 14.5 y tiros al arco Menos de Arsenal 4.5 (en contra del guion y no cumplen; además no más de una «Menos de un equipo»); Arsenal fueras Menos 2.5 (directos 1/5, Arsenal ≤ 2 en solo 5 de 10); Arsenal saques de meta Más 6.5 (mismo motor que la pata 2 y contradice el guion); tiros al arco Tottenham Más 3.5 (espejo de la pata 2, no cumple); saques de meta totales Más (lección del dominador).

**Probabilidad honesta (sin onces y sin precio real):** con la p del modelo de la tabla, las 3 patas núcleo dan 0,532 x 0,531 x 0,658 = 0,186 si fueran independientes (con solapamiento parcial entre 2 y 3 sería algo mayor o menor; no se midió). Con una 4.ª pata de p ≈ 0,60 baja a ≈ 0,11. El equilibrio con boost +25 % ronda el 16 % (a precio 5,00; comprobar % del cupón). Son lotería: stake mínimo. Ojo: el esperado de la ficha se infla en bandas altas (combinadas.md punto 7); el colchón +2,45 de remates no es margen real. Quedan sin medir: «X de 10 conjunto», onces, precio mc-leg.

## Predicciones comprobables para el `guion`
- Saques de meta totales <= 16 (esperado 14,45; ventana 13-16).
- Tottenham >= 12 remates (esperado 13,95).
- Tottenham >= 2 fueras de juego (esperado 2,4).
- (Solo seguimiento, no apostar) Arsenal <= 11 faltas (esperado 10,8; Arsenal 9/10 de sus partidos).
Se califican con las estadísticas finales (Sofascore/Flashscore; las de jugador con Opta).
