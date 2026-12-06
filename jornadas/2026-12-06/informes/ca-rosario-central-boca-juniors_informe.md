# CA Rosario Central - Boca Juniors
Argentina Liga Profesional · 2026-12-06 20:00

**Tipo de partido:** Parejo · cerrado · caliente · **Favorito:** Boca Juniors · primer gol: local 41 %, visitante 48 %, nadie 11 % · gol del favorito antes del 35′: 28 %

**Base de la liga:** Argentina Liga Profesional · 2.11 goles/partido, Más 2.5 35 %, ambos marcan 43 % (1268 partidos ago-2022/nov-2026)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Menos), 1.er tiempo (Menos) y empate al descanso, Empate / doble oportunidad / HT-FT X, Tarjetas y faltas (Más). Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Menos) | ✅ favorece | el modelo espera un partido de pocos goles; parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Tarjetas y faltas (Más) | ✅ favorece | árbitro sin dato; los dos se juegan algo importante; parejo: más duelos y más faltas |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 27 % |
| Empate | 22 % |
| Partido abierto (ambos marcan y 3+ goles) | 17 % |
| Expulsión antes del 70′ | 15 % |
| Favorito gana en partido trabado | 11 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.04 | 14.1 | 4.4 | 4.8 | 12.1 | 3.4 |
| visitante | 1.16 | 13.2 | 4.7 | 4.8 | 12.1 | 3.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.2 (2.3) · 0–4 | 1.0 (1.1) · 0–2 | 1.2 (1.2) · 0–3 | 1.0 (1.0) · 0–2 | 1.2 (1.3) · 0–3 |
| Córners | 9.6 (9.7) · 6–14 | 4.8 · 2–8 | 4.8 · 2–8 | 4.3 (4.7) · 2–7 | 5.3 (5.1) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 6.8 (6.5) · 3–11 | 3.3 (3.2) · 1–6 | 3.5 (3.4) · 1–6 | 2.2 (2.4) · 0–4 | 4.6 · 2–8 |
| Remates | 27.1 (27.1) · 20–35 | 13.9 (14.1) · 8–20 | 13.2 (13.2) · 8–19 | 12.1 · 7–17 | 14.9 · 10–20 |
| Tiros al arco | 9.1 (9.1) · 5–13 | 4.4 (4.4) · 2–8 | 4.7 (4.7) · 2–8 | 4.1 · 2–7 | 5.0 · 2–8 |
| Faltas | 24.2 · 18–31 | 12.2 · 8–17 | 12.1 · 8–17 | 10.8 · 7–15 | 13.4 · 9–18 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.0 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.0 · 29–52 | 20.0 · 13–28 | 19.9 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.5 · 1–6 | 3.4 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Más 1.25 | 1.31 | 75 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito gana en partido trabado (32 %) | Alta probabilidad · asiática: devuelve 12 % |
| Ambos marcan | Ambos marcan: No | 1.80 | 53 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Justa |
| Resultado y hándicap | Hándicap CA Rosario Central +0.75 | 1.40 | 71 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 69 % | Favorito gana en partido trabado (73 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Más 4.5 | 1.30 | 76 % | 72 % | Expulsión antes del 70′ (96 %) | Favorito golpea temprano y gana (67 %) | Alta probabilidad · ★ enfoque a favor |
| Remates | Remates CA Rosario Central Menos 16.5 | 1.27 | 75 % | 69 % | Favorito gana en partido trabado (81 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco CA Rosario Central Menos 5.5 | 1.34 | 71 % | 56 % | Favorito gana en partido trabado (86 %) | Sorpresa: gana el no favorito (56 %) | Alta probabilidad |
| Quién saca más | Más corners: Boca Juniors | 2.22 | 42 % | 39 % | Sorpresa: gana el no favorito (49 %) | Favorito golpea temprano y gana (32 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.29 | 80 % | 80 % | 80 % | -0 pts | +3 % | 70 % | +0.8 | 1.29 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +10 % | 69 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 12.0 | 1.30 | 78 % | 78 % | 79 % | -0 pts | +2 % | 69 % | +0.7 | 1.31 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Tarjetas Más 4.5 | 1.30 | 76 % | 74 % | 75 % | +2 pts | -1 % | 72 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners 2.º tiempo Más 3.5 | 1.29 | 75 % | 75 % | 76 % | -0 pts | -3 % | 73 % | +0.8 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Remates CA Rosario Central Menos 16.5 | 1.27 | 75 % | 76 % | 75 % | +1 pts | -4 % | 69 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | -0 pts | +7 % | 62 % | +0.6 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Ambos 2+ tarjetas: Sí | 1.34 | 75 % | 72 % | 74 % | +1 pts | +0 % | 72 % | — | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Menos 30.5 | 1.28 | 75 % | 76 % | 74 % | +1 pts | -4 % | 63 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Más 1.25 | 1.31 | 75 % | 75 % | 75 % | -0 pts | -2 % | 74 % | +0.7 | 1.38 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 12 % |
| Remates Boca Juniors Menos 15.5 | 1.28 | 75 % | 76 % | 73 % | +1 pts | -5 % | 66 % | +0.5 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Menos 1.5 | 1.30 | 74 % | 75 % | 74 % | -0 pts | -4 % | 74 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · ★ enfoque a favor |
| Córners Más 7.5 | 1.29 | 74 % | 75 % | 74 % | -0 pts | -5 % | 71 % | +0.7 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 11.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -4 % | 71 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Más 23.5 | 1.30 | 73 % | 74 % | 73 % | -0 pts | -5 % | 66 % | +0.6 | 1.41 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Menos 6.5 | 1.28 | 73 % | 76 % | 74 % | -1 pts | -7 % | 71 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Boca Juniors Más 10.5 | 1.28 | 73 % | 76 % | 74 % | -1 pts | -7 % | 68 % | +0.6 | 1.42 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Goles CA Rosario Central Menos 1.5 | 1.36 | 72 % | 71 % | 71 % | +1 pts | -2 % | 72 % | +0.5 | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Goles 2.º tiempo Más 0.5 | 1.33 | 71 % | 73 % | 72 % | -1 pts | -5 % | 71 % | +0.7 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.39 | 71 % | 69 % | 71 % | +0 pts | -1 % | 69 % | +0.6 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco CA Rosario Central Menos 5.5 | 1.34 | 71 % | 72 % | 72 % | -1 pts | -5 % | 56 % | +0.5 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates CA Rosario Central Más 11.5 | 1.32 | 71 % | 73 % | 70 % | +1 pts | -6 % | 64 % | +0.5 | 1.45 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Hándicap CA Rosario Central +0.75 | 1.40 | 71 % | 70 % | 70 % | +0 pts | -1 % | 70 % | — | 1.46 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Goles Boca Juniors Más 0.5 | 1.36 | 70 % | 71 % | 70 % | -0 pts | -5 % | 70 % | +0.6 | 1.47 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 11.0 | 1.52 | 69 % | 68 % | 69 % | -0 pts | +5 % | 59 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.75 | 42 % | 40 % | 42 % | +0 pts | +17 % | 34 % | -0.1 | 2.47 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.83 | 63 % | 60 % | 63 % | +0 pts | +15 % | 52 % | +0.3 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 3.0 | 4.75 | 23 % | 23 % | 23 % | +0 pts | +11 % | 19 % | -0.6 | 4.67 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.39 | 79 % | 76 % | 79 % | +0 pts | +10 % | 69 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.42 | 75 % | 76 % | 75 % | -0 pts | +7 % | 62 % | +0.6 | 1.37 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 10.0 | 1.87 | 57 % | 56 % | 57 % | -0 pts | +6 % | 46 % | +0.1 | 1.82 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.91 | 55 % | 58 % | 55 % | -0 pts | +6 % | 44 % | +0.1 | 1.87 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Menos 9.0 | 2.42 | 44 % | 43 % | 44 % | +0 pts | +6 % | 35 % | -0.2 | 2.40 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.52 | 69 % | 68 % | 69 % | -0 pts | +5 % | 59 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | -0 pts | +4 % | 58 % | +0.5 | 1.50 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.18 | 88 % | 86 % | 88 % | +0 pts | +4 % | 81 % | +1.2 | 1.17 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 7 % |
| Córners Más 9.0 | 1.87 | 56 % | 56 % | 56 % | -0 pts | +4 % | 46 % | +0.2 | 1.86 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.16 | 89 % | 88 % | 90 % | -0 pts | +4 % | 78 % | +1.1 | 1.15 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Más 7.0 | 1.29 | 80 % | 80 % | 80 % | -0 pts | +3 % | 70 % | +0.8 | 1.29 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.4 % de la banca; Córners 1.er tiempo Menos 5.0 4.5 % de la banca; Córners 1.er tiempo Menos 3.0 0.8 % de la banca; Córners 1.er tiempo Menos 6.0 6.3 % de la banca; Córners 1.er tiempo Más 3.0 3.9 % de la banca; Córners Menos 10.0 1.8 % de la banca; Córners 1.er tiempo Más 4.0 1.6 % de la banca; Córners Menos 9.0 1.0 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5 | empate 2,90–3,20 (señal de pocos goles) | Goles Menos 2.5 | 18423 partidos: acierto 59.9 % contra 59.5 % del precio; ROI -3.9 % ± 1.1 (con la mejor cuota -0.3 %) |
| Ingeniero Analista #26 | parejo (ambos ≥2,00) y Más 1.5 >1,40 | Goles Menos 2.5 | 58298 partidos: acierto 53.4 % contra 53.3 % del precio; ROI -5.2 % ± 0.7 (con la mejor cuota -1.3 %) |
| Ingeniero Analista #420 | empate ≤3,40, ambos ≥2,00, nadie con 2 victorias seguidas | Empate | 48947 partidos: acierto 29.9 % contra 29.2 % del precio; ROI -5.0 % ± 1.3 (con la mejor cuota -0.1 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 2+ tarjetas: Sí + Tarjetas Más 5.5 | 59 % | 61 % | 55 % | 1.69 | 1.74 | 1.26 | 8 % | Expulsión antes del 70′ | 55 % |
| Ambos 2+ tarjetas: Sí + Hándicap CA Rosario Central +3 + Tarjetas Más 5.5 | 57 % | 59 % | 53 % | 1.75 | 1.80 | 1.27 | 9 % | Expulsión antes del 70′ | 54 % |
| Goles Menos 4.5 + Tiros al arco Menos 13.5 + Remates CA Rosario Central Menos 15.5 | 62 % | 61 % | 57 % | 1.62 | 1.67 | 1.07 | 7 % | Favorito gana en partido trabado | 46 % |
| Goles CA Rosario Central Menos 2.5 + Córners Más 5.5 + Boca Juniors o empate | 62 % | 61 % | 57 % | 1.62 | 1.67 | 1.07 | 6 % | Empate | 0 % |
| Goles CA Rosario Central Menos 2.5 + Tiros al arco Menos 13.5 + Remates CA Rosario Central Menos 15.5 | 61 % | 60 % | 56 % | 1.65 | 1.70 | 1.07 | 7 % | Favorito gana en partido trabado | 51 % |
| Córners Más 5.5 + Boca Juniors o empate | 62 % | 62 % | 58 % | 1.60 | 1.65 | 1.0 | 4 % | Partido abierto (ambos marcan y 3+ goles) | 0 % |
| Goles 2.º tiempo Menos 2.5 + Córners 1.er tiempo Menos 5.5 | 62 % | 65 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Empate | 45 % |
| Goles Menos 4.5 + Córners 1.er tiempo Menos 5.5 + Tiros al arco CA Rosario Central Más 1.5 | 62 % | 62 % | 57 % | 1.63 | 1.67 | 1.0 | 7 % | Empate | 55 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.