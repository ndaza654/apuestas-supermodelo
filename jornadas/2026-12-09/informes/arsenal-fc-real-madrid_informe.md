# Arsenal FC - Real Madrid
Champions League Champions League · 2026-12-09 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Arsenal FC · primer gol: local 53 %, visitante 42 %, nadie 5 % · gol del favorito antes del 35′: 35 %

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Arsenal FC favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 32 % |
| Sorpresa: gana el no favorito | 27 % |
| Empate | 14 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 9 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.69 | 16.1 | 5.8 | 5.4 | 11.2 | 1.8 |
| visitante | 1.39 | 13.5 | 4.8 | 4.6 | 12.2 | 2.6 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.0 (3.2) · 1–5 | 1.7 (1.7) · 0–3 | 1.4 (1.4) · 0–3 | 1.3 (1.4) · 0–3 | 1.7 (1.8) · 0–3 |
| Córners | 10.0 (9.9) · 6–14 | 5.4 (5.4) · 2–9 | 4.6 (4.6) · 2–8 | 4.4 (4.8) · 2–7 | 5.5 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 (4.2) · 2–8 | 1.8 (1.8) · 0–4 | 2.6 (2.5) · 1–5 | 1.5 (1.4) · 0–3 | 3.0 · 1–5 |
| Remates | 29.5 (29.3) · 22–38 | 16.1 (16.1) · 10–23 | 13.4 (13.5) · 8–19 | 13.0 · 8–18 | 16.4 · 11–22 |
| Tiros al arco | 10.5 (10.5) · 6–15 | 5.8 (5.8) · 3–9 | 4.7 (4.8) · 2–8 | 4.7 (4.9) · 2–8 | 5.9 · 3–9 |
| Faltas | 23.3 (22.7) · 17–30 | 11.2 (10.9) · 7–16 | 12.2 (11.9) · 8–17 | 10.5 · 6–15 | 12.9 · 8–18 |
| Fueras de lugar | 3.8 (3.8) · 1–7 | 1.8 (1.8) · 0–4 | 2.0 (2.1) · 0–4 | 1.7 (2.0) · 0–3 | 2.1 · 0–4 |
| Saques de meta | 14.7 (14.6) · 9–21 | 6.9 (6.8) · 3–11 | 7.8 (7.8) · 4–13 | 6.6 (6.8) · 3–10 | 8.1 · 4–12 |
| Saques de banda | 40.0 · 29–52 | 19.8 · 12–28 | 20.1 · 12–28 | 17.8 · 12–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.4 · 1–6 | 4.1 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Arsenal FC Menos 2.5 | 1.29 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (49 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.52 | 62 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Real Madrid +2 | 1.27 | 78 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (28 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.44 | 78 % | 68 % | Favorito golpea temprano y gana (71 %) | Sorpresa: gana el no favorito (68 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.27 | 79 % | 77 % | Expulsión antes del 70′ (88 %) | Favorito golpea temprano y gana (77 %) | Alta probabilidad |
| Faltas | Faltas Más 22.5 | 1.85 | 55 % | 54 % | Expulsión antes del 70′ (61 %) | Favorito golpea temprano y gana (54 %) | Contexto a favor (+5 pts) |
| Remates | Remates Más 25.5 | 1.29 | 74 % | 67 % | Partido abierto (ambos marcan y 3+ goles) (83 %) | Favorito gana en partido trabado (64 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Arsenal FC Menos 7.5 | 1.25 | 76 % | 64 % | Sorpresa: gana el no favorito (86 %) | Partido abierto (ambos marcan y 3+ goles) (64 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Arsenal FC Menos 2.5 | 1.29 | 75 % | 73 % | Favorito golpea temprano y gana (77 %) | Sorpresa: gana el no favorito (73 %) | Alta probabilidad |
| Saques de meta | Saques de meta Real Madrid Menos 9.5 | 1.29 | 74 % | 68 % | Favorito golpea temprano y gana (83 %) | Expulsión antes del 70′ (67 %) | Alta probabilidad · cuota por debajo de la justa |
| Jugadores | Thibaut Courtois atajadas 3+ | 1.39 | 68 % | 68 % | Favorito gana en partido trabado (69 %) | Expulsión antes del 70′ (66 %) | Alta probabilidad · cuota por debajo de la justa |
| Quién saca más | Más tarjetas: Real Madrid | 1.72 | 56 % | 55 % | Expulsión antes del 70′ (59 %) | Favorito golpea temprano y gana (51 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí | 1.27 | 79 % | 76 % | 78 % | +2 pts | +1 % | 77 % | — | 1.30 | Favorito golpea temprano y gana | Alta probabilidad |
| Tarjetas Más 2.5 | 1.28 | 78 % | 76 % | 76 % | +2 pts | +0 % | 76 % | +0.8 | 1.31 | Favorito golpea temprano y gana | Alta probabilidad |
| Hándicap Real Madrid +2 | 1.27 | 78 % | 77 % | 78 % | -0 pts | -1 % | 78 % | — | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 78 % | 74 % | 76 % | +2 pts | +12 % | 68 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 2.º tiempo Más 3.5 | 1.27 | 77 % | 76 % | 78 % | -0 pts | -2 % | 78 % | +0.8 | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 78 % | -1 pts | +5 % | 62 % | +0.7 | 1.34 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Tiros al arco Arsenal FC Menos 7.5 | 1.25 | 76 % | 78 % | 77 % | -1 pts | -5 % | 64 % | +0.6 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.25 | 76 % | 76 % | 75 % | +1 pts | -5 % | 76 % | — | 1.35 | Empate | Alta probabilidad |
| Goles Arsenal FC Menos 2.5 | 1.29 | 76 % | 75 % | 75 % | +1 pts | -2 % | 76 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 12.0 | 1.36 | 76 % | 75 % | 75 % | +1 pts | +3 % | 68 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas 1.er tiempo Más 0.5 | 1.31 | 76 % | 74 % | 74 % | +1 pts | -1 % | 73 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad |
| Goles Real Madrid Más 0.5 | 1.27 | 75 % | 76 % | 77 % | -1 pts | -5 % | 75 % | +0.8 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Fueras de lugar Arsenal FC Menos 2.5 | 1.29 | 75 % | 75 % | 73 % | +2 pts | -3 % | 73 % | +0.5 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.32 | 75 % | 73 % | 74 % | +1 pts | -1 % | 75 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Real Madrid Menos 3.5 | 1.27 | 74 % | 76 % | 77 % | -2 pts | -6 % | 77 % | +0.5 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Real Madrid Más 1.5 | 1.36 | 74 % | 71 % | 72 % | +2 pts | +1 % | 72 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Más 25.5 | 1.29 | 74 % | 75 % | 74 % | -0 pts | -5 % | 67 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad |
| Saques de meta Real Madrid Menos 9.5 | 1.29 | 74 % | 75 % | 73 % | +1 pts | -5 % | 68 % | +0.5 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Arsenal FC Menos 8.5 | 1.27 | 74 % | 76 % | 74 % | -1 pts | -7 % | 70 % | +0.5 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Arsenal FC Menos 2.5 | 1.29 | 73 % | 75 % | 75 % | -2 pts | -5 % | 75 % | +0.5 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Arsenal FC Menos 18.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -6 % | 68 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Menos 12.5 | 1.30 | 73 % | 74 % | 74 % | -1 pts | -5 % | 60 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.29 | 73 % | 75 % | 75 % | -2 pts | -6 % | 73 % | +0.7 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Tiros al arco Más 8.5 | 1.34 | 72 % | 72 % | 71 % | +1 pts | -3 % | 57 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad |
| Remates Real Madrid Menos 15.5 | 1.32 | 72 % | 73 % | 72 % | -0 pts | -6 % | 65 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Faltas Más 22.5 | 1.85 | 55 % | 50 % | 51 % | +5 pts | +2 % | 54 % | +0.2 | 1.87 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.95 | 41 % | 37 % | 39 % | +2 pts | +20 % | 34 % | -0.2 | 2.58 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.91 | 61 % | 57 % | 59 % | +2 pts | +17 % | 52 % | +0.3 | 1.69 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 3.0 | 5.10 | 22 % | 21 % | 21 % | +1 pts | +12 % | 18 % | -0.7 | 5.00 | Favorito gana en partido trabado | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 78 % | 74 % | 76 % | +2 pts | +12 % | 68 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 9.0 | 2.65 | 41 % | 40 % | 39 % | +2 pts | +7 % | 34 % | -0.3 | 2.60 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 10.0 | 2.00 | 53 % | 53 % | 52 % | +1 pts | +7 % | 46 % | +0.0 | 1.94 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 88 % | 84 % | 87 % | +1 pts | +6 % | 81 % | +1.2 | 1.17 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 78 % | -1 pts | +5 % | 62 % | +0.7 | 1.34 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Menos 11.0 | 1.60 | 66 % | 65 % | 64 % | +1 pts | +5 % | 57 % | +0.3 | 1.57 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.82 | 57 % | 61 % | 59 % | -2 pts | +4 % | 46 % | +0.2 | 1.81 | Favorito golpea temprano y gana | Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.45 | 71 % | 72 % | 73 % | -1 pts | +4 % | 64 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.36 | 76 % | 75 % | 75 % | +1 pts | +3 % | 68 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.6 % de la banca; Córners 1.er tiempo Menos 5.0 4.6 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 6.6 % de la banca; Córners Menos 9.0 1.1 % de la banca; Córners Menos 10.0 1.7 % de la banca; Córners 1.er tiempo Menos 7.0 7.2 % de la banca; Córners 1.er tiempo Más 3.0 3.5 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Arsenal FC Más 0.5 + Goles 2.º tiempo Menos 2.5 | 59 % | 61 % | 55 % | 1.69 | 1.74 | 1.19 | 8 % | Empate | 42 % |
| Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 + Goles 1.er tiempo Menos 2.5 | 61 % | 62 % | 57 % | 1.64 | 1.69 | 1.15 | 8 % | Expulsión antes del 70′ | 51 % |
| Córners 1.er tiempo Menos 5.5 + Hándicap Real Madrid +3 + Goles Arsenal FC Menos 3.5 | 61 % | 64 % | 57 % | 1.63 | 1.68 | 1.05 | 8 % | Empate | 57 % |
| Hándicap Real Madrid +3 + Goles 2.º tiempo Menos 2.5 + Córners 2.º tiempo Más 2.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.02 | 7 % | Empate | 46 % |
| Goles Real Madrid Menos 3.5 + Córners 2.º tiempo Más 2.5 + Arsenal FC o empate | 61 % | 63 % | 57 % | 1.64 | 1.69 | 1.04 | 6 % | Empate | 0 % |
| Goles 1.er tiempo Menos 2.5 + Tarjetas 1.er tiempo Más 0.5 + Córners Menos 15.5 | 61 % | 61 % | 57 % | 1.63 | 1.68 | 1.0 | 6 % | Expulsión antes del 70′ | 50 % |
| Goles Real Madrid Menos 3.5 + Tarjetas Arsenal FC Más 0.5 + Arsenal FC o empate | 58 % | 59 % | 54 % | 1.73 | 1.78 | 1.04 | 7 % | Empate | 0 % |
| Córners 1.er tiempo Menos 5.5 + Tarjetas Más 2.5 | 55 % | 56 % | 51 % | 1.83 | 1.89 | 1.0 | 7 % | Expulsión antes del 70′ | 53 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.