# Real Betis Balompié - Como 1907
Champions League Champions League · 2026-12-09 12:45

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Real Betis Balompié · primer gol: local 49 %, visitante 47 %, nadie 4 % · gol del favorito antes del 35′: 32 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), 1.er tiempo (Menos) y empate al descanso, Ambos marcan, Empate / doble oportunidad / HT-FT X, Tarjetas y faltas (Más). Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles; parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Tarjetas y faltas (Más) | ✅ favorece | árbitro sin dato; los dos se juegan algo importante; parejo: más duelos y más faltas |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 32 % |
| Partido abierto (ambos marcan y 3+ goles) | 30 % |
| Empate | 14 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 7 % |
| Favorito golpea temprano y gana | 7 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.59 | 13.9 | 4.9 | 4.6 | 11.8 | 2.5 |
| visitante | 1.55 | 14.9 | 5.1 | 4.5 | 11.8 | 2.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.2) · 1–5 | 1.6 (1.6) · 0–3 | 1.6 (1.6) · 0–3 | 1.4 (1.4) · 0–3 | 1.8 (1.9) · 0–4 |
| Córners | 9.1 (9.1) · 5–13 | 4.6 (4.6) · 2–8 | 4.5 (4.5) · 2–8 | 4.0 (4.4) · 2–7 | 5.0 (4.8) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 5.0 (4.7) · 2–8 | 2.5 (2.4) · 1–5 | 2.5 (2.4) · 1–5 | 1.7 (1.7) · 0–3 | 3.3 · 1–6 |
| Remates | 28.9 (28.6) · 21–37 | 14.0 (13.9) · 8.9–20 | 14.9 (14.9) · 9–21 | 12.9 · 8–18 | 16.1 · 11–22 |
| Tiros al arco | 10.0 (10.0) · 6–14 | 4.9 (4.9) · 2–8 | 5.1 (5.1) · 2–8 | 4.5 (4.6) · 2–7 | 5.6 · 3–9 |
| Faltas | 23.6 (23.0) · 17–30 | 11.8 (11.5) · 8–16 | 11.8 (11.5) · 7–16 | 10.6 · 6–15 | 13.0 · 9–18 |
| Fueras de lugar | 3.9 (4.0) · 1–7 | 1.9 (1.9) · 0–4 | 2.1 (2.1) · 0–4 | 1.7 (2.1) · 0–4 | 2.2 · 0–4 |
| Saques de meta | 14.6 (14.6) · 9–21 | 7.0 (7.0) · 3–11 | 7.6 (7.6) · 3–12 | 6.5 (6.8) · 3–10 | 8.1 · 4–12 |
| Saques de banda | 30.3 (30.2) · 21–40 | 14.6 (14.6) · 9–21 | 15.7 (15.6) · 9–23 | 13.5 (15.9) · 8–19 | 16.8 · 11–23 |
| Atajadas del portero | — | 3.6 · 1–6 | 3.3 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.26 | 79 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (64 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.47 | 64 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.26 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.31 | 83 % | 74 % | Favorito gana en partido trabado (79 %) | Partido abierto (ambos marcan y 3+ goles) (74 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas | Tarjetas 1.er tiempo Menos 2.5 | 1.31 | 74 % | 78 % | Favorito golpea temprano y gana (79 %) | Expulsión antes del 70′ (40 %) | Alta probabilidad |
| Faltas | Faltas Más 22.5 | 1.80 | 58 % | 57 % | Expulsión antes del 70′ (63 %) | Favorito golpea temprano y gana (56 %) | Contexto a favor (+6 pts) |
| Remates | Remates Más 24.5 | 1.26 | 77 % | 70 % | Partido abierto (ambos marcan y 3+ goles) (86 %) | Favorito gana en partido trabado (68 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Como 1907 Más 3.5 | 1.29 | 74 % | 62 % | Sorpresa: gana el no favorito (88 %) | Favorito gana en partido trabado (44 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Real Betis Balompié Menos 2.5 | 1.32 | 73 % | 71 % | Favorito golpea temprano y gana (76 %) | Sorpresa: gana el no favorito (71 %) | Alta probabilidad |
| Saques de meta | Saques de meta Como 1907 Menos 9.5 | 1.25 | 75 % | 70 % | Favorito golpea temprano y gana (84 %) | Sorpresa: gana el no favorito (70 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 1.91 | 59 % | 59 % | Empate (60 %) | Expulsión antes del 70′ (58 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Alvaro Valles atajadas 4+ | 2.30 | 41 % | 41 % | Sorpresa: gana el no favorito (43 %) | Expulsión antes del 70′ (38 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 6.0 | 1.31 | 83 % | 80 % | 82 % | +1 pts | +9 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Goles Menos 4.5 | 1.26 | 79 % | 78 % | 78 % | +1 pts | -0 % | 79 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Más 24.5 | 1.26 | 77 % | 77 % | 76 % | +1 pts | -3 % | 70 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.31 | 77 % | 74 % | 75 % | +1 pts | +0 % | 75 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 11.0 | 1.37 | 76 % | 75 % | 75 % | +1 pts | +4 % | 66 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| No hay empate | 1.26 | 76 % | 75 % | 74 % | +1 pts | -5 % | 76 % | — | 1.36 | Empate | Alta probabilidad · ★ enfoque a favor |
| Saques de meta Como 1907 Menos 9.5 | 1.25 | 75 % | 78 % | 76 % | -0 pts | -6 % | 70 % | +0.6 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Menos 6.5 | 1.25 | 75 % | 78 % | 78 % | -3 pts | -6 % | 76 % | +0.6 | 1.37 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Real Betis Balompié Menos 16.5 | 1.25 | 75 % | 78 % | 76 % | -1 pts | -6 % | 68 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 32.5 | 1.25 | 75 % | 78 % | 76 % | -1 pts | -6 % | 65 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 7.0 | 1.40 | 75 % | 74 % | 75 % | -0 pts | +4 % | 67 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas 1.er tiempo Menos 2.5 | 1.31 | 74 % | 74 % | 76 % | -2 pts | -2 % | 78 % | +0.6 | 1.38 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.30 | 74 % | 75 % | 75 % | -1 pts | -3 % | 74 % | +0.8 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Remates Como 1907 Menos 17.5 | 1.26 | 74 % | 77 % | 75 % | -1 pts | -7 % | 69 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Como 1907 Más 3.5 | 1.29 | 74 % | 75 % | 74 % | -0 pts | -5 % | 62 % | +0.7 | 1.40 | Favorito gana en partido trabado | Alta probabilidad |
| Tiros al arco Como 1907 Menos 6.5 | 1.30 | 74 % | 74 % | 74 % | -0 pts | -4 % | 60 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.35 | 73 % | 72 % | 73 % | +1 pts | -1 % | 74 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Saques de meta Como 1907 Más 5.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -7 % | 70 % | +0.6 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Real Betis Balompié Menos 2.5 | 1.32 | 73 % | 73 % | 72 % | +1 pts | -4 % | 71 % | +0.4 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.36 | 72 % | 71 % | 72 % | +0 pts | -2 % | 72 % | +0.7 | 1.43 | Expulsión antes del 70′ | Alta probabilidad |
| Fueras de lugar Más 2.5 | 1.31 | 72 % | 74 % | 73 % | -1 pts | -6 % | 71 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Angel Ortiz faltas cometidas 1+ | 1.25 | 72 % | 71 % | 71 % | +1 pts | -10 % | 71 % | — | 1.43 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Pablo Fornals remates 1+ | 1.25 | 72 % | 71 % | 71 % | +1 pts | -11 % | 71 % | — | 1.44 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 25.5 | 1.36 | 72 % | 71 % | 70 % | +2 pts | -3 % | 64 % | +0.6 | 1.44 | Favorito gana en partido trabado | Alta probabilidad |
| Saques de meta Real Betis Balompié Menos 8.5 | 1.32 | 72 % | 73 % | 72 % | -0 pts | -6 % | 69 % | +0.4 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Faltas Más 22.5 | 1.80 | 58 % | 52 % | 52 % | +6 pts | +4 % | 57 % | +0.2 | 1.80 | Favorito golpea temprano y gana | Contexto a favor (+6 pts) |
| Faltas Como 1907 Más 11.5 | 1.93 | 52 % | 48 % | 47 % | +4 pts | -0 % | 49 % | +0.1 | 2.01 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.42 | 49 % | 46 % | 48 % | +1 pts | +18 % | 38 % | -0.0 | 2.14 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 20 % |
| Córners 1.er tiempo Menos 5.0 | 1.67 | 69 % | 65 % | 68 % | +1 pts | +16 % | 58 % | +0.5 | 1.49 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners 1.er tiempo Menos 3.0 | 4.20 | 27 % | 26 % | 27 % | +0 pts | +15 % | 22 % | -0.5 | 3.94 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 19 % |
| Saques de banda 1.er tiempo Menos 15.5 | 1.91 | 59 % | 49 % | 59 % | -0 pts | +13 % | 59 % | +0.5 | 1.75 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 6.0 | 1.31 | 83 % | 80 % | 82 % | +1 pts | +9 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 3.0 | 1.52 | 71 % | 72 % | 71 % | -1 pts | +7 % | 56 % | +0.5 | 1.46 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.72 | 62 % | 61 % | 62 % | -0 pts | +6 % | 54 % | +0.3 | 1.68 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 2.20 | 48 % | 48 % | 48 % | -0 pts | +5 % | 42 % | +0.0 | 2.18 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Menos 9.0 | 2.05 | 51 % | 51 % | 51 % | +0 pts | +5 % | 42 % | -0.0 | 2.03 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 10.0 | 1.62 | 65 % | 64 % | 64 % | +1 pts | +5 % | 54 % | +0.3 | 1.59 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.20 | 87 % | 86 % | 88 % | -0 pts | +5 % | 73 % | +1.0 | 1.18 | Empate | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners Más 7.0 | 1.40 | 75 % | 74 % | 75 % | -0 pts | +4 % | 67 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 7.0 | 1.14 | 91 % | 88 % | 90 % | +1 pts | +4 % | 84 % | +1.4 | 1.13 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |
| Córners Menos 11.0 | 1.37 | 76 % | 75 % | 75 % | +1 pts | +4 % | 66 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Más 6.0 | 1.21 | 85 % | 84 % | 85 % | +0 pts | +3 % | 77 % | +1.0 | 1.21 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 9 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 3.2 % de la banca; Córners 1.er tiempo Menos 5.0 5.8 % de la banca; Córners 1.er tiempo Menos 3.0 1.2 % de la banca; Saques de banda 1.er tiempo Menos 15.5 3.6 % de la banca; Córners 1.er tiempo Menos 6.0 7.3 % de la banca; Córners 1.er tiempo Más 3.0 3.5 % de la banca; Córners Más 8.0 2.1 % de la banca; Córners Más 9.0 1.1 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 + Goles Real Betis Balompié Menos 3.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.13 | 8 % | Expulsión antes del 70′ | 55 % |
| Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 + Tiros al arco Menos 14.5 | 61 % | 62 % | 57 % | 1.64 | 1.68 | 1.13 | 8 % | Expulsión antes del 70′ | 55 % |
| Goles Menos 3.5 + Córners Más 4.5 + Tiros al arco Menos 14.5 | 60 % | 56 % | 55 % | 1.68 | 1.73 | 1.12 | 6 % | Empate | 25 % |
| Goles Menos 3.5 + Córners Más 4.5 | 62 % | 58 % | 57 % | 1.63 | 1.67 | 1.05 | 5 % | Empate | 27 % |
| Tarjetas Como 1907 Más 1.5 + Goles Como 1907 Menos 3.5 + Hándicap Como 1907 +3 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.01 | 7 % | Expulsión antes del 70′ | 58 % |
| Goles Real Betis Balompié Menos 3.5 + Tarjetas Real Betis Balompié Más 1.5 + Córners Real Betis Balompié Menos 8.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.01 | 7 % | Expulsión antes del 70′ | 56 % |
| Goles Como 1907 Menos 3.5 + Tarjetas Real Betis Balompié Más 1.5 + Hándicap Como 1907 +3 | 62 % | 64 % | 58 % | 1.61 | 1.65 | 1.01 | 7 % | Expulsión antes del 70′ | 57 % |
| Córners 1.er tiempo Menos 4.5 + Goles 1.er tiempo Menos 3.5 | 58 % | 59 % | 53 % | 1.74 | 1.79 | 1.0 | 7 % | Favorito gana en partido trabado | 52 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.