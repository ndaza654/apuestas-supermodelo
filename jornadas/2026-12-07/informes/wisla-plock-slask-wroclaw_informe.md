# Wisla Plock - Slask Wroclaw
Polonia Ekstraklasa · 2026-12-07 13:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Wisla Plock · primer gol: local 57 %, visitante 38 %, nadie 5 % · gol del favorito antes del 35′: 38 %

**Base de la liga:** Polonia Ekstraklasa · 2.58 goles/partido, Más 2.5 46 %, ambos marcan 51 % (672 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Wisla Plock favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 15 % |
| Favorito golpea temprano y gana | 10 % |
| Favorito gana en partido trabado | 9 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.80 | 12.5 | 4.3 | 5.3 | 11.8 | 2.1 |
| visitante | 1.27 | 12.5 | 4.3 | 5.3 | 11.8 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.1) · 1–5 | 1.8 (1.8) · 0–3 | 1.3 (1.3) · 0–3 | 1.4 (1.3) · 0–3 | 1.7 (1.8) · 0–3 |
| Córners | 10.7 (10.7) · 6–15 | 5.3 · 2–9 | 5.3 · 2–9 | 4.8 (5.2) · 2–8 | 5.9 (5.6) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.2 · 2–7 | 2.1 · 0–4 | 2.1 · 0–4 | 1.4 · 0–3 | 2.8 · 1–5 |
| Remates | 25.1 · 18–32 | 12.5 · 8–18 | 12.6 · 7–18 | 11.3 · 7–16 | 13.8 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–7 | 4.8 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.8 · 8–16 | 11.8 · 7–16 | 10.6 · 7–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.9 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.0 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 39.9 · 29–52 | 19.9 · 12–28 | 20.0 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.1 · 1–6 | 2.5 · 0–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.31 | 75 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.53 | 62 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.27 | 75 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa |
| Córners | Córners 1.er tiempo Menos 6.5 | 1.29 | 77 % | 76 % | Favorito gana en partido trabado (78 %) | Partido abierto (ambos marcan y 3+ goles) (76 %) | Alta probabilidad |
| Quién saca más | Más corners: Slask Wroclaw | 2.85 | 37 % | 30 % | Favorito golpea temprano y gana (46 %) | Sorpresa: gana el no favorito (30 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Menos 13.0 | 1.31 | 78 % | 77 % | 78 % | +0 pts | +2 % | 68 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.5 | 1.29 | 77 % | 75 % | 77 % | +0 pts | -1 % | 76 % | +0.8 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.31 | 75 % | 74 % | 75 % | +0 pts | -2 % | 75 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.27 | 75 % | 75 % | 75 % | +0 pts | -5 % | 75 % | — | 1.38 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Wisla Plock +1 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -2 % | 74 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Wisla Plock o empate | 1.31 | 74 % | 74 % | 74 % | +0 pts | -3 % | 74 % | — | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Slask Wroclaw +2 | 1.32 | 74 % | 74 % | 74 % | +0 pts | -2 % | 74 % | — | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.33 | 74 % | 73 % | 74 % | +0 pts | -2 % | 74 % | +0.8 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles Wisla Plock Menos 2.5 | 1.32 | 73 % | 73 % | 73 % | +0 pts | -3 % | 73 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Slask Wroclaw Más 0.5 | 1.33 | 73 % | 73 % | 73 % | +0 pts | -3 % | 73 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 72 % | +0.6 | 1.41 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 12.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 70 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 70 % | 67 % | 70 % | +0 pts | +13 % | 61 % | +0.5 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Goles 1.er tiempo Menos 1.75 | 1.38 | 69 % | 70 % | 69 % | +0 pts | -4 % | 69 % | +0.3 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % |
| Goles 1.er tiempo Más 0.75 | 1.44 | 68 % | 67 % | 68 % | +0 pts | -1 % | 68 % | +0.5 | 1.51 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Córners Menos 12.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 58 % | +0.4 | 1.51 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.53 | 68 % | 68 % | 68 % | +0 pts | +4 % | 58 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 2.º tiempo Más 4.5 | 1.47 | 67 % | 65 % | 67 % | +0 pts | -2 % | 65 % | +0.5 | 1.54 | Expulsión antes del 70′ | Alta probabilidad |
| Hándicap Wisla Plock +0 | 1.47 | 66 % | 66 % | 66 % | +0 pts | -2 % | 66 % | — | 1.55 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 25 % |
| Córners 2.º tiempo Menos 6.5 | 1.40 | 66 % | 69 % | 66 % | +0 pts | -8 % | 64 % | +0.2 | 1.57 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 5.0 | 2.20 | 53 % | 50 % | 53 % | +0 pts | +16 % | 45 % | +0.1 | 1.96 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 70 % | 67 % | 70 % | +0 pts | +13 % | 61 % | +0.5 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Menos 4.0 | 3.15 | 35 % | 34 % | 35 % | +0 pts | +10 % | 28 % | -0.3 | 3.04 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Más corners: Slask Wroclaw | 2.85 | 37 % | 29 % | 37 % | +0 pts | +6 % | 30 % | — | 2.83 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Menos 10.0 | 2.42 | 44 % | 43 % | 44 % | +0 pts | +6 % | 36 % | -0.2 | 2.40 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +6 % | 47 % | +0.1 | 1.84 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +4 % | 47 % | +0.2 | 1.86 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.53 | 68 % | 68 % | 68 % | +0 pts | +4 % | 58 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 58 % | +0.4 | 1.51 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 4.0 | 1.62 | 64 % | 65 % | 64 % | +0 pts | +4 % | 52 % | +0.3 | 1.61 | Expulsión antes del 70′ | Valor · asiática: devuelve 18 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 5.0 3.4 % de la banca; Córners 1.er tiempo Menos 6.0 5.3 % de la banca; Córners 1.er tiempo Menos 4.0 1.1 % de la banca; Más corners: Slask Wroclaw 0.8 % de la banca; Córners Menos 10.0 1.0 % de la banca; Córners Menos 11.0 1.6 % de la banca; Córners Más 10.0 1.2 % de la banca; Córners Más 9.0 2.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Goles Más 0.5 + Wisla Plock o empate + Descanso o final: Wisla Plock | 55 % | 55 % | 50 % | 1.81 | 1.87 | 1.35 | 10 % | Favorito golpea temprano y gana | 0 % |
| Wisla Plock o empate + Descanso o final: Wisla Plock | 55 % | 55 % | 50 % | 1.81 | 1.86 | 1.29 | 9 % | Favorito golpea temprano y gana | 0 % |
| Goles Más 0.5 + Ambos marcan: Sí | 62 % | 63 % | 57 % | 1.61 | 1.65 | 1.05 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 59 % |
| Hándicap Wisla Plock +2 + Goles Slask Wroclaw Menos 2.5 + Córners Más 8.5 | 60 % | 60 % | 56 % | 1.66 | 1.71 | 1.05 | 7 % | Favorito gana en partido trabado | 36 % |
| Hándicap Wisla Plock +2 + Córners 2.º tiempo Más 4.5 | 60 % | 63 % | 56 % | 1.66 | 1.71 | 1.0 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 43 % |
| Goles Wisla Plock Menos 3.5 + Córners 2.º tiempo Más 4.5 | 60 % | 62 % | 56 % | 1.66 | 1.71 | 1.0 | 6 % | Sorpresa: gana el no favorito | 55 % |
| Córners 1.er tiempo Menos 5.5 + Goles 1.er tiempo Menos 3.5 | 60 % | 62 % | 55 % | 1.68 | 1.73 | 1.0 | 6 % | Favorito gana en partido trabado | 55 % |
| Córners 1.er tiempo Menos 5.5 + Goles Wisla Plock Menos 3.5 | 56 % | 59 % | 52 % | 1.78 | 1.83 | 1.01 | 6 % | Empate | 49 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.