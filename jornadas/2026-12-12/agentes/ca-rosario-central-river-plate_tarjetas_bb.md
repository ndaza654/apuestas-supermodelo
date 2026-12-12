# Rosario Central – River · Tarjetas para el BB Boost (final Clausura, La Plata, 12-dic 17:00 Bogotá)
Lectura del 12-dic ≈ 15:00 Bogotá. Cuotas del cupón: `bb/precios_ros_1440.json` (14:35). Cuotas de la ficha/Betano: 01:03 (se movieron, ver abajo). Once oficial NO leído (sale ≈ 16:00). Insumos: ficha (`tarjetas`, `contexto`), `informes/..._resultado.json`, `arbitros/`, `notas/`, `contexto_fresco.md`. No existe previa de Flashscore para este partido.

## Límites que se dicen siempre
- Betano cuenta PUNTOS (amarilla 1, roja 2); la serie de la ficha (Flashscore/Sofascore) solo cuenta AMARILLAS: queda por debajo si hubo rojas. Con este árbitro y estos dos clubes hubo 9 expulsiones en 44 partidos (≈ 1 cada 5; El Gráfico vía contexto fresco): en líneas ajustadas la serie subestima.
- Estadísticas del árbitro: solo ValueStats (promedios, n 20 y 189); no hay faltas por partido propias ni su comportamiento en finales.
- 1T: la ficha dice «sin estadística por tiempo en la muestra»: sin X de 10 ni esperado para las patas de 1T.
- Dependencia entre equipos no modelada en la ficha; las series son por equipo contra rivales distintos.
- Brecha de fuentes (importante): ficha = 5,55 amarillas esperadas y árbitro = 5,1 tarjetas (últimos 20) / 5,6 amarillas (189); pero el modelo trae 7,32 puntos (sin contexto 6,90) y las líneas de Betano implican ≈ 6,88. El modelo está anclado a Betano, no es evidencia independiente. Las cuotas de tarjetas se movieron hacia «Más» entre las 01:03 y las 14:35 (Más 6,5: 1,82 → 1,60; Menos 6,5: 1,91 → 2,25; Más 7,5: 2,37 → 2,00; Menos 7,5: 1,55 → 1,75; Central Más 3,5: 2,02 → 1,80; River Más 3,5: 2,12 → 1,87; 1T Más 2,5: 2,07 → 1,90). No encontré la causa.

## Lectura de tarjetas (cada punto de `estrategias/tarjetas_faltas.md`)
1. Árbitro (Falcón Pérez, ValueStats `/referee/16686`, leído 11-dic): 189 partidos, 5,61 amarillas y 0,16 rojas por partido; últimos 20 (jun–dic 2026): 4,90 + 0,20 = 5,10 tarjetas (5,3 puntos); superó 3,5 / 4,5 / 5,5 en 70 / 60 / 40 %; 6 o más en 40 %; últimos 10 de la muestra: 6,00; visitantes 2,9 y locales 2,0 amarillas. Con River 23 partidos (2 expulsados propios, 3 rivales), con Central 21 (1 propio, 3 rivales); 0,20 penales por partido. **Sin dato de la liga por separado en la muestra** (mezcla Libertadores, Mundial, Emiratos). Lectura: **a favor de Menos 6,5/7,5** (su media está 1–1,5 por debajo); **en contra de Más 6,5** (necesita +1,4 sobre su media); neutro para Más 4,5/5,5 (no son patas de BB: 1,25 y 1,47).
2. Qué se juegan: final, decisivo, sin derbi, nadie con rotación (`notas/`). **A favor de Más** (tensión, protestas, tácticas). Contra: finales con primeros tiempos cerrados (hechos de las notas): pesa contra 1T Más.
3. Estilo: sin sistema leído en ninguna fuente (no se inventa). Central con zaga rota (Ovando/Ávila/Ibarra tocados) → faltas tácticas, a favor de Más de Central; guion del repo dice «domina River» (49 % modelo) y el favorito comete menos faltas, lo cual favorece Menos de River. Sin dato firme: neutro.
4. Marcador: cruces de 2026 0-0, 1-0, 1-0 (cerrados = más tarjetas tardías) pero River viene de 6-1. Neutro/ligero a favor de Más si sigue cerrado.
5. Faltas esperadas: ficha `faltas` no revisada aquí; sin dato leído en este análisis.
6. Directos (6, orden local-primero, amarillas): Central 6,7,2,2,2,4 (media 3,8) y River 4,2,4,10,2,1 (3,8); totales 10,9,6,12,4,5 (media 7,7). Total > 6,5 en 3 de 6; ≤ 6,5 en 3 de 6; Central más que River en 3, River más en 2, 1 empate. Partido de 2-ago: Central terminó con 10. Dividido: **ni a favor ni en contra** de ninguna línea (n 6).
7. Regularidad (X de 10 en amarillas; L = Central, V = River; cumple = ambos ≥ 7): ver tabla. «Ambos con 2 tarjetas» Sí @1,29: Central 7 de 10, River 4 de 10 (a favor propio ≥ 2): no cumple. «Más tarjetas que»: Central 2,15 · empate 4,80 · River 2,42; esperado 2,60 vs 2,95 (ligera ventaja River), directos 3-2-1: sin señal clara.
8. Nivel europeo: no aplica (Argentina).

