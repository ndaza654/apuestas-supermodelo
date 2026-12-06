# Sydney FC - Melbourne Victory
Australia A-League · 2026-12-06 01:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Sydney FC · primer gol: local 50 %, visitante 44 %, nadie 5 % · gol del favorito antes del 35′: 32 %

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), 1.er tiempo (Menos) y empate al descanso, Ambos marcan, Empate / doble oportunidad / HT-FT X. Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; parejo: más duelos y más faltas |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 29 % |
| Partido abierto (ambos marcan y 3+ goles) | 28 % |
| Empate | 16 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 9 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.54 | 14.1 | 4.5 | 4.9 | 11.8 | 2.1 |
| visitante | 1.37 | 14.1 | 4.5 | 4.9 | 11.8 | 2.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (2.9) · 1–5 | 1.5 (1.6) · 0–3 | 1.4 (1.4) · 0–3 | 1.3 (1.2) · 0–3 | 1.6 (1.7) · 0–3 |
| Córners | 9.8 (9.8) · 6–14 | 4.8 · 2–8 | 4.9 · 2–8 | 4.4 (4.7) · 2–7 | 5.4 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 (4.5) · 2–8 | 2.1 (2.1) · 0–4 | 2.4 (2.4) · 1–4 | 1.5 (1.5) · 0–3 | 3.0 · 1–6 |
| Remates | 28.3 (28.0) · 21–36 | 14.1 (14.1) · 9–20 | 14.2 (14.1) · 9–20 | 12.7 · 8–18 | 15.6 · 10–21 |
| Tiros al arco | 9.1 (9.0) · 5–13 | 4.5 (4.5) · 2–8 | 4.6 (4.5) · 2–8 | 4.1 · 2–7 | 5.0 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.8 · 8–16 | 11.8 · 7–16 | 10.6 · 7–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 39.9 · 29–52 | 20.0 · 12–28 | 19.9 · 12–28 | 17.8 · 11–24 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.2 · 1–6 | 3.0 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.27 | 77 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.57 | 61 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.28 | 74 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Córners | Córners Más 7.0 | 1.27 | 81 % | 74 % | Partido abierto (ambos marcan y 3+ goles) (76 %) | Expulsión antes del 70′ (68 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas | Tarjetas 1.er tiempo Más 0.5 | 1.29 | 76 % | 73 % | Expulsión antes del 70′ (92 %) | Partido abierto (ambos marcan y 3+ goles) (73 %) | Alta probabilidad |
| Remates | Remates Sydney FC Menos 16.5 | 1.27 | 74 % | 68 % | Empate (81 %) | Partido abierto (ambos marcan y 3+ goles) (68 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Melbourne Victory Menos 5.5 | 1.37 | 70 % | 54 % | Favorito gana en partido trabado (89 %) | Sorpresa: gana el no favorito (54 %) | Alta probabilidad |
| Quién saca más | Más corners: Melbourne Victory | 2.20 | 43 % | 37 % | Favorito golpea temprano y gana (52 %) | Sorpresa: gana el no favorito (37 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 81 % | +0 pts | +3 % | 74 % | +0.8 | 1.27 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 78 % | 75 % | 78 % | +0 pts | +10 % | 67 % | +0.8 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 12.0 | 1.32 | 77 % | 77 % | 77 % | +0 pts | +2 % | 68 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Goles 2.º tiempo Menos 2.5 | 1.27 | 77 % | 77 % | 77 % | +0 pts | -2 % | 77 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -2 % | 77 % | +0.8 | 1.35 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 76 % | +0 pts | +6 % | 62 % | +0.6 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Tarjetas 1.er tiempo Más 0.5 | 1.29 | 76 % | 75 % | 76 % | +0 pts | -2 % | 73 % | +0.8 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Melbourne Victory Más 0.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 7.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -4 % | 75 % | +0.7 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Sydney FC Menos 16.5 | 1.27 | 74 % | 76 % | 74 % | +0 pts | -6 % | 68 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 31.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -6 % | 63 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| No hay empate | 1.28 | 74 % | 74 % | 74 % | +0 pts | -6 % | 74 % | — | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Remates Melbourne Victory Menos 16.5 | 1.27 | 73 % | 76 % | 73 % | +0 pts | -7 % | 68 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Más 24.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 63 % | +0.6 | 1.40 | Empate | Alta probabilidad |
| Goles Menos 3.75 | 1.35 | 73 % | 73 % | 73 % | +0 pts | -2 % | 73 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 2.º tiempo Menos 6.5 | 1.29 | 72 % | 75 % | 72 % | +0 pts | -7 % | 70 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.32 | 72 % | 73 % | 72 % | +0 pts | -5 % | 69 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Melbourne Victory Más 11.5 | 1.31 | 72 % | 74 % | 72 % | +0 pts | -6 % | 66 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.5 | 1.37 | 71 % | 71 % | 71 % | +0 pts | -2 % | 72 % | +0.7 | 1.44 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Remates Sydney FC Más 11.5 | 1.31 | 71 % | 74 % | 71 % | +0 pts | -6 % | 65 % | +0.6 | 1.44 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Sydney FC Menos 5.5 | 1.37 | 70 % | 70 % | 70 % | +0 pts | -4 % | 52 % | +0.4 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.50 | 70 % | 70 % | 70 % | +0 pts | +5 % | 62 % | +0.5 | 1.47 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tiros al arco Menos 10.5 | 1.36 | 70 % | 71 % | 70 % | +0 pts | -5 % | 53 % | +0.5 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.42 | 70 % | 68 % | 70 % | +0 pts | -1 % | 68 % | +0.5 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Melbourne Victory Más 1.5 | 1.39 | 70 % | 69 % | 70 % | +0 pts | -3 % | 68 % | +0.6 | 1.47 | Favorito golpea temprano y gana | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.82 | 41 % | 39 % | 41 % | +0 pts | +16 % | 32 % | -0.2 | 2.55 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.87 | 62 % | 59 % | 62 % | +0 pts | +15 % | 51 % | +0.3 | 1.68 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 78 % | 75 % | 78 % | +0 pts | +10 % | 67 % | +0.8 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 76 % | +0 pts | +6 % | 62 % | +0.6 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Más 4.0 | 1.87 | 57 % | 59 % | 57 % | +0 pts | +6 % | 45 % | +0.2 | 1.83 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Menos 10.0 | 1.93 | 55 % | 55 % | 55 % | +0 pts | +6 % | 45 % | +0.1 | 1.89 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.50 | 70 % | 70 % | 70 % | +0 pts | +5 % | 62 % | +0.5 | 1.47 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 2.37 | 44 % | 45 % | 44 % | +0 pts | +5 % | 38 % | -0.1 | 2.36 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +5 % | 50 % | +0.2 | 1.80 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.19 | 88 % | 85 % | 88 % | +0 pts | +5 % | 80 % | +1.2 | 1.17 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Menos 11.0 | 1.55 | 67 % | 67 % | 67 % | +0 pts | +4 % | 57 % | +0.4 | 1.53 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 2.0 | 1.15 | 90 % | 89 % | 90 % | +0 pts | +3 % | 79 % | +1.1 | 1.15 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 81 % | +0 pts | +3 % | 74 % | +0.8 | 1.27 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.2 % de la banca; Córners 1.er tiempo Menos 5.0 4.3 % de la banca; Córners 1.er tiempo Menos 6.0 6.2 % de la banca; Córners 1.er tiempo Más 3.0 3.9 % de la banca; Córners 1.er tiempo Más 4.0 1.7 % de la banca; Córners Menos 10.0 1.6 % de la banca; Córners Más 8.0 2.6 % de la banca; Córners Más 10.0 0.9 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tiros al arco Melbourne Victory Más 1.5 + Tarjetas 1.er tiempo Más 0.5 | 62 % | 64 % | 58 % | 1.61 | 1.65 | 1.08 | 7 % | Expulsión antes del 70′ | 60 % |
| Hándicap Melbourne Victory +3 + Ambos 1+ tarjetas: Sí + Tarjetas 1.er tiempo Más 0.5 | 62 % | 65 % | 58 % | 1.61 | 1.66 | 1.08 | 7 % | Expulsión antes del 70′ | 60 % |
| Goles 1.er tiempo Menos 3.5 + Tiros al arco Sydney FC Más 1.5 + Sydney FC o empate | 62 % | 62 % | 57 % | 1.61 | 1.66 | 1.03 | 6 % | Favorito golpea temprano y gana | 0 % |
| Córners Menos 15.5 + Tiros al arco Sydney FC Más 1.5 + Sydney FC o empate | 62 % | 61 % | 57 % | 1.62 | 1.67 | 1.03 | 6 % | Favorito golpea temprano y gana | 0 % |
| Córners 2.º tiempo Más 2.5 + Tiros al arco Más 5.5 + Tarjetas Melbourne Victory Menos 3.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.01 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Córners 1.er tiempo Menos 5.5 + Goles 1.er tiempo Menos 3.5 + Tiros al arco Melbourne Victory Más 1.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Sorpresa: gana el no favorito | 61 % |
| Córners Menos 15.5 + Goles 2.º tiempo Menos 2.5 + Tarjetas Sydney FC Menos 3.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Empate | 46 % |
| Córners 2.º tiempo Más 2.5 + Tarjetas Más 2.5 + Tiros al arco Más 5.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 54 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.