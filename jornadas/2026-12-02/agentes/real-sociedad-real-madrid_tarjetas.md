# Real Sociedad – Real Madrid · Tarjetas
LaLiga · 2-dic-2026 13:00 Bogotá · árbitro **José María Sánchez Martínez** (ValueStats, leído 1-dic ~22:15).

## Lectura de tarjetas y faltas (`estrategias/tarjetas_faltas.md`)
| # | Punto | Dato | Signo | Origen |
|---|---|---|---|---|
| 1 | Árbitro | 150 partidos: **5,16 amarillas** y 0,13 rojas. Últimos 20: 5,40 amarillas + 0,10 rojas (5,50 tarjetas); últimos 10: **6,40**. LaLiga 2026/27: 6,33 amarillas en 6 partidos; Champions 4,33. Superó 3,5 tarjetas en **70 %**, 4,5 en **65 %**, 5,5 en **60 %** (n 20). 6 o más tarjetas en 60 % de la muestra; 3 penales en 20. Local 2,70 / visitante 2,70 | + Más; + las dos líneas altas; árbitro de los más tarjeteros | arbitros/ (ValueStats) |
| 2 | Qué se juegan | los dos necesitan ganar; Madrid no puede ceder más terreno al Barça; la previa: «rivales del Madrid con ≥ 2 amarillas en los últimos 9 de liga» | + | notas |
| 3 | Estilo | Madrid 9,1 faltas (cede la pelota poco: tiene la pelota 60 %); Sociedad 11,6; «el favorito comete menos faltas» | − para Más faltas de Madrid; + tarjetas de Sociedad | ficha |
| 4 | Marcador | Madrid favorito y partido abierto → goleada reduce tarjetas; si se mantiene 1-1 el partido sube | = | tipster |
| 5 | Faltas esperadas | 22,3 (≤ 21 baja; 22,3 está justo debajo de la línea 23,5) | = / − | ficha |
| 6 | Directos | 4,8 de media (n 5); Más 3,5 3 de 5; Más 2,5 3 de 5 | = | ficha |
| 7 | Regularidad | esperado **4,75** (Sociedad 2,55, Madrid 2,2); Más 2,5 ✓ (10 y 8); Más 3,5 ✓ (7 y 7); Menos 5,5 ✓ (7 y 7, D 4 de 5); Menos 6,5 ✓ (8 y 8); Sociedad Más 1,5 ✓ (7 y 8); Sociedad Menos 3,5 ✓ (8 y 9); Sociedad subiendo (6,0 en los últimos 3) | ver abajo | ficha, contexto |
| 8 | Nivel | LaLiga | = | — |

## Lectura
- **Conflicto central:** la ficha cumple «Menos 5,5» (@1,42, 7 y 7 de 10) pero el árbitro supera 5,5 en **60 %** de sus últimos 20 y sus últimos 10 promedian 6,4. Según la regla de la estrategia («si el modelo de equipos dice menos pero el árbitro promedia mucho más que la línea, la señal de Menos no vale») **no se usa Menos 5,5**; tampoco Menos 4,5.
- Lo que respaldan ficha, árbitro y contexto: **Más 3,5 @1,47** (7 y 7, D 3 de 5; árbitro 70 %) y **Más 2,5 @1,21**; la línea principal 4,5 @1,95 (4 y 3 de 10, pero árbitro 65 %) es la de «contexto manda»: sin regularidad, con árbitro y partido decisivo a favor.
- **Sociedad Más 1,5 @1,34** ✓ (7 y 8; D 3 de 5): Sociedad con presión y tarjetas en subida. Madrid Más 1,5 @1,55 (8 y 5) no cumple.
- Foco del usuario «tarjetas Menos»: en este partido sólo **Sociedad Menos 3,5 @1,29** (8 y 9, D 4 de 5) es compatible con el árbitro (reparto 2,70 por equipo: 3,5 se pasa con 4 amarillas de Sociedad).
- Ojo con las rojas: la serie solo cuenta amarillas y Betano cuenta puntos; con un árbitro de 0,10 rojas por partido el sesgo es pequeño.

