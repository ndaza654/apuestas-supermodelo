# Córners · Arsenal FC – Real Madrid (Champions, 15:00 Bogotá) · reevaluación con ONCE OFICIAL

Agente `corners` · escrito con: once oficial Sofascore (leído 13:53), catálogo BB de Betano (`bb/catalogo_ars_1352.json`, leído 13:52 Bogotá), ficha del 9-dic (`fichas/ficha_arsenal-fc-real-madrid.json`, X de 10 de Sofascore, 10 partidos por equipo, cualquier sede) y `notas/arsenal-fc-real-madrid.json`. Ficha de estrategia leída: `estrategias/corners.md`. No se excluye ninguna línea de Betano.

## Enfoque de mercados
Córners en un Arsenal (local, necesita ganar) – Real Madrid (le sirve el empate), con el Madrid sin Vinícius ni Rüdiger de inicio. Pesan: córners del Madrid (equipo), total y duelo de córners; el 1T/2T pesa menos porque no es estadística de la ficha (ver límites).

## Aviso previo: qué cambió y qué no
- **Cuotas:** las de las tablas son las del catálogo de 13:52. La ficha y `registro/lineas.csv` traen las de las 02:18 (ya se movieron: p. ej. total Más 9,5 de 1,75 a 1,87; Arsenal Más 4,5 de 1,53 a 1,60; total Menos 10,5 de 1,60 a 1,52). El **X de 10 no depende de la cuota**, sigue igual. La **p del modelo** (columna «p modelo») es la de las 02:18, **antes del once oficial**: no se recalculó. EV = p·cuota − 1 con esa p y la cuota nueva; informa, no decide.
- **Cuota de cupón (`mc-leg`) no leída** para córners: la cuota de cada pata en el cupón puede diferir del catálogo; la pata Madrid Más 3,5 está justo en 1,50.
- **1T/2T:** la ficha no los trae («sin estadística por tiempo»). Pero el JSON crudo de Sofascore (`sofascore/arsenal-fc-real-madrid.json`) sí guarda `stats_1t` con córners por tiempo de los 10 partidos de cada equipo (10 de 10 completos). Calculé yo el X de 10 de 1T y 2T (2T = total − 1T). Se marca «derivado»: **no pasó por el pipeline ni por una segunda fuente**, y hay dos valores de 1T que parecen raros (Arsenal–Everton 10 de 12 córners en el 1T; Real Sociedad–Madrid 10 de 12), sin contrastar.
- **Efecto del once:** columna «Efecto del once» y razones de abajo = **lectura mía de contexto, no dato medido** (no hay en el repo córners con/sin Vinícius). Razón por la que Vinícius va a la banca: no leída; puede entrar en el 2T.

