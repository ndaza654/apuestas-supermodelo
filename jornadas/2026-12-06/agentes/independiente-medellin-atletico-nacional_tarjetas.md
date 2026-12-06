# Tarjetas · Independiente Medellín – Atlético Nacional (clásico paisa) · 6-dic-2026 18:30 Bogotá

Fuentes: ficha (`fichas/ficha_...json`, claves `tarjetas` y `contexto`), `betano/...json` (lectura 6-dic 02:52 UTC, una sola lectura), `arbitros/...json` (ValueStats, leído 5-dic ~22:35), `contexto/` y `notas/` (Sofascore, 5-dic ~23:30). Series: n = 10 por equipo (cualquier sede, el primer elemento es el partido más reciente) y 6 directos. Orientación de los pares: [a favor, en contra] por equipo; en directos [local, visitante] (comprobada contra los «D» de la ficha).

## Enfoque de mercados
Betano ofrece de tarjetas: total 6,5; 1T 2,5; equipo local 3,5; equipo visitante 3,5; «más tarjetas que» (1 / X / 2); «ambos con 1» y «ambos con 2 tarjetas». No hay más líneas de total, ni 1T por equipo. Hay que tomar en cuenta que Betano cuenta en puntos (roja = 2) y la serie solo trae amarillas: queda por debajo si hubo rojas. En este partido pesa, porque Roldán tiene 0,55 rojas por partido en sus últimos 20, y en las líneas ajustadas (6,5 y 3,5) una roja cambia el resultado.

## Lectura de tarjetas (puntos de `estrategias/tarjetas_faltas.md`)
1. **Árbitro (Wilmar Roldán, ValueStats, n = 20 recientes, 231 históricos).** Últimos 20: 4,9 amarillas + 0,55 rojas por partido = 5,45 tarjetas y ≈ 6,0 puntos Betano; 0,40 penales por partido (8 en 20). Superó 3,5 tarjetas en 75 %, 4,5 en 50 % y 5,5 en 40 %. Histórico 231: 4,9 amarillas y 0,32 rojas por partido (≈ 5,5 puntos). **Lectura: sin dato para 6,5 (ValueStats no da ese umbral).** Su media (5,5–6,0 puntos) queda por debajo de la línea de 6,5 y por debajo de lo esperado por equipos (6,95): **en contra de Más 6,5, ligeramente a favor de Menos 6,5**. Ojo: la muestra de 20 mezcla competiciones (no se sabe cuántos son de la liga) y 40 % de más de 5,5 tarjetas es una sola cifra. Confianza media-baja. No hay faltas del árbitro (requiere cuenta).
2. **Qué se juegan.** Clásico (`derbi: true`), Group A, ronda 5, Medellín 2.º y Nacional 1.º con 6 pts cada uno; importancia alta. **A favor** de más tarjetas (tensión de derbi). No hay banderas de rotación, necesita_ganar ni nada_en_juego. Forma reciente: sin dato en el repo.
3. **Estilo.** Posesión Nacional 62,7 % contra 46,3 % de Medellín; Nacional hace 12,9 faltas por partido y Medellín 11,4. Quien defiende más (Medellín) comete menos faltas en datos; el favorito (Nacional) más. Mixto: **sin dato claro / ni a favor ni en contra**. Nacional recibe 4,1 amarillas y concede 4,0 (partidos con mucho de todo); Medellín recibe 3,5 y concede solo 2,3.
4. **Marcador.** Modelo: local 27 %, empate 29 %, visitante 44 %; goles esperados 2,6. Partido cerrado/tardío suma tarjetas; una goleada de Nacional restaría. Lectura: **neutro**; hipótesis sin verificar: si Medellín va perdiendo, tendería a acumular tarjetas.
5. **Faltas esperadas.** 22,8 (≥ 26 sube, ≤ 21 baja): **sin señal (zona media-baja)**.
6. **Directos (n = 6).** Totales de amarillas: 12, 4, 3, 3, 4, 8 (media 5,7). Más 6,5: 2 de 6; Menos 6,5: 4 de 6. Local Más 3,5: 2 de 6; visitante Más 3,5: 1 de 6. Los directos van **en contra de Más** (n pequeño; cuántos son de la misma competición no consta).
7. **Regularidad.** Ninguna línea de tarjetas de Betano cumple 7 de 10 en AMBOS equipos (ver tabla). «Ambos con 2» cumple 10 de 10 + 10 de 10, pero la cuota es 1,25. «Más tarjetas que»: ver abajo.
8. **Nivel europeo (×1,04).** No aplica (liga colombiana).

