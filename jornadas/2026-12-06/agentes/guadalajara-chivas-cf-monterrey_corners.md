# Córners — Guadalajara Chivas – CF Monterrey (semifinal Apertura Liga MX, 06-dic 21:07 Bogotá)
Escrito 19:1x Bogotá. Fuentes: ficha de 10 (Sofascore, leída 05-dic), Betano leído 06-dic 02:52 UTC (una sola lectura; el precio real del cupón debe releerse), `registro/lineas.csv` (p del modelo), `contexto/` y `notas/` (leídos 05-dic 23:25). Criterios de la ficha `estrategias/corners.md` = tipsters sin verificar.

## Lo que NO hay (límites)
- **Árbitro:** sin anunciar y sin archivo en `arbitros/` (no aplica a córners, pero queda declarado).
- **Onces/bajas:** no hay alineación publicada ni bajas anotadas en el repo. «Monterrey con bajas» NO está en los datos del repo: no se usa como argumento hasta leerlo.
- **Centros y toques en el área:** no se recolectan (puntos 1–2 sin dato duro). **Clima:** no se recolecta.
- **Sin estadística de córners por tiempo:** las líneas 1T/2T de Betano no tienen X de 10 ni esperado propios; solo la p del modelo (reparto del total, sin validar).
- Muestra: 10 + 10 en cualquier sede (casa/fuera no separado) + 6 directos (los 6 con córners).

## Datos base
- Esperado: Chivas 5,25 (5,3 a favor / 5,5 en contra) + Monterrey 5,65 (5,8 / 5,2) = **10,9**. Total por partido: Chivas 10,8 de media (rango 7–16), Monterrey 11,0 (rango 8–15).
- Directos (6): total medio 9,7 (11, 11, 13, 6, 8, 9); Chivas 5,0 y Monterrey 4,7 córners por directo.
- Posesión Chivas 55,6 % (concede 44,4), Monterrey 53,0 %; xG Chivas 1,3 / Monterrey 1,6; remates 14,5 y 13,0. Mesa: Chivas 1.º (33 pts), Monterrey 6.º (27 pts). Modelo 1X2: 51 % / 27 % / 23 %; cuotas 1,93 / 3,40 / 4,05.

## Lectura de córners (los 11 puntos)
| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién domina | Chivas local, favorito moderado (cuota 1,93, modelo 51 %), posesión 55,6 % contra 53,0 % de Monterrey. Pero el xG de Monterrey (1,6) es MAYOR que el de Chivas (1,3): dominio parejo, no claro. Posesión: sin dato del feed de centros. Origen: tipster + lección 4-nov | = / leve + para córners de Chivas, sin sesgo |
| 2 | Estilo (bandas, centros) | Sin centros recolectados. Sin dato | sin dato |
| 3 | Qué concede el rival | Monterrey concede 5,2 córners; Chivas concede 5,5 (algo por encima de lo que Monterrey saca: 5,8). Ninguno concede de forma extrema | = |
| 4 | Marcador y gol temprano | Semifinal ida/vuelta decisiva, ritmo «cerrado» en el guion; goles esperados 2,4 y Monterrey bajando (0,7 de goles en los últimos 3). Partido cerrado = menos aperturas, pero el que va perdiendo empuja (Monterrey 6.º necesita ganar más que Chivas, que con el empate avanza según formato: formato no leído) | = / leve a favor de Menos total |
| 5 | Partido desigual | No lo es: 51–27–23, esperado por equipo casi igual (5,25 y 5,65). Se suman los dos esperados, total 10,9 | = |
| 6 | Alineación | Sin onces ni bajas leídas | sin dato |
| 7 | Qué se juegan | Semifinal Apertura (decisivo = true). Necesidad de ganar por parte de ambos, ninguna rota | + para volumen de intentos, pero «cerrado» frena |
| 8 | Clima y cancha | No se recolecta | sin dato |
| 9 | Liga y nivel | Liga MX, ambos de la liga, promedios válidos (no hay salto de liga). Liguilla ≠ torneo regular: posible ritmo más conservador | = |
| 10 | Regularidad y directos | Ver tabla: el cumple está en Menos 11,5/12/12,5/13 del total y Más 3,5/4,5 de Monterrey | ver tabla |
| 11 | Línea y cuota | Esperado 10,9 contra línea principal ≈ 10,5: «sin margen por los datos» en el centro; el valor está en los extremos por regularidad | ver tabla |

