# FK Jablonec - Bohemios 1905
República Checa 1. liga · 2026-12-13 09:00

**Tipo de partido:** Favorito leve · medio · caliente · **Favorito:** FK Jablonec · primer gol: local 55 %, visitante 38 %, nadie 7 % · gol del favorito antes del 35′: 35 %

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Goles del partido | ➖ neutro | ni muchos ni pocos goles esperados |
| Resultado / hándicap | ➖ neutro | FK Jablonec favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro sin dato |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 28 % |
| Sorpresa: gana el no favorito | 22 % |
| Empate | 18 % |
| Favorito golpea temprano y gana | 11 % |
| Favorito gana en partido trabado | 11 % |
| Expulsión antes del 70′ | 9 % |

## Lo que cambió el contexto
- Árbitro con promedio pero sin media de la liga (ni en la ficha ni en el prior): tarjetas en neutro.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.60 | 15.3 | 4.9 | 5.2 | 12.2 | 1.7 |
| visitante | 1.11 | 11.4 | 3.7 | 5.2 | 14.5 | 2.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.7 (2.7) · 1–5 | 1.6 (1.6) · 0–3 | 1.1 (1.1) · 0–2 | 1.2 (1.2) · 0–3 | 1.5 (1.6) · 0–3 |
| Córners | 10.3 (10.4) · 6–15 | 5.1 · 2–9 | 5.2 · 2–9 | 4.6 (5.0) · 2–8 | 5.7 (5.4) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 4.1 (4.1) · 1–7 | 1.7 (1.7) · 0–3 | 2.4 (2.4) · 1–4 | 1.4 (1.5) · 0–3 | 2.7 · 1–5 |
| Remates | 26.9 (26.7) · 20–34 | 15.4 (15.3) · 9–22 | 11.5 (11.4) · 7–17 | 12.0 · 8–17 | 14.8 · 10–20 |
| Tiros al arco | 8.6 (8.6) · 5–13 | 4.9 (4.9) · 2–8 | 3.7 (3.7) · 1–6 | 3.9 · 1–6 | 4.8 · 2–8 |
| Faltas | 26.8 (26.7) · 20–34 | 12.2 (12.2) · 8–17 | 14.5 (14.5) · 10–20 | 12.0 · 8–17 | 14.8 · 10–20 |
| Fueras de lugar | 2.9 (2.8) · 1–5 | 1.8 (1.8) · 0–4 | 1.0 (1.0) · 0–2 | 1.3 · 0–3 | 1.6 · 0–3 |
| Saques de meta | 16.0 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.1 · 3–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 12–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.6 · 1–5 | 3.3 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Más 1.5 | 1.29 | 75 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito gana en partido trabado (42 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: No | 2.20 | 43 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Cara |
| Resultado y hándicap | Hándicap Bohemios 1905 +2 | 1.26 | 77 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (29 %) | Alta probabilidad |
| Córners | Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 77 % | Expulsión antes del 70′ (80 %) | Partido abierto (ambos marcan y 3+ goles) (77 %) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Tarjetas | Tarjetas Menos 5.5 | 1.29 | 75 % | 77 % | Favorito golpea temprano y gana (82 %) | Expulsión antes del 70′ (38 %) | Alta probabilidad |
| Faltas | Faltas Bohemios 1905 Menos 14.5 | 1.82 | 52 % | 50 % | Favorito golpea temprano y gana (56 %) | Expulsión antes del 70′ (46 %) | Cara |
| Remates | Remates Bohemios 1905 Menos 13.5 | 1.29 | 73 % | 67 % | Favorito gana en partido trabado (82 %) | Partido abierto (ambos marcan y 3+ goles) (67 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco FK Jablonec Menos 6.5 | 1.25 | 77 % | 63 % | Empate (89 %) | Partido abierto (ambos marcan y 3+ goles) (63 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Más 1.5 | 1.28 | 75 % | 75 % | Favorito gana en partido trabado (76 %) | Expulsión antes del 70′ (74 %) | Alta probabilidad |
| Jugadores | Ladislav Krobot anota o asiste | 3.00 | 31 % | 24 % | Sorpresa: gana el no favorito (53 %) | Favorito golpea temprano y gana (0 %) | Cara |
| Quién saca más | Más corners: Bohemios 1905 | 3.15 | 36 % | 30 % | Favorito golpea temprano y gana (43 %) | Sorpresa: gana el no favorito (30 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 82 % | 85 % | +0 pts | +7 % | 77 % | +1.1 | 1.21 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 13.0 | 1.27 | 80 % | 79 % | 80 % | +0 pts | +2 % | 72 % | +0.8 | 1.28 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 8 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | +0 pts | +5 % | 67 % | +0.7 | 1.29 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Menos 6.5 | 1.26 | 79 % | 77 % | 79 % | +0 pts | -0 % | 77 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco FK Jablonec Menos 6.5 | 1.25 | 77 % | 78 % | 77 % | +0 pts | -4 % | 63 % | +0.7 | 1.34 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Hándicap Bohemios 1905 +2 | 1.26 | 77 % | 77 % | 77 % | +0 pts | -3 % | 77 % | — | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Ambos 1+ tarjetas: Sí | 1.28 | 77 % | 76 % | 77 % | +0 pts | -2 % | 75 % | — | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 12.5 | 1.27 | 76 % | 76 % | 76 % | +0 pts | -4 % | 74 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| FK Jablonec o empate | 1.27 | 76 % | 77 % | 76 % | +0 pts | -4 % | 76 % | — | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +3 % | 67 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Hándicap FK Jablonec +1 | 1.27 | 76 % | 77 % | 76 % | +0 pts | -4 % | 76 % | — | 1.36 | Sorpresa: gana el no favorito | Alta probabilidad |
| Tarjetas Menos 5.5 | 1.29 | 75 % | 75 % | 75 % | +0 pts | -3 % | 77 % | +0.6 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Fueras de lugar Más 1.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 75 % | +0.7 | 1.37 | Expulsión antes del 70′ | Alta probabilidad |
| Goles Más 1.5 | 1.29 | 75 % | 76 % | 75 % | +0 pts | -3 % | 75 % | +0.7 | 1.37 | Favorito gana en partido trabado | Alta probabilidad |
| Tiros al arco Más 6.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 58 % | +0.7 | 1.37 | Empate | Alta probabilidad |
| Tiros al arco Menos 10.5 | 1.29 | 75 % | 75 % | 75 % | +0 pts | -4 % | 57 % | +0.6 | 1.38 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Más 2.5 | 1.30 | 74 % | 74 % | 74 % | +0 pts | -3 % | 71 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Fueras de lugar FK Jablonec Menos 2.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -5 % | 71 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 73 % | 70 % | 73 % | +0 pts | +12 % | 64 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Remates Bohemios 1905 Menos 13.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 67 % | +0.5 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Remates FK Jablonec Más 12.5 | 1.28 | 73 % | 76 % | 73 % | +0 pts | -7 % | 67 % | +0.6 | 1.41 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Bohemios 1905 Menos 1.5 | 1.32 | 73 % | 73 % | 73 % | +0 pts | -4 % | 73 % | +0.4 | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Córners Menos 12.0 | 1.45 | 72 % | 71 % | 72 % | +0 pts | +4 % | 62 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| No hay empate | 1.34 | 71 % | 70 % | 71 % | +0 pts | -4 % | 72 % | — | 1.44 | Empate | Alta probabilidad |
| Remates Más 23.5 | 1.34 | 71 % | 72 % | 71 % | +0 pts | -4 % | 62 % | +0.6 | 1.44 | Empate | Alta probabilidad |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jan Vondra anota o asiste | 10.50 | 12 % | 8 % | 12 % | +0 pts | +27 % | 8 % | — | 9.90 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.30 | 36 % | 33 % | 36 % | +0 pts | +19 % | 30 % | -0.3 | 2.94 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 19 % |
| Peter Kareem anota o asiste | 6.70 | 17 % | 13 % | 17 % | +0 pts | +17 % | 11 % | — | 6.49 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Denis Vala anota o asiste | 7.30 | 16 % | 12 % | 16 % | +0 pts | +17 % | 11 % | — | 7.16 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 5.0 | 2.07 | 56 % | 53 % | 56 % | +0 pts | +17 % | 48 % | +0.2 | 1.84 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| David Lischka anota o asiste | 7.80 | 15 % | 11 % | 15 % | +0 pts | +16 % | 10 % | — | 7.77 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| David Heidenreich anota o asiste | 6.90 | 17 % | 13 % | 17 % | +0 pts | +15 % | 12 % | — | 6.84 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Nemanja Tekijaski anota o asiste | 6.60 | 17 % | 13 % | 17 % | +0 pts | +15 % | 8 % | — | 6.50 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Dusan Pavlovic anota o asiste | 6.60 | 17 % | 13 % | 17 % | +0 pts | +14 % | 8 % | — | 6.52 | Empate | Valor frágil (depende de un guion) |
| Córners Bohemios 1905 Más 6.5 | 4.90 | 23 % | 19 % | 23 % | +0 pts | +14 % | 18 % | -0.5 | 4.69 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Mathews Banda anota o asiste | 6.70 | 17 % | 13 % | 17 % | +0 pts | +14 % | 11 % | — | 6.69 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Más corners: Bohemios 1905 | 3.15 | 36 % | 27 % | 36 % | +0 pts | +13 % | 30 % | — | 2.96 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 18 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners 1.er tiempo Menos 6.0 | 1.53 | 73 % | 70 % | 73 % | +0 pts | +12 % | 64 % | +0.6 | 1.41 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Matej Kadlec anota o asiste | 5.70 | 20 % | 15 % | 20 % | +0 pts | +12 % | 14 % | — | 5.68 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners Bohemios 1905 Más 5.5 | 3.10 | 35 % | 30 % | 35 % | +0 pts | +10 % | 30 % | -0.1 | 3.00 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Menos 10.0 | 2.25 | 48 % | 47 % | 48 % | +0 pts | +7 % | 40 % | -0.1 | 2.19 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Menos 7.0 | 1.26 | 85 % | 82 % | 85 % | +0 pts | +7 % | 77 % | +1.1 | 1.21 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 11.0 | 1.75 | 60 % | 60 % | 60 % | +0 pts | +6 % | 51 % | +0.2 | 1.71 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 4.0 | 1.70 | 62 % | 65 % | 62 % | +0 pts | +5 % | 50 % | +0.3 | 1.67 | Favorito gana en partido trabado | Valor · asiática: devuelve 19 % |
| Córners 1.er tiempo Más 3.0 | 1.31 | 80 % | 81 % | 80 % | +0 pts | +5 % | 67 % | +0.7 | 1.29 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners Más 10.0 | 2.02 | 52 % | 52 % | 52 % | +0 pts | +4 % | 46 % | +0.1 | 2.02 | Expulsión antes del 70′ | Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.45 | 72 % | 71 % | 72 % | +0 pts | +4 % | 62 % | +0.5 | 1.44 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 10 % |
| Córners Más 8.0 | 1.36 | 76 % | 76 % | 76 % | +0 pts | +3 % | 67 % | +0.7 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Jan Vondra anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Peter Kareem anota o asiste 0.7 % de la banca; Denis Vala anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 5.0 3.9 % de la banca; David Lischka anota o asiste 0.6 % de la banca; David Heidenreich anota o asiste 0.6 % de la banca; Nemanja Tekijaski anota o asiste 0.7 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5 | empate 2,90–3,20 (señal de pocos goles) | Goles Menos 2.5 | 18423 partidos: acierto 59.9 % contra 59.5 % del precio; ROI -3.9 % ± 1.1 (con la mejor cuota -0.3 %) |
| Ingeniero Analista #420 | empate ≤3,40, ambos ≥2,00, nadie con 2 victorias seguidas | Empate | 48947 partidos: acierto 29.9 % contra 29.2 % del precio; ROI -5.0 % ± 1.3 (con la mejor cuota -0.1 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Goles 1.er tiempo Más 0.5 + Tiros al arco Más 4.5 + Fueras de lugar Más 0.5 | 61 % | 62 % | 57 % | 1.63 | 1.68 | 1.03 | 6 % | Favorito golpea temprano y gana | 39 % |
| Goles 1.er tiempo Más 0.5 + Tiros al arco Más 4.5 + Córners Menos 15.5 | 61 % | 62 % | 57 % | 1.64 | 1.69 | 1.03 | 6 % | Favorito golpea temprano y gana | 39 % |
| Córners 1.er tiempo Menos 5.5 + Tiros al arco FK Jablonec Menos 8.5 | 61 % | 64 % | 57 % | 1.63 | 1.68 | 1.01 | 6 % | Empate | 56 % |
| Goles 2.º tiempo Menos 2.5 + Tarjetas Menos 6.5 + Fueras de lugar Bohemios 1905 Menos 2.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 0.99 | 6 % | Empate | 48 % |
| Goles 2.º tiempo Menos 2.5 + Córners 2.º tiempo Más 2.5 + Tarjetas Menos 6.5 | 62 % | 63 % | 58 % | 1.61 | 1.65 | 0.99 | 7 % | Empate | 48 % |
| Córners Bohemios 1905 Más 3.5 + Fueras de lugar Más 0.5 | 62 % | 65 % | 57 % | 1.62 | 1.67 | 1.0 | 8 % | Favorito golpea temprano y gana | 57 % |
| Córners Bohemios 1905 Más 3.5 + Tiros al arco FK Jablonec Menos 8.5 | 62 % | 65 % | 57 % | 1.62 | 1.67 | 1.0 | 8 % | Favorito golpea temprano y gana | 60 % |
| Córners 1.er tiempo Menos 5.5 + Goles FK Jablonec Menos 3.5 + Hándicap Bohemios 1905 +3 | 58 % | 61 % | 54 % | 1.72 | 1.77 | 1.05 | 8 % | Empate | 54 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.