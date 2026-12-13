# Western Sydney Wanderers - Wellington Phoenix
Australia A-League · 2026-12-13 03:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Western Sydney Wanderers · primer gol: local 59 %, visitante 37 %, nadie 5 % · gol del favorito antes del 35′: 40 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Western Sydney Wanderers favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 35 % |
| Sorpresa: gana el no favorito | 21 % |
| Empate | 14 % |
| Favorito golpea temprano y gana | 12 % |
| Favorito gana en partido trabado | 9 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.88 | 16.1 | 5.8 | 5.2 | 11.8 | 1.8 |
| visitante | 1.26 | 11.3 | 3.9 | 5.2 | 11.8 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.1) · 1–5 | 1.9 (1.9) · 0–4 | 1.2 (1.3) · 0–3 | 1.4 (1.4) · 0–3 | 1.7 (1.8) · 0–3 |
| Córners | 10.4 (10.4) · 6–15 | 5.2 · 2–9 | 5.2 · 2–9 | 4.7 (5.0) · 2–8 | 5.7 (5.4) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.9 (3.8) · 1–7 | 1.8 (1.8) · 0–4 | 2.1 (2.1) · 0–4 | 1.3 (1.4) · 0–3 | 2.6 · 1–5 |
| Remates | 27.4 (27.2) · 20–35 | 16.1 (16.1) · 10–23 | 11.4 (11.3) · 7–17 | 12.4 · 8–17 | 15.1 · 10–21 |
| Tiros al arco | 9.7 (9.7) · 6–14 | 5.7 (5.8) · 3–9 | 3.9 (3.9) · 1–7 | 4.4 · 2–7 | 5.3 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.7 · 7–16 | 11.8 · 7–16 | 10.5 · 6–15 | 13.0 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 7.9 · 4–13 | 8.1 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.0 · 29–52 | 20.1 · 13–28 | 19.9 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.7 · 1–5 | 3.9 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.31 | 75 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (27 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.53 | 63 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | Western Sydney Wanderers o empate | 1.29 | 76 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.26 | 84 % | 76 % | Empate (79 %) | Favorito golpea temprano y gana (76 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Western Sydney Wanderers Menos 2.5 | 1.31 | 74 % | 76 % | Favorito golpea temprano y gana (81 %) | Expulsión antes del 70′ (43 %) | Alta probabilidad |
| Remates | Remates Wellington Phoenix Menos 13.5 | 1.28 | 74 % | 68 % | Favorito gana en partido trabado (85 %) | Partido abierto (ambos marcan y 3+ goles) (68 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Wellington Phoenix Más 2.5 | 1.29 | 74 % | 66 % | Sorpresa: gana el no favorito (92 %) | Favorito gana en partido trabado (48 %) | Alta probabilidad |
| Quién saca más | Más corners: Wellington Phoenix | 2.90 | 37 % | 32 % | Favorito golpea temprano y gana (44 %) | Sorpresa: gana el no favorito (32 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.26 | 84 % | 82 % | 84 % | +0 pts | +6 % | 76 % | +1.0 | 1.22 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | +0 pts | +5 % | 66 % | +0.8 | 1.28 | Empate | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners Menos 13.0 | 1.27 | 80 % | 79 % | 80 % | +0 pts | +1 % | 72 % | +0.7 | 1.29 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.5 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 77 % | +0.8 | 1.32 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +4 % | 67 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Western Sydney Wanderers o empate | 1.29 | 76 % | 75 % | 76 % | +0 pts | -2 % | 76 % | — | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Western Sydney Wanderers +1 | 1.29 | 76 % | 75 % | 76 % | +0 pts | -2 % | 76 % | — | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| No hay empate | 1.25 | 76 % | 76 % | 76 % | +0 pts | -5 % | 76 % | — | 1.36 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Ambos 1+ tarjetas: Sí | 1.30 | 75 % | 74 % | 75 % | +0 pts | -2 % | 74 % | — | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 12.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -5 % | 73 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.8 | 1.38 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Remates Más 23.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 63 % | +0.7 | 1.38 | Empate | Alta probabilidad |
| Tiros al arco Más 7.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -4 % | 54 % | +0.7 | 1.38 | Empate | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.32 | 74 % | 73 % | 74 % | +0 pts | -2 % | 74 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Wellington Phoenix Más 2.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -4 % | 66 % | +0.7 | 1.39 | Favorito gana en partido trabado | Alta probabilidad |
| Tarjetas Western Sydney Wanderers Menos 2.5 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -3 % | 76 % | +0.5 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Wellington Phoenix Menos 13.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 68 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Menos 11.5 | 1.32 | 73 % | 73 % | 73 % | +0 pts | -4 % | 58 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Western Sydney Wanderers Menos 18.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 67 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 30.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 64 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles Wellington Phoenix Más 0.5 | 1.33 | 72 % | 73 % | 72 % | +0 pts | -4 % | 72 % | +0.7 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 72 % | 70 % | 72 % | +0 pts | +11 % | 63 % | +0.6 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Hándicap Wellington Phoenix +1.5 | 1.37 | 72 % | 71 % | 72 % | +0 pts | -2 % | 72 % | — | 1.44 | Favorito golpea temprano y gana | Alta probabilidad |
| Hándicap Wellington Phoenix +2 | 1.36 | 72 % | 71 % | 72 % | +0 pts | -2 % | 72 % | — | 1.44 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Western Sydney Wanderers Menos 2.5 | 1.36 | 71 % | 71 % | 71 % | +0 pts | -3 % | 71 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 3.25 | 36 % | 34 % | 36 % | +0 pts | +16 % | 29 % | -0.3 | 2.98 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners Wellington Phoenix Más 7.5 | 7.10 | 16 % | 13 % | 16 % | +0 pts | +15 % | 13 % | -0.8 | 7.08 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 5.0 | 2.07 | 55 % | 53 % | 55 % | +0 pts | +14 % | 46 % | +0.1 | 1.88 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Córners Wellington Phoenix Más 6.5 | 4.55 | 25 % | 21 % | 25 % | +0 pts | +12 % | 21 % | -0.5 | 4.41 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 72 % | 70 % | 72 % | +0 pts | +11 % | 63 % | +0.6 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Más corners: Wellington Phoenix | 2.90 | 37 % | 29 % | 37 % | +0 pts | +8 % | 32 % | — | 2.83 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Más 4.0 | 1.70 | 63 % | 64 % | 63 % | +0 pts | +6 % | 49 % | +0.3 | 1.65 | Empate | Valor · asiática: devuelve 18 % |
| Córners Wellington Phoenix Más 5.5 | 2.90 | 37 % | 32 % | 37 % | +0 pts | +6 % | 32 % | -0.1 | 2.89 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.26 | 84 % | 82 % | 84 % | +0 pts | +6 % | 76 % | +1.0 | 1.22 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +6 % | 39 % | -0.1 | 2.22 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.02 | 52 % | 52 % | 52 % | +0 pts | +6 % | 45 % | +0.1 | 1.99 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | +0 pts | +5 % | 66 % | +0.8 | 1.28 | Empate | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners Menos 11.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +5 % | 51 % | +0.2 | 1.73 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 56 % | +0.4 | 1.59 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +4 % | 67 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 1.7 % de la banca; Córners Wellington Phoenix Más 7.5 0.6 % de la banca; Córners 1.er tiempo Menos 5.0 3.4 % de la banca; Córners Wellington Phoenix Más 6.5 0.9 % de la banca; Córners 1.er tiempo Menos 6.0 5.0 % de la banca; Más corners: Wellington Phoenix 1.1 % de la banca; Córners 1.er tiempo Más 4.0 2.3 % de la banca; Córners Wellington Phoenix Más 5.5 0.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Western Sydney Wanderers o empate + Tarjetas Western Sydney Wanderers Más 0.5 + Ambos 1+ tarjetas: Sí | 57 % | 58 % | 53 % | 1.77 | 1.82 | 1.18 | 9 % | Empate | 0 % |
| Goles 2.º tiempo Menos 2.5 + Tarjetas Western Sydney Wanderers Más 0.5 + Ambos 1+ tarjetas: Sí | 56 % | 58 % | 52 % | 1.79 | 1.84 | 1.19 | 9 % | Empate | 40 % |
| Western Sydney Wanderers o empate + Goles Wellington Phoenix Menos 2.5 + Tarjetas Wellington Phoenix Menos 3.5 | 61 % | 61 % | 57 % | 1.65 | 1.70 | 1.08 | 7 % | Favorito golpea temprano y gana | 0 % |
| Tarjetas Más 1.5 + Tiros al arco Wellington Phoenix Menos 7.5 + Goles 2.º tiempo Menos 2.5 | 62 % | 63 % | 58 % | 1.61 | 1.65 | 1.02 | 6 % | Empate | 45 % |
| Córners Wellington Phoenix Más 3.5 + Tiros al arco Más 5.5 | 62 % | 66 % | 58 % | 1.61 | 1.66 | 1.01 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 53 % |
| Córners Wellington Phoenix Más 3.5 + Hándicap Western Sydney Wanderers +2 | 62 % | 66 % | 57 % | 1.61 | 1.66 | 1.01 | 8 % | Favorito golpea temprano y gana | 42 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.