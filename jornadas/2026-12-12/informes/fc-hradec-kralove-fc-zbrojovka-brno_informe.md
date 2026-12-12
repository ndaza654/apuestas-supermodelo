# FC Hradec Kralove - FC Zbrojovka Brno
República Checa 1. liga · 2026-12-12 12:00

**Tipo de partido:** Favorito leve · medio · normal · **Favorito:** FC Hradec Kralove · primer gol: local 57 %, visitante 37 %, nadie 7 % · gol del favorito antes del 35′: 36 %

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: ningún mercado destaca por contexto.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido | ➖ neutro | ni muchos ni pocos goles esperados |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Resultado / hándicap | ➖ neutro | FC Hradec Kralove favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 28 % |
| Sorpresa: gana el no favorito | 21 % |
| Empate | 18 % |
| Favorito golpea temprano y gana | 12 % |
| Favorito gana en partido trabado | 12 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.65 | 15.0 | 5.1 | 5.3 | 11.3 | 1.8 |
| visitante | 1.08 | 10.9 | 3.7 | 5.3 | 12.9 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.7 (2.7) · 1–5 | 1.6 (1.6) · 0–3 | 1.1 (1.1) · 0–2 | 1.2 (1.2) · 0–3 | 1.5 (1.5) · 0–3 |
| Córners | 10.6 (10.7) · 6–15 | 5.3 · 2–9 | 5.3 · 2–9 | 4.8 (5.2) · 2–8 | 5.8 (5.6) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.1 (4.0) · 1–7 | 1.8 (1.8) · 0–4 | 2.2 (2.2) · 1–4 | 1.4 (1.4) · 0–3 | 2.7 · 1–5 |
| Remates | 25.9 (25.8) · 19–33 | 14.9 (15.0) · 9–21 | 11.0 (10.9) · 6–16 | 11.7 · 7–16 | 14.3 · 9–20 |
| Tiros al arco | 8.8 (8.8) · 5–13 | 5.1 (5.1) · 2–8 | 3.7 (3.7) · 1–6 | 4.0 · 2–7 | 4.8 · 2–8 |
| Faltas | 24.2 (24.1) · 18–31 | 11.2 (11.3) · 7–16 | 13.0 (12.9) · 8–18 | 10.8 · 7–15 | 13.4 · 9–18 |
| Fueras de lugar | 3.1 (3.0) · 1–6 | 1.8 (1.8) · 0–4 | 1.3 (1.3) · 0–3 | 1.4 · 0–3 | 1.7 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 13–28 | 20.0 · 13–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.6 · 1–5 | 3.5 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles FC Hradec Kralove Menos 2.5 | 1.25 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (53 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.70 | 55 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Resultado y hándicap | Hándicap FC Hradec Kralove +1 | 1.27 | 76 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.29 | 83 % | 74 % | Favorito gana en partido trabado (78 %) | Partido abierto (ambos marcan y 3+ goles) (74 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.26 | 77 % | 78 % | Favorito golpea temprano y gana (83 %) | Expulsión antes del 70′ (40 %) | Alta probabilidad |
| Faltas | Faltas FC Hradec Kralove Menos 11.5 | 1.72 | 55 % | 53 % | Sorpresa: gana el no favorito (57 %) | Expulsión antes del 70′ (52 %) | Cara |
| Remates | Remates FC Zbrojovka Brno Más 8.5 | 1.28 | 74 % | 69 % | Partido abierto (ambos marcan y 3+ goles) (82 %) | Favorito gana en partido trabado (64 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Más 6.5 | 1.25 | 77 % | 61 % | Partido abierto (ambos marcan y 3+ goles) (93 %) | Empate (61 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar FC Hradec Kralove Menos 2.5 | 1.29 | 74 % | 72 % | Favorito gana en partido trabado (76 %) | Sorpresa: gana el no favorito (72 %) | Alta probabilidad |
| Jugadores | Filip Mielke anota o asiste | 7.50 | 16 % | 8 % | Partido abierto (ambos marcan y 3+ goles) (25 %) | Sorpresa: gana el no favorito (8 %) | Valor frágil (depende de un guion) |
| Quién saca más | Más corners: FC Zbrojovka Brno | 2.75 | 38 % | 32 % | Favorito golpea temprano y gana (47 %) | Sorpresa: gana el no favorito (32 %) | Valor |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.29 | 83 % | 80 % | 83 % | +0 pts | +7 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.27 | 82 % | 82 % | 82 % | +0 pts | +4 % | 69 % | +0.8 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Más 8.0 | 1.30 | 79 % | 78 % | 79 % | +0 pts | +2 % | 70 % | +0.8 | 1.31 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 10 % |
| Goles FC Hradec Kralove Menos 2.5 | 1.25 | 78 % | 78 % | 78 % | +0 pts | -2 % | 78 % | +0.7 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 13.0 | 1.31 | 78 % | 77 % | 78 % | +0 pts | +2 % | 69 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.5 | 1.29 | 77 % | 75 % | 77 % | +0 pts | -1 % | 75 % | +0.8 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Ambos 1+ tarjetas: Sí | 1.28 | 77 % | 76 % | 77 % | +0 pts | -2 % | 74 % | — | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Más 6.5 | 1.25 | 77 % | 78 % | 77 % | +0 pts | -4 % | 61 % | +0.7 | 1.34 | Empate | Alta probabilidad |
| Tarjetas Menos 5.5 | 1.26 | 77 % | 77 % | 77 % | +0 pts | -3 % | 78 % | +0.6 | 1.34 | Expulsión antes del 70′ | Alta probabilidad |
| Hándicap FC Hradec Kralove +1 | 1.27 | 76 % | 77 % | 76 % | +0 pts | -3 % | 76 % | — | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| FC Hradec Kralove o empate | 1.27 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | — | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Menos 29.5 | 1.25 | 76 % | 78 % | 76 % | +0 pts | -5 % | 65 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles Más 1.5 | 1.29 | 75 % | 76 % | 75 % | +0 pts | -3 % | 75 % | +0.7 | 1.37 | Favorito gana en partido trabado | Alta probabilidad |
| Hándicap FC Zbrojovka Brno +2 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | — | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco FC Hradec Kralove Menos 6.5 | 1.29 | 75 % | 75 % | 75 % | +0 pts | -4 % | 60 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates FC Hradec Kralove Menos 17.5 | 1.27 | 74 % | 76 % | 74 % | +0 pts | -5 % | 68 % | +0.5 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar FC Hradec Kralove Menos 2.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -4 % | 72 % | +0.5 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates FC Zbrojovka Brno Más 8.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 69 % | +0.6 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| No hay empate | 1.29 | 73 % | 73 % | 73 % | +0 pts | -5 % | 73 % | — | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco FC Hradec Kralove Más 3.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -5 % | 57 % | +0.6 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Más 2.5 | 1.33 | 73 % | 73 % | 73 % | +0 pts | -3 % | 66 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 12.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 70 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.27 | 73 % | 76 % | 73 % | +0 pts | -7 % | 71 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Menos 10.5 | 1.32 | 73 % | 73 % | 73 % | +0 pts | -4 % | 55 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 72 % | +0.6 | 1.41 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jakub Klima anota o asiste | 10.50 | 12 % | 8 % | 12 % | +0 pts | +30 % | 0 % | — | 9.66 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Eric Hunal anota o asiste | 10.00 | 13 % | 9 % | 13 % | +0 pts | +27 % | 0 % | — | 9.36 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Kaká anota o asiste | 10.00 | 12 % | 9 % | 12 % | +0 pts | +23 % | 0 % | — | 9.70 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Petr Mares anota o asiste | 7.90 | 15 % | 11 % | 15 % | +0 pts | +21 % | 0 % | — | 7.51 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Filip Mielke anota o asiste | 7.50 | 16 % | 12 % | 16 % | +0 pts | +20 % | 8 % | — | 7.16 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Frantisek Cech anota o asiste | 6.90 | 17 % | 13 % | 17 % | +0 pts | +17 % | 8 % | — | 6.66 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 5.0 | 2.20 | 53 % | 50 % | 53 % | +0 pts | +17 % | 43 % | +0.1 | 1.96 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 4.0 | 3.50 | 33 % | 31 % | 33 % | +0 pts | +16 % | 26 % | -0.3 | 3.20 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 19 % |
| Filip Vedral anota o asiste | 7.50 | 15 % | 12 % | 15 % | +0 pts | +16 % | 0 % | — | 7.43 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Viktor Zentrich anota o asiste | 7.30 | 16 % | 12 % | 16 % | +0 pts | +16 % | 7 % | — | 7.21 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 71 % | 67 % | 71 % | +0 pts | +13 % | 60 % | +0.5 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 7.0 | 1.29 | 83 % | 80 % | 83 % | +0 pts | +7 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.42 | 44 % | 43 % | 44 % | +0 pts | +6 % | 36 % | -0.2 | 2.38 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.87 | 57 % | 56 % | 57 % | +0 pts | +6 % | 48 % | +0.1 | 1.83 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Más corners: FC Zbrojovka Brno | 2.75 | 38 % | 31 % | 38 % | +0 pts | +6 % | 32 % | — | 2.74 | Sorpresa: gana el no favorito | Valor |
| Córners 1.er tiempo Más 4.0 | 1.62 | 65 % | 67 % | 65 % | +0 pts | +5 % | 51 % | +0.3 | 1.59 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Más 3.0 | 1.27 | 82 % | 82 % | 82 % | +0 pts | +4 % | 69 % | +0.8 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Menos 12.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 59 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +3 % | 59 % | +0.5 | 1.52 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 8.0 | 1.14 | 90 % | 88 % | 90 % | +0 pts | +3 % | 84 % | +1.4 | 1.14 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Jakub Klima anota o asiste 0.8 % de la banca; Eric Hunal anota o asiste 0.7 % de la banca; Kaká anota o asiste 0.6 % de la banca; Petr Mares anota o asiste 0.8 % de la banca; Filip Mielke anota o asiste 0.8 % de la banca; Frantisek Cech anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 5.0 3.5 % de la banca; Córners 1.er tiempo Menos 4.0 1.6 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap FC Zbrojovka Brno +3 + Ambos 1+ tarjetas: Sí + Goles 1.er tiempo Menos 2.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.03 | 7 % | Empate | 51 % |
| Tarjetas Menos 6.5 + Tiros al arco FC Zbrojovka Brno Menos 6.5 + FC Hradec Kralove o empate | 62 % | 61 % | 58 % | 1.61 | 1.66 | 1.03 | 7 % | Favorito golpea temprano y gana | 0 % |
| Ambos 1+ tarjetas: Sí + Goles 1.er tiempo Menos 2.5 + Tiros al arco FC Zbrojovka Brno Menos 6.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.02 | 7 % | Favorito gana en partido trabado | 51 % |
| Hándicap FC Zbrojovka Brno +3 + Goles FC Hradec Kralove Menos 3.5 + Córners FC Zbrojovka Brno Más 3.5 | 61 % | 64 % | 56 % | 1.65 | 1.70 | 1.04 | 10 % | Empate | 49 % |
| Goles Menos 5.5 + Córners FC Zbrojovka Brno Más 3.5 + Tiros al arco FC Hradec Kralove Menos 8.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.02 | 9 % | Favorito golpea temprano y gana | 56 % |
| Goles 2.º tiempo Menos 2.5 + FC Hradec Kralove o empate | 62 % | 62 % | 58 % | 1.62 | 1.67 | 1.0 | 6 % | Empate | 0 % |
| Córners 1.er tiempo Menos 5.5 + Tiros al arco Menos 13.5 | 59 % | 61 % | 54 % | 1.70 | 1.75 | 1.01 | 6 % | Favorito gana en partido trabado | 52 % |
| Córners 1.er tiempo Menos 5.5 + Goles Menos 5.5 | 59 % | 62 % | 54 % | 1.69 | 1.74 | 1.0 | 6 % | Favorito gana en partido trabado | 52 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.