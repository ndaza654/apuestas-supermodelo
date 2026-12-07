# HNK Rijeka - NK Lokomotiva Zagreb
Croacia HNL · 2026-12-07 12:00

**Tipo de partido:** Favorito claro · abierto · normal · **Favorito:** HNK Rijeka · primer gol: local 71 %, visitante 24 %, nadie 5 % · gol del favorito antes del 35′: 48 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 26 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 29 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 35 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 38 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Hándicap y victoria de HNK Rijeka, Goles de HNK Rijeka (Más), Remates / tiros al arco de HNK Rijeka, Tarjetas (Menos), Faltas (Menos).

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Hándicap y victoria de HNK Rijeka | ✅ favorece | favorito claro: manda en el marcador y en el territorio |
| Goles de HNK Rijeka (Más) | ✅ favorece | favorito claro contra rival que sufre |
| Remates / tiros al arco de HNK Rijeka | ✅ favorece | el que domina remata más |
| Tarjetas (Menos) | ✅ favorece | árbitro sin dato; favorito claro: poca fricción y, si hay goleada, menos tarjetas |
| Faltas (Menos) | ✅ favorece | árbitro sin dato; favorito claro: poca fricción y, si hay goleada, menos tarjetas |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | si el favorito marca pronto, sus córners se apagan; si el rival forzara, suben |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Favorito golpea temprano y gana | 21 % |
| Favorito gana en partido trabado | 14 % |
| Empate | 12 % |
| Sorpresa: gana el no favorito | 10 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.16 | 12.5 | 4.3 | 5.1 | 11.8 | 2.1 |
| visitante | 0.81 | 12.5 | 4.3 | 5.1 | 11.8 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.0 (3.0) · 1–5 | 2.2 (2.2) · 1–4 | 0.8 (0.8) · 0–2 | 1.4 (1.3) · 0–3 | 1.6 (1.7) · 0–3 |
| Córners | 10.3 (10.2) · 6–15 | 5.2 · 2–9 | 5.1 · 2–9 | 4.7 (5.1) · 2–8 | 5.6 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.1 · 1–7 | 2.1 · 0–4 | 2.1 · 0–4 | 1.4 · 0–3 | 2.7 · 1–5 |
| Remates | 25.1 · 18–32 | 12.6 · 8–18 | 12.5 · 7–18 | 11.3 · 7–16 | 13.8 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.9 · 1–7 | 4.7 · 2–8 |
| Faltas | 23.7 · 17–30 | 11.8 · 8–16 | 11.9 · 8–17 | 10.6 · 6–15 | 13.1 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.0 · 29–52 | 20.0 · 12–28 | 20.0 · 12–28 | 17.9 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.5 · 1–6 | 2.2 · 0–4 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.28 | 77 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.88 | 51 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Resultado y hándicap | Hándicap NK Lokomotiva Zagreb +3 | 1.28 | 77 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (49 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.53 | 72 % | 62 % | Empate (65 %) | Partido abierto (ambos marcan y 3+ goles) (62 %) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Quién saca más | Más corners: NK Lokomotiva Zagreb | 6.10 | 27 % | 23 % | Favorito golpea temprano y gana (32 %) | Sorpresa: gana el no favorito (21 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 35 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hándicap NK Lokomotiva Zagreb +3 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -1 % | 77 % | — | 1.33 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Goles 2.º tiempo Menos 2.5 | 1.28 | 77 % | 76 % | 77 % | +0 pts | -2 % | 77 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.39 | 75 % | 74 % | 75 % | +0 pts | +4 % | 64 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Goles 1.er tiempo Más 0.5 | 1.34 | 74 % | 72 % | 74 % | +0 pts | -2 % | 74 % | +0.8 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Descanso o final: HNK Rijeka | 1.30 | 73 % | 72 % | 73 % | +0 pts | -5 % | 74 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 12.0 | 1.42 | 72 % | 72 % | 72 % | +0 pts | +3 % | 64 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 72 % | 67 % | 72 % | +0 pts | +10 % | 62 % | +0.6 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Más 3.5 | 1.31 | 71 % | 74 % | 71 % | +0 pts | -8 % | 69 % | +0.5 | 1.46 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Menos 1.75 | 1.35 | 71 % | 72 % | 71 % | +0 pts | -5 % | 70 % | +0.3 | 1.46 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 12 % |
| Córners 2.º tiempo Menos 6.5 | 1.32 | 70 % | 73 % | 70 % | +0 pts | -8 % | 68 % | +0.4 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Gana HNK Rijeka | 1.42 | 69 % | 68 % | 69 % | +0 pts | -2 % | 69 % | — | 1.49 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.5 | 1.39 | 68 % | 69 % | 68 % | +0 pts | -5 % | 66 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.47 | 68 % | 66 % | 68 % | +0 pts | -0 % | 68 % | +0.5 | 1.52 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 18 % · ★ enfoque a favor |
| Córners Menos 11.5 | 1.42 | 67 % | 68 % | 67 % | +0 pts | -5 % | 64 % | +0.3 | 1.54 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 3.5 | 1.47 | 65 % | 65 % | 65 % | +0 pts | -4 % | 65 % | +0.3 | 1.59 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Más 2.25 | 1.50 | 65 % | 64 % | 65 % | +0 pts | -2 % | 65 % | +0.4 | 1.59 | Empate | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más corners: NK Lokomotiva Zagreb | 6.10 | 27 % | 10 % | 27 % | +0 pts | +65 % | 23 % | — | 3.99 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 35 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners NK Lokomotiva Zagreb Más 3.5 | 2.25 | 56 % | 42 % | 56 % | +0 pts | +26 % | 54 % | +0.6 | 1.86 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 29 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 3.25 | 36 % | 34 % | 36 % | +0 pts | +17 % | 29 % | -0.3 | 2.95 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 2.07 | 56 % | 53 % | 56 % | +0 pts | +16 % | 47 % | +0.1 | 1.86 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 72 % | 67 % | 72 % | +0 pts | +10 % | 62 % | +0.6 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Más 4.0 | 1.70 | 62 % | 64 % | 62 % | +0 pts | +6 % | 49 % | +0.3 | 1.66 | Empate | Valor · asiática: devuelve 19 % |
| Córners Más 10.0 | 2.10 | 50 % | 50 % | 50 % | +0 pts | +5 % | 42 % | +0.1 | 2.08 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.67 | 63 % | 63 % | 63 % | +0 pts | +5 % | 54 % | +0.4 | 1.64 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Menos 10.0 | 2.12 | 49 % | 49 % | 49 % | +0 pts | +5 % | 41 % | -0.1 | 2.11 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.39 | 75 % | 74 % | 75 % | +0 pts | +4 % | 64 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.67 | 62 % | 62 % | 62 % | +0 pts | +3 % | 53 % | +0.2 | 1.67 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Más corners: NK Lokomotiva Zagreb 3.2 % de la banca; Córners NK Lokomotiva Zagreb Más 3.5 5.1 % de la banca; Córners 1.er tiempo Menos 4.0 1.9 % de la banca; Córners 1.er tiempo Menos 5.0 3.7 % de la banca; Córners 1.er tiempo Menos 6.0 4.5 % de la banca; Córners 1.er tiempo Más 4.0 2.0 % de la banca; Córners Más 10.0 1.2 % de la banca; Córners Más 9.0 1.9 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #453 | local ≤1,50 y empate ≥4,10 | Goles Más 2.5 | 10604 partidos: acierto 61.9 % contra 61.4 % del precio; ROI -3.5 % ± 1.5 (con la mejor cuota -0.1 %) |
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| HNK Rijeka o empate + Goles 1.er tiempo Más 0.5 + Descanso o final: HNK Rijeka | 57 % | 60 % | 54 % | 1.74 | 1.79 | 1.2 | 11 % | Favorito golpea temprano y gana | 17 % |
| Goles 1.er tiempo Más 0.5 + Descanso o final: HNK Rijeka | 59 % | 61 % | 55 % | 1.70 | 1.75 | 1.09 | 10 % | Favorito golpea temprano y gana | 17 % |
| Hándicap NK Lokomotiva Zagreb +4 + Goles HNK Rijeka Menos 4.5 + Córners Más 8.5 | 61 % | 61 % | 56 % | 1.65 | 1.69 | 1.05 | 7 % | Sorpresa: gana el no favorito | 49 % |
| Hándicap NK Lokomotiva Zagreb +4 + Córners Más 8.5 | 62 % | 62 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Sorpresa: gana el no favorito | 50 % |
| Córners 1.er tiempo Menos 5.5 + Goles NK Lokomotiva Zagreb Menos 2.5 | 62 % | 64 % | 57 % | 1.62 | 1.66 | 1.0 | 6 % | Empate | 60 % |
| Córners 1.er tiempo Menos 5.5 + Goles Más 0.5 | 62 % | 64 % | 57 % | 1.62 | 1.67 | 1.0 | 6 % | Favorito golpea temprano y gana | 44 % |
| Goles Más 0.5 + Más corners: HNK Rijeka | 61 % | 43 % | 56 % | 1.64 | 1.69 | 0.99 | 5 % | Sorpresa: gana el no favorito | 48 % |
| ↳ Revisar: la simulación sin contexto se aleja 38 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Goles HNK Rijeka Menos 4.5 + Más corners: HNK Rijeka | 60 % | 43 % | 56 % | 1.66 | 1.71 | 1.0 | 5 % | Sorpresa: gana el no favorito | 49 % |
| ↳ Revisar: la simulación sin contexto se aleja 38 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.