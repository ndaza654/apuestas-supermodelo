# Linzer ASK - Fenerbahce SK
Champions League Champions League · 2026-12-09 15:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** Fenerbahce SK · primer gol: local 44 %, visitante 53 %, nadie 3 % · gol del favorito antes del 35′: 36 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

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
| Partido abierto (ambos marcan y 3+ goles) | 33 % |
| Sorpresa: gana el no favorito | 30 % |
| Empate | 12 % |
| Expulsión antes del 70′ | 10 % |
| Favorito golpea temprano y gana | 8 % |
| Favorito gana en partido trabado | 7 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.56 | 14.2 | 4.6 | 5.2 | 12.3 | 2.2 |
| visitante | 1.75 | 15.2 | 5.4 | 4.9 | 11.3 | 2.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.3 (3.4) · 1–6 | 1.6 (1.6) · 0–3 | 1.8 (1.8) · 0–3 | 1.5 (1.5) · 0–3 | 1.8 (1.9) · 0–4 |
| Córners | 10.1 (10.0) · 6–14 | 5.1 (5.2) · 2–9 | 5.0 (4.9) · 2–8 | 4.5 (4.8) · 2–7 | 5.6 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.7 (4.4) · 2–8 | 2.2 (2.1) · 1–4 | 2.5 (2.3) · 1–4 | 1.6 (1.5) · 0–3 | 3.1 · 1–6 |
| Remates | 29.5 (29.1) · 22–37 | 14.2 (14.2) · 9–20 | 15.2 (15.2) · 9–22 | 13.1 · 8–18 | 16.4 · 11–22 |
| Tiros al arco | 10.0 (10.0) · 6–14 | 4.6 (4.6) · 2–8 | 5.4 (5.4) · 2–9 | 4.5 (4.4) · 2–7 | 5.5 · 3–9 |
| Faltas | 23.6 (23.0) · 17–30 | 12.4 (12.0) · 8–17 | 11.3 (11.0) · 7–16 | 10.6 · 7–15 | 13.0 · 9–18 |
| Fueras de lugar | 3.7 (3.8) · 1–7 | 1.4 (1.4) · 0–3 | 2.3 (2.4) · 0–5 | 1.6 (2.0) · 0–3 | 2.0 · 0–4 |
| Saques de meta | 15.1 (15.1) · 9–22 | 7.2 (7.3) · 3–12 | 7.8 (7.8) · 4–13 | 6.7 (7.1) · 3–11 | 8.3 · 4–13 |
| Saques de banda | 30.4 (30.2) · 21–40 | 14.9 (15.0) · 9–22 | 15.4 (15.3) · 9–22 | 13.5 (15.6) · 8–19 | 16.8 · 11–23 |
| Atajadas del portero | — | 3.7 · 1–7 | 3.0 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.31 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (60 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.40 | 68 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.26 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 2.º tiempo Más 3.5 | 1.26 | 79 % | 78 % | Partido abierto (ambos marcan y 3+ goles) (80 %) | Favorito golpea temprano y gana (75 %) | Alta probabilidad |
| Tarjetas | Tarjetas Más 2.5 | 1.25 | 82 % | 79 % | Expulsión antes del 70′ (99 %) | Favorito golpea temprano y gana (74 %) | Alta probabilidad · ★ enfoque a favor |
| Faltas | Faltas Más 22.5 | 1.80 | 58 % | 57 % | Expulsión antes del 70′ (63 %) | Partido abierto (ambos marcan y 3+ goles) (57 %) | Contexto a favor (+6 pts) · Valor |
| Remates | Remates Linzer ASK Más 11.5 | 1.31 | 73 % | 68 % | Partido abierto (ambos marcan y 3+ goles) (78 %) | Favorito gana en partido trabado (61 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 7.5 | 1.25 | 78 % | 58 % | Partido abierto (ambos marcan y 3+ goles) (91 %) | Empate (58 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Linzer ASK Más 0.5 | 1.31 | 72 % | 71 % | Favorito golpea temprano y gana (75 %) | Expulsión antes del 70′ (71 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Menos 17.5 | 1.29 | 74 % | 74 % | Empate (78 %) | Expulsión antes del 70′ (68 %) | Alta probabilidad |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 1.82 | 60 % | 60 % | Favorito gana en partido trabado (62 %) | Expulsión antes del 70′ (59 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Ederson Santana de Moraes atajadas 4+ | 2.55 | 37 % | 38 % | Empate (38 %) | Favorito golpea temprano y gana (34 %) | Cara |
| Quién saca más | Más corners: Fenerbahce SK | 2.20 | 43 % | 40 % | Sorpresa: gana el no favorito (49 %) | Favorito golpea temprano y gana (32 %) | Cara |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 2.5 | 1.25 | 82 % | 78 % | 78 % | +4 pts | +2 % | 79 % | +0.9 | 1.26 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners 2.º tiempo Más 3.5 | 1.26 | 79 % | 77 % | 78 % | +1 pts | -1 % | 78 % | +0.9 | 1.31 | Favorito golpea temprano y gana | Alta probabilidad |
| Tiros al arco Más 7.5 | 1.25 | 78 % | 78 % | 77 % | +0 pts | -3 % | 58 % | +0.8 | 1.33 | Empate | Alta probabilidad |
| Tarjetas 1.er tiempo Más 0.5 | 1.29 | 77 % | 75 % | 75 % | +3 pts | -0 % | 75 % | +0.8 | 1.33 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 78 % | -0 pts | +6 % | 64 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 77 % | 74 % | 76 % | +1 pts | +11 % | 67 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Goles Menos 4.5 | 1.31 | 76 % | 74 % | 74 % | +2 pts | -0 % | 76 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.27 | 76 % | 77 % | 78 % | -2 pts | -4 % | 76 % | +0.8 | 1.36 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| No hay empate | 1.26 | 76 % | 75 % | 75 % | +1 pts | -4 % | 76 % | — | 1.36 | Empate | Alta probabilidad · ★ enfoque a favor |
| Goles Fenerbahce SK Menos 2.5 | 1.32 | 75 % | 73 % | 73 % | +2 pts | -1 % | 75 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 12.0 | 1.36 | 75 % | 75 % | 75 % | -0 pts | +2 % | 66 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 10 % |
| Córners Linzer ASK Menos 6.5 | 1.30 | 74 % | 74 % | 73 % | +1 pts | -3 % | 71 % | +0.5 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Más 25.5 | 1.31 | 74 % | 74 % | 73 % | +1 pts | -3 % | 65 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Saques de meta Menos 17.5 | 1.29 | 74 % | 75 % | 72 % | +1 pts | -5 % | 74 % | +0.5 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Saques de meta Fenerbahce SK Menos 9.5 | 1.29 | 74 % | 75 % | 72 % | +1 pts | -5 % | 71 % | +0.5 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.0 | 1.44 | 73 % | 72 % | 73 % | +1 pts | +6 % | 66 % | +0.6 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Remates Linzer ASK Menos 16.5 | 1.28 | 73 % | 76 % | 74 % | -1 pts | -7 % | 69 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Linzer ASK Más 11.5 | 1.31 | 73 % | 74 % | 72 % | +1 pts | -5 % | 68 % | +0.6 | 1.42 | Favorito gana en partido trabado | Alta probabilidad |
| Remates Fenerbahce SK Menos 17.5 | 1.29 | 72 % | 75 % | 73 % | -1 pts | -7 % | 67 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners Linzer ASK Más 3.5 | 1.29 | 72 % | 75 % | 73 % | -1 pts | -7 % | 68 % | +0.6 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Linzer ASK Más 0.5 | 1.31 | 72 % | 74 % | 73 % | -1 pts | -5 % | 71 % | +0.7 | 1.42 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Remates Menos 32.5 | 1.29 | 72 % | 75 % | 73 % | -1 pts | -7 % | 64 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles 2.º tiempo Menos 2.5 | 1.39 | 72 % | 70 % | 70 % | +2 pts | -0 % | 72 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.35 | 72 % | 72 % | 73 % | -2 pts | -3 % | 72 % | +0.6 | 1.44 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |
| Tarjetas Fenerbahce SK Más 1.5 | 1.42 | 72 % | 67 % | 67 % | +4 pts | +2 % | 70 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · ★ enfoque a favor |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 4.5 | 2.07 | 50 % | 45 % | 44 % | +6 pts | +3 % | 45 % | +0.1 | 2.09 | Favorito golpea temprano y gana | Contexto a favor (+6 pts) · ★ enfoque a favor |
| Faltas Más 22.5 | 1.80 | 58 % | 52 % | 52 % | +6 pts | +4 % | 57 % | +0.2 | 1.78 | Partido abierto (ambos marcan y 3+ goles) | Contexto a favor (+6 pts) · Valor |
| Tarjetas Más 3.5 | 1.55 | 67 % | 61 % | 61 % | +6 pts | +3 % | 62 % | +0.5 | 1.55 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+6 pts) · Valor · ★ enfoque a favor |
| Ambos 2+ tarjetas: Sí | 2.05 | 51 % | 45 % | 46 % | +5 pts | +5 % | 48 % | — | 2.04 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · Valor |
| Tarjetas Más 5.5 | 2.95 | 34 % | 30 % | 29 % | +5 pts | +1 % | 29 % | -0.3 | 3.09 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · ★ enfoque a favor |
| Tarjetas Linzer ASK Más 1.5 | 1.55 | 66 % | 62 % | 62 % | +4 pts | +2 % | 63 % | +0.5 | 1.56 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · ★ enfoque a favor |
| Tarjetas Linzer ASK Más 2.5 | 2.57 | 39 % | 35 % | 34 % | +4 pts | -1 % | 34 % | -0.2 | 2.74 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · ★ enfoque a favor |
| Faltas Linzer ASK Más 11.5 | 1.75 | 58 % | 54 % | 54 % | +4 pts | +1 % | 56 % | +0.2 | 1.79 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |
| Tarjetas Más 6.5 | 4.35 | 22 % | 18 % | 18 % | +4 pts | -4 % | 17 % | -0.7 | 4.99 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · ★ enfoque a favor |
| Tarjetas Fenerbahce SK Más 1.5 | 1.42 | 72 % | 67 % | 67 % | +4 pts | +2 % | 70 % | +0.6 | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+4 pts) · ★ enfoque a favor |
| Tarjetas Fenerbahce SK Más 2.5 | 2.25 | 44 % | 41 % | 40 % | +4 pts | -0 % | 41 % | -0.0 | 2.36 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.92 | 40 % | 38 % | 39 % | +0 pts | +16 % | 32 % | -0.2 | 2.65 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.91 | 60 % | 57 % | 60 % | +0 pts | +15 % | 50 % | +0.2 | 1.72 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 77 % | 74 % | 76 % | +1 pts | +11 % | 67 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Saques de banda 1.er tiempo Menos 15.5 | 1.82 | 60 % | 52 % | 61 % | -1 pts | +9 % | 60 % | +0.5 | 1.72 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Más 10.0 | 2.25 | 48 % | 47 % | 47 % | +0 pts | +7 % | 43 % | +0.0 | 2.19 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.75 | 61 % | 60 % | 60 % | +0 pts | +6 % | 54 % | +0.3 | 1.71 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 78 % | -0 pts | +6 % | 64 % | +0.7 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Más 4.0 | 1.82 | 58 % | 60 % | 59 % | -0 pts | +6 % | 45 % | +0.2 | 1.78 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.44 | 73 % | 72 % | 73 % | +1 pts | +6 % | 66 % | +0.6 | 1.40 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 7.0 | 1.21 | 87 % | 84 % | 87 % | +1 pts | +6 % | 80 % | +1.2 | 1.18 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Ambos 2+ tarjetas: Sí | 2.05 | 51 % | 45 % | 46 % | +5 pts | +5 % | 48 % | — | 2.04 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · Valor |
| Córners Menos 10.0 | 2.02 | 52 % | 52 % | 52 % | -0 pts | +5 % | 44 % | -0.0 | 2.01 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Faltas Más 22.5 | 1.80 | 58 % | 52 % | 52 % | +6 pts | +4 % | 57 % | +0.2 | 1.78 | Partido abierto (ambos marcan y 3+ goles) | Contexto a favor (+6 pts) · Valor |
| Córners Más 7.0 | 1.24 | 83 % | 82 % | 83 % | +1 pts | +3 % | 76 % | +0.9 | 1.23 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas Más 3.5 | 1.55 | 67 % | 61 % | 61 % | +6 pts | +3 % | 62 % | +0.5 | 1.55 | Favorito golpea temprano y gana | Alta probabilidad · Contexto a favor (+6 pts) · Valor · ★ enfoque a favor |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Córners 1.er tiempo Menos 5.0 4.1 % de la banca; Córners 1.er tiempo Menos 6.0 6.0 % de la banca; Saques de banda 1.er tiempo Menos 15.5 2.8 % de la banca; Córners Más 10.0 1.4 % de la banca; Córners Más 9.0 2.0 % de la banca; Córners 1.er tiempo Más 3.0 4.0 % de la banca; Córners 1.er tiempo Más 4.0 1.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 3.5 + Ambos 1+ tarjetas: Sí + Hándicap Linzer ASK +3 | 60 % | 61 % | 56 % | 1.66 | 1.71 | 1.17 | 9 % | Expulsión antes del 70′ | 57 % |
| Tarjetas Más 3.5 + Ambos 1+ tarjetas: Sí + Goles 1.er tiempo Menos 3.5 | 61 % | 61 % | 57 % | 1.63 | 1.68 | 1.15 | 9 % | Expulsión antes del 70′ | 56 % |
| Tarjetas Linzer ASK Más 1.5 + Goles Linzer ASK Menos 3.5 | 62 % | 62 % | 58 % | 1.60 | 1.65 | 1.01 | 6 % | Expulsión antes del 70′ | 54 % |
| Tarjetas Fenerbahce SK Más 1.5 + Goles Fenerbahce SK Menos 3.5 + Córners Menos 15.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.01 | 7 % | Expulsión antes del 70′ | 53 % |
| Tarjetas Linzer ASK Más 1.5 + Córners Menos 15.5 | 62 % | 62 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Expulsión antes del 70′ | 60 % |
| Tarjetas 1.er tiempo Más 0.5 + Córners 1.er tiempo Menos 6.5 + Goles 1.er tiempo Menos 3.5 | 60 % | 61 % | 56 % | 1.66 | 1.71 | 1.0 | 7 % | Expulsión antes del 70′ | 56 % |
| Tarjetas 1.er tiempo Más 0.5 + Córners 1.er tiempo Menos 6.5 + Goles Linzer ASK Menos 3.5 | 60 % | 61 % | 56 % | 1.67 | 1.72 | 1.0 | 8 % | Expulsión antes del 70′ | 52 % |
| Córners 2.º tiempo Más 4.5 + Hándicap Linzer ASK +3 | 59 % | 60 % | 54 % | 1.71 | 1.76 | 1.01 | 7 % | Empate | 59 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.