## Tabla de patas de tarjetas (cuota = cupón 14:35)
| Pata | Cuota | Esperado | Colchón | L/V/D (amarillas) | Cumple | Árbitro/contexto |
|---|---|---|---|---|---|---|
| Total Más 6,5 | 1,60 | 5,55 | −0,95 | 3 de 10 / 1 de 10 / 3 de 6 | No | ref. en contra; contexto a favor; modelo 7,3 a favor |
| Total Más 7,5 | 2,00 | 5,55 | −1,95 | 2 / 1 / 3 de 6 | No | idem, más lejos |
| Total Menos 6,5 | 2,25 | 5,55 | +0,95 | 7 / 9 / 3 de 6 | Sí | ref. a favor; contexto y modelo en contra |
| Total Menos 7,5 | 1,75 | 5,55 | +1,95 | 8 / 9 / 3 de 6 | Sí | ref. a favor; contexto y modelo en contra |
| Central Más 3,5 | 1,80 | 2,60 | −0,90 | 1 / 3 / 3 de 6 | No | zaga rota a favor; propio 2,0 por partido |
| Central Menos 3,5 | 1,95 | 2,60 | +0,90 | 9 / 7 / 3 de 6 | Sí | ref. neutro; zaga rota y final en contra |
| River Más 3,5 | 1,87 | 2,95 | −0,55 | 6 de 10 (Central concede ≥4) / 1 de 10 (propio) / 3 de 6 | No | visitantes del árbitro 2,9; propio 1,9 |
| 1T Más 2,5 | 1,90 | sin dato | sin dato | sin estadística por tiempo | n/d | final cerrada al inicio en contra; modelo 1T 2,38 (≈ 40–45 % de ≥ 3, mi estimación) |

Nota de la columna V: en las líneas de equipo, L/V son «el propio a favor» y «lo que el rival concede»; la tabla de arriba lo da en ese orden solo para Central/River Más.

## Conjuntos de tarjetas (serie amarillas; `bb_conjunto.py`, «mas/menos»)
- Total Más 6,5 + Central Más 3,5 + River Más 3,5: Central 1 de 10 · River 1 de 10. Equivale casi a «ambos ≥ 4» (total ≥ 8): la pata Más 6,5 sobra.
- Total Más 6,5 sola: 3 de 10 · 1 de 10. Total Más 7,5: 2 · 1.
- Total Menos 6,5 + Central Menos 3,5: 7 de 10 · 7 de 10. Menos 7,5 + Central Menos 3,5: 8 · 7.
- Total Menos 6,5 + River Menos 3,5: 4 · 9 (River Menos 3,5 no es candidata).