## Tabla por línea (L = Medellín, V = Nacional, D = directos; X de n)
| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple 7/10 en ambos |
|---|---|---|---|---|---|---|---|---|
| Total 6,5 | Más | 1,70 | 6,95 | +0,45 | 3 de 10 | 6 de 10 | 2 de 6 | NO |
| Total 6,5 | Menos | 2,07 | 6,95 | −0,45 | 7 de 10 | 4 de 10 | 4 de 6 | NO |
| Medellín 3,5 | Más | 1,88 | 3,75 | +0,25 | 3 de 10 | 6 de 10 | 2 de 6 | NO |
| Medellín 3,5 | Menos | 1,87 | 3,75 | −0,25 | 7 de 10 | 4 de 10 | 4 de 6 | NO |
| Nacional 3,5 | Más | 1,98 | 3,20 | −0,30 | 2 de 10 | 8 de 10 | 1 de 6 | NO |
| Nacional 3,5 | Menos | 1,78 | 3,20 | +0,30 | 8 de 10 | 2 de 10 | 5 de 6 | NO |
| 1T 2,5 | Más / Menos | 1,98 / 1,78 | sin dato | sin dato | sin estadística por tiempo | | | sin ficha |
| Más tarjetas que | Medellín / X / Nacional | 2,15 / 4,90 / 2,42 | 3,75 vs 3,20 | — | ver nota | | 4 / 1 / 1 de 6 | sin umbral |
| Ambos con 1 | Sí / No | 1,04 / 9,00 | — | — | 10 de 10 | 10 de 10 | 6 de 6 | sí, pero cuota < 1,40 |
| Ambos con 2 | Sí / No | 1,25 / 3,75 | — | — | 10 de 10 | 10 de 10 | 3 de 6 | sí, pero cuota < 1,40 |

(L/V en las líneas de equipo: para Medellín «L» es su propia serie y «V» lo que concede Nacional, y viceversa para Nacional, tal como la ficha.)
Es decir, los dos Más de equipo y el total tienen un equipo que cumple (Nacional Más 3,5: 8 de 10) y el otro no (Medellín solo 3 de 10).

## Cálculos propios (series por equipo, n = 10)
- **Más tarjetas que** (comparando en cada equipo lo propio con lo del rival): Medellín recibió más que su rival en 7 de 10 (empató 2, menos 1). Nacional recibió más que su rival en 4 de 10 (empató 2, menos 4). Directos (orientación [local, visitante]): Medellín 4, empate 1, Nacional 1. Cruzando: Medellín más ≈ 5,5 de 10 por las dos series (7 y 4); empate ≈ 2 de 10; Nacional más ≈ 2,5 de 10 (4 y 1). Por esperado: 3,75 contra 3,20, diferencia pequeña. **La dependencia entre equipos no está modelada**; n = 10, estimación gruesa. Cuota de Medellín 2,15 (probabilidad implícita 46 %): p cruda 0,45–0,55 → p·cuota−1 entre −3 % y +18 %. Matiz de contexto: Nacional domina el balón (62,7 %) y el favorito suele cometer menos faltas, pero Nacional comete más faltas (12,9) y recibe más amarillas (4,1) que Medellín (3,5); sus rivales reciben solo 2,3 en los partidos de Medellín. Empates cuentan como falla en ambas selecciones.
- **Ambos con N** (equipos con ≥ N amarillas; en puntos es igual o mejor): N = 1: Medellín 10 de 10 y Nacional 10 de 10 (directos 6 de 6). N = 2: 10 de 10 y 10 de 10 (directos 3 de 6: en 3 de 6 uno de los dos no llegó a 2). N = 3 (no ofrecido): Medellín 8 de 10, Nacional 10 de 10. Un «Sí» a 1,25 equivale a ≈ 80 % (77 % sin margen); con p prudente 0,88–0,92 daría +10 % a +15 %, pero 1,25 < 1,50 **no sirve de pata del BB Boost**. «Ambos con 2 No» 3,75: va contra la serie.
- **p con el esperado (Poisson, solo orientativo):** total ≥ 7 (Más 6,5) 54 % (59 % si se suman ≈ 0,3 por rojas); Medellín ≥ 4 52 %; Nacional ≥ 4 40 %. EV con esas p: Más 6,5 @1,70 entre −8 % y 0 %; Menos 6,5 @2,07 entre −5 % y +3 % (p 0,46–0,50); Medellín Más 3,5 @1,88 −3 %; Nacional Menos 3,5 @1,78 +7 % (p 0,60). No decide nada: cuotas ≈ p del modelo.

