# VfB Stuttgart - Lille OSC
Champions League Champions League · 2026-12-09 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** VfB Stuttgart · primer gol: local 58 %, visitante 38 %, nadie 4 % · gol del favorito antes del 35′: 40 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan, Córners de VfB Stuttgart (Más) / Más córners: VfB Stuttgart.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Córners de VfB Stuttgart (Más) / Más córners: VfB Stuttgart | ✅ favorece | VfB Stuttgart empuja más y el rival se encierra o cede territorio |
| Resultado / hándicap | ➖ neutro | VfB Stuttgart favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 12 % |
| Favorito golpea temprano y gana | 11 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 9 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.92 | 16.1 | 6.2 | 5.8 | 12.8 | 2.0 |
| visitante | 1.32 | 11.3 | 3.4 | 4.0 | 10.8 | 2.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.2 (3.3) · 1–6 | 1.9 (2.0) · 0–4 | 1.3 (1.4) · 0–3 | 1.4 (1.4) · 0–3 | 1.8 (1.9) · 0–4 |
| Córners | 9.8 (9.7) · 6–14 | 5.8 (5.8) · 2–10 | 4.0 (4.0) · 1–7 | 4.4 (4.7) · 2–7 | 5.4 (5.1) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 (4.2) · 2–8 | 2.0 (1.9) · 0–4 | 2.5 (2.4) · 1–5 | 1.5 (1.5) · 0–3 | 2.9 · 1–6 |
| Remates | 27.3 (27.2) · 20–35 | 16.1 (16.1) · 10–23 | 11.2 (11.3) · 7–16 | 12.2 · 8–17 | 15.1 · 10–21 |
| Tiros al arco | 9.6 (9.6) · 6–14 | 6.2 (6.2) · 3–10 | 3.4 (3.4) · 1–6 | 4.3 (4.4) · 2–7 | 5.3 · 2–8 |
| Faltas | 23.6 (23.0) · 17–30 | 12.8 (12.5) · 8–18 | 10.8 (10.5) · 7–15 | 10.6 · 7–15 | 13.0 · 9–18 |
| Fueras de lugar | 3.8 (3.8) · 1–7 | 2.5 (2.5) · 0–5 | 1.3 (1.3) · 0–3 | 1.7 (2.0) · 0–4 | 2.1 · 0–4 |
| Saques de meta | 14.1 (14.1) · 8–20 | 5.4 (5.4) · 2–9 | 8.8 (8.8) · 4–14 | 6.3 (6.6) · 3–10 | 7.8 · 4–12 |
| Saques de banda | 30.0 (30.2) · 21–40 | 15.8 (15.9) · 9–23 | 14.2 (14.2) · 8–21 | 13.4 (15.9) · 8–19 | 16.6 · 11–23 |
| Atajadas del portero | — | 2.1 · 0–4 | 4.3 · 1–8 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.29 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (60 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.60 | 37 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Justa |
| Resultado y hándicap | No hay empate | 1.25 | 77 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.42 | 78 % | 69 % | Favorito golpea temprano y gana (72 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Más 2.5 | 1.27 | 79 % | 76 % | Expulsión antes del 70′ (98 %) | Favorito golpea temprano y gana (72 %) | Alta probabilidad |
| Faltas | Faltas Más 22.5 | 1.80 | 57 % | 55 % | Expulsión antes del 70′ (62 %) | Sorpresa: gana el no favorito (55 %) | Contexto a favor (+5 pts) |
| Remates | Remates Lille OSC Menos 13.5 | 1.28 | 75 % | 70 % | Favorito gana en partido trabado (85 %) | Partido abierto (ambos marcan y 3+ goles) (70 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Menos 11.5 | 1.30 | 74 % | 59 % | Empate (91 %) | Partido abierto (ambos marcan y 3+ goles) (59 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Lille OSC Más 0.5 | 1.33 | 71 % | 70 % | Favorito gana en partido trabado (74 %) | Expulsión antes del 70′ (68 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Menos 16.5 | 1.28 | 74 % | 73 % | Favorito golpea temprano y gana (78 %) | Expulsión antes del 70′ (69 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 1.91 | 60 % | 59 % | Favorito gana en partido trabado (63 %) | Favorito golpea temprano y gana (59 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Berke Ozer atajadas 6+ | 3.40 | 28 % | 27 % | Favorito gana en partido trabado (31 %) | Favorito golpea temprano y gana (26 %) | Cara |
| Quién saca más | Más tarjetas: Lille OSC | 1.93 | 49 % | 48 % | Expulsión antes del 70′ (55 %) | Partido abierto (ambos marcan y 3+ goles) (48 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.28 | 80 % | 80 % | 80 % | +0 pts | +3 % | 73 % | +0.8 | 1.28 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 10 % |
| Tarjetas Más 2.5 | 1.27 | 79 % | 76 % | 77 % | +2 pts | -0 % | 76 % | +0.8 | 1.31 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 78 % | 75 % | 77 % | +1 pts | +11 % | 69 % | +0.8 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Goles Menos 4.5 | 1.29 | 78 % | 76 % | 76 % | +2 pts | +0 % | 78 % | +0.7 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 12.0 | 1.31 | 77 % | 78 % | 78 % | -0 pts | +2 % | 69 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 9 % |
| No hay empate | 1.25 | 77 % | 76 % | 76 % | +1 pts | -4 % | 77 % | — | 1.34 | Empate | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.31 | 76 % | 74 % | 75 % | +1 pts | -1 % | 77 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 77 % | 76 % | -1 pts | +6 % | 61 % | +0.6 | 1.36 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Goles 1.er tiempo Más 0.5 | 1.28 | 76 % | 76 % | 77 % | -1 pts | -3 % | 76 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Tarjetas 1.er tiempo Más 0.5 | 1.31 | 76 % | 74 % | 74 % | +1 pts | -1 % | 73 % | +0.8 | 1.36 | Empate | Alta probabilidad |
| Remates Lille OSC Menos 13.5 | 1.28 | 75 % | 76 % | 74 % | +1 pts | -4 % | 70 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Lille OSC Menos 4.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -3 % | 55 % | +0.6 | 1.38 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 7.5 | 1.28 | 74 % | 76 % | 75 % | -0 pts | -5 % | 75 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Hándicap VfB Stuttgart +1 | 1.30 | 74 % | 75 % | 75 % | -1 pts | -4 % | 74 % | — | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| VfB Stuttgart o empate | 1.30 | 74 % | 75 % | 75 % | -1 pts | -4 % | 74 % | — | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Saques de meta Menos 16.5 | 1.28 | 74 % | 76 % | 73 % | +1 pts | -5 % | 73 % | +0.5 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Menos 11.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 59 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Más 23.5 | 1.28 | 74 % | 76 % | 75 % | -1 pts | -5 % | 65 % | +0.6 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 30.5 | 1.30 | 74 % | 74 % | 72 % | +2 pts | -4 % | 64 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Más 7.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 54 % | +0.7 | 1.40 | Empate | Alta probabilidad |
| Córners Lille OSC Más 2.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -5 % | 70 % | +0.6 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Lille OSC Menos 10.5 | 1.29 | 73 % | 75 % | 72 % | +1 pts | -5 % | 68 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Goles 2.º tiempo Menos 2.5 | 1.37 | 73 % | 71 % | 71 % | +2 pts | +0 % | 73 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates VfB Stuttgart Menos 18.5 | 1.29 | 73 % | 75 % | 72 % | +1 pts | -6 % | 68 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles Lille OSC Más 0.5 | 1.29 | 73 % | 75 % | 75 % | -2 pts | -6 % | 73 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Faltas Más 22.5 | 1.80 | 57 % | 52 % | 52 % | +5 pts | +3 % | 55 % | +0.2 | 1.81 | Sorpresa: gana el no favorito | Contexto a favor (+5 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.82 | 42 % | 39 % | 41 % | +1 pts | +18 % | 34 % | -0.2 | 2.51 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.87 | 62 % | 59 % | 61 % | +0 pts | +16 % | 51 % | +0.3 | 1.67 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 15.5 | 1.91 | 60 % | 49 % | 60 % | +1 pts | +15 % | 59 % | +0.5 | 1.72 | Favorito golpea temprano y gana | Valor · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 5.00 | 23 % | 22 % | 22 % | +0 pts | +14 % | 18 % | -0.6 | 4.82 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 78 % | 75 % | 77 % | +1 pts | +11 % | 69 % | +0.8 | 1.32 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 77 % | 76 % | -1 pts | +6 % | 61 % | +0.6 | 1.36 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 9.0 | 1.87 | 57 % | 56 % | 56 % | +0 pts | +6 % | 51 % | +0.2 | 1.83 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.42 | 44 % | 43 % | 43 % | +0 pts | +6 % | 39 % | -0.1 | 2.40 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | +0 pts | +5 % | 63 % | +0.5 | 1.49 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.87 | 56 % | 59 % | 57 % | -1 pts | +5 % | 43 % | +0.2 | 1.85 | Empate | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 7.0 | 1.19 | 88 % | 85 % | 88 % | +0 pts | +5 % | 81 % | +1.2 | 1.17 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 7 % |
| Córners Menos 10.0 | 1.87 | 56 % | 56 % | 56 % | -0 pts | +4 % | 47 % | +0.1 | 1.86 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.15 | 90 % | 89 % | 90 % | -0 pts | +3 % | 77 % | +1.1 | 1.15 | Empate | Alta probabilidad · Valor · asiática: devuelve 12 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.5 % de la banca; Córners 1.er tiempo Menos 5.0 4.5 % de la banca; Saques de banda 1.er tiempo Menos 15.5 4.1 % de la banca; Córners 1.er tiempo Menos 3.0 0.9 % de la banca; Córners 1.er tiempo Menos 6.0 6.6 % de la banca; Córners 1.er tiempo Más 3.0 3.8 % de la banca; Córners Más 9.0 1.7 % de la banca; Córners Más 10.0 1.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 3.5 + Ambos 1+ tarjetas: Sí | 59 % | 60 % | 54 % | 1.69 | 1.74 | 1.18 | 8 % | Expulsión antes del 70′ | 55 % |
| Goles 2.º tiempo Menos 2.5 + Ambos 1+ tarjetas: Sí + Tarjetas VfB Stuttgart Más 0.5 | 59 % | 61 % | 55 % | 1.70 | 1.75 | 1.16 | 8 % | Empate | 43 % |
| Córners 1.er tiempo Menos 5.5 + Goles Lille OSC Menos 3.5 + Hándicap VfB Stuttgart +2 | 62 % | 65 % | 58 % | 1.60 | 1.65 | 1.03 | 7 % | Favorito golpea temprano y gana | 43 % |
| Tarjetas Lille OSC Más 1.5 + Hándicap VfB Stuttgart +2 + Tiros al arco Lille OSC Menos 6.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.03 | 7 % | Expulsión antes del 70′ | 44 % |
| Goles 2.º tiempo Menos 2.5 + Tarjetas VfB Stuttgart Más 0.5 + Tiros al arco Lille OSC Menos 6.5 | 61 % | 61 % | 57 % | 1.65 | 1.70 | 1.03 | 7 % | Empate | 45 % |
| Tarjetas Lille OSC Más 1.5 + Goles 1.er tiempo Menos 3.5 + Córners Más 5.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 57 % |
| Tarjetas Más 3.5 + Goles VfB Stuttgart Menos 4.5 | 60 % | 61 % | 55 % | 1.66 | 1.71 | 1.01 | 6 % | Expulsión antes del 70′ | 55 % |
| Goles Menos 3.5 + Córners Más 5.5 | 58 % | 54 % | 53 % | 1.73 | 1.78 | 1.05 | 6 % | Empate | 24 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.