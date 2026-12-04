# Union Saint-Gilloise - KVC Westerlo
Bélgica Beker van Belgie · 2026-12-04 15:00

**Tipo de partido:** Favorito claro · abierto · normal · **Favorito:** Union Saint-Gilloise · primer gol: local 78 %, visitante 20 %, nadie 2 % · gol del favorito antes del 35′: 58 %

**Base de la liga:** Bélgica Pro League · 2.84 goles/partido, Más 2.5 54 %, ambos marcan 55 % · córners 10.0 · tarjetas (amarilla 1, roja 2) 4.3 (1259 partidos ago-2022/nov-2026)

## ⚠ Alertas (revisar antes de usar las líneas marcadas)
- Revisar: la simulación sin contexto se aleja 25 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 27 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 34 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)
- Revisar: la simulación sin contexto se aleja 38 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?)

## Enfoque de mercados (qué mercados le quedan bien al contexto)
Enfoque: mirar primero Goles del partido (Más), Hándicap y victoria de Union Saint-Gilloise, Goles de Union Saint-Gilloise (Más), Remates / tiros al arco de Union Saint-Gilloise.

| Mercado | Encaje | Por qué |
|---|---|---|
| Goles del partido (Más) | ✅ favorece | el modelo espera un partido de muchos goles |
| Hándicap y victoria de Union Saint-Gilloise | ✅ favorece | favorito claro: manda en el marcador y en el territorio |
| Goles de Union Saint-Gilloise (Más) | ✅ favorece | favorito claro contra rival que sufre |
| Remates / tiros al arco de Union Saint-Gilloise | ✅ favorece | el que domina remata más |
| Ambos marcan | ➖ neutro | sin ventaja clara para ninguna de las dos opciones |
| Córners totales | ➖ neutro | si el favorito marca pronto, sus córners se apagan; si el rival forzara, suben |
| Tarjetas y faltas | ➖ neutro | los dos se juegan algo importante; favorito claro: poca fricción y, si hay goleada, menos tarjetas |

Es una hipótesis para decidir dónde analizar a fondo; no cambia probabilidades. Si el número dice otra cosa, manda el número.

## Guiones del partido (solo para medir qué línea aguanta; el enfoque de arriba es lo que orienta)
| Guion | Probabilidad |
|---|---|
| Partido abierto (ambos marcan y 3+ goles) | 42 % |
| Favorito golpea temprano y gana | 25 % |
| Favorito gana en partido trabado | 12 % |
| Expulsión antes del 70′ | 9 % |
| Empate | 6 % |
| Sorpresa: gana el no favorito | 6 % |

## Lo que cambió el contexto
- Árbitro Lambrechts E.: 4.4 tarjetas/partido contra 4.26 de la liga (prior de la liga (Bélgica Pro League)) en 143 partidos → tarjetas ×1.01 (encogido por muestra).
- local necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- visitante necesita ganar: con empate después del 60′ se vuelca como si perdiera.
- Cada efecto se aplica solo en la parte que se supone que Betano todavía no puso en el precio (config.FUERZA_CONTEXTO). Hechos frescos que van completos: ninguno.

## Medias esperadas (con contexto)
| | Goles | Remates | Al arco | Córners | Faltas | Tarjetas |
|---|---|---|---|---|---|---|
| local | 2.87 | 14.3 | 5.0 | 5.1 | 10.7 | 1.6 |
| visitante | 0.84 | 11.6 | 4.1 | 5.1 | 11.7 | 2.2 |

## Media esperada por mercado (modelo con contexto; entre paréntesis lo que espera Betano; rango del 80 % de los partidos simulados)
| Mercado | Total | Local | Visitante | 1.er tiempo | 2.º tiempo |
|---|---|---|---|---|---|
| Goles | 3.7 (3.7) · 1–6 | 2.9 (2.9) · 1–5 | 0.9 (0.8) · 0–2 | 1.7 (1.6) · 0–3 | 2.0 (2.1) · 0–4 |
| Córners | 10.2 (10.2) · 6–15 | 5.1 · 2–9 | 5.1 · 2–9 | 4.6 (5.2) · 2–8 | 5.6 (5.3) · 3–9 |
| Tarjetas (amarilla 1, roja 2) | 3.8 (3.7) · 1–7 | 1.6 (1.6) · 0–3 | 2.2 (2.1) · 0–4 | 1.4 (1.3) · 0–3 | 2.4 · 0–5 |
| Remates | 26.0 · 19–33 | 14.3 · 9–20 | 11.7 · 7–17 | 11.7 · 7–16 | 14.3 · 9–20 |
| Tiros al arco | 9.1 · 5–13 | 5.0 · 2–8 | 4.1 · 1–7 | 4.1 · 2–7 | 5.0 · 2–8 |
| Faltas | 22.5 · 16–29 | 10.7 · 7–15 | 11.8 · 8–16 | 10.1 · 6–14 | 12.4 · 8–17 |
| Fueras de lugar | 3.6 · 1–6 | 1.8 · 0–4 | 1.8 · 0–4 | 1.6 · 0–3 | 2.0 · 0–4 |
| Saques de meta | 16.0 · 10–23 | 8.0 · 4–13 | 7.9 · 4–13 | 7.2 · 3–11 | 8.8 · 4–14 |
| Saques de banda | 39.9 · 29–52 | 19.9 · 12–28 | 20.0 · 12–28 | 17.8 · 11–25 | 22.1 · 15–30 |
| Atajadas del portero | — | 3.3 · 1–6 | 2.1 · 0–4 | — | — |

