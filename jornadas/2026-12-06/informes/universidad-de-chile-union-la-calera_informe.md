# Universidad de Chile - Unión La Calera
Chile Liga de Primera · 2026-12-06 16:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Universidad de Chile · primer gol: local 52 %, visitante 42 %, nadie 5 % · gol del favorito antes del 35′: 34 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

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
| Partido abierto (ambos marcan y 3+ goles) | 30 % |
| Sorpresa: gana el no favorito | 27 % |
| Empate | 16 % |
| Expulsión antes del 70′ | 10 % |
| Favorito golpea temprano y gana | 9 % |
| Favorito gana en partido trabado | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.65 | 12.5 | 4.3 | 5.3 | 11.8 | 2.1 |
| visitante | 1.33 | 12.5 | 4.3 | 5.3 | 11.8 | 2.3 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (3.0) · 1–5 | 1.6 (1.6) · 0–3 | 1.3 (1.3) · 0–3 | 1.3 (1.3) · 0–3 | 1.6 (1.7) · 0–3 |
| Córners | 10.6 (10.7) · 6–15 | 5.3 · 2–9 | 5.3 · 2–9 | 4.8 (5.1) · 2–8 | 5.8 (5.7) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.5 (4.4) · 2–8 | 2.2 (2.1) · 0–4 | 2.4 (2.3) · 1–4 | 1.5 (1.5) · 0–3 | 3.0 · 1–6 |
| Remates | 24.9 · 18–32 | 12.5 · 7–18 | 12.4 · 7–18 | 11.2 · 7–16 | 13.7 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–6 | 4.7 · 2–8 |
| Faltas | 23.6 · 17–30 | 11.8 · 7–16 | 11.8 · 7–16 | 10.6 · 7–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.5 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 7.9 · 4–13 | 8.1 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.0 · 12–28 | 20.0 · 13–28 | 17.9 · 11.9–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 3.0 · 1–6 | 2.7 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Universidad de Chile Menos 2.5 | 1.26 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (51 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.57 | 61 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Unión La Calera +2 | 1.26 | 78 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (28 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 74 % | Empate (79 %) | Partido abierto (ambos marcan y 3+ goles) (74 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.36 | 70 % | 72 % | Favorito golpea temprano y gana (81 %) | Expulsión antes del 70′ (30 %) | Alta probabilidad |
| Quién saca más | Más corners: Unión La Calera | 3.30 | 35 % | 29 % | Favorito golpea temprano y gana (43 %) | Sorpresa: gana el no favorito (29 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 81 % | 83 % | +0 pts | +7 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.28 | 82 % | 82 % | 82 % | +0 pts | +4 % | 68 % | +0.8 | 1.26 | Empate | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Más 8.0 | 1.31 | 78 % | 78 % | 78 % | +0 pts | +3 % | 69 % | +0.8 | 1.31 | Expulsión antes del 70′ | Alta probabilidad · asiática: devuelve 10 % |
| Hándicap Unión La Calera +2 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 78 % | — | 1.32 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Goles Universidad de Chile Menos 2.5 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 78 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 13.0 | 1.32 | 77 % | 77 % | 77 % | +0 pts | +2 % | 69 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 75 % | +0.8 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -2 % | 77 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Unión La Calera Más 0.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -3 % | 74 % | +0.8 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| No hay empate | 1.27 | 74 % | 74 % | 74 % | +0 pts | -6 % | 74 % | — | 1.39 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Goles 1.er tiempo Más 0.5 | 1.34 | 73 % | 72 % | 73 % | +0 pts | -3 % | 73 % | +0.7 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -5 % | 71 % | +0.6 | 1.42 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 12.5 | 1.32 | 73 % | 73 % | 73 % | +0 pts | -4 % | 70 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.28 | 72 % | 76 % | 72 % | +0 pts | -7 % | 70 % | +0.6 | 1.42 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 3.75 | 1.37 | 72 % | 71 % | 72 % | +0 pts | -2 % | 72 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +11 % | 60 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Goles 1.er tiempo Menos 1.75 | 1.37 | 71 % | 71 % | 71 % | +0 pts | -3 % | 71 % | +0.4 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % · ★ enfoque a favor |
| Hándicap Universidad de Chile +1 | 1.38 | 70 % | 70 % | 70 % | +0 pts | -3 % | 70 % | — | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Hándicap Universidad de Chile +0.5 | 1.40 | 70 % | 70 % | 70 % | +0 pts | -2 % | 70 % | — | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Universidad de Chile o empate | 1.38 | 70 % | 70 % | 70 % | +0 pts | -3 % | 70 % | — | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Tarjetas Menos 5.5 | 1.36 | 70 % | 71 % | 70 % | +0 pts | -5 % | 72 % | +0.4 | 1.47 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 12.0 | 1.53 | 68 % | 67 % | 68 % | +0 pts | +4 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +3 % | 59 % | +0.5 | 1.52 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Goles 1.er tiempo Más 0.75 | 1.45 | 67 % | 67 % | 67 % | +0 pts | -2 % | 67 % | +0.5 | 1.53 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Córners Unión La Calera Más 3.5 | 1.50 | 67 % | 62 % | 67 % | +0 pts | +1 % | 64 % | +0.7 | 1.53 | Expulsión antes del 70′ | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Unión La Calera Más 7.5 | 7.40 | 16 % | 13 % | 16 % | +0 pts | +20 % | 13 % | -0.8 | 7.04 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Unión La Calera Más 6.5 | 4.75 | 25 % | 20 % | 25 % | +0 pts | +17 % | 21 % | -0.4 | 4.41 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 3.45 | 34 % | 32 % | 34 % | +0 pts | +17 % | 27 % | -0.3 | 3.14 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Más corners: Unión La Calera | 3.30 | 35 % | 25 % | 35 % | +0 pts | +15 % | 29 % | — | 3.03 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 5.0 | 2.15 | 54 % | 51 % | 54 % | +0 pts | +15 % | 44 % | +0.1 | 1.94 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners Unión La Calera Más 5.5 | 3.05 | 37 % | 31 % | 37 % | +0 pts | +11 % | 32 % | -0.1 | 2.90 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 6.0 | 1.57 | 71 % | 68 % | 71 % | +0 pts | +11 % | 60 % | +0.5 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners 1.er tiempo Menos 7.0 | 1.28 | 83 % | 81 % | 83 % | +0 pts | +7 % | 74 % | +1.0 | 1.24 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.42 | 44 % | 43 % | 44 % | +0 pts | +6 % | 36 % | -0.2 | 2.39 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.65 | 64 % | 66 % | 64 % | +0 pts | +6 % | 50 % | +0.3 | 1.60 | Empate | Valor · asiática: devuelve 18 % |
| Córners Menos 11.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +6 % | 47 % | +0.1 | 1.84 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Unión La Calera Más 4.5 | 2.05 | 51 % | 46 % | 51 % | +0 pts | +6 % | 48 % | +0.3 | 2.02 | Expulsión antes del 70′ | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Más 3.0 | 1.28 | 82 % | 82 % | 82 % | +0 pts | +4 % | 68 % | +0.8 | 1.26 | Empate | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Córners Menos 12.0 | 1.53 | 68 % | 67 % | 68 % | +0 pts | +4 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 10.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +4 % | 47 % | +0.2 | 1.87 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +3 % | 59 % | +0.5 | 1.52 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners Unión La Calera Más 7.5 0.8 % de la banca; Córners Unión La Calera Más 6.5 1.1 % de la banca; Córners 1.er tiempo Menos 4.0 1.7 % de la banca; Más corners: Unión La Calera 1.7 % de la banca; Córners 1.er tiempo Menos 5.0 3.3 % de la banca; Córners Unión La Calera Más 5.5 1.4 % de la banca; Córners 1.er tiempo Menos 6.0 5.0 % de la banca; Córners 1.er tiempo Menos 7.0 5.9 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 | 60 % | 62 % | 55 % | 1.68 | 1.73 | 1.17 | 8 % | Expulsión antes del 70′ | 56 % |
| Goles Unión La Calera Menos 3.5 + Ambos 1+ tarjetas: Sí + Tarjetas Más 3.5 | 58 % | 60 % | 53 % | 1.74 | 1.79 | 1.17 | 9 % | Expulsión antes del 70′ | 51 % |
| Goles Más 0.5 + Córners Menos 16.5 + Ambos marcan: Sí | 59 % | 58 % | 55 % | 1.68 | 1.73 | 1.08 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 52 % |
| Goles Más 0.5 + Ambos marcan: Sí | 61 % | 61 % | 56 % | 1.65 | 1.70 | 1.05 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Córners Unión La Calera Más 3.5 + Goles Universidad de Chile Menos 3.5 | 62 % | 67 % | 57 % | 1.62 | 1.66 | 1.0 | 8 % | Favorito gana en partido trabado | 58 % |
| Goles 1.er tiempo Menos 3.5 + Córners 2.º tiempo Más 2.5 + Universidad de Chile o empate | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Favorito gana en partido trabado | 0 % |
| Hándicap Unión La Calera +3 + Goles Unión La Calera Menos 3.5 + Universidad de Chile o empate | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Empate | 0 % |
| Córners Unión La Calera Más 3.5 + Hándicap Unión La Calera +3 | 62 % | 67 % | 57 % | 1.62 | 1.67 | 1.0 | 8 % | Empate | 64 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.