# VfL Wolfsburg - 1. FC Magdeburg
Alemania 2. Bundesliga · 2026-12-06 07:30

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** VfL Wolfsburg · primer gol: local 60 %, visitante 37 %, nadie 3 % · gol del favorito antes del 35′: 42 %

**Base de la liga:** Alemania 2. Bundesliga · 3.01 goles/partido, Más 2.5 59 %, ambos marcan 59 % · córners 10.2 · tarjetas (amarilla 1, roja 2) 4.9 (1233 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan, Tarjetas (Menos), Faltas (Menos).

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Tarjetas (Menos) | ✅ favorece | árbitro de pocas tarjetas |
| Faltas (Menos) | ✅ favorece | árbitro de pocas tarjetas |
| Resultado / hándicap | ➖ neutro | VfL Wolfsburg favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 38 % |
| Sorpresa: gana el no favorito | 21 % |
| Empate | 12 % |
| Favorito golpea temprano y gana | 11 % |
| Expulsión antes del 70′ | 9 % |
| Favorito gana en partido trabado | 8 % |

## Lo que cambió el contexto
- Árbitro Patrick Schwengers: 4.15 tarjetas/partido contra 4.9 de la liga (prior de la liga (Alemania 2. Bundesliga)) en 37 partidos → tarjetas ×0.94 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.05 | 14.6 | 5.1 | 5.5 | 11.7 | 2.1 |
| visitante | 1.34 | 12.4 | 4.3 | 5.5 | 12.1 | 2.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.4) · 1–6 | 2.0 (2.1) · 0–4 | 1.4 (1.4) · 0–3 | 1.6 (1.4) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 11.0 (11.0) · 7–16 | 5.5 · 2–9 | 5.5 · 2–9 | 5.0 (5.3) · 2–8 | 6.0 (5.8) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 · 2–8 | 2.1 · 0–4 | 2.4 · 1–4 | 1.5 · 0–3 | 3.0 · 1–6 |
| Remates | 27.0 · 20–35 | 14.6 · 9–21 | 12.5 · 7–18 | 12.2 · 8–17 | 14.8 · 10–20 |
| Tiros al arco | 9.4 · 5–14 | 5.1 · 2–8 | 4.3 · 2–7 | 4.3 · 2–7 | 5.2 · 2–8 |
| Faltas | 23.7 · 17–30 | 11.6 · 7–16 | 12.1 · 8–17 | 10.6 · 7–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.0 · 12–28 | 20.1 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.0 · 1–6 | 3.1 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.28 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (28 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.45 | 66 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | VfL Wolfsburg o empate | 1.28 | 77 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.33 | 81 % | 72 % | Favorito gana en partido trabado (77 %) | Sorpresa: gana el no favorito (72 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Quién saca más | Más corners: 1. FC Magdeburg | 2.90 | 37 % | 30 % | Favorito golpea temprano y gana (43 %) | Sorpresa: gana el no favorito (30 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 8.0 | 1.26 | 81 % | 80 % | 81 % | +0 pts | +3 % | 75 % | +0.8 | 1.27 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Menos 7.0 | 1.33 | 81 % | 78 % | 81 % | -0 pts | +8 % | 72 % | +0.9 | 1.27 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Goles 1.er tiempo Más 0.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 77 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| VfL Wolfsburg o empate | 1.28 | 77 % | 76 % | 76 % | +0 pts | -2 % | 77 % | — | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap VfL Wolfsburg +1 | 1.28 | 77 % | 76 % | 76 % | +0 pts | -2 % | 77 % | — | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 8.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 77 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Menos 4.5 | 1.31 | 75 % | 74 % | 74 % | +0 pts | -2 % | 74 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1. FC Magdeburg Más 0.5 | 1.29 | 74 % | 75 % | 75 % | -1 pts | -4 % | 74 % | +0.8 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 13.0 | 1.38 | 74 % | 74 % | 74 % | +0 pts | +3 % | 66 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Menos 6.5 | 1.33 | 74 % | 73 % | 75 % | -0 pts | -1 % | 73 % | +0.7 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.36 | 73 % | 72 % | 73 % | +0 pts | -1 % | 73 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Córners Más 9.0 | 1.45 | 72 % | 71 % | 71 % | +0 pts | +4 % | 65 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1. FC Magdeburg Más 3.5 | 1.38 | 71 % | 68 % | 71 % | +0 pts | -2 % | 68 % | +0.7 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.40 | 71 % | 69 % | 70 % | +1 pts | -1 % | 71 % | +0.5 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Hándicap VfL Wolfsburg +0 | 1.42 | 70 % | 69 % | 69 % | +1 pts | -1 % | 70 % | — | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 23 % |
| Córners 2.º tiempo Más 4.5 | 1.42 | 69 % | 67 % | 69 % | +0 pts | -1 % | 70 % | +0.6 | 1.48 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 12.5 | 1.38 | 69 % | 70 % | 69 % | +0 pts | -5 % | 67 % | +0.4 | 1.49 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Menos 4.0 | 1.42 | 69 % | 69 % | 69 % | +0 pts | -2 % | 69 % | +0.3 | 1.49 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 19 % |
| Hándicap 1. FC Magdeburg +2 | 1.40 | 69 % | 69 % | 70 % | -1 pts | -4 % | 69 % | — | 1.50 | Favorito golpea temprano y gana | Alta probabilidad |
| Hándicap 1. FC Magdeburg +1.5 | 1.42 | 69 % | 69 % | 70 % | -1 pts | -2 % | 69 % | — | 1.50 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.67 | 68 % | 65 % | 68 % | -0 pts | +13 % | 59 % | +0.5 | 1.53 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Más 4.0 | 1.57 | 68 % | 69 % | 67 % | +0 pts | +6 % | 57 % | +0.4 | 1.53 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Goles 1.er tiempo Más 1.0 | 1.50 | 66 % | 65 % | 66 % | +0 pts | -0 % | 66 % | +0.4 | 1.55 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 32 % · ★ enfoque a favor |
| Goles VfL Wolfsburg Menos 2.5 | 1.45 | 66 % | 66 % | 66 % | -0 pts | -4 % | 66 % | +0.3 | 1.56 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Ambos marcan: Sí | 1.45 | 66 % | 66 % | 67 % | -1 pts | -4 % | 66 % | — | 1.56 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 5.0 | 2.32 | 50 % | 47 % | 50 % | -0 pts | +16 % | 42 % | +0.0 | 2.09 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 4.0 | 3.75 | 31 % | 29 % | 31 % | -0 pts | +15 % | 25 % | -0.4 | 3.48 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.67 | 68 % | 65 % | 68 % | -0 pts | +13 % | 59 % | +0.5 | 1.53 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1. FC Magdeburg Más 6.5 | 3.90 | 28 % | 24 % | 28 % | -0 pts | +8 % | 24 % | -0.4 | 3.87 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.33 | 81 % | 78 % | 81 % | -0 pts | +8 % | 72 % | +0.9 | 1.27 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Más corners: 1. FC Magdeburg | 2.90 | 37 % | 29 % | 37 % | -1 pts | +6 % | 30 % | — | 2.89 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Más 4.0 | 1.57 | 68 % | 69 % | 67 % | +0 pts | +6 % | 57 % | +0.4 | 1.53 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 10.0 | 2.65 | 40 % | 40 % | 40 % | -0 pts | +6 % | 34 % | -0.3 | 2.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 2.00 | 53 % | 52 % | 52 % | +0 pts | +5 % | 45 % | +0.0 | 1.98 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +4 % | 55 % | +0.3 | 1.74 | Favorito gana en partido trabado | Valor · asiática: devuelve 12 % |
| Córners Menos 12.0 | 1.62 | 64 % | 64 % | 64 % | +0 pts | +4 % | 56 % | +0.3 | 1.60 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.45 | 72 % | 71 % | 71 % | +0 pts | +4 % | 65 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.24 | 84 % | 84 % | 84 % | +0 pts | +4 % | 72 % | +0.8 | 1.23 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Menos 8.0 | 1.16 | 89 % | 86 % | 89 % | -0 pts | +3 % | 82 % | +1.3 | 1.16 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 5.0 3.0 % de la banca; Córners 1.er tiempo Menos 4.0 1.4 % de la banca; Córners 1.er tiempo Menos 6.0 4.8 % de la banca; Córners 1. FC Magdeburg Más 6.5 0.7 % de la banca; Córners 1.er tiempo Menos 7.0 5.8 % de la banca; Más corners: 1. FC Magdeburg 0.8 % de la banca; Córners 1.er tiempo Más 4.0 2.6 % de la banca; Córners Menos 10.0 0.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap VfL Wolfsburg +2 + VfL Wolfsburg o empate + Descanso o final: VfL Wolfsburg | 59 % | 60 % | 54 % | 1.69 | 1.74 | 1.37 | 11 % | Favorito golpea temprano y gana | 0 % |
| Goles Más 0.5 + VfL Wolfsburg o empate + Descanso o final: VfL Wolfsburg | 59 % | 60 % | 55 % | 1.69 | 1.74 | 1.29 | 10 % | Favorito golpea temprano y gana | 0 % |
| Goles 1.er tiempo Más 0.5 + Ambos marcan: Sí | 57 % | 59 % | 53 % | 1.75 | 1.80 | 1.12 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 56 % |
| Goles Más 0.5 + Hándicap VfL Wolfsburg +2 + Ambos marcan: Sí | 61 % | 62 % | 56 % | 1.64 | 1.69 | 1.05 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 44 % |
| Goles 1.er tiempo Más 0.5 + Córners VfL Wolfsburg Más 3.5 | 60 % | 58 % | 56 % | 1.66 | 1.71 | 0.99 | 9 % | Partido abierto (ambos marcan y 3+ goles) | 64 % |
| Córners 1.er tiempo Menos 5.5 + Goles 1. FC Magdeburg Menos 3.5 | 57 % | 60 % | 53 % | 1.74 | 1.80 | 1.0 | 7 % | Favorito gana en partido trabado | 50 % |
| Córners 1.er tiempo Menos 5.5 + Goles VfL Wolfsburg Menos 4.5 | 57 % | 60 % | 52 % | 1.76 | 1.82 | 1.0 | 7 % | Favorito gana en partido trabado | 54 % |
| Goles 2.º tiempo Menos 2.5 + Córners VfL Wolfsburg Más 3.5 | 55 % | 53 % | 51 % | 1.82 | 1.88 | 0.99 | 10 % | Empate | 40 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.