## Lectura por mercado (la línea que mejor encaja con este partido en cada mercado)
| Mercado | Línea | Cuota | Prob. | Robustez | Brilla si… | La mata si… | Etiqueta |
|---|---|---|---|---|---|---|---|
| Goles | Goles Más 2.5 | 1.34 | 73 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Empate (0 %) | Alta probabilidad · ★ enfoque a favor |
| Ambos marcan | Ambos marcan: Sí | 1.75 | 55 % | (lo define el marcador) | Partido abierto (ambos marcan y 3+ goles) (100 %) | Favorito golpea temprano y gana (0 %) | Justa |
| Resultado y hándicap | 2.º tiempo: Union Saint-Gilloise | 1.45 | 65 % | (lo define el marcador) | Favorito gana en partido trabado (92 %) | Sorpresa: gana el no favorito (5 %) | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |
| Córners | Córners Menos 12.5 | 1.25 | 77 % | 74 % | Expulsión antes del 70′ (81 %) | Sorpresa: gana el no favorito (73 %) | Alta probabilidad |
| Tarjetas | Ambos 1+ tarjetas: Sí | 1.35 | 73 % | 66 % | Expulsión antes del 70′ (86 %) | Favorito golpea temprano y gana (66 %) | Alta probabilidad |
| Jugadores | Daniel Tshilanda Kabongo anota o asiste | 5.90 | 16 % | 13 % | Favorito golpea temprano y gana (19 %) | Empate (5 %) | Justa |
| Quién saca más | Más corners: KVC Westerlo | 5.90 | 27 % | 27 % | Favorito golpea temprano y gana (30 %) | Sorpresa: gana el no favorito (20 %) | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 34 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |

Si el guion que la mata es justo el que tu lectura del partido ve probable, esa línea no va, aunque el número sea alto.

## Alta probabilidad y robustas (aguantan en los guiones principales)
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Córners Menos 12.5 | 1.25 | 77 % | 78 % | 77 % | -0 pts | -4 % | 74 % | +0.7 | 1.34 | Sorpresa: gana el no favorito | Alta probabilidad |
| Córners Más 8.0 | 1.38 | 75 % | 74 % | 75 % | -0 pts | +3 % | 63 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |
| Ambos 1+ tarjetas: Sí | 1.35 | 73 % | 71 % | 73 % | +1 pts | -1 % | 66 % | — | 1.41 | Favorito golpea temprano y gana | Alta probabilidad |
| Goles Más 2.5 | 1.34 | 73 % | 72 % | 72 % | +0 pts | -2 % | 73 % | +0.7 | 1.41 | Empate | Alta probabilidad · ★ enfoque a favor |
| Córners Menos 12.0 | 1.42 | 72 % | 72 % | 73 % | -0 pts | +3 % | 63 % | +0.5 | 1.42 | Empate | Alta probabilidad · asiática: devuelve 10 % |
| Goles 1.er tiempo Más 1.0 | 1.38 | 72 % | 71 % | 73 % | -1 pts | -0 % | 72 % | +0.6 | 1.43 | Favorito gana en partido trabado | Alta probabilidad · asiática: devuelve 31 % · ★ enfoque a favor |
| Córners 1.er tiempo Menos 6.0 | 1.55 | 72 % | 67 % | 71 % | +1 pts | +12 % | 63 % | +0.6 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners 1.er tiempo Más 3.5 | 1.30 | 70 % | 74 % | 71 % | -0 pts | -8 % | 67 % | +0.5 | 1.46 | Favorito gana en partido trabado | Alta probabilidad · cuota por debajo de la justa |
| Goles 1.er tiempo Menos 2.0 | 1.37 | 70 % | 71 % | 69 % | +1 pts | -4 % | 70 % | +0.2 | 1.47 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · asiática: devuelve 27 % |
| Córners 2.º tiempo Menos 6.5 | 1.32 | 69 % | 73 % | 70 % | -1 pts | -9 % | 66 % | +0.3 | 1.49 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Goles Menos 4.5 | 1.40 | 69 % | 69 % | 68 % | +0 pts | -4 % | 68 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Union Saint-Gilloise Menos 3.5 | 1.42 | 68 % | 67 % | 68 % | +1 pts | -3 % | 68 % | +0.4 | 1.50 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Córners Más 8.5 | 1.38 | 68 % | 70 % | 69 % | -0 pts | -6 % | 64 % | +0.5 | 1.51 | Favorito golpea temprano y gana | Alta probabilidad · cuota por debajo de la justa |
| Córners Menos 11.5 | 1.42 | 67 % | 68 % | 67 % | -0 pts | -5 % | 64 % | +0.4 | 1.55 | Empate | Alta probabilidad · cuota por debajo de la justa |
| Córners 1.er tiempo Menos 5.5 | 1.55 | 66 % | 62 % | 64 % | +1 pts | +2 % | 64 % | +0.4 | 1.57 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles 2.º tiempo Menos 2.5 | 1.50 | 65 % | 64 % | 66 % | -1 pts | -2 % | 66 % | +0.3 | 1.58 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad |
| Goles Más 3.0 | 1.50 | 65 % | 65 % | 65 % | +0 pts | -2 % | 65 % | +0.4 | 1.58 | Empate | Alta probabilidad · asiática: devuelve 22 % · ★ enfoque a favor |
| 2.º tiempo: Union Saint-Gilloise | 1.45 | 65 % | 66 % | 65 % | +0 pts | -6 % | 65 % | — | 1.59 | Sorpresa: gana el no favorito | Alta probabilidad · cuota por debajo de la justa · ★ enfoque a favor |

