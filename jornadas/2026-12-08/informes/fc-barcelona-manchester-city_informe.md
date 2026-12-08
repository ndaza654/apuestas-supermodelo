# FC Barcelona - Manchester City
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** FC Barcelona · primer gol: local 57 %, visitante 41 %, nadie 2 % · gol del favorito antes del 35′: 41 %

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
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 41 % |
| Sorpresa: gana el no favorito | 26 % |
| Empate | 10 % |
| Expulsión antes del 70′ | 9 % |
| Favorito golpea temprano y gana | 8 % |
| Favorito gana en partido trabado | 6 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.14 | 16.3 | 6.6 | 5.6 | 11.5 | 1.8 |
| visitante | 1.62 | 13.1 | 5.4 | 4.5 | 11.6 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.8 (3.9) · 1–6 | 2.1 (2.2) · 0–4 | 1.6 (1.7) · 0–3 | 1.7 (1.7) · 0–3 | 2.1 (2.1) · 0–4 |
| Córners | 10.0 (9.9) · 6–14 | 5.6 (5.6) · 2–9 | 4.4 (4.5) · 2–8 | 4.5 (4.8) · 2–7 | 5.5 (5.2) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.9 (3.7) · 1–7 | 1.8 (1.7) · 0–3 | 2.2 (2.0) · 1–4 | 1.3 (1.3) · 0–3 | 2.6 · 1–5 |
| Remates | 29.3 (29.4) · 22–37 | 16.3 (16.3) · 10–23 | 13.0 (13.1) · 8–19 | 13.1 · 8–18 | 16.2 · 11–22 |
| Tiros al arco | 12.0 (12.0) · 7–17 | 6.6 (6.6) · 3–10 | 5.4 (5.4) · 2–9 | 5.3 (5.6) · 2–8 | 6.6 · 3–10 |
| Faltas | 23.2 (22.6) · 17–30 | 11.5 (11.3) · 7–16 | 11.7 (11.4) · 7–16 | 10.4 · 6–15 | 12.8 · 8–17 |
| Fueras de lugar | 5.8 (5.9) · 3–10 | 2.7 (2.7) · 1–5 | 3.2 (3.2) · 1–6 | 2.6 (3.1) · 1–5 | 3.3 · 1–6 |
| Saques de meta | 14.0 (13.8) · 8–20 | 6.2 (6.1) · 3–10 | 7.8 (7.7) · 3–13 | 6.2 (6.4) · 3–10 | 7.7 · 4–12 |
| Saques de banda | 27.6 (27.2) · 19–37 | 14.3 (14.3) · 8–21 | 13.2 (13.3) · 8–19 | 12.3 (14.4) · 7–18 | 15.3 · 10–21 |
| Atajadas del portero | — | 3.7 · 1–7 | 4.5 · 2–8 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Manchester City Menos 2.5 | 1.26 | 78 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Sorpresa: gana el no favorito (48 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.32 | 72 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Manchester City +2 | 1.37 | 72 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (16 %) | Alta probabilidad |
| Córners | Córners 2.º tiempo Más 3.5 | 1.27 | 78 % | 78 % | Sorpresa: gana el no favorito (80 %) | Favorito golpea temprano y gana (73 %) | Alta probabilidad |
| Tarjetas | Tarjetas FC Barcelona Menos 2.5 | 1.26 | 75 % | 78 % | Favorito golpea temprano y gana (82 %) | Expulsión antes del 70′ (46 %) | Alta probabilidad · cuota por debajo de la justa |
| Faltas | Faltas Más 22.5 | 1.90 | 53 % | 53 % | Expulsión antes del 70′ (58 %) | Favorito golpea temprano y gana (50 %) | Justa |
| Remates | Remates Más 25.5 | 1.28 | 74 % | 75 % | Partido abierto (ambos marcan y 3+ goles) (81 %) | Favorito gana en partido trabado (59 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Más 9.5 | 1.28 | 74 % | 74 % | Partido abierto (ambos marcan y 3+ goles) (86 %) | Favorito gana en partido trabado (52 %) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar | Fueras de lugar Menos 7.5 | 1.25 | 77 % | 76 % | Expulsión antes del 70′ (79 %) | Favorito golpea temprano y gana (76 %) | Alta probabilidad |
| Saques de meta | Saques de meta Más 11.5 | 1.35 | 71 % | 70 % | Expulsión antes del 70′ (75 %) | Empate (68 %) | Alta probabilidad |
| Saques de banda | Saques de banda 1.er tiempo Menos 14.5 | 1.75 | 63 % | 63 % | Favorito gana en partido trabado (64 %) | Empate (62 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Joan Garcia atajadas 2+ | 1.30 | 73 % | 74 % | Empate (75 %) | Expulsión antes del 70′ (69 %) | Alta probabilidad |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 2.º tiempo Más 3.5 | 1.27 | 78 % | 76 % | 78 % | +0 pts | -1 % | 78 % | +0.8 | 1.32 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Manchester City Menos 2.5 | 1.26 | 78 % | 77 % | 77 % | +0 pts | -2 % | 78 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.36 | 78 % | 79 % | 78 % | -1 pts | +5 % | 66 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Tiros al arco Menos 14.5 | 1.25 | 77 % | 77 % | 77 % | +0 pts | -4 % | 69 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar Menos 7.5 | 1.25 | 77 % | 78 % | 76 % | +1 pts | -4 % | 76 % | +0.6 | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Menos 2.5 | 1.29 | 76 % | 75 % | 75 % | +1 pts | -1 % | 76 % | +0.6 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +1 pts | +11 % | 67 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Ambos 1+ tarjetas: Sí | 1.34 | 75 % | 72 % | 73 % | +2 pts | +1 % | 74 % | — | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 12.0 | 1.36 | 75 % | 75 % | 75 % | -0 pts | +2 % | 66 % | +0.6 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 9 % |
| Tarjetas FC Barcelona Menos 2.5 | 1.26 | 75 % | 77 % | 77 % | -2 pts | -6 % | 78 % | +0.6 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Manchester City Más 5.5 | 1.25 | 75 % | 78 % | 74 % | +1 pts | -6 % | 72 % | +0.6 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates Manchester City Menos 15.5 | 1.27 | 74 % | 76 % | 75 % | -0 pts | -5 % | 70 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Más 9.5 | 1.28 | 74 % | 76 % | 75 % | -1 pts | -5 % | 74 % | +0.7 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 25.5 | 1.28 | 74 % | 76 % | 74 % | -1 pts | -6 % | 75 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Joan Garcia atajadas 2+ | 1.30 | 73 % | 69 % | 74 % | -0 pts | -5 % | 74 % | +1.0 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Saques de meta Manchester City Menos 9.5 | 1.27 | 73 % | 76 % | 74 % | -1 pts | -8 % | 66 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Menos 2.25 | 1.37 | 73 % | 71 % | 71 % | +2 pts | -0 % | 73 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 13 % |
| Remates Menos 32.5 | 1.32 | 73 % | 73 % | 71 % | +2 pts | -4 % | 66 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Manchester City Más 10.5 | 1.28 | 73 % | 76 % | 73 % | -0 pts | -7 % | 76 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Goles Más 2.5 | 1.32 | 72 % | 74 % | 74 % | -2 pts | -4 % | 72 % | +0.7 | 1.42 | Empate | Alta probabilidad · ★ enfoque a favor |
| Fueras de lugar FC Barcelona Más 1.5 | 1.31 | 72 % | 74 % | 72 % | +0 pts | -5 % | 72 % | +0.6 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Ambos marcan: Sí | 1.32 | 72 % | 73 % | 74 % | -2 pts | -4 % | 72 % | — | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 73 % | -0 pts | +4 % | 66 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Fueras de lugar FC Barcelona Menos 3.5 | 1.32 | 72 % | 73 % | 72 % | +0 pts | -5 % | 69 % | +0.4 | 1.43 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Manchester City +2 | 1.37 | 72 % | 71 % | 71 % | +1 pts | -2 % | 72 % | — | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Joan Garcia atajadas 6+ | 11.50 | 12 % | 8 % | 11 % | +1 pts | +36 % | 12 % | -0.8 | 10.14 | Favorito gana en partido trabado | Valor frágil (depende de un guion) |
| Joan Garcia atajadas 5+ | 6.20 | 20 % | 14 % | 20 % | +1 pts | +25 % | 20 % | -0.3 | 5.50 | Expulsión antes del 70′ | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.00 | 39 % | 37 % | 39 % | +0 pts | +18 % | 33 % | -0.2 | 2.68 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.95 | 60 % | 56 % | 59 % | +1 pts | +16 % | 50 % | +0.2 | 1.74 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 3.0 | 5.30 | 21 % | 20 % | 21 % | +1 pts | +12 % | 17 % | -0.7 | 5.21 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Joan Garcia atajadas 4+ | 3.35 | 33 % | 27 % | 33 % | +0 pts | +12 % | 33 % | +0.1 | 3.18 | Expulsión antes del 70′ | Valor |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +1 pts | +11 % | 67 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Saques de banda 1.er tiempo Menos 14.5 | 1.75 | 63 % | 54 % | 63 % | -0 pts | +10 % | 63 % | +0.5 | 1.64 | Empate | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Más 10.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +6 % | 43 % | +0.0 | 2.22 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.80 | 59 % | 61 % | 59 % | -0 pts | +6 % | 48 % | +0.2 | 1.76 | Favorito golpea temprano y gana | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Más 3.0 | 1.36 | 78 % | 79 % | 78 % | -1 pts | +5 % | 66 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 87 % | 84 % | 87 % | +1 pts | +5 % | 80 % | +1.2 | 1.18 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Más 9.0 | 1.75 | 60 % | 60 % | 60 % | -0 pts | +5 % | 54 % | +0.3 | 1.73 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners Menos 10.0 | 2.00 | 52 % | 53 % | 52 % | -0 pts | +5 % | 44 % | -0.0 | 1.99 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 73 % | -0 pts | +4 % | 66 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.60 | 65 % | 65 % | 65 % | -0 pts | +3 % | 55 % | +0.3 | 1.60 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Joan Garcia atajadas 6+ 0.9 % de la banca; Joan Garcia atajadas 5+ 1.2 % de la banca; Córners 1.er tiempo Menos 4.0 2.2 % de la banca; Córners 1.er tiempo Menos 5.0 4.3 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Joan Garcia atajadas 4+ 1.3 % de la banca; Córners 1.er tiempo Menos 6.0 6.0 % de la banca; Saques de banda 1.er tiempo Menos 14.5 3.4 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Goles Menos 5.5 + Tarjetas FC Barcelona Más 0.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.21 | 8 % | Empate | 53 % |
| Ambos 1+ tarjetas: Sí + Goles Menos 5.5 + Tarjetas Más 1.5 | 62 % | 63 % | 58 % | 1.62 | 1.67 | 1.15 | 8 % | Empate | 53 % |
| Goles 2.º tiempo Menos 2.5 + Tiros al arco Menos 16.5 | 62 % | 61 % | 57 % | 1.61 | 1.66 | 1.05 | 6 % | Empate | 44 % |
| Goles 2.º tiempo Menos 2.5 + Córners Menos 15.5 + Tiros al arco Menos 16.5 | 59 % | 58 % | 55 % | 1.69 | 1.74 | 1.06 | 7 % | Empate | 42 % |
| Tarjetas 1.er tiempo Más 0.5 + Goles Manchester City Menos 3.5 + Córners Menos 15.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 7 % | Expulsión antes del 70′ | 52 % |
| Hándicap Manchester City +3 + Tarjetas 1.er tiempo Más 0.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Expulsión antes del 70′ | 60 % |
| Córners 1.er tiempo Menos 5.5 + Tiros al arco FC Barcelona Menos 9.5 | 60 % | 61 % | 56 % | 1.66 | 1.71 | 1.02 | 7 % | Empate | 55 % |
| Tarjetas Más 1.5 + Córners 1.er tiempo Menos 5.5 | 60 % | 62 % | 56 % | 1.67 | 1.72 | 1.0 | 7 % | Expulsión antes del 70′ | 58 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.