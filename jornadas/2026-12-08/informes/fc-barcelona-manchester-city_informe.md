# FC Barcelona - Manchester City
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** FC Barcelona · primer gol: local 57 %, visitante 41 %, nadie 2 % · gol del favorito antes del 35′: 42 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | FC Barcelona favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 44 % |
| Sorpresa: gana el no favorito | 24 % |
| Empate | 10 % |
| Expulsión antes del 70′ | 8 % |
| Favorito golpea temprano y gana | 8 % |
| Favorito gana en partido trabado | 6 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.20 | 16.3 | 6.6 | 5.6 | 11.3 | 1.7 |
| visitante | 1.66 | 13.1 | 5.4 | 4.5 | 11.4 | 2.0 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.9 (3.9) · 2–6 | 2.2 (2.2) · 1–4 | 1.7 (1.7) · 0–3 | 1.7 (1.7) · 0–3 | 2.1 (2.1) · 0–4 |
| Córners | 10.0 (9.9) · 6–14 | 5.6 (5.6) · 2–9 | 4.5 (4.5) · 2–8 | 4.5 (4.8) · 2–7 | 5.5 (5.2) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.7 (3.7) · 1–7 | 1.7 (1.7) · 0–3 | 2.0 (2.0) · 0–4 | 1.3 (1.3) · 0–3 | 2.5 · 0–5 |
| Remates | 29.5 (29.4) · 22–38 | 16.5 (16.3) · 10–23 | 13.1 (13.1) · 8–19 | 13.3 · 9–18 | 16.2 · 11–22 |
| Tiros al arco | 12.0 (12.0) · 8–17 | 6.7 (6.6) · 3–10 | 5.4 (5.4) · 2–9 | 5.4 (5.6) · 3–9 | 6.6 · 3–10 |
| Faltas | 22.7 (22.6) · 17–29 | 11.3 (11.3) · 7–16 | 11.4 (11.4) · 7–16 | 10.1 · 6–14 | 12.5 · 8–17 |
| Fueras de lugar | 5.9 (5.9) · 3–10 | 2.7 (2.7) · 1–5 | 3.2 (3.2) · 1–6 | 2.6 (3.1) · 1–5 | 3.3 · 1–6 |
| Saques de meta | 13.7 (13.8) · 8–20 | 6.0 (6.1) · 2–10 | 7.7 (7.7) · 3–13 | 6.1 (6.4) · 3–10 | 7.6 · 4–12 |
| Saques de banda | 27.5 (27.2) · 19–37 | 14.2 (14.3) · 8–21 | 13.3 (13.3) · 8–19 | 12.3 (14.4) · 7–18 | 15.3 · 10–21 |
| Atajadas del portero | — | 3.7 · 1–7 | 4.4 · 2–8 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Manchester City Menos 2.5 | 1.26 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Sorpresa: gana el no favorito (44 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.32 | 74 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | FC Barcelona o empate | 1.36 | 73 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 2.º tiempo Más 3.5 | 1.27 | 78 % | 79 % | Sorpresa: gana el no favorito (79 %) | Favorito gana en partido trabado (74 %) | Alta probabilidad |
| Tarjetas | Tarjetas FC Barcelona Menos 2.5 | 1.26 | 77 % | 79 % | Favorito golpea temprano y gana (83 %) | Expulsión antes del 70′ (46 %) | Alta probabilidad |
| Faltas | Faltas FC Barcelona Menos 11.5 | 1.72 | 55 % | 54 % | Sorpresa: gana el no favorito (57 %) | Expulsión antes del 70′ (51 %) | Cara |
| Remates | Remates Más 25.5 | 1.28 | 74 % | 76 % | Partido abierto (ambos marcan y 3+ goles) (82 %) | Empate (58 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 9.5 | 1.28 | 75 % | 77 % | Partido abierto (ambos marcan y 3+ goles) (86 %) | Empate (50 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Menos 7.5 | 1.25 | 76 % | 75 % | Expulsión antes del 70′ (77 %) | Partido abierto (ambos marcan y 3+ goles) (75 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta FC Barcelona Menos 7.5 | 1.31 | 73 % | 70 % | Sorpresa: gana el no favorito (80 %) | Favorito golpea temprano y gana (67 %) | Alta probabilidad |
| Saques de banda | Saques de banda 1.er tiempo Menos 14.5 | 1.75 | 63 % | 63 % | Favorito gana en partido trabado (65 %) | Expulsión antes del 70′ (62 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Joan Garcia atajadas 2+ | 1.30 | 74 % | 74 % | Sorpresa: gana el no favorito (74 %) | Expulsión antes del 70′ (71 %) | Alta probabilidad |
| Parejas de jugadores | Jérémy Doku o Eric Garcia (da una asistencia) | 2.55 | 37 % | 39 % | Partido abierto (ambos marcan y 3+ goles) (44 %) | Favorito gana en partido trabado (19 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Más 3.0 | 1.36 | 78 % | 79 % | 78 % | +0 pts | +6 % | 66 % | +0.7 | 1.32 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 2.º tiempo Más 3.5 | 1.27 | 78 % | 76 % | 78 % | +0 pts | -2 % | 79 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad |
| Goles Manchester City Menos 2.5 | 1.26 | 77 % | 77 % | 77 % | +0 pts | -3 % | 77 % | +0.7 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tarjetas FC Barcelona Menos 2.5 | 1.26 | 77 % | 77 % | 77 % | +0 pts | -3 % | 79 % | +0.6 | 1.34 | Expulsión antes del 70′ | Alta probabilidad |
| Tiros al arco Menos 14.5 | 1.25 | 77 % | 77 % | 77 % | +0 pts | -4 % | 69 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar Menos 7.5 | 1.25 | 76 % | 78 % | 76 % | +0 pts | -5 % | 75 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +0 pts | +10 % | 65 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Tiros al arco Más 9.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 77 % | +0.7 | 1.37 | Empate | Alta probabilidad |
| Córners Menos 12.0 | 1.36 | 75 % | 75 % | 75 % | +0 pts | +2 % | 67 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Goles 1.er tiempo Menos 2.5 | 1.29 | 75 % | 75 % | 75 % | +0 pts | -3 % | 75 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Manchester City Menos 15.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -5 % | 71 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 25.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 76 % | +0.7 | 1.38 | Empate | Alta probabilidad |
| Goles Más 2.5 | 1.32 | 74 % | 74 % | 74 % | +0 pts | -2 % | 74 % | +0.7 | 1.39 | Empate | Alta probabilidad · ★ enfoque a favor |
| Saques de meta Manchester City Más 5.5 | 1.25 | 74 % | 78 % | 74 % | +0 pts | -7 % | 72 % | +0.6 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Manchester City Menos 9.5 | 1.27 | 74 % | 76 % | 74 % | +0 pts | -6 % | 68 % | +0.5 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Ambos marcan: Sí | 1.32 | 74 % | 73 % | 74 % | +0 pts | -2 % | 74 % | — | 1.39 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Joan Garcia atajadas 2+ | 1.30 | 74 % | 69 % | 74 % | +0 pts | -4 % | 74 % | +1.0 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Ambos 1+ tarjetas: Sí | 1.34 | 73 % | 72 % | 73 % | +0 pts | -2 % | 72 % | — | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Manchester City Más 10.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -6 % | 78 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta FC Barcelona Menos 7.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -5 % | 70 % | +0.5 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 8.0 | 1.44 | 73 % | 72 % | 73 % | +0 pts | +5 % | 67 % | +0.6 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Remates FC Barcelona Más 13.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -6 % | 71 % | +0.6 | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa |
| FC Barcelona o empate | 1.36 | 73 % | 71 % | 73 % | +0 pts | -1 % | 72 % | — | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap FC Barcelona +1 | 1.36 | 72 % | 71 % | 72 % | +0 pts | -1 % | 72 % | — | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Raphinha o Anthony Gordon (anota o asiste) | 1.25 | 72 % | 71 % | 72 % | +0 pts | -10 % | 51 % | — | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Joan Garcia atajadas 6+ | 11.50 | 11 % | 8 % | 11 % | +0 pts | +28 % | 12 % | -0.8 | 10.91 | Expulsión antes del 70′ | Valor frágil (depende de un guion) |
| Joan Garcia atajadas 5+ | 6.20 | 20 % | 14 % | 20 % | +0 pts | +22 % | 20 % | -0.3 | 5.67 | Expulsión antes del 70′ | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.00 | 39 % | 37 % | 39 % | +0 pts | +17 % | 32 % | -0.2 | 2.71 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.95 | 59 % | 56 % | 59 % | +0 pts | +15 % | 50 % | +0.2 | 1.76 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Joan Garcia atajadas 4+ | 3.35 | 33 % | 27 % | 33 % | +0 pts | +12 % | 34 % | +0.1 | 3.19 | Expulsión antes del 70′ | Valor |
| Saques de banda 1.er tiempo Menos 14.5 | 1.75 | 63 % | 54 % | 63 % | +0 pts | +10 % | 63 % | +0.6 | 1.64 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +0 pts | +10 % | 65 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Más 4.0 | 1.80 | 59 % | 61 % | 59 % | +0 pts | +6 % | 50 % | +0.2 | 1.75 | Empate | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Más 3.0 | 1.36 | 78 % | 79 % | 78 % | +0 pts | +6 % | 66 % | +0.7 | 1.32 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 10.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +6 % | 44 % | +0.0 | 2.22 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +5 % | 55 % | +0.3 | 1.72 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 87 % | 84 % | 87 % | +0 pts | +5 % | 79 % | +1.1 | 1.19 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Menos 10.0 | 2.00 | 52 % | 53 % | 52 % | +0 pts | +5 % | 44 % | -0.0 | 1.99 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.44 | 73 % | 72 % | 73 % | +0 pts | +5 % | 67 % | +0.6 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 56 % | +0.3 | 1.59 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 2.0 | 1.14 | 91 % | 89 % | 91 % | +0 pts | +3 % | 80 % | +1.1 | 1.14 | Empate | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Joan Garcia atajadas 6+ 0.7 % de la banca; Joan Garcia atajadas 5+ 1.0 % de la banca; Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Córners 1.er tiempo Menos 5.0 3.9 % de la banca; Joan Garcia atajadas 4+ 1.2 % de la banca; Saques de banda 1.er tiempo Menos 14.5 3.5 % de la banca; Córners 1.er tiempo Menos 6.0 5.4 % de la banca; Córners 1.er tiempo Más 4.0 2.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap FC Barcelona +2 + FC Barcelona o empate + Tarjetas Manchester City Menos 3.5 | 61 % | 63 % | 57 % | 1.64 | 1.69 | 1.12 | 7 % | Favorito golpea temprano y gana | 0 % |
| Hándicap FC Barcelona +2 + Goles 2.º tiempo Más 0.5 + Ambos marcan: Sí | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.08 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 43 % |
| Córners 1.er tiempo Menos 7.5 + Goles 2.º tiempo Más 0.5 + Ambos marcan: Sí | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.06 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 62 % |
| Ambos 1+ tarjetas: Sí + Tarjetas 1.er tiempo Más 0.5 | 57 % | 59 % | 53 % | 1.74 | 1.79 | 1.13 | 7 % | Expulsión antes del 70′ | 55 % |
| FC Barcelona o empate + Goles Manchester City Menos 3.5 + Tarjetas Manchester City Menos 3.5 | 60 % | 61 % | 56 % | 1.66 | 1.71 | 1.06 | 7 % | Favorito golpea temprano y gana | 0 % |
| Córners 1.er tiempo Menos 7.5 + Tarjetas 1.er tiempo Más 0.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Expulsión antes del 70′ | 60 % |
| Goles Manchester City Menos 3.5 + Ambos 1+ tarjetas: Sí + Córners Más 5.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 52 % |
| Saques de banda 1.er tiempo Menos 14.5 + Tarjetas Más 0.5 | 61 % | 70 % | 56 % | 1.64 | 1.69 | 1.0 | 7 % | Favorito gana en partido trabado | 60 % |
| ↳ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.