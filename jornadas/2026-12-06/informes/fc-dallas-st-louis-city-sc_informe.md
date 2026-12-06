# FC Dallas - St. Louis City SC
EE. UU. MLS · 2026-12-06 15:30

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** FC Dallas · primer gol: local 57 %, visitante 38 %, nadie 5 % · gol del favorito antes del 35′: 38 %

**Base de la liga:** Estados Unidos MLS · 2.97 goles/partido, Más 2.5 59 %, ambos marcan 60 % (1159 partidos ago-2022/nov-2026)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | FC Dallas favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 32 % |
| Sorpresa: gana el no favorito | 22 % |
| Empate | 15 % |
| Favorito golpea temprano y gana | 11 % |
| Expulsión antes del 70′ | 11 % |
| Favorito gana en partido trabado | 10 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.76 | 15.4 | 5.4 | 5.2 | 12.1 | 2.2 |
| visitante | 1.20 | 11.9 | 4.3 | 5.2 | 12.1 | 2.6 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (3.0) · 1–5 | 1.7 (1.8) · 0–3 | 1.2 (1.2) · 0–3 | 1.3 (1.3) · 0–3 | 1.6 (1.8) · 0–3 |
| Córners | 10.3 (10.4) · 6–15 | 5.1 · 2–9 | 5.2 · 2–9 | 4.6 (5.0) · 2–8 | 5.7 (5.4) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.7 (4.5) · 2–8 | 2.2 (2.1) · 0–4 | 2.5 (2.4) · 1–5 | 1.6 (1.6) · 0–3 | 3.1 · 1–6 |
| Remates | 27.3 (27.2) · 20–35 | 15.2 (15.4) · 9–22 | 12.0 (11.9) · 7–17 | 12.3 · 8–17 | 15.0 · 10–20 |
| Tiros al arco | 9.6 (9.7) · 6–14 | 5.2 (5.4) · 2–9 | 4.4 (4.3) · 2–7 | 4.3 · 2–7 | 5.3 · 2–8 |
| Faltas | 24.2 · 18–31 | 12.1 · 8–17 | 12.1 · 8–17 | 10.8 · 7–15 | 13.4 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.9 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.1 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 13–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.2 · 1–6 | 3.5 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.31 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.35 | 40 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Cara |
| Resultado y hándicap | Hándicap FC Dallas +1 | 1.29 | 75 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 77 % | Favorito gana en partido trabado (79 %) | Partido abierto (ambos marcan y 3+ goles) (77 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Más 3.5 | 1.52 | 66 % | 63 % | Expulsión antes del 70′ (95 %) | Favorito golpea temprano y gana (57 %) | Alta probabilidad |
| Remates | Remates St. Louis City SC Más 9.5 | 1.30 | 73 % | 67 % | Partido abierto (ambos marcan y 3+ goles) (80 %) | Favorito gana en partido trabado (60 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Menos 11.5 | 1.32 | 74 % | 58 % | Empate (88 %) | Partido abierto (ambos marcan y 3+ goles) (58 %) | Alta probabilidad |
| Quién saca más | Más corners: St. Louis City SC | 2.45 | 42 % | 34 % | Favorito golpea temprano y gana (53 %) | Sorpresa: gana el no favorito (34 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 82 % | 85 % | +0 pts | +7 % | 77 % | +1.1 | 1.21 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 13.0 | 1.27 | 80 % | 79 % | 80 % | +0 pts | +2 % | 72 % | +0.8 | 1.28 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | -0 pts | +5 % | 67 % | +0.7 | 1.29 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Menos 6.5 | 1.26 | 79 % | 77 % | 79 % | +0 pts | -1 % | 78 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.31 | 76 % | 74 % | 76 % | +1 pts | +0 % | 76 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +3 % | 68 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Menos 12.5 | 1.27 | 76 % | 76 % | 75 % | +0 pts | -4 % | 74 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Hándicap FC Dallas +1 | 1.29 | 75 % | 75 % | 75 % | -0 pts | -3 % | 75 % | — | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| FC Dallas o empate | 1.29 | 75 % | 75 % | 75 % | -0 pts | -3 % | 75 % | — | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| No hay empate | 1.27 | 75 % | 75 % | 75 % | +0 pts | -5 % | 75 % | — | 1.37 | Empate | Alta probabilidad |
| Goles FC Dallas Menos 2.5 | 1.33 | 74 % | 73 % | 74 % | +0 pts | -1 % | 74 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Menos 11.5 | 1.32 | 74 % | 73 % | 73 % | +1 pts | -3 % | 58 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Más 23.5 | 1.28 | 74 % | 76 % | 75 % | -1 pts | -6 % | 65 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Más 7.5 | 1.29 | 73 % | 75 % | 75 % | -1 pts | -5 % | 56 % | +0.7 | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Hándicap St. Louis City SC +2 | 1.33 | 73 % | 73 % | 74 % | -1 pts | -2 % | 73 % | — | 1.40 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Menos 30.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 63 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 73 % | 70 % | 73 % | +0 pts | +12 % | 64 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Remates St. Louis City SC Más 9.5 | 1.30 | 73 % | 74 % | 72 % | +1 pts | -5 % | 67 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.5 | 1.34 | 72 % | 72 % | 73 % | -1 pts | -3 % | 72 % | +0.7 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Tiros al arco St. Louis City SC Menos 5.5 | 1.32 | 72 % | 73 % | 73 % | -0 pts | -5 % | 56 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates FC Dallas Menos 17.5 | 1.34 | 72 % | 72 % | 70 % | +2 pts | -3 % | 66 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco FC Dallas Menos 6.5 | 1.36 | 72 % | 71 % | 71 % | +1 pts | -2 % | 58 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates FC Dallas Más 12.5 | 1.28 | 72 % | 76 % | 74 % | -2 pts | -8 % | 65 % | +0.6 | 1.43 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Hándicap FC Dallas +0.25 | 1.37 | 72 % | 72 % | 72 % | -0 pts | -2 % | 72 % | — | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 13 % |
| Goles Menos 3.75 | 1.40 | 72 % | 70 % | 70 % | +1 pts | +0 % | 72 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 3.25 | 36 % | 34 % | 36 % | +0 pts | +17 % | 30 % | -0.3 | 2.94 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 2.07 | 56 % | 53 % | 56 % | +0 pts | +16 % | 47 % | +0.2 | 1.85 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 73 % | 70 % | 73 % | +0 pts | +12 % | 64 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 82 % | 85 % | +0 pts | +7 % | 77 % | +1.1 | 1.21 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +7 % | 40 % | -0.1 | 2.20 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.70 | 62 % | 64 % | 62 % | -0 pts | +6 % | 49 % | +0.3 | 1.66 | Expulsión antes del 70′ | Valor · asiática: devuelve 18 % |
| Córners Menos 11.0 | 1.75 | 60 % | 60 % | 60 % | -0 pts | +5 % | 52 % | +0.2 | 1.72 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 2.02 | 52 % | 52 % | 52 % | -0 pts | +5 % | 46 % | +0.1 | 2.00 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | -0 pts | +5 % | 67 % | +0.7 | 1.29 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +3 % | 68 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.60 | 65 % | 65 % | 65 % | -0 pts | +3 % | 58 % | +0.4 | 1.60 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.45 | 71 % | 71 % | 71 % | +0 pts | +3 % | 62 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 1.9 % de la banca; Córners 1.er tiempo Menos 5.0 3.8 % de la banca; Córners 1.er tiempo Menos 6.0 5.6 % de la banca; Córners 1.er tiempo Menos 7.0 6.7 % de la banca; Córners Menos 10.0 1.3 % de la banca; Córners 1.er tiempo Más 4.0 2.0 % de la banca; Córners Menos 11.0 1.7 % de la banca; Córners Más 10.0 1.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 + Goles 1.er tiempo Menos 3.5 | 61 % | 62 % | 56 % | 1.65 | 1.70 | 1.15 | 8 % | Expulsión antes del 70′ | 55 % |
| Ambos 1+ tarjetas: Sí + Tarjetas FC Dallas Más 1.5 | 60 % | 62 % | 56 % | 1.66 | 1.71 | 1.13 | 8 % | Expulsión antes del 70′ | 58 % |
| Hándicap St. Louis City SC +3 + Goles St. Louis City SC Menos 2.5 + FC Dallas o empate | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.04 | 7 % | Empate | 0 % |
| Goles Menos 4.5 + Córners 2.º tiempo Más 3.5 + Tiros al arco Menos 13.5 | 61 % | 62 % | 57 % | 1.65 | 1.70 | 1.04 | 7 % | Empate | 47 % |
| Goles Menos 4.5 + Córners 2.º tiempo Más 3.5 + Tiros al arco FC Dallas Menos 8.5 | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.03 | 7 % | Empate | 48 % |
| Tarjetas Más 3.5 + Hándicap St. Louis City SC +3 + Goles FC Dallas Menos 3.5 | 58 % | 60 % | 53 % | 1.73 | 1.78 | 1.09 | 8 % | Expulsión antes del 70′ | 52 % |
| Tiros al arco Menos 13.5 + Córners Más 5.5 + FC Dallas o empate | 62 % | 62 % | 58 % | 1.61 | 1.65 | 1.0 | 6 % | Empate | 0 % |
| Tarjetas FC Dallas Más 1.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Expulsión antes del 70′ | 57 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.