## Lectura de córners (los 11 puntos de la ficha)
| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tendrá la pelota | Posesión media (ficha, 10 partidos): Arsenal 59,9 %, Madrid 58,9 % (ambos inflados por rivales flojos). Betano «equipo con más córners»: Arsenal 1,70 · empate 6,40 · Madrid 2,57 (≈ 52 % / 14 % / 34 % sin margen). 1X2 Betano 13:52: 2,27 / 3,70 / 2,95; modelo 45/25/30. Directos 2025: Madrid 66 % y 47 % de posesión (córners Arsenal 4 y 5, Madrid 10 y 3). Once: sin Vinícius ni Rüdiger el Madrid pierde pegada de banda y juego aéreo atrás; Arsenal mantiene su once ofensivo | + Arsenal (leve), − Madrid (leve) |
| 2 | Estilo, centros | Centros (intentos): Arsenal 16,6 (concede 15,6); Madrid 18,6 (concede solo 9,8). Toques en el área rival: 39,0 vs 42,8. Ninguno pasa los 20 centros del filtro del video (tipster sin verificar). Directos 2025-04-16: Madrid 43 centros por 8 (10 córners a 4) | − para Más alto en total; − para Arsenal Más (Madrid concede pocos centros) |
| 3 | Qué concede el rival | Madrid concede 3,0 córners (4,0 como visitante, 1,5 de local; solo 1 / 0 / 1 en sus 3 de Champions, n 3). Arsenal concede 4,0 (3,75 de local). Ajuste por rival (`ficha_ajustada.py`): no corrido, sin dato | − Arsenal Más; − Madrid Más (Arsenal concede poco en casa) |
| 4 | Marcador esperado, gol temprano | Goles esperados 3,0 (ficha), ritmo del guion «abierto». Arsenal necesita ganar y viene de 5 empates seguidos; un gol temprano del Arsenal obliga al Madrid a empujar (entra Vinícius, Endrick, Brahim: más córners del Madrid en 2T); un gol del Madrid (Mbappé) obliga al Arsenal a empujar | sin efecto neto |
| 5 | Partido muy desigual | No lo es (45/25/30). Se suma por equipo: ficha 4,15 + 5,60 = **9,75** (línea de Betano 9,5 → colchón +0,25). Con desglose de sede (Arsenal 4 de local: 8,25 a favor / 3,75 en contra; Madrid 6 de visita: 6,67 / 4,00): 6,1 + 5,2 ≈ 11,3 (muestras 4 y 6, solo orientativo) | ficha: neutral; sede: + total/Arsenal |
| 6 | Alineación | Arsenal 4-2-3-1: Timber, Konsa, Gabriel, Hincapié; Lewis-Skelly y Rice; Madueke, Ødegaard, Tzolis; Gyökeres (Konsa por Saliba; sin Saka según previa). Madrid 4-2-3-1: Valverde de lateral derecho, Konaté, Huijsen, Cucurella; Tchouaméni, Camavinga; Güler, Bellingham, Diomande; Mbappé. Vinícius y Rüdiger en la banca. Cobradores de balón parado: sin dato | − Madrid (menos desborde por la izquierda, sin el jugador de 1 contra 1 y con Valverde de lateral); Arsenal sin cambio relevante en córners |
| 7 | Qué se juega | Arsenal 7.º (11 pts) necesita ganar en casa; Madrid 2.º (15 pts) le sirve el empate. Banderas por regla de la tabla (no leídas de prensa). Sin rotación anunciada | + Arsenal, − Madrid |
| 8 | Clima y cancha | Sin dato (no se recolecta) | sin dato |
| 9 | Liga y nivel | Los 7,2 córners del Madrid vienen de LaLiga (12, 13 y 8 contra rivales flojos); en Champions (n 3) sacó 4, 7 y 7 y concedió 1, 0 y 1. Totales del Madrid en Champions: 5, 7 y 8 (ninguno > 8,5). Arsenal en Champions (n 2): 8–5 y 2–4. Madrid sale inflado | − Madrid Más alto y − total Más alto |
| 10 | Regularidad y directos | Ver tablas: de las líneas ≥ 1,50 **ninguna cumple 7 de 10 en ambos equipos con el dato de la ficha**; la única que cumple es 1T Arsenal Menos 2,5 (derivado). Directos (n 2, Champions 2025): córners totales 14 y 8 | ver tablas |
| 11 | Línea y cuota | Línea total de Betano 9,5 (Más 1,87 / Menos 1,88): el mercado pone ≈ 9,5, la ficha 9,75. Arsenal 4,5 (1,60 / 2,27), Madrid 3,5/4,5 (1,50 / 1,70 en 4,5 Menos). El mercado ve al Arsenal con más córners que el Madrid; la ficha lo ve al revés (Madrid 5,6 vs Arsenal 4,15) | informar |

## Tablas: todas las líneas de córners de Betano con cuota ≥ 1,50 (13:52)
Lectura: L = columna de Arsenal (local), V = columna del Madrid (visitante) según el ámbito (en las líneas de equipo, L/V = lo que hace el equipo y lo que concede el rival, igual que la ficha). Total/1T/2T: L = córners totales en los partidos del Arsenal, V = en los del Madrid. D = los 2 directos de la ficha. Colchón = esperado − línea (Más) o línea − esperado (Menos); esperado total 9,75 · Arsenal 4,15 · Madrid 5,60 · 1T total 4,45 · 2T total 5,30 · Arsenal 1T 1,55 · Madrid 1T 2,90 (los tres de tiempos, derivados). Líneas con cuota < 1,50 omitidas de la tabla (están en la ficha); no se excluyó ninguna por colchón.

