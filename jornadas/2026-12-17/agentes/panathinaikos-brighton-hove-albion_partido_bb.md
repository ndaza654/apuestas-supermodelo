# Patas de estadísticas de partido para el BB Boost — Panathinaikos – Brighton (17-dic, 15:00 Bogotá)
Fuentes: `registro/lineas.csv` (Betano, una sola lectura 11:32 Bogotá), ficha/entrada, contexto, notas, `agentes/..._partido.md` (13:50), `onces_oficiales_1400.md` (Panathinaikos y Brighton: «cambios menores, sin efecto en las patas»; no hay once oficial detallado para este partido en el archivo), `estrategias/remates_tiros_arco.md` y `saques_fueras.md`. Solo medias. Sin directos (0). El once es contexto ligero.
**Betano NO ofrece saques de meta ni de banda en este partido** (solo esperado de ficha: meta 14,6; banda 40,05; no se proponen). Fueras: solo 1T, local, visitante y total 3,5. Faltas: solo 3 líneas (total 25,5, local 11,5, visitante 13,5).

## Contexto común (a favor / en contra para estadísticas)
- A favor de remates/al arco/faltas: última jornada de la fase, ambos con 9–11 pts pueden entrar al top 8 con victoria (necesitan ganar); Pana local, Olímpico; árbitro Milanovic (26 faltas/partido en sus últimos años, 5,17 amarillas) → partido físico.
- En contra: las dos series vienen de ligas distintas (Pana: liga griega con 16,5 remates a favor y 9,0 en contra, inflada por rivales débiles; Brighton: Premier). En Conference Pana hizo 13/24/17 remates y 2/8/12 al arco (muy irregular). Previa de Flashscore: Ambos marcan y +2,5 (partido abierto empuja los tiros al arco al alza). Sin marcador temprano que leer.

## Candidatas (cuota ≥ 1,50, que es lo que pide el BB; X de 10: L = Panathinaikos, V = Brighton, sobre la línea pedida)
| # | Pata | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tiros al arco total Menos 10,5 | 1,62 | 8,5 | +2,0 | 9/10 | 8/10 | 0/0 | SÍ | 0,585 |
| 2 | Fueras Pana Menos 2,5 | 1,57 | 1,73 | +0,77 | 8/9 | 6/10 | 0/0 | no | 0,605 |
| 3 | Remates Pana Más 12,5 | 1,60 | 13,3 | +0,8 | 9/10 | 4/10 | 0/0 | no | 0,580 |
| 4 | Remates Brighton Menos 16,5 (equipo Menos) | 1,55 | 13,35 | +3,15 | 10/10 | 5/10 | 0/0 | no | 0,610 |
| 5 | Remates total Menos 29,5 | 1,72 | 26,65 | +2,85 | 7/10 | 6/10 | 0/0 | no (6 en V) | 0,542 |
| 6 | Faltas Pana Más 11,5 (cuota 1,78) | 1,78 | 13,4 | +1,9 | 10/10 | 2/10 | 0/0 | no | 0,561 |
| 7 | Tiros al arco Brighton Menos 5,5 (equipo Menos) | 1,83 | 4,15 | +1,35 | 9/10 | 4/10 | 0/0 | no | 0,518 |
| 8 | Tiros al arco Pana Más 3,5 | 1,50 | 4,35 | +0,85 | 7/10 | 4/10 | 0/0 | no | 0,626 |
Descartadas por cuota <1,50 o regularidad: tiros al arco Pana Menos 5,5 @1,34, fueras Brighton Menos 1,5 @1,62 (5/9, 7/10; colchón +0,08), faltas total Más 25,5 (9/10 y 2/10), remates Pana Menos 14,5 (3/10 en Pana).
Datos crudos que sostienen cada una: sot total ≤10 en 9/10 partidos de Pana y 8/10 de Brighton (los 2 fallos de Brighton: 12 y 13; de Pana: 17 vs CSKA; en Conference sola 4 de 6). Pana fueras: 0–2 en 8 de 9 (4 vs AEK) y 3 de 3 en Conference (2,1,2). Pana remates >12,5 en 9/10 (en Conference 13/24/17); Brighton concede >12,5 en 4/10 (13,14,13,21). Brighton remates >16,5 en 5/10 (18,18,26,27,20); Pana concede 3–15 siempre ≤16,5. Pana faltas ≥12 en 10/10 (en Conference 12,14,12: pegado a 11,5); los rivales de Brighton cometen ≥12 solo 2/10.

## Lectura por criterio
- Regularidad ≥7/10 en ambos: solo la #1. Las demás tienen a Pana alto y a Brighton bajo (la fuerza de la serie de Pana es de liga local).
- Contexto: favorece partido tenso con muchos remates y al arco bajos por ambos concediendo poco (9,0 y 10,1 remates; 2,8 y 3,1 al arco). Contradice: ambos necesitan ganar y la previa pide goles.
- Relaciones: #1, #2, #3 y #4/#5 apuntan a «Pana domina y Brighton controlado, pocos disparos a puerta»; si Brighton marca pronto, #3 sube y #4 cae junto (regla: máximo UNA pata «equipo Menos»: #4 o #7, no ambas).

## X de 10 conjunto (`bb_conjunto.py`; facilidad, no probabilidad)
- #1 + #2 + #3: Pana 6 de 9 · Brighton 4 de 10.
- #1 + #2 + #4 (Brighton Menos 16,5): Pana 7 de 9 · Brighton 3 de 10.
- #1 + #2 + #5: Pana 7 de 9 · Brighton 3 de 10.
- #1 + #2 + #6 (faltas Pana Más): Pana 7 de 9 · Brighton 1 de 10 (faltas rompe la serie de Brighton).
- #1 + #3 + #6: Pana 8 de 10 · Brighton 1 de 10.
- #1 + #2 + #3 + #6: Pana 6 de 9 · Brighton 1 de 10.

## Propuesta (precio real a leer con mc-leg; producto no es precio)
- Principal: #1 tiros al arco total Menos 10,5 + #2 fueras Pana Menos 2,5 + #3 remates Pana Más 12,5 (producto 4,07: no llega a 5; para BB ≥5,00 hace falta una 4.ª pata de otra familia: goles/córners/tarjetas de otro agente).
- Alternativa más segura de partido: sustituir #3 por #4 (Brighton Menos 16,5) o #5 (remates total Menos 29,5), nunca ambos con #7.
- Faltas Pana Más 11,5 @1,78 solo si se acepta que Brighton cumple 2/10 (conjunto 1/10).
Predicción para el guion: tiros al arco totales ≤ 10; Pana ≤ 2 fueras; remates Pana ≥ 13; remates Brighton ≤ 16.
Límites: n=10 por equipo, 0 directos, series de Pana mezcladas con liga griega, una sola lectura de cuotas (11:32), sin once oficial detallado de este partido, sin saques de meta/banda en Betano, modelo p ≈ 52–63 % (nada es «muy probable» >70 %).