## Con valor según el modelo
| Selección | Cuota | Prob. | Mercado | Sin contexto | Movimiento | EV | Robustez | Colchón | Cuota mínima | Peor guion | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más corners: KVC Westerlo | 5.90 | 27 % | 11 % | 28 % | -0 pts | +62 % | 27 % | — | 3.94 | Sorpresa: gana el no favorito | Valor frágil (depende de un guion) · ⚠ Revisar: la simulación sin contexto se aleja 34 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) |
| Córners KVC Westerlo Más 3.5 | 2.20 | 57 % | 42 % | 56 % | +1 pts | +25 % | 55 % | +0.6 | 1.82 | Expulsión antes del 70′ | Valor · ⚠ Revisar: la simulación sin contexto se aleja 27 pts del mercado (¿línea mal copiada, equipo cambiado o dato viejo?) · Línea contra el guion (Más de un equipo que perdió: 2/11) |
| Córners 1.er tiempo Menos 4.0 | 3.30 | 36 % | 33 % | 36 % | +0 pts | +19 % | 29 % | -0.3 | 2.93 | Partido abierto (ambos marcan y 3+ goles) | Valor frágil (depende de un guion) · asiática: devuelve 18 % |
| Córners 1.er tiempo Menos 5.0 | 2.07 | 56 % | 53 % | 56 % | +1 pts | +17 % | 47 % | +0.2 | 1.84 | Partido abierto (ambos marcan y 3+ goles) | Valor · asiática: devuelve 17 % |
| Córners 1.er tiempo Menos 6.0 | 1.55 | 72 % | 67 % | 71 % | +1 pts | +12 % | 63 % | +0.6 | 1.43 | Partido abierto (ambos marcan y 3+ goles) | Alta probabilidad · Valor · asiática: devuelve 13 % |
| Córners Menos 10.0 | 2.15 | 49 % | 49 % | 49 % | +0 pts | +6 % | 41 % | -0.1 | 2.12 | Empate | Valor · asiática: devuelve 12 % |
| Córners 1.er tiempo Más 4.0 | 1.70 | 62 % | 65 % | 62 % | -0 pts | +5 % | 48 % | +0.3 | 1.67 | Favorito gana en partido trabado | Valor · asiática: devuelve 18 % |
| Córners Menos 11.0 | 1.70 | 62 % | 61 % | 62 % | +0 pts | +5 % | 52 % | +0.2 | 1.68 | Empate | Valor · asiática: devuelve 10 % |
| Córners Más 9.0 | 1.65 | 63 % | 63 % | 63 % | -0 pts | +4 % | 52 % | +0.4 | 1.64 | Expulsión antes del 70′ | Valor · asiática: devuelve 12 % |
| Córners Más 8.0 | 1.38 | 75 % | 74 % | 75 % | -0 pts | +3 % | 63 % | +0.7 | 1.38 | Favorito golpea temprano y gana | Alta probabilidad · Valor · asiática: devuelve 11 % |

