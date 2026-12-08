# AEK Atenas - Galatasaray SK
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Parejo · abierto · caliente · **Favorito:** Galatasaray SK · primer gol: local 47 %, visitante 49 %, nadie 4 % · gol del favorito antes del 35′: 33 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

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
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 31 % |
| Partido abierto (ambos marcan y 3+ goles) | 29 % |
| Empate | 14 % |
| Expulsión antes del 70′ | 12 % |
| Favorito golpea temprano y gana | 7 % |
| Favorito gana en partido trabado | 7 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.54 | 14.2 | 4.6 | 4.8 | 12.9 | 2.7 |
| visitante | 1.58 | 13.5 | 4.6 | 4.4 | 12.9 | 2.6 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.1 (3.1) · 1–6 | 1.6 (1.6) · 0–3 | 1.6 (1.6) · 0–3 | 1.4 (1.4) · 0–3 | 1.7 (1.8) · 0–4 |
| Córners | 9.3 (9.2) · 5–14 | 4.9 (4.8) · 2–8 | 4.4 (4.4) · 2–8 | 4.1 (4.4) · 2–7 | 5.1 (4.8) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 5.5 (5.4) · 2–9 | 2.8 (2.7) · 1–5 | 2.7 (2.6) · 1–5 | 1.8 (1.9) · 0–4 | 3.6 · 1–7 |
| Remates | 27.8 (27.6) · 20–36 | 14.2 (14.2) · 9–20 | 13.5 (13.5) · 8–20 | 12.4 · 8–17 | 15.3 · 10–21 |
| Tiros al arco | 9.3 (9.2) · 5–13 | 4.6 (4.6) · 2–8 | 4.7 (4.6) · 2–8 | 4.2 (4.2) · 2–7 | 5.1 · 2–8 |
| Faltas | 26.0 (25.8) · 20–33 | 13.0 (12.9) · 8–18 | 13.0 (12.9) · 9–18 | 11.7 · 7–16 | 14.3 · 10–19 |
| Fueras de lugar | 4.3 (4.3) · 2–7 | 2.8 (2.8) · 1–5 | 1.5 (1.5) · 0–3 | 1.9 (2.2) · 0–4 | 2.4 · 0–5 |
| Saques de meta | 13.8 (13.9) · 8–20 | 6.7 (6.8) · 3–11 | 7.1 (7.2) · 3–12 | 6.1 (6.4) · 3–10 | 7.7 · 4–12 |
| Saques de banda | 31.7 (31.5) · 22–42 | 16.2 (16.2) · 10–23 | 15.5 (15.5) · 9–22 | 14.1 (16.6) · 9–20 | 17.6 · 11–24 |
| Atajadas del portero | — | 3.1 · 1–6 | 3.1 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.32 | 74 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (24 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.47 | 65 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.29 | 73 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 72 % | Favorito gana en partido trabado (75 %) | Partido abierto (ambos marcan y 3+ goles) (72 %) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas | Tarjetas AEK Atenas Más 1.5 | 1.28 | 76 % | 74 % | Expulsión antes del 70′ (90 %) | Favorito golpea temprano y gana (68 %) | Alta probabilidad |
| Faltas | Faltas AEK Atenas Más 12.5 | 1.80 | 53 % | 51 % | Expulsión antes del 70′ (58 %) | Favorito golpea temprano y gana (48 %) | Justa |
| Remates | Remates Más 23.5 | 1.25 | 77 % | 66 % | Partido abierto (ambos marcan y 3+ goles) (86 %) | Empate (66 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco AEK Atenas Menos 5.5 | 1.40 | 68 % | 52 % | Favorito gana en partido trabado (90 %) | Sorpresa: gana el no favorito (52 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Galatasaray SK Más 0.5 | 1.26 | 76 % | 75 % | Sorpresa: gana el no favorito (77 %) | Favorito gana en partido trabado (74 %) | Alta probabilidad |
| Saques de meta | Saques de meta Menos 16.5 | 1.25 | 76 % | 71 % | Empate (79 %) | Expulsión antes del 70′ (71 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 16.5 | 1.82 | 62 % | 61 % | Favorito golpea temprano y gana (64 %) | Partido abierto (ambos marcan y 3+ goles) (61 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Stavros Pilios anota o asiste | 4.55 | 21 % | 11 % | Sorpresa: gana el no favorito (31 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Parejas de jugadores | Razvan Marin o Stavros Pilios (da una asistencia) | 3.15 | 30 % | 16 % | Sorpresa: gana el no favorito (44 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Quién saca más | Más tarjetas: empate | 4.25 | 22 % | 10 % | Partido abierto (ambos marcan y 3+ goles) (25 %) | Expulsión antes del 70′ (10 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 79 % | 82 % | +0 pts | +8 % | 72 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Remates Más 23.5 | 1.25 | 77 % | 78 % | 77 % | +0 pts | -4 % | 66 % | +0.7 | 1.35 | Empate | Alta probabilidad |
| Tarjetas AEK Atenas Más 1.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -2 % | 74 % | +0.8 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 7.0 | 1.38 | 76 % | 75 % | 76 % | +0 pts | +5 % | 65 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Fueras de lugar Galatasaray SK Más 0.5 | 1.26 | 76 % | 77 % | 76 % | +0 pts | -4 % | 75 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad |
| Saques de meta Menos 16.5 | 1.25 | 76 % | 77 % | 76 % | +0 pts | -5 % | 71 % | +0.6 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta AEK Atenas Menos 8.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 71 % | +0.6 | 1.37 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tarjetas Más 3.5 | 1.30 | 75 % | 74 % | 75 % | +0 pts | -3 % | 71 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 5.5 | 1.32 | 74 % | 73 % | 74 % | +0 pts | -2 % | 73 % | +0.7 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Galatasaray SK Más 1.5 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -2 % | 70 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.32 | 74 % | 73 % | 74 % | +0 pts | -2 % | 74 % | +0.8 | 1.38 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Fueras de lugar AEK Atenas Más 1.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 72 % | +0.7 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Menos 11.0 | 1.38 | 74 % | 74 % | 74 % | +0 pts | +2 % | 64 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 9 % |
| Goles 2.º tiempo Menos 2.5 | 1.32 | 74 % | 73 % | 74 % | +0 pts | -3 % | 74 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar Menos 5.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -6 % | 72 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| No hay empate | 1.29 | 73 % | 73 % | 73 % | +0 pts | -5 % | 74 % | — | 1.40 | Empate | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Remates AEK Atenas Menos 16.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 69 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Más 3.5 | 1.35 | 73 % | 71 % | 73 % | +0 pts | -2 % | 69 % | +0.7 | 1.42 | Expulsión antes del 70′ | Alta probabilidad |
| Remates AEK Atenas Más 11.5 | 1.29 | 72 % | 75 % | 72 % | +0 pts | -7 % | 65 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Galatasaray SK Menos 5.5 | 1.32 | 72 % | 73 % | 72 % | +0 pts | -5 % | 69 % | +0.5 | 1.43 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.50 | 72 % | 73 % | 72 % | +0 pts | +8 % | 58 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 19 % |
| Hándicap Galatasaray SK +0.75 | 1.38 | 71 % | 71 % | 71 % | +0 pts | -2 % | 71 % | — | 1.44 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 10 % · ★ enfoque a favor |
| Remates Galatasaray SK Menos 15.5 | 1.33 | 71 % | 73 % | 71 % | +0 pts | -6 % | 63 % | +0.4 | 1.45 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Yunus Akgün entradas 1+ | 1.25 | 71 % | 71 % | 71 % | +0 pts | -11 % | 67 % | — | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Filipe Relvas entradas 1+ | 1.25 | 71 % | 71 % | 71 % | +0 pts | -11 % | 70 % | — | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.47 | 47 % | 45 % | 47 % | +0 pts | +16 % | 38 % | -0.1 | 2.23 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.70 | 67 % | 64 % | 67 % | +0 pts | +14 % | 56 % | +0.4 | 1.54 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 16.5 | 1.82 | 62 % | 52 % | 62 % | +0 pts | +13 % | 61 % | +0.5 | 1.67 | Partido abierto (ambos marcan y 3+ goles) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 4.30 | 26 % | 25 % | 26 % | +0 pts | +13 % | 21 % | -0.6 | 4.14 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 19 % |
| Córners 1.er tiempo Más 3.0 | 1.50 | 72 % | 73 % | 72 % | +0 pts | +8 % | 58 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 6.0 | 1.32 | 82 % | 79 % | 82 % | +0 pts | +8 % | 72 % | +0.9 | 1.26 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 2.15 | 50 % | 49 % | 50 % | +0 pts | +7 % | 40 % | +0.1 | 2.10 | Favorito gana en partido trabado | Valor · asiática: devuelve 13 % |
| Córners Más 8.0 | 1.67 | 64 % | 63 % | 64 % | +0 pts | +6 % | 52 % | +0.4 | 1.62 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 2.07 | 51 % | 53 % | 51 % | +0 pts | +6 % | 41 % | +0.1 | 2.04 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Más 7.0 | 1.38 | 76 % | 75 % | 76 % | +0 pts | +5 % | 65 % | +0.7 | 1.35 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 2.0 | 1.19 | 88 % | 87 % | 88 % | +0 pts | +5 % | 74 % | +1.0 | 1.17 | Empate | Alta probabilidad · Valor · asiática: devuelve 14 % |
| Córners Menos 9.0 | 2.10 | 50 % | 50 % | 50 % | +0 pts | +4 % | 40 % | -0.1 | 2.10 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 13 % |
| Córners Menos 10.0 | 1.65 | 63 % | 63 % | 63 % | +0 pts | +4 % | 53 % | +0.2 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.7 % de la banca; Córners 1.er tiempo Menos 5.0 4.8 % de la banca; Saques de banda 1.er tiempo Menos 16.5 3.9 % de la banca; Córners 1.er tiempo Menos 3.0 0.9 % de la banca; Córners 1.er tiempo Más 3.0 4.0 % de la banca; Córners 1.er tiempo Menos 6.0 6.0 % de la banca; Córners Más 9.0 1.4 % de la banca; Córners Más 8.0 2.4 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Ambos 1+ tarjetas: Sí + Córners 2.º tiempo Más 2.5 + Tarjetas AEK Atenas Más 1.5 | 62 % | 65 % | 58 % | 1.60 | 1.65 | 1.07 | 8 % | Expulsión antes del 70′ | 60 % |
| Córners 2.º tiempo Más 2.5 + Hándicap AEK Atenas +3 + Tarjetas AEK Atenas Más 1.5 | 62 % | 64 % | 58 % | 1.60 | 1.65 | 1.01 | 7 % | Expulsión antes del 70′ | 62 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Córners Más 4.5 | 62 % | 65 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Favorito gana en partido trabado | 62 % |
| Tarjetas 1.er tiempo Menos 2.5 + Hándicap AEK Atenas +3 + Córners AEK Atenas Más 1.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 7 % | Empate | 32 % |
| Tarjetas 1.er tiempo Menos 2.5 + Córners 1.er tiempo Menos 7.5 + Goles 1.er tiempo Menos 3.5 | 62 % | 64 % | 58 % | 1.61 | 1.65 | 1.0 | 7 % | Favorito gana en partido trabado | 33 % |
| Fueras de lugar 1.er tiempo Menos 2.5 + Tiros al arco Galatasaray SK Más 1.5 | 62 % | 65 % | 57 % | 1.61 | 1.66 | 1.0 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 59 % |
| Saques de banda 1.er tiempo Menos 16.5 + Goles Más 0.5 | 59 % | 69 % | 54 % | 1.69 | 1.75 | 1.0 | 7 % | Favorito golpea temprano y gana | 45 % |
| ↳ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Saques de banda 1.er tiempo Menos 16.5 + Tarjetas Más 1.5 | 59 % | 69 % | 54 % | 1.70 | 1.75 | 1.0 | 7 % | Expulsión antes del 70′ | 58 % |
| ↳ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.