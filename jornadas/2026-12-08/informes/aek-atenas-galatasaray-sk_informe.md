# AEK Atenas - Galatasaray SK
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Parejo · abierto · caliente · **Favorito:** Galatasaray SK · primer gol: local 47 %, visitante 48 %, nadie 4 % · gol del favorito antes del 35′: 32 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), 1.er tiempo (Menos) y empate al descanso, Ambos marcan, Empate / doble oportunidad / HT-FT X, Tarjetas y faltas (Más). Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles; parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Tarjetas y faltas (Más) | ✅ favorece | árbitro sin dato; los dos se juegan algo importante; parejo: más duelos y más faltas |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 32 % |
| Partido abierto (ambos marcan y 3+ goles) | 27 % |
| Empate | 14 % |
| Expulsión antes del 70′ | 12 % |
| Favorito gana en partido trabado | 8 % |
| Favorito golpea temprano y gana | 7 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.51 | 14.2 | 4.6 | 4.8 | 13.2 | 2.9 |
| visitante | 1.54 | 13.5 | 4.6 | 4.4 | 13.3 | 2.8 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.0 (3.1) · 1–5 | 1.5 (1.6) · 0–3 | 1.5 (1.6) · 0–3 | 1.3 (1.4) · 0–3 | 1.7 (1.8) · 0–3 |
| Córners | 9.2 (9.2) · 5–13 | 4.9 (4.8) · 2–8 | 4.3 (4.4) · 2–8 | 4.1 (4.4) · 2–7 | 5.1 (4.8) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 5.6 (5.4) · 2–9 | 2.8 (2.7) · 1–5 | 2.7 (2.6) · 1–5 | 1.8 (1.9) · 0–4 | 3.7 · 1–7 |
| Remates | 27.6 (27.6) · 20–35 | 14.2 (14.2) · 9–20 | 13.4 (13.5) · 8–19 | 12.3 · 8–17 | 15.3 · 10–21 |
| Tiros al arco | 9.1 (9.2) · 5–13 | 4.5 (4.6) · 2–8 | 4.6 (4.6) · 2–8 | 4.1 (4.2) · 2–7 | 5.1 · 2–8 |
| Faltas | 26.5 (25.8) · 20–33 | 13.2 (12.9) · 9–18 | 13.2 (12.9) · 9–18 | 11.8 · 8–16 | 14.6 · 10–20 |
| Fueras de lugar | 4.4 (4.3) · 2–8 | 2.9 (2.8) · 1–6 | 1.6 (1.5) · 0–3 | 2.0 (2.2) · 0–4 | 2.5 · 0–5 |
| Saques de meta | 13.9 (13.9) · 8–20 | 6.8 (6.8) · 3–11 | 7.1 (7.2) · 3–12 | 6.2 (6.4) · 3–10 | 7.7 · 4–12 |
| Saques de banda | 31.8 (31.5) · 22–42 | 16.3 (16.2) · 10–23 | 15.5 (15.5) · 9–22 | 14.2 (16.6) · 9–20 | 17.6 · 11–24 |
| Atajadas del portero | — | 3.0 · 1–6 | 3.1 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.32 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Alta probabilidad |
| Resultado y hándicap | No hay empate | 1.29 | 74 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 73 % | Favorito gana en partido trabado (76 %) | Partido abierto (ambos marcan y 3+ goles) (73 %) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas | Tarjetas AEK Atenas Más 1.5 | 1.28 | 78 % | 76 % | Expulsión antes del 70′ (91 %) | Favorito golpea temprano y gana (71 %) | Alta probabilidad · ★ enfoque a favor |
| Faltas | Faltas Más 25.5 | 1.85 | 55 % | 53 % | Expulsión antes del 70′ (61 %) | Favorito gana en partido trabado (53 %) | Justa |
| Remates | Remates AEK Atenas Menos 16.5 | 1.29 | 74 % | 70 % | Favorito gana en partido trabado (82 %) | Partido abierto (ambos marcan y 3+ goles) (70 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco AEK Atenas Menos 5.5 | 1.40 | 69 % | 55 % | Favorito gana en partido trabado (90 %) | Sorpresa: gana el no favorito (55 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Galatasaray SK Más 0.5 | 1.26 | 77 % | 76 % | Sorpresa: gana el no favorito (79 %) | Favorito gana en partido trabado (75 %) | Alta probabilidad |
| Saques de meta | Saques de meta Galatasaray SK Menos 8.5 | 1.35 | 70 % | 67 % | Sorpresa: gana el no favorito (75 %) | Favorito golpea temprano y gana (62 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 16.5 | 1.82 | 61 % | 60 % | Favorito gana en partido trabado (63 %) | Sorpresa: gana el no favorito (60 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Abdülkerim Bardakcı anota o asiste | 7.80 | 12 % | 7 % | Partido abierto (ambos marcan y 3+ goles) (20 %) | Empate (7 %) | Justa |
| Parejas de jugadores | Milan Vitalis o Stavros Pilios (da una asistencia) | 3.85 | 24 % | 15 % | Sorpresa: gana el no favorito (37 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Quién saca más | Más tarjetas: empate | 4.25 | 23 % | 24 % | Favorito gana en partido trabado (26 %) | Expulsión antes del 70′ (10 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 79 % | 82 % | +0 pts | +8 % | 73 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas AEK Atenas Más 1.5 | 1.28 | 78 % | 76 % | 76 % | +1 pts | -1 % | 76 % | +0.8 | 1.33 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Fueras de lugar Galatasaray SK Más 0.5 | 1.26 | 77 % | 77 % | 76 % | +1 pts | -3 % | 76 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad |
| Tarjetas Más 3.5 | 1.30 | 76 % | 74 % | 75 % | +2 pts | -1 % | 73 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners Más 7.0 | 1.38 | 76 % | 75 % | 76 % | -0 pts | +5 % | 68 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas Galatasaray SK Más 1.5 | 1.31 | 76 % | 74 % | 74 % | +2 pts | -0 % | 73 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Remates Más 23.5 | 1.25 | 76 % | 78 % | 77 % | -1 pts | -5 % | 67 % | +0.7 | 1.36 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Goles 2.º tiempo Menos 2.5 | 1.32 | 76 % | 73 % | 74 % | +2 pts | -0 % | 76 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar AEK Atenas Más 1.5 | 1.28 | 75 % | 76 % | 74 % | +1 pts | -4 % | 73 % | +0.7 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.32 | 75 % | 73 % | 74 % | +0 pts | -1 % | 74 % | +0.7 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Saques de meta Menos 16.5 | 1.25 | 75 % | 77 % | 76 % | -1 pts | -7 % | 74 % | +0.5 | 1.38 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.0 | 1.38 | 74 % | 74 % | 74 % | +0 pts | +2 % | 64 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 10 % |
| No hay empate | 1.29 | 74 % | 73 % | 73 % | +1 pts | -4 % | 74 % | — | 1.39 | Empate | Alta probabilidad · ★ enfoque a favor |
| Saques de meta AEK Atenas Menos 8.5 | 1.26 | 74 % | 77 % | 75 % | -2 pts | -7 % | 70 % | +0.5 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Remates AEK Atenas Menos 16.5 | 1.29 | 74 % | 75 % | 73 % | +1 pts | -5 % | 70 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates AEK Atenas Más 11.5 | 1.29 | 73 % | 75 % | 72 % | +1 pts | -6 % | 69 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Galatasaray SK Menos 5.5 | 1.32 | 73 % | 73 % | 72 % | +1 pts | -4 % | 69 % | +0.5 | 1.41 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.35 | 73 % | 71 % | 73 % | -0 pts | -2 % | 73 % | +0.7 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.32 | 73 % | 73 % | 74 % | -2 pts | -4 % | 73 % | +0.7 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Tarjetas Galatasaray SK Menos 3.5 | 1.32 | 72 % | 73 % | 73 % | -1 pts | -5 % | 74 % | +0.5 | 1.43 | Expulsión antes del 70′ | Alta probabilidad |
| Fueras de lugar Menos 5.5 | 1.28 | 72 % | 76 % | 74 % | -2 pts | -8 % | 70 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Galatasaray SK Menos 15.5 | 1.33 | 72 % | 73 % | 71 % | +1 pts | -4 % | 64 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Menos 30.5 | 1.33 | 71 % | 73 % | 71 % | +0 pts | -5 % | 61 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Más 3.0 | 1.50 | 71 % | 73 % | 72 % | -1 pts | +7 % | 58 % | +0.5 | 1.44 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Dereck Kutesa faltas cometidas 1+ | 1.26 | 71 % | 71 % | 70 % | +1 pts | -10 % | 70 % | — | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.47 | 47 % | 45 % | 47 % | +0 pts | +17 % | 38 % | -0.1 | 2.21 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 3.0 | 4.30 | 27 % | 25 % | 26 % | +1 pts | +15 % | 21 % | -0.5 | 4.03 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 1.70 | 67 % | 64 % | 67 % | +0 pts | +14 % | 57 % | +0.4 | 1.53 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 15 % |
| Saques de banda 1.er tiempo Menos 16.5 | 1.82 | 61 % | 52 % | 62 % | -1 pts | +11 % | 60 % | +0.5 | 1.70 | Sorpresa: gana el no favorito | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 79 % | 82 % | +0 pts | +8 % | 73 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.50 | 71 % | 73 % | 72 % | -1 pts | +7 % | 58 % | +0.5 | 1.44 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Más 9.0 | 2.15 | 50 % | 49 % | 50 % | -0 pts | +7 % | 44 % | +0.1 | 2.10 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.67 | 63 % | 63 % | 64 % | -0 pts | +6 % | 56 % | +0.4 | 1.63 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 2.07 | 51 % | 53 % | 51 % | -0 pts | +5 % | 41 % | +0.1 | 2.06 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Más 7.0 | 1.38 | 76 % | 75 % | 76 % | -0 pts | +5 % | 68 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 9.0 | 2.10 | 50 % | 50 % | 50 % | +0 pts | +4 % | 40 % | -0.1 | 2.10 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.19 | 88 % | 87 % | 88 % | -0 pts | +4 % | 74 % | +1.0 | 1.17 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners Menos 10.0 | 1.65 | 63 % | 63 % | 63 % | -0 pts | +4 % | 53 % | +0.2 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.14 | 90 % | 88 % | 90 % | +0 pts | +3 % | 84 % | +1.4 | 1.14 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.8 % de la banca; Córners 1.er tiempo Menos 3.0 1.2 % de la banca; Córners 1.er tiempo Menos 5.0 5.1 % de la banca; Saques de banda 1.er tiempo Menos 16.5 3.4 % de la banca; Córners 1.er tiempo Menos 6.0 6.5 % de la banca; Córners 1.er tiempo Más 3.0 3.5 % de la banca; Córners Más 9.0 1.4 % de la banca; Córners Más 8.0 2.2 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 2+ tarjetas: Sí + Tarjetas Galatasaray SK Más 1.5 | 62 % | 64 % | 57 % | 1.62 | 1.67 | 1.31 | 8 % | Expulsión antes del 70′ | 58 % |
| Ambos 2+ tarjetas: Sí + Tarjetas AEK Atenas Más 1.5 | 61 % | 64 % | 57 % | 1.63 | 1.68 | 1.28 | 8 % | Expulsión antes del 70′ | 58 % |
| Goles Menos 3.5 + Tiros al arco Menos 12.5 + Córners Más 4.5 | 60 % | 56 % | 55 % | 1.66 | 1.71 | 1.14 | 7 % | Empate | 24 % |
| Goles Menos 3.5 + Tiros al arco Menos 12.5 | 61 % | 60 % | 56 % | 1.65 | 1.70 | 1.09 | 6 % | Empate | 26 % |
| Goles 1.er tiempo Menos 3.5 + Tiros al arco 1.er tiempo Menos 4.5 | 61 % | 61 % | 56 % | 1.64 | 1.69 | 1.05 | 6 % | Favorito gana en partido trabado | 49 % |
| Goles 2.º tiempo Menos 2.5 + Córners 2.º tiempo Más 2.5 + Hándicap AEK Atenas +3 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.01 | 7 % | Empate | 46 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Goles Galatasaray SK Menos 3.5 + Hándicap AEK Atenas +3 | 60 % | 63 % | 56 % | 1.66 | 1.71 | 1.04 | 7 % | Empate | 54 % |
| Goles AEK Atenas Menos 3.5 + Tarjetas Galatasaray SK Más 1.5 + Córners 2.º tiempo Más 2.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 55 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.