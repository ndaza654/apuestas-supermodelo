# Aston Villa – Everton · Goles y resultado
Premier League · 2-dic-2026 15:15 Bogotá.

## Lectura de goles (`estrategias/goles_resultado.md`)
| # | Punto | Dato | Signo | Origen |
|---|---|---|---|---|
| 1 | Esperado | Villa 1,3 (1,3 a favor / 1,6 en contra), Everton 1,4 (1,2 / 1,3) → **2,7**; modelo 2,9 (Betano 2,9); base Premier 2,96 | = | ficha, modelo |
| 2 | Ritmo / qué se juega | mitad de tabla; partidos de Villa bajando (1,7 en los últimos 3 contra 2,9); los de Everton subiendo (3,3 contra 2,5); directos 1,7 de media | − para Más 2,5 | contexto |
| 3 | Bajas | Everton sin Tarkowski (central, roja); Villa sin Onana y Ruggeri (Sofascore) | + leve goles de Villa | alineaciones |
| 4 | Alerta del modelo | el informe trae una alerta global (simulación sin contexto a 22 pts del mercado) que afecta a saques de banda 1T; en goles y resultado el modelo coincide con el mercado (±1 pt) | sin alerta en goles | informe |
| 5 | Ambos marcan | Sí: 5 de 10 / 4 de 10, directos 2 de 6 (no cumple); modelo 59 % (cuota 1,62 → 62 %) | − Sí | ficha |
| 6 | Resultado | Villa ganó 3 de 10, empató 4; Everton ganó 5 de 10; directos 2-2-2. X2 (Everton o empate) 7 y 7 de 10 ✓ | + X2 por regularidad | ficha |
| 7 | 1T/2T | Villa 8 vallas en blanco en 1T; Everton sin gol antes del descanso fuera (previa) → 1T cerrado; modelo 1T 1,3 goles | + 1T Menos | notas, modelo |
| 8 | Previa Flashscore | **Empate** («cuesta separarlos»): Villa ganó 4 de sus últimos 5 en casa contra Everton; Everton sin gol en 1T fuera | + X / X2 | previa |

## Lectura
- **Goles Más 1,5 @1,25** cumple (7 y 7 de 10; directos solo 2 de 6) y entra en el foco «goles Más»; Más 2,5 @1,72 (6 y 4) no cumple. **Goles Menos 3,5 @1,45** (7 y 6, D 5 de 6) va con el guion cerrado de los directos y con la nota (goles Menos 3,5).
- **Everton marca (Más 0,5) @1,36** cumple (8 y 7 de 10) y Villa Menos 2,5 @1,28 cumple (8 y 9).
- Resultado: el precio (Villa 1,98) pide más de lo que dice la ficha (Villa ganó 3 de 10). **X2 @1,85** es la única selección de resultado con «cumple» y coincide con la previa (empate), pero el modelo le da 51 % (implícita 54 %): es una lectura de contexto, no de modelo. «Villa o empate» @1,31 (7 y 5) no cumple.
- 1T: **goles 1.er tiempo Menos 1,5 @1,50** (modelo 64 %) encaja con la previa; sin «X de 10» por tiempo.

**Predicción comprobable:** `{"tipo":"goles_menos","linea":3.5}`, `{"tipo":"goles_mas","linea":1.5}`, `{"tipo":"goles_1t_menos","linea":1.5}`.

## Todas las líneas de Betano de este mercado
Fuente: `registro/lineas.csv` (extracto del partido) + `informes/<clave>_resultado.json` para las selecciones de cuota única. L/V = veces que se dio en los últimos 10 del local/visitante; D = directos; ✓ = ≥ 7 de 10 en ambos.

