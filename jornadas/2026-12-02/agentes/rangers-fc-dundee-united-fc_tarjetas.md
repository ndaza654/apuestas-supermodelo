# Tarjetas · Rangers FC – Dundee United FC (Premiership escocesa, 2-dic 14:45 Bogotá)

Betano cuenta **puntos** (amarilla 1, roja 2); la serie solo amarillas. Estrategia: `estrategias/tarjetas_faltas.md`.

## Lectura de tarjetas
| # | Punto | Dato | Signo | Origen |
|---|---|---|---|---|
| 1 | **Árbitro** | Steven McLean (ValueStats, leído 1-dic ~22:14; Sofascore aún sin anunciar): 3,31 amarillas y 0,13 rojas por partido en 78 partidos («de los que menos amonestan»). Últimos 20: 3,5 amarillas + 0,3 rojas = 3,8 tarjetas; > 3,5 en 40 %, > 4,5 en 25 %, > 5,5 en 20 %; 0–2 tarjetas en 25 %; sus 10 más recientes: 3,5. Premiership 2026/27: 8 partidos, 3,75 amarillas, 1 roja, 21,25 faltas. Local 1,4 / visitante 2,1 amarillas; 5 penales en sus últimos 20 | − (por debajo de la ficha: 4,35) | `arbitros/<clave>.json` |
| 2 | Qué se juega | Rangers líder necesita ganar; sin derbi | = | notas |
| 3 | Estilo | Rangers 13,2 faltas (más que United, 11,7); Rangers como favorito y local | + leve | ficha |
| 4 | Marcador | si Rangers golea, baja la fricción | − | tipster |
| 5 | Faltas esperadas | 24,2 (neutro) | = | ficha |
| 6 | Directos | 6 directos con amarillas (local+visitante) 3+1, 1+2, 3+3, 0+4, 0+1 y 3+4 | + | Sofascore |
| 7 | Regularidad | Más 2,5: 8 y 8 de 10 ✓; Más 3,5: 7 y 7 ✓; Menos 4,5: 5 y 6 ✗ | ver tabla | ficha |

**Choque datos–árbitro:** la serie de los equipos (4,35) está **por encima** del árbitro (3,8): Más 2,5 sigue respaldada (árbitro 0–2 tarjetas solo en 25 %), pero **Más 3,5 queda debilitada** (árbitro pasa de 3,5 en 40 %).

## Total
| Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 2,5 | 1,37 | 4,35 | 1,9 | 8 de 10 | 8 de 10 | 5 de 6 | **sí** | 68 % | 70 % | -7 % |  |
| Menos | 2,5 | 2,95 | 4,35 | -1,9 | 2 de 10 | 2 de 10 | 1 de 6 | no | 32 % | 30 % | -5 % |  |
| Más | 3,5 | 1,83 | 4,35 | 0,8 | 7 de 10 | 7 de 10 | 4 de 6 | **sí** | 48 % | 51 % | -12 % |  |
| Menos | 3,5 | 1,91 | 4,35 | -0,8 | 3 de 10 | 3 de 10 | 2 de 6 | no | 52 % | 49 % | -1 % |  |
| Más | 4,5 | 2,65 | 4,35 | -0,1 | 5 de 10 | 4 de 10 | 2 de 6 | no | 31 % | 34 % | -17 % |  |
| Menos | 4,5 | 1,44 | 4,35 | 0,1 | 5 de 10 | 6 de 10 | 4 de 6 | no | 69 % | 66 % | -1 % |  |


## Rangers FC
| Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 1,5 | 2,3 | 1,95 | 0,5 | 6 de 10 | 7 de 10 | 3 de 6 | no | 38 % | 40 % | -13 % |  |
| Menos | 1,5 | 1,57 | 1,95 | -0,5 | 4 de 10 | 3 de 10 | 3 de 6 | no | 62 % | 60 % | -2 % |  |


## Dundee United FC
| Lado | Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 2,5 | 2,1 | 2,4 | -0,1 | 4 de 10 | 4 de 10 | 3 de 6 | no | 41 % | 44 % | -15 % |  |
| Menos | 2,5 | 1,67 | 2,4 | 0,1 | 6 de 10 | 6 de 10 | 3 de 6 | no | 59 % | 56 % | -1 % |  |


## 1.er tiempo (X de 10 con amarillas del 1T, `stats_1t`)
| Lado | Línea | Cuota | L (stats_1t) | V (stats_1t) | p modelo | p mercado | EV |
|---|---|---|---|---|---|---|---|
| Más | 1,5 | 2,32 | 4 de 9 | 5 de 10 | 38 % | 39 % | -12 % |
| Menos | 1,5 | 1,57 | 5 de 9 | 5 de 10 | 62 % | 61 % | -2 % |


## Lectura
- **Más 2,5 @1,37**: cumple (8/8 de 10, directos 5 de 6) y el árbitro supera 2,5 en ≈ 75 %. La línea más respaldada.
- **Más 3,5 @1,83**: cumple (7/7), pero el árbitro 40 %: sencilla con duda.
- **Menos 4,5 @1,44**: 5 y 6 de 10, árbitro 75 % por debajo: respaldo parcial del árbitro; no cumple la serie. Tarjetas Menos (foco del usuario) solo con el árbitro como argumento.

**Predicción comprobable (guion):** `{"tipo":"tarjetas_mas","linea":2.5}`.