**Total** (mercado Betano «Tiros de esquina Menos/Más», t=34)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 3.5 | 13 | sin modelo | — | 9.75 | -6.25 | 0 de 10 | 0 de 10 | 0 de 2 | no | sin efecto neto |
| Menos 4.5 | 10.5 | sin modelo | — | 9.75 | -5.25 | 0 de 10 | 0 de 10 | 0 de 2 | no | sin efecto neto |
| Menos 5.5 | 7.6 | 0.0803 | -39.0% | 9.75 | -4.25 | 0 de 10 | 1 de 10 | 0 de 2 | no | sin efecto neto |
| Menos 6.5 | 5.1 | 0.1452 | -25.9% | 9.75 | -3.25 | 3 de 10 | 1 de 10 | 0 de 2 | no | sin efecto neto |
| Menos 7.5 | 3.45 | 0.2363 | -18.5% | 9.75 | -2.25 | 4 de 10 | 3 de 10 | 0 de 2 | no | sin efecto neto |
| Más de 8.5 | 1.52 | 0.6467 | -1.7% | 9.75 | +1.25 | 6 de 10 | 6 de 10 | 1 de 2 | no | sin efecto neto |
| Menos 8.5 | 2.45 | 0.3533 | -13.4% | 9.75 | -1.25 | 4 de 10 | 4 de 10 | 1 de 2 | no | sin efecto neto |
| Más de 9.5 | 1.87 | 0.5223 | -2.3% | 9.75 | +0.25 | 4 de 10 | 6 de 10 | 1 de 2 | no | sin efecto neto |
| Menos 9.5 | 1.88 | 0.4777 | -10.2% | 9.75 | -0.25 | 6 de 10 | 4 de 10 | 1 de 2 | no | sin efecto neto |
| Más de 10.5 | 2.42 | 0.4057 | -1.8% | 9.75 | -0.75 | 4 de 10 | 5 de 10 | 1 de 2 | no | en contra (leve) |
| Menos 10.5 | 1.52 | 0.5943 | -9.7% | 9.75 | +0.75 | 6 de 10 | 5 de 10 | 1 de 2 | no | a favor (leve) |
| Más de 11.5 | 3.3 | 0.2931 | -3.3% | 9.75 | -1.75 | 2 de 10 | 4 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 12.5 | 4.6 | 0.2026 | -6.8% | 9.75 | -2.75 | 2 de 10 | 2 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 13.5 | 6.2 | 0.1331 | -17.5% | 9.75 | -3.75 | 1 de 10 | 2 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 14.5 | 8 | 0.0867 | -30.6% | 9.75 | -4.75 | 1 de 10 | 1 de 10 | 0 de 2 | no | en contra (leve) |
| Más de 15.5 | 10.25 | 0.0485 | -50.3% | 9.75 | -5.75 | 0 de 10 | 1 de 10 | 0 de 2 | no | en contra (leve) |
| Más de 16.5 | 12 | sin modelo | — | 9.75 | -6.75 | 0 de 10 | 0 de 10 | 0 de 2 | no | en contra (leve) |
| Más de 17.5 | 14 | sin modelo | — | 9.75 | -7.75 | 0 de 10 | 0 de 10 | 0 de 2 | no | en contra (leve) |

