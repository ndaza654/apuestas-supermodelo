# Tarjetas · Liverpool–Bournemouth (EFL Cup, 16-dic-2026, 15:00 Bogotá)

Fuentes: ficha `fichas/ficha_liverpool-fc-afc-bournemouth.json` (Sofascore/Flashscore, 15-dic), informe del modelo `informes/..._resultado.json`, catálogo Betano `bb/catalogo_1410.json` (14:09 Bogotá; las cuotas coinciden con las de la ficha), árbitro ValueStats (leído 15-dic ~22:30), once oficial `onces_oficiales_1410.md` (14:10).

## Enfoque de mercados
Pesan tarjetas totales (Más 2,5 / 3,5), por equipo, «ambos reciben tarjeta» y «equipo con más tarjetas». 1T tiene cuota pero NO hay estadística por tiempo en la ficha (los resultados de 1T son solo del modelo).

## Límites (siempre)
- Betano cuenta puntos (amarilla 1, roja 2); la serie de la ficha son SOLO amarillas, así que queda POR DEBAJO si hubo rojas (relevante en líneas ajustadas: Más 3,5; Menos 3,5).
- Liverpool tiene n = 9 (un partido sin dato de tarjetas), Bournemouth n = 10. La ficha no trae el total por partido alineado con el rival; «ambos con N» y «más que» se calculan aquí con las series [a favor, en contra] de cada equipo: la dependencia entre equipos no está modelada.
- Árbitro: solo hay conteos de ValueStats (sin faltas por partido salvo lo del texto); no se inventa más. Carabao Cup: 1 solo partido suyo registrado en 2026/27.
- Criterios de tipsters sin resultados verificados.