#### Goles · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,05 | 2,7 | 2,2 | 9 de 10 | 10 de 10 | 4 de 6 | ✓ | 94 % | 94 % | -1 % |  |
| 0,5 | Menos | 10,25 | 2,7 | -2,2 | 1 de 10 | 0 de 10 | 2 de 6 | no | 6 % | 6 % | -42 % |  |
| 1,5 | Más | 1,25 | 2,7 | 1,2 | 7 de 10 | 7 de 10 | 2 de 6 | ✓ | 78 % | 78 % | -3 % |  |
| 1,5 | Menos | 4,05 | 2,7 | -1,2 | 3 de 10 | 3 de 10 | 4 de 6 | no | 22 % | 22 % | -10 % |  |
| 2 | Más | 1,36 | 2,7 | 0,7 | 6 de 10 | 4 de 10 | 2 de 6 | no | 72 % | 72 % | -3 % |  |
| 2 | Menos | 3,30 | 2,7 | -0,7 | 3 de 10 | 3 de 10 | 4 de 6 | no | 29 % | 28 % | -4 % |  |
| 2,25 | Más | 1,55 | 2,7 | 0,5 | 6 de 10 | 4 de 10 | 2 de 6 | no | 62 % | 63 % | -4 % |  |
| 2,25 | Menos | 2,52 | 2,7 | -0,5 | 3 de 10 | 3 de 10 | 4 de 6 | no | 38 % | 38 % | -3 % |  |
| 2,5 | Más | 1,72 | 2,7 | 0,2 | 6 de 10 | 4 de 10 | 2 de 6 | no | 55 % | 56 % | -6 % |  |
| 2,5 | Menos | 2,12 | 2,7 | -0,2 | 4 de 10 | 6 de 10 | 4 de 6 | no | 45 % | 44 % | -4 % |  |
| 2,75 | Más | 1,93 | 2,7 | -0,1 | 3 de 10 | 4 de 10 | 1 de 6 | no | 49 % | 50 % | -5 % |  |
| 2,75 | Menos | 1,91 | 2,7 | 0,1 | 4 de 10 | 6 de 10 | 4 de 6 | no | 51 % | 51 % | -2 % |  |
| 3 | Más | 2,22 | 2,7 | -0,3 | 3 de 10 | 4 de 10 | 1 de 6 | no | 43 % | 43 % | -5 % |  |
| 3 | Menos | 1,70 | 2,7 | 0,3 | 4 de 10 | 6 de 10 | 4 de 6 | no | 58 % | 57 % | -1 % |  |
| 3,25 | Más | 2,52 | 2,7 | -0,6 | 3 de 10 | 4 de 10 | 1 de 6 | no | 37 % | 38 % | -6 % |  |
| 3,25 | Menos | 1,55 | 2,7 | 0,6 | 4 de 10 | 6 de 10 | 4 de 6 | no | 63 % | 63 % | -2 % |  |
| 3,5 | Más | 2,77 | 2,7 | -0,8 | 3 de 10 | 4 de 10 | 1 de 6 | no | 33 % | 33 % | -9 % |  |
| 3,5 | Menos | 1,45 | 2,7 | 0,8 | 7 de 10 | 6 de 10 | 5 de 6 | no | 67 % | 67 % | -3 % |  |
| 4,5 | Más | 4,90 | 2,7 | -1,8 | 1 de 10 | 0 de 10 | 1 de 6 | no | 17 % | 17 % | -18 % |  |
| 4,5 | Menos | 1,18 | 2,7 | 1,8 | 9 de 10 | 10 de 10 | 5 de 6 | ✓ | 83 % | 83 % | -2 % |  |
| 5,5 | Más | 8,75 | 2,7 | -2,8 | 1 de 10 | 0 de 10 | 0 de 6 | no | 7 % | 8 % | -36 % |  |
| 5,5 | Menos | 1,07 | 2,7 | 2,8 | 9 de 10 | 10 de 10 | 6 de 6 | ✓ | 93 % | 92 % | -1 % |  |