## Lectura por candidato con tarjetas (sección A del brief)
- **Sólidas por datos (regularidad + árbitro):** Central Menos 3,5 (9/7, +0,9) y Total Menos 6,5/7,5 (7–9 de 10, +1 a +2). Solo #17 las trae (Central Menos 3,5 + Total Menos 6,5 con tiros al arco Más 7,5 y remates Más 23,5): conjunto 5 de 10 Central · 4 de 10 River, el más alto de la sección A, pero p modelo 0,158 (la más baja) y precio 5,0 justo (confirmar ≥ 5,00 en el cupón). **Contexto y modelo contradicen las patas de Menos:** final con tensión, árbitro con 6,0 en sus últimos 10, campo malo, zaga rota, y el mercado se movió +0,34 en Menos 6,5. Contradicción abierta: los datos de amarillas dicen Menos, el precio y el modelo dicen Más.
- **Débiles por datos:** Central Más 3,5 (1 de 10 propio, colchón −0,9) y River Más 3,5 (1 de 10 propio, −0,55) aparecen en #73, #61, #88, #96, #99, #104, #119, #120, #122, #124, #127, #129; Total Más 6,5 (3 y 1 de 10, −0,95) en #73, #61, #88, #98, #99, #117, #122, #124. Las tres Más juntas (#61, #99, #88 parcial) exigen que AMBOS equipos lleguen a 4 puntos (1 de 10 y 1 de 10 conjunto): es una sola apuesta a «partido muy caliente», no tres patas independientes. Lo que las respalda es contexto (final, zaga rota, modelo 7,3 anclado al precio) y el mercado, no la serie.
- **1T Más 2,5** (#73, #88): sin dato; contexto lo contradice (primeros tiempos cerrados) y el «1T empate» (#99) tampoco tiene serie. Pata sin respaldo medible.
- **Total Más 7,5 @2,00** (#96, #119, #129): colchón −1,95, 2 y 1 de 10, ref. por debajo: la más floja.
- **EV (p·cuota−1, informado, no manda):** Menos 6,5 @2,25: con p árbitro ≈ 0,65 (estimado de 40 % > 5,5, n 20) +46 %; con p del modelo ≈ 0,42 −5 %. Más 6,5 @1,60: p modelo ≈ 0,55 −12 %; con p árbitro ≈ 0,32 −49 %. Son estimaciones mías de las medias/desviaciones, rango amplio.

## Qué valen la pena
1. Si el combo debe llevar tarjetas con respaldo de números: **#17** (única con patas de Menos que cumplen y conjunto 5/4), asumiendo que contexto contradice y que p modelo es baja.
2. Si el criterio es contexto (final, tensión, Central tocado): **una sola pata de tarjetas Más**, Total Más 6,5 @1,60 (mejor que apilar «Más equipo») dentro de combos tipo #117/#122/#124/#129 donde las demás patas no son de tarjetas. Evitar combos con 3 patas de tarjetas Más (#73, #61, #88, #99): una sola hipótesis con 1 de 10 conjunto, y 1T sin dato.
3. No elegir «Más» y «Menos» de tarjetas a la vez; decidir antes si el guion es partido caliente o cerrado/controlado. Releer cuotas de tarjetas y once oficial (≈ 16:00) antes de enviar: si Campaz/Ovando/Ávila cambian, el guion de faltas de Central cambia.

## Predicción comprobable para el `guion`
- Tarjetas totales (puntos Betano) entre 4 y 7, con Menos 7,5 como lectura de datos; si Betano cierra en Más 6,5 por cuota 1,60 se mide contra eso. Marcar: «total ≤ 6 puntos» (árbitro/datos) vs «total ≥ 7» (modelo/contexto) para calificar cuál lectura acertó. Cuota del guion: Menos 7,5 @1,75 (≥ 1,35, con mercado directo).