## Tabla: todas las líneas de córners de la ficha (Betano, 06-dic)
Colchón = esperado − línea (Más) / línea − esperado (Menos). L = Chivas, V = Monterrey (últimos 10, combinados); D = directos de 6. p = modelo (lineas.csv).

### Total del partido (esperado 10,9)
| Línea | Lado | Cuota | Col | L | V | D | Cumple | p modelo |
|---|---|---|---|---|---|---|---|---|
| 8,0 / 8,5 | Más | 1,33 | +2,9 / +2,4 | 7 / 7 | 9 / 9 | 4/6 | sí | — |
| 9,0 | Más | 1,55 | +1,9 | 6 | 9 | 3/6 | no (L 6) | 0,656 |
| 9,5 | Más | 1,55 | +1,4 | 6 | 9 | 3/6 | no | 0,594 |
| 10,0 / 10,5 | Más | 1,93 | +0,9 / +0,4 | 5 | 7 | 3/6 | no | 0,532 / 0,472 |
| 10,5 | Menos | 1,82 | −0,4 | 5 | 3 | 3/6 | no | — |
| 11,0 | Menos | 1,82 | +0,1 | 5 | 3 | 3/6 | no | — |
| 11,5 | Menos | **1,50** | +0,6 | 7 | 8 | 5/6 | **sí** | 0,645 (EV −3 %) |
| 12,0 | Menos | **1,50** | +1,1 | 7 | 8 | 5/6 | **sí** | 0,703 (EV +5 %) |
| 12,5 / 13,0 | Menos | 1,29 | +1,6 / +2,1 | 7 | 9 | 5/6 | sí | — (cuota < 1,50) |
| 13,5 / 14,0 | Menos | 1,17 | +2,6 / +3,1 | 7 | 9 | 6/6 | sí | — |
| ≥ 14,5 | Menos | ≤ 1,10 | — | 9 | 9 | 6/6 | sí | sin valor práctico |
| 11,0 – 16,5 | Más | 2,5 – 10,25 | negativo | ≤ 3 | ≤ 2 | ≤ 1/6 | no | — |
| ≤ 7,5 | Más | 1,04 – 1,18 | + | 9–10 | 10 | 5–6/6 | sí | cuota < 1,20 |

### Chivas (local), solo Más
| Línea | Cuota | Col | L | V | D | Cumple |
|---|---|---|---|---|---|---|
| 3,5 | 1,16 | +1,8 | 6 | 7 | 5/6 | no |
| 4,5 | 1,35 | +0,8 | 6 | 5 | 3/6 | no |
| 5,5 | 1,72 | −0,2 | 5 | 4 | 2/6 | no |
| 6,5 / 7,5 / 8,5 / 9,5 | 2,32 / 3,4 / 5,0 / 7,2 | −1,2 a −4,2 | ≤ 3 | ≤ 2 | ≤ 1/6 | no |
Las 3 de Chivas con L 6 o menos: el equipo de casa sale con 5,3 a favor, pero con series muy desiguales (1, 3, 3, 3 y 10, 9).

### Monterrey (visitante), solo Más
| Línea | Cuota | Col | L (Chivas concede) | V (Monterrey saca) | D | Cumple |
|---|---|---|---|---|---|---|
| 1,5 / 2,5 | 1,05 / 1,18 | +4,2 / +3,1 | 10 / 9 | 10 / 9 | 4/6 | sí (cuota baja) |
| **3,5** | **1,45** | +2,1 | 9 | 7 | 4/6 | **sí** |
| **4,5** | **1,95** | +1,1 | 8 | 7 | 3/6 | **sí** |
| 5,5 | 2,85 | +0,1 | 6 | 7 | 3/6 | no |
| 6,5 / 7,5 | 4,45 / 7,0 | −0,8 / −1,9 | ≤ 2 | ≤ 4 | ≤ 2/6 | no |

