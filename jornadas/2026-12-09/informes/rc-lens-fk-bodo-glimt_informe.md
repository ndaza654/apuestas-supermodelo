# RC Lens - FK Bodo/Glimt
Champions League Champions League · 2026-12-09 15:00

**Tipo de partido:** Parejo · abierto · normal · **Favorito:** RC Lens · primer gol: local 50 %, visitante 47 %, nadie 3 % · gol del favorito antes del 35′: 35 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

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
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Sorpresa: gana el no favorito | 33 % |
| Empate | 12 % |
| Expulsión antes del 70′ | 9 % |
| Favorito golpea temprano y gana | 7 % |
| Favorito gana en partido trabado | 6 % |

## Lo que cambió el contexto
- Importancia alta: más tensión (tarjetas ×1,10) y algo menos de gol (×0,95).
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.74 | 17.1 | 5.8 | 5.3 | 11.1 | 2.1 |
| visitante | 1.66 | 12.0 | 4.8 | 4.5 | 9.6 | 1.8 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.5) · 1–6 | 1.8 (1.8) · 0–3 | 1.7 (1.7) · 0–3 | 1.5 (1.5) · 0–3 | 1.9 (2.0) · 0–4 |
| Córners | 9.9 (9.8) · 6–14 | 5.3 (5.3) · 2–9 | 4.6 (4.5) · 2–8 | 4.4 (4.7) · 2–7 | 5.5 (5.2) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.9 (3.7) · 1–7 | 2.1 (2.0) · 0–4 | 1.8 (1.8) · 0–4 | 1.3 (1.3) · 0–3 | 2.6 · 1–5 |
| Remates | 28.9 (28.8) · 21–37 | 16.9 (17.1) · 11–24 | 12.0 (12.0) · 7–17 | 12.8 · 8–18 | 16.0 · 11–22 |
| Tiros al arco | 10.5 (10.5) · 6–15 | 5.7 (5.8) · 3–9 | 4.8 (4.8) · 2–8 | 4.7 (4.9) · 2–8 | 5.8 · 3–9 |
| Faltas | 20.7 (20.1) · 15–27 | 11.1 (10.8) · 7–16 | 9.6 (9.4) · 6–14 | 9.3 · 5–13 | 11.5 · 7–16 |
| Fueras de lugar | 3.0 (2.9) · 1–5 | 1.7 (1.7) · 0–4 | 1.3 (1.3) · 0–3 | 1.3 (1.6) · 0–3 | 1.6 · 0–3 |
| Saques de meta | 14.7 (14.6) · 9–21 | 5.9 (5.9) · 2–10 | 8.8 (8.7) · 4–14 | 6.6 (6.8) · 3–10 | 8.1 · 4–13 |
| Saques de banda | 32.8 (32.9) · 23–43 | 17.3 (17.3) · 10–25 | 15.5 (15.5) · 9–22 | 14.6 (17.2) · 9–21 | 18.1 · 12–25 |
| Atajadas del portero | — | 3.1 · 1–6 | 4.0 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 1.er tiempo Más 0.5 | 1.25 | 78 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Favorito gana en partido trabado (29 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.38 | 70 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.25 | 76 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners Más 7.0 | 1.27 | 82 % | 74 % | Partido abierto (ambos marcan y 3+ goles) (76 %) | Favorito gana en partido trabado (69 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.33 | 76 % | 74 % | Expulsión antes del 70′ (88 %) | Favorito golpea temprano y gana (71 %) | Alta probabilidad |
| Faltas | Faltas Más 19.5 | 1.75 | 58 % | 58 % | Expulsión antes del 70′ (62 %) | Favorito gana en partido trabado (57 %) | Justa |
| Remates | Remates FK Bodo/Glimt Más 9.5 | 1.30 | 74 % | 78 % | Sorpresa: gana el no favorito (78 %) | Favorito gana en partido trabado (55 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Más 8.5 | 1.34 | 72 % | 74 % | Partido abierto (ambos marcan y 3+ goles) (85 %) | Favorito gana en partido trabado (48 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar RC Lens Menos 2.5 | 1.26 | 77 % | 76 % | Favorito golpea temprano y gana (80 %) | Sorpresa: gana el no favorito (76 %) | Alta probabilidad |
| Saques de meta | Saques de meta RC Lens Menos 7.5 | 1.28 | 74 % | 70 % | Sorpresa: gana el no favorito (80 %) | Favorito golpea temprano y gana (65 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda 1.er tiempo Menos 17.5 | 1.72 | 65 % | 65 % | Favorito gana en partido trabado (67 %) | Expulsión antes del 70′ (65 %) | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Jugadores | Souleymane Sagnan anota o asiste | 9.50 | 11 % | 6 % | Partido abierto (ambos marcan y 3+ goles) (17 %) | Empate (6 %) | Justa |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.27 | 82 % | 80 % | 81 % | +0 pts | +4 % | 74 % | +0.9 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tiros al arco RC Lens Menos 7.5 | 1.25 | 78 % | 78 % | 77 % | +1 pts | -3 % | 65 % | +0.7 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 1.er tiempo Más 0.5 | 1.25 | 78 % | 78 % | 78 % | -1 pts | -3 % | 78 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 77 % | 75 % | 78 % | -0 pts | +10 % | 68 % | +0.8 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners 2.º tiempo Más 3.5 | 1.28 | 77 % | 76 % | 77 % | +1 pts | -1 % | 78 % | +0.8 | 1.33 | Favorito gana en partido trabado | Alta probabilidad |
| Fueras de lugar RC Lens Menos 2.5 | 1.26 | 77 % | 77 % | 76 % | +1 pts | -3 % | 76 % | +0.6 | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles FK Bodo/Glimt Menos 2.5 | 1.27 | 77 % | 76 % | 76 % | +1 pts | -3 % | 77 % | +0.7 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Menos 12.0 | 1.32 | 76 % | 77 % | 77 % | -1 pts | +1 % | 68 % | +0.6 | 1.35 | Empate | Alta probabilidad · asiática: devuelve 8 % |
| No hay empate | 1.25 | 76 % | 76 % | 75 % | +1 pts | -5 % | 76 % | — | 1.35 | Empate | Alta probabilidad · ★ enfoque a favor |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 76 % | -0 pts | +6 % | 64 % | +0.7 | 1.35 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Ambos 1+ tarjetas: Sí | 1.33 | 76 % | 73 % | 74 % | +2 pts | +1 % | 74 % | — | 1.36 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Más 7.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -4 % | 76 % | +0.7 | 1.36 | Favorito gana en partido trabado | Alta probabilidad |
| Remates Menos 32.5 | 1.27 | 76 % | 76 % | 74 % | +1 pts | -4 % | 69 % | +0.6 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners RC Lens Más 3.5 | 1.26 | 75 % | 77 % | 75 % | +0 pts | -6 % | 74 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates RC Lens Menos 19.5 | 1.29 | 74 % | 75 % | 72 % | +2 pts | -4 % | 69 % | +0.5 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco Menos 12.5 | 1.30 | 74 % | 74 % | 74 % | +1 pts | -3 % | 64 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles RC Lens Menos 2.5 | 1.31 | 74 % | 74 % | 74 % | +0 pts | -3 % | 74 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Saques de meta RC Lens Menos 7.5 | 1.28 | 74 % | 76 % | 75 % | -1 pts | -6 % | 70 % | +0.5 | 1.40 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Remates FK Bodo/Glimt Más 9.5 | 1.30 | 74 % | 74 % | 73 % | +1 pts | -4 % | 78 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad |
| Goles 1.er tiempo Más 0.75 | 1.33 | 74 % | 74 % | 74 % | -1 pts | -2 % | 74 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 16 % · ★ enfoque a favor |
| Goles Menos 4.5 | 1.34 | 73 % | 73 % | 73 % | +0 pts | -2 % | 73 % | +0.6 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Saques de meta FK Bodo/Glimt Más 6.5 | 1.28 | 73 % | 76 % | 72 % | +0 pts | -7 % | 70 % | +0.6 | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas FK Bodo/Glimt Menos 2.5 | 1.30 | 72 % | 74 % | 75 % | -3 pts | -6 % | 76 % | +0.5 | 1.42 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta FK Bodo/Glimt Menos 10.5 | 1.29 | 72 % | 75 % | 73 % | -1 pts | -7 % | 66 % | +0.4 | 1.43 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Más 8.5 | 1.34 | 72 % | 72 % | 71 % | +0 pts | -4 % | 74 % | +0.6 | 1.44 | Favorito gana en partido trabado | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 4.0 | 2.85 | 41 % | 39 % | 41 % | +1 pts | +18 % | 33 % | -0.2 | 2.53 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Menos 5.0 | 1.87 | 62 % | 59 % | 61 % | +0 pts | +15 % | 52 % | +0.3 | 1.68 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Saques de banda 1.er tiempo Menos 17.5 | 1.72 | 65 % | 55 % | 64 % | +1 pts | +13 % | 65 % | +0.6 | 1.58 | Expulsión antes del 70′ | Alta probabilidad · Valor · ⚠ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 3.0 | 4.90 | 22 % | 22 % | 22 % | +0 pts | +10 % | 18 % | -0.7 | 4.88 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 6.0 | 1.42 | 77 % | 75 % | 78 % | -0 pts | +10 % | 68 % | +0.8 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Más 10.0 | 2.35 | 45 % | 45 % | 45 % | +1 pts | +6 % | 41 % | -0.0 | 2.31 | Favorito gana en partido trabado | Valor · asiática: devuelve 12 % |
| Córners Más 9.0 | 1.82 | 58 % | 58 % | 58 % | +0 pts | +6 % | 53 % | +0.3 | 1.77 | Favorito gana en partido trabado | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 3.0 | 1.39 | 76 % | 77 % | 76 % | -0 pts | +6 % | 64 % | +0.7 | 1.35 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Más 4.0 | 1.87 | 56 % | 59 % | 57 % | -1 pts | +5 % | 46 % | +0.2 | 1.84 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners Más 8.0 | 1.47 | 71 % | 70 % | 71 % | +0 pts | +4 % | 64 % | +0.6 | 1.45 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 10.0 | 1.93 | 54 % | 55 % | 55 % | -1 pts | +4 % | 46 % | +0.0 | 1.92 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.19 | 88 % | 85 % | 88 % | -0 pts | +4 % | 80 % | +1.2 | 1.18 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 8 % |
| Córners Más 7.0 | 1.27 | 82 % | 80 % | 81 % | +0 pts | +4 % | 74 % | +0.9 | 1.26 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 2.0 | 1.15 | 90 % | 89 % | 90 % | +0 pts | +3 % | 80 % | +1.1 | 1.14 | Empate | Alta probabilidad · Valor · asiática: devuelve 12 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners 1.er tiempo Menos 4.0 2.5 % de la banca; Córners 1.er tiempo Menos 5.0 4.4 % de la banca; Saques de banda 1.er tiempo Menos 17.5 4.4 % de la banca; Córners 1.er tiempo Menos 3.0 0.7 % de la banca; Córners 1.er tiempo Menos 6.0 5.9 % de la banca; Córners Más 10.0 1.2 % de la banca; Córners Más 9.0 1.9 % de la banca; Córners 1.er tiempo Más 3.0 3.8 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Más 2.5 + Ambos 1+ tarjetas: Sí + Córners Menos 15.5 | 62 % | 64 % | 58 % | 1.61 | 1.66 | 1.21 | 8 % | Expulsión antes del 70′ | 59 % |
| Tarjetas Más 2.5 + Ambos 1+ tarjetas: Sí + Goles 1.er tiempo Menos 3.5 | 61 % | 63 % | 57 % | 1.63 | 1.68 | 1.22 | 8 % | Expulsión antes del 70′ | 57 % |
| Saques de banda 1.er tiempo Menos 17.5 + Córners Menos 15.5 | 62 % | 71 % | 58 % | 1.60 | 1.65 | 1.0 | 7 % | Favorito gana en partido trabado | 62 % |
| ↳ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Córners 1.er tiempo Menos 8.5 + Goles FK Bodo/Glimt Menos 3.5 + Tarjetas 1.er tiempo Más 0.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.0 | 7 % | Expulsión antes del 70′ | 52 % |
| Saques de banda 1.er tiempo Menos 17.5 + Goles 1.er tiempo Menos 3.5 | 61 % | 70 % | 56 % | 1.64 | 1.68 | 1.0 | 7 % | Favorito gana en partido trabado | 58 % |
| ↳ Revisar: la simulación sin contexto se aleja 19 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |  |  |  |  |  |  |  |  |  |
| Goles Menos 5.5 + Tarjetas 1.er tiempo Más 0.5 | 61 % | 62 % | 57 % | 1.64 | 1.69 | 1.0 | 6 % | Expulsión antes del 70′ | 53 % |
| Tarjetas RC Lens Más 0.5 + Goles 2.º tiempo Menos 2.5 | 61 % | 62 % | 56 % | 1.65 | 1.70 | 1.0 | 6 % | Empate | 45 % |
| Hándicap RC Lens +2 + Goles 2.º tiempo Menos 2.5 | 59 % | 60 % | 55 % | 1.70 | 1.75 | 1.02 | 6 % | Empate | 40 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.