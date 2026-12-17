# Kongsvinger - Ham-Kam
Noruega Eliteserien · 2026-12-17 12:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Ham-Kam · primer gol: local 44 %, visitante 52 %, nadie 5 % · gol del favorito antes del 35′: 34 %

**Base de la liga:** Noruega Eliteserien · 3.04 goles/partido, Más 2.5 59 %, ambos marcan 57 % (540 partidos ago-2022/nov-2026)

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
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 30 % |
| Sorpresa: gana el no favorito | 29 % |
| Empate | 15 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 8 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.42 | 12.5 | 4.3 | 5.5 | 12.1 | 2.2 |
| visitante | 1.64 | 12.5 | 4.3 | 5.5 | 12.1 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.1) · 1–5 | 1.4 (1.5) · 0–3 | 1.6 (1.7) · 0–3 | 1.4 (1.3) · 0–3 | 1.7 (1.8) · 0–3 |
| Córners | 11.0 (11.0) · 7–16 | 5.5 · 2–9 | 5.5 · 2–9 | 4.9 (5.3) · 2–8 | 6.1 (5.9) · 3–10 |
| Tarjetas (amarilla 1, roja 2) | 4.4 · 2–7 | 2.2 · 1–4 | 2.2 · 1–4 | 1.5 · 0–3 | 2.9 · 1–5 |
| Remates | 25.1 · 18–32 | 12.6 · 8–18 | 12.5 · 7–18 | 11.2 · 7–16 | 13.9 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–6 | 4.8 · 2–8 |
| Faltas | 24.2 · 18–31 | 12.1 · 8–17 | 12.1 · 8–17 | 10.8 · 7–15 | 13.4 · 9–18 |
| Fueras de lugar | 3.7 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 39.6 · 28–51 | 19.8 · 12–28 | 19.8 · 12–28 | 17.6 · 11–24 | 21.9 · 15–30 |
| Atajadas del portero | — | 2.7 · 1–5 | 2.9 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Ham-Kam Menos 2.5 | 1.27 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (50 %) | Alta probabilidad |
| Resultado y hándicap | No hay empate | 1.28 | 74 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners Más 8.5 | 1.26 | 76 % | 75 % | Partido abierto (ambos marcan y 3+ goles) (78 %) | Expulsión antes del 70′ (72 %) | Alta probabilidad |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Goles Ham-Kam Menos 2.5 | 1.27 | 78 % | 76 % | 76 % | +1 pts | -2 % | 78 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Kongsvinger Más 0.5 | 1.25 | 76 % | 78 % | 78 % | -1 pts | -4 % | 76 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.5 | 1.26 | 76 % | 77 % | 76 % | -0 pts | -4 % | 75 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.33 | 75 % | 73 % | 74 % | +1 pts | +0 % | 75 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 6.5 | 1.32 | 74 % | 73 % | 75 % | -1 pts | -2 % | 73 % | +0.7 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.28 | 74 % | 74 % | 74 % | +0 pts | -5 % | 74 % | — | 1.39 | Empate | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 13.0 | 1.38 | 74 % | 74 % | 74 % | -1 pts | +2 % | 65 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Goles 1.er tiempo Más 0.5 | 1.32 | 73 % | 73 % | 74 % | -1 pts | -3 % | 73 % | +0.7 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners Más 9.0 | 1.45 | 71 % | 71 % | 72 % | -0 pts | +4 % | 63 % | +0.6 | 1.44 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 2.º tiempo Más 4.5 | 1.40 | 70 % | 69 % | 70 % | +0 pts | -2 % | 69 % | +0.6 | 1.47 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 1.er tiempo Menos 1.75 | 1.40 | 69 % | 69 % | 69 % | +1 pts | -3 % | 69 % | +0.3 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.75 | 1.42 | 68 % | 68 % | 69 % | -1 pts | -3 % | 68 % | +0.5 | 1.51 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Córners Menos 12.5 | 1.38 | 68 % | 70 % | 69 % | -1 pts | -6 % | 66 % | +0.4 | 1.51 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.0 | 1.65 | 68 % | 65 % | 68 % | -0 pts | +12 % | 58 % | +0.5 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Hándicap Ham-Kam +1 | 1.42 | 68 % | 68 % | 69 % | -1 pts | -4 % | 68 % | — | 1.52 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Ham-Kam o empate | 1.42 | 68 % | 68 % | 68 % | -1 pts | -4 % | 68 % | — | 1.53 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Más 4.0 | 1.60 | 65 % | 66 % | 66 % | -1 pts | +5 % | 53 % | +0.4 | 1.58 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Hándicap Kongsvinger +0.75 | 1.50 | 65 % | 65 % | 65 % | +1 pts | -2 % | 65 % | — | 1.58 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Córners Más 9.5 | 1.45 | 65 % | 66 % | 65 % | -0 pts | -5 % | 64 % | +0.4 | 1.58 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 5.0 | 2.27 | 51 % | 48 % | 50 % | +0 pts | +15 % | 42 % | +0.0 | 2.06 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.65 | 68 % | 65 % | 68 % | -0 pts | +12 % | 58 % | +0.5 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Menos 4.0 | 3.25 | 33 % | 33 % | 33 % | +1 pts | +9 % | 27 % | -0.4 | 3.18 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners Más 11.0 | 2.20 | 48 % | 47 % | 47 % | +1 pts | +5 % | 41 % | +0.0 | 2.18 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +5 % | 52 % | +0.3 | 1.73 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.60 | 65 % | 66 % | 66 % | -1 pts | +5 % | 53 % | +0.4 | 1.58 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 9.0 | 1.45 | 71 % | 71 % | 72 % | -0 pts | +4 % | 63 % | +0.6 | 1.44 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 5.0 2.9 % de la banca; Córners 1.er tiempo Menos 6.0 4.7 % de la banca; Córners 1.er tiempo Menos 4.0 1.0 % de la banca; Córners Más 11.0 1.1 % de la banca; Córners Más 10.0 1.6 % de la banca; Córners 1.er tiempo Más 4.0 1.9 % de la banca; Córners Más 9.0 2.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Kongsvinger +3 + Goles Ham-Kam Menos 3.5 + Kongsvinger o empate | 57 % | 57 % | 52 % | 1.75 | 1.80 | 1.16 | 6 % | Empate | 28 % |
| Hándicap Kongsvinger +3 + Goles Ham-Kam Menos 3.5 + Córners 2.º tiempo Más 4.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.04 | 7 % | Sorpresa: gana el no favorito | 58 % |
| Goles Menos 6.5 + Ambos marcan: Sí | 60 % | 60 % | 55 % | 1.68 | 1.73 | 0.98 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Córners 1.er tiempo Menos 5.5 + Goles Menos 6.5 | 58 % | 60 % | 53 % | 1.72 | 1.78 | 1.0 | 7 % | Favorito gana en partido trabado | 55 % |
| Córners 1.er tiempo Menos 5.5 + Goles 1.er tiempo Menos 3.5 | 57 % | 60 % | 53 % | 1.74 | 1.79 | 1.01 | 7 % | Favorito gana en partido trabado | 53 % |
| Goles Kongsvinger Menos 3.5 + Ambos marcan: Sí | 59 % | 59 % | 54 % | 1.70 | 1.75 | 0.98 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 48 % |
| Goles 1.er tiempo Menos 3.5 + Kongsvinger o empate | 56 % | 55 % | 51 % | 1.80 | 1.85 | 1.01 | 5 % | Empate | 26 % |
| Goles 2.º tiempo Menos 2.5 + Córners Más 8.5 | 57 % | 57 % | 53 % | 1.77 | 1.82 | 0.99 | 6 % | Empate | 42 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.