**Arsenal** (mercado Betano «Arsenal FC Tiros de esquina Menos/Más», t=39)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 1.5 | 10.75 | sin modelo | — | 4.15 | -2.65 | 0 de 10 | 4 de 10 | 0 de 2 | no | en contra (leve) |
| Menos 2.5 | 6.2 | 0.1228 | -23.9% | 4.15 | -1.65 | 1 de 10 | 5 de 10 | 0 de 2 | no | en contra (leve) |
| Menos 3.5 | 3.6 | 0.2454 | -11.7% | 4.15 | -0.65 | 4 de 10 | 6 de 10 | 0 de 2 | no | en contra (leve) |
| Más de 4.5 | 1.6 | 0.5966 | -4.5% | 4.15 | -0.35 | 5 de 10 | 2 de 10 | 1 de 2 | no | a favor (leve) |
| Menos 4.5 | 2.27 | 0.4034 | -8.4% | 4.15 | +0.35 | 5 de 10 | 8 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 5.5 | 2.15 | 0.4349 | -6.5% | 4.15 | -1.35 | 4 de 10 | 2 de 10 | 0 de 2 | no | a favor (leve) |
| Menos 5.5 | 1.65 | 0.5651 | -6.8% | 4.15 | +1.35 | 6 de 10 | 8 de 10 | 2 de 2 | no | en contra (leve) |
| Más de 6.5 | 3.15 | 0.2961 | -6.7% | 4.15 | -2.35 | 3 de 10 | 1 de 10 | 0 de 2 | no | a favor (leve) |
| Más de 7.5 | 4.65 | 0.1905 | -11.4% | 4.15 | -3.35 | 2 de 10 | 1 de 10 | 0 de 2 | no | a favor (leve) |
| Más de 8.5 | 6.9 | 0.1113 | -23.2% | 4.15 | -4.35 | 1 de 10 | 0 de 10 | 0 de 2 | no | a favor (leve) |
| Más de 9.5 | 9.75 | 0.0649 | -36.7% | 4.15 | -5.35 | 1 de 10 | 0 de 10 | 0 de 2 | no | a favor (leve) |

**Real Madrid** (mercado Betano «Real Madrid Tiros de esquina Menos/Más», t=40)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 1.5 | 7.9 | 0.0756 | -40.3% | 5.6 | -4.10 | 0 de 10 | 0 de 10 | 0 de 2 | no | a favor (leve) |
| Menos 2.5 | 4.25 | 0.1943 | -17.4% | 5.6 | -3.10 | 1 de 10 | 0 de 10 | 0 de 2 | no | a favor (leve) |
| Más de 3.5 | 1.5 | 0.6384 | -4.2% | 5.6 | +2.10 | 5 de 10 | 10 de 10 | 1 de 2 | no | en contra (leve) |
| Menos 3.5 | 2.5 | 0.3616 | -9.6% | 5.6 | -2.10 | 5 de 10 | 0 de 10 | 1 de 2 | no | a favor (leve) |
| Más de 4.5 | 2.07 | 0.4629 | -4.2% | 5.6 | +1.10 | 3 de 10 | 8 de 10 | 1 de 2 | no | en contra (leve) |
| Menos 4.5 | 1.7 | 0.5371 | -8.7% | 5.6 | -1.10 | 7 de 10 | 2 de 10 | 1 de 2 | no | a favor (leve) |
| Más de 5.5 | 3.05 | 0.3101 | -5.4% | 5.6 | +0.10 | 2 de 10 | 7 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 6.5 | 4.8 | 0.189 | -9.3% | 5.6 | -0.90 | 1 de 10 | 5 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 7.5 | 7.3 | 0.1067 | -22.1% | 5.6 | -1.90 | 0 de 10 | 3 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 8.5 | 10.25 | 0.0564 | -42.2% | 5.6 | -2.90 | 0 de 10 | 2 de 10 | 1 de 2 | no | en contra (leve) |
| Más de 9.5 | 12.5 | sin modelo | — | 5.6 | -3.90 | 0 de 10 | 2 de 10 | 1 de 2 | no | en contra (leve) |

