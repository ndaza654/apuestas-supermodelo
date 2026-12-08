# Aston Villa - Paris Saint-Germain
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Paris Saint-Germain · primer gol: local 39 %, visitante 57 %, nadie 4 % · gol del favorito antes del 35′: 39 %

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
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 36 % |
| Sorpresa: gana el no favorito | 24 % |
| Empate | 13 % |
| Favorito golpea temprano y gana | 10 % |
| Favorito gana en partido trabado | 9 % |
| Expulsión antes del 70′ | 8 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.37 | 13.1 | 4.5 | 4.3 | 10.8 | 2.0 |
| visitante | 1.94 | 16.7 | 6.1 | 5.3 | 10.4 | 1.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.2 (3.4) · 1–6 | 1.4 (1.4) · 0–3 | 1.9 (2.0) · 0–4 | 1.4 (1.5) · 0–3 | 1.8 (1.9) · 0–4 |
| Córners | 9.7 (9.6) · 6–14 | 4.3 (4.3) · 1–7 | 5.4 (5.3) · 2–9 | 4.3 (4.6) · 2–7 | 5.3 (5.0) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 3.4 (3.2) · 1–6 | 2.0 (1.9) · 0–4 | 1.4 (1.4) · 0–3 | 1.2 (1.1) · 0–3 | 2.2 · 0–4 |
| Remates | 29.7 (29.6) · 22–38 | 13.1 (13.1) · 8–19 | 16.6 (16.7) · 10–23 | 13.2 · 8–18 | 16.5 · 11–22 |
| Tiros al arco | 10.6 (10.6) · 6–15 | 4.5 (4.5) · 2–8 | 6.1 (6.1) · 3–10 | 4.7 (4.9) · 2–8 | 5.9 · 3–9 |
| Faltas | 21.1 (20.6) · 15–27 | 10.7 (10.5) · 7–15 | 10.3 (10.1) · 6–15 | 9.4 · 6–13 | 11.6 · 7–16 |
| Fueras de lugar | 4.4 (4.3) · 2–8 | 1.7 (1.7) · 0–4 | 2.7 (2.7) · 1–5 | 2.0 (2.2) · 0–4 | 2.5 · 0–5 |
| Saques de meta | 14.3 (14.2) · 8–21 | 7.9 (7.8) · 4–13 | 6.4 (6.4) · 3–11 | 6.4 (6.6) · 3–10 | 7.9 · 4–12 |
| Saques de banda | 30.9 (30.6) · 22–41 | 15.4 (15.3) · 9–22 | 15.5 (15.5) · 9–22 | 13.8 (16.2) · 8–19 | 17.1 · 11–24 |
| Atajadas del portero | — | 4.2 · 1–7 | 3.2 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.31 | 77 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (60 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.70 | 35 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Cara |
| Resultado y hándicap | No hay empate | 1.25 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 70 % | Expulsión antes del 70′ (73 %) | Partido abierto (ambos marcan y 3+ goles) (70 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Paris Saint-Germain Más 0.5 | 1.30 | 76 % | 74 % | Expulsión antes del 70′ (87 %) | Favorito golpea temprano y gana (74 %) | Alta probabilidad |
| Faltas | Faltas Paris Saint-Germain Más 9.5 | 1.70 | 58 % | 55 % | Favorito gana en partido trabado (61 %) | Sorpresa: gana el no favorito (55 %) | Justa |
| Remates | Remates Paris Saint-Germain Menos 19.5 | 1.26 | 75 % | 70 % | Favorito golpea temprano y gana (83 %) | Partido abierto (ambos marcan y 3+ goles) (70 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Menos 12.5 | 1.32 | 73 % | 61 % | Empate (88 %) | Partido abierto (ambos marcan y 3+ goles) (61 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Aston Villa Menos 2.5 | 1.27 | 75 % | 73 % | Sorpresa: gana el no favorito (77 %) | Favorito golpea temprano y gana (72 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Paris Saint-Germain Menos 7.5 | 1.38 | 69 % | 67 % | Sorpresa: gana el no favorito (76 %) | Favorito golpea temprano y gana (64 %) | Alta probabilidad |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 2.00 | 57 % | 56 % | Empate (58 %) | Favorito gana en partido trabado (56 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Zion Suzuki atajadas 6+ | 3.70 | 26 % | 24 % | Favorito gana en partido trabado (29 %) | Favorito golpea temprano y gana (23 %) | Cara |
| Quién saca más | Más tarjetas: Aston Villa | 1.91 | 51 % | 50 % | Expulsión antes del 70′ (58 %) | Favorito golpea temprano y gana (48 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | -0 pts | +4 % | 74 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +10 % | 70 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 12.0 | 1.29 | 79 % | 79 % | 79 % | -1 pts | +1 % | 70 % | +0.7 | 1.31 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 8 % |
| Goles Menos 4.5 | 1.31 | 77 % | 74 % | 75 % | +2 pts | +1 % | 77 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.25 | 76 % | 76 % | 76 % | +1 pts | -4 % | 76 % | — | 1.35 | Empate | Alta probabilidad |
| Tarjetas Paris Saint-Germain Más 0.5 | 1.30 | 76 % | 74 % | 75 % | +2 pts | -1 % | 74 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.27 | 76 % | 77 % | 77 % | -1 pts | -4 % | 76 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Remates Menos 33.5 | 1.25 | 76 % | 78 % | 76 % | -0 pts | -6 % | 68 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Paris Saint-Germain Más 3.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 75 % | +0.7 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -1 % | 77 % | +0.8 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Más 25.5 | 1.27 | 75 % | 76 % | 75 % | -0 pts | -4 % | 67 % | +0.7 | 1.37 | Favorito gana en partido trabado | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | -0 pts | +6 % | 62 % | +0.6 | 1.37 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Remates Paris Saint-Germain Menos 19.5 | 1.26 | 75 % | 77 % | 75 % | -0 pts | -6 % | 70 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Aston Villa Menos 2.5 | 1.27 | 75 % | 76 % | 76 % | -1 pts | -5 % | 73 % | +0.5 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates Aston Villa Menos 15.5 | 1.26 | 75 % | 77 % | 75 % | -0 pts | -6 % | 70 % | +0.5 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles Aston Villa Más 0.5 | 1.27 | 74 % | 76 % | 76 % | -2 pts | -5 % | 74 % | +0.8 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Paris Saint-Germain o empate | 1.31 | 74 % | 74 % | 75 % | -1 pts | -3 % | 74 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Paris Saint-Germain +1 | 1.31 | 74 % | 74 % | 75 % | -1 pts | -3 % | 74 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Paris Saint-Germain Más 13.5 | 1.26 | 74 % | 77 % | 75 % | -1 pts | -7 % | 65 % | +0.6 | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.29 | 74 % | 75 % | 74 % | -0 pts | -5 % | 72 % | +0.6 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners Aston Villa Menos 5.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 71 % | +0.5 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 7.5 | 1.30 | 74 % | 74 % | 74 % | -0 pts | -4 % | 75 % | +0.7 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Menos 12.5 | 1.32 | 73 % | 73 % | 73 % | +1 pts | -3 % | 61 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Menos 6.5 | 1.26 | 73 % | 77 % | 74 % | -1 pts | -8 % | 71 % | +0.5 | 1.41 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Paris Saint-Germain Más 4.5 | 1.27 | 73 % | 76 % | 74 % | -0 pts | -7 % | 68 % | +0.6 | 1.41 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 3.5 | 2.30 | 44 % | 40 % | 39 % | +4 pts | +0 % | 40 % | -0.1 | 2.40 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |
| Tarjetas Aston Villa Más 1.5 | 1.70 | 59 % | 55 % | 55 % | +4 pts | +1 % | 57 % | +0.3 | 1.74 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.72 | 43 % | 41 % | 43 % | +0 pts | +17 % | 36 % | -0.1 | 2.44 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.82 | 63 % | 60 % | 63 % | +0 pts | +15 % | 54 % | +0.3 | 1.63 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 15.5 | 2.00 | 57 % | 46 % | 57 % | +0 pts | +14 % | 56 % | +0.4 | 1.82 | Favorito gana en partido trabado | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 4.75 | 24 % | 23 % | 23 % | +0 pts | +12 % | 19 % | -0.6 | 4.65 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +10 % | 70 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | -0 pts | +6 % | 62 % | +0.6 | 1.37 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 10.0 | 2.55 | 42 % | 41 % | 42 % | -0 pts | +6 % | 38 % | -0.1 | 2.52 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.93 | 55 % | 55 % | 55 % | -0 pts | +6 % | 50 % | +0.2 | 1.89 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.93 | 55 % | 57 % | 55 % | -0 pts | +6 % | 45 % | +0.1 | 1.89 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.55 | 68 % | 68 % | 68 % | -0 pts | +6 % | 62 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 9.0 | 2.37 | 44 % | 45 % | 44 % | +0 pts | +5 % | 37 % | -0.2 | 2.36 | Empate | Valor · asiática: devuelve 12 % |
| Córners Menos 10.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +5 % | 50 % | +0.1 | 1.80 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 2.0 | 1.16 | 90 % | 88 % | 89 % | +0 pts | +4 % | 77 % | +1.1 | 1.15 | Empate | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 7.0 | 1.17 | 89 % | 86 % | 88 % | +0 pts | +4 % | 81 % | +1.2 | 1.16 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | -0 pts | +4 % | 74 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.5 % de la banca; Córners 1.er tiempo Menos 5.0 4.6 % de la banca; Saques de banda 1.er tiempo Menos 15.5 3.5 % de la banca; Córners 1.er tiempo Menos 3.0 0.8 % de la banca; Córners 1.er tiempo Menos 6.0 6.2 % de la banca; Córners 1.er tiempo Más 3.0 3.8 % de la banca; Córners Más 10.0 1.0 % de la banca; Córners Más 9.0 1.6 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Paris Saint-Germain Más 0.5 + Hándicap Paris Saint-Germain +2 | 61 % | 63 % | 57 % | 1.63 | 1.68 | 1.31 | 10 % | Expulsión antes del 70′ | 44 % |
| Tarjetas Más 2.5 + Ambos 1+ tarjetas: Sí | 57 % | 58 % | 52 % | 1.76 | 1.81 | 1.31 | 9 % | Expulsión antes del 70′ | 55 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Goles Aston Villa Menos 3.5 | 62 % | 66 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Favorito gana en partido trabado | 56 % |
| Tarjetas Aston Villa Más 0.5 + Córners 1.er tiempo Menos 5.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Expulsión antes del 70′ | 61 % |
| Goles 2.º tiempo Menos 2.5 + Córners 2.º tiempo Más 1.5 + Hándicap Paris Saint-Germain +2 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Empate | 44 % |
| Tarjetas 1.er tiempo Más 0.5 + Tiros al arco Aston Villa Más 1.5 | 62 % | 62 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Expulsión antes del 70′ | 59 % |
| Goles Menos 3.5 + Córners Más 4.5 | 59 % | 56 % | 54 % | 1.70 | 1.75 | 1.05 | 5 % | Empate | 24 % |
| Tarjetas Más 2.5 + Goles Paris Saint-Germain Menos 4.5 | 61 % | 62 % | 56 % | 1.64 | 1.69 | 1.01 | 6 % | Expulsión antes del 70′ | 57 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.