# Unión La Calera - Universidad de Concepcion
Chile Liga de Primera · 2026-11-29 18:30

**Tipo de partido:** Favorito leve · medio · caliente · **Favorito:** Unión La Calera · primer gol: local 60 %, visitante 34 %, nadie 6 % · gol del favorito antes del 35′: 39 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: ningún mercado destaca por contexto.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido | ➖ neutro | ni muchos ni pocos goles esperados |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Resultado / hándicap | ➖ neutro | Unión La Calera favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 29 % |
| Sorpresa: gana el no favorito | 19 % |
| Empate | 17 % |
| Favorito golpea temprano y gana | 13 % |
| Expulsión antes del 70′ | 12 % |
| Favorito gana en partido trabado | 11 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.70 | 12.5 | 4.3 | 5.1 | 11.8 | 2.6 |
| visitante | 1.06 | 12.5 | 4.3 | 5.1 | 11.8 | 2.8 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.8 (2.8) · 1–5 | 1.7 (1.7) · 0–3 | 1.1 (1.1) · 0–2 | 1.2 (1.2) · 0–3 | 1.5 (1.6) · 0–3 |
| Córners | 10.2 (10.2) · 6–15 | 5.1 · 2–9 | 5.1 · 2–9 | 4.6 (4.9) · 2–7 | 5.6 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 5.4 (5.4) · 2–9 | 2.6 (2.6) · 1–5 | 2.8 (2.8) · 1–5 | 1.8 (1.9) · 0–4 | 3.6 · 1–6 |
| Remates | 24.9 · 18–32 | 12.4 · 7–18 | 12.5 · 7–18 | 11.2 · 7–16 | 13.7 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–7 | 4.7 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.8 · 7–16 | 11.8 · 7–16 | 10.6 · 7–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 13–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.3 · 1–6 | 2.6 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Más 1.5 | 1.28 | 76 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito gana en partido trabado (44 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.72 | 55 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Resultado y hándicap | Unión La Calera o empate | 1.26 | 78 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners 2.º tiempo Más 3.5 | 1.26 | 79 % | 78 % | Sorpresa: gana el no favorito (80 %) | Expulsión antes del 70′ (74 %) | Alta probabilidad |
| Tarjetas | Tarjetas Menos 6.5 | 1.38 | 70 % | 72 % | Favorito golpea temprano y gana (80 %) | Expulsión antes del 70′ (34 %) | Alta probabilidad |
| Quién saca más | Más corners: Universidad de Concepcion | 3.30 | 35 % | 30 % | Favorito golpea temprano y gana (44 %) | Sorpresa: gana el no favorito (30 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Más 3.0 | 1.33 | 79 % | 80 % | 79 % | +0 pts | +5 % | 65 % | +0.7 | 1.30 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 2.º tiempo Más 3.5 | 1.26 | 79 % | 77 % | 79 % | +0 pts | -1 % | 78 % | +0.9 | 1.31 | Expulsión antes del 70′ | Alta probabilidad |
| Unión La Calera o empate | 1.26 | 78 % | 78 % | 78 % | +0 pts | -2 % | 78 % | — | 1.32 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Unión La Calera +1 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 78 % | — | 1.32 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles Más 1.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -2 % | 76 % | +0.8 | 1.35 | Favorito gana en partido trabado | Alta probabilidad |
| Goles Unión La Calera Menos 2.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.40 | 74 % | 74 % | 74 % | +0 pts | +4 % | 66 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.0 | 1.50 | 74 % | 71 % | 74 % | +0 pts | +12 % | 64 % | +0.7 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| No hay empate | 1.27 | 74 % | 74 % | 74 % | +0 pts | -6 % | 74 % | — | 1.39 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 12.0 | 1.40 | 74 % | 73 % | 74 % | +0 pts | +3 % | 64 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Hándicap Universidad de Concepcion +2 | 1.34 | 72 % | 72 % | 72 % | +0 pts | -3 % | 72 % | — | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Universidad de Concepcion Menos 1.5 | 1.35 | 72 % | 71 % | 72 % | +0 pts | -3 % | 72 % | +0.5 | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Unión La Calera +0 | 1.40 | 71 % | 70 % | 71 % | +0 pts | -1 % | 71 % | — | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 26 % |
| Goles 1.er tiempo Más 0.5 | 1.40 | 70 % | 69 % | 70 % | +0 pts | -2 % | 70 % | +0.7 | 1.47 | Favorito gana en partido trabado | Alta probabilidad |
| Goles Menos 3.5 | 1.39 | 70 % | 70 % | 70 % | +0 pts | -3 % | 70 % | +0.4 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Menos 6.5 | 1.38 | 70 % | 70 % | 70 % | +0 pts | -4 % | 72 % | +0.4 | 1.48 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 2.º tiempo Menos 6.5 | 1.33 | 70 % | 73 % | 70 % | +0 pts | -8 % | 68 % | +0.4 | 1.48 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Más 3.5 | 1.33 | 69 % | 73 % | 69 % | +0 pts | -8 % | 68 % | +0.5 | 1.48 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Más 2.0 | 1.42 | 69 % | 69 % | 69 % | +0 pts | -2 % | 69 % | +0.5 | 1.49 | Empate | Alta probabilidad · asiática: devuelve 24 % |
| Hándicap Universidad de Concepcion +1.25 | 1.42 | 69 % | 69 % | 69 % | +0 pts | -3 % | 69 % | — | 1.50 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 12 % |
| Córners Más 8.5 | 1.40 | 68 % | 69 % | 68 % | +0 pts | -5 % | 67 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 11.5 | 1.40 | 68 % | 69 % | 68 % | +0 pts | -5 % | 65 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Menos 3.25 | 1.47 | 66 % | 66 % | 66 % | +0 pts | -2 % | 66 % | +0.3 | 1.55 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 5.5 | 1.50 | 66 % | 64 % | 66 % | +0 pts | -1 % | 65 % | +0.4 | 1.56 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Universidad de Concepcion Más 0.5 | 1.44 | 66 % | 66 % | 66 % | +0 pts | -5 % | 66 % | +0.6 | 1.56 | Favorito golpea temprano y gana | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Universidad de Concepcion Más 6.5 | 5.40 | 22 % | 17 % | 22 % | +0 pts | +21 % | 19 % | -0.5 | 4.90 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Universidad de Concepcion Más 7.5 | 8.25 | 15 % | 11 % | 15 % | +0 pts | +20 % | 11 % | -0.9 | 7.95 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 3.15 | 37 % | 35 % | 37 % | +0 pts | +17 % | 30 % | -0.3 | 2.83 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Más corners: Universidad de Concepcion | 3.30 | 35 % | 25 % | 35 % | +0 pts | +17 % | 30 % | — | 2.99 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 5.0 | 2.02 | 57 % | 54 % | 57 % | +0 pts | +16 % | 48 % | +0.2 | 1.81 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners Universidad de Concepcion Más 5.5 | 3.40 | 34 % | 27 % | 34 % | +0 pts | +14 % | 29 % | -0.1 | 3.16 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 6.0 | 1.50 | 74 % | 71 % | 74 % | +0 pts | +12 % | 64 % | +0.7 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Universidad de Concepcion Más 4.5 | 2.25 | 48 % | 42 % | 48 % | +0 pts | +9 % | 44 % | +0.2 | 2.16 | Expulsión antes del 70′ | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Más 4.0 | 1.75 | 61 % | 63 % | 61 % | +0 pts | +6 % | 48 % | +0.3 | 1.70 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 7.0 | 1.23 | 86 % | 83 % | 86 % | +0 pts | +5 % | 78 % | +1.1 | 1.20 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 3.0 | 1.33 | 79 % | 80 % | 79 % | +0 pts | +5 % | 65 % | +0.7 | 1.30 | Empate | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Menos 10.0 | 2.10 | 50 % | 50 % | 50 % | +0 pts | +5 % | 43 % | -0.1 | 2.09 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.12 | 49 % | 49 % | 49 % | +0 pts | +5 % | 42 % | +0.1 | 2.11 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.67 | 63 % | 62 % | 63 % | +0 pts | +5 % | 54 % | +0.2 | 1.65 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.67 | 63 % | 62 % | 63 % | +0 pts | +5 % | 54 % | +0.3 | 1.65 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.40 | 74 % | 74 % | 74 % | +0 pts | +4 % | 66 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners Universidad de Concepcion Más 6.5 1.2 % de la banca; Córners Universidad de Concepcion Más 7.5 0.7 % de la banca; Córners 1.er tiempo Menos 4.0 2.0 % de la banca; Más corners: Universidad de Concepcion 1.8 % de la banca; Córners 1.er tiempo Menos 5.0 3.9 % de la banca; Córners Universidad de Concepcion Más 5.5 1.5 % de la banca; Córners 1.er tiempo Menos 6.0 5.8 % de la banca; Córners Universidad de Concepcion Más 4.5 1.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Unión La Calera +2 + Unión La Calera o empate + Descanso o final: Unión La Calera | 57 % | 58 % | 53 % | 1.74 | 1.79 | 1.33 | 10 % | Favorito golpea temprano y gana | 0 % |
| Unión La Calera o empate + Goles Universidad de Concepcion Menos 2.5 + Descanso o final: Unión La Calera | 57 % | 57 % | 52 % | 1.77 | 1.82 | 1.32 | 10 % | Favorito golpea temprano y gana | 0 % |
| Hándicap Unión La Calera +2 + Goles Universidad de Concepcion Menos 2.5 + Tarjetas Menos 6.5 | 61 % | 61 % | 57 % | 1.64 | 1.68 | 1.04 | 7 % | Favorito golpea temprano y gana | 40 % |
| Córners 1.er tiempo Menos 5.5 + Goles Menos 5.5 | 62 % | 65 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Empate | 55 % |
| Goles Menos 5.5 + Ambos 1+ tarjetas: Sí + Córners Unión La Calera Más 3.5 | 62 % | 58 % | 58 % | 1.62 | 1.66 | 1.0 | 10 % | Favorito gana en partido trabado | 54 % |
| Ambos 1+ tarjetas: Sí + Goles Unión La Calera Menos 3.5 + Córners Unión La Calera Más 3.5 | 61 % | 57 % | 57 % | 1.64 | 1.69 | 1.01 | 10 % | Sorpresa: gana el no favorito | 47 % |
| Córners 1.er tiempo Menos 5.5 + Goles Unión La Calera Menos 3.5 | 61 % | 63 % | 56 % | 1.65 | 1.70 | 1.0 | 6 % | Sorpresa: gana el no favorito | 53 % |
| Goles 1.er tiempo Más 0.5 + Ambos marcan: Sí | 47 % | 48 % | 42 % | 2.15 | 2.21 | 1.2 | 9 % | Partido abierto (ambos marcan y 3+ goles) | 0 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.