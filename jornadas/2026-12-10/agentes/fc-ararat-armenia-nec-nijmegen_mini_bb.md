# Mini BB (cuota27) · FC Ararat-Armenia – NEC Nijmegen · Europa League, jornada 6 de 8 · 12:45 Bogotá

## Con onces oficiales (11:48): SE MANTIENE el trío, pero la calidad baja de media a FLOJA
Fuente: `onces_oficiales_1150.md` (Sofascore `confirmed`, 10-dic ≈ 11:48 Bogotá) frente al probable del 9-dic. Solo viene la diferencia, no la posición de cada nuevo.
- **Ararat** pasa de 4-3-3 a **4-2-3-1 con SIETE cambios**: entran Nersesyan, Bueno, Martins, Pereira, França, Hovhannisyan y Lima; salen Bravim (portero), Oliveira, Malis, Grigoryan, Carlier, Ndour y Shaghoyan. Solo repiten Wilson, Muradyan, Balanta y Serobyan. Es un once muy distinto del que mide la ficha de 10 partidos.
- **NEC** mantiene 3-4-2-1: entran Brás y Monteiro; salen Storm y Nejašmić; ausente Sandler. Sigue completo arriba (Tadić, Chery, Linssen no aparecen como cambios).
- **Pata 1 Córners Ararat Más 2,5: en contra.** Un Ararat rotado y último de la fase de liga contra un NEC intacto: si NEC controla, Ararat puede quedarse en ≤ 2 córners; además la ficha mide a otro once (7 de 10 del rival y 9 de 10 propio ya no describen a estos jugadores).
- **Pata 2 Tarjetas totales Más 2,5: sin efecto** (o a favor leve: un equipo débil rotado suele frenar con faltas; el árbitro Berka sigue igual).
- **Pata 3 Tiros al arco NEC Menos 8,5: en contra leve.** NEC intacto contra un Ararat con otro portero y otra defensa: la goleada (que la previa de 3,5+ goles ya insinuaba) sube los tiros al arco de NEC; la ficha de «Ararat concede ≤ 8 en 9 de 10» mide a la defensa anterior.
- **Reemplazo:** no hay un trío con precio real que corrija esto sin empeorar: los que quitan córners Ararat y tiros al arco NEC o llevan «goles Menos 4,5» (previa +3,5 y goleada posible), o dos patas «Menos» de NEC, o salen por debajo de 2,2. Se mantiene, pero ya no es el mejor combo del día por sí mismo: **calidad floja** (dos de tres patas con el once en contra y la ficha midiendo a otro Ararat). Conjunto y precio real no cambian (7/10 y 7/10, 2,67); el conjunto ya no describe al once que jugará.


Hecho el 10-dic-2026 con: `bb/cand3_fc-ararat-armenia-nec-nijmegen.json` (catálogo y precio real `mc-leg` leídos 11:13 Bogotá, una sola lectura), ficha de 10 partidos (Sofascore), contexto/notas, árbitro (ValueStats), previa de Flashscore y once PROBABLE de Sofascore (leído el 9-dic ≈ 22:00; **no es el oficial**). Criterios de tipsters sin resultados verificados; tarjetas = solo amarillas (Betano cuenta puntos); no se leyó la cuota por pata del cupón (se usa la del catálogo).

## Combo elegido: calidad MEDIA (el mejor de los tres partidos) · precio real 2,67 (producto de cuotas 2,63)
**Conjunto: Ararat 7 de 10 · NEC 7 de 10** (en cuántos de sus últimos 10 se dieron las 3 patas a la vez; facilidad, no probabilidad; comprobado con `bb_conjunto.py`). Nota: el precio real (2,67) es **mayor** que el producto (2,63): Betano no descuenta correlación entre estas patas.

| # | Pata | Cuota | X/10 (equipo de la línea o local · lo que concede el rival o visitante) | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|---|
| 1 | Córners Ararat **Más 2,5** | 1,50 | Ararat 9/10 · NEC concede 7/10 | 0 (sin directos) | 4,30 | +1,80 | 0,630 | regularidad |
| 2 | Tarjetas totales **Más 2,5** | 1,33 | Ararat 8/10 · NEC 8/10 | 0 | 5,40 (solo amarillas) | +2,90 | 0,693 | ambos |
| 3 | Tiros al arco NEC **Menos 8,5** | 1,32 | NEC 8/10 · Ararat concede 9/10 | 0 | 5,05 | +3,45 | 0,732 | ambos |

p del modelo conjunta (producto de las 3, que es lo que trae cand3; no es la simulación) = **0,319** contra lo que exige el precio, 1/2,67 = 0,375: **85 % de lo exigido** (no es «precio bajo», pero está por debajo). `alertas` del modelo: ninguna.