#### Goles · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,19 | 1,3 | 0,8 | 6 de 10 | 7 de 10 | 3 de 6 | no | 82 % | 82 % | -2 % |  |
| 0,5 | Menos | 4,40 | 1,3 | -0,8 | 4 de 10 | 3 de 10 | 3 de 6 | no | 18 % | 18 % | -23 % |  |
| 1,5 | Más | 1,83 | 1,3 | -0,2 | 4 de 10 | 4 de 10 | 1 de 6 | no | 51 % | 51 % | -6 % |  |
| 1,5 | Menos | 1,90 | 1,3 | 0,2 | 6 de 10 | 6 de 10 | 5 de 6 | no | 49 % | 49 % | -7 % |  |
| 2,5 | Más | 3,45 | 1,3 | -1,2 | 2 de 10 | 1 de 10 | 1 de 6 | no | 25 % | 24 % | -15 % |  |
| 2,5 | Menos | 1,28 | 1,3 | 1,2 | 8 de 10 | 9 de 10 | 5 de 6 | ✓ | 75 % | 76 % | -3 % |  |
| 3,5 | Más | 6,80 | 1,3 | -2,2 | 1 de 10 | 1 de 10 | 0 de 6 | no | 9 % | 9 % | -39 % |  |
| 3,5 | Menos | 1,08 | 1,3 | 2,2 | 9 de 10 | 9 de 10 | 6 de 6 | ✓ | 91 % | 91 % | -2 % |  |

#### Goles · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,36 | 1,4 | 0,9 | 8 de 10 | 7 de 10 | 3 de 6 | ✓ | 70 % | 71 % | -4 % |  |
| 0,5 | Menos | 2,95 | 1,4 | -0,9 | 2 de 10 | 3 de 10 | 3 de 6 | no | 30 % | 29 % | -13 % |  |
| 1,5 | Más | 2,67 | 1,4 | -0,1 | 4 de 10 | 3 de 10 | 2 de 6 | no | 33 % | 33 % | -13 % |  |
| 1,5 | Menos | 1,44 | 1,4 | 0,1 | 6 de 10 | 7 de 10 | 4 de 6 | no | 67 % | 67 % | -3 % |  |
| 2,5 | Más | 6,10 | 1,4 | -1,1 | 3 de 10 | 2 de 10 | 0 de 6 | no | 11 % | 11 % | -35 % |  |
| 2,5 | Menos | 1,10 | 1,4 | 1,1 | 7 de 10 | 8 de 10 | 6 de 6 | ✓ | 89 % | 89 % | -2 % |  |

#### Goles · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,37 | — | — | — | — | — | — | 71 % | 71 % | -2 % |  |
| 0,5 | Menos | 3,05 | — | — | — | — | — | — | 29 % | 29 % | -12 % |  |
| 0,75 | Más | 1,50 | — | — | — | — | — | — | 65 % | 65 % | -2 % |  |
| 0,75 | Menos | 2,60 | — | — | — | — | — | — | 36 % | 36 % | -7 % |  |
| 1 | Más | 1,75 | — | — | — | — | — | — | 56 % | 56 % | -2 % |  |
| 1 | Menos | 2,10 | — | — | — | — | — | — | 46 % | 46 % | -4 % |  |
| 1,25 | Más | 2,18 | — | — | — | — | — | — | 44 % | 44 % | -4 % |  |
| 1,25 | Menos | 1,70 | — | — | — | — | — | — | 57 % | 57 % | -3 % |  |
| 1,5 | Más | 2,57 | — | — | — | — | — | — | 36 % | 36 % | -8 % |  |
| 1,5 | Menos | 1,50 | — | — | — | — | — | — | 64 % | 64 % | -4 % |  |
| 2,5 | Más | 5,70 | — | — | — | — | — | — | 13 % | 13 % | -24 % |  |
| 2,5 | Menos | 1,13 | — | — | — | — | — | — | 87 % | 87 % | -2 % |  |
| 3,5 | Más | 11,25 | — | — | — | — | — | — | 4 % | 4 % | -55 % |  |
| 3,5 | Menos | 1,03 | — | — | — | — | — | — | 96 % | 96 % | -1 % |  |

