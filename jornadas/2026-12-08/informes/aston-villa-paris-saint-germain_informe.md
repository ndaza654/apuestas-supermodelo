# Aston Villa - Paris Saint-Germain
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Favorito leve · abierto · limpio · **Favorito:** Paris Saint-Germain · primer gol: local 38 %, visitante 58 %, nadie 3 % · gol del favorito antes del 35′: 40 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Paris Saint-Germain favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 38 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 12 % |
| Favorito golpea temprano y gana | 10 % |
| Favorito gana en partido trabado | 8 % |
| Expulsión antes del 70′ | 8 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.41 | 13.1 | 4.5 | 4.3 | 10.5 | 1.9 |
| visitante | 1.99 | 16.7 | 6.1 | 5.3 | 10.1 | 1.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.4) · 1–6 | 1.4 (1.4) · 0–3 | 2.0 (2.0) · 0–4 | 1.5 (1.5) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 9.6 (9.6) · 6–14 | 4.3 (4.3) · 1–7 | 5.4 (5.3) · 2–9 | 4.3 (4.6) · 2–7 | 5.3 (5.0) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 3.2 (3.2) · 1–6 | 1.9 (1.9) · 0–4 | 1.4 (1.4) · 0–3 | 1.1 (1.1) · 0–3 | 2.1 · 0–4 |
| Remates | 29.7 (29.6) · 22–38 | 13.0 (13.1) · 8–19 | 16.7 (16.7) · 11–23 | 13.3 · 9–18 | 16.4 · 11–22 |
| Tiros al arco | 10.6 (10.6) · 6–15 | 4.5 (4.5) · 2–8 | 6.0 (6.1) · 3–10 | 4.8 (4.9) · 2–8 | 5.8 · 3–9 |
| Faltas | 20.7 (20.6) · 15–27 | 10.5 (10.5) · 6–15 | 10.1 (10.1) · 6–14 | 9.2 · 5–13 | 11.4 · 7–16 |
| Fueras de lugar | 4.3 (4.3) · 2–7 | 1.7 (1.7) · 0–4 | 2.7 (2.7) · 1–5 | 1.9 (2.2) · 0–4 | 2.4 · 0–5 |
| Saques de meta | 14.3 (14.2) · 8–21 | 7.9 (7.8) · 4–13 | 6.5 (6.4) · 3–11 | 6.4 (6.6) · 3–10 | 8.0 · 4–12 |
| Saques de banda | 30.8 (30.6) · 22–41 | 15.4 (15.3) · 9–22 | 15.4 (15.5) · 9–22 | 13.8 (16.2) · 8–19 | 17.0 · 11–24 |
| Atajadas del portero | — | 4.1 · 1–7 | 3.1 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.27 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (25 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.42 | 68 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.25 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 69 % | Favorito golpea temprano y gana (72 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Menos 4.5 | 1.27 | 77 % | 78 % | Favorito golpea temprano y gana (86 %) | Expulsión antes del 70′ (35 %) | Alta probabilidad |
| Faltas | Faltas Paris Saint-Germain Más 9.5 | 1.70 | 56 % | 53 % | Favorito gana en partido trabado (58 %) | Sorpresa: gana el no favorito (53 %) | Cara |
| Remates | Remates Paris Saint-Germain Menos 19.5 | 1.26 | 75 % | 71 % | Empate (83 %) | Partido abierto (ambos marcan y 3+ goles) (71 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Paris Saint-Germain Menos 7.5 | 1.32 | 73 % | 61 % | Empate (87 %) | Partido abierto (ambos marcan y 3+ goles) (61 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Aston Villa Menos 2.5 | 1.27 | 76 % | 75 % | Empate (78 %) | Favorito golpea temprano y gana (74 %) | Alta probabilidad |
| Saques de meta | Saques de meta Aston Villa Menos 8.5 | 1.52 | 62 % | 55 % | Favorito golpea temprano y gana (72 %) | Sorpresa: gana el no favorito (55 %) | Cara |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 2.00 | 57 % | 56 % | Favorito golpea temprano y gana (58 %) | Sorpresa: gana el no favorito (56 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Ian Maatsen anota o asiste | 4.90 | 19 % | 12 % | Sorpresa: gana el no favorito (33 %) | Favorito golpea temprano y gana (0 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | +0 pts | +4 % | 71 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Menos 12.0 | 1.29 | 79 % | 79 % | 79 % | +0 pts | +2 % | 71 % | +0.7 | 1.30 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +9 % | 69 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Goles 1.er tiempo Más 0.5 | 1.27 | 77 % | 77 % | 77 % | +0 pts | -2 % | 77 % | +0.8 | 1.34 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Tarjetas Menos 4.5 | 1.27 | 77 % | 76 % | 77 % | +0 pts | -3 % | 78 % | +0.7 | 1.34 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Aston Villa Más 0.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Fueras de lugar Aston Villa Menos 2.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -3 % | 75 % | +0.6 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| No hay empate | 1.25 | 76 % | 76 % | 76 % | +0 pts | -5 % | 76 % | — | 1.36 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 33.5 | 1.25 | 76 % | 78 % | 76 % | +0 pts | -5 % | 69 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 25.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -4 % | 63 % | +0.7 | 1.37 | Empate | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | +0 pts | +7 % | 61 % | +0.6 | 1.37 | Empate | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Paris Saint-Germain Más 3.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 74 % | +0.7 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates Aston Villa Menos 15.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 71 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Más 3.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.8 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Paris Saint-Germain Menos 19.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 71 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Paris Saint-Germain Más 0.5 | 1.30 | 75 % | 74 % | 75 % | +0 pts | -3 % | 72 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Menos 4.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Paris Saint-Germain o empate | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Ambos 2+ tarjetas: No | 1.30 | 75 % | 74 % | 75 % | +0 pts | -3 % | 73 % | — | 1.38 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Paris Saint-Germain Más 13.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -6 % | 65 % | +0.6 | 1.38 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Paris Saint-Germain +1 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 74 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 2.º tiempo Menos 6.5 | 1.26 | 74 % | 77 % | 74 % | +0 pts | -6 % | 72 % | +0.5 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -5 % | 72 % | +0.6 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 7.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 72 % | +0.7 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad |
| Saques de meta Paris Saint-Germain Más 4.5 | 1.27 | 74 % | 76 % | 74 % | +0 pts | -6 % | 70 % | +0.6 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.72 | 43 % | 41 % | 43 % | +0 pts | +16 % | 35 % | -0.2 | 2.46 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.82 | 63 % | 60 % | 63 % | +0 pts | +14 % | 53 % | +0.3 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 15.5 | 2.00 | 57 % | 46 % | 57 % | +0 pts | +14 % | 56 % | +0.4 | 1.82 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 4.75 | 23 % | 23 % | 23 % | +0 pts | +11 % | 19 % | -0.6 | 4.70 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +9 % | 69 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | +0 pts | +7 % | 61 % | +0.6 | 1.37 | Empate | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Más 4.0 | 1.93 | 55 % | 57 % | 55 % | +0 pts | +6 % | 43 % | +0.2 | 1.88 | Favorito golpea temprano y gana | Valor · asiática: devuelve 19 % |
| Córners Más 10.0 | 2.55 | 42 % | 41 % | 42 % | +0 pts | +6 % | 37 % | -0.1 | 2.52 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.93 | 55 % | 55 % | 55 % | +0 pts | +6 % | 47 % | +0.2 | 1.88 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.55 | 68 % | 68 % | 68 % | +0 pts | +6 % | 60 % | +0.5 | 1.51 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 10.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +5 % | 49 % | +0.1 | 1.80 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 12 % |
| Córners Menos 9.0 | 2.37 | 44 % | 45 % | 44 % | +0 pts | +5 % | 37 % | -0.2 | 2.37 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.16 | 89 % | 88 % | 89 % | +0 pts | +4 % | 77 % | +1.1 | 1.15 | Empate | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | +0 pts | +4 % | 71 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 7.0 | 1.17 | 88 % | 86 % | 88 % | +0 pts | +3 % | 82 % | +1.2 | 1.17 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 7 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.4 % de la banca; Córners 1.er tiempo Menos 5.0 4.4 % de la banca; Saques de banda 1.er tiempo Menos 15.5 3.4 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 5.9 % de la banca; Córners 1.er tiempo Más 3.0 4.0 % de la banca; Córners 1.er tiempo Más 4.0 1.7 % de la banca; Córners Más 10.0 1.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Paris Saint-Germain +2 + Goles Aston Villa Menos 3.5 + Tarjetas 1.er tiempo Menos 1.5 | 61 % | 63 % | 56 % | 1.65 | 1.69 | 1.03 | 7 % | Favorito golpea temprano y gana | 43 % |
| Córners Más 4.5 + Tarjetas 1.er tiempo Menos 1.5 + Tiros al arco Aston Villa Más 1.5 | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.01 | 6 % | Sorpresa: gana el no favorito | 62 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Tarjetas Más 0.5 | 62 % | 66 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Expulsión antes del 70′ | 62 % |
| Córners 1.er tiempo Menos 8.5 + Hándicap Paris Saint-Germain +2 + Goles 2.º tiempo Menos 2.5 | 61 % | 63 % | 57 % | 1.63 | 1.68 | 1.01 | 6 % | Empate | 43 % |
| Córners 1.er tiempo Menos 8.5 + Paris Saint-Germain o empate + Tarjetas Paris Saint-Germain Menos 2.5 | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.01 | 6 % | Favorito golpea temprano y gana | 0 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 65 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Empate | 58 % |
| Córners 2.º tiempo Más 1.5 + Paris Saint-Germain o empate + Tarjetas Paris Saint-Germain Menos 2.5 | 61 % | 62 % | 57 % | 1.64 | 1.68 | 1.01 | 6 % | Favorito golpea temprano y gana | 0 % |
| Córners 2.º tiempo Más 1.5 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Aston Villa Más 1.5 | 62 % | 62 % | 57 % | 1.62 | 1.67 | 0.98 | 6 % | Empate | 48 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.