# Olympiacos Piraeus - Panathinaikos
Grecia Copa · 2026-12-02 12:00

**Tipo de partido:** Parejo · cerrado · caliente · **Favorito:** Olympiacos Piraeus · primer gol: local 48 %, visitante 42 %, nadie 10 % · gol del favorito antes del 35′: 28 %

**Base de la liga:** Grecia Super League · 2.53 goles/partido, Más 2.5 49 %, ambos marcan 48 % · córners 8.8 · tarjetas (amarilla 1, roja 2) 5.8 (405 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: el contexto mueve 12 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?)
- Revisar: el contexto mueve 14 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?)
- Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?)
- Revisar: la simulación sin contexto se aleja 15 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 16 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 20 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Menos), 1.er tiempo (Menos) y empate al descanso, Empate / doble oportunidad / HT-FT X, Tarjetas y faltas (Más). Poco favorecidos: Hándicap y victoria.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Menos) | ✅ favorece | el modelo espera un partido de pocos goles; parejo y con mucho en juego: se cuidan |
| 1.er tiempo (Menos) y empate al descanso | ✅ favorece | partidos que se miden o parejos arrancan despacio |
| Empate / doble oportunidad / HT-FT X | ✅ favorece | sin dominador claro el empate pesa más |
| Tarjetas y faltas (Más) | ✅ favorece | derbi / rivalidad; árbitro de pocas tarjetas; los dos se juegan algo importante; parejo: más duelos y más faltas |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | ni a favor ni en contra |
| Hándicap y victoria | ⛔ en contra | partido parejo: ningún equipo manda |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Sorpresa: gana el no favorito | 27 % |
| Empate | 20 % |
| Partido abierto (ambos marcan y 3+ goles) | 19 % |
| Expulsión antes del 70′ | 15 % |
| Favorito gana en partido trabado | 11 % |
| Favorito golpea temprano y gana | 9 % |

