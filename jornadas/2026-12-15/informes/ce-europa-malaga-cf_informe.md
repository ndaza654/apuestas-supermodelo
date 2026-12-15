# CE Europa - Málaga CF
España Copa Del Rey · 2026-12-15 13:00

**Tipo de partido:** Parejo · medio · caliente · **Favorito:** Málaga CF · primer gol: local 43 %, visitante 51 %, nadie 5 % · gol del favorito antes del 35′: 33 %

**Base de la liga:** España LaLiga · 2.62 goles/partido, Más 2.5 48 %, ambos marcan 53 % · córners 9.5 · tarjetas (amarilla 1, roja 2) 5.2 (1551 partidos ago-2022/nov-2026)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), 1.er tiempo (Menos) y empate al descanso, Ambos marcan, Empate / doble oportunidad / HT-FT X. Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro de pocas tarjetas; parejo: más duelos y más faltas |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 29 % |
| Sorpresa: gana el no favorito | 28 % |
| Empate | 17 % |
| Expulsión antes del 70′ | 9 % |
| Favorito gana en partido trabado | 9 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Árbitro Muniz C.: 3.4 tarjetas/partido contra 5.18 de la liga (prior de la liga (España LaLiga)) en 57 partidos → tarjetas ×0.86 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.34 | 13.7 | 4.8 | 4.8 | 12.6 | 2.2 |
| visitante | 1.54 | 10.7 | 3.6 | 4.8 | 12.8 | 2.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (2.9) · 1–5 | 1.4 (1.4) · 0–3 | 1.6 (1.6) · 0–3 | 1.3 (1.3) · 0–3 | 1.6 (1.6) · 0–3 |
| Córners | 9.7 (9.7) · 6–14 | 4.8 · 2–8 | 4.8 · 2–8 | 4.3 (4.7) · 2–7 | 5.3 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 4.7 · 2–8 | 2.3 · 1–4 | 2.5 · 1–5 | 1.6 · 0–3 | 3.2 · 1–6 |
| Remates | 24.5 · 18–32 | 13.7 · 8–20 | 10.8 · 6–16 | 10.9 · 7–16 | 13.5 · 9–19 |
| Tiros al arco | 8.5 · 5–13 | 4.8 · 2–8 | 3.7 · 1–6 | 3.8 · 1–6 | 4.7 · 2–8 |
| Faltas | 25.4 · 19–32 | 12.7 · 8–17 | 12.8 · 8–18 | 11.4 · 7–16 | 14.1 · 9–19 |
| Fueras de lugar | 3.5 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.1 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.2 · 3–11 | 9.0 · 5–14 |
| Saques de banda | 39.7 · 28–52 | 19.8 · 12–28 | 19.9 · 12–28 | 17.7 · 11–24 | 22.0 · 15–30 |
| Atajadas del portero | — | 2.2 · 0–4 | 3.5 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.25 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.57 | 61 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.30 | 73 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Córners | Córners 2.º tiempo Más 3.5 | 1.29 | 76 % | 75 % | Partido abierto (ambos marcan y 3+ goles) (78 %) | Expulsión antes del 70′ (71 %) | Alta probabilidad |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Menos 12.0 | 1.30 | 78 % | 78 % | 78 % | +0 pts | +2 % | 70 % | +0.7 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Goles 2.º tiempo Menos 2.5 | 1.25 | 78 % | 78 % | 78 % | -0 pts | -3 % | 78 % | +0.7 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.29 | 76 % | 75 % | 76 % | +0 pts | -2 % | 75 % | +0.8 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Goles CE Europa Más 0.5 | 1.30 | 76 % | 74 % | 74 % | +2 pts | -1 % | 76 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 7.5 | 1.29 | 74 % | 75 % | 74 % | -0 pts | -5 % | 73 % | +0.7 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.42 | 74 % | 74 % | 74 % | -0 pts | +5 % | 59 % | +0.6 | 1.39 | Empate | Alta probabilidad · Valor · asiática: devuelve 18 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Menos 11.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 71 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.30 | 73 % | 73 % | 73 % | -0 pts | -5 % | 73 % | — | 1.41 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.5 | 1.34 | 72 % | 72 % | 72 % | -0 pts | -4 % | 72 % | +0.7 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles 1.er tiempo Menos 1.75 | 1.36 | 72 % | 71 % | 71 % | +1 pts | -2 % | 72 % | +0.4 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Córners 1.er tiempo Menos 5.5 | 1.39 | 71 % | 69 % | 71 % | -0 pts | -2 % | 69 % | +0.6 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | -0 pts | +5 % | 59 % | +0.5 | 1.50 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Menos 11.0 | 1.52 | 69 % | 68 % | 69 % | +0 pts | +4 % | 59 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Hándicap Málaga CF +1 | 1.42 | 68 % | 68 % | 69 % | -1 pts | -3 % | 68 % | — | 1.51 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Málaga CF o empate | 1.42 | 68 % | 68 % | 69 % | -1 pts | -4 % | 68 % | — | 1.52 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Goles Menos 3.5 | 1.44 | 67 % | 67 % | 67 % | +0 pts | -4 % | 67 % | +0.3 | 1.54 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Hándicap CE Europa +0.75 | 1.47 | 67 % | 66 % | 65 % | +1 pts | -2 % | 66 % | — | 1.55 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.75 | 1.47 | 66 % | 66 % | 66 % | -0 pts | -3 % | 66 % | +0.5 | 1.56 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 18 % · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.75 | 43 % | 40 % | 42 % | +1 pts | +19 % | 35 % | -0.1 | 2.43 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners 1.er tiempo Menos 5.0 | 1.83 | 63 % | 60 % | 63 % | +0 pts | +15 % | 54 % | +0.3 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 15 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Menos 9.0 | 2.45 | 43 % | 43 % | 43 % | +0 pts | +6 % | 35 % | -0.2 | 2.42 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Menos 10.0 | 1.87 | 57 % | 56 % | 57 % | +0 pts | +6 % | 48 % | +0.1 | 1.83 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners 1.er tiempo Más 3.0 | 1.42 | 74 % | 74 % | 74 % | -0 pts | +5 % | 59 % | +0.6 | 1.39 | Empate | Alta probabilidad · Valor · asiática: devuelve 18 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Más 9.0 | 1.87 | 56 % | 56 % | 56 % | -0 pts | +5 % | 48 % | +0.2 | 1.85 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners 1.er tiempo Más 4.0 | 1.91 | 55 % | 58 % | 56 % | -1 pts | +5 % | 44 % | +0.1 | 1.89 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | -0 pts | +5 % | 59 % | +0.5 | 1.50 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |
| Córners Menos 11.0 | 1.52 | 69 % | 68 % | 69 % | +0 pts | +4 % | 59 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % · Liga con historial propio atípico (ESPAÑA: 9/12 contra 53 % del precio) |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.6 % de la banca; Córners 1.er tiempo Menos 5.0 4.6 % de la banca; Córners Menos 9.0 1.1 % de la banca; Córners Menos 10.0 1.7 % de la banca; Córners 1.er tiempo Más 3.0 2.9 % de la banca; Córners Más 9.0 1.4 % de la banca; Córners 1.er tiempo Más 4.0 1.3 % de la banca; Córners Más 8.0 2.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap CE Europa +3 + Goles Málaga CF Menos 3.5 + CE Europa o empate | 59 % | 58 % | 54 % | 1.70 | 1.75 | 1.14 | 6 % | Empate | 27 % |
| Goles 2.º tiempo Más 0.5 + Ambos marcan: Sí | 57 % | 57 % | 52 % | 1.76 | 1.81 | 1.15 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 52 % |
| Goles Más 0.5 + Ambos marcan: Sí | 61 % | 62 % | 56 % | 1.63 | 1.68 | 1.06 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Hándicap CE Europa +3 + CE Europa o empate | 59 % | 58 % | 54 % | 1.69 | 1.75 | 1.07 | 4 % | Sorpresa: gana el no favorito | 28 % |
| Goles 2.º tiempo Más 0.5 + Córners 2.º tiempo Más 3.5 | 62 % | 62 % | 57 % | 1.63 | 1.67 | 1.01 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 44 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.