**Total 1T** (mercado Betano «Tiros de esquina en Primer Tiempo», t=37)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 1.5 | 9 | 0.0634 | -42.9% | 4.45 | -2.95 | 1 de 10 | 1 de 10 | 0 de 2 | no (derivado) | sin efecto neto |
| Menos 2.5 | 4.85 | 0.1695 | -17.8% | 4.45 | -1.95 | 4 de 10 | 1 de 10 | 0 de 2 | no (derivado) | sin efecto neto |
| Menos 3.5 | 2.8 | 0.3374 | -5.5% | 4.45 | -0.95 | 6 de 10 | 3 de 10 | 0 de 2 | no (derivado) | sin efecto neto |
| Más de 4.5 | 1.9 | 0.4731 | -10.1% | 4.45 | -0.05 | 3 de 10 | 4 de 10 | 1 de 2 | no (derivado) | sin efecto neto |
| Menos 4.5 | 1.85 | 0.5269 | -2.5% | 4.45 | +0.05 | 7 de 10 | 6 de 10 | 1 de 2 | no (derivado) | sin efecto neto |
| Más de 5.5 | 2.82 | 0.3028 | -14.6% | 4.45 | -1.05 | 3 de 10 | 2 de 10 | 1 de 2 | no (derivado) | sin efecto neto |
| Más de 6.5 | 4.5 | 0.1726 | -22.3% | 4.45 | -2.05 | 3 de 10 | 1 de 10 | 1 de 2 | no (derivado) | sin efecto neto |
| Más de 7.5 | 6.9 | 0.088 | -39.3% | 4.45 | -3.05 | 1 de 10 | 1 de 10 | 0 de 2 | no (derivado) | sin efecto neto |
| Más de 8.5 | 9.75 | 0.044 | -57.1% | 4.45 | -4.05 | 1 de 10 | 1 de 10 | 0 de 2 | no (derivado) | sin efecto neto |
| Más de 9.5 | 12 | sin modelo | — | 4.45 | -5.05 | 1 de 10 | 1 de 10 | 0 de 2 | no (derivado) | sin efecto neto |

**Total 2T** (mercado Betano «Tiros de esquina en Segundo Tiempo Más/Menos», t=38)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 1.5 | 10.25 | sin modelo | — | 5.3 | -3.80 | 0 de 10 | 0 de 10 | 0 de 2 | no (derivado) | en contra (leve) |
| Menos 2.5 | 5.9 | 0.1036 | -38.9% | 5.3 | -2.80 | 1 de 10 | 0 de 10 | 0 de 2 | no (derivado) | en contra (leve) |
| Menos 3.5 | 3.35 | 0.2254 | -24.5% | 5.3 | -1.80 | 2 de 10 | 1 de 10 | 0 de 2 | no (derivado) | en contra (leve) |
| Más de 4.5 | 1.65 | 0.6222 | +2.7% | 5.3 | +0.80 | 5 de 10 | 6 de 10 | 1 de 2 | no (derivado) | a favor (leve) |
| Menos 4.5 | 2.15 | 0.3778 | -18.8% | 5.3 | -0.80 | 5 de 10 | 4 de 10 | 1 de 2 | no (derivado) | en contra (leve) |
| Más de 5.5 | 2.3 | 0.4398 | +1.2% | 5.3 | -0.20 | 4 de 10 | 4 de 10 | 1 de 2 | no (derivado) | a favor (leve) |
| Menos 5.5 | 1.57 | 0.5602 | -12.0% | 5.3 | +0.20 | 6 de 10 | 6 de 10 | 1 de 2 | no (derivado) | en contra (leve) |
| Más de 6.5 | 3.45 | 0.2984 | +2.9% | 5.3 | -1.20 | 2 de 10 | 3 de 10 | 1 de 2 | no (derivado) | a favor (leve) |
| Más de 7.5 | 5.4 | 0.1728 | -6.7% | 5.3 | -2.20 | 1 de 10 | 3 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 8.5 | 8 | 0.0979 | -21.7% | 5.3 | -3.20 | 0 de 10 | 2 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 9.5 | 11 | sin modelo | — | 5.3 | -4.20 | 0 de 10 | 0 de 10 | 0 de 2 | no (derivado) | a favor (leve) |

**Arsenal 1T** (mercado Betano «Primer Tiempo Arsenal FC Tiros de esquina Menos/Más», t=41)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 0.5 | 7.5 | sin modelo | — | 1.55 | -1.05 | 0 de 10 | 3 de 10 | 0 de 2 | no (derivado) | sin efecto / en contra (leve) |
| Menos 1.5 | 3.05 | sin modelo | — | 1.55 | -0.05 | 6 de 10 | 9 de 10 | 0 de 2 | no (derivado) | sin efecto / en contra (leve) |
| Más de 2.5 | 2.05 | sin modelo | — | 1.55 | -0.95 | 2 de 10 | 0 de 10 | 1 de 2 | no (derivado) | a favor (leve) |
| Menos 2.5 | 1.72 | sin modelo | — | 1.55 | +0.95 | 8 de 10 | 10 de 10 | 1 de 2 | sí (derivado) | sin efecto / en contra (leve) |
| Más de 3.5 | 3.5 | sin modelo | — | 1.55 | -1.95 | 1 de 10 | 0 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 4.5 | 6.2 | sin modelo | — | 1.55 | -2.95 | 1 de 10 | 0 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 5.5 | 9.75 | sin modelo | — | 1.55 | -3.95 | 1 de 10 | 0 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 6.5 | 12.5 | sin modelo | — | 1.55 | -4.95 | 1 de 10 | 0 de 10 | 0 de 2 | no (derivado) | a favor (leve) |

