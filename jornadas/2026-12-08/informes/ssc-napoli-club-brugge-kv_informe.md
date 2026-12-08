# SSC Napoli - Club Brugge KV
Champions League Champions League · 2026-12-08 15:00

**Tipo de partido:** Favorito leve · abierto · normal · **Favorito:** SSC Napoli · primer gol: local 59 %, visitante 38 %, nadie 3 % · gol del favorito antes del 35′: 41 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan, Córners de SSC Napoli (Más) / Más córners: SSC Napoli.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Córners de SSC Napoli (Más) / Más córners: SSC Napoli | ✅ favorece | SSC Napoli empuja más y el rival se encierra o cede territorio |
| Resultado / hándicap | ➖ neutro | SSC Napoli favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato; los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 39 % |
| Sorpresa: gana el no favorito | 21 % |
| Empate | 11 % |
| Favorito golpea temprano y gana | 10 % |
| Expulsión antes del 70′ | 10 % |
| Favorito gana en partido trabado | 9 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.04 | 17.9 | 6.3 | 5.9 | 11.0 | 2.1 |
| visitante | 1.36 | 13.1 | 4.9 | 4.0 | 9.5 | 2.3 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.5) · 1–6 | 2.0 (2.1) · 0–4 | 1.4 (1.4) · 0–3 | 1.5 (1.5) · 0–3 | 1.9 (2.0) · 0–4 |
| Córners | 9.9 (9.8) · 6–14 | 5.9 (5.9) · 2–10 | 4.0 (4.0) · 1–7 | 4.4 (4.8) · 2–7 | 5.5 (5.1) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.4 (4.2) · 2–8 | 2.1 (2.0) · 0–4 | 2.3 (2.2) · 1–4 | 1.5 (1.4) · 0–3 | 2.9 · 1–5 |
| Remates | 31.1 (30.9) · 23–39 | 17.9 (17.9) · 11–25 | 13.1 (13.1) · 8–19 | 13.9 · 9–19 | 17.2 · 12–23 |
| Tiros al arco | 11.2 (11.2) · 7–16 | 6.3 (6.3) · 3–10 | 4.9 (4.9) · 2–8 | 5.0 (5.2) · 2–8 | 6.2 · 3–10 |
| Faltas | 20.5 (19.9) · 15–26 | 11.0 (10.7) · 7–15 | 9.5 (9.3) · 6–13 | 9.2 · 5–13 | 11.3 · 7–16 |
| Fueras de lugar | 2.7 (2.8) · 1–5 | 1.2 (1.2) · 0–3 | 1.5 (1.5) · 0–3 | 1.2 (1.4) · 0–3 | 1.5 · 0–3 |
| Saques de meta | 13.9 (13.8) · 8–20 | 5.7 (5.7) · 2–10 | 8.2 (8.2) · 4–13 | 6.2 (6.4) · 3–10 | 7.7 · 4–12 |
| Saques de banda | 29.2 (29.3) · 20–39 | 15.4 (15.5) · 9–22 | 13.8 (13.9) · 8–20 | 13.0 (15.4) · 8–18 | 16.2 · 10–22 |
| Atajadas del portero | — | 3.5 · 1–6 | 4.3 · 1–8 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.25 | 77 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (27 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.42 | 67 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Resultado y hándicap | SSC Napoli o empate | 1.29 | 76 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Sorpresa: gana el no favorito (0 %) | Alta probabilidad |
| Córners | Córners Más 7.0 | 1.27 | 81 % | 75 % | Sorpresa: gana el no favorito (76 %) | Expulsión antes del 70′ (69 %) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas | Tarjetas Más 2.5 | 1.29 | 78 % | 76 % | Expulsión antes del 70′ (98 %) | Favorito golpea temprano y gana (69 %) | Alta probabilidad |
| Faltas | Faltas Más 19.5 | 1.80 | 57 % | 56 % | Expulsión antes del 70′ (62 %) | Favorito golpea temprano y gana (54 %) | Justa |
| Remates | Remates Más 26.5 | 1.25 | 77 % | 78 % | Partido abierto (ambos marcan y 3+ goles) (84 %) | Favorito gana en partido trabado (68 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Club Brugge KV Más 3.5 | 1.34 | 70 % | 77 % | Sorpresa: gana el no favorito (88 %) | Favorito gana en partido trabado (43 %) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar | Fueras de lugar Club Brugge KV Más 0.5 | 1.25 | 76 % | 74 % | Favorito golpea temprano y gana (78 %) | Sorpresa: gana el no favorito (74 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Club Brugge KV Menos 9.5 | 1.37 | 69 % | 62 % | Favorito golpea temprano y gana (76 %) | Sorpresa: gana el no favorito (62 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 15.5 | 1.75 | 65 % | 64 % | Expulsión antes del 70′ (66 %) | Favorito golpea temprano y gana (64 %) | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Vanja Milinković-Savić atajadas 3+ | 1.72 | 56 % | 57 % | Sorpresa: gana el no favorito (57 %) | Favorito gana en partido trabado (54 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 82 % | -0 pts | +3 % | 75 % | +0.8 | 1.27 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Tarjetas Más 2.5 | 1.29 | 78 % | 75 % | 75 % | +3 pts | +1 % | 76 % | +0.8 | 1.32 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 78 % | 74 % | 76 % | +1 pts | +12 % | 68 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Goles 1.er tiempo Más 0.5 | 1.25 | 77 % | 78 % | 78 % | -1 pts | -3 % | 78 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Tiros al arco Club Brugge KV Menos 6.5 | 1.25 | 77 % | 78 % | 77 % | +0 pts | -4 % | 62 % | +0.7 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 12.0 | 1.33 | 77 % | 77 % | 77 % | +1 pts | +2 % | 68 % | +0.6 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 8 % |
| Remates Más 26.5 | 1.25 | 77 % | 78 % | 77 % | +0 pts | -4 % | 78 % | +0.7 | 1.34 | Favorito gana en partido trabado | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 77 % | -1 pts | +5 % | 64 % | +0.7 | 1.34 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 2.º tiempo Más 3.5 | 1.29 | 77 % | 75 % | 76 % | +0 pts | -1 % | 77 % | +0.8 | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| SSC Napoli o empate | 1.29 | 76 % | 75 % | 76 % | -0 pts | -2 % | 76 % | — | 1.35 | Sorpresa: gana el no favorito | Alta probabilidad |
| Hándicap SSC Napoli +1 | 1.29 | 76 % | 75 % | 76 % | -0 pts | -2 % | 76 % | — | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tiros al arco Menos 13.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -4 % | 65 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Fueras de lugar Club Brugge KV Más 0.5 | 1.25 | 76 % | 78 % | 77 % | -1 pts | -5 % | 74 % | +0.8 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Goles Club Brugge KV Más 0.5 | 1.27 | 76 % | 76 % | 76 % | -1 pts | -4 % | 76 % | +0.8 | 1.36 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Córners SSC Napoli Menos 7.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -5 % | 69 % | +0.6 | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 7.5 | 1.27 | 75 % | 76 % | 76 % | -0 pts | -4 % | 77 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad |
| Tarjetas 1.er tiempo Más 0.5 | 1.32 | 75 % | 73 % | 74 % | +2 pts | -0 % | 73 % | +0.8 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates SSC Napoli Más 14.5 | 1.25 | 75 % | 78 % | 75 % | +0 pts | -6 % | 74 % | +0.6 | 1.37 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 4.5 | 1.34 | 75 % | 73 % | 73 % | +2 pts | +0 % | 75 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Club Brugge KV Menos 15.5 | 1.27 | 74 % | 76 % | 74 % | -0 pts | -6 % | 69 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco SSC Napoli Más 4.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 56 % | +0.7 | 1.39 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners Club Brugge KV Más 2.5 | 1.28 | 74 % | 76 % | 74 % | -0 pts | -5 % | 71 % | +0.7 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Más 1.5 | 1.29 | 74 % | 75 % | 75 % | -1 pts | -5 % | 74 % | +0.7 | 1.40 | Favorito gana en partido trabado | Alta probabilidad |
| Remates Menos 34.5 | 1.28 | 74 % | 76 % | 74 % | -0 pts | -6 % | 66 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.75 | 1.33 | 73 % | 74 % | 74 % | -1 pts | -3 % | 73 % | +0.6 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 17 % · ★ enfoque a favor |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ambos 2+ tarjetas: Sí | 2.15 | 48 % | 43 % | 43 % | +5 pts | +2 % | 45 % | — | 2.19 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) |
| Tarjetas Más 3.5 | 1.62 | 63 % | 58 % | 58 % | +4 pts | +1 % | 59 % | +0.4 | 1.65 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |
| Tarjetas Más 4.5 | 2.25 | 45 % | 41 % | 40 % | +4 pts | +0 % | 40 % | -0.0 | 2.35 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.92 | 40 % | 38 % | 40 % | +1 pts | +18 % | 33 % | -0.2 | 2.61 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.91 | 61 % | 57 % | 60 % | +1 pts | +16 % | 51 % | +0.3 | 1.70 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Saques de banda 1.er tiempo Menos 15.5 | 1.75 | 65 % | 54 % | 63 % | +1 pts | +13 % | 64 % | +0.6 | 1.60 | Favorito golpea temprano y gana | Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 5.10 | 22 % | 21 % | 21 % | +1 pts | +12 % | 18 % | -0.7 | 5.00 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.44 | 78 % | 74 % | 76 % | +1 pts | +12 % | 68 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.82 | 58 % | 58 % | 58 % | -0 pts | +6 % | 53 % | +0.3 | 1.78 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.35 | 45 % | 45 % | 45 % | -0 pts | +5 % | 41 % | -0.0 | 2.33 | Favorito golpea temprano y gana | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.20 | 88 % | 85 % | 87 % | +1 pts | +5 % | 80 % | +1.2 | 1.17 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Menos 10.0 | 1.93 | 55 % | 55 % | 54 % | +0 pts | +5 % | 46 % | +0.0 | 1.90 | Empate | Valor · asiática: devuelve 12 % |
| Córners Menos 9.0 | 2.55 | 41 % | 41 % | 41 % | +0 pts | +5 % | 34 % | -0.3 | 2.55 | Empate | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.37 | 77 % | 78 % | 77 % | -1 pts | +5 % | 64 % | +0.7 | 1.34 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Más 4.0 | 1.82 | 58 % | 60 % | 58 % | -1 pts | +5 % | 48 % | +0.2 | 1.80 | Expulsión antes del 70′ | Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.47 | 71 % | 71 % | 71 % | -0 pts | +4 % | 65 % | +0.6 | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.55 | 67 % | 67 % | 66 % | +1 pts | +4 % | 57 % | +0.3 | 1.54 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 7.0 | 1.27 | 81 % | 80 % | 82 % | -0 pts | +3 % | 75 % | +0.8 | 1.27 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 10 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.3 % de la banca; Córners 1.er tiempo Menos 5.0 4.5 % de la banca; Saques de banda 1.er tiempo Menos 15.5 4.3 % de la banca; Córners 1.er tiempo Menos 3.0 0.8 % de la banca; Córners 1.er tiempo Menos 6.0 6.6 % de la banca; Córners Más 9.0 1.7 % de la banca; Córners Más 10.0 1.0 % de la banca; Córners 1.er tiempo Menos 7.0 6.6 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 3.5 + Ambos 1+ tarjetas: Sí | 60 % | 60 % | 55 % | 1.67 | 1.72 | 1.18 | 8 % | Expulsión antes del 70′ | 57 % |
| Tarjetas Club Brugge KV Más 1.5 + Ambos 1+ tarjetas: Sí | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.11 | 7 % | Expulsión antes del 70′ | 60 % |
| Goles SSC Napoli Menos 3.5 + Tarjetas 1.er tiempo Más 0.5 + Hándicap Club Brugge KV +3 | 61 % | 63 % | 57 % | 1.63 | 1.68 | 1.09 | 8 % | Expulsión antes del 70′ | 55 % |
| Tarjetas Club Brugge KV Más 1.5 + Goles SSC Napoli Menos 3.5 + Hándicap Club Brugge KV +3 | 57 % | 58 % | 53 % | 1.76 | 1.81 | 1.11 | 9 % | Empate | 51 % |
| Saques de banda 1.er tiempo Menos 15.5 + Córners Menos 15.5 | 62 % | 70 % | 57 % | 1.62 | 1.66 | 1.01 | 7 % | Expulsión antes del 70′ | 61 % |
| ↳ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Saques de banda 1.er tiempo Menos 15.5 + Goles Club Brugge KV Menos 3.5 | 62 % | 71 % | 57 % | 1.62 | 1.67 | 1.0 | 7 % | Favorito gana en partido trabado | 55 % |
| ↳ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Tarjetas Más 3.5 + Goles Club Brugge KV Menos 3.5 | 60 % | 60 % | 55 % | 1.67 | 1.72 | 1.01 | 6 % | Expulsión antes del 70′ | 51 % |
| Fueras de lugar 1.er tiempo Menos 1.5 + Córners Menos 15.5 | 60 % | 63 % | 56 % | 1.66 | 1.71 | 1.0 | 6 % | Favorito gana en partido trabado | 59 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.