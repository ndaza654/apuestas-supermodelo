# FK Teplice - AC Sparta Praha
República Checa 1. Liga · 2026-12-14 13:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** FK Teplice · primer gol: local 54 %, visitante 42 %, nadie 4 % · gol del favorito antes del 35′: 36 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 24 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | FK Teplice favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 33 % |
| Sorpresa: gana el no favorito | 26 % |
| Empate | 14 % |
| Expulsión antes del 70′ | 9 % |
| Favorito golpea temprano y gana | 9 % |
| Favorito gana en partido trabado | 8 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.75 | 12.4 | 3.8 | 5.2 | 13.7 | 2.1 |
| visitante | 1.39 | 16.7 | 5.9 | 5.2 | 12.0 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.2 (3.1) · 1–6 | 1.8 (1.1) · 0–3 | 1.4 (2.0) · 0–3 | 1.4 · 0–3 | 1.8 · 0–4 |
| Córners | 10.4 (10.4) · 6–15 | 5.2 · 2–9 | 5.2 · 2–9 | 4.7 · 2–8 | 5.7 · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.2 (4.2) · 1–7 | 2.0 (2.1) · 0–4 | 2.1 (2.2) · 0–4 | 1.4 · 0–3 | 2.8 · 1–5 |
| Remates | 29.1 (28.9) · 21–37 | 12.4 (12.4) · 7–18 | 16.7 (16.7) · 10–24 | 13.1 · 8–18 | 16.1 · 11–22 |
| Tiros al arco | 9.7 (9.6) · 6–14 | 3.8 (3.8) · 1–6 | 5.9 (5.9) · 3–10 | 4.3 · 2–7 | 5.4 · 2–9 |
| Faltas | 25.7 (25.7) · 19–32 | 13.8 (13.7) · 9–19 | 12.0 (12.0) · 8–17 | 11.5 · 7–16 | 14.2 · 10–19 |
| Fueras de lugar | 2.9 (2.9) · 1–5 | 1.1 (1.1) · 0–3 | 1.8 (1.8) · 0–4 | 1.3 · 0–3 | 1.6 · 0–3 |
| Saques de meta | 15.9 · 10–23 | 7.9 · 4–13 | 8.0 · 4–13 | 7.0 · 3–11 | 8.9 · 5–13 |
| Saques de banda | 40.1 · 29–52 | 20.0 · 12–28 | 20.1 · 13–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 4.5 · 2–8 | 2.0 · 0–4 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles FK Teplice Más 0.5 | 1.42 | 76 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (62 %) | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · ★ enfoque a favor |
| Córners | Córners Menos 13.0 | 1.27 | 80 % | 72 % | Expulsión antes del 70′ (77 %) | Partido abierto (ambos marcan y 3+ goles) (72 %) | Alta probabilidad · asiática: devuelve 8 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.31 | 74 % | 76 % | Favorito golpea temprano y gana (83 %) | Expulsión antes del 70′ (37 %) | Alta probabilidad |
| Faltas | Faltas Más 24.5 | 1.65 | 58 % | 57 % | Expulsión antes del 70′ (63 %) | Favorito golpea temprano y gana (55 %) | Justa |
| Remates | Remates AC Sparta Praha Menos 19.5 | 1.26 | 75 % | 69 % | Favorito gana en partido trabado (83 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco AC Sparta Praha Menos 7.5 | 1.27 | 75 % | 62 % | Favorito gana en partido trabado (92 %) | Sorpresa: gana el no favorito (62 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Más 1.5 | 1.26 | 76 % | 75 % | Favorito golpea temprano y gana (77 %) | Expulsión antes del 70′ (74 %) | Alta probabilidad |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Menos 13.0 | 1.27 | 80 % | 79 % | 80 % | +0 pts | +1 % | 72 % | +0.8 | 1.29 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +4 % | 66 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Fueras de lugar Más 1.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 75 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad |
| Goles FK Teplice Más 0.5 | 1.42 | 76 % | 68 % | 76 % | +0 pts | +8 % | 76 % | +1.0 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · ★ enfoque a favor |
| Córners Menos 12.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -4 % | 73 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Más 2.5 | 1.29 | 75 % | 75 % | 75 % | +0 pts | -3 % | 72 % | +0.7 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco AC Sparta Praha Menos 7.5 | 1.27 | 75 % | 76 % | 75 % | +0 pts | -4 % | 62 % | +0.6 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles AC Sparta Praha Menos 2.5 | 1.44 | 75 % | 67 % | 75 % | +0 pts | +8 % | 75 % | +0.9 | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Historial propio en contra (goles menos: 2/6 contra 53 % del precio) |
| Remates AC Sparta Praha Menos 19.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -6 % | 69 % | +0.5 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar AC Sparta Praha Menos 2.5 | 1.29 | 74 % | 75 % | 74 % | +0 pts | -4 % | 73 % | +0.5 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates AC Sparta Praha Más 13.5 | 1.26 | 74 % | 77 % | 74 % | +0 pts | -6 % | 68 % | +0.6 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Menos 5.5 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -3 % | 76 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Menos 32.5 | 1.27 | 74 % | 76 % | 74 % | +0 pts | -6 % | 63 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Más 7.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 53 % | +0.7 | 1.40 | Empate | Alta probabilidad |
| Tiros al arco Menos 11.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 59 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates FK Teplice Menos 14.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 65 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco FK Teplice Más 2.5 | 1.33 | 72 % | 72 % | 72 % | +0 pts | -4 % | 50 % | +0.6 | 1.43 | Empate | Alta probabilidad |
| Remates Más 25.5 | 1.33 | 72 % | 73 % | 72 % | +0 pts | -4 % | 58 % | +0.6 | 1.43 | Empate | Alta probabilidad |
| Córners Menos 12.0 | 1.45 | 71 % | 71 % | 71 % | +0 pts | +3 % | 63 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Fueras de lugar FK Teplice Menos 1.5 | 1.36 | 70 % | 71 % | 70 % | +0 pts | -4 % | 68 % | +0.4 | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 8.5 | 1.36 | 70 % | 71 % | 70 % | +0 pts | -5 % | 68 % | +0.6 | 1.47 | Expulsión antes del 70′ | Alta probabilidad |
| Fueras de lugar Menos 3.5 | 1.39 | 68 % | 69 % | 68 % | +0 pts | -5 % | 68 % | +0.4 | 1.50 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco AC Sparta Praha Más 4.5 | 1.38 | 68 % | 70 % | 68 % | +0 pts | -6 % | 58 % | +0.5 | 1.51 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 31.5 | 1.37 | 68 % | 70 % | 68 % | +0 pts | -7 % | 56 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates AC Sparta Praha Menos 18.5 | 1.38 | 68 % | 70 % | 68 % | +0 pts | -6 % | 61 % | +0.3 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Goles FK Teplice Más 1.5 | 2.90 | 42 % | 30 % | 42 % | +0 pts | +22 % | 42 % | +0.2 | 2.49 | Empate | Valor · ⚠ Revisar: la simulación sin contexto se aleja 24 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · ★ enfoque a favor |
| Goles AC Sparta Praha Menos 1.5 | 2.32 | 49 % | 39 % | 49 % | +0 pts | +13 % | 49 % | +0.1 | 2.15 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Historial propio en contra (goles menos: 2/6 contra 53 % del precio) |
| Goles FK Teplice Más 0.5 | 1.42 | 76 % | 68 % | 76 % | +0 pts | +8 % | 76 % | +1.0 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · ★ enfoque a favor |
| Goles AC Sparta Praha Menos 2.5 | 1.44 | 75 % | 67 % | 75 % | +0 pts | +8 % | 75 % | +0.9 | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Historial propio en contra (goles menos: 2/6 contra 53 % del precio) |
| Córners FK Teplice Más 4.5 | 2.12 | 50 % | 44 % | 50 % | +0 pts | +6 % | 50 % | +0.3 | 2.08 | Favorito golpea temprano y gana | Valor |
| Córners Menos 10.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +6 % | 40 % | -0.1 | 2.21 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +5 % | 52 % | +0.2 | 1.72 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 2.02 | 52 % | 52 % | 52 % | +0 pts | +5 % | 44 % | +0.1 | 2.00 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 55 % | +0.4 | 1.59 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +4 % | 66 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Menos 12.0 | 1.45 | 71 % | 71 % | 71 % | +0 pts | +3 % | 63 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |

Kelly ¼ (dato informativo, no una orden de stake): Goles FK Teplice Más 1.5 2.9 % de la banca; Goles AC Sparta Praha Menos 1.5 2.4 % de la banca; Goles FK Teplice Más 0.5 4.7 % de la banca; Goles AC Sparta Praha Menos 2.5 4.4 % de la banca; Córners FK Teplice Más 4.5 1.4 % de la banca; Córners Menos 10.0 1.3 % de la banca; Córners Menos 11.0 1.7 % de la banca; Córners Más 10.0 1.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tiros al arco FK Teplice Más 2.5 + Remates FK Teplice Más 9.5 | 62 % | 60 % | 58 % | 1.61 | 1.66 | 1.12 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 43 % |
| Goles Más 1.5 + Tiros al arco FK Teplice Más 2.5 + Remates FK Teplice Más 9.5 | 56 % | 55 % | 52 % | 1.80 | 1.85 | 1.23 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 35 % |
| Tiros al arco AC Sparta Praha Menos 7.5 + Remates AC Sparta Praha Menos 17.5 | 55 % | 54 % | 50 % | 1.82 | 1.87 | 1.22 | 8 % | Favorito gana en partido trabado | 48 % |
| Goles Más 1.5 + Remates Más 24.5 + Tiros al arco Más 7.5 | 56 % | 58 % | 52 % | 1.79 | 1.85 | 1.19 | 8 % | Partido abierto (ambos marcan y 3+ goles) | 37 % |
| Goles AC Sparta Praha Menos 2.5 + Tiros al arco AC Sparta Praha Menos 7.5 | 61 % | 66 % | 57 % | 1.65 | 1.70 | 1.08 | 7 % | Favorito gana en partido trabado | 38 % |
| ↳ Historial propio en contra (goles menos: 2/6 contra 53 % del precio) · Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Goles FK Teplice Más 0.5 + Remates Más 24.5 + Tiros al arco Más 7.5 | 53 % | 57 % | 49 % | 1.90 | 1.96 | 1.21 | 10 % | Partido abierto (ambos marcan y 3+ goles) | 33 % |
| ↳ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Goles FK Teplice Más 0.5 + Fueras de lugar Más 1.5 | 58 % | 64 % | 54 % | 1.72 | 1.78 | 1.0 | 7 % | Favorito golpea temprano y gana | 42 % |
| ↳ Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Goles AC Sparta Praha Menos 2.5 + Córners Menos 12.5 | 57 % | 62 % | 53 % | 1.76 | 1.81 | 1.01 | 7 % | Favorito golpea temprano y gana | 39 % |
| ↳ Historial propio en contra (goles menos: 2/6 contra 53 % del precio) · Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.