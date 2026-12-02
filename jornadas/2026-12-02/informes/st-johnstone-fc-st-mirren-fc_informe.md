# St Johnstone FC - St Mirren FC
Escocia Premiership · 2026-12-02 14:45

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** St Johnstone FC · primer gol: local 57 %, visitante 38 %, nadie 5 % · gol del favorito antes del 35′: 37 %

**Base de la liga:** Escocia Premiership · 2.87 goles/partido, Más 2.5 56 %, ambos marcan 51 % · córners 10.6 · tarjetas (amarilla 1, roja 2) 4.1 (903 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | St Johnstone FC favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro cerca de la media y sin otros factores de fricción |
| Líneas de jugador | ➖ neutro | 4 jugadores con titularidad dudosa: esperar el once |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 32 % |
| Sorpresa: gana el no favorito | 23 % |
| Empate | 14 % |
| Favorito golpea temprano y gana | 11 % |
| Favorito gana en partido trabado | 10 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro Nicolson D.: 4.2 tarjetas/partido contra 4.12 de la liga (prior de la liga (Escocia Premiership)) en 28 partidos → tarjetas ×1.01 (encogido por muestra).
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.75 | 14.0 | 4.9 | 5.4 | 11.2 | 1.8 |
| visitante | 1.24 | 11.4 | 4.1 | 5.4 | 11.4 | 2.3 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.0 (3.0) · 1–5 | 1.8 (1.8) · 0–3 | 1.2 (1.2) · 0–3 | 1.3 (1.3) · 0–3 | 1.7 (1.7) · 0–3 |
| Córners | 10.8 (10.9) · 6–15 | 5.4 · 2–9 | 5.4 · 2–9 | 4.8 (5.3) · 2–8 | 6.0 (5.7) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.1 (4.1) · 1–7 | 1.8 (1.8) · 0–4 | 2.3 (2.3) · 1–4 | 1.4 (1.5) · 0–3 | 2.7 · 1–5 |
| Remates | 25.5 (25.3) · 19–33 | 14.0 (14.0) · 9–20 | 11.5 (11.4) · 7–17 | 11.4 · 7–16 | 14.2 · 9–19 |
| Tiros al arco | 9.0 (9.0) · 5–13 | 4.8 (4.9) · 2–8 | 4.2 (4.1) · 1–7 | 4.0 · 2–7 | 5.0 · 2–8 |
| Faltas | 22.7 · 17–29 | 11.2 · 7–16 | 11.5 · 7–16 | 10.1 · 6–14 | 12.6 · 8–17 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.9 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.1 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 39.8 · 29–52 | 19.9 · 12–28 | 19.9 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 2.9 · 1–6 | 3.1 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.29 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Alta probabilidad |
| Resultado y hándicap | No hay empate | 1.26 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.32 | 82 % | 75 % | Favorito gana en partido trabado (77 %) | Sorpresa: gana el no favorito (75 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.27 | 77 % | 76 % | Expulsión antes del 70′ (87 %) | Favorito golpea temprano y gana (71 %) | Alta probabilidad |
| Remates | Remates Más 21.5 | 1.26 | 76 % | 69 % | Partido abierto (ambos marcan y 3+ goles) (85 %) | Favorito gana en partido trabado (67 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco St Mirren FC Menos 5.5 | 1.27 | 75 % | 59 % | Favorito gana en partido trabado (93 %) | Sorpresa: gana el no favorito (59 %) | Alta probabilidad |
| Jugadores | Louis Lloyd anota o asiste | 2.95 | 32 % | 16 % | Partido abierto (ambos marcan y 3+ goles) (47 %) | Sorpresa: gana el no favorito (16 %) | Cara |
| Quién saca más | Más corners: St Mirren FC | 2.95 | 38 % | 31 % | Favorito golpea temprano y gana (47 %) | Sorpresa: gana el no favorito (31 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Más 3.0 | 1.25 | 83 % | 83 % | 83 % | -0 pts | +4 % | 70 % | +0.8 | 1.24 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners 1.er tiempo Menos 7.0 | 1.32 | 82 % | 79 % | 82 % | +1 pts | +9 % | 75 % | +1.0 | 1.25 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Más 8.0 | 1.28 | 80 % | 80 % | 80 % | +0 pts | +3 % | 73 % | +0.8 | 1.28 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 9 % |
| Ambos 1+ tarjetas: Sí | 1.27 | 77 % | 76 % | 78 % | -0 pts | -2 % | 76 % | — | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.5 | 1.32 | 76 % | 73 % | 75 % | +1 pts | +1 % | 76 % | +0.7 | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Más 21.5 | 1.26 | 76 % | 77 % | 76 % | -0 pts | -4 % | 69 % | +0.7 | 1.35 | Favorito gana en partido trabado | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.29 | 76 % | 75 % | 76 % | +0 pts | -2 % | 76 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| No hay empate | 1.26 | 76 % | 75 % | 75 % | +1 pts | -4 % | 76 % | — | 1.35 | Empate | Alta probabilidad |
| Córners Menos 13.0 | 1.36 | 76 % | 75 % | 75 % | +0 pts | +3 % | 67 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Tiros al arco St Mirren FC Menos 5.5 | 1.27 | 75 % | 76 % | 76 % | -0 pts | -4 % | 59 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates St Johnstone FC Menos 16.5 | 1.26 | 75 % | 77 % | 75 % | +1 pts | -5 % | 69 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles St Johnstone FC Menos 2.5 | 1.30 | 75 % | 74 % | 74 % | +0 pts | -3 % | 75 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.5 | 1.28 | 74 % | 76 % | 75 % | -0 pts | -5 % | 75 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad |
| Tarjetas Más 2.5 | 1.30 | 74 % | 74 % | 75 % | -1 pts | -3 % | 72 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| St Johnstone FC o empate | 1.32 | 74 % | 74 % | 74 % | -0 pts | -2 % | 74 % | — | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap St Johnstone FC +1 | 1.32 | 74 % | 74 % | 74 % | -0 pts | -2 % | 74 % | — | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap St Mirren FC +2 | 1.32 | 74 % | 74 % | 74 % | -0 pts | -3 % | 74 % | — | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.25 | 74 % | 78 % | 74 % | -0 pts | -8 % | 73 % | +0.6 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 28.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -5 % | 64 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates St Mirren FC Menos 13.5 | 1.30 | 73 % | 74 % | 73 % | +0 pts | -5 % | 68 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Menos 1.75 | 1.36 | 72 % | 72 % | 70 % | +1 pts | -2 % | 72 % | +0.4 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % |
| Goles 1.er tiempo Más 0.5 | 1.35 | 72 % | 72 % | 73 % | -1 pts | -3 % | 72 % | +0.7 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Goles Menos 3.75 | 1.38 | 72 % | 71 % | 71 % | +1 pts | -1 % | 72 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Remates St Johnstone FC Más 11.5 | 1.32 | 71 % | 73 % | 71 % | +0 pts | -6 % | 68 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Menos 10.5 | 1.36 | 71 % | 71 % | 70 % | +1 pts | -3 % | 54 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack Baird anota o asiste | 8.25 | 15 % | 11 % | 14 % | +0 pts | +21 % | 7 % | — | 7.87 | Empate | Valor frágil (depende de un guion) |
| Alex Gogic anota o asiste | 9.75 | 12 % | 9 % | 13 % | -0 pts | +20 % | 8 % | — | 9.68 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.70 | 32 % | 30 % | 32 % | +1 pts | +20 % | 26 % | -0.4 | 3.28 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 2.27 | 52 % | 48 % | 51 % | +1 pts | +19 % | 44 % | +0.1 | 1.99 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Zach Mitchell anota o asiste | 6.70 | 17 % | 13 % | 17 % | +0 pts | +17 % | 8 % | — | 6.48 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 6.0 | 1.65 | 70 % | 66 % | 69 % | +1 pts | +15 % | 61 % | +0.5 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Jayden Richardson anota o asiste | 7.30 | 16 % | 12 % | 16 % | -0 pts | +15 % | 10 % | — | 7.27 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners St Mirren FC Más 7.5 | 6.30 | 18 % | 15 % | 18 % | +0 pts | +14 % | 14 % | -0.7 | 6.19 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Más corners: St Mirren FC | 2.95 | 38 % | 29 % | 37 % | +1 pts | +11 % | 31 % | — | 2.81 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners St Mirren FC Más 6.5 | 4.05 | 27 % | 23 % | 27 % | -0 pts | +9 % | 22 % | -0.4 | 4.00 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.32 | 82 % | 79 % | 82 % | +1 pts | +9 % | 75 % | +1.0 | 1.25 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.57 | 41 % | 41 % | 41 % | -0 pts | +6 % | 35 % | -0.2 | 2.54 | Empate | Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.95 | 54 % | 54 % | 54 % | +0 pts | +5 % | 46 % | +0.0 | 1.92 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.60 | 66 % | 69 % | 66 % | -1 pts | +5 % | 53 % | +0.4 | 1.57 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 12.0 | 1.60 | 66 % | 65 % | 65 % | +0 pts | +5 % | 57 % | +0.3 | 1.57 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 10.0 | 1.80 | 58 % | 58 % | 58 % | +0 pts | +5 % | 52 % | +0.2 | 1.78 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.25 | 83 % | 83 % | 83 % | -0 pts | +4 % | 70 % | +0.8 | 1.24 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners 1.er tiempo Menos 8.0 | 1.15 | 90 % | 87 % | 90 % | +0 pts | +4 % | 84 % | +1.4 | 1.14 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Jack Baird anota o asiste 0.7 % de la banca; Alex Gogic anota o asiste 0.6 % de la banca; Córners 1.er tiempo Menos 4.0 1.9 % de la banca; Córners 1.er tiempo Menos 5.0 3.7 % de la banca; Zach Mitchell anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 5.8 % de la banca; Jayden Richardson anota o asiste 0.6 % de la banca; Córners St Mirren FC Más 7.5 0.7 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap St Mirren FC +3 + Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 | 62 % | 64 % | 57 % | 1.62 | 1.67 | 1.21 | 8 % | Expulsión antes del 70′ | 60 % |
| Goles St Johnstone FC Menos 3.5 + Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.2 | 8 % | Expulsión antes del 70′ | 55 % |
| Hándicap St Mirren FC +3 + Goles St Mirren FC Menos 2.5 + St Johnstone FC o empate | 61 % | 61 % | 56 % | 1.65 | 1.70 | 1.05 | 6 % | Empate | 0 % |
| Goles Menos 5.5 + Tiros al arco St Johnstone FC Menos 8.5 + Córners St Mirren FC Más 3.5 | 62 % | 64 % | 57 % | 1.63 | 1.67 | 1.02 | 9 % | Empate | 55 % |
| Goles St Johnstone FC Menos 3.5 + Tiros al arco St Johnstone FC Menos 8.5 + Córners St Mirren FC Más 3.5 | 61 % | 64 % | 57 % | 1.64 | 1.69 | 1.02 | 10 % | Empate | 54 % |
| Goles St Mirren FC Menos 2.5 + Tiros al arco St Mirren FC Menos 7.5 + Remates Más 21.5 | 61 % | 60 % | 57 % | 1.63 | 1.68 | 0.98 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 41 % |
| Córners 1.er tiempo Menos 5.5 + Goles 1.er tiempo Menos 3.5 | 59 % | 62 % | 55 % | 1.69 | 1.74 | 1.0 | 6 % | Favorito gana en partido trabado | 56 % |
| Córners 1.er tiempo Menos 5.5 + Tiros al arco St Mirren FC Menos 7.5 | 58 % | 60 % | 53 % | 1.73 | 1.78 | 1.01 | 7 % | Favorito gana en partido trabado | 53 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.