**Predicción comprobable:** `{"tipo":"tarjetas_mas_que","linea":3.5}` (confirma la nota) y `{"tipo":"tarjetas_mas_que","linea":4.5}`.

## Todas las líneas de Betano de este mercado
Fuente: `registro/lineas.csv` (extracto del partido) + `informes/<clave>_resultado.json` para las selecciones de cuota única. L/V = veces que se dio en los últimos 10 del local/visitante; D = directos; ✓ = ≥ 7 de 10 en ambos.

#### Tarjetas (puntos Betano; serie = amarillas) · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,07 | 4,8 | 3,2 | 10 de 10 | 10 de 10 | 5 de 5 | ✓ | 93 % | 92 % | -1 % |  |
| 1,5 | Menos | 7,40 | 4,8 | -3,2 | 0 de 10 | 0 de 10 | 0 de 5 | no | 7 % | 8 % | -45 % |  |
| 2,5 | Más | 1,21 | 4,8 | 2,2 | 10 de 10 | 8 de 10 | 3 de 5 | ✓ | 81 % | 80 % | -1 % |  |
| 2,5 | Menos | 4,10 | 4,8 | -2,2 | 0 de 10 | 2 de 10 | 2 de 5 | no | 19 % | 20 % | -24 % |  |
| 3,5 | Más | 1,47 | 4,8 | 1,2 | 7 de 10 | 7 de 10 | 3 de 5 | ✓ | 66 % | 65 % | -3 % |  |
| 3,5 | Menos | 2,55 | 4,8 | -1,2 | 3 de 10 | 3 de 10 | 2 de 5 | no | 34 % | 35 % | -13 % |  |
| 4,5 | Más | 1,95 | 4,8 | 0,2 | 4 de 10 | 3 de 10 | 3 de 5 | no | 50 % | 48 % | -3 % |  |
| 4,5 | Menos | 1,80 | 4,8 | -0,2 | 6 de 10 | 7 de 10 | 2 de 5 | no | 50 % | 52 % | -9 % |  |
| 5,5 | Más | 2,72 | 4,8 | -0,8 | 3 de 10 | 3 de 10 | 1 de 5 | no | 35 % | 33 % | -6 % |  |
| 5,5 | Menos | 1,42 | 4,8 | 0,8 | 7 de 10 | 7 de 10 | 4 de 5 | ✓ | 65 % | 67 % | -7 % |  |
| 6,5 | Más | 3,95 | 4,8 | -1,8 | 2 de 10 | 2 de 10 | 0 de 5 | no | 22 % | 20 % | -13 % |  |
| 6,5 | Menos | 1,22 | 4,8 | 1,8 | 8 de 10 | 8 de 10 | 5 de 5 | ✓ | 78 % | 80 % | -5 % |  |
| 7,5 | Más | 5,80 | 4,8 | -2,8 | 1 de 10 | 2 de 10 | 0 de 5 | no | 13 % | 12 % | -24 % |  |
| 7,5 | Menos | 1,11 | 4,8 | 2,8 | 9 de 10 | 8 de 10 | 5 de 5 | ✓ | 87 % | 88 % | -4 % |  |
| 8,5 | Más | 8,25 | 4,8 | -3,8 | 1 de 10 | 2 de 10 | 0 de 5 | no | 7 % | 6 % | -40 % |  |
| 8,5 | Menos | 1,05 | 4,8 | 3,8 | 9 de 10 | 8 de 10 | 5 de 5 | ✓ | 93 % | 94 % | -3 % |  |