## Lo que cambió el contexto
- Derbi: faltas ×1,15 y tarjetas ×1,20 (derbis de Premier: +3,6 faltas por partido).
- Árbitro Fotias V.: 4.35 tarjetas/partido contra 5.8 de la liga (prior de la liga (Grecia Super League)) en 88 partidos → tarjetas ×0.90 (encogido por muestra).
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 1.24 | 14.2 | 4.6 | 4.8 | 18.0 | 2.9 |
| visitante | 1.04 | 10.1 | 3.5 | 4.8 | 15.8 | 3.4 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 2.3 (2.3) · 1–4 | 1.2 (1.3) · 0–3 | 1.0 (1.1) · 0–2 | 1.0 (1.1) · 0–2 | 1.3 (1.2) · 0–3 |
| Córners | 9.7 (9.7) · 6–14 | 4.8 · 2–8 | 4.8 · 2–8 | 4.3 (4.7) · 2–7 | 5.4 (5.1) · 2–9 |
| Tarjetas (amarilla 1, roja 2) | 6.2 (6.3) · 3–10 | 2.9 (2.9) · 1–5 | 3.3 (3.4) · 1–6 | 2.0 (2.3) · 0–4 | 4.2 · 1–7 |
| Remates | 24.4 (24.2) · 18–32 | 14.3 (14.2) · 9–21 | 10.1 (10.1) · 6–15 | 10.7 · 6–15 | 13.6 · 9–19 |
| Tiros al arco | 8.1 (8.1) · 4–12 | 4.6 (4.6) · 2–8 | 3.5 (3.5) · 1–6 | 3.6 · 1–6 | 4.5 · 2–7 |
| Faltas | 33.8 (31.0) · 26–42 | 17.9 (16.5) · 13–24 | 15.9 (14.5) · 11–21 | 15.2 · 10–20 | 18.7 · 13–24 |
| Fueras de lugar | 3.9 (3.9) · 1–7 | 1.8 (1.8) · 0–4 | 2.1 (2.1) · 0–4 | 1.7 · 0–4 | 2.2 · 0–4 |
| Saques de meta | 14.8 (14.8) · 9–21 | 6.2 (6.2) · 3–10 | 8.7 (8.7) · 4–14 | 6.7 · 3–11 | 8.2 · 4–13 |
| Saques de banda | 42.1 (41.6) · 30–55 | 21.9 (21.8) · 14–31 | 20.1 (20.0) · 12–28 | 18.8 · 12–26 | 23.3 · 16–32 |
| Atajadas del portero | — | 2.4 · 0–5 | 3.4 · 1–6 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Menos 3.0 | 1.33 | 75 % | (lo define el marcador) | Empate (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Alta probabilidad · asiática: devuelve 21 % · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: No | 1.91 | 51 % | (lo define el marcador) | Favorito golpea temprano y gana (100 %) | Partido abierto (ambos marcan y 3+ goles) (0 %) | Justa |
| Resultado y hándicap | No hay empate | 1.42 | 70 % | (lo define el marcador) | Sorpresa: gana el no favorito (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Córners | Córners 1.er tiempo Menos 6.0 | 1.40 | 79 % | 69 % | Favorito gana en partido trabado (73 %) | Partido abierto (ambos marcan y 3+ goles) (69 %) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Tarjetas | Tarjetas Más 4.5 | 1.35 | 70 % | 66 % | Expulsión antes del 70′ (95 %) | Favorito golpea temprano y gana (61 %) | Alta probabilidad · ★ enfoque a favor |
| Faltas | Faltas Más 30.5 | 1.80 | 70 % | 68 % | Expulsión antes del 70′ (75 %) | Empate (68 %) | Alta probabilidad · Contexto a favor (+18 pts) · Valor · ⚠ Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Remates | Remates Más 20.5 | 1.26 | 76 % | 72 % | Partido abierto (ambos marcan y 3+ goles) (86 %) | Favorito gana en partido trabado (68 %) | Alta probabilidad |
| Tiros al arco | Tiros al arco Panathinaikos Menos 4.5 | 1.33 | 74 % | 57 % | Favorito gana en partido trabado (91 %) | Sorpresa: gana el no favorito (57 %) | Alta probabilidad |
| Fueras de lugar | Fueras de lugar Olympiacos Piraeus Menos 2.5 | 1.28 | 74 % | 72 % | Favorito golpea temprano y gana (76 %) | Sorpresa: gana el no favorito (72 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta | Saques de meta Menos 17.5 | 1.25 | 76 % | 72 % | Empate (78 %) | Expulsión antes del 70′ (72 %) | Alta probabilidad · cuota por debajo de la justa |
| Saques de banda | Saques de banda Más 41.5 | 1.93 | 50 % | 50 % | Partido abierto (ambos marcan y 3+ goles) (53 %) | Favorito gana en partido trabado (46 %) | Justa |
| Jugadores | Kings Kangwa faltas cometidas 2+ | 1.57 | 60 % | 59 % | Expulsión antes del 70′ (62 %) | Favorito golpea temprano y gana (57 %) | Contexto a favor (+5 pts) · cuota por debajo de la justa |
| Quién saca más | Más corners: Panathinaikos | 3.40 | 34 % | 30 % | Favorito golpea temprano y gana (43 %) | Sorpresa: gana el no favorito (30 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Más 7.0 | 1.28 | 80 % | 80 % | 80 % | -0 pts | +3 % | 71 % | +0.8 | 1.28 | Favorito golpea temprano y gana | Alta probabilidad · asiática: devuelve 10 % |
| Córners 1.er tiempo Menos 6.0 | 1.40 | 79 % | 76 % | 78 % | +1 pts | +11 % | 69 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Menos 12.0 | 1.31 | 78 % | 78 % | 78 % | -0 pts | +2 % | 68 % | +0.7 | 1.32 | Empate | Alta probabilidad · asiática: devuelve 8 % |
| Córners Panathinaikos Más 2.5 | 1.29 | 77 % | 72 % | 77 % | -0 pts | -1 % | 74 % | +0.9 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners 2.º tiempo Más 3.5 | 1.29 | 77 % | 75 % | 76 % | +1 pts | -1 % | 74 % | +0.8 | 1.34 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Más 20.5 | 1.26 | 76 % | 77 % | 76 % | -0 pts | -4 % | 72 % | +0.7 | 1.36 | Favorito gana en partido trabado | Alta probabilidad |
| Saques de meta Menos 17.5 | 1.25 | 76 % | 78 % | 75 % | +1 pts | -6 % | 72 % | +0.5 | 1.36 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 3.0 | 1.33 | 75 % | 74 % | 75 % | +0 pts | -0 % | 75 % | +0.5 | 1.37 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 21 % · ★ enfoque a favor |
| Córners 1.er tiempo Más 3.0 | 1.40 | 74 % | 76 % | 76 % | -1 pts | +4 % | 60 % | +0.6 | 1.39 | Favorito gana en partido trabado | Alta probabilidad · Valor · asiática: devuelve 17 % |
| Córners Más 7.5 | 1.28 | 74 % | 76 % | 74 % | -0 pts | -5 % | 72 % | +0.7 | 1.39 | Favorito golpea temprano y gana | Alta probabilidad |
| Remates Menos 27.5 | 1.28 | 74 % | 76 % | 74 % | +0 pts | -5 % | 62 % | +0.6 | 1.39 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Olympiacos Piraeus Menos 2.5 | 1.28 | 74 % | 76 % | 75 % | -2 pts | -6 % | 72 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Panathinaikos Menos 10.5 | 1.28 | 74 % | 76 % | 73 % | +0 pts | -6 % | 68 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Tiros al arco Panathinaikos Menos 4.5 | 1.33 | 74 % | 73 % | 72 % | +1 pts | -2 % | 57 % | +0.5 | 1.40 | Sorpresa: gana el no favorito | Alta probabilidad |
| Remates Olympiacos Piraeus Más 11.5 | 1.29 | 73 % | 75 % | 73 % | +0 pts | -6 % | 68 % | +0.6 | 1.41 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.31 | 73 % | 74 % | 73 % | -0 pts | -5 % | 69 % | +0.5 | 1.41 | Empate | Alta probabilidad |
| Goles Olympiacos Piraeus Más 0.5 | 1.32 | 73 % | 73 % | 72 % | +0 pts | -4 % | 72 % | +0.7 | 1.42 | Sorpresa: gana el no favorito | Alta probabilidad |
| Panagiotis Retsos faltas cometidas 1+ | 1.26 | 72 % | 71 % | 70 % | +3 pts | -9 % | 72 % | — | 1.42 | Expulsión antes del 70′ | Alta probabilidad · cuota por debajo de la justa |
| Fueras de lugar Más 2.5 | 1.32 | 72 % | 73 % | 72 % | +0 pts | -5 % | 70 % | +0.6 | 1.42 | Expulsión antes del 70′ | Alta probabilidad |
| Imran Louza faltas cometidas 2+ | 1.27 | 72 % | 70 % | 69 % | +4 pts | -8 % | 72 % | — | 1.42 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Menos 1.5 | 1.37 | 72 % | 70 % | 71 % | +1 pts | -1 % | 72 % | +0.5 | 1.42 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · ★ enfoque a favor |
| Remates Olympiacos Piraeus Menos 16.5 | 1.30 | 72 % | 74 % | 73 % | -0 pts | -6 % | 65 % | +0.5 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · cuota por debajo de la justa |
| Lorenzo Scipioni faltas cometidas 2+ | 1.27 | 72 % | 70 % | 69 % | +3 pts | -9 % | 71 % | — | 1.43 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa |
| Saques de meta Olympiacos Piraeus Menos 7.5 | 1.33 | 72 % | 72 % | 71 % | +1 pts | -4 % | 68 % | +0.4 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles 2.º tiempo Más 0.5 | 1.36 | 72 % | 71 % | 71 % | +1 pts | -2 % | 72 % | +0.7 | 1.43 | Favorito golpea temprano y gana | Alta probabilidad |

## Donde el contexto mueve la línea a tu favor
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Faltas Más 30.5 | 1.80 | 70 % | 52 % | 52 % | +18 pts | +26 % | 68 % | +0.6 | 1.47 | Empate | Alta probabilidad · Contexto a favor (+18 pts) · Valor · ⚠ Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Faltas Panathinaikos Más 14.5 | 1.93 | 62 % | 48 % | 48 % | +14 pts | +20 % | 60 % | +0.3 | 1.67 | Favorito golpea temprano y gana | Contexto a favor (+14 pts) · Valor · ⚠ Revisar: el contexto mueve 14 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Faltas Olympiacos Piraeus Más 16.5 | 1.93 | 61 % | 48 % | 49 % | +12 pts | +18 % | 58 % | +0.3 | 1.69 | Sorpresa: gana el no favorito | Contexto a favor (+12 pts) · Valor · ⚠ Revisar: el contexto mueve 12 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Facundo Pellistri faltas cometidas 3+ | 2.45 | 40 % | 36 % | 35 % | +5 pts | -2 % | 39 % | — | 2.64 | Favorito gana en partido trabado | Contexto a favor (+5 pts) |
| Imran Louza faltas cometidas 4+ | 2.95 | 34 % | 30 % | 29 % | +5 pts | -1 % | 33 % | — | 3.17 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) |
| Jota Silva faltas cometidas 4+ | 2.60 | 38 % | 34 % | 33 % | +5 pts | -2 % | 36 % | — | 2.81 | Empate | Contexto a favor (+5 pts) |
| Jota Silva faltas cometidas 3+ | 1.67 | 57 % | 53 % | 52 % | +5 pts | -5 % | 55 % | — | 1.83 | Empate | Contexto a favor (+5 pts) · cuota por debajo de la justa |
| Adriano Jagusic faltas cometidas 2+ | 1.67 | 56 % | 53 % | 52 % | +5 pts | -6 % | 55 % | — | 1.84 | Favorito gana en partido trabado | Contexto a favor (+5 pts) · cuota por debajo de la justa |
| Armando Gonzalez faltas cometidas 3+ | 2.20 | 44 % | 41 % | 39 % | +5 pts | -4 % | 42 % | — | 2.40 | Sorpresa: gana el no favorito | Contexto a favor (+5 pts) |
| Bruno Onyemaechi faltas cometidas 3+ | 1.93 | 49 % | 46 % | 45 % | +5 pts | -5 % | 48 % | — | 2.12 | Partido abierto (ambos marcan y 3+ goles) | Contexto a favor (+5 pts) · cuota por debajo de la justa |
| Kings Kangwa faltas cometidas 2+ | 1.57 | 60 % | 57 % | 55 % | +5 pts | -6 % | 59 % | — | 1.73 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) · cuota por debajo de la justa |
| Sotiris Kontouris faltas cometidas 4+ | 3.50 | 29 % | 26 % | 24 % | +5 pts | +1 % | 27 % | — | 3.74 | Favorito golpea temprano y gana | Contexto a favor (+5 pts) |
| Theofanis Bakoulas faltas cometidas 3+ | 2.12 | 45 % | 42 % | 41 % | +4 pts | -4 % | 44 % | — | 2.32 | Sorpresa: gana el no favorito | Contexto a favor (+4 pts) |
| Sotirios Terzis faltas cometidas 2+ | 1.67 | 56 % | 53 % | 52 % | +4 pts | -6 % | 56 % | — | 1.84 | Favorito gana en partido trabado | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Andrews Tetteh faltas cometidas 2+ | 1.85 | 51 % | 48 % | 47 % | +4 pts | -6 % | 50 % | — | 2.04 | Favorito gana en partido trabado | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Imran Louza faltas cometidas 3+ | 1.80 | 52 % | 50 % | 48 % | +4 pts | -6 % | 51 % | — | 1.99 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Lorenzo Scipioni faltas cometidas 4+ | 2.95 | 33 % | 30 % | 29 % | +4 pts | -3 % | 32 % | — | 3.23 | Empate | Contexto a favor (+4 pts) |
| Nair Tiknizyan faltas cometidas 2+ | 1.60 | 59 % | 56 % | 54 % | +4 pts | -6 % | 58 % | — | 1.76 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Bruno Onyemaechi faltas cometidas 4+ | 3.30 | 30 % | 27 % | 26 % | +4 pts | -1 % | 28 % | — | 3.58 | Sorpresa: gana el no favorito | Contexto a favor (+4 pts) |
| Cyriel Dessers faltas cometidas 3+ | 2.42 | 40 % | 37 % | 35 % | +4 pts | -4 % | 38 % | — | 2.66 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |
| Lorenzo Scipioni faltas cometidas 3+ | 1.80 | 52 % | 50 % | 48 % | +4 pts | -6 % | 51 % | — | 1.99 | Empate | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Gustavo Sa faltas cometidas 3+ | 2.12 | 45 % | 42 % | 40 % | +4 pts | -5 % | 44 % | — | 2.34 | Sorpresa: gana el no favorito | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Sotiris Kontouris faltas cometidas 3+ | 2.00 | 47 % | 45 % | 43 % | +4 pts | -5 % | 46 % | — | 2.21 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) · cuota por debajo de la justa |
| Levi García faltas cometidas 3+ | 3.45 | 29 % | 26 % | 24 % | +4 pts | -1 % | 28 % | — | 3.76 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |
| Kings Kangwa faltas cometidas 3+ | 2.67 | 36 % | 33 % | 32 % | +4 pts | -3 % | 36 % | — | 2.92 | Favorito golpea temprano y gana | Contexto a favor (+4 pts) |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nikolaos Avramoulis anota o asiste | 14.00 | 10 % | 6 % | 10 % | -0 pts | +33 % | 5 % | — | 13.28 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Zinedin Smajlovic anota o asiste | 14.00 | 10 % | 6 % | 10 % | -0 pts | +33 % | 4 % | — | 13.32 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Lorenzo Pirola anota o asiste | 14.00 | 10 % | 6 % | 10 % | -0 pts | +33 % | 4 % | — | 13.32 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Anass Salah-Eddine anota o asiste | 9.50 | 14 % | 9 % | 14 % | -0 pts | +30 % | 9 % | — | 8.52 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Victor Kristiansen anota o asiste | 9.50 | 14 % | 9 % | 14 % | -0 pts | +28 % | 8 % | — | 8.68 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Etienne Camara anota o asiste | 10.25 | 12 % | 8 % | 13 % | -0 pts | +28 % | 8 % | — | 9.55 | Favorito golpea temprano y gana | Valor frágil (depende de un guion) |
| Faltas Más 30.5 | 1.80 | 70 % | 52 % | 52 % | +18 pts | +26 % | 68 % | +0.6 | 1.47 | Empate | Alta probabilidad · Contexto a favor (+18 pts) · Valor · ⚠ Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Córners Panathinaikos Más 6.5 | 6.20 | 20 % | 15 % | 19 % | +0 pts | +22 % | 16 % | -0.6 | 5.67 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 2.80 | 43 % | 40 % | 42 % | +1 pts | +21 % | 35 % | -0.1 | 2.42 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 19 % |
| Faltas Panathinaikos Más 14.5 | 1.93 | 62 % | 48 % | 48 % | +14 pts | +20 % | 60 % | +0.3 | 1.67 | Favorito golpea temprano y gana | Contexto a favor (+14 pts) · Valor · ⚠ Revisar: el contexto mueve 14 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Christos Filis anota o asiste | 8.00 | 15 % | 11 % | 15 % | -0 pts | +19 % | 7 % | — | 7.74 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Panagiotis Retsos anota o asiste | 9.50 | 13 % | 9 % | 12 % | +0 pts | +19 % | 5 % | — | 9.47 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Faltas Olympiacos Piraeus Más 16.5 | 1.93 | 61 % | 48 % | 49 % | +12 pts | +18 % | 58 % | +0.3 | 1.69 | Sorpresa: gana el no favorito | Contexto a favor (+12 pts) · Valor · ⚠ Revisar: el contexto mueve 12 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |
| Córners 1.er tiempo Menos 3.0 | 4.85 | 24 % | 22 % | 23 % | +1 pts | +18 % | 19 % | -0.6 | 4.48 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 5.0 | 1.85 | 63 % | 59 % | 62 % | +1 pts | +17 % | 52 % | +0.3 | 1.63 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 16 % |
| Más corners: Panathinaikos | 3.40 | 34 % | 24 % | 35 % | -0 pts | +16 % | 30 % | — | 3.10 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 21 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners Panathinaikos Más 5.5 | 3.85 | 30 % | 24 % | 30 % | -0 pts | +15 % | 25 % | -0.2 | 3.60 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Nair Tiknizyan anota o asiste | 7.20 | 16 % | 12 % | 16 % | -0 pts | +14 % | 7 % | — | 7.19 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Bruno Onyemaechi anota o asiste | 6.60 | 17 % | 13 % | 17 % | -0 pts | +14 % | 8 % | — | 6.57 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) |
| Córners 1.er tiempo Menos 6.0 | 1.40 | 79 % | 76 % | 78 % | +1 pts | +11 % | 69 % | +0.8 | 1.30 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 12 % |
| Córners Panathinaikos Más 4.5 | 2.50 | 44 % | 37 % | 44 % | -0 pts | +9 % | 39 % | +0.1 | 2.41 | Sorpresa: gana el no favorito | Valor · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners Menos 10.0 | 1.88 | 56 % | 56 % | 56 % | -0 pts | +6 % | 46 % | +0.1 | 1.85 | Empate | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.52 | 69 % | 69 % | 69 % | +0 pts | +5 % | 59 % | +0.5 | 1.49 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Córners Menos 9.0 | 2.45 | 43 % | 43 % | 43 % | -0 pts | +5 % | 34 % | -0.2 | 2.45 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Menos 7.0 | 1.18 | 89 % | 85 % | 88 % | +1 pts | +5 % | 82 % | +1.3 | 1.16 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 7 % |