### Lectura del partido
- **Tabla/qué se juega** (mi lectura de la posición, no dato de la fuente): Ararat 36º y último (0 pts, 4-16); NEC 8º (10 pts, 11-10), justo en el corte del top 8 (octavos directos). Modelo: NEC 70 %, empate 17 %, Ararat 12 %; goles esperados ≈ 3,2; guion de la nota: «domina visitante, ritmo abierto». En Europa Ararat perdió 0-4 en casa contra AZ, 0-2 en Salzburg y 2-3 en Torreense; NEC ganó 3-1 a Rennes en casa, 3-1 a Omonia y 4-2 en Zagreb.
- **Previa de Flashscore** (Sridhar Bhamidi): «más de 3,5 goles» (la defensa del Ararat concede mucho). Va con un partido que se le abre a NEC; **riesgo para la pata 3** (goleada ⇒ más tiros al arco de NEC) y neutra para las otras.
- **Árbitro** Berka (ValueStats, últimos 20): 4,00 tarjetas por partido, 80 % de sus partidos con 3+ tarjetas, 65 % con 4+, 2 penales en 20; sus 10 más recientes promedian 4,9. **A favor de la pata 2.**
- **Estilo (ficha):** NEC 58 % de posesión, 17,4 remates y 6,0 tiros al arco a favor; Ararat concede 10,9 remates y 4,1 tiros al arco, y 3,4 córners. Ararat hace 5,4 córners y 15,3 faltas; en Europa tuvo 3 (Salzburg), 6 (Torreense) y 5 (AZ) córners. Tarjetas (amarillas): Ararat 3,0 por partido y NEC 2,2; sus partidos tuvieron 3+ amarillas en total en 8 de 10 (Ararat) y 8 de 10 (NEC).
- **Once probable** (Sofascore, no oficial): Ararat 4-3-3 sin bajas anotadas; NEC 3-4-2-1 con Tadić, Chery y Linssen y **sin Sandler** (central). El once real hay que releerlo ≈ 1 h antes.

### Cómo afecta el once a cada pata
1. Córners Ararat Más 2,5: **sin efecto claro** (Ararat 4-3-3 completo, sin dato de extremos; NEC con tres centrales y sin Sandler podría dar algo más de espacio por fuera, pero eso es inferencia).
2. Tarjetas totales Más 2,5: **sin efecto** (el once no cambia la lectura; la pesa el árbitro y las series de 8/10).
3. Tiros al arco NEC Menos 8,5: **en contra leve**: ataque con tres creativos (Tadić, Chery, Linssen) contra la peor defensa de la fase de liga; en una goleada NEC puede pasar de 8 tiros al arco (lo hizo 2 de 10, uno en Europa: 9 contra Omonia). Aun así Ararat concede ≤ 8 en 9 de 10.

### Qué respalda y qué contradice
- **Más sólida (por p del modelo): pata 3** (0,732; colchón +3,45). **Más débil: pata 1** (córners Ararat Más 2,5; 0,630, la única con cuota 1,50 y con solo 7/10 del rival; si NEC marca pronto y se queda con el balón, Ararat puede quedarse con 2 o menos córners). Menor colchón relativo a la línea: la pata 3 (+3,45 sobre 8,5 ≈ 41 %), pero el colchón no predice cuál pata cae según el historial del repo.
- Familias distintas (córners, tarjetas, tiros al arco); una sola pata «Menos» de un equipo; **sin patas de gol ni de resultado del equipo débil** (Ararat anota ≥1 en 7/10 pero es 12 % de ganar; los 4 tríos con «goles Ararat Más 0,5» se descartaron).
- La guion: «NEC domina y gana (70 %), Ararat se defiende con faltas y tarjetas, pero sale a por córners»: coherente entre sí, sin que una pata dependa de que la otra falle. Las patas 1 y 3 empujan en direcciones distintas (córners de Ararat ⇒ Ararat con balón; NEC con pocos tiros al arco ⇒ NEC no arrasa), lo que reduce la dependencia al mismo guion.
- Ritmo y goles: la previa pide 3,5+ goles; ninguna pata es de goles. Se evitaron los tríos de «goles totales Menos 4,5» porque la previa y los 4-16 de Ararat apuntan a un partido que puede romperse (riesgo de goleada con más tiros al arco).

### Qué lo rompe
NEC marca pronto y Ararat se queda con ≤ 2 córners (pata 1); un partido muy limpio con ≤ 2 amarillas (pata 2; Berka da 3+ en 80 % de sus partidos); goleada de NEC con 9+ tiros al arco (pata 3). Tamaño: 3 patas; histórico del repo en combinadas de 3 patas: 111 de 381 (29,1 %) (2 patas 55,8 %); formato «cuota27» con «cumple»: 38,4 % contra 35,5 % del precio (sin significancia). Las 3 patas cumplen el 7 de 10 en ambos equipos (regla activa del repo).

### Por qué este y no los siguientes
- Es el único trío del partido con precio real ≥ 2,5, conjunto ≥ 7 en ambos y precio sin descuento de correlación.
- Los siguientes mejores conjuntos (7/10 y 6/10; precios 2,22–2,47) llevan **dos patas de NEC «Menos» (tiros al arco y remates)**, que caen juntas si el partido se rompe (se dieron 8 de 17); fuera.
- Los tríos con «goles totales Menos 4,5» (1,88–2,40, conjunto 6/6, precio bajo, previa de +3,5 goles) y los de 4 con «goles Ararat Más 0,5» (gol del equipo débil) quedan fuera.
- Los de 6/6 de conjunto (2,60–2,95) cambian la pata 3 por remates NEC Menos o tiros al arco totales; son iguales en familias, pero con un conjunto más bajo y p más baja.

### Alternativa (con precio real): 2,60
Córners Ararat Más 2,5 @1,50 + Tarjetas totales Más 2,5 @1,33 + Remates NEC Menos 20,5 @1,30 (NEC 7/10 · Ararat concede 9/10, esperado 14,15, colchón +6,35, p 0,716). Producto 2,59, precio real 2,60, conjunto Ararat 6/10 y NEC 6/10, p producto 0,312 (83 % de lo exigido por 1/2,60 = 0,385). Aviso del repo: «remates Menos bajo 1,50» salió en contra (vigilado) y NEC pasó de 20 remates en 3 de sus últimos 10.

**Calidad: media (la mejor de los tres partidos).** Conjunto 7 y 7, las 3 patas cumplen, árbitro y contexto a favor de la pata de tarjetas; p al 85 % de lo que exige el precio, la pata de córners es la débil y una goleada de NEC amenaza la pata 3.
