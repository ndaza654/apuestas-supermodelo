# PSV Eindhoven - Atlético Madrid
Champions League Champions League · 2026-12-09 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** Atlético Madrid · primer gol: local 39 %, visitante 57 %, nadie 3 % · gol del favorito antes del 35′: 39 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Atlético Madrid favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 37 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 12 % |
| Expulsión antes del 70′ | 10 % |
| Favorito golpea temprano y gana | 9 % |
| Favorito gana en partido trabado | 9 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.41 | 13.1 | 4.4 | 4.6 | 11.5 | 2.3 |
| visitante | 1.95 | 15.1 | 5.7 | 5.4 | 11.0 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.3 (3.5) · 1–6 | 1.4 (1.4) · 0–3 | 1.9 (2.0) · 0–4 | 1.5 (1.5) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 10.0 (10.0) · 6–15 | 4.6 (4.6) · 2–8 | 5.4 (5.4) · 2–9 | 4.5 (4.8) · 2–7 | 5.5 (5.2) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 (4.3) · 2–8 | 2.3 (2.2) · 1–4 | 2.2 (2.1) · 1–4 | 1.5 (1.5) · 0–3 | 3.0 · 1–6 |
| Remates | 28.1 (28.0) · 21–36 | 13.0 (13.1) · 8–19 | 15.1 (15.1) · 9–21 | 12.5 · 8–17 | 15.6 · 10–21 |
| Tiros al arco | 10.1 (10.1) · 6–14 | 4.4 (4.4) · 2–7 | 5.7 (5.7) · 3–9 | 4.5 (4.7) · 2–7 | 5.6 · 3–9 |
| Faltas | 22.6 (21.9) · 17–29 | 11.6 (11.3) · 7–16 | 11.0 (10.8) · 7–15 | 10.1 · 6–14 | 12.5 · 8–17 |
| Fueras de lugar | 3.6 (3.6) · 1–6 | 1.6 (1.6) · 0–3 | 2.0 (2.0) · 0–4 | 1.6 (1.9) · 0–3 | 2.0 · 0–4 |
| Saques de meta | 14.8 (14.7) · 9–21 | 7.6 (7.5) · 3–12 | 7.2 (7.2) · 3–12 | 6.6 (6.9) · 3–10 | 8.2 · 4–13 |
| Saques de banda | 31.4 (31.2) · 22–41 | 15.2 (15.2) · 9–22 | 16.2 (16.2) · 10–23 | 14.0 (16.5) · 9–20 | 17.4 · 11–24 |
| Atajadas del portero | — | 3.8 · 1–7 | 3.0 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.33 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (58 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.75 | 34 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Cara |
| Resultado y hándicap | Hándicap Atlético Madrid +1 | 1.32 | 74 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 2.º tiempo Más 3.5 | 1.27 | 77 % | 78 % | Partido abierto (ambos marcan y 3+ goles) (79 %) | Favorito golpea temprano y gana (74 %) | Alta probabilidad |
| Tarjetas | Tarjetas Más 2.5 | 1.27 | 79 % | 77 % | Expulsión antes del 70′ (98 %) | Favorito golpea temprano y gana (72 %) | Alta probabilidad |
| Faltas | Faltas Más 21.5 | 1.80 | 56 % | 56 % | Expulsión antes del 70′ (61 %) | Empate (56 %) | Justa |
| Remates | Remates PSV Eindhoven Más 10.5 | 1.30 | 72 % | 77 % | Partido abierto (ambos marcan y 3+ goles) (78 %) | Favorito gana en partido trabado (59 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco Más 8.5 | 1.42 | 67 % | 70 % | Partido abierto (ambos marcan y 3+ goles) (83 %) | Favorito gana en partido trabado (44 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Menos 4.5 | 1.32 | 71 % | 70 % | Favorito gana en partido trabado (72 %) | Empate (70 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Atlético Madrid Menos 8.5 | 1.36 | 70 % | 68 % | Sorpresa: gana el no favorito (76 %) | Favorito golpea temprano y gana (63 %) | Alta probabilidad |
| Saques de banda | Saques de banda 1.er tiempo Menos 16.5 | 1.78 | 63 % | 62 % | Empate (65 %) | Partido abierto (ambos marcan y 3+ goles) (62 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Matěj Kovář atajadas 5+ | 2.85 | 33 % | 31 % | Empate (37 %) | Expulsión antes del 70′ (30 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 2.5 | 1.27 | 79 % | 76 % | 77 % | +2 pts | +0 % | 77 % | +0.8 | 1.30 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.27 | 77 % | 76 % | 78 % | -1 pts | -2 % | 78 % | +0.8 | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.36 | 77 % | 78 % | 78 % | -1 pts | +5 % | 66 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Tarjetas 1.er tiempo Más 0.5 | 1.31 | 76 % | 74 % | 74 % | +2 pts | +0 % | 74 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +1 pts | +11 % | 66 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Goles 1.er tiempo Más 0.5 | 1.26 | 76 % | 77 % | 78 % | -2 pts | -4 % | 76 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles Menos 4.5 | 1.33 | 76 % | 73 % | 73 % | +3 pts | +1 % | 76 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles PSV Eindhoven Más 0.5 | 1.25 | 76 % | 77 % | 78 % | -2 pts | -5 % | 76 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Córners Atlético Madrid Más 3.5 | 1.25 | 75 % | 78 % | 76 % | -1 pts | -6 % | 75 % | +0.7 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates PSV Eindhoven Menos 15.5 | 1.26 | 75 % | 77 % | 75 % | -0 pts | -6 % | 70 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 12.0 | 1.36 | 75 % | 75 % | 75 % | -0 pts | +2 % | 67 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Remates Menos 31.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 66 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Atlético Madrid Menos 17.5 | 1.28 | 74 % | 76 % | 73 % | +1 pts | -5 % | 69 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Atlético Madrid +1 | 1.32 | 74 % | 73 % | 74 % | -0 pts | -3 % | 74 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Atlético Madrid o empate | 1.32 | 74 % | 73 % | 74 % | -0 pts | -3 % | 74 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Saques de meta PSV Eindhoven Más 5.5 | 1.28 | 73 % | 76 % | 72 % | +1 pts | -6 % | 71 % | +0.6 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Hándicap PSV Eindhoven +2 | 1.35 | 73 % | 72 % | 72 % | +0 pts | -2 % | 73 % | — | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Más 24.5 | 1.31 | 72 % | 74 % | 73 % | -0 pts | -5 % | 74 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Remates PSV Eindhoven Más 10.5 | 1.30 | 72 % | 74 % | 72 % | +0 pts | -6 % | 77 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 73 % | -1 pts | +4 % | 66 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Goles 1.er tiempo Más 0.75 | 1.33 | 72 % | 74 % | 74 % | -2 pts | -4 % | 72 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Tiros al arco PSV Eindhoven Menos 5.5 | 1.34 | 72 % | 72 % | 71 % | +0 pts | -4 % | 54 % | +0.5 | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.40 | 71 % | 69 % | 69 % | +2 pts | +0 % | 72 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar Menos 4.5 | 1.32 | 71 % | 73 % | 72 % | -1 pts | -6 % | 70 % | +0.4 | 1.45 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Robin Le Normand faltas cometidas 1+ | 1.28 | 71 % | 70 % | 69 % | +1 pts | -9 % | 70 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.95 | 40 % | 37 % | 39 % | +1 pts | +18 % | 33 % | -0.2 | 2.63 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.95 | 60 % | 56 % | 59 % | +1 pts | +16 % | 51 % | +0.2 | 1.74 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 16.5 | 1.78 | 63 % | 53 % | 63 % | +0 pts | +12 % | 62 % | +0.6 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 5.20 | 22 % | 20 % | 21 % | +1 pts | +12 % | 17 % | -0.7 | 5.12 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.45 | 76 % | 73 % | 76 % | +1 pts | +11 % | 66 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Menos 10.0 | 2.02 | 52 % | 52 % | 52 % | +1 pts | +6 % | 44 % | -0.0 | 1.98 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.25 | 47 % | 47 % | 47 % | -1 pts | +5 % | 42 % | +0.0 | 2.23 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 87 % | 84 % | 86 % | +1 pts | +5 % | 79 % | +1.1 | 1.18 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 3.0 | 1.36 | 77 % | 78 % | 78 % | -1 pts | +5 % | 66 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 9.0 | 1.75 | 60 % | 60 % | 61 % | -1 pts | +5 % | 54 % | +0.3 | 1.73 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.80 | 58 % | 61 % | 59 % | -1 pts | +4 % | 48 % | +0.2 | 1.78 | Favorito golpea temprano y gana | Valor · asiática: devuelve 18 % |
| Córners Más 8.0 | 1.44 | 72 % | 72 % | 73 % | -1 pts | +4 % | 66 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 56 % | +0.3 | 1.59 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 2.0 | 1.14 | 90 % | 89 % | 91 % | -0 pts | +3 % | 80 % | +1.1 | 1.14 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 12 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.3 % de la banca; Córners 1.er tiempo Menos 5.0 4.3 % de la banca; Saques de banda 1.er tiempo Menos 16.5 3.9 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 5.8 % de la banca; Córners Menos 10.0 1.5 % de la banca; Córners Más 10.0 1.1 % de la banca; Córners 1.er tiempo Menos 7.0 6.3 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 | 61 % | 62 % | 56 % | 1.65 | 1.70 | 1.17 | 8 % | Expulsión antes del 70′ | 57 % |
| Ambos 1+ tarjetas: Sí + Tarjetas PSV Eindhoven Más 1.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.11 | 7 % | Expulsión antes del 70′ | 60 % |
| Goles 2.º tiempo Menos 2.5 + Hándicap PSV Eindhoven +3 + Tiros al arco Menos 14.5 | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.08 | 7 % | Empate | 44 % |
| Goles 2.º tiempo Menos 2.5 + Hándicap PSV Eindhoven +3 + Córners 1.er tiempo Menos 8.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.03 | 7 % | Empate | 46 % |
| Tarjetas PSV Eindhoven Más 1.5 + Tiros al arco Atlético Madrid Más 2.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Expulsión antes del 70′ | 56 % |
| Tarjetas 1.er tiempo Más 0.5 + Córners 2.º tiempo Más 2.5 + Tiros al arco Menos 14.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 57 % |
| Tarjetas Atlético Madrid Más 1.5 + Córners 1.er tiempo Menos 8.5 | 62 % | 62 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Expulsión antes del 70′ | 59 % |
| Tarjetas Atlético Madrid Más 1.5 + Córners Menos 15.5 | 62 % | 61 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Expulsión antes del 70′ | 58 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.