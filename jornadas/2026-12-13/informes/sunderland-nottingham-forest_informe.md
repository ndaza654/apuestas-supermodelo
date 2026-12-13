# Sunderland - Nottingham Forest
Inglaterra Premier League · 2026-12-13 09:00

**Tipo de partido:** Parejo · cerrado · normal · **Favorito:** Nottingham Forest · primer gol: local 37 %, visitante 52 %, nadie 10 % · gol del favorito antes del 35′: 31 %

**Base de la liga:** Inglaterra Premier League · 2.96 goles/partido, Más 2.5 57 %, ambos marcan 57 % · córners 10.3 · tarjetas (amarilla 1, roja 2) 4.1 (1540 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Menos), 1.er tiempo (Menos) y empate al descanso, Empate / doble oportunidad / HT-FT X. Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Menos) | ✅ favorece | el modelo espera un partido de pocos goles; parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | parejo: más duelos y más faltas |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 24 % |
| Empate | 22 % |
| Partido abierto (ambos marcan y 3+ goles) | 21 % |
| Favorito gana en partido trabado | 13 % |
| Favorito golpea temprano y gana | 12 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro Jones R.: 3.6 tarjetas/partido contra 4.12 de la liga (prior de la liga (Inglaterra Premier League)) en 147 partidos → tarjetas ×0.95 (encogido por muestra).
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 0.94 | 12.1 | 3.5 | 4.5 | 12.0 | 2.0 |
| visitante | 1.31 | 13.1 | 4.0 | 4.9 | 14.1 | 2.1 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.2 (2.3) · 0–4 | 0.9 (0.9) · 0–2 | 1.3 (1.3) · 0–3 | 1.0 (1.0) · 0–2 | 1.2 (1.3) · 0–3 |
| Córners | 9.5 (9.4) · 5–14 | 4.5 (4.5) · 2–8 | 5.0 (4.9) · 2–8 | 4.2 (4.5) · 2–7 | 5.2 (5.0) · 2–8 |
| Tarjetas (amarilla 1, roja 2) | 4.2 (4.4) · 2–7 | 2.1 (2.2) · 0–4 | 2.1 (2.2) · 0–4 | 1.4 (1.5) · 0–3 | 2.8 · 1–5 |
| Remates | 25.3 (25.0) · 18–33 | 12.1 (12.1) · 7–18 | 13.2 (13.1) · 8–19 | 11.2 · 7–16 | 14.1 · 9–19 |
| Tiros al arco | 7.6 (7.5) · 4–11 | 3.5 (3.5) · 1–6 | 4.0 (4.0) · 1–7 | 3.4 (3.5) · 1–6 | 4.2 · 2–7 |
| Faltas | 25.9 (26.0) · 19–33 | 12.0 (12.0) · 8–17 | 13.9 (14.1) · 9–19 | 11.6 · 7–16 | 14.3 · 10–19 |
| Fueras de lugar | 2.8 (2.8) · 1–5 | 1.7 (1.6) · 0–4 | 1.1 (1.1) · 0–3 | 1.2 (1.4) · 0–3 | 1.6 · 0–3 |
| Saques de meta | 15.5 (15.3) · 9–22 | 7.9 (7.8) · 4–13 | 7.5 (7.5) · 3–12 | 6.9 (7.2) · 3–11 | 8.5 · 4–13 |
| Saques de banda | 37.1 (37.1) · 27–48 | 17.8 (18.0) · 11–25 | 19.3 (19.3) · 12–27 | 16.5 (19.5) · 11–23 | 20.6 · 14–28 |
| Atajadas del portero | — | 2.8 · 1–5 | 2.6 · 1–5 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Sunderland Menos 1.5 | 1.28 | 76 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Sorpresa: gana el no favorito (39 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: No | 1.78 | 54 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Justa |
| Resultado y hándicap | Nottingham Forest o empate | 1.30 | 73 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.35 | 81 % | 71 % | Favorito golpea temprano y gana (76 %) | Partido abierto (ambos marcan y 3+ goles) (71 %) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.36 | 74 % | 76 % | Favorito golpea temprano y gana (83 %) | Expulsión antes del 70′ (34 %) | Alta probabilidad |
| Faltas | Faltas Sunderland Más 11.5 | 1.75 | 54 % | 52 % | Expulsión antes del 70′ (57 %) | Favorito golpea temprano y gana (49 %) | Cara |
| Remates | Remates Sunderland Menos 14.5 | 1.25 | 76 % | 70 % | Favorito gana en partido trabado (85 %) | Partido abierto (ambos marcan y 3+ goles) (70 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 5.5 | 1.28 | 76 % | 64 % | Partido abierto (ambos marcan y 3+ goles) (94 %) | Empate (64 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Más 1.5 | 1.29 | 75 % | 75 % | Partido abierto (ambos marcan y 3+ goles) (76 %) | Expulsión antes del 70′ (75 %) | Alta probabilidad |
| Saques de meta | Saques de meta Nottingham Forest Menos 8.5 | 1.44 | 66 % | 64 % | Sorpresa: gana el no favorito (73 %) | Favorito golpea temprano y gana (58 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 19.5 | 1.78 | 63 % | 62 % | Favorito gana en partido trabado (64 %) | Partido abierto (ambos marcan y 3+ goles) (62 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Robin Roefs atajadas 5+ | 5.70 | 17 % | 16 % | Favorito gana en partido trabado (18 %) | Favorito golpea temprano y gana (16 %) | Cara |
| Parejas de jugadores | Chemsdine Talbi o Xaver Schlager (da una asistencia) | 3.20 | 29 % | 17 % | Partido abierto (ambos marcan y 3+ goles) (47 %) | Empate (17 %) | Cara |
| Quién saca más | Más tarjetas: empate | 3.85 | 25 % | 26 % | Favorito golpea temprano y gana (27 %) | Expulsión antes del 70′ (10 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 6.0 | 1.35 | 81 % | 78 % | 80 % | +1 pts | +10 % | 71 % | +0.8 | 1.27 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.25 | 81 % | 80 % | 80 % | +0 pts | +1 % | 72 % | +0.8 | 1.27 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners Más 7.0 | 1.34 | 78 % | 77 % | 78 % | -1 pts | +4 % | 70 % | +0.8 | 1.32 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tiros al arco Menos 9.5 | 1.25 | 77 % | 78 % | 77 % | -0 pts | -4 % | 58 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Nottingham Forest Menos 6.5 | 1.25 | 76 % | 78 % | 76 % | +0 pts | -5 % | 72 % | +0.6 | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tiros al arco Más 5.5 | 1.28 | 76 % | 76 % | 75 % | +1 pts | -3 % | 64 % | +0.7 | 1.35 | Empate | Alta probabilidad |
| Remates Sunderland Menos 14.5 | 1.25 | 76 % | 77 % | 75 % | +1 pts | -5 % | 70 % | +0.6 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 11.5 | 1.25 | 76 % | 77 % | 76 % | +0 pts | -5 % | 73 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Nottingham Forest Más 2.5 | 1.27 | 76 % | 76 % | 75 % | +1 pts | -4 % | 62 % | +0.7 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles Sunderland Menos 1.5 | 1.28 | 76 % | 76 % | 76 % | +0 pts | -3 % | 76 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Tarjetas Más 2.5 | 1.25 | 75 % | 78 % | 78 % | -2 pts | -6 % | 73 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Más 1.5 | 1.29 | 75 % | 75 % | 75 % | +1 pts | -3 % | 75 % | +0.7 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Goles 1.er tiempo Menos 1.5 | 1.30 | 75 % | 75 % | 74 % | +1 pts | -3 % | 75 % | +0.5 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · ★ enfoque a favor |
| Goles Más 1.25 | 1.31 | 75 % | 75 % | 75 % | -0 pts | -2 % | 75 % | +0.7 | 1.38 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 12 % |
| Remates Menos 28.5 | 1.26 | 75 % | 77 % | 75 % | -0 pts | -6 % | 61 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Más 3.5 | 1.33 | 75 % | 73 % | 74 % | +0 pts | -1 % | 74 % | +0.7 | 1.38 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Más 21.5 | 1.29 | 74 % | 75 % | 75 % | -0 pts | -4 % | 67 % | +0.7 | 1.38 | Favorito gana en partido trabado | Alta probabilidad |
| Tarjetas Menos 5.5 | 1.36 | 74 % | 71 % | 71 % | +3 pts | +1 % | 76 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Nottingham Forest Menos 15.5 | 1.26 | 74 % | 77 % | 75 % | -1 pts | -7 % | 65 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 5.5 | 1.35 | 74 % | 71 % | 73 % | +1 pts | -0 % | 72 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Nottingham Forest Más 0.5 | 1.30 | 74 % | 74 % | 75 % | -1 pts | -4 % | 74 % | +0.7 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Nottingham Forest Más 10.5 | 1.30 | 74 % | 74 % | 72 % | +1 pts | -4 % | 69 % | +0.6 | 1.40 | Expulsión antes del 70′ | Alta probabilidad |
| Nottingham Forest o empate | 1.30 | 73 % | 75 % | 75 % | -2 pts | -5 % | 73 % | — | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Hándicap Nottingham Forest +1 | 1.30 | 73 % | 75 % | 75 % | -2 pts | -5 % | 73 % | — | 1.41 | Sorpresa: gana el no favorito | Alta probabilidad · ★ enfoque a favor |
| Tarjetas 1.er tiempo Más 0.5 | 1.30 | 73 % | 74 % | 75 % | -2 pts | -5 % | 71 % | +0.7 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.57 | 46 % | 43 % | 45 % | +1 pts | +17 % | 37 % | -0.1 | 2.30 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.75 | 66 % | 63 % | 65 % | +1 pts | +15 % | 55 % | +0.4 | 1.57 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Menos 3.0 | 4.50 | 25 % | 24 % | 24 % | +1 pts | +14 % | 20 % | -0.6 | 4.29 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Saques de banda 1.er tiempo Menos 19.5 | 1.78 | 63 % | 53 % | 64 % | -0 pts | +12 % | 62 % | +0.6 | 1.64 | Partido abierto (ambos marcan y 3+ goles) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 6.0 | 1.35 | 81 % | 78 % | 80 % | +1 pts | +10 % | 71 % | +0.8 | 1.27 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.47 | 73 % | 74 % | 74 % | -1 pts | +7 % | 60 % | +0.6 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners Menos 9.0 | 2.25 | 47 % | 47 % | 46 % | +1 pts | +6 % | 38 % | -0.1 | 2.22 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 2.02 | 52 % | 55 % | 53 % | -1 pts | +6 % | 41 % | +0.1 | 1.99 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Menos 10.0 | 1.75 | 60 % | 60 % | 59 % | +1 pts | +5 % | 50 % | +0.2 | 1.72 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.60 | 66 % | 66 % | 66 % | -1 pts | +5 % | 56 % | +0.5 | 1.57 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 2.00 | 52 % | 53 % | 53 % | -1 pts | +5 % | 44 % | +0.1 | 1.99 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 2.0 | 1.18 | 88 % | 88 % | 89 % | -0 pts | +4 % | 77 % | +1.1 | 1.16 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 7.0 | 1.16 | 90 % | 87 % | 89 % | +1 pts | +4 % | 82 % | +1.3 | 1.15 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 7 % |
| Córners Más 7.0 | 1.34 | 78 % | 77 % | 78 % | -1 pts | +4 % | 70 % | +0.8 | 1.32 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.7 % de la banca; Córners 1.er tiempo Menos 5.0 5.0 % de la banca; Córners 1.er tiempo Menos 3.0 1.0 % de la banca; Saques de banda 1.er tiempo Menos 19.5 4.0 % de la banca; Córners 1.er tiempo Menos 6.0 6.9 % de la banca; Córners 1.er tiempo Más 3.0 3.8 % de la banca; Córners Menos 9.0 1.1 % de la banca; Córners 1.er tiempo Más 4.0 1.4 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5 | empate 2,90–3,20 (señal de pocos goles) | Goles Menos 2.5 | 18423 partidos: acierto 59.9 % contra 59.5 % del precio; ROI -3.9 % ± 1.1 (con la mejor cuota -0.3 %) |
| Ingeniero Analista #26 | parejo (ambos ≥2,00) y Más 1.5 >1,40 | Goles Menos 2.5 | 58298 partidos: acierto 53.4 % contra 53.3 % del precio; ROI -5.2 % ± 0.7 (con la mejor cuota -1.3 %) |
| Ingeniero Analista #420 | empate ≤3,40, ambos ≥2,00, nadie con 2 victorias seguidas | Empate | 48947 partidos: acierto 29.9 % contra 29.2 % del precio; ROI -5.0 % ± 1.3 (con la mejor cuota -0.1 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Menos 5.5 + Córners 1.er tiempo Menos 8.5 + Goles 2.º tiempo Menos 2.5 | 62 % | 63 % | 58 % | 1.62 | 1.67 | 1.0 | 7 % | Favorito golpea temprano y gana | 47 % |
| Tarjetas Menos 5.5 + Goles Más 0.5 + Fueras de lugar Más 0.5 | 62 % | 62 % | 58 % | 1.62 | 1.67 | 1.0 | 7 % | Favorito golpea temprano y gana | 40 % |
| Saques de banda 1.er tiempo Menos 19.5 + Córners 1.er tiempo Menos 8.5 | 61 % | 72 % | 56 % | 1.64 | 1.68 | 1.0 | 8 % | Favorito gana en partido trabado | 60 % |
| ↳ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Saques de banda 1.er tiempo Menos 19.5 + Córners 2.º tiempo Más 1.5 | 61 % | 71 % | 56 % | 1.65 | 1.70 | 1.0 | 8 % | Empate | 60 % |
| ↳ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Córners 2.º tiempo Más 1.5 + Fueras de lugar 1.er tiempo Menos 1.5 | 59 % | 62 % | 55 % | 1.68 | 1.73 | 1.0 | 6 % | Sorpresa: gana el no favorito | 59 % |
| Goles Nottingham Forest Menos 3.5 + Fueras de lugar 1.er tiempo Menos 1.5 | 59 % | 62 % | 55 % | 1.68 | 1.74 | 1.0 | 6 % | Sorpresa: gana el no favorito | 55 % |
| Tarjetas 1.er tiempo Menos 1.5 + Goles Nottingham Forest Menos 3.5 | 56 % | 57 % | 51 % | 1.80 | 1.86 | 1.0 | 7 % | Sorpresa: gana el no favorito | 55 % |
| Tarjetas 1.er tiempo Menos 1.5 + Tiros al arco Más 3.5 | 55 % | 56 % | 50 % | 1.83 | 1.88 | 1.0 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 55 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.