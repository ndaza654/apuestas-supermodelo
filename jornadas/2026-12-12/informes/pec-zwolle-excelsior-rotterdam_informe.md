# PEC Zwolle - Excelsior Rotterdam
Países Bajos Eredivisie · 2026-12-12 15:00

**Tipo de partido:** Parejo · medio · limpio · **Favorito:** PEC Zwolle · primer gol: local 52 %, visitante 42 %, nadie 6 % · gol del favorito antes del 35′: 34 %

**Base de la liga:** Países Bajos Eredivisie · 3.14 goles/partido, Más 2.5 61 %, ambos marcan 57 % · córners 10.4 · tarjetas (amarilla 1, roja 2) 3.3 (1257 partidos ago-2022/nov-2026)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), 1.er tiempo (Menos) y empate al descanso, Ambos marcan, Empate / doble oportunidad / HT-FT X. Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | parejo: más duelos y más faltas |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 30 % |
| Sorpresa: gana el no favorito | 27 % |
| Empate | 16 % |
| Favorito gana en partido trabado | 9 % |
| Favorito golpea temprano y gana | 9 % |
| Expulsión antes del 70′ | 8 % |

## Lo que cambió el contexto
- Árbitro Vos M.: 3.25 tarjetas/partido contra 3.29 de la liga (prior de la liga (Países Bajos Eredivisie)) en 116 partidos → tarjetas ×0.99 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.60 | 13.8 | 4.8 | 4.8 | 9.9 | 1.6 |
| visitante | 1.32 | 12.2 | 4.0 | 4.8 | 10.4 | 1.9 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (2.9) · 1–5 | 1.6 (1.6) · 0–3 | 1.3 (1.3) · 0–3 | 1.3 (1.3) · 0–3 | 1.6 (1.6) · 0–3 |
| Córners | 9.7 (9.7) · 6–14 | 4.8 · 2–8 | 4.9 · 2–8 | 4.3 (4.7) · 2–7 | 5.4 (5.1) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 3.4 (3.4) · 1–6 | 1.5 (1.6) · 0–3 | 1.9 (1.9) · 0–4 | 1.2 (1.2) · 0–3 | 2.3 · 0–4 |
| Remates | 26.0 (25.9) · 19–33 | 13.7 (13.8) · 8–20 | 12.2 (12.2) · 7–18 | 11.6 · 7–16 | 14.3 · 9–20 |
| Tiros al arco | 8.8 (8.8) · 5–13 | 4.7 (4.8) · 2–8 | 4.0 (4.0) · 1–7 | 3.9 · 1–7 | 4.8 · 2–8 |
| Faltas | 20.4 · 15–26 | 9.9 · 6–14 | 10.5 · 7–15 | 9.1 · 5–13 | 11.3 · 7–16 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–13 |
| Saques de banda | 39.8 · 29–52 | 19.9 · 12–28 | 19.9 · 12–28 | 17.8 · 11–24 | 22.1 · 15–30 |
| Atajadas del portero | — | 2.7 · 1–5 | 3.2 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.26 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (58 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.57 | 61 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | Hándicap PEC Zwolle +0.5 | 1.39 | 71 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.40 | 78 % | 69 % | Favorito gana en partido trabado (72 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Menos 4.5 | 1.33 | 73 % | 75 % | Favorito golpea temprano y gana (82 %) | Expulsión antes del 70′ (30 %) | Alta probabilidad |
| Remates | Remates Excelsior Rotterdam Más 9.5 | 1.26 | 75 % | 68 % | Partido abierto (ambos marcan y 3+ goles) (81 %) | Favorito gana en partido trabado (66 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Excelsior Rotterdam Más 2.5 | 1.26 | 76 % | 67 % | Sorpresa: gana el no favorito (92 %) | Favorito golpea temprano y gana (50 %) | Alta probabilidad |
| Jugadores | Torben Bos anota o asiste | 11.00 | 12 % | 6 % | Partido abierto (ambos marcan y 3+ goles) (19 %) | Empate (6 %) | Valor frágil (depende de un guion) |
| Quién saca más | Más corners: Excelsior Rotterdam | 2.42 | 42 % | 35 % | Favorito golpea temprano y gana (52 %) | Sorpresa: gana el no favorito (35 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.28 | 80 % | 80 % | 80 % | +0 pts | +3 % | 72 % | +0.8 | 1.28 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 10 % |
| Córners Menos 12.0 | 1.30 | 78 % | 78 % | 78 % | +0 pts | +2 % | 69 % | +0.7 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Menos 6.0 | 1.40 | 78 % | 75 % | 78 % | +0 pts | +10 % | 69 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Goles 2.º tiempo Menos 2.5 | 1.26 | 78 % | 77 % | 78 % | -0 pts | -2 % | 78 % | +0.7 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Más 6.5 | 1.25 | 77 % | 78 % | 77 % | +1 pts | -3 % | 58 % | +0.7 | 1.33 | Empate | Alta probabilidad |
| Tiros al arco Excelsior Rotterdam Menos 5.5 | 1.25 | 77 % | 78 % | 78 % | -1 pts | -4 % | 63 % | +0.7 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tiros al arco Excelsior Rotterdam Más 2.5 | 1.26 | 76 % | 77 % | 75 % | +1 pts | -4 % | 67 % | +0.7 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 77 % | 75 % | +0 pts | +6 % | 61 % | +0.6 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Remates Menos 29.5 | 1.26 | 76 % | 77 % | 75 % | +0 pts | -5 % | 66 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.30 | 76 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Excelsior Rotterdam Más 9.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 68 % | +0.7 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 7.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 74 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Excelsior Rotterdam Más 0.5 | 1.29 | 74 % | 75 % | 75 % | -0 pts | -4 % | 74 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Remates Excelsior Rotterdam Menos 14.5 | 1.28 | 74 % | 76 % | 74 % | -0 pts | -5 % | 68 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Menos 4.5 | 1.33 | 73 % | 73 % | 73 % | +1 pts | -2 % | 75 % | +0.5 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 2.º tiempo Menos 6.5 | 1.27 | 73 % | 76 % | 73 % | -0 pts | -7 % | 71 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.30 | 73 % | 74 % | 73 % | -0 pts | -5 % | 71 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Menos 10.5 | 1.32 | 73 % | 73 % | 73 % | -0 pts | -4 % | 57 % | +0.6 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Menos 3.75 | 1.36 | 73 % | 72 % | 72 % | +0 pts | -1 % | 72 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Remates Más 22.5 | 1.31 | 72 % | 74 % | 73 % | -1 pts | -5 % | 62 % | +0.6 | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa |
| No hay empate | 1.30 | 72 % | 73 % | 73 % | -1 pts | -6 % | 72 % | — | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.5 | 1.35 | 72 % | 72 % | 72 % | +0 pts | -3 % | 72 % | +0.7 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles 1.er tiempo Menos 1.75 | 1.38 | 71 % | 71 % | 71 % | +0 pts | -2 % | 71 % | +0.4 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Hándicap PEC Zwolle +0.5 | 1.39 | 71 % | 70 % | 70 % | +1 pts | -2 % | 71 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Hándicap PEC Zwolle +1 | 1.38 | 71 % | 70 % | 70 % | +1 pts | -3 % | 71 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Torben Bos anota o asiste | 11.00 | 12 % | 8 % | 12 % | +0 pts | +31 % | 6 % | — | 10.11 | Empate | Valor frágil (depende de un guion) |
| Tijs Velthuis anota o asiste | 8.50 | 14 % | 10 % | 14 % | -0 pts | +20 % | 7 % | — | 8.28 | Empate | Valor frágil (depende de un guion) |
| Guiliano Cairo anota o asiste | 9.00 | 13 % | 10 % | 13 % | +0 pts | +18 % | 8 % | — | 8.98 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 2.80 | 42 % | 39 % | 42 % | -0 pts | +18 % | 34 % | -0.1 | 2.50 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Nick Viergever anota o asiste | 7.80 | 15 % | 11 % | 15 % | +0 pts | +17 % | 7 % | — | 7.68 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 5.0 | 1.85 | 62 % | 59 % | 62 % | -0 pts | +15 % | 52 % | +0.3 | 1.66 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Olivier Aertssen anota o asiste | 6.00 | 19 % | 14 % | 19 % | -0 pts | +13 % | 9 % | — | 5.93 | Empate | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 3.0 | 4.90 | 23 % | 22 % | 23 % | -0 pts | +12 % | 18 % | -0.6 | 4.78 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.40 | 78 % | 75 % | 78 % | +0 pts | +10 % | 69 % | +0.8 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.45 | 43 % | 43 % | 43 % | +1 pts | +6 % | 37 % | -0.1 | 2.42 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 77 % | 75 % | +0 pts | +6 % | 61 % | +0.6 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 9.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +6 % | 49 % | +0.2 | 1.84 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | +0 pts | +5 % | 61 % | +0.5 | 1.49 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.88 | 56 % | 59 % | 56 % | +0 pts | +5 % | 44 % | +0.1 | 1.85 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Menos 10.0 | 1.87 | 56 % | 56 % | 57 % | -0 pts | +5 % | 47 % | +0.1 | 1.85 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Menos 9.0 | 2.45 | 43 % | 43 % | 43 % | -0 pts | +5 % | 35 % | -0.2 | 2.45 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.19 | 88 % | 85 % | 88 % | +0 pts | +5 % | 81 % | +1.3 | 1.17 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 7 % |
| Córners Menos 11.0 | 1.52 | 68 % | 68 % | 69 % | -0 pts | +4 % | 59 % | +0.4 | 1.51 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 2.0 | 1.15 | 90 % | 89 % | 90 % | +0 pts | +3 % | 77 % | +1.1 | 1.15 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 13 % |

Kelly ¼ (dato informativo, no una orden de stake): Torben Bos anota o asiste 0.8 % de la banca; Tijs Velthuis anota o asiste 0.7 % de la banca; Guiliano Cairo anota o asiste 0.6 % de la banca; Córners 1.er tiempo Menos 4.0 2.4 % de la banca; Nick Viergever anota o asiste 0.6 % de la banca; Córners 1.er tiempo Menos 5.0 4.5 % de la banca; Olivier Aertssen anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 3.0 0.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Goles 1.er tiempo Menos 3.5 + Tarjetas Menos 4.5 + Ambos 2+ tarjetas: No | 62 % | 62 % | 58 % | 1.61 | 1.65 | 1.26 | 8 % | Favorito golpea temprano y gana | 62 % |
| Tiros al arco Excelsior Rotterdam Menos 7.5 + Tarjetas Menos 4.5 + Ambos 2+ tarjetas: No | 61 % | 61 % | 57 % | 1.63 | 1.68 | 1.26 | 8 % | Favorito golpea temprano y gana | 61 % |
| Córners 1.er tiempo Menos 6.5 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Menos 13.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.03 | 6 % | Empate | 43 % |
| Córners 1.er tiempo Menos 6.5 + Goles 2.º tiempo Menos 2.5 + Tiros al arco Excelsior Rotterdam Menos 7.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.02 | 6 % | Empate | 44 % |
| Goles Menos 5.5 + Tiros al arco Menos 13.5 + PEC Zwolle o empate | 62 % | 62 % | 58 % | 1.61 | 1.65 | 1.02 | 6 % | Empate | 0 % |
| Tiros al arco PEC Zwolle Menos 8.5 + Córners Excelsior Rotterdam Más 3.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.01 | 8 % | Favorito golpea temprano y gana | 61 % |
| Goles Excelsior Rotterdam Menos 3.5 + Hándicap Excelsior Rotterdam +3 + PEC Zwolle o empate | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Empate | 0 % |
| Tarjetas 1.er tiempo Menos 1.5 + Córners Menos 14.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Favorito golpea temprano y gana | 65 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.