#### Goles · 2.º tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,21 | — | — | — | — | — | — | 80 % | 81 % | -3 % |  |
| 0,5 | Menos | 4,35 | — | — | — | — | — | — | 20 % | 19 % | -13 % |  |
| 1,5 | Más | 1,91 | — | — | — | — | — | — | 48 % | 49 % | -8 % |  |
| 1,5 | Menos | 1,87 | — | — | — | — | — | — | 52 % | 51 % | -3 % |  |
| 2,5 | Más | 3,70 | — | — | — | — | — | — | 23 % | 23 % | -16 % |  |
| 2,5 | Menos | 1,27 | — | — | — | — | — | — | 77 % | 77 % | -2 % |  |

#### Resultado 1X2 y doble oportunidad (regularidad de la ficha)

| Selección | Cuota | L | V | D | Cumple | p modelo | p mercado | EV |
|---|---|---|---|---|---|---|---|---|
| 1 | 1,98 | 3 de 10 | 3 de 10 | 2 de 6 | no | 49 % | 49 % | -2 % |
| X | 3,70 | 4 de 10 | 2 de 10 | 2 de 6 | no | 26 % | 25 % | -4 % |
| 2 | 3,65 | 3 de 10 | 5 de 10 | 2 de 6 | no | 25 % | 26 % | -9 % |
| 1X | 1,31 | 7 de 10 | 5 de 10 | 4 de 6 | no | 75 % | 74 % | -2 % |
| X2 | 1,85 | 7 de 10 | 7 de 10 | 4 de 6 | ✓ | 51 % | 51 % | -6 % |
| 12 | 1,27 | 6 de 10 | 8 de 10 | 4 de 6 | no | 74 % | 75 % | -6 % |

#### Ambos marcan

| Selección | Cuota | L | V | D | Cumple | p modelo | p mercado | EV |
|---|---|---|---|---|---|---|---|---|
| Sí | 1,62 | 5 de 10 | 4 de 10 | 2 de 6 | no | 59 % | 58 % | -5 % |
| No | 2,20 | 5 de 10 | 6 de 10 | 4 de 6 | no | 41 % | 42 % | -9 % |

#### Resultado 1.er tiempo (solo modelo y mercado)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| 1.er tiempo: Aston Villa | 2,52 | 37 % | 36 % | -7 % |  |
| 1.er tiempo: Empate | 2,22 | 42 % | 42 % | -7 % |  |
| 1.er tiempo: Everton FC | 4,05 | 21 % | 22 % | -14 % |  |

#### Resultado 2.º tiempo (solo modelo y mercado)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| 2.º tiempo: Aston Villa | 2,27 | 41 % | 41 % | -8 % |  |
| 2.º tiempo: Empate | 2,65 | 35 % | 34 % | -7 % |  |
| 2.º tiempo: Everton FC | 3,55 | 24 % | 25 % | -14 % |  |

#### Descanso o final (gana al descanso o al final; solo modelo y mercado)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Descanso o final: Aston Villa | 1,62 | 57 % | 58 % | -7 % |  |
| Descanso o final: Empate | 1,72 | 54 % | 54 % | -8 % |  |
| Descanso o final: Everton FC | 2,52 | 35 % | 37 % | -12 % |  |

#### Descanso/final (solo modelo y mercado)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Descanso/final: Aston Villa / Aston Villa | 3,10 | 29 % | 29 % | -9 % |  |
| Descanso/final: Aston Villa / Empate | 13,50 | 6 % | 6 % | -25 % |  |
| Descanso/final: Aston Villa / Everton FC | 35,00 | 2 % | 2 % | -33 % |  |
| Descanso/final: Empate / Aston Villa | 5,00 | 17 % | 17 % | -17 % |  |
| Descanso/final: Empate / Empate | 5,60 | 15 % | 15 % | -15 % |  |
| Descanso/final: Empate / Everton FC | 8,25 | 10 % | 10 % | -18 % |  |
| Descanso/final: Everton FC / Aston Villa | 25,00 | 3 % | 3 % | -23 % |  |
| Descanso/final: Everton FC / Empate | 15,00 | 5 % | 5 % | -21 % |  |
| Descanso/final: Everton FC / Everton FC | 6,00 | 13 % | 14 % | -22 % |  |