### Primer y segundo tiempo (Betano las ofrece: 28 líneas 1T, 14 líneas 2T)
Sin estadística por tiempo: ni X de 10 ni esperado ni directos; no hay ficha de 1T/2T. Solo existe la p del modelo (reparto del total, sin validar). Las que quedan con p ≥ 0,60 y cuota ≥ 1,50: 1T Más 4,0 @1,65 (p 0,628, EV +4 %); 2T Más 4,5 @1,50 (p 0,652, EV −2 %); 1T Menos 5,5 @1,57 (p 0,641, EV +1 %); 1T Menos 6,0 @1,57 (p 0,722, EV +13 %). 1T Más 4,5 @1,65 (p 0,53, EV −13 %). Ninguna con «cumple»: no se recomiendan, solo se informan.

## Cumplen el 7 de 10 en ambos con cuota ≥ 1,40
1. Menos 11,5 total @1,50 — L 7 / V 8 / D 5 de 6, col +0,6.
2. Menos 12,0 total @1,50 — L 7 / V 8 / D 5 de 6, col +1,1 (mismo precio, una unidad más de margen; si caen exactamente 12 la pata es push/anulada).
3. Monterrey Más 3,5 @1,45 — L 9 / V 7 / D 4 de 6, col +2,1 (no llega a 1,50 pata de BB).
4. Monterrey Más 4,5 @1,95 — L 8 / V 7 / D 3 de 6, col +1,1.
Los Menos 12,5/13 (cuota 1,29) cumplen pero no llegan a 1,40 ni a 1,50.

## Lectura (3 líneas)
- El partido es parejo en córners (5,25 contra 5,65) con total esperado 10,9; los dos equipos suman entre 8 y 12 casi siempre (Chivas 7 de 10 y Monterrey 8 de 10 con ≤ 11; directos 5 de 6). El respaldo está en Menos total 11,5/12,0 y en Monterrey Más 3,5/4,5.
- Contexto (semifinal decisiva, guion «cerrado», Monterrey con goles bajando) acompaña al Menos del total, no lo contradice. Contra: Chivas tuvo partidos de 14, 16 y 14 córners totales (3 de 10) y Monterrey uno de 15; un partido roto o con ida y vuelta pasa de 12.
- Cuidado con la correlación: Menos 12 total + Monterrey Más 4,5 son compatibles (Monterrey 5 y Chivas ≤ 6), pero cada córner extra de Monterrey acerca el total al límite; dependen del mismo guion. Más total 9,0–9,5 @1,55 NO cumple (Chivas 6 de 10) y choca con el guion cerrado.

## Predicciones comprobables (para el guion)
1. `{"tipo":"corners_menos","linea":11.5}` (alternativa 12,0): total de córners ≤ 11 (≤ 12 con la línea 12,0, cuota 1,50).
2. `{"tipo":"corners_mas","equipo":"visitante","linea":3.5}`: Monterrey saca ≥ 4 córners (con apuesta alta 4,5 → ≥ 5).
No se predice quién tendrá más córners (esperados 5,25 contra 5,65 sin diferencia).

## Qué las rompe
- Menos total: gol temprano de Monterrey y Chivas empujando, o expulsión; un partido de ida y vuelta con 13+.
- Monterrey Más 3,5/4,5: gol temprano de Monterrey que le haga replegarse; Chivas dominando con pocos córners rivales (en los directos Monterrey sacó 0 y 1).
- Todas: onces sin publicar; reasignar al leer alineaciones (bajas de laterales/extremos de Monterrey no leídas).
