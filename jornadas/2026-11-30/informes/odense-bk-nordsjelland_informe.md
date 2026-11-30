# Odense BK - Nordsjælland
Dinamarca Superligaen · 2026-11-30 13:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Nordsjælland · primer gol: local 38 %, visitante 58 %, nadie 4 % · gol del favorito antes del 35′: 41 %

**Base de la liga:** Dinamarca Superliga · 2.85 goles/partido, Más 2.5 55 %, ambos marcan 59 % (429 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Nordsjælland favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 38 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 13 % |
| Favorito golpea temprano y gana | 10 % |
| Expulsión antes del 70′ | 8 % |
| Favorito gana en partido trabado | 8 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.41 | 14.2 | 4.2 | 5.0 | 11.8 | 1.9 |
| visitante | 1.98 | 15.2 | 5.7 | 5.0 | 11.8 | 1.9 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.4) · 1–6 | 1.4 (1.4) · 0–3 | 2.0 (2.0) · 0–4 | 1.5 (1.4) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 9.9 (10.0) · 6–14 | 5.0 · 2–9 | 4.9 · 2–8 | 4.5 (4.8) · 2–7 | 5.5 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 3.8 (3.8) · 1–7 | 1.9 (1.9) · 0–4 | 1.9 (1.9) · 0–4 | 1.3 (1.4) · 0–3 | 2.5 · 0–5 |
| Remates | 29.4 (29.1) · 22–37 | 14.2 (14.2) · 9–20 | 15.1 (15.2) · 9–21 | 13.2 · 8–18 | 16.2 · 11–22 |
| Tiros al arco | 9.9 (9.8) · 6–14 | 4.2 (4.2) · 2–7 | 5.7 (5.7) · 2–9 | 4.5 · 2–7 | 5.4 · 3–9 |
| Faltas | 23.6 · 17–30 | 11.8 · 7–16 | 11.8 · 7–16 | 10.6 · 7–15 | 13.1 · 8–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.9 · 10–23 | 7.9 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 12–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.7 · 1–7 | 2.8 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.28 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (31 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.44 | 67 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.25 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa |
| Córners | Córners 2.º tiempo Más 3.5 | 1.27 | 77 % | 78 % | Partido abierto (ambos marcan y 3+ goles) (79 %) | Expulsión antes del 70′ (72 %) | Alta probabilidad |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.30 | 75 % | 73 % | Expulsión antes del 70′ (88 %) | Favorito golpea temprano y gana (70 %) | Alta probabilidad |
| Remates | Remates Nordsjælland Menos 17.5 | 1.29 | 73 % | 67 % | Favorito golpea temprano y gana (81 %) | Partido abierto (ambos marcan y 3+ goles) (67 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Odense BK Menos 5.5 | 1.28 | 75 % | 58 % | Favorito gana en partido trabado (92 %) | Sorpresa: gana el no favorito (58 %) | Alta probabilidad |
| Jugadores | Justin Janssen anota o asiste | 2.85 | 33 % | 16 % | Partido abierto (ambos marcan y 3+ goles) (46 %) | Empate (16 %) | Cara |
| Quién saca más | Más corners: Odense BK | 2.85 | 38 % | 33 % | Favorito golpea temprano y gana (46 %) | Sorpresa: gana el no favorito (33 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Más 3.0 | 1.36 | 77 % | 78 % | 77 % | +0 pts | +5 % | 62 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 2.º tiempo Más 3.5 | 1.27 | 77 % | 76 % | 77 % | +0 pts | -2 % | 78 % | +0.8 | 1.33 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 77 % | +0.8 | 1.34 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles Odense BK Más 0.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Tiros al arco Más 7.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 54 % | +0.7 | 1.35 | Empate | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +0 pts | +10 % | 66 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| No hay empate | 1.25 | 76 % | 76 % | 76 % | +0 pts | -5 % | 76 % | — | 1.36 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 12.0 | 1.36 | 76 % | 75 % | 76 % | +0 pts | +3 % | 67 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Ambos 1+ tarjetas: Sí | 1.30 | 75 % | 74 % | 75 % | +0 pts | -2 % | 73 % | — | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Odense BK Menos 5.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 58 % | +0.6 | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles Menos 4.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Hándicap Nordsjælland +1 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 74 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Nordsjælland o empate | 1.31 | 74 % | 74 % | 74 % | +0 pts | -2 % | 74 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Odense BK Menos 16.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -6 % | 68 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 25.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 62 % | +0.6 | 1.41 | Empate | Alta probabilidad |
| Remates Nordsjælland Menos 17.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 67 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 32.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 64 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.75 | 1.37 | 72 % | 71 % | 72 % | +0 pts | -1 % | 72 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Remates Odense BK Más 11.5 | 1.31 | 72 % | 74 % | 72 % | +0 pts | -5 % | 65 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Odense BK +2 | 1.35 | 72 % | 72 % | 72 % | +0 pts | -2 % | 72 % | — | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 72 % | +0 pts | +4 % | 63 % | +0.6 | 1.43 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Andreas Hansen atajadas 2+ | 1.26 | 72 % | 71 % | 72 % | +0 pts | -9 % | 72 % | +0.7 | 1.43 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Nordsjælland Más 12.5 | 1.32 | 71 % | 73 % | 71 % | +0 pts | -6 % | 63 % | +0.6 | 1.44 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Menos 6.5 | 1.31 | 71 % | 74 % | 71 % | +0 pts | -7 % | 70 % | +0.4 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Nordsjælland +0.25 | 1.39 | 71 % | 71 % | 71 % | +0 pts | -1 % | 71 % | — | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 12 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| James Gomez anota o asiste | 10.25 | 12 % | 8 % | 12 % | +0 pts | +25 % | 7 % | — | 9.83 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Adam Amrani anota o asiste | 10.25 | 12 % | 8 % | 12 % | +0 pts | +24 % | 8 % | — | 9.92 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Julian Pauli anota o asiste | 8.50 | 14 % | 10 % | 14 % | +0 pts | +19 % | 8 % | — | 8.35 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Julius Berthel Askou anota o asiste | 7.80 | 15 % | 11 % | 15 % | +0 pts | +17 % | 10 % | — | 7.69 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Matej Tuka anota o asiste | 7.60 | 15 % | 11 % | 15 % | +0 pts | +16 % | 7 % | — | 7.50 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 2.95 | 39 % | 37 % | 39 % | +0 pts | +16 % | 32 % | -0.2 | 2.67 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.95 | 59 % | 56 % | 59 % | +0 pts | +16 % | 49 % | +0.2 | 1.75 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Victor Nelsson anota o asiste | 6.80 | 17 % | 13 % | 17 % | +0 pts | +15 % | 8 % | — | 6.69 | Empate | Valor frágil (depende de un guion) |
| Noah Markmann anota o asiste | 6.70 | 17 % | 13 % | 17 % | +0 pts | +15 % | 7 % | — | 6.61 | Empate | Valor frágil (depende de un guion) |
| Villads Rutkjær anota o asiste | 6.80 | 17 % | 13 % | 17 % | +0 pts | +14 % | 8 % | — | 6.80 | Empate | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 3.0 | 5.20 | 21 % | 20 % | 21 % | +0 pts | +11 % | 17 % | -0.7 | 5.18 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +0 pts | +10 % | 66 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Más corners: Odense BK | 2.85 | 38 % | 30 % | 38 % | +0 pts | +8 % | 33 % | — | 2.78 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Odense BK Más 5.5 | 3.15 | 34 % | 30 % | 34 % | +0 pts | +7 % | 29 % | -0.2 | 3.13 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Menos 10.0 | 2.02 | 53 % | 52 % | 53 % | +0 pts | +7 % | 44 % | +0.0 | 1.97 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.80 | 59 % | 61 % | 59 % | +0 pts | +6 % | 46 % | +0.2 | 1.76 | Favorito gana en partido trabado | Valor · asiática: devuelve 18 % |
| Córners Menos 9.0 | 2.65 | 40 % | 40 % | 40 % | +0 pts | +6 % | 32 % | -0.3 | 2.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.36 | 77 % | 78 % | 77 % | +0 pts | +5 % | 62 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 87 % | 84 % | 87 % | +0 pts | +5 % | 79 % | +1.1 | 1.19 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Menos 11.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +5 % | 56 % | +0.3 | 1.58 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 2.25 | 46 % | 47 % | 46 % | +0 pts | +5 % | 41 % | -0.0 | 2.25 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +4 % | 52 % | +0.3 | 1.74 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 72 % | +0 pts | +4 % | 63 % | +0.6 | 1.43 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): James Gomez anota o asiste 0.7 % de la banca; Adam Amrani anota o asiste 0.6 % de la banca; Julian Pauli anota o asiste 0.6 % de la banca; Julius Berthel Askou anota o asiste 0.6 % de la banca; Matej Tuka anota o asiste 0.6 % de la banca; Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Córners 1.er tiempo Menos 5.0 4.1 % de la banca; Victor Nelsson anota o asiste 0.7 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Goles 1.er tiempo Más 0.5 + Tiros al arco Odense BK Más 1.5 + Ambos marcan: Sí | 56 % | 57 % | 52 % | 1.77 | 1.83 | 1.2 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 48 % |
| Córners Menos 15.5 + Tiros al arco Nordsjælland Más 2.5 + Ambos marcan: Sí | 62 % | 59 % | 57 % | 1.62 | 1.67 | 1.07 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 53 % |
| Hándicap Odense BK +3 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Menos 14.5 | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.08 | 7 % | Empate | 44 % |
| Goles 1.er tiempo Más 0.5 + Tarjetas Más 1.5 + Ambos 1+ tarjetas: Sí | 57 % | 59 % | 53 % | 1.75 | 1.81 | 1.14 | 8 % | Favorito golpea temprano y gana | 40 % |
| Tarjetas Más 1.5 + Ambos 1+ tarjetas: Sí + Nordsjælland o empate | 56 % | 57 % | 52 % | 1.80 | 1.85 | 1.15 | 9 % | Empate | 0 % |
| Hándicap Odense BK +3 + Goles 2.º tiempo Menos 2.5 + Córners Menos 15.5 | 61 % | 62 % | 56 % | 1.65 | 1.70 | 1.04 | 7 % | Empate | 46 % |
| Córners Odense BK Más 3.5 + Goles Nordsjælland Menos 4.5 | 62 % | 66 % | 58 % | 1.60 | 1.65 | 1.0 | 8 % | Favorito gana en partido trabado | 61 % |
| Córners Odense BK Más 3.5 + Goles Odense BK Menos 3.5 | 62 % | 66 % | 57 % | 1.61 | 1.66 | 1.0 | 8 % | Favorito golpea temprano y gana | 51 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.