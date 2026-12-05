# Sportivo Ameliano - Libertad Asuncion
Paraguay Primera División · 2026-12-05 16:00

**Tipo de partido:** Parejo · medio · normal · **Favorito:** Libertad Asuncion · primer gol: local 41 %, visitante 54 %, nadie 6 % · gol del favorito antes del 35′: 35 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | Libertad Asuncion favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 29 % |
| Sorpresa: gana el no favorito | 26 % |
| Empate | 16 % |
| Favorito golpea temprano y gana | 10 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.26 | 12.5 | 4.3 | 4.5 | 11.8 | 2.1 |
| visitante | 1.63 | 12.5 | 4.3 | 4.5 | 11.8 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.9 (2.9) · 1–5 | 1.3 (1.3) · 0–3 | 1.6 (1.6) · 0–3 | 1.3 (1.2) · 0–3 | 1.6 (1.7) · 0–3 |
| Córners | 9.1 (9.0) · 5–13 | 4.5 · 2–8 | 4.5 · 2–8 | 4.1 (4.3) · 2–7 | 5.0 (4.8) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 4.2 · 2–7 | 2.1 · 0–4 | 2.1 · 0–4 | 1.4 · 0–3 | 2.8 · 1–5 |
| Remates | 25.1 · 18–32 | 12.5 · 7–18 | 12.6 · 7–18 | 11.2 · 7–16 | 13.8 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–7 | 4.8 · 2–8 |
| Faltas | 23.5 · 17–30 | 11.9 · 7–16 | 11.7 · 7–16 | 10.5 · 7–15 | 13.0 · 8–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.1 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.2 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 39.7 · 28–52 | 19.9 · 12–28 | 19.8 · 12–28 | 17.7 · 11–24 | 22.0 · 15–30 |
| Atajadas del portero | — | 2.7 · 1–5 | 3.0 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.27 | 78 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.60 | 60 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | Hándicap Sportivo Ameliano +2 | 1.26 | 78 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (26 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 5.5 | 1.30 | 76 % | 75 % | Favorito gana en partido trabado (78 %) | Partido abierto (ambos marcan y 3+ goles) (75 %) | Alta probabilidad |
| Quién saca más | Más corners: Sportivo Ameliano | 3.15 | 35 % | 30 % | Favorito golpea temprano y gana (43 %) | Sorpresa: gana el no favorito (30 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hándicap Sportivo Ameliano +2 | 1.26 | 78 % | 77 % | 78 % | +0 pts | -2 % | 78 % | — | 1.33 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.27 | 78 % | 77 % | 78 % | +0 pts | -1 % | 78 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 11.0 | 1.35 | 76 % | 76 % | 76 % | +0 pts | +3 % | 66 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Menos 5.5 | 1.30 | 76 % | 74 % | 76 % | +0 pts | -2 % | 75 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 7.0 | 1.42 | 74 % | 73 % | 74 % | +0 pts | +5 % | 65 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| No hay empate | 1.29 | 74 % | 74 % | 74 % | +0 pts | -5 % | 74 % | — | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Sportivo Ameliano Más 0.5 | 1.33 | 73 % | 73 % | 73 % | +0 pts | -3 % | 73 % | +0.7 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Libertad Asuncion o empate | 1.36 | 72 % | 72 % | 72 % | +0 pts | -3 % | 72 % | — | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap Libertad Asuncion +1 | 1.36 | 71 % | 72 % | 71 % | +0 pts | -3 % | 72 % | — | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.37 | 71 % | 70 % | 71 % | +0 pts | -2 % | 72 % | +0.7 | 1.44 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners 2.º tiempo Más 3.5 | 1.38 | 71 % | 70 % | 71 % | +0 pts | -2 % | 71 % | +0.6 | 1.45 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 10.5 | 1.35 | 70 % | 71 % | 70 % | +0 pts | -5 % | 68 % | +0.5 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.53 | 70 % | 70 % | 70 % | +0 pts | +7 % | 56 % | +0.5 | 1.48 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.65 | 68 % | 66 % | 68 % | +0 pts | +13 % | 58 % | +0.5 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Hándicap Libertad Asuncion +0.25 | 1.44 | 67 % | 67 % | 67 % | +0 pts | -3 % | 67 % | — | 1.53 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 13 % |
| Córners Más 7.5 | 1.42 | 67 % | 68 % | 67 % | +0 pts | -4 % | 66 % | +0.5 | 1.53 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Menos 3.5 | 1.44 | 67 % | 67 % | 67 % | +0 pts | -4 % | 67 % | +0.3 | 1.54 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.50 | 66 % | 65 % | 66 % | +0 pts | -1 % | 66 % | +0.5 | 1.57 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 18 % · ★ enfoque a favor |
| Córners Menos 10.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 56 % | +0.3 | 1.58 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.40 | 48 % | 46 % | 48 % | +0 pts | +16 % | 39 % | -0.0 | 2.16 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.65 | 68 % | 66 % | 68 % | +0 pts | +13 % | 58 % | +0.5 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Más corners: Sportivo Ameliano | 3.15 | 35 % | 26 % | 35 % | +0 pts | +11 % | 30 % | — | 3.02 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Más 8.0 | 1.75 | 61 % | 61 % | 61 % | +0 pts | +7 % | 53 % | +0.3 | 1.69 | Favorito golpea temprano y gana | Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Más 3.0 | 1.53 | 70 % | 70 % | 70 % | +0 pts | +7 % | 56 % | +0.5 | 1.48 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Más 4.0 | 2.15 | 49 % | 52 % | 49 % | +0 pts | +6 % | 40 % | +0.0 | 2.11 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Más 9.0 | 2.25 | 47 % | 47 % | 47 % | +0 pts | +6 % | 42 % | +0.0 | 2.21 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 7.0 | 1.42 | 74 % | 73 % | 74 % | +0 pts | +5 % | 65 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 9.0 | 2.02 | 52 % | 52 % | 52 % | +0 pts | +5 % | 43 % | -0.0 | 2.00 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 10.0 | 1.60 | 65 % | 65 % | 65 % | +0 pts | +4 % | 56 % | +0.3 | 1.58 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.9 % de la banca; Córners 1.er tiempo Menos 5.0 5.0 % de la banca; Más corners: Sportivo Ameliano 1.2 % de la banca; Córners Más 8.0 2.3 % de la banca; Córners 1.er tiempo Más 3.0 3.1 % de la banca; Córners 1.er tiempo Más 4.0 1.4 % de la banca; Córners Más 9.0 1.3 % de la banca; Córners Más 7.0 3.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Sportivo Ameliano +3 + Goles Libertad Asuncion Menos 3.5 + Córners 2.º tiempo Más 3.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.05 | 7 % | Sorpresa: gana el no favorito | 60 % |
| Hándicap Sportivo Ameliano +3 + Goles Sportivo Ameliano Menos 2.5 + Libertad Asuncion o empate | 60 % | 60 % | 56 % | 1.67 | 1.72 | 1.06 | 6 % | Empate | 0 % |
| Goles Más 0.5 + Ambos marcan: Sí | 59 % | 60 % | 54 % | 1.68 | 1.73 | 1.06 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |
| Córners 2.º tiempo Más 3.5 + Goles Sportivo Ameliano Menos 2.5 | 62 % | 63 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Favorito gana en partido trabado | 46 % |
| Goles 2.º tiempo Menos 2.5 + Córners Más 6.5 | 61 % | 61 % | 57 % | 1.65 | 1.70 | 0.99 | 5 % | Empate | 45 % |
| Goles 1.er tiempo Más 0.5 + Ambos marcan: Sí | 50 % | 52 % | 46 % | 1.99 | 2.05 | 1.18 | 9 % | Partido abierto (ambos marcan y 3+ goles) | 48 % |
| Goles 2.º tiempo Menos 2.5 + Córners 1.er tiempo Menos 5.5 | 59 % | 61 % | 55 % | 1.70 | 1.75 | 1.0 | 6 % | Empate | 42 % |
| Goles 1.er tiempo Más 0.5 + Córners Más 6.5 | 57 % | 57 % | 53 % | 1.76 | 1.82 | 1.01 | 6 % | Favorito golpea temprano y gana | 38 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.