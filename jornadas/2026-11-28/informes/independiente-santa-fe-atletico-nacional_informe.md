# Independiente Santa Fe - Atletico Nacional
Colombia Categoría Primera A · 2026-11-28 19:30

**Tipo de partido:** Parejo · medio · caliente · **Favorito:** Atletico Nacional · primer gol: local 45 %, visitante 48 %, nadie 7 % · gol del favorito antes del 35′: 30 %

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Menos), 1.er tiempo (Menos) y empate al descanso, Empate / doble oportunidad / HT-FT X, Tarjetas y faltas (Más). Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Menos) | ✅ favorece | parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Tarjetas y faltas (Más) | ✅ favorece | derbi / rivalidad; árbitro sin dato; los dos se juegan algo importante; parejo: más duelos y más faltas |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 30 % |
| Partido abierto (ambos marcan y 3+ goles) | 24 % |
| Empate | 18 % |
| Expulsión antes del 70′ | 12 % |
| Favorito gana en partido trabado | 9 % |
| Favorito golpea temprano y gana | 8 % |

## Lo que cambió el contexto
- Derbi: faltas ×1,15 y tarjetas ×1,20 (derbis de Premier: +3,6 faltas por partido).
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.29 | 12.5 | 4.3 | 4.8 | 13.0 | 2.3 |
| visitante | 1.36 | 12.5 | 4.3 | 4.8 | 13.0 | 2.3 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.6 (2.7) · 1–5 | 1.3 (1.3) · 0–3 | 1.4 (1.4) · 0–3 | 1.2 (1.2) · 0–3 | 1.5 (1.6) · 0–3 |
| Córners | 9.6 (9.6) · 6–14 | 4.8 · 2–8 | 4.8 · 2–8 | 4.3 (4.6) · 2–7 | 5.4 (5.2) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 4.6 · 2–8 | 2.3 · 1–4 | 2.3 · 1–4 | 1.5 · 0–3 | 3.0 · 1–6 |
| Remates | 25.0 · 18–32 | 12.5 · 7–18 | 12.5 · 7–18 | 11.1 · 7–16 | 13.9 · 9–19 |
| Tiros al arco | 8.6 · 5–13 | 4.3 · 2–7 | 4.3 · 2–7 | 3.8 · 1–6 | 4.8 · 2–8 |
| Faltas | 25.8 · 19–33 | 12.9 · 8–18 | 12.9 · 8–18 | 11.5 · 7–16 | 14.2 · 9–19 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.1 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.2 · 4–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 12–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.9 · 1–6 | 3.0 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Atletico Nacional Más 0.5 | 1.28 | 75 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (49 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.10 | 45 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Cara |
| Resultado y hándicap | No hay empate | 1.31 | 73 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners Más 7.0 | 1.30 | 80 % | 72 % | Partido abierto (ambos marcan y 3+ goles) (74 %) | Favorito golpea temprano y gana (69 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Quién saca más | Más corners: Atletico Nacional | 2.32 | 41 % | 39 % | Sorpresa: gana el no favorito (45 %) | Favorito golpea temprano y gana (33 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | +0 pts | +4 % | 72 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 2.º tiempo Más 3.5 | 1.31 | 76 % | 74 % | 75 % | +1 pts | -1 % | 75 % | +0.8 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Atletico Nacional Más 0.5 | 1.28 | 75 % | 76 % | 76 % | -1 pts | -4 % | 75 % | +0.8 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 11.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 72 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Más 1.5 | 1.28 | 74 % | 76 % | 76 % | -2 pts | -6 % | 74 % | +0.7 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 7.5 | 1.30 | 74 % | 74 % | 73 % | +0 pts | -4 % | 74 % | +0.7 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.42 | 73 % | 74 % | 74 % | -1 pts | +4 % | 60 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Goles Menos 3.5 | 1.36 | 73 % | 71 % | 70 % | +3 pts | -0 % | 73 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · ★ enfoque a favor |
| Goles Independiente Santa Fe Más 0.5 | 1.30 | 73 % | 74 % | 75 % | -2 pts | -5 % | 73 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| No hay empate | 1.31 | 73 % | 72 % | 72 % | +1 pts | -5 % | 73 % | — | 1.42 | Empate | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Menos 5.5 | 1.38 | 72 % | 70 % | 71 % | +1 pts | -0 % | 71 % | +0.6 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 11.0 | 1.47 | 70 % | 70 % | 70 % | -0 pts | +3 % | 60 % | +0.4 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 10 % |
| Goles Menos 3.25 | 1.44 | 70 % | 67 % | 67 % | +3 pts | +1 % | 70 % | +0.4 | 1.48 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 11 % · ★ enfoque a favor |
| Goles 1.er tiempo Menos 1.5 | 1.42 | 69 % | 67 % | 66 % | +3 pts | -2 % | 69 % | +0.3 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · ★ enfoque a favor |
| Córners Más 8.0 | 1.55 | 68 % | 68 % | 68 % | +0 pts | +6 % | 61 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Goles 1.er tiempo Más 0.5 | 1.40 | 68 % | 69 % | 69 % | -2 pts | -5 % | 68 % | +0.6 | 1.52 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Hándicap Atletico Nacional +1 | 1.47 | 66 % | 66 % | 66 % | +1 pts | -2 % | 66 % | — | 1.55 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Atletico Nacional o empate | 1.47 | 66 % | 66 % | 66 % | +1 pts | -3 % | 66 % | — | 1.56 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Hándicap Atletico Nacional +0.5 | 1.47 | 66 % | 65 % | 66 % | +1 pts | -3 % | 66 % | — | 1.56 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Goles Menos 3.0 | 1.53 | 66 % | 63 % | 63 % | +3 pts | +1 % | 66 % | +0.2 | 1.57 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 22 % · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.70 | 44 % | 41 % | 43 % | +1 pts | +19 % | 36 % | -0.1 | 2.38 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.80 | 64 % | 61 % | 63 % | +1 pts | +16 % | 54 % | +0.3 | 1.61 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Córners Más 10.0 | 2.55 | 42 % | 41 % | 41 % | +0 pts | +7 % | 37 % | -0.1 | 2.51 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.93 | 55 % | 55 % | 55 % | +0 pts | +6 % | 49 % | +0.2 | 1.88 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.55 | 68 % | 68 % | 68 % | +0 pts | +6 % | 61 % | +0.5 | 1.51 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.95 | 54 % | 57 % | 55 % | -1 pts | +5 % | 43 % | +0.1 | 1.93 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Menos 10.0 | 1.82 | 57 % | 58 % | 58 % | -0 pts | +5 % | 48 % | +0.1 | 1.80 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.42 | 73 % | 74 % | 74 % | -1 pts | +4 % | 60 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 7.0 | 1.30 | 80 % | 79 % | 80 % | +0 pts | +4 % | 72 % | +0.8 | 1.29 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.8 % de la banca; Córners 1.er tiempo Menos 5.0 4.9 % de la banca; Córners Más 10.0 1.1 % de la banca; Córners Más 9.0 1.7 % de la banca; Córners Más 8.0 2.6 % de la banca; Córners 1.er tiempo Más 4.0 1.3 % de la banca; Córners Menos 10.0 1.4 % de la banca; Córners 1.er tiempo Más 3.0 2.4 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #420 | empate ≤3,40, ambos ≥2,00, nadie con 2 victorias seguidas | Empate | 48947 partidos: acierto 29.9 % contra 29.2 % del precio; ROI -5.0 % ± 1.3 (con la mejor cuota -0.1 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Hándicap Atletico Nacional +2 + Goles Atletico Nacional Menos 3.5 + Atletico Nacional o empate | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.12 | 7 % | Empate | 0 % |
| Hándicap Atletico Nacional +2 + Goles 1.er tiempo Menos 2.5 + Atletico Nacional o empate | 59 % | 59 % | 55 % | 1.69 | 1.74 | 1.15 | 7 % | Empate | 0 % |
| Goles 2.º tiempo Menos 2.5 + Córners Más 7.5 | 59 % | 59 % | 55 % | 1.69 | 1.74 | 0.99 | 6 % | Empate | 45 % |
| Córners 2.º tiempo Más 4.5 + Goles Atletico Nacional Menos 3.5 | 57 % | 59 % | 52 % | 1.75 | 1.80 | 1.0 | 7 % | Empate | 55 % |
| Goles 1.er tiempo Menos 2.5 + Descanso o final: Empate | 53 % | 52 % | 49 % | 1.87 | 1.93 | 1.07 | 8 % | Empate | 40 % |
| Córners 2.º tiempo Más 4.5 + Goles Menos 5.5 | 57 % | 58 % | 52 % | 1.76 | 1.82 | 1.0 | 7 % | Empate | 54 % |
| Goles Independiente Santa Fe Menos 2.5 + Descanso o final: Empate | 52 % | 51 % | 47 % | 1.93 | 1.99 | 1.06 | 9 % | Empate | 32 % |
| Córners 1.er tiempo Menos 4.5 + Goles Menos 5.5 | 53 % | 55 % | 48 % | 1.88 | 1.94 | 1.0 | 7 % | Favorito gana en partido trabado | 48 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.