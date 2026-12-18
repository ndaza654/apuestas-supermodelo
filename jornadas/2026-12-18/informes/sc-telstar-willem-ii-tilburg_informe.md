# SC Telstar - Willem II Tilburg
Países Bajos Eredivisie · 2026-12-18 14:00

**Tipo de partido:** Favorito leve · abierto · limpio · **Favorito:** SC Telstar · primer gol: local 61 %, visitante 35 %, nadie 4 % · gol del favorito antes del 35′: 40 %

**Base de la liga:** Países Bajos Eredivisie · 3.14 goles/partido, Más 2.5 61 %, ambos marcan 57 % · córners 10.4 · tarjetas (amarilla 1, roja 2) 3.3 (1257 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 17 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | SC Telstar favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | los dos se juegan algo importante |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 34 % |
| Sorpresa: gana el no favorito | 20 % |
| Empate | 14 % |
| Favorito golpea temprano y gana | 13 % |
| Favorito gana en partido trabado | 12 % |
| Expulsión antes del 70′ | 7 % |

## Lo que cambió el contexto
- Árbitro Bos A.: 3.0 tarjetas/partido contra 3.29 de la liga (prior de la liga (Países Bajos Eredivisie)) en 125 partidos → tarjetas ×0.96 (encogido por muestra).
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.87 | 16.9 | 5.6 | 5.3 | 9.9 | 1.2 |
| visitante | 1.16 | 11.0 | 3.9 | 5.3 | 10.4 | 1.8 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.0 (3.0) · 1–5 | 1.9 (1.9) · 0–4 | 1.1 (1.2) · 0–3 | 1.3 (1.3) · 0–3 | 1.7 (1.7) · 0–3 |
| Córners | 10.7 (10.7) · 6–15 | 5.4 · 2–9 | 5.3 · 2–9 | 4.7 (5.2) · 2–8 | 6.0 (5.6) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.0 (3.1) · 1–6 | 1.2 (1.3) · 0–3 | 1.8 (1.9) · 0–4 | 1.0 (1.0) · 0–2 | 2.0 · 0–4 |
| Remates | 27.8 (27.7) · 20–36 | 16.9 (16.9) · 11–24 | 10.8 (11.0) · 6–16 | 12.3 · 8–17 | 15.5 · 10–21 |
| Tiros al arco | 9.4 (9.4) · 5–13 | 5.6 (5.6) · 2–9 | 3.8 (3.9) · 1–7 | 4.2 · 2–7 | 5.2 · 2–8 |
| Faltas | 20.4 · 15–26 | 9.9 · 6–14 | 10.5 · 6–15 | 9.2 · 5–13 | 11.2 · 7–16 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 8.0 · 4–13 | 7.2 · 3–11 | 8.8 · 5–13 |
| Saques de banda | 40.1 · 29–52 | 20.2 · 13–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.3 · 15–30 |
| Atajadas del portero | — | 2.6 · 1–5 | 3.7 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles 2.º tiempo Menos 2.5 | 1.30 | 76 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.60 | 60 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa · ★ enfoque a favor |
| Resultado y hándicap | No hay empate | 1.25 | 78 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.30 | 83 % | 76 % | Favorito golpea temprano y gana (78 %) | Partido abierto (ambos marcan y 3+ goles) (76 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Menos 4.5 | 1.25 | 80 % | 82 % | Favorito golpea temprano y gana (87 %) | Expulsión antes del 70′ (38 %) | Alta probabilidad |
| Remates | Remates SC Telstar Más 13.5 | 1.25 | 76 % | 69 % | Partido abierto (ambos marcan y 3+ goles) (83 %) | Favorito golpea temprano y gana (69 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Menos 11.5 | 1.27 | 76 % | 62 % | Empate (90 %) | Partido abierto (ambos marcan y 3+ goles) (62 %) | Alta probabilidad |
| Jugadores | Noach Shenkman anota o asiste | 2.47 | 38 % | 20 % | Partido abierto (ambos marcan y 3+ goles) (54 %) | Empate (20 %) | Cara |
| Quién saca más | Más corners: Willem II Tilburg | 3.70 | 33 % | 27 % | Favorito golpea temprano y gana (40 %) | Sorpresa: gana el no favorito (27 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.30 | 83 % | 80 % | 83 % | +1 pts | +8 % | 76 % | +1.0 | 1.23 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners 1.er tiempo Más 3.0 | 1.27 | 81 % | 82 % | 82 % | -1 pts | +3 % | 66 % | +0.8 | 1.27 | Empate | Alta probabilidad · asiática: devuelve 15 % |
| Tarjetas Menos 4.5 | 1.25 | 80 % | 78 % | 78 % | +2 pts | -0 % | 82 % | +0.8 | 1.29 | Expulsión antes del 70′ | Alta probabilidad |
| Córners Más 8.0 | 1.31 | 79 % | 78 % | 79 % | +1 pts | +4 % | 67 % | +0.8 | 1.30 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Ambos 2+ tarjetas: No | 1.28 | 78 % | 76 % | 76 % | +2 pts | -0 % | 79 % | — | 1.32 | Expulsión antes del 70′ | Alta probabilidad |
| No hay empate | 1.25 | 78 % | 76 % | 75 % | +2 pts | -3 % | 78 % | — | 1.33 | Empate | Alta probabilidad |
| Hándicap SC Telstar +1 | 1.25 | 77 % | 78 % | 79 % | -1 pts | -3 % | 77 % | — | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| SC Telstar o empate | 1.25 | 77 % | 78 % | 79 % | -1 pts | -3 % | 77 % | — | 1.33 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 1.er tiempo Menos 6.5 | 1.30 | 77 % | 74 % | 77 % | +0 pts | +0 % | 76 % | +0.8 | 1.33 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Menos 13.0 | 1.32 | 77 % | 77 % | 77 % | -0 pts | +2 % | 69 % | +0.7 | 1.34 | Empate | Alta probabilidad · asiática: devuelve 8 % |
| Tiros al arco Menos 11.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -3 % | 62 % | +0.7 | 1.35 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates SC Telstar Más 13.5 | 1.25 | 76 % | 78 % | 75 % | +1 pts | -5 % | 69 % | +0.7 | 1.35 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.30 | 76 % | 75 % | 76 % | -0 pts | -2 % | 76 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates Menos 31.5 | 1.25 | 75 % | 78 % | 76 % | -1 pts | -6 % | 66 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates Willem II Tilburg Más 8.5 | 1.27 | 74 % | 76 % | 74 % | -0 pts | -6 % | 67 % | +0.6 | 1.40 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Córners Más 8.5 | 1.31 | 73 % | 74 % | 73 % | +1 pts | -4 % | 68 % | +0.6 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates SC Telstar Menos 19.5 | 1.27 | 73 % | 76 % | 74 % | -1 pts | -7 % | 67 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Más 0.5 | 1.34 | 73 % | 72 % | 73 % | +0 pts | -2 % | 73 % | +0.7 | 1.41 | Favorito gana en partido trabado | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 12.5 | 1.32 | 72 % | 73 % | 72 % | -0 pts | -5 % | 70 % | +0.5 | 1.43 | Empate | Alta probabilidad |
| Goles SC Telstar Menos 2.5 | 1.35 | 72 % | 71 % | 72 % | +0 pts | -3 % | 72 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners 1.er tiempo Más 3.5 | 1.27 | 72 % | 76 % | 73 % | -1 pts | -9 % | 69 % | +0.5 | 1.44 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Isaiah Ahmed remates 1+ | 1.25 | 71 % | 71 % | 71 % | +0 pts | -11 % | 69 % | — | 1.44 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Hándicap SC Telstar +0 | 1.38 | 71 % | 71 % | 72 % | -1 pts | -2 % | 71 % | — | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · asiática: devuelve 23 % |
| Marvin Peersman remates 1+ | 1.25 | 71 % | 71 % | 71 % | +0 pts | -11 % | 70 % | — | 1.45 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 71 % | 67 % | 71 % | +0 pts | +14 % | 62 % | +0.6 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 13 % |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Abdelraffie Benzzine anota o asiste | 9.50 | 13 % | 9 % | 13 % | +0 pts | +27 % | 6 % | — | 8.83 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Feliciano de Ruijter anota o asiste | 8.50 | 15 % | 10 % | 14 % | +0 pts | +25 % | 0 % | — | 7.87 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Willem II Tilburg Más 6.5 | 5.20 | 24 % | 18 % | 24 % | +0 pts | +25 % | 19 % | -0.4 | 4.56 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Willem II Tilburg Más 7.5 | 8.00 | 16 % | 12 % | 16 % | -0 pts | +25 % | 12 % | -0.8 | 7.37 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Yamano Olfers anota o asiste | 9.50 | 13 % | 9 % | 13 % | -0 pts | +24 % | 5 % | — | 9.05 | Empate | Valor frágil (depende de un guion) |
| Más corners: Willem II Tilburg | 3.70 | 33 % | 22 % | 33 % | +0 pts | +22 % | 27 % | — | 3.23 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 4.0 | 3.55 | 34 % | 31 % | 33 % | +1 pts | +21 % | 28 % | -0.3 | 3.11 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Maxim Dekker anota o asiste | 9.25 | 13 % | 9 % | 13 % | +0 pts | +21 % | 0 % | — | 9.02 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 5.0 | 2.20 | 54 % | 50 % | 53 % | +0 pts | +18 % | 45 % | +0.1 | 1.93 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners Willem II Tilburg Más 5.5 | 3.30 | 36 % | 28 % | 35 % | +0 pts | +18 % | 31 % | -0.1 | 2.97 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Amine Et Taibi anota o asiste | 6.60 | 17 % | 13 % | 17 % | +1 pts | +15 % | 0 % | — | 6.50 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 6.0 | 1.60 | 71 % | 67 % | 71 % | +0 pts | +14 % | 62 % | +0.6 | 1.45 | Sorpresa: gana el no favorito | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Menos 3.0 | 6.20 | 18 % | 17 % | 17 % | +1 pts | +14 % | 15 % | -0.8 | 6.12 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 15 % |
| Alessandro Ciranni anota o asiste | 6.60 | 17 % | 13 % | 17 % | +0 pts | +13 % | 0 % | — | 6.58 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Willem II Tilburg Más 4.5 | 2.20 | 50 % | 42 % | 50 % | +0 pts | +10 % | 44 % | +0.3 | 2.08 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.30 | 83 % | 80 % | 83 % | +1 pts | +8 % | 76 % | +1.0 | 1.23 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.42 | 44 % | 43 % | 44 % | -0 pts | +5 % | 37 % | -0.2 | 2.40 | Empate | Valor · asiática: devuelve 11 % |
| Córners Menos 11.0 | 1.87 | 56 % | 56 % | 56 % | -0 pts | +5 % | 48 % | +0.1 | 1.85 | Empate | Valor · asiática: devuelve 11 % |
| Córners Más 10.0 | 1.87 | 56 % | 56 % | 56 % | +0 pts | +4 % | 44 % | +0.2 | 1.86 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners Más 9.0 | 1.52 | 68 % | 68 % | 68 % | +0 pts | +4 % | 56 % | +0.5 | 1.51 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.31 | 79 % | 78 % | 79 % | +1 pts | +4 % | 67 % | +0.8 | 1.30 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Más 4.0 | 1.62 | 64 % | 67 % | 65 % | -1 pts | +4 % | 50 % | +0.3 | 1.61 | Empate | Valor · asiática: devuelve 18 % |
| Córners Menos 12.0 | 1.53 | 68 % | 67 % | 68 % | -0 pts | +4 % | 59 % | +0.4 | 1.52 | Empate | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 8.0 | 1.14 | 91 % | 88 % | 90 % | +0 pts | +4 % | 85 % | +1.5 | 1.13 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 6 % |

Kelly ¼ (dato informativo, no una orden de stake): Abdelraffie Benzzine anota o asiste 0.8 % de la banca; Feliciano de Ruijter anota o asiste 0.8 % de la banca; Córners Willem II Tilburg Más 6.5 1.5 % de la banca; Córners Willem II Tilburg Más 7.5 0.9 % de la banca; Yamano Olfers anota o asiste 0.7 % de la banca; Más corners: Willem II Tilburg 2.0 % de la banca; Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Maxim Dekker anota o asiste 0.6 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Goles Más 0.5 + Tarjetas Menos 3.5 + Ambos 2+ tarjetas: No | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.28 | 8 % | Favorito golpea temprano y gana | 47 % |
| Tarjetas Menos 3.5 + Ambos 2+ tarjetas: No + Goles 1.er tiempo Menos 3.5 | 61 % | 61 % | 57 % | 1.63 | 1.68 | 1.28 | 9 % | Favorito golpea temprano y gana | 61 % |
| Goles 2.º tiempo Menos 2.5 + Tiros al arco Willem II Tilburg Menos 7.5 + Remates Willem II Tilburg Menos 13.5 | 61 % | 61 % | 57 % | 1.64 | 1.69 | 1.07 | 7 % | Empate | 41 % |
| Goles Más 0.5 + No hay empate + Remates Willem II Tilburg Menos 13.5 | 62 % | 60 % | 58 % | 1.62 | 1.67 | 1.05 | 9 % | Favorito gana en partido trabado | 0 % |
| Córners 2.º tiempo Más 4.5 + Tiros al arco SC Telstar Más 2.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 6 % | Partido abierto (ambos marcan y 3+ goles) | 56 % |
| Córners 2.º tiempo Más 4.5 + Goles SC Telstar Menos 4.5 + Hándicap Willem II Tilburg +3 | 60 % | 62 % | 55 % | 1.67 | 1.72 | 1.03 | 8 % | Empate | 38 % |
| Tarjetas SC Telstar Menos 1.5 + Tiros al arco SC Telstar Más 2.5 | 61 % | 60 % | 56 % | 1.65 | 1.69 | 1.01 | 6 % | Favorito golpea temprano y gana | 56 % |
| Córners 1.er tiempo Menos 5.5 + Goles SC Telstar Menos 4.5 | 61 % | 65 % | 56 % | 1.63 | 1.68 | 1.0 | 6 % | Empate | 59 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.