**Real Madrid 1T** (mercado Betano «Primer Tiempo Real Madrid Tiros de esquina Menos/Más», t=42)

| Selección | Cuota 13:52 | p modelo (02:18, pre-once) | EV | Esperado | Colchón | L | V | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|---|---|---|---|
| Menos 0.5 | 5.8 | sin modelo | — | 2.9 | -2.40 | 3 de 10 | 1 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 1.5 | 1.53 | sin modelo | — | 2.9 | +1.40 | 6 de 10 | 8 de 10 | 2 de 2 | no (derivado) | en contra (leve) |
| Menos 1.5 | 2.4 | sin modelo | — | 2.9 | -1.40 | 4 de 10 | 2 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| Más de 2.5 | 2.55 | sin modelo | — | 2.9 | +0.40 | 4 de 10 | 8 de 10 | 1 de 2 | no (derivado) | en contra (leve) |
| Más de 3.5 | 4.75 | sin modelo | — | 2.9 | -0.60 | 2 de 10 | 4 de 10 | 1 de 2 | no (derivado) | en contra (leve) |
| Más de 4.5 | 8.5 | sin modelo | — | 2.9 | -1.60 | 1 de 10 | 3 de 10 | 0 de 2 | no (derivado) | en contra (leve) |
| Más de 5.5 | 12 | sin modelo | — | 2.9 | -2.60 | 1 de 10 | 1 de 10 | 0 de 2 | no (derivado) | en contra (leve) |

**Hándicap y «equipo con más córners»** (t=43, 44, 45)

| Selección | Cuota 13:52 | L (partidos de Arsenal) | V (partidos del Madrid) | D (n 2) | Cumple 7/10 | Efecto del once |
|---|---|---|---|---|---|---|
| Hándicap Arsenal -0.5 (gana el duelo de córners, sin empate) | 1.7 | 5 de 10 | 1 de 10 | 1 de 2 | no | a favor (leve) |
| Hándicap Real Madrid +0.5 (gana o empata) | 1.98 | 5 de 10 | 9 de 10 | 1 de 2 | no | en contra (leve) |
| Equipo con más córners: Arsenal | 1.7 | 5 de 10 | 1 de 10 | 1 de 2 | no | a favor (leve) |
| Equipo con más córners: Empate | 6.4 | 2 de 10 | 1 de 10 | 0 de 2 | no | sin efecto |
| Equipo con más córners: Real Madrid | 2.57 | 3 de 10 | 8 de 10 | 1 de 2 | no | en contra (leve) |
| 1T equipo con más córners: Arsenal | 1.83 | 4 de 10 | 1 de 10 | 0 de 2 | no (derivado) | a favor (leve) |
| 1T equipo con más córners: Empate | 3.95 | 1 de 10 | 1 de 10 | 1 de 2 | no (derivado) | sin efecto |
| 1T equipo con más córners: Real Madrid | 2.47 | 5 de 10 | 8 de 10 | 1 de 2 | no (derivado) | en contra (leve) |

