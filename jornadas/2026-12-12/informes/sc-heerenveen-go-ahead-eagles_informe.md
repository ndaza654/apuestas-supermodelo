# SC Heerenveen - Go Ahead Eagles
Países Bajos Eredivisie · 2026-12-12 12:45

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** SC Heerenveen · primer gol: local 64 %, visitante 34 %, nadie 3 % · gol del favorito antes del 35′: 46 %

**Base de la liga:** Países Bajos Eredivisie · 3.14 goles/partido, Más 2.5 61 %, ambos marcan 57 % · córners 10.4 · tarjetas (amarilla 1, roja 2) 3.3 (1257 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | SC Heerenveen favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro que saca más tarjetas que la liga |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 42 % |
| Sorpresa: gana el no favorito | 17 % |
| Favorito golpea temprano y gana | 12 % |
| Empate | 11 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 8 % |

## Lo que cambió el contexto
- Árbitro Gozubuyuk S.: 4.9 tarjetas/partido contra 3.29 de la liga (prior de la liga (Países Bajos Eredivisie)) en 168 partidos → tarjetas ×1.21 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.24 | 17.9 | 6.2 | 5.3 | 9.9 | 1.7 |
| visitante | 1.31 | 12.9 | 4.3 | 5.3 | 10.4 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.6 (3.5) · 1–6 | 2.2 (2.2) · 1–4 | 1.3 (1.3) · 0–3 | 1.6 (1.5) · 0–3 | 1.9 (2.0) · 0–4 |
| Córners | 10.7 (10.7) · 6–15 | 5.4 · 2–9 | 5.3 · 2–9 | 4.8 (5.2) · 2–8 | 5.9 (5.6) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.9 (3.5) · 1–7 | 1.7 (1.6) · 0–3 | 2.2 (2.0) · 1–4 | 1.4 (1.3) · 0–3 | 2.6 · 0–5 |
| Remates | 30.7 (30.5) · 23–39 | 17.9 (17.9) · 11–25 | 12.8 (12.9) · 8–19 | 13.9 · 9–19 | 16.8 · 11–23 |
| Tiros al arco | 10.5 (10.5) · 6–15 | 6.1 (6.2) · 3–10 | 4.4 (4.3) · 2–7 | 4.8 · 2–8 | 5.7 · 3–9 |
| Faltas | 20.3 · 15–26 | 9.9 · 6–14 | 10.5 · 6–15 | 9.1 · 5–13 | 11.2 · 7–16 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.9 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 40.0 · 29–52 | 20.0 · 12–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.0 · 1–6 | 3.9 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.25 | 79 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (30 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.44 | 67 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Go Ahead Eagles +1.75 | 1.39 | 71 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (16 %) | Alta probabilidad · asiática: devuelve 9 % |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.30 | 82 % | 74 % | Favorito gana en partido trabado (77 %) | Partido abierto (ambos marcan y 3+ goles) (74 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.38 | 75 % | 73 % | Expulsión antes del 70′ (87 %) | Favorito golpea temprano y gana (69 %) | Alta probabilidad · Contexto a favor (+4 pts) · Valor |
| Remates | Remates Más 26.5 | 1.27 | 75 % | 78 % | Partido abierto (ambos marcan y 3+ goles) (83 %) | Empate (63 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 8.5 | 1.34 | 72 % | 72 % | Partido abierto (ambos marcan y 3+ goles) (85 %) | Empate (47 %) | Alta probabilidad |
| Jugadores | Victor Edvardsen anota o asiste | 3.15 | 31 % | 39 % | Sorpresa: gana el no favorito (51 %) | Favorito golpea temprano y gana (0 %) | Justa |
| Quién saca más | Más tarjetas: Go Ahead Eagles | 1.95 | 49 % | 48 % | Expulsión antes del 70′ (54 %) | Favorito golpea temprano y gana (46 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.30 | 82 % | 80 % | 83 % | -0 pts | +7 % | 74 % | +1.0 | 1.25 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 3.0 | 1.27 | 82 % | 82 % | 82 % | -0 pts | +4 % | 70 % | +0.8 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Goles 1.er tiempo Más 0.5 | 1.25 | 79 % | 78 % | 79 % | +0 pts | -1 % | 79 % | +0.9 | 1.30 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.0 | 1.30 | 79 % | 78 % | 79 % | -0 pts | +2 % | 73 % | +0.8 | 1.31 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 9 % |
| Córners Menos 13.0 | 1.32 | 77 % | 77 % | 77 % | -0 pts | +2 % | 68 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.5 | 1.30 | 76 % | 74 % | 77 % | -1 pts | -2 % | 74 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Menos 34.5 | 1.26 | 76 % | 77 % | 75 % | +1 pts | -5 % | 69 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Más 26.5 | 1.27 | 75 % | 76 % | 75 % | -0 pts | -5 % | 78 % | +0.7 | 1.37 | Empate | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.33 | 75 % | 74 % | 75 % | +0 pts | -0 % | 75 % | +0.7 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Remates SC Heerenveen Más 14.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -6 % | 74 % | +0.6 | 1.37 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Ambos 1+ tarjetas: Sí | 1.38 | 75 % | 70 % | 71 % | +4 pts | +3 % | 73 % | — | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · Valor |
| Tiros al arco Menos 12.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 63 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Go Ahead Eagles Más 0.5 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -3 % | 74 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Remates SC Heerenveen Menos 20.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -6 % | 69 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 75 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.27 | 73 % | 76 % | 73 % | -0 pts | -7 % | 73 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco SC Heerenveen Menos 7.5 | 1.33 | 72 % | 72 % | 72 % | +0 pts | -4 % | 62 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Go Ahead Eagles Menos 5.5 | 1.32 | 72 % | 73 % | 73 % | -0 pts | -5 % | 51 % | +0.5 | 1.43 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 12.5 | 1.32 | 72 % | 73 % | 72 % | -0 pts | -5 % | 70 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco SC Heerenveen Más 4.5 | 1.31 | 72 % | 74 % | 72 % | -0 pts | -6 % | 53 % | +0.6 | 1.43 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 4.5 | 1.36 | 72 % | 71 % | 71 % | +1 pts | -2 % | 72 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Más 2.5 | 1.45 | 72 % | 66 % | 66 % | +6 pts | +4 % | 69 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+6 pts) · Valor |
| Tiros al arco Más 8.5 | 1.34 | 72 % | 72 % | 71 % | +0 pts | -4 % | 72 % | +0.6 | 1.44 | Empate | Alta probabilidad |
| Hándicap Go Ahead Eagles +1.75 | 1.39 | 71 % | 70 % | 71 % | -0 pts | -2 % | 71 % | — | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 9 % |
| Remates Go Ahead Eagles Más 10.5 | 1.32 | 70 % | 73 % | 71 % | -1 pts | -8 % | 76 % | +0.5 | 1.47 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 3.5 | 2.00 | 53 % | 46 % | 46 % | +7 pts | +6 % | 49 % | +0.2 | 1.96 | Favorito golpea temprano y gana | Contexto a favor (+7 pts) · Valor |
| Tarjetas Más 4.5 | 2.95 | 36 % | 30 % | 29 % | +6 pts | +5 % | 31 % | -0.3 | 2.98 | Favorito golpea temprano y gana | Contexto a favor (+6 pts) |
| Tarjetas Más 2.5 | 1.45 | 72 % | 66 % | 66 % | +6 pts | +4 % | 69 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+6 pts) · Valor |
| Ambos 2+ tarjetas: Sí | 2.80 | 37 % | 31 % | 32 % | +6 pts | +4 % | 34 % | — | 2.85 | Favorito golpea temprano y gana | Contexto a favor (+6 pts) |
| Tarjetas SC Heerenveen Más 1.5 | 2.02 | 51 % | 46 % | 46 % | +5 pts | +3 % | 48 % | +0.2 | 2.04 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) |
| Tarjetas Go Ahead Eagles Más 1.5 | 1.60 | 65 % | 59 % | 59 % | +5 pts | +4 % | 63 % | +0.5 | 1.59 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · Valor |
| Ambos 1+ tarjetas: Sí | 1.38 | 75 % | 70 % | 71 % | +4 pts | +3 % | 73 % | — | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · Valor |
| Tarjetas 1.er tiempo Más 1.5 | 2.47 | 39 % | 36 % | 35 % | +4 pts | -3 % | 34 % | -0.1 | 2.68 | Favorito gana en partido trabado | Contexto a favor (+4 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Giovanni van Zwam anota o asiste | 10.50 | 12 % | 8 % | 12 % | -0 pts | +22 % | 15 % | — | 10.38 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Julius Dirksen anota o asiste | 9.00 | 14 % | 10 % | 14 % | -0 pts | +22 % | 17 % | — | 8.70 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Go Ahead Eagles Más 7.5 | 7.40 | 16 % | 13 % | 16 % | +0 pts | +20 % | 12 % | -0.8 | 7.02 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Joris Kramer anota o asiste | 8.25 | 15 % | 11 % | 14 % | +0 pts | +20 % | 19 % | — | 7.99 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Go Ahead Eagles Más 6.5 | 4.80 | 24 % | 19 % | 25 % | -0 pts | +18 % | 19 % | -0.4 | 4.45 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 3.55 | 33 % | 31 % | 33 % | +0 pts | +17 % | 27 % | -0.4 | 3.22 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Más corners: Go Ahead Eagles | 3.35 | 35 % | 25 % | 34 % | +1 pts | +17 % | 28 % | — | 3.04 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 5.0 | 2.20 | 52 % | 50 % | 53 % | -0 pts | +15 % | 44 % | +0.1 | 1.98 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Sam Kersten anota o asiste | 6.40 | 18 % | 14 % | 18 % | +0 pts | +14 % | 9 % | — | 6.34 | Empate | Valor frágil (depende de un guion) |
| Córners Go Ahead Eagles Más 5.5 | 3.05 | 37 % | 31 % | 37 % | +0 pts | +12 % | 31 % | -0.1 | 2.87 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 70 % | 67 % | 70 % | -1 pts | +11 % | 60 % | +0.5 | 1.48 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 7.0 | 1.30 | 82 % | 80 % | 83 % | -0 pts | +7 % | 74 % | +1.0 | 1.25 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Go Ahead Eagles Más 4.5 | 2.07 | 52 % | 45 % | 51 % | +1 pts | +7 % | 46 % | +0.3 | 2.01 | Expulsión antes del 70′ | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Tarjetas Más 3.5 | 2.00 | 53 % | 46 % | 46 % | +7 pts | +6 % | 49 % | +0.2 | 1.96 | Favorito golpea temprano y gana | Contexto a favor (+7 pts) · Valor |
| Córners 1.er tiempo Más 4.0 | 1.62 | 65 % | 67 % | 65 % | -0 pts | +6 % | 52 % | +0.4 | 1.58 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 10.0 | 2.42 | 43 % | 43 % | 43 % | -0 pts | +5 % | 36 % | -0.2 | 2.42 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +5 % | 50 % | +0.2 | 1.85 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.87 | 56 % | 56 % | 56 % | -0 pts | +5 % | 47 % | +0.1 | 1.85 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.53 | 68 % | 68 % | 68 % | +0 pts | +4 % | 62 % | +0.5 | 1.51 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas Más 2.5 | 1.45 | 72 % | 66 % | 66 % | +6 pts | +4 % | 69 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+6 pts) · Valor |
| Córners 1.er tiempo Más 3.0 | 1.27 | 82 % | 82 % | 82 % | -0 pts | +4 % | 70 % | +0.8 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Tarjetas Go Ahead Eagles Más 1.5 | 1.60 | 65 % | 59 % | 59 % | +5 pts | +4 % | 63 % | +0.5 | 1.59 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · Valor |
| Córners Menos 12.0 | 1.53 | 68 % | 68 % | 68 % | -0 pts | +3 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Ambos 1+ tarjetas: Sí | 1.38 | 75 % | 70 % | 71 % | +4 pts | +3 % | 73 % | — | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · Valor |

Kelly ¼ (dato informativo, no una orden de stake): Giovanni van Zwam anota o asiste 0.6 % de la banca; Julius Dirksen anota o asiste 0.7 % de la banca; Córners Go Ahead Eagles Más 7.5 0.8 % de la banca; Joris Kramer anota o asiste 0.7 % de la banca; Córners Go Ahead Eagles Más 6.5 1.1 % de la banca; Córners 1.er tiempo Menos 4.0 1.7 % de la banca; Más corners: Go Ahead Eagles 1.8 % de la banca; Córners 1.er tiempo Menos 5.0 3.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 2.5 + Ambos 1+ tarjetas: Sí + Córners Más 5.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.22 | 9 % | Expulsión antes del 70′ | 61 % |
| Tarjetas Más 2.5 + Ambos 1+ tarjetas: Sí + Goles SC Heerenveen Menos 4.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.23 | 10 % | Expulsión antes del 70′ | 58 % |
| Goles 1.er tiempo Más 0.5 + Tiros al arco Go Ahead Eagles Más 1.5 + Ambos marcan: Sí | 57 % | 58 % | 53 % | 1.75 | 1.80 | 1.17 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 60 % |
| Hándicap SC Heerenveen +2 + Tiros al arco Go Ahead Eagles Más 1.5 + Ambos marcan: Sí | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.07 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 48 % |
| Goles 2.º tiempo Menos 2.5 + Córners Más 5.5 + Tiros al arco Menos 14.5 | 60 % | 60 % | 56 % | 1.66 | 1.71 | 1.05 | 7 % | Empate | 44 % |
| Córners 1.er tiempo Menos 8.5 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Menos 14.5 | 59 % | 60 % | 55 % | 1.68 | 1.73 | 1.06 | 7 % | Empate | 42 % |
| Goles Menos 5.5 + SC Heerenveen o empate + Tiros al arco SC Heerenveen Menos 9.5 | 62 % | 62 % | 58 % | 1.60 | 1.65 | 1.01 | 6 % | Empate | 0 % |
| Córners Go Ahead Eagles Más 3.5 + Hándicap SC Heerenveen +2 + Goles Go Ahead Eagles Menos 3.5 | 62 % | 67 % | 57 % | 1.62 | 1.67 | 1.02 | 9 % | Favorito golpea temprano y gana | 39 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.