## Lectura de tarjetas (punto a punto de `estrategias/tarjetas_faltas.md`)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro | Tierney: 99 partidos, 3,87 amarillas y 0,06 rojas pp; últimos 20 (11-feb a 6-dic-26): 3,75 amarillas + 0,15 rojas = 4,05 pts Betano; superó 3,5 tarjetas en 60 %, 4,5 en 40 %, 5,5 en 25 %; 25 % de sus partidos acabó en 0-2 tarjetas (75 % con ≥3); visitantes 2,25 amarillas vs locales 1,50 (muestra de 20); 1 penal en 20. Premier 2026/27: 4,13; Carabao: 1 partido (4,00). Modelo lo encoge a x0,98 (liga 4,12). | A favor de Más 2,5 (≈75 % ≥3 tarjetas); neutro en Más 3,5 (60 %); en contra de Menos 2,5; sesgo hacia el visitante a favor de Bournemouth con más tarjetas. n 20, confianza media |
| 2 | Qué se juegan | Cuartos de EFL Cup a partido único, importancia alta, no derbi, sin tabla; `necesita_ganar` de ambos es lectura propia, no dato de fuente (notas) | A favor leve (modelo ×1,10 por importancia; eliminatoria con prórroga cuenta aparte, Betano = 90') |
| 3 | Estilo | Faltas esperadas 24,8 (Liverpool 13,1 / Bournemouth 11,65) vs línea 26,5: Menos faltas con colchón +1,8 (L 8/10, V 4/10). Liverpool de 2ª fila (Nyoni, McConnell, Ngumoha; Barcola y Mac Allister) es local y favorito (comete menos faltas, tipster); Bournemouth con base (Adams, Christie, Tavernier, Evanilson) | En contra de volumen de faltas/tarjetas altas; juveniles pueden cometer faltas tácticas por desorden: sin dato |
| 4 | Marcador | Modelo: local 50 %, empate 26 %, visitante 25 %; goles esperados 2,9; partido decisivo. Partido cerrado/tardío = más tarjetas; goleada = menos | Neutro; si Liverpool abre ventaja temprana, baja |
| 5 | Faltas esperadas | 24,8 (ficha.faltas): entre 21 y 26, zona neutra | Sin dato claro (ni sube ni baja) |
| 6 | Directos | n 6: totales 3,2,3,5,5,3 (Más 2,5: 5 de 6; Más 3,5: 2 de 6; Más 4,5: 2 de 6; ambos ≥1: 6 de 6; ambos ≥2: 1 de 6). Liverpool más tarjetas en 3, empate 1, Bournemouth más en 2 | A favor de Más 2,5 y «ambos 1+»; en contra de Más 3,5 y «ambos 2+» |
| 7 | Regularidad (≥7 de 10) | Total Más 2,5: Liv 7/9, Bou 9/10 ✓; Más 3,5: 4/9 y 6/10 ✗; Menos 3,5: 5/9, 4/10 ✗; Más 4,5: 4/9, 4/10 ✗; Menos 4,5: 5/9, 6/10 ✗; Liverpool Más 0,5: 9/9 y 9/10 ✓; Bournemouth Más 1,5: 6/9 y 5/10 ✗ | Solo cumplen las líneas ≤ 2,5 (cuota 1,40 o menos) |
| 8 | Nivel europeo | No aplica (copa inglesa) | Sin dato |

Contexto de la serie: últimos 3 totales de Liverpool 6, 2, 8 (promedio 5,3; el contexto del repo dice 7,0 en 3 con otro cómputo: se usa la serie de la ficha); Bournemouth 5, 8, 4. Liverpool rota: sus promedios se hicieron con otro once.

## Tabla por línea (cuota Betano 14:09; esperado total 4,85 = Liverpool 2,53 + Bournemouth 2,32; modelo 3,88)
| Línea | Lado | Cuota | Esperado | Colchón | L / V / D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|
| Total 2,5 | Más | 1,40 | 4,85 | +2,4 | 7/9 · 9/10 · 5/6 | sí | 70,4 % | -1,5 % |
| Total 3,5 | Más | 1,88 | 4,85 | +1,4 | 4/9 · 6/10 · 2/6 | no | 51,9 % | -2,4 % |
| Total 3,5 | Menos | 1,85 | 4,85 | -1,4 | 5/9 · 4/10 · 4/6 | no | 48,1 % | -11 % aprox |
| Total 4,5 | Menos | 1,42 | 4,85 | -0,3 | 5/9 · 6/10 · 4/6 | no | 65,3 % | -7 % aprox |
| Total 4,5 | Más | 2,72 | 4,85 | +0,3 | 4/9 · 4/10 · 2/6 | no | 34,7 % | -6 % aprox |
| Liverpool | Más 0,5 | 1,21 | 2,53 | +2,0 | 9/9 · 9/10 · 6/6 | sí | 82,1 % | -0,7 % aprox |
| Liverpool | Más 1,5 | 1,95 | 2,53 | +1,0 | 5/9 · 9/10 · 3/6 | no | 50,3 % | -2 % aprox |
| Liverpool | Menos 2,5 | 1,24 | 2,53 | -0,0 | 5/9 · 7/10 · 5/6 | no | 76,2 % | -5 % aprox |
| Bournemouth | Más 0,5 | 1,11 | 2,32 | +1,8 | (no listada en resumen) | n/d | n/d | n/d |
| Bournemouth | Más 1,5 | 1,53 | 2,32 | +0,8 | 6/9 · 5/10 · 3/6 | no | 63,7 % | -2,5 % |
| Bournemouth | Menos 2,5 | 1,47 | 2,32 | +0,2 | 6/9 · 7/10 · 5/6 | no | 64,3 % | -5 % aprox |
| Ambos reciben 1+ | Sí | 1,34 | — | — | 9/9 · 9/10 · 6/6 | sí | 74,8 % | +0,2 % |
| Ambos reciben 2+ | Sí | 2,62 | — | — | 4/9 · 5/10 · 1/6 | no | 36,8 % | -3,6 % |
| Ambos reciben 2+ | No | 1,45 | — | — | 5/9 · 5/10 · 5/6 | no | 63,2 % | -8 % aprox |
| Más tarjetas | Bournemouth | 1,90 | — | — | ver abajo | no | 48,0 % | -8,9 % |
| Más tarjetas | Liverpool | 3,25 | — | — | ver abajo | no | 26,7 % | -13 % |
| Más tarjetas | Empate | 3,70 | — | — | — | — | 25,3 % | -6 % |
| 1T total Más 0,5 | Más | 1,39 | sin dato | sin dato | sin estadística por tiempo | n/d | 70,9 % (solo modelo) | -1,4 % |

(Los EV marcados «aprox» son p·cuota-1 con la p del modelo del informe; informativo, no decide.) Hándicap: Bournemouth +0,5 @1,31, Liverpool +0,5 @1,83, Bournemouth -0,5 @1,90, Liverpool +1,5 @1,30. «Tarjeta en ambos tiempos Sí» @1,57 y 1T por equipo (Liverpool Más 0,5 @2,07; Bournemouth Más 0,5 @1,75): sin estadística por tiempo.

## Ambos con N tarjetas y «más tarjetas que» (calculado con las series por equipo; sin modelar dependencia)
- Ambos ≥1 (Sí @1,34): Liverpool 9 de 9, Bournemouth 9 de 10 (partidos con ≥1 tarjeta cada uno), directos 6 de 6. Esperados 2,53 y 2,32. Cumple. Modelo 74,8 %.
- Ambos ≥2 (Sí @2,62): Liverpool 4 de 9, Bournemouth 5 de 10, directos 1 de 6. No cumple; no recomendable.
- Ambos ≥3: 3 de 9 y 1 de 10 (referencia).
- Equipo con más tarjetas: Liverpool propias > rival en 3 de 9 (empate 3); Bournemouth propias > rival en 4 de 10 (empate 1); directos Liv > Bou 3, empate 1, Bou > Liv 2 (n 6). Esperados por datos: Liverpool 2,53 vs Bournemouth 2,32 (casi parejos y Liverpool algo MÁS), mientras Betano paga Bournemouth 1,90 / Liverpool 3,25: el precio se apoya en el sesgo del árbitro hacia el visitante (2,25 vs 1,50) y en el favoritismo local, que los datos del equipo no confirman. No cumple en ninguno. Con once rotado, las tarjetas de Liverpool dependen de un once distinto al de su serie.

## Contexto y once oficial (14:10)
- Liverpool de 2ª fila con juveniles (Nyoni, McConnell, Ngumoha), Gomez, Araújo, Frimpong; Van Dijk fuera. Bournemouth con base (Adams, Christie, Tavernier, Evanilson, Smith, Soler; sin Tóth ni Juanlu).
- Efecto en tarjetas: neutro a ligeramente alto (jóvenes que pierden balones; Adams y Smith son los de más tarjetas del Bournemouth según precios `Recibir una tarjeta`: Scott 2,77 y Adams 2,87 lideran, Scott está en banca). Cambios masivos en el 60' no cambian el conteo de tarjetas por sí mismos. Las tarjetas de jugador las ve el agente `jugadores`.
- Prórroga/penales no cuentan (90').
- Modelo: tarjetas 3,88 totales (local 1,70, visitante 2,18; 1T 1,32, 2T 2,56), por debajo de los 4,85 de la ficha: la diferencia viene de que el modelo suaviza (liga 4,1, árbitro ×0,98, importancia ×1,10). Intervalo: los 3,9 del modelo caen entre 3,5 y 4,5, justo donde está la línea Más/Menos 3,5.

## Las 2 patas más sólidas de tarjetas y cuáles rompen
Para un BB Boost cada pata debe ser ≥1,50; las patas que mejor cumplen quedan POR DEBAJO de 1,50:
1. **Total Más 2,5 @1,40**: cumple (7/9, 9/10), directos 5/6, colchón +2,4, árbitro ≈75 % de sus partidos con ≥3 tarjetas, modelo 70,4 %. Es la más sólida pero no sirve como pata de BB Boost (1,40 < 1,50) salvo que el cupón la cobre ≥1,50 (relectura mc-leg).
2. **Ambos reciben 1+ tarjeta Sí @1,34**: 9/9, 9/10, directos 6/6, modelo 74,8 %; tampoco llega a 1,50.
Si la pata de tarjetas debe cumplir ≥1,50 en el cupón: ninguna cumple el 7 de 10; las más defendibles son **Más 3,5 @1,88** (esperado 4,85 colchón +1,4; árbitro 60 % superó 3,5; modelo 52 %; regularidad 4/9 y 6/10, directos 2/6: NO cumple, coin flip con serie por debajo por solo amarillas) y **Bournemouth Más 1,5 @1,53** (modelo 64 %, árbitro da 2,25 amarillas al visitante; regularidad 5/10 y 6/9, no cumple). 
Rompen: Más 3,5 si Liverpool abre el marcador temprano o el partido sale fluido (≤3 tarjetas en 40 % de los partidos del árbitro; 5 de 9 y 4 de 10 en las series); Bournemouth Más 1,5 si el visitante lleva la iniciativa y presiona menos (sus últimos 3 bajan: 2,3 contra 4,7); cualquier Menos 3,5 contradice esperado y árbitro. «Más tarjetas Bournemouth/Liverpool» y «ambos 2+»: no cumplen, no tienen respaldo en datos.

## Predicción comprobable para el `guion`
- «Total de tarjetas (amarillas + 2 por roja, 90') ≥ 3», es decir Más 2,5 @1,40 (cuota ≥1,35 ✓): respaldada por ficha 7/9 y 9/10, directos 5/6 y árbitro. Se rompe si hay ≤2 tarjetas (en las series 2 de 9 y 1 de 10).
- Secundaria: ambos equipos reciben ≥1 tarjeta (@1,34, por debajo de 1,35; se queda como lectura, no como predicción oficial).
- No hacer predicción sobre «equipo con más tarjetas».