#### Tarjetas (puntos Betano; serie = amarillas) · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,34 | 2,5 | 1,1 | 7 de 10 | 8 de 10 | 3 de 5 | ✓ | 74 % | 72 % | -1 % |  |
| 1,5 | Menos | 3,10 | 2,5 | -1,1 | 3 de 10 | 2 de 10 | 2 de 5 | no | 26 % | 28 % | -18 % |  |
| 2,5 | Más | 2,00 | 2,5 | 0,1 | 3 de 10 | 5 de 10 | 2 de 5 | no | 48 % | 46 % | -4 % |  |
| 2,5 | Menos | 1,75 | 2,5 | -0,1 | 7 de 10 | 5 de 10 | 3 de 5 | no | 52 % | 54 % | -9 % |  |
| 3,5 | Más | 3,40 | 2,5 | -0,9 | 2 de 10 | 1 de 10 | 1 de 5 | no | 26 % | 25 % | -11 % |  |
| 3,5 | Menos | 1,29 | 2,5 | 0,9 | 8 de 10 | 9 de 10 | 4 de 5 | ✓ | 74 % | 75 % | -5 % |  |

#### Tarjetas (puntos Betano; serie = amarillas) · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,55 | 2,2 | 0,7 | 8 de 10 | 5 de 10 | 3 de 5 | no | 62 % | 62 % | -3 % |  |
| 1,5 | Menos | 2,37 | 2,2 | -0,7 | 2 de 10 | 5 de 10 | 2 de 5 | no | 38 % | 38 % | -11 % |  |
| 2,5 | Más | 2,57 | 2,2 | -0,3 | 3 de 10 | 4 de 10 | 2 de 5 | no | 36 % | 35 % | -8 % |  |
| 2,5 | Menos | 1,47 | 2,2 | 0,3 | 7 de 10 | 6 de 10 | 3 de 5 | no | 64 % | 65 % | -6 % |  |
| 3,5 | Más | 4,85 | 2,2 | -1,3 | 2 de 10 | 1 de 10 | 0 de 5 | no | 17 % | 16 % | -20 % |  |
| 3,5 | Menos | 1,16 | 2,2 | 1,3 | 8 de 10 | 9 de 10 | 5 de 5 | ✓ | 83 % | 84 % | -3 % |  |

#### Tarjetas (puntos Betano; serie = amarillas) · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,95 | — | — | — | — | — | — | 49 % | 48 % | -5 % |  |
| 1,5 | Menos | 1,80 | — | — | — | — | — | — | 51 % | 52 % | -8 % |  |
| 2,5 | Más | 3,40 | — | — | — | — | — | — | 25 % | 25 % | -15 % |  |
| 2,5 | Menos | 1,29 | — | — | — | — | — | — | 75 % | 75 % | -3 % |  |

#### Equipo con más tarjetas (p del modelo)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Más tarjetas: Real Sociedad | 1,93 | 49 % | 48 % | -6 % |  |
| Más tarjetas: empate | 4,10 | 23 % | 21 % | -6 % |  |
| Más tarjetas: Real Madrid | 2,95 | 29 % | 30 % | -16 % |  |

#### Ambos equipos con N+ tarjetas (p del modelo)

| Selección | Cuota | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí | 1,19 | 83 % | 82 % | -1 % |  |
| Ambos 1+ tarjetas: No | 4,30 | 17 % | 18 % | -28 % |  |
| Ambos 2+ tarjetas: Sí | 1,95 | 50 % | 48 % | -3 % |  |
| Ambos 2+ tarjetas: No | 1,80 | 50 % | 52 % | -10 % |  |

## Límites
Una sola lectura de cuotas de Betano (1-dic ~21:55 Bogotá; archivo leído 2-dic 02:53 UTC); onces probables (Sofascore + Flashscore), no oficiales: releer ~1 h antes; tarjetas: Betano cuenta puntos (roja = 2) y la serie de la ficha solo trae amarillas (queda por debajo si hubo rojas); «entradas» de Sofascore no son idénticas a las de Betano; 1T/2T sin estadística por tiempo (solo modelo y mercado, sin «X de 10»); modelo de jugador inflado 7–26 pts (su p no se usa como argumento); los criterios de las fichas de estrategia son de tipsters sin resultados verificados; EV = p·cuota − 1 se informa, no manda; el colchón es informativo y no excluye ninguna línea.