## Las 3 mejores patas de córners (para BB; ninguna llega a 7 de 10 con el dato de la ficha)
1. **1T Arsenal Menos 2,5 @1,72** — L 8 de 10 · V 10 de 10 (derivado de Sofascore `stats_1t`), D 1 de 2, esperado 1,55, colchón +0,95. Es la única línea de córners ≥ 1,50 que cumple. Contra: de local el Arsenal hizo 1, 3, 1 y 10 córners en el 1T (2 de 4 pasan de 2), dos 1T de 10 córners sin contrastar, sin p del modelo (el modelo no calcula 1T por equipo). Once: sin efecto / leve en contra (con el Madrid sin Vinícius el Arsenal puede tener más territorio desde el inicio).
2. **Total Más 8,5 @1,52** — L 6 de 10 · V 6 de 10 (no cumple), D 1 de 2, colchón +1,25, p modelo 64,7 % (pre-once), EV −1,7 %. A favor: Arsenal de local tuvo 9, 13, 11 y 15 córners totales (4 de 4 por encima), Madrid de visita 12, 16, 7, 7, 10, 12 (4 de 6). En contra: en Champions el Madrid jugó 5, 7 y 8 totales (0 de 3), el Madrid sale inflado por LaLiga, y ningún equipo pasa los 20 centros. Once: sin efecto neto (el Madrid pierde algo de ataque por banda, el Arsenal necesita ganar).
3. **Real Madrid Más 3,5 @1,50** — L 5 de 10 (córners que concede el Arsenal) · V 10 de 10 (propios del Madrid), D 1 de 2, colchón +2,10, p modelo 63,8 %, EV −4,2 %. A favor: el Madrid hizo ≥ 4 en sus 10 partidos, 6 de 6 de visita y 4, 7 y 7 en Champions. En contra: el Arsenal concede 3,75 de local (≥ 4 solo en 2 de 4; en Champions concedió 5 y 4); la cuota está justo en el mínimo 1,50 del BB (el cupón puede dar 1,49). Once: en contra (leve): sin Vinícius ni Rüdiger y con Valverde de lateral baja el desborde y el juego aéreo del Madrid; el colchón de 2,1 lo aguanta, pero la pata no es de «cumple».
Reserva: **2T Más 4,5 @1,65** (L 5 · V 6, derivado, p modelo 62,2 %, único EV positivo: +2,7 % con la p de las 02:18; once a favor leve: Vinícius y otros atacantes entran en el 2T y el Arsenal necesita ganar).
Lo que **no** recomienda esta lectura: Arsenal Menos 5,5 @1,65 (6 · 8; en casa el Arsenal saca 8,25; once en contra leve), Arsenal Más 4,5 @1,60 (5 · 2; el contexto empuja a favor pero el dato no), Madrid Menos 4,5 @1,70 (7 · 2).

**X de 10 conjunto** de las tres patas 1–3 juntas (1T Arsenal ≤ 2, total ≥ 9, Madrid ≥ 4 córners): Arsenal 3 de 10 · Madrid 6 de 10. Pareja 1+2: 4 de 10 · 6 de 10. Pareja 2+3: 4 de 10 · 6 de 10 (las patas 2 y 3 se parecen: juntarlas casi no suma). Cálculo propio con la serie de Sofascore, no con `bb_conjunto.py` (usarlo antes de enviar; en 1T/2T no lo permite).

## Predicción comprobable para el `guion`
`{"tipo":"mas_corners","equipo":"local"}` (Arsenal saca más córners que el Madrid; el mercado lo pone ≈ 52 % y el Arsenal de local ha promediado 8,25; confianza baja: la ficha dice lo contrario) y `{"tipo":"corners_mas","linea":8.5}` (total ≥ 9; cuota 1,52). Extra sobre el 1T: Arsenal ≤ 2 córners en el 1T.

## Límites
- Ninguna línea de córners ≥ 1,50 cumple el 7 de 10 en ambos con el dato de la ficha (las que cumplen pagan < 1,50: Arsenal Menos 6,5 @1,37, total Menos 12,5 @1,21). Se informa, no se excluye ninguna.
- n = 10 por equipo, cualquier sede (Arsenal 4 de local y 6 de visita; Madrid 6 y 4); directos solo 2 (los otros 3 enfrentamientos de Sofascore son de 2006 y 2019 y no entran en la ficha).
- El Madrid y el Arsenal juegan contra rivales muy distintos a este; el modelo y el X de 10 no están ajustados por rival.
- 1T/2T derivados del crudo de Sofascore, una sola fuente, valores atípicos sin contrastar; p del modelo anterior al once oficial y a las cuotas de 13:52; efecto del once = lectura, no medición; razón de la banca de Vinícius no leída; cobradores de balón parado y córners por jugador, sin dato; sin clima; criterios de tipsters sin resultados verificados.
