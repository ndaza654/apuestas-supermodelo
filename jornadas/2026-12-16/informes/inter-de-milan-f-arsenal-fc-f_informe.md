# Inter de Milán (F) - Arsenal FC (F)
UEFA Clubs Champions League (F) · 2026-12-16 15:00

**Tipo de partido:** Favorito claro · abierto · normal · **Favorito:** Arsenal FC (F) · primer gol: local 24 %, visitante 74 %, nadie 3 % · gol del favorito antes del 35′: 53 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 25 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 26 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Hándicap y victoria de Arsenal FC (F), Goles de Arsenal FC (F) (Más), Remates / tiros al arco de Arsenal FC (F).

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Hándicap y victoria de Arsenal FC (F) | ✅ favorece | favorito claro: manda en el marcador y en el territorio |
| Goles de Arsenal FC (F) (Más) | ✅ favorece | favorito claro contra rival que sufre |
| Remates / tiros al arco de Arsenal FC (F) | ✅ favorece | el que domina remata más |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | si el favorito marca pronto, sus córners se apagan; si el rival forzara, suben |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante; favorito claro: poca fricción y, si hay goleada, menos tarjetas |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 41 % |
| Favorito golpea temprano y gana | 21 % |
| Favorito gana en partido trabado | 12 % |
| Empate | 9 % |
| Sorpresa: gana el no favorito | 9 % |
| Expulsión antes del 70′ | 8 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 0.92 | 12.5 | 4.3 | 4.8 | 12.1 | 2.0 |
| visitante | 2.49 | 12.5 | 4.3 | 4.8 | 12.1 | 1.3 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.5) · 1–6 | 0.9 (0.9) · 0–2 | 2.5 (2.5) · 1–4 | 1.6 (1.6) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 9.8 (9.7) · 6–14 | 4.9 · 2–8 | 4.9 · 2–8 | 4.4 (4.7) · 2–7 | 5.4 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 3.3 (3.1) · 1–6 | 2.0 (1.9) · 0–4 | 1.3 (1.2) · 0–3 | 1.2 (1.0) · 0–3 | 2.1 · 0–4 |
| Remates | 25.2 · 18–32 | 12.6 · 7–18 | 12.6 · 8–18 | 11.3 · 7–16 | 13.9 · 9–19 |
| Tiros al arco | 8.7 · 5–13 | 4.4 · 2–7 | 4.4 · 2–7 | 3.9 · 2–7 | 4.8 · 2–8 |
| Faltas | 24.2 · 18–31 | 12.1 · 8–17 | 12.0 · 8–17 | 10.8 · 7–15 | 13.3 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.8 · 5–14 |
| Saques de banda | 39.9 · 29–52 | 20.0 · 12–28 | 19.9 · 12–28 | 17.9 · 12–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 1.9 · 0–4 | 3.4 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Arsenal FC (F) Menos 3.5 | 1.29 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (67 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.65 | 57 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Resultado y hándicap | Descanso o final: Arsenal FC (F) | 1.25 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Sorpresa: gana el no favorito (11 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 2.º tiempo Más 3.5 | 1.30 | 76 % | 73 % | Empate (78 %) | Expulsión antes del 70′ (70 %) | Alta probabilidad |
| Tarjetas | Tarjetas 1.er tiempo Más 0.5 | 1.50 | 67 % | 63 % | Expulsión antes del 70′ (89 %) | Partido abierto (ambos marcan y 3+ goles) (63 %) | Alta probabilidad |
| Quién saca más | Más tarjetas: Inter de Milán (F) | 1.78 | 54 % | 52 % | Expulsión antes del 70′ (58 %) | Favorito golpea temprano y gana (52 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Menos 12.0 | 1.31 | 77 % | 77 % | 77 % | +0 pts | +1 % | 69 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 8 % |
| Descanso o final: Arsenal FC (F) | 1.25 | 77 % | 75 % | 77 % | +0 pts | -4 % | 77 % | — | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Goles Arsenal FC (F) Menos 3.5 | 1.29 | 76 % | 75 % | 76 % | +1 pts | -2 % | 76 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.30 | 76 % | 74 % | 76 % | +0 pts | -2 % | 73 % | +0.8 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Inter de Milán (F) Menos 1.5 | 1.28 | 76 % | 76 % | 76 % | -0 pts | -3 % | 76 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 74 % | 75 % | +0 pts | +6 % | 62 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 7.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 71 % | +0.7 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Ambos 2+ tarjetas: No | 1.27 | 74 % | 76 % | 77 % | -3 pts | -7 % | 76 % | — | 1.40 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 4.5 | 1.33 | 73 % | 73 % | 73 % | +0 pts | -2 % | 73 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Arsenal FC (F) Más 1.5 | 1.33 | 73 % | 73 % | 73 % | +0 pts | -3 % | 73 % | +0.7 | 1.41 | Empate | Alta probabilidad · ★ enfoque a favor |
| Gana Arsenal FC (F) | 1.35 | 73 % | 72 % | 73 % | +0 pts | -2 % | 73 % | — | 1.41 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 11.5 | 1.31 | 73 % | 74 % | 72 % | +0 pts | -5 % | 71 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles 1.er tiempo Menos 2.0 | 1.34 | 72 % | 73 % | 73 % | -0 pts | -3 % | 72 % | +0.3 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 26 % |
| Hándicap Inter de Milán (F) +3 | 1.38 | 72 % | 70 % | 71 % | +0 pts | -1 % | 72 % | — | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Goles 2.º tiempo Menos 2.5 | 1.40 | 70 % | 69 % | 70 % | +0 pts | -2 % | 70 % | +0.5 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.40 | 70 % | 69 % | 70 % | +0 pts | -2 % | 68 % | +0.5 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.52 | 70 % | 69 % | 70 % | +0 pts | +6 % | 58 % | +0.5 | 1.48 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Goles 1.er tiempo Más 1.0 | 1.42 | 70 % | 69 % | 69 % | +0 pts | -1 % | 70 % | +0.5 | 1.48 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 33 % · ★ enfoque a favor |
| Córners Menos 11.0 | 1.52 | 68 % | 68 % | 68 % | -0 pts | +3 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Goles Más 2.5 | 1.42 | 68 % | 68 % | 67 % | +0 pts | -4 % | 68 % | +0.5 | 1.52 | Empate | Alta probabilidad · ★ enfoque a favor |
| Tarjetas 1.er tiempo Más 0.5 | 1.50 | 67 % | 64 % | 65 % | +2 pts | -0 % | 63 % | +0.6 | 1.55 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.40 | 66 % | 69 % | 66 % | -0 pts | -8 % | 64 % | +0.4 | 1.56 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Ambos 1+ tarjetas: Sí | 1.52 | 66 % | 63 % | 63 % | +3 pts | +0 % | 60 % | — | 1.57 | Favorito golpea temprano y gana | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más corners: Inter de Milán (F) | 4.10 | 33 % | 18 % | 31 % | +2 pts | +34 % | 34 % | — | 3.26 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 25 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 4.0 | 2.80 | 41 % | 40 % | 41 % | +0 pts | +16 % | 33 % | -0.2 | 2.54 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.85 | 62 % | 59 % | 61 % | +0 pts | +14 % | 51 % | +0.3 | 1.68 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Córners Inter de Milán (F) Más 3.5 | 1.87 | 60 % | 50 % | 58 % | +2 pts | +12 % | 61 % | +0.5 | 1.73 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Más 4.0 | 1.90 | 56 % | 58 % | 57 % | -0 pts | +7 % | 44 % | +0.2 | 1.83 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Más 9.0 | 1.87 | 57 % | 56 % | 57 % | +0 pts | +7 % | 46 % | +0.2 | 1.81 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.42 | 44 % | 43 % | 44 % | +0 pts | +6 % | 35 % | -0.1 | 2.39 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.52 | 70 % | 69 % | 70 % | +0 pts | +6 % | 58 % | +0.5 | 1.48 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.40 | 76 % | 74 % | 75 % | +0 pts | +6 % | 62 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 10.0 | 1.87 | 55 % | 56 % | 56 % | -0 pts | +4 % | 47 % | +0.1 | 1.87 | Empate | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.52 | 68 % | 68 % | 68 % | -0 pts | +3 % | 59 % | +0.4 | 1.52 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Más corners: Inter de Milán (F) 2.7 % de la banca; Córners 1.er tiempo Menos 4.0 2.2 % de la banca; Córners 1.er tiempo Menos 5.0 4.1 % de la banca; Córners Inter de Milán (F) Más 3.5 3.4 % de la banca; Córners 1.er tiempo Más 4.0 2.0 % de la banca; Córners Más 9.0 2.0 % de la banca; Córners Más 10.0 1.1 % de la banca; Córners Más 8.0 2.9 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #429 (sin racha) | empate ≥3,90, visitante ≤2,00 | Ambos marcan: Sí | 4451 partidos: Ambos Sí 52.8 % contra 54.0 % que ya da el precio (-1.1 pts ± 1.5) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 | 55 % | 55 % | 50 % | 1.83 | 1.89 | 1.34 | 10 % | Expulsión antes del 70′ | 46 % |
| Arsenal FC (F) o empate + 1.er tiempo: Arsenal FC (F) + Descanso o final: Arsenal FC (F) | 53 % | 56 % | 48 % | 1.90 | 1.96 | 1.38 | 14 % | Favorito golpea temprano y gana | 58 % |
| 1.er tiempo: Arsenal FC (F) + Descanso o final: Arsenal FC (F) | 54 % | 57 % | 49 % | 1.85 | 1.90 | 1.26 | 12 % | Favorito golpea temprano y gana | 58 % |
| Ambos 1+ tarjetas: Sí + Tarjetas Más 2.5 + Goles Menos 6.5 | 52 % | 52 % | 47 % | 1.94 | 2.00 | 1.35 | 11 % | Expulsión antes del 70′ | 45 % |
| Hándicap Inter de Milán (F) +4 + Córners 2.º tiempo Más 3.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.02 | 7 % | Empate | 50 % |
| Hándicap Inter de Milán (F) +4 + Goles Arsenal FC (F) Menos 4.5 + Córners 1.er tiempo Menos 5.5 | 59 % | 61 % | 54 % | 1.70 | 1.76 | 1.08 | 8 % | Empate | 48 % |
| Arsenal FC (F) o empate + Córners 2.º tiempo Más 3.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.0 | 6 % | Empate | 67 % |
| Tarjetas 1.er tiempo Más 0.5 + Goles Inter de Milán (F) Menos 2.5 | 62 % | 63 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Expulsión antes del 70′ | 58 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.