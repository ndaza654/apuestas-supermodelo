# Cobresal - Colo Colo
Chile Liga de Primera · 2026-12-06 16:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Cobresal · primer gol: local 52 %, visitante 44 %, nadie 4 % · gol del favorito antes del 35′: 36 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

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
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Sorpresa: gana el no favorito | 28 % |
| Empate | 13 % |
| Expulsión antes del 70′ | 11 % |
| Favorito golpea temprano y gana | 8 % |
| Favorito gana en partido trabado | 7 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.79 | 12.5 | 4.3 | 5.3 | 11.8 | 2.5 |
| visitante | 1.53 | 12.5 | 4.3 | 5.3 | 11.8 | 2.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.3 (3.3) · 1–6 | 1.8 (1.8) · 0–3 | 1.5 (1.5) · 0–3 | 1.5 (1.5) · 0–3 | 1.8 (1.9) · 0–4 |
| Córners | 10.7 (10.7) · 6–15 | 5.3 · 2–9 | 5.4 · 2–9 | 4.8 (5.1) · 2–8 | 5.9 (5.7) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 5.0 (5.0) · 2–8 | 2.5 (2.5) · 1–5 | 2.5 (2.5) · 1–5 | 1.7 (1.8) · 0–4 | 3.3 · 1–6 |
| Remates | 24.9 · 18–32 | 12.5 · 7–18 | 12.4 · 7–18 | 11.2 · 7–16 | 13.7 · 9–19 |
| Tiros al arco | 8.5 · 5–13 | 4.3 · 2–7 | 4.2 · 2–7 | 3.8 · 1–6 | 4.7 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.7 · 7–16 | 11.8 · 8–16 | 10.5 · 7–15 | 13.0 · 8–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.1 · 10–23 | 8.0 · 4–13 | 8.1 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.0 · 29–52 | 20.1 · 12–28 | 20.0 · 12–28 | 17.8 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.7 · 1–5 | 2.5 · 0–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.27 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (28 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.44 | 67 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Colo Colo +2 | 1.25 | 78 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (24 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 76 % | Favorito golpea temprano y gana (78 %) | Sorpresa: gana el no favorito (76 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Más 3.5 | 1.38 | 70 % | 66 % | Expulsión antes del 70′ (96 %) | Favorito golpea temprano y gana (61 %) | Alta probabilidad |
| Quién saca más | Más corners: Cobresal | 3.05 | 36 % | 33 % | Sorpresa: gana el no favorito (42 %) | Favorito golpea temprano y gana (29 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 81 % | 83 % | +0 pts | +7 % | 76 % | +1.0 | 1.24 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.29 | 82 % | 82 % | 82 % | +0 pts | +5 % | 67 % | +0.8 | 1.26 | Empate | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Más 8.0 | 1.30 | 79 % | 79 % | 79 % | +0 pts | +3 % | 70 % | +0.8 | 1.30 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 10 % |
| Hándicap Colo Colo +2 | 1.25 | 78 % | 78 % | 78 % | +0 pts | -2 % | 78 % | — | 1.32 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Menos 6.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 77 % | +0.8 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 13.0 | 1.32 | 77 % | 77 % | 77 % | +0 pts | +2 % | 69 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Goles 1.er tiempo Más 0.5 | 1.27 | 77 % | 77 % | 77 % | +0 pts | -2 % | 77 % | +0.8 | 1.34 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles Menos 4.5 | 1.29 | 76 % | 76 % | 76 % | +0 pts | -2 % | 76 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.26 | 75 % | 75 % | 75 % | +0 pts | -5 % | 75 % | — | 1.37 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Goles Cobresal Menos 2.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 73 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 72 % | +0.6 | 1.41 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.29 | 72 % | 75 % | 72 % | +0 pts | -6 % | 70 % | +0.6 | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.75 | 1.36 | 72 % | 72 % | 72 % | +0 pts | -2 % | 72 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Córners Menos 12.5 | 1.32 | 72 % | 73 % | 72 % | +0 pts | -5 % | 70 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.36 | 72 % | 71 % | 72 % | +0 pts | -2 % | 72 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +12 % | 62 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Goles Menos 4.0 | 1.39 | 71 % | 71 % | 71 % | +0 pts | -2 % | 71 % | +0.4 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 18 % |
| Tarjetas Más 3.5 | 1.38 | 70 % | 70 % | 70 % | +0 pts | -4 % | 66 % | +0.6 | 1.47 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Cobresal Más 3.5 | 1.44 | 69 % | 65 % | 69 % | +0 pts | -1 % | 68 % | +0.7 | 1.50 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 59 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Hándicap Cobresal +1 | 1.42 | 68 % | 68 % | 68 % | +0 pts | -3 % | 68 % | — | 1.51 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Cobresal o empate | 1.42 | 68 % | 68 % | 68 % | +0 pts | -3 % | 68 % | — | 1.51 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Hándicap Cobresal +0.5 | 1.44 | 68 % | 68 % | 68 % | +0 pts | -2 % | 68 % | — | 1.51 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Córners 2.º tiempo Más 4.5 | 1.45 | 68 % | 66 % | 68 % | +0 pts | -2 % | 67 % | +0.6 | 1.52 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 12.0 | 1.53 | 68 % | 67 % | 68 % | +0 pts | +4 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 5.0 | 2.15 | 54 % | 51 % | 54 % | +0 pts | +15 % | 45 % | +0.1 | 1.94 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 4.0 | 3.40 | 34 % | 32 % | 34 % | +0 pts | +15 % | 28 % | -0.3 | 3.15 | Expulsión antes del 70′ | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +12 % | 62 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Cobresal Más 6.5 | 4.40 | 25 % | 21 % | 25 % | +0 pts | +12 % | 24 % | -0.4 | 4.28 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Más corners: Cobresal | 3.05 | 36 % | 28 % | 36 % | +0 pts | +11 % | 33 % | — | 2.91 | Favorito golpea temprano y gana | Valor · ⚠ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Cobresal Más 5.5 | 2.85 | 38 % | 33 % | 38 % | +0 pts | +7 % | 37 % | -0.1 | 2.80 | Favorito golpea temprano y gana | Valor |
| Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 81 % | 83 % | +0 pts | +7 % | 76 % | +1.0 | 1.24 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 4.0 | 1.65 | 64 % | 66 % | 64 % | +0 pts | +6 % | 51 % | +0.3 | 1.60 | Favorito golpea temprano y gana | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Más 3.0 | 1.29 | 82 % | 82 % | 82 % | +0 pts | +5 % | 67 % | +0.8 | 1.26 | Empate | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Menos 10.0 | 2.42 | 43 % | 43 % | 43 % | +0 pts | +5 % | 36 % | -0.2 | 2.42 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +5 % | 48 % | +0.1 | 1.85 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +5 % | 49 % | +0.2 | 1.85 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 59 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.53 | 68 % | 67 % | 68 % | +0 pts | +4 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 5.0 3.3 % de la banca; Córners 1.er tiempo Menos 4.0 1.5 % de la banca; Córners 1.er tiempo Menos 6.0 5.1 % de la banca; Córners Cobresal Más 6.5 0.9 % de la banca; Más corners: Cobresal 1.3 % de la banca; Córners Cobresal Más 5.5 1.0 % de la banca; Córners 1.er tiempo Menos 7.0 5.9 % de la banca; Córners 1.er tiempo Más 4.0 2.4 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Colo Colo +3 + Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.15 | 8 % | Expulsión antes del 70′ | 59 % |
| Ambos 1+ tarjetas: Sí + Goles Cobresal Menos 3.5 + Tarjetas Más 3.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.14 | 8 % | Expulsión antes del 70′ | 52 % |
| Hándicap Colo Colo +3 + Goles 2.º tiempo Más 0.5 + Ambos marcan: Sí | 59 % | 59 % | 54 % | 1.70 | 1.75 | 1.14 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 60 % |
| Goles Colo Colo Menos 3.5 + Córners 2.º tiempo Más 2.5 + Cobresal o empate | 62 % | 63 % | 57 % | 1.61 | 1.66 | 1.06 | 7 % | Empate | 0 % |
| Córners 2.º tiempo Más 2.5 + Goles 2.º tiempo Más 0.5 + Ambos marcan: Sí | 58 % | 59 % | 54 % | 1.72 | 1.77 | 1.12 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Córners Cobresal Más 3.5 + Goles Cobresal Menos 3.5 | 62 % | 66 % | 58 % | 1.61 | 1.65 | 1.0 | 8 % | Sorpresa: gana el no favorito | 54 % |
| Goles 1.er tiempo Menos 3.5 + Córners Más 5.5 + Cobresal o empate | 61 % | 60 % | 56 % | 1.64 | 1.69 | 1.0 | 6 % | Favorito gana en partido trabado | 0 % |
| Goles Más 0.5 + Tarjetas Cobresal Menos 2.5 | 54 % | 54 % | 49 % | 1.87 | 1.92 | 1.0 | 6 % | Favorito golpea temprano y gana | 42 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.