#### Hándicap europeo (3 resultados)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Hándicap Aston Villa -3 | 15,50 | 3 % | 4 % | -47 % |  |
| Hándicap empate (Aston Villa -3) | 9,25 | 7 % | 7 % | -34 % |  |
| Hándicap Everton FC +3 | 1,10 | 89 % | 89 % | -2 % |  |
| Hándicap Aston Villa -2 | 7,30 | 11 % | 11 % | -22 % |  |
| Hándicap empate (Aston Villa -2) | 5,60 | 15 % | 15 % | -16 % |  |
| Hándicap Everton FC +2 | 1,31 | 74 % | 74 % | -3 % |  |
| Hándicap Aston Villa -1 | 3,50 | 26 % | 26 % | -10 % |  |
| Hándicap empate (Aston Villa -1) | 3,90 | 24 % | 23 % | -8 % |  |
| Hándicap Everton FC +1 | 1,85 | 51 % | 51 % | -6 % |  |
| Hándicap Aston Villa +1 | 1,31 | 75 % | 74 % | -2 % |  |
| Hándicap empate (Aston Villa +1) | 5,30 | 16 % | 16 % | -15 % |  |
| Hándicap Everton FC -1 | 8,00 | 9 % | 10 % | -29 % |  |
| Hándicap Aston Villa +2 | 1,09 | 91 % | 90 % | -1 % |  |
| Hándicap empate (Aston Villa +2) | 9,25 | 6 % | 7 % | -40 % |  |
| Hándicap Everton FC -2 | 18,50 | 2 % | 3 % | -56 % |  |

#### Hándicap asiático

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Hándicap Aston Villa -1.25 | 3,15 | 29 % | 30 % | -7 % |  |
| Hándicap Everton FC +1.25 | 1,38 | 71 % | 71 % | -2 % |  |
| Hándicap Aston Villa -0.75 | 2,25 | 43 % | 42 % | -4 % |  |
| Hándicap Everton FC +0.75 | 1,67 | 58 % | 58 % | -3 % |  |
| Hándicap Aston Villa -0.5 | 1,98 | 49 % | 49 % | -3 % |  |
| Hándicap Everton FC +0.5 | 1,88 | 51 % | 51 % | -4 % |  |
| Hándicap Aston Villa -0.25 | 1,72 | 57 % | 56 % | -2 % |  |
| Hándicap Everton FC +0.25 | 2,18 | 44 % | 44 % | -5 % |  |
| Hándicap Aston Villa +0 | 1,50 | 66 % | 65 % | -0 % |  |
| Hándicap Everton FC -0 | 2,70 | 35 % | 35 % | -7 % |  |
| Hándicap Aston Villa +0.25 | 1,39 | 72 % | 71 % | -1 % |  |
| Hándicap Everton FC -0.25 | 3,15 | 29 % | 30 % | -9 % |  |

## Límites
Una sola lectura de cuotas de Betano (1-dic ~21:55 Bogotá; archivo leído 2-dic 02:53 UTC); onces probables (Sofascore + Flashscore), no oficiales: releer ~1 h antes; tarjetas: Betano cuenta puntos (roja = 2) y la serie de la ficha solo trae amarillas (queda por debajo si hubo rojas); «entradas» de Sofascore no son idénticas a las de Betano; 1T/2T sin estadística por tiempo (solo modelo y mercado, sin «X de 10»); modelo de jugador inflado 7–26 pts (su p no se usa como argumento); los criterios de las fichas de estrategia son de tipsters sin resultados verificados; EV = p·cuota − 1 se informa, no manda; el colchón es informativo y no excluye ninguna línea.