Kelly ¼ (dato informativo, no una orden de stake): Más corners: KVC Westerlo 3.1 % de la banca; Córners KVC Westerlo Más 3.5 5.2 % de la banca; Córners 1.er tiempo Menos 4.0 2.1 % de la banca; Córners 1.er tiempo Menos 5.0 3.9 % de la banca; Córners 1.er tiempo Menos 6.0 5.3 % de la banca; Córners Menos 10.0 1.2 % de la banca; Córners 1.er tiempo Más 4.0 1.9 % de la banca; Córners Menos 11.0 1.7 % de la banca. Con muestra chica y sin hecho fresco, el EV del modelo suele ser optimista: Sharpods e Ingeniero Analista usan 0,5–3 %.

## Sistemas de tipsters que este partido cumple (solo para medir, no para decidir)
| Sistema | Regla | Selección que propone | Historial con cuotas reales |
|---|---|---|---|
| Ingeniero Analista #400 | local ≤1,50 y 1T Más 1.5 ≤2,15 | Goles Más 2.5 | 11239 partidos: acierto 61.3 % contra 60.7 % del precio; ROI -3.4 % ± 1.5 (con la mejor cuota -0.0 %) |
| Ingeniero Analista #453 | local ≤1,50 y empate ≥4,10 | Goles Más 2.5 | 10604 partidos: acierto 61.9 % contra 61.4 % del precio; ROI -3.5 % ± 1.5 (con la mejor cuota -0.1 %) |
| Ingeniero Analista #5/#14 | empate ≥3,60 (señal de goles) | Goles Más 2.5 | 42643 partidos: acierto 56.8 % contra 56.3 % del precio; ROI -4.0 % ± 0.8 (con la mejor cuota -0.4 %) |
| Ingeniero Analista #313 | Más 2.5 ≤1,45 → gol en el 1.er tiempo | Goles 1.er tiempo Más 0.5 | sin historial con cuotas (medir en el registro) |

## Builders del mismo guion
| Patas | Prob. ajustada | Prob. simulación | Si una pata está 5 pts peor | Cuota justa | Cuota mínima en Betano | Correlación | Margen acumulado | Guion común | Robustez |
|---|---|---|---|---|---|---|---|---|---|
| Gana Union Saint-Gilloise + Goles 2.º tiempo Más 0.5 + 2.º tiempo: Union Saint-Gilloise | 62 % | 61 % | 57 % | 1.61 | 1.66 | 1.33 | 8 % | Favorito gana en partido trabado | 62 % |
| Goles 2.º tiempo Más 0.5 + Descanso o final: Union Saint-Gilloise + 2.º tiempo: Union Saint-Gilloise | 61 % | 61 % | 56 % | 1.65 | 1.70 | 1.27 | 12 % | Favorito gana en partido trabado | 60 % |
| Goles 1.er tiempo Más 0.5 + Descanso o final: Union Saint-Gilloise + 1.er tiempo: Union Saint-Gilloise | 57 % | 63 % | 53 % | 1.74 | 1.80 | 1.41 | 14 % | Favorito golpea temprano y gana | 31 % |
| Goles 1.er tiempo Más 0.5 + 1.er tiempo: Union Saint-Gilloise | 60 % | 63 % | 55 % | 1.68 | 1.73 | 1.21 | 8 % | Favorito golpea temprano y gana | 32 % |
| Gana Union Saint-Gilloise + Goles Union Saint-Gilloise Más 0.5 + Descanso/final: Union Saint-Gilloise / Union Saint-Gilloise | 56 % | 59 % | 51 % | 1.79 | 1.85 | 1.27 | 10 % | Favorito golpea temprano y gana | 32 % |
| Córners 1.er tiempo Menos 5.5 + Goles KVC Westerlo Menos 2.5 | 62 % | 65 % | 57 % | 1.61 | 1.65 | 1.0 | 6 % | Empate | 60 % |
| Ambos 1+ tarjetas: Sí + Tarjetas KVC Westerlo Más 1.5 | 54 % | 55 % | 49 % | 1.87 | 1.92 | 1.16 | 8 % | Expulsión antes del 70′ | 45 % |
| Goles Union Saint-Gilloise Más 0.5 + Tarjetas KVC Westerlo Más 1.5 | 60 % | 61 % | 55 % | 1.66 | 1.71 | 1.0 | 6 % | Expulsión antes del 70′ | 55 % |

Prob. ajustada: la conjunta de la simulación llevando cada pata a su probabilidad de decisión y corrigiendo la dependencia entre patas que se midió con 62 000 partidos (p. ej. «gana el favorito + sus córners Más» se estorban más de lo que creía el simulador). Margen acumulado: lo que la casa cobra por pata, multiplicado.

Colchón: cuántas desviaciones típicas separan la media esperada de la línea, a favor (+) o en contra (−). Cuanto más alto, menos depende la línea de un córner o un remate de diferencia.

Arma el builder en Betano: si la cuota que muestra es igual o mayor a la "cuota mínima", el precio es bueno. Correlación > 1 = las patas se ayudan (mismo guion); < 1 = se estorban.