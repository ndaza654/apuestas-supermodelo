# Sparta Rotterdam - NEC Nijmegen
Países Bajos Eredivisie · 2026-12-05 12:45

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** NEC Nijmegen · primer gol: local 42 %, visitante 56 %, nadie 3 % · gol del favorito antes del 35′: 39 %

**Base de la liga:** Países Bajos Eredivisie · 3.14 goles/partido, Más 2.5 61 %, ambos marcan 57 % · córners 10.4 · tarjetas (amarilla 1, roja 2) 3.3 (1257 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | NEC Nijmegen favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro cerca de la media y sin otros factores de fricción |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 38 % |
| Sorpresa: gana el no favorito | 26 % |
| Empate | 11 % |
| Expulsión antes del 70′ | 9 % |
| Favorito golpea temprano y gana | 9 % |
| Favorito gana en partido trabado | 7 % |

## Lo que cambió el contexto
- Árbitro Jannick van der Laan: 3.37 tarjetas/partido contra 3.29 de la liga (prior de la liga (Países Bajos Eredivisie)) en 129 partidos → tarjetas ×1.01 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.53 | 12.6 | 4.4 | 5.5 | 9.9 | 1.9 |
| visitante | 1.99 | 16.2 | 5.6 | 5.5 | 10.4 | 1.7 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.5 (3.5) · 1–6 | 1.5 (1.5) · 0–3 | 2.0 (2.0) · 0–4 | 1.6 (1.5) · 0–3 | 1.9 (2.0) · 0–4 |
| Córners | 10.9 (10.9) · 7–16 | 5.4 · 2–9 | 5.5 · 2–9 | 4.9 (5.2) · 2–8 | 6.0 (5.8) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.6 (3.5) · 1–6 | 1.9 (1.9) · 0–4 | 1.8 (1.7) · 0–3 | 1.2 (1.3) · 0–3 | 2.4 · 0–5 |
| Remates | 28.8 (28.6) · 21–37 | 12.6 (12.6) · 7–18 | 16.2 (16.2) · 10–23 | 12.9 · 8–18 | 15.9 · 10–22 |
| Tiros al arco | 10.0 (10.0) · 6–14 | 4.3 (4.4) · 2–7 | 5.7 (5.6) · 3–9 | 4.5 · 2–7 | 5.5 · 3–9 |
| Faltas | 20.3 · 15–26 | 9.8 · 6–14 | 10.4 · 6–15 | 9.0 · 5–13 | 11.2 · 7–16 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.1 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 39.8 · 29–52 | 20.0 · 12–28 | 19.9 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.7 · 1–7 | 2.8 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.26 | 78 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (26 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.39 | 69 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Sparta Rotterdam +2 | 1.33 | 74 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (22 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.31 | 82 % | 73 % | Expulsión antes del 70′ (78 %) | Partido abierto (ambos marcan y 3+ goles) (73 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas | Tarjetas Menos 4.5 | 1.35 | 70 % | 75 % | Favorito golpea temprano y gana (79 %) | Expulsión antes del 70′ (28 %) | Alta probabilidad |
| Remates | Remates Más 24.5 | 1.26 | 76 % | 79 % | Partido abierto (ambos marcan y 3+ goles) (84 %) | Favorito gana en partido trabado (65 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 8.5 | 1.44 | 66 % | 67 % | Partido abierto (ambos marcan y 3+ goles) (82 %) | Empate (42 %) | Alta probabilidad |
| Quién saca más | Más corners: Sparta Rotterdam | 2.87 | 37 % | 31 % | Favorito golpea temprano y gana (42 %) | Sorpresa: gana el no favorito (31 %) | Justa · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Más 3.0 | 1.26 | 83 % | 83 % | 83 % | +0 pts | +4 % | 71 % | +0.8 | 1.24 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners 1.er tiempo Menos 7.0 | 1.31 | 82 % | 79 % | 82 % | -0 pts | +7 % | 73 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 8.0 | 1.27 | 81 % | 80 % | 81 % | -0 pts | +2 % | 74 % | +0.8 | 1.28 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 9 % |
| Goles 1.er tiempo Más 0.5 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 78 % | +0.8 | 1.32 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Remates Más 24.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 79 % | +0.7 | 1.35 | Favorito gana en partido trabado | Alta probabilidad |
| Remates Menos 32.5 | 1.25 | 76 % | 78 % | 76 % | -0 pts | -5 % | 69 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -1 % | 74 % | +0.7 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.5 | 1.27 | 75 % | 76 % | 75 % | -0 pts | -5 % | 76 % | +0.7 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 13.0 | 1.36 | 75 % | 75 % | 75 % | -0 pts | +2 % | 66 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Goles 1.er tiempo Más 0.75 | 1.33 | 74 % | 74 % | 74 % | +0 pts | -1 % | 74 % | +0.7 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Córners 1.er tiempo Más 3.5 | 1.26 | 74 % | 77 % | 74 % | +0 pts | -7 % | 74 % | +0.6 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Sparta Rotterdam +2 | 1.33 | 74 % | 73 % | 74 % | +0 pts | -2 % | 74 % | — | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Sparta Rotterdam Menos 5.5 | 1.33 | 73 % | 73 % | 72 % | +1 pts | -3 % | 56 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles Menos 4.5 | 1.35 | 73 % | 72 % | 72 % | +0 pts | -2 % | 73 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Ambos 1+ tarjetas: Sí | 1.37 | 72 % | 70 % | 72 % | +1 pts | -1 % | 71 % | — | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Sparta Rotterdam Menos 14.5 | 1.33 | 72 % | 73 % | 71 % | +1 pts | -5 % | 67 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates NEC Nijmegen Menos 18.5 | 1.30 | 72 % | 74 % | 72 % | -1 pts | -7 % | 66 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates NEC Nijmegen Más 13.5 | 1.33 | 71 % | 73 % | 70 % | +1 pts | -5 % | 70 % | +0.6 | 1.45 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Córners Sparta Rotterdam Más 3.5 | 1.38 | 71 % | 68 % | 71 % | +0 pts | -2 % | 68 % | +0.7 | 1.45 | Expulsión antes del 70′ | Alta probabilidad |
| Hándicap Sparta Rotterdam +1.25 | 1.40 | 71 % | 70 % | 71 % | +0 pts | -1 % | 71 % | — | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 11 % |
| Remates Más 25.5 | 1.36 | 71 % | 71 % | 70 % | +1 pts | -4 % | 73 % | +0.5 | 1.46 | Favorito gana en partido trabado | Alta probabilidad |
| Tarjetas Menos 4.5 | 1.35 | 70 % | 71 % | 70 % | +0 pts | -5 % | 75 % | +0.4 | 1.46 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Más 9.0 | 1.47 | 70 % | 70 % | 71 % | -0 pts | +4 % | 64 % | +0.5 | 1.46 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Hándicap NEC Nijmegen +1 | 1.36 | 70 % | 71 % | 72 % | -2 pts | -5 % | 70 % | — | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Menos 31.5 | 1.34 | 70 % | 72 % | 70 % | -0 pts | -6 % | 62 % | +0.4 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 5.0 | 2.27 | 51 % | 48 % | 51 % | +0 pts | +16 % | 43 % | +0.0 | 2.03 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 4.0 | 3.65 | 32 % | 30 % | 32 % | -0 pts | +16 % | 26 % | -0.4 | 3.36 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.62 | 69 % | 66 % | 69 % | +0 pts | +12 % | 60 % | +0.5 | 1.49 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Menos 7.0 | 1.31 | 82 % | 79 % | 82 % | -0 pts | +7 % | 73 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 4.0 | 1.60 | 66 % | 68 % | 66 % | +0 pts | +6 % | 56 % | +0.4 | 1.55 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 11.0 | 2.25 | 47 % | 46 % | 46 % | +0 pts | +5 % | 42 % | -0.0 | 2.24 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.78 | 59 % | 59 % | 59 % | +0 pts | +5 % | 53 % | +0.3 | 1.76 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.26 | 83 % | 83 % | 83 % | +0 pts | +4 % | 71 % | +0.8 | 1.24 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Más 9.0 | 1.47 | 70 % | 70 % | 71 % | -0 pts | +4 % | 64 % | +0.5 | 1.46 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Menos 12.0 | 1.60 | 65 % | 65 % | 65 % | -0 pts | +3 % | 55 % | +0.3 | 1.60 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 8.0 | 1.15 | 90 % | 87 % | 90 % | +0 pts | +3 % | 84 % | +1.4 | 1.15 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 5.0 3.2 % de la banca; Córners 1.er tiempo Menos 4.0 1.5 % de la banca; Córners 1.er tiempo Menos 6.0 4.7 % de la banca; Córners 1.er tiempo Menos 7.0 5.7 % de la banca; Córners 1.er tiempo Más 4.0 2.6 % de la banca; Córners Más 11.0 0.9 % de la banca; Córners Más 10.0 1.5 % de la banca; Córners 1.er tiempo Más 3.0 4.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 | 60 % | 62 % | 56 % | 1.67 | 1.72 | 1.26 | 8 % | Expulsión antes del 70′ | 57 % |
| Goles NEC Nijmegen Menos 4.5 + Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 | 58 % | 60 % | 53 % | 1.73 | 1.78 | 1.27 | 10 % | Expulsión antes del 70′ | 54 % |
| Hándicap Sparta Rotterdam +3 + Tiros al arco NEC Nijmegen Más 2.5 + Ambos marcan: Sí | 60 % | 60 % | 56 % | 1.66 | 1.71 | 1.08 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 60 % |
| Córners 2.º tiempo Más 2.5 + Tiros al arco NEC Nijmegen Más 2.5 + Ambos marcan: Sí | 62 % | 61 % | 57 % | 1.62 | 1.67 | 1.05 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 57 % |
| Goles 2.º tiempo Menos 2.5 + Córners Más 5.5 + Tiros al arco Menos 14.5 | 62 % | 63 % | 57 % | 1.61 | 1.66 | 1.04 | 6 % | Empate | 45 % |
| Hándicap Sparta Rotterdam +3 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Menos 14.5 | 60 % | 61 % | 55 % | 1.68 | 1.73 | 1.08 | 7 % | Empate | 43 % |
| Córners Más 5.5 + Tarjetas 1.er tiempo Menos 1.5 | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.0 | 5 % | Partido abierto (ambos marcan y 3+ goles) | 64 % |
| Goles NEC Nijmegen Menos 4.5 + Tarjetas 1.er tiempo Menos 1.5 | 61 % | 62 % | 56 % | 1.64 | 1.68 | 1.0 | 6 % | Favorito gana en partido trabado | 62 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.