## Contexto de ESTE partido, a favor y en contra
- A favor de más tarjetas: clásico y primer vs segundo del grupo; Nacional viene subiendo (en sus últimos 3 partidos 10,0 amarillas por partido contra 8,1 de promedio: 12, 6, 12); Medellín 4, 4, 12 en los últimos 3 (el 12 fue un rival de tarjetas).
- En contra: árbitro ≈ 6,0 puntos (línea 6,5), directos con 5,7 de media; faltas esperadas 22,8 (no suben); sin necesidad de ganar en el grupo (6 pts y ronda 5).
- Sin leer: onces, bajas, penales concretos y forma reciente; no se inventa. Roldán trae 0,40 penales por partido (sube riesgo de tarjetas por protestas).

## Veredicto de tarjetas para el BB Boost
Ninguna línea de tarjetas cumple el 7 de 10 conjunto, por eso tarjetas es **apoyo de contexto, no pata sólida**. Si el usuario quiere una pata de tarjetas (todas ≥ 1,50 en el catálogo; releer en cupón), por orden:
1. **Nacional Menos 3,5 @1,78**: L 8 de 10 (los rivales de Medellín recibieron ≤ 3 en 8 de 10), V 2 de 10 (Nacional recibió ≤ 3 solo en 2 de 10), D 5 de 6, colchón +0,3. Una sola serie sostiene, la otra contradice; rompe: una roja o un partido áspero donde Nacional pierda el balón.
2. **Total Menos 6,5 @2,07**: Medellín 7 de 10, Nacional 4 de 10, D 4 de 6, árbitro 5,5–6,0 puntos. Contexto de derbi y los últimos 3 de Nacional la contradicen. Rompe: derbi caliente con roja (Roldán 0,55 rojas por partido).
3. **Total Más 6,5 @1,70**: contexto de clásico y esperado +0,45 a favor; árbitro, directos (2 de 6) y Medellín (3 de 10) en contra.
4. **Medellín más tarjetas que Nacional @2,15** y **Medellín Más 3,5 @1,88**: Medellín 7 de 10 más que su rival, pero ninguna regularidad en ambos.
5. 1T 2,5 (1,98 / 1,78): sin estadística por tiempo, no hay ficha; no se recomienda ni se excluye.
Líneas con cuota < 1,50 (ambos con 1/2 Sí) cumplen la regularidad pero no sirven de pata BB.

## Predicción comprobable para el guion
«Total de tarjetas en puntos Betano ≥ 6 y ≤ 8 (media de Roldán ≈ 6,0 más derbi); Nacional con ≤ 3 amarillas y Medellín con al menos tantas como Nacional.» Se califica con las tarjetas del partido (Flashscore/Sofascore, contando rojas = 2). Alternativa más directa con mercado: «Nacional Menos 3,5 @1,78».
Límites: solo amarillas en la serie; árbitro sin dato de línea 6,5; sin onces; una sola lectura de cuotas (6-dic 02:52 UTC = 5-dic 21:52 Bogotá); dependencia entre equipos no modelada; criterios de tipsters sin resultados verificados.
