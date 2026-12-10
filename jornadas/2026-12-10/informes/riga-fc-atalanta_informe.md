# Riga FC - Atalanta
UEFA Conference League Conference League · 2026-12-10 12:45

**Tipo de partido:** Favorito claro · abierto · normal · **Favorito:** Atalanta · primer gol: local 30 %, visitante 66 %, nadie 4 % · gol del favorito antes del 35′: 45 %

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Hándicap y victoria de Atalanta, Goles de Atalanta (Más), Remates / tiros al arco de Atalanta, Tarjetas (Menos), Faltas (Menos).

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Hándicap y victoria de Atalanta | ✅ favorece | favorito claro: manda en el marcador y en el territorio |
| Goles de Atalanta (Más) | ✅ favorece | favorito claro contra rival que sufre |
| Remates / tiros al arco de Atalanta | ✅ favorece | el que domina remata más |
| Tarjetas (Menos) | ✅ favorece | árbitro sin dato; favorito claro: poca fricción y, si hay goleada, menos tarjetas |
| Faltas (Menos) | ✅ favorece | árbitro sin dato; favorito claro: poca fricción y, si hay goleada, menos tarjetas |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | si el favorito marca pronto, sus córners se apagan; si el rival forzara, suben |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 37 % |
| Favorito golpea temprano y gana | 16 % |
| Sorpresa: gana el no favorito | 14 % |
| Empate | 12 % |
| Favorito gana en partido trabado | 12 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.03 | 11.9 | 3.9 | 4.6 | 11.7 | 2.2 |
| visitante | 2.15 | 16.3 | 5.9 | 5.3 | 10.7 | 1.8 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.2 (3.2) · 1–5 | 1.0 (1.0) · 0–2 | 2.1 (2.1) · 0–4 | 1.4 (1.4) · 0–3 | 1.8 (1.8) · 0–3 |
| Córners | 9.9 (9.8) · 6–14 | 4.6 (4.6) · 2–8 | 5.3 (5.3) · 2–9 | 4.4 (4.7) · 2–7 | 5.5 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 4.0 (4.0) · 1–7 | 2.2 (2.2) · 1–4 | 1.8 (1.8) · 0–4 | 1.4 (1.4) · 0–3 | 2.6 · 1–5 |
| Remates | 28.4 (28.1) · 21–36 | 11.9 (11.9) · 7–17 | 16.4 (16.3) · 10–23 | 12.7 · 8–18 | 15.6 · 10–21 |
| Tiros al arco | 9.8 (9.8) · 6–14 | 3.9 (3.9) · 1–7 | 5.9 (5.9) · 3–9 | 4.4 (4.5) · 2–7 | 5.4 · 2–9 |
| Faltas | 22.4 (22.3) · 16–29 | 11.7 (11.7) · 7–16 | 10.7 (10.7) · 7–15 | 10.0 · 6–14 | 12.3 · 8–17 |
| Fueras de lugar | 3.4 (3.3) · 1–6 | 1.8 (1.8) · 0–4 | 1.6 (1.6) · 0–3 | 1.5 (1.8) · 0–3 | 1.9 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.2 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 40.0 · 29–52 | 19.9 · 12–28 | 20.1 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.8 · 1–7 | 2.8 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.25 | 79 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (60 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.65 | 58 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa |
| Resultado y hándicap | Hándicap Atalanta -0.25 | 1.39 | 71 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad · asiática: devuelve 10 % · ★ enfoque a favor |
| Córners | Córners Más 7.0 | 1.27 | 81 % | 69 % | Partido abierto (ambos marcan y 3+ goles) (77 %) | Favorito golpea temprano y gana (69 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.26 | 77 % | 77 % | Favorito golpea temprano y gana (84 %) | Expulsión antes del 70′ (39 %) | Alta probabilidad · ★ enfoque a favor |
| Faltas | Faltas Menos 22.5 | 1.78 | 53 % | 53 % | Empate (54 %) | Expulsión antes del 70′ (50 %) | Cara · ★ enfoque a favor |
| Remates | Remates Más 26.5 | 1.57 | 61 % | 51 % | Partido abierto (ambos marcan y 3+ goles) (71 %) | Favorito golpea temprano y gana (51 %) | Justa |
| Tiros al arco | Tiros al arco Riga FC Más 2.5 | 1.30 | 73 % | 51 % | Sorpresa: gana el no favorito (92 %) | Favorito gana en partido trabado (50 %) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar | Fueras de lugar 1.er tiempo Menos 1.5 | 1.87 | 54 % | 50 % | Favorito gana en partido trabado (57 %) | Favorito golpea temprano y gana (50 %) | Justa |
| Jugadores | Maksims Tonisevs anota o asiste | 5.50 | 17 % | 0 % | Sorpresa: gana el no favorito (34 %) | Favorito golpea temprano y gana (0 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 81 % | -0 pts | +3 % | 69 % | +0.9 | 1.27 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Goles Menos 4.5 | 1.25 | 79 % | 78 % | 78 % | +0 pts | -2 % | 79 % | +0.7 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.28 | 77 % | 76 % | 77 % | +1 pts | -1 % | 72 % | +0.8 | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 77 % | 75 % | 77 % | -0 pts | +9 % | 67 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Ambos 1+ tarjetas: Sí | 1.28 | 77 % | 76 % | 77 % | +0 pts | -2 % | 71 % | — | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Tarjetas Menos 5.5 | 1.26 | 77 % | 77 % | 77 % | -0 pts | -3 % | 77 % | +0.7 | 1.34 | Expulsión antes del 70′ | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 12.0 | 1.33 | 76 % | 76 % | 77 % | -0 pts | +1 % | 67 % | +0.6 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 77 % | -1 pts | +6 % | 62 % | +0.7 | 1.35 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 7.5 | 1.27 | 76 % | 76 % | 76 % | -0 pts | -4 % | 71 % | +0.7 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.30 | 75 % | 75 % | 75 % | -0 pts | -2 % | 75 % | +0.8 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners Atalanta Más 3.5 | 1.28 | 74 % | 76 % | 74 % | -0 pts | -5 % | 67 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Goles 2.º tiempo Menos 2.5 | 1.33 | 74 % | 73 % | 74 % | -0 pts | -2 % | 74 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Más 2.5 | 1.33 | 73 % | 73 % | 73 % | +1 pts | -2 % | 64 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Tarjetas Atalanta Menos 2.5 | 1.32 | 73 % | 73 % | 73 % | -1 pts | -4 % | 73 % | +0.5 | 1.41 | Expulsión antes del 70′ | Alta probabilidad · ★ enfoque a favor |
| Tiros al arco Riga FC Más 2.5 | 1.30 | 73 % | 74 % | 73 % | -0 pts | -5 % | 51 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas 1.er tiempo Más 0.5 | 1.35 | 73 % | 71 % | 72 % | +1 pts | -2 % | 70 % | +0.7 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Riga FC Menos 1.5 | 1.33 | 72 % | 73 % | 72 % | +0 pts | -4 % | 72 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 2.º tiempo Menos 6.5 | 1.29 | 72 % | 75 % | 72 % | -1 pts | -8 % | 69 % | +0.4 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Atalanta Menos 6.5 | 1.33 | 71 % | 73 % | 71 % | -0 pts | -5 % | 63 % | +0.4 | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.0 | 1.47 | 71 % | 70 % | 71 % | +0 pts | +4 % | 58 % | +0.6 | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.5 | 1.33 | 71 % | 73 % | 71 % | -1 pts | -6 % | 69 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Atalanta -0.25 | 1.39 | 71 % | 71 % | 71 % | -0 pts | -2 % | 71 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 10 % · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.75 | 1.40 | 70 % | 70 % | 71 % | -0 pts | -2 % | 70 % | +0.6 | 1.47 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Antonijs Cernomordijs faltas cometidas 1+ | 1.25 | 70 % | 71 % | 70 % | -0 pts | -12 % | 68 % | — | 1.47 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Davide Zappacosta remates 1+ | 1.27 | 69 % | 70 % | 69 % | +1 pts | -12 % | 66 % | — | 1.48 | Empate | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.85 | 41 % | 39 % | 40 % | +1 pts | +17 % | 32 % | -0.2 | 2.56 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.87 | 61 % | 59 % | 61 % | +0 pts | +14 % | 51 % | +0.3 | 1.70 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Menos 3.0 | 4.90 | 23 % | 22 % | 22 % | +1 pts | +10 % | 18 % | -0.7 | 4.87 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 77 % | 75 % | 77 % | -0 pts | +9 % | 67 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Más 10.0 | 2.37 | 45 % | 45 % | 45 % | +0 pts | +7 % | 36 % | -0.0 | 2.32 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.87 | 57 % | 59 % | 57 % | -1 pts | +6 % | 44 % | +0.2 | 1.82 | Empate | Valor · asiática: devuelve 19 % |
| Córners Más 9.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +6 % | 46 % | +0.3 | 1.78 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 77 % | -1 pts | +6 % | 62 % | +0.7 | 1.35 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Menos 10.0 | 1.93 | 54 % | 55 % | 54 % | -0 pts | +5 % | 45 % | +0.0 | 1.91 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.47 | 71 % | 70 % | 71 % | +0 pts | +4 % | 58 % | +0.6 | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 7.0 | 1.19 | 88 % | 85 % | 87 % | +0 pts | +4 % | 80 % | +1.2 | 1.18 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 2.0 | 1.15 | 90 % | 89 % | 90 % | -0 pts | +3 % | 78 % | +1.1 | 1.15 | Empate | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 81 % | -0 pts | +3 % | 69 % | +0.9 | 1.27 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 9 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.3 % de la banca; Córners 1.er tiempo Menos 5.0 4.0 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 5.5 % de la banca; Córners Más 10.0 1.2 % de la banca; Córners 1.er tiempo Más 4.0 1.8 % de la banca; Córners Más 9.0 1.9 % de la banca; Córners 1.er tiempo Más 3.0 3.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas 1.er tiempo Más 0.5 | 62 % | 63 % | 58 % | 1.62 | 1.67 | 1.11 | 7 % | Expulsión antes del 70′ | 57 % |
| Ambos 1+ tarjetas: Sí + Tarjetas Atalanta Más 0.5 + Goles 2.º tiempo Menos 2.5 | 57 % | 58 % | 53 % | 1.77 | 1.82 | 1.19 | 9 % | Empate | 41 % |
| Goles Riga FC Menos 2.5 + Atalanta o empate + Tiros al arco Riga FC Menos 4.5 | 57 % | 58 % | 53 % | 1.74 | 1.79 | 1.15 | 8 % | Favorito gana en partido trabado | 0 % |
| Goles Riga FC Menos 2.5 + Córners Menos 15.5 + Tiros al arco Riga FC Menos 4.5 | 61 % | 60 % | 56 % | 1.64 | 1.69 | 1.07 | 7 % | Favorito gana en partido trabado | 35 % |
| Córners 2.º tiempo Más 2.5 + Hándicap Riga FC +4 + Goles 2.º tiempo Menos 2.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.03 | 6 % | Empate | 46 % |
| Goles Más 0.5 + Córners 2.º tiempo Más 2.5 + Tarjetas 1.er tiempo Más 0.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Expulsión antes del 70′ | 46 % |
| Hándicap Riga FC +4 + Atalanta o empate + Tarjetas Riga FC Menos 3.5 | 62 % | 63 % | 58 % | 1.62 | 1.66 | 0.98 | 6 % | Empate | 0 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.