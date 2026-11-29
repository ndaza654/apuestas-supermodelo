# Cruz Azul - Club León
México Liga MX · 2026-11-29 22:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Cruz Azul · primer gol: local 62 %, visitante 33 %, nadie 4 % · gol del favorito antes del 35′: 43 %

**Base de la liga:** México Liga MX · 2.83 goles/partido, Más 2.5 55 %, ambos marcan 57 % (740 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 24 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Cruz Azul favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | 4 jugadores con titularidad dudosa: esperar el once |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 36 % |
| Sorpresa: gana el no favorito | 17 % |
| Empate | 14 % |
| Favorito golpea temprano y gana | 13 % |
| Favorito gana en partido trabado | 11 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.97 | 17.5 | 5.8 | 5.3 | 11.8 | 1.8 |
| visitante | 1.14 | 11.4 | 4.1 | 5.3 | 11.8 | 2.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.1) · 1–5 | 2.0 (2.0) · 0–4 | 1.1 (1.1) · 0–3 | 1.4 (1.4) · 0–3 | 1.7 (1.7) · 0–3 |
| Córners | 10.6 (10.5) · 6–15 | 5.3 · 2–9 | 5.3 · 2–9 | 4.7 (5.1) · 2–8 | 5.8 (5.5) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.2 (4.1) · 1–7 | 1.8 (1.8) · 0–4 | 2.4 (2.4) · 1–4 | 1.4 (1.5) · 0–3 | 2.7 · 1–5 |
| Remates | 29.1 (28.7) · 21–37 | 17.5 (17.5) · 11–24 | 11.6 (11.4) · 7–17 | 13.1 · 8–18 | 15.9 · 11–22 |
| Tiros al arco | 10.0 (9.9) · 6–14 | 5.8 (5.8) · 3–9 | 4.1 (4.1) · 1–7 | 4.5 · 2–7 | 5.5 · 3–9 |
| Faltas | 23.8 · 18–30 | 11.9 · 8–17 | 11.9 · 8–16 | 10.6 · 7–15 | 13.2 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.1 · 4–13 | 7.9 · 4–13 | 7.1 · 3–11 | 8.9 · 5–13 |
| Saques de banda | 40.0 · 29–52 | 20.0 · 12–28 | 20.1 · 12–28 | 17.9 · 11–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.0 · 1–6 | 3.9 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.30 | 75 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (30 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.60 | 60 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Club León +1.5 | 1.45 | 67 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (22 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.28 | 84 % | 75 % | Favorito gana en partido trabado (78 %) | Partido abierto (ambos marcan y 3+ goles) (75 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.28 | 77 % | 72 % | Expulsión antes del 70′ (88 %) | Favorito golpea temprano y gana (72 %) | Alta probabilidad |
| Remates | Remates Cruz Azul Menos 18.5 | 1.53 | 62 % | 56 % | Favorito golpea temprano y gana (68 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Cara |
| Tiros al arco | Tiros al arco Club León Menos 5.5 | 1.26 | 76 % | 58 % | Favorito gana en partido trabado (92 %) | Sorpresa: gana el no favorito (58 %) | Alta probabilidad |
| Jugadores | Carlos Rodríguez anota o asiste | 2.75 | 35 % | 17 % | Partido abierto (ambos marcan y 3+ goles) (47 %) | Empate (17 %) | Cara |
| Quién saca más | Más corners: Club León | 3.70 | 34 % | 27 % | Favorito golpea temprano y gana (41 %) | Sorpresa: gana el no favorito (27 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 24 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.28 | 84 % | 81 % | 84 % | +0 pts | +7 % | 75 % | +1.0 | 1.23 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.28 | 81 % | 82 % | 81 % | +0 pts | +4 % | 67 % | +0.8 | 1.27 | Empate | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners Menos 13.0 | 1.29 | 78 % | 78 % | 78 % | +0 pts | +1 % | 70 % | +0.7 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners Más 8.0 | 1.33 | 78 % | 77 % | 78 % | +0 pts | +3 % | 68 % | +0.7 | 1.33 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 76 % | +0.8 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Ambos 1+ tarjetas: Sí | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 72 % | — | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Club León Menos 5.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 58 % | +0.6 | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.30 | 75 % | 75 % | 75 % | +0 pts | -2 % | 75 % | +0.8 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles 2.º tiempo Menos 2.5 | 1.30 | 75 % | 75 % | 75 % | +0 pts | -3 % | 75 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 12.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -5 % | 72 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.28 | 72 % | 76 % | 72 % | +0 pts | -8 % | 70 % | +0.6 | 1.43 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.5 | 1.33 | 72 % | 73 % | 72 % | +0 pts | -5 % | 69 % | +0.6 | 1.44 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +12 % | 63 % | +0.6 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Nicolas Ibanez tiros al arco 1+ | 1.26 | 71 % | 71 % | 71 % | +0 pts | -11 % | 62 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.75 | 1.40 | 70 % | 70 % | 70 % | +0 pts | -1 % | 70 % | +0.6 | 1.46 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Jose Paradela remates 2+ | 1.26 | 70 % | 71 % | 70 % | +0 pts | -12 % | 67 % | — | 1.47 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Gonzalo Piovi remates 1+ | 1.27 | 70 % | 70 % | 70 % | +0 pts | -11 % | 69 % | — | 1.47 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Andres Montano tiros al arco 1+ | 1.26 | 70 % | 71 % | 70 % | +0 pts | -12 % | 61 % | — | 1.48 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 12.0 | 1.50 | 69 % | 69 % | 69 % | +0 pts | +4 % | 60 % | +0.4 | 1.49 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Carlos Rotondi remates 2+ | 1.26 | 69 % | 71 % | 69 % | +0 pts | -13 % | 65 % | — | 1.49 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Club León Más 0.5 | 1.40 | 69 % | 69 % | 69 % | +0 pts | -4 % | 69 % | +0.6 | 1.50 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Goles Cruz Azul Menos 2.5 | 1.39 | 68 % | 69 % | 68 % | +0 pts | -5 % | 68 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Club León Menos 1.5 | 1.40 | 68 % | 69 % | 68 % | +0 pts | -4 % | 68 % | +0.3 | 1.50 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 1.er tiempo Menos 1.75 | 1.42 | 68 % | 69 % | 68 % | +0 pts | -4 % | 68 % | +0.3 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % |
| Goles Más 2.25 | 1.45 | 68 % | 67 % | 68 % | +0 pts | -2 % | 68 % | +0.5 | 1.52 | Empate | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Valentin Gauthier anota o asiste | 14.50 | 10 % | 6 % | 10 % | +0 pts | +39 % | 0 % | — | 13.18 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Ivan Rodriguez anota o asiste | 11.50 | 12 % | 8 % | 12 % | +0 pts | +33 % | 0 % | — | 10.43 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Juan Guevara anota o asiste | 11.75 | 11 % | 7 % | 11 % | +0 pts | +32 % | 0 % | — | 10.83 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Santiago Colombatto anota o asiste | 10.50 | 12 % | 8 % | 12 % | +0 pts | +30 % | 0 % | — | 9.68 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Club León Más 6.5 | 5.50 | 23 % | 17 % | 23 % | +0 pts | +28 % | 19 % | -0.4 | 4.70 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Club León Más 7.5 | 8.25 | 15 % | 11 % | 15 % | +0 pts | +27 % | 12 % | -0.8 | 7.45 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Más corners: Club León | 3.70 | 34 % | 22 % | 34 % | +0 pts | +24 % | 27 % | — | 3.16 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 24 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Sebastián Vegas anota o asiste | 10.25 | 12 % | 8 % | 12 % | +0 pts | +22 % | 0 % | — | 10.11 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Christopher Kevin Mora Espinoza anota o asiste | 10.25 | 12 % | 8 % | 12 % | +0 pts | +21 % | 0 % | — | 10.15 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Club León Más 5.5 | 3.45 | 35 % | 27 % | 35 % | +0 pts | +20 % | 29 % | -0.1 | 3.06 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Willer Ditta anota o asiste | 7.50 | 16 % | 12 % | 16 % | +0 pts | +18 % | 6 % | — | 7.26 | Empate | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.45 | 34 % | 32 % | 34 % | +0 pts | +18 % | 29 % | -0.3 | 3.11 | Expulsión antes del 70′ | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| David Ramirez anota o asiste | 7.20 | 16 % | 12 % | 16 % | +0 pts | +17 % | 0 % | — | 6.99 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Erik Lira anota o asiste | 6.70 | 18 % | 13 % | 18 % | +0 pts | +17 % | 8 % | — | 6.44 | Empate | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 5.0 | 2.15 | 54 % | 51 % | 54 % | +0 pts | +16 % | 45 % | +0.1 | 1.93 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Salvador Reyes anota o asiste | 7.40 | 16 % | 12 % | 16 % | +0 pts | +15 % | 0 % | — | 7.36 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Jesús Orozco anota o asiste | 5.80 | 19 % | 15 % | 19 % | +0 pts | +13 % | 8 % | — | 5.73 | Empate | Valor frágil (depende de un guion) |
| Jhohan Romaña anota o asiste | 5.70 | 20 % | 15 % | 20 % | +0 pts | +12 % | 0 % | — | 5.66 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +12 % | 63 % | +0.6 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Club León Más 4.5 | 2.25 | 49 % | 42 % | 49 % | +0 pts | +11 % | 45 % | +0.3 | 2.11 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.28 | 84 % | 81 % | 84 % | +0 pts | +7 % | 75 % | +1.0 | 1.23 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 4.0 | 1.65 | 64 % | 66 % | 64 % | +0 pts | +6 % | 52 % | +0.3 | 1.61 | Favorito gana en partido trabado | Valor · asiática: devuelve 18 % |
| Córners Menos 10.0 | 2.35 | 45 % | 45 % | 45 % | +0 pts | +6 % | 37 % | -0.2 | 2.33 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +5 % | 49 % | +0.1 | 1.79 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.93 | 54 % | 55 % | 54 % | +0 pts | +5 % | 46 % | +0.2 | 1.91 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |

Kelly ¼ (dato informativo, no una orden de stake): Valentin Gauthier anota o asiste 0.7 % de la banca; Ivan Rodriguez anota o asiste 0.8 % de la banca; Juan Guevara anota o asiste 0.7 % de la banca; Santiago Colombatto anota o asiste 0.8 % de la banca; Córners Club León Más 6.5 1.6 % de la banca; Córners Club León Más 7.5 0.9 % de la banca; Más corners: Club León 2.3 % de la banca; Sebastián Vegas anota o asiste 0.6 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Cruz Azul +2 + Cruz Azul o empate + Descanso o final: Cruz Azul | 61 % | 63 % | 56 % | 1.65 | 1.70 | 1.28 | 10 % | Favorito golpea temprano y gana | 0 % |
| Goles Más 0.5 + Cruz Azul o empate + Descanso o final: Cruz Azul | 61 % | 63 % | 56 % | 1.64 | 1.69 | 1.25 | 10 % | Favorito golpea temprano y gana | 0 % |
| Goles Más 0.5 + Ambos marcan: Sí | 60 % | 61 % | 55 % | 1.66 | 1.71 | 1.05 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 0 % |
| Goles 1.er tiempo Menos 3.5 + Tiros al arco Cruz Azul Menos 6.5 | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.02 | 5 % | Empate | 47 % |
| Goles 2.º tiempo Menos 2.5 + Tiros al arco Club León Menos 5.5 | 60 % | 60 % | 56 % | 1.67 | 1.72 | 1.05 | 6 % | Favorito golpea temprano y gana | 41 % |
| Córners Club León Más 3.5 + Goles Cruz Azul Menos 4.5 | 62 % | 69 % | 58 % | 1.60 | 1.65 | 1.0 | 8 % | Favorito golpea temprano y gana | 61 % |
| ↳ Línea contra el guion (Más de un equipo que perdió: 2/11) |  |  |  |  |  |  |  |  |  |
| Córners Club León Más 3.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 68 % | 57 % | 1.62 | 1.67 | 1.0 | 8 % | Favorito golpea temprano y gana | 58 % |
| ↳ Línea contra el guion (Más de un equipo que perdió: 2/11) |  |  |  |  |  |  |  |  |  |
| Hándicap Cruz Azul +2 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Club León Menos 5.5 | 57 % | 57 % | 53 % | 1.75 | 1.80 | 1.08 | 7 % | Favorito golpea temprano y gana | 35 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.