Kelly ¼ (dato informativo, no una orden de stake): Nikolaos Avramoulis anota o asiste 0.6 % de la banca; Zinedin Smajlovic anota o asiste 0.6 % de la banca; Lorenzo Pirola anota o asiste 0.6 % de la banca; Anass Salah-Eddine anota o asiste 0.9 % de la banca; Victor Kristiansen anota o asiste 0.8 % de la banca; Etienne Camara anota o asiste 0.8 % de la banca; Faltas Más 30.5 8.3 % de la banca; Córners Panathinaikos Más 6.5 1.1 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #26 | parejo (ambos ≥2,00) y Más 1.5 >1,40 | Goles Menos 2.5 | 58298 partidos: acierto 53.4 % contra 53.3 % del precio; ROI -5.2 % ± 0.7 (con la mejor cuota -1.3 %) |
| Ingeniero Analista #420 | empate ≤3,40, ambos ≥2,00, nadie con 2 victorias seguidas | Empate | 48947 partidos: acierto 29.9 % contra 29.2 % del precio; ROI -5.0 % ± 1.3 (con la mejor cuota -0.1 %) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Faltas Más 30.5 + Hándicap Panathinaikos +3 + Goles Olympiacos Piraeus Menos 2.5 | 62 % | 62 % | 57 % | 1.62 | 1.66 | 1.05 | 10 % | Sorpresa: gana el no favorito | 44 % |
| ↳ Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |  |  |  |  |  |  |  |  |  |
| Faltas Más 30.5 + Tiros al arco Menos 12.5 + Ambos 1+ tarjetas: Sí | 62 % | 62 % | 57 % | 1.62 | 1.67 | 1.02 | 10 % | Expulsión antes del 70′ | 56 % |
| ↳ Revisar: el contexto mueve 18 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |  |  |  |  |  |  |  |  |  |
| No hay empate + Tarjetas Menos 10.5 + Córners Menos 15.5 | 62 % | 63 % | 58 % | 1.61 | 1.66 | 1.01 | 9 % | Favorito golpea temprano y gana | 0 % |
| No hay empate + Córners Menos 15.5 + Tiros al arco Panathinaikos Menos 6.5 | 62 % | 63 % | 58 % | 1.60 | 1.65 | 1.0 | 9 % | Favorito golpea temprano y gana | 0 % |
| Tarjetas 1.er tiempo Menos 2.5 + Hándicap Panathinaikos +3 | 61 % | 64 % | 56 % | 1.64 | 1.69 | 1.0 | 6 % | Empate | 32 % |
| Tarjetas 1.er tiempo Menos 2.5 + Tiros al arco Menos 12.5 | 60 % | 62 % | 55 % | 1.67 | 1.72 | 1.0 | 6 % | Favorito golpea temprano y gana | 31 % |
| Faltas Panathinaikos Más 14.5 + Ambos 1+ tarjetas: Sí | 58 % | 59 % | 53 % | 1.72 | 1.78 | 1.01 | 8 % | Expulsión antes del 70′ | 56 % |
| ↳ Revisar: el contexto mueve 14 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |  |  |  |  |  |  |  |  |  |
| Faltas Panathinaikos Más 14.5 + Tiros al arco Panathinaikos Menos 6.5 | 58 % | 57 % | 53 % | 1.73 | 1.78 | 1.0 | 8 % | Expulsión antes del 70′ | 56 % |
| ↳ Revisar: el contexto mueve 14 pts sin un hecho fresco que toque este mercado (¿la ficha repite lo que ya está en el precio?) |  |  |  |  |  |  |  |  |  |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.