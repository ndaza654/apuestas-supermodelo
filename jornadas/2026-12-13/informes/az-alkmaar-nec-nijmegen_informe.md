# AZ Alkmaar - NEC Nijmegen
Países Bajos Eredivisie · 2026-12-13 10:45

**Tipo de partido:** Favorito leve · abierto · limpio · **Favorito:** AZ Alkmaar · primer gol: local 63 %, visitante 33 %, nadie 3 % · gol del favorito antes del 35′: 45 %

**Base de la liga:** Países Bajos Eredivisie · 3.14 goles/partido, Más 2.5 61 %, ambos marcan 57 % · córners 10.4 · tarjetas (amarilla 1, roja 2) 3.3 (1257 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Ambos marcan.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Ambos marcan | ✅ favorece | los dos tienen producción para marcar |
| Resultado / hándicap | ➖ neutro | AZ Alkmaar favorito leve: el precio ya lo recoge |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Tarjetas y faltas | ➖ neutro | árbitro cerca de la media y sin otros factores de fricción |
| Líneas de jugador | ➖ neutro | se pueden mirar con la alineación de la ficha |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 42 % |
| Sorpresa: gana el no favorito | 17 % |
| Favorito golpea temprano y gana | 13 % |
| Empate | 12 % |
| Favorito gana en partido trabado | 9 % |
| Expulsión antes del 70′ | 7 % |

## Lo que cambió el contexto
- Árbitro Makkelie D.: 2.85 tarjetas/partido contra 3.29 de la liga (prior de la liga (Países Bajos Eredivisie)) en 200 partidos → tarjetas ×0.94 (encogido por muestra).
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.20 | 15.6 | 6.0 | 5.1 | 9.9 | 1.1 |
| visitante | 1.26 | 11.5 | 3.5 | 5.1 | 10.4 | 1.5 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.4 (3.5) · 1–6 | 2.2 (2.2) · 1–4 | 1.2 (1.3) · 0–3 | 1.6 (1.5) · 0–3 | 1.9 (1.9) · 0–4 |
| Córners | 10.2 (10.2) · 6–15 | 5.1 · 2–9 | 5.1 · 2–9 | 4.6 (4.9) · 2–7 | 5.6 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 2.6 (2.7) · 1–5 | 1.1 (1.1) · 0–2 | 1.5 (1.6) · 0–3 | 0.9 (0.9) · 0–2 | 1.7 · 0–4 |
| Remates | 27.1 (27.0) · 20–35 | 15.6 (15.6) · 10–22 | 11.6 (11.5) · 7–17 | 12.2 · 8–17 | 14.9 · 10–20 |
| Tiros al arco | 9.4 (9.4) · 5–14 | 5.9 (6.0) · 3–9 | 3.5 (3.5) · 1–6 | 4.2 · 2–7 | 5.1 · 2–8 |
| Faltas | 20.2 · 15–26 | 9.9 · 6–14 | 10.4 · 6–15 | 9.1 · 5–13 | 11.2 · 7–16 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.9 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.1 · 10–23 | 8.1 · 4–13 | 8.0 · 4–13 | 7.2 · 4–11 | 8.9 · 5–14 |
| Saques de banda | 40.1 · 29–52 | 20.1 · 12–28 | 20.0 · 12–28 | 17.9 · 12–25 | 22.2 · 15–30 |
| Atajadas del portero | — | 2.2 · 0–4 | 3.7 · 1–7 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 4.5 | 1.33 | 74 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (56 %) | Alta probabilidad |
| Ambos marcan | Ambos marcan: Sí | 1.47 | 66 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Alta probabilidad · ★ enfoque a favor |
| Resultado y hándicap | Hándicap NEC Nijmegen +1.75 | 1.39 | 71 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Favorito golpea temprano y gana (18 %) | Alta probabilidad · asiática: devuelve 9 % |
| Córners | Córners NEC Nijmegen Más 2.5 | 1.25 | 79 % | 76 % | Favorito golpea temprano y gana (82 %) | Expulsión antes del 70′ (76 %) | Alta probabilidad |
| Tarjetas | Tarjetas Menos 3.5 | 1.37 | 74 % | 77 % | Favorito golpea temprano y gana (82 %) | Expulsión antes del 70′ (26 %) | Alta probabilidad |
| Remates | Remates AZ Alkmaar Más 12.5 | 1.26 | 75 % | 71 % | Partido abierto (ambos marcan y 3+ goles) (80 %) | Empate (66 %) | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco | Tiros al arco AZ Alkmaar Menos 7.5 | 1.28 | 75 % | 66 % | Empate (91 %) | Partido abierto (ambos marcan y 3+ goles) (66 %) | Alta probabilidad |
| Jugadores | Mateo Chavez anota o asiste | 2.57 | 37 % | 19 % | Partido abierto (ambos marcan y 3+ goles) (48 %) | Empate (16 %) | Cara |
| Quién saca más | Más corners: NEC Nijmegen | 3.50 | 34 % | 26 % | Favorito golpea temprano y gana (40 %) | Sorpresa: gana el no favorito (26 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners NEC Nijmegen Más 2.5 | 1.25 | 79 % | 75 % | 79 % | -0 pts | -1 % | 76 % | +1.0 | 1.30 | Expulsión antes del 70′ | Alta probabilidad |
| Córners 1.er tiempo Más 3.0 | 1.33 | 79 % | 80 % | 79 % | -1 pts | +5 % | 65 % | +0.7 | 1.31 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners 2.º tiempo Más 3.5 | 1.26 | 78 % | 77 % | 78 % | -1 pts | -2 % | 76 % | +0.8 | 1.32 | Expulsión antes del 70′ | Alta probabilidad |
| Tiros al arco Menos 11.5 | 1.27 | 76 % | 76 % | 76 % | -0 pts | -4 % | 64 % | +0.7 | 1.36 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tiros al arco AZ Alkmaar Menos 7.5 | 1.28 | 75 % | 76 % | 75 % | +0 pts | -4 % | 66 % | +0.6 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates AZ Alkmaar Más 12.5 | 1.26 | 75 % | 77 % | 75 % | -0 pts | -6 % | 71 % | +0.6 | 1.38 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Tarjetas Menos 3.5 | 1.37 | 74 % | 70 % | 71 % | +4 pts | +2 % | 77 % | +0.5 | 1.39 | Expulsión antes del 70′ | Alta probabilidad |
| Remates Menos 30.5 | 1.27 | 74 % | 76 % | 75 % | -1 pts | -6 % | 66 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 6.0 | 1.50 | 74 % | 71 % | 74 % | -0 pts | +11 % | 64 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Goles Menos 4.5 | 1.33 | 74 % | 73 % | 73 % | +1 pts | -2 % | 74 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.0 | 1.40 | 74 % | 74 % | 75 % | -1 pts | +3 % | 63 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.40 | 74 % | 73 % | 73 % | +1 pts | +3 % | 66 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Remates Más 23.5 | 1.31 | 73 % | 74 % | 73 % | +0 pts | -4 % | 66 % | +0.6 | 1.40 | Empate | Alta probabilidad |
| Goles 1.er tiempo Menos 2.0 | 1.34 | 73 % | 73 % | 73 % | +0 pts | -2 % | 73 % | +0.4 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 25 % |
| Tiros al arco NEC Nijmegen Menos 4.5 | 1.31 | 73 % | 74 % | 74 % | -1 pts | -5 % | 50 % | +0.5 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Goles NEC Nijmegen Más 0.5 | 1.33 | 72 % | 72 % | 72 % | -0 pts | -4 % | 72 % | +0.7 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad · ★ enfoque a favor |
| Remates NEC Nijmegen Menos 13.5 | 1.31 | 72 % | 74 % | 73 % | -1 pts | -6 % | 66 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Hándicap NEC Nijmegen +1.75 | 1.39 | 71 % | 70 % | 71 % | +0 pts | -1 % | 71 % | — | 1.45 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 9 % |
| Tiros al arco Más 7.5 | 1.34 | 71 % | 72 % | 71 % | -1 pts | -5 % | 62 % | +0.6 | 1.46 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners 2.º tiempo Menos 6.5 | 1.32 | 70 % | 73 % | 70 % | +1 pts | -7 % | 68 % | +0.4 | 1.46 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Goles 2.º tiempo Menos 2.5 | 1.39 | 70 % | 70 % | 70 % | +0 pts | -3 % | 70 % | +0.5 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Remates AZ Alkmaar Menos 17.5 | 1.36 | 70 % | 71 % | 69 % | +1 pts | -5 % | 64 % | +0.4 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Tarjetas Más 1.5 | 1.34 | 70 % | 72 % | 73 % | -3 pts | -6 % | 63 % | +0.6 | 1.48 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Dave Kwakman remates 1+ | 1.28 | 70 % | 70 % | 70 % | +0 pts | -11 % | 70 % | — | 1.48 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Remates NEC Nijmegen Más 9.5 | 1.36 | 69 % | 71 % | 69 % | +0 pts | -6 % | 63 % | +0.5 | 1.48 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners NEC Nijmegen Más 6.5 | 5.70 | 21 % | 16 % | 22 % | -1 pts | +20 % | 17 % | -0.5 | 5.23 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Ahmetcan Kaplan anota o asiste | 9.00 | 13 % | 10 % | 14 % | -0 pts | +19 % | 0 % | — | 8.94 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Más corners: NEC Nijmegen | 3.50 | 34 % | 23 % | 34 % | -0 pts | +18 % | 26 % | — | 3.16 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 22 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Yousri Sbai anota o asiste | 7.50 | 16 % | 12 % | 16 % | -0 pts | +17 % | 0 % | — | 7.32 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 4.0 | 3.15 | 37 % | 35 % | 37 % | +0 pts | +17 % | 31 % | -0.3 | 2.84 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 2.05 | 57 % | 54 % | 57 % | +0 pts | +17 % | 48 % | +0.2 | 1.82 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners NEC Nijmegen Más 5.5 | 3.60 | 32 % | 26 % | 33 % | -1 pts | +16 % | 27 % | -0.2 | 3.30 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 6.0 | 1.50 | 74 % | 71 % | 74 % | -0 pts | +11 % | 64 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners NEC Nijmegen Más 4.5 | 2.35 | 47 % | 40 % | 47 % | -1 pts | +9 % | 41 % | +0.2 | 2.24 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 7.0 | 1.24 | 86 % | 83 % | 85 % | +0 pts | +6 % | 78 % | +1.1 | 1.20 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |
| Córners Menos 10.0 | 2.10 | 50 % | 50 % | 50 % | +1 pts | +6 % | 42 % | -0.1 | 2.07 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 12 % |
| Córners Menos 11.0 | 1.67 | 63 % | 62 % | 62 % | +1 pts | +5 % | 55 % | +0.2 | 1.64 | Sorpresa: gana el no favorito | Valor · asiática: devuelve 11 % |
| Córners 1.er tiempo Más 3.0 | 1.33 | 79 % | 80 % | 79 % | -1 pts | +5 % | 65 % | +0.7 | 1.31 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 16 % |
| Córners 1.er tiempo Más 4.0 | 1.72 | 61 % | 63 % | 61 % | -0 pts | +5 % | 48 % | +0.3 | 1.70 | Favorito gana en partido trabado | Valor · asiática: devuelve 18 % |
| Córners Más 9.0 | 1.67 | 62 % | 62 % | 63 % | -1 pts | +4 % | 52 % | +0.3 | 1.66 | Favorito golpea temprano y gana | Valor · asiática: devuelve 11 % |
| Córners Más 8.0 | 1.40 | 74 % | 74 % | 75 % | -1 pts | +3 % | 63 % | +0.6 | 1.39 | Expulsión antes del 70′ | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 12.0 | 1.40 | 74 % | 73 % | 73 % | +1 pts | +3 % | 66 % | +0.5 | 1.40 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 9 % |

Kelly ¼ (dato informativo, no una orden de stake): Córners NEC Nijmegen Más 6.5 1.1 % de la banca; Ahmetcan Kaplan anota o asiste 0.6 % de la banca; Más corners: NEC Nijmegen 1.8 % de la banca; Yousri Sbai anota o asiste 0.7 % de la banca; Córners 1.er tiempo Menos 4.0 2.0 % de la banca; Córners 1.er tiempo Menos 5.0 3.9 % de la banca; Córners NEC Nijmegen Más 5.5 1.6 % de la banca; Córners 1.er tiempo Menos 6.0 5.5 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #16 | liga con Ambos Sí ≥55 %, Más 2.5 ≤1,80 y Ambos Sí ≤1,75 | Ambos marcan: Sí | 27602 partidos: Ambos Sí 56.0 % contra 56.5 % que ya da el precio (-0.5 pts ± 0.6) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Tarjetas Menos 3.5 + Ambos 2+ tarjetas: No + AZ Alkmaar o empate | 60 % | 61 % | 56 % | 1.67 | 1.72 | 1.18 | 9 % | Favorito golpea temprano y gana | 0 % |
| Ambos 2+ tarjetas: No + Tarjetas NEC Nijmegen Menos 1.5 | 55 % | 56 % | 50 % | 1.80 | 1.86 | 1.18 | 9 % | Favorito golpea temprano y gana | 57 % |
| Hándicap NEC Nijmegen +4 + Córners Menos 15.5 + Ambos marcan: Sí | 61 % | 59 % | 56 % | 1.65 | 1.70 | 1.06 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 0 % |
| Hándicap NEC Nijmegen +4 + Goles AZ Alkmaar Menos 4.5 + Ambos marcan: Sí | 60 % | 62 % | 56 % | 1.66 | 1.71 | 1.06 | 7 % | Partido abierto (ambos marcan y 3+ goles) | 0 % |
| Tarjetas Menos 3.5 + Goles NEC Nijmegen Menos 2.5 + Tiros al arco NEC Nijmegen Menos 6.5 | 62 % | 62 % | 58 % | 1.61 | 1.66 | 1.03 | 7 % | Favorito golpea temprano y gana | 41 % |
| Córners 2.º tiempo Más 2.5 + Tiros al arco Menos 13.5 + Goles 2.º tiempo Menos 2.5 | 59 % | 60 % | 55 % | 1.68 | 1.73 | 1.04 | 7 % | Empate | 42 % |
| Córners 2.º tiempo Más 2.5 + Tiros al arco NEC Nijmegen Menos 6.5 + Goles 2.º tiempo Menos 2.5 | 60 % | 60 % | 56 % | 1.67 | 1.72 | 1.02 | 6 % | Empate | 44 % |
| Córners NEC Nijmegen Más 3.5 + Goles Menos 6.5 | 59 % | 65 % | 55 % | 1.69 | 1.74 | 1.0 | 8 % | Favorito golpea temprano y gana | 55 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.