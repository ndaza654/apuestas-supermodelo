# Flamengo RJ – Chapecoense SC · Jugadores
Brasileirão · 2-dic-2026, 19:30 Bogotá · cuotas Betano (una lectura, 1-dic ~21:55) · historial: Sofascore, últimos ≤ 10 partidos jugados (`jugadores_sofascore/`).
Estrategias leídas: `estrategias/jugadores.md`, `estrategias/lectura_usuario.md`.

**Onces (probables, no oficiales):** Flashscore (`alineaciones/`, leído 2-dic 03:09 UTC) y Sofascore (`alineaciones_sofascore/`, 03:05 UTC).
- Flamengo (4-2-3-1): Rossi; Varela, Léo Ortiz, Danilo, Alex Sandro; Jorginho, Paquetá (Flashscore) / Pulgar (Sofascore); Carrascal, Arrascaeta, Samuel Lino; Pedro. «Pedro Guilherme» de Betano = Pedro (Sofascore «Guilherme P.»): titular en las dos fuentes aunque el CSV le ponga 0,5 por el nombre.
- Chapecoense (3-5-2 en Sofascore): portero **Matheus (Sofascore) o Gabriel Werner (Flashscore)**; Kauan, Victor Caetano, Eduardo Doma, Heitor; Fernando, Giovanni Augusto, Max, David Antunes; Tulio (Sofascore «Eduardo T.», Flashscore «Tulio»: está en las dos) y Bruno Tubarão (solo Flashscore) / Carvalho (solo Sofascore).
- Bajas: Flamengo Bruno Henrique (ojo, duda), Plata (codo), Léo Pereira (lesión); Chapecoense Bolasie, Borrero, Bruno Matias y varias sin lado fiable (Pacheco y Camilo por amarillas, Garcez, Carvalheira).

**Medición que se declara:** el modelo de jugador está inflado 7–26 pts: su p no se usa como argumento. Líneas de jugador ofrecidas: acierto histórico 12,4 % y ROI −61,6 % (las elegidas por el usuario salen mejor: atajadas 16 de 23, tiros al arco de jugador 5 de 7).

## Lectura de jugadores
| # | Punto | Lectura | Signo |
|---|---|---|---|
| 1 | Once | Probables en dos fuentes; esperar el once oficial (~1 h antes). | condición |
| 2 | Esperado = tasa × minutos | Pedro 3,48 remates / 1,35 al arco; Samuel Lino 2,57 / 1,64; Carrascal 2,14 / 1,0 (CSV). | — |
| 3 | Rival | Chapecoense concede 18,7 remates y 7,5 al arco por partido: rival que deja rematar. | + atacantes Flamengo |
| 4 | Guion | Flamengo domina; el portero de Chapecoense va a trabajar (lectura tipo usuario). | + atajadas rival |
| 5 | Regularidad | Pocos escalones cumplen: solo Tulio remates 1+ (8 de 10). Pedro al arco 1+ 5 de 10; Lino 6 de 10. | − |

### Portero de Chapecoense (atajadas) — **existe en Betano pero no está en el CSV extraído**
Betano ofrece «Matheus Aurelio» atajadas: **4+ @1,33 · 5+ @1,75 · 6+ @2,55 · 7+ @3,95 · 8+ @6,4** (lectura cruda `raw/bet_…txt`). Quedó fuera del cruce porque los onces no coinciden en el portero (Sofascore: Matheus; Flashscore: Gabriel Werner). Atajadas del portero de Chapecoense (el que jugó) en sus últimos 10: 6, 7, 6, 3, 3, 8, 3, 10, 4, 4 → 4+ en **7 de 10**, 5+ en 5 de 10, 6+ en 5 de 10, 7+ en 3 de 10. Atajadas de los porteros rivales de Flamengo: 6, 6, 2, 5, 2, 6, 3, 11, 0, 5 → 4+ en 6 de 10. Matheus solo tiene 1 partido en la muestra (6 atajadas, 24-nov). Esperado ≈ 5 (tiros al arco de Flamengo 7,0 − goles 2,0). En contra: si Flamengo golea como dice el precio, más tiros entran y no son atajadas. **Solo con Matheus confirmado en el once oficial.**

## Tabla de Betano (todas las líneas de jugadores con once probable, del CSV)

**Pedro Guilherme** (local; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 1,35 | — | 3 de 10 |  | 56 % | -24 % |
| anota_o_asiste | Sí | 1,25 | — | 3 de 10 |  | 63 % | -21 % |
| tarjeta | Sí | 65,0 | — | 0 de 10 |  | 1 % | -22 % |
| asiste | Sí | 2,67 | — | 0 de 10 |  | 29 % | -22 % |
| remates | 4+ | 1,23 | 3,48 | 3 de 10 |  | 63 % | -23 % |
| remates | 5+ | 1,53 | 3,48 | 2 de 10 |  | 50 % | -24 % |
| remates | 6+ | 2,05 | 3,48 | 2 de 10 |  | 37 % | -24 % |
| remates | 7+ | 2,95 | 3,48 | 1 de 10 |  | 26 % | -25 % |
| remates | 8+ | 4,45 | 3,48 | 0 de 10 |  | 17 % | -25 % |
| remates | 9+ | 6,9 | 3,48 | 0 de 10 |  | 11 % | -27 % |
| remates | 10+ | 10,5 | 3,48 | 0 de 10 |  | 7 % | -27 % |
| remates | 11+ | 15,0 | 3,48 | 0 de 10 |  | 5 % | -30 % |
| remates | 12+ | 19,0 | 3,48 | 0 de 10 |  | 4 % | -32 % |
| al_arco | 1+ | 1,06 | 1,35 | 5 de 10 |  | 76 % | -19 % |
| al_arco | 2+ | 1,39 | 1,35 | 4 de 10 |  | 56 % | -22 % |
| al_arco | 3+ | 2,12 | 1,35 | 3 de 10 |  | 36 % | -23 % |
| al_arco | 4+ | 3,7 | 1,35 | 0 de 10 |  | 21 % | -24 % |
| al_arco | 5+ | 6,9 | 1,35 | 0 de 10 |  | 11 % | -25 % |

**Samuel Lino** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 1,62 | — | 4 de 10 |  | 52 % | -16 % |
| anota_o_asiste | Sí | 1,28 | — | 6 de 10 |  | 68 % | -12 % |
| tarjeta | Sí | 55,0 | — | 2 de 10 |  | 2 % | -15 % |
| asiste | Sí | 1,88 | — | 2 de 10 |  | 46 % | -13 % |
| remates | 3+ | 1,19 | 2,57 | 5 de 10 |  | 74 % | -12 % |
| remates | 4+ | 1,5 | 2,57 | 2 de 10 |  | 58 % | -13 % |
| remates | 5+ | 2,07 | 2,57 | 1 de 10 |  | 42 % | -13 % |
| remates | 6+ | 3,1 | 2,57 | 1 de 10 |  | 28 % | -13 % |
| remates | 7+ | 5,0 | 2,57 | 0 de 10 |  | 17 % | -15 % |
| remates | 8+ | 8,0 | 2,57 | 0 de 10 |  | 11 % | -15 % |
| remates | 9+ | 12,5 | 2,57 | 0 de 10 |  | 6 % | -20 % |
| remates | 10+ | 17,0 | 2,57 | 0 de 10 |  | 4 % | -26 % |
| al_arco | 1+ | 1,07 | 1,64 | 6 de 10 |  | 83 % | -11 % |
| al_arco | 2+ | 1,42 | 1,64 | 5 de 10 |  | 62 % | -12 % |
| al_arco | 3+ | 2,18 | 1,64 | 3 de 10 |  | 40 % | -13 % |
| al_arco | 4+ | 3,85 | 1,64 | 1 de 10 |  | 22 % | -15 % |
| al_arco | 5+ | 7,2 | 1,64 | 1 de 10 |  | 12 % | -16 % |

**Giorgian de Arrascaeta** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 1,85 | — | 1 de 7 |  | 46 % | -15 % |
| anota_o_asiste | Sí | 1,45 | — | 1 de 7 |  | 61 % | -11 % |
| tarjeta | Sí | 70,0 | — | 0 de 7 |  | 1 % | -12 % |
| asiste | Sí | 2,3 | — | 0 de 7 |  | 38 % | -12 % |
| remates | 3+ | 1,19 | 2,24 | 1 de 7 |  | 74 % | -12 % |
| remates | 4+ | 1,52 | 2,24 | 1 de 7 |  | 57 % | -13 % |
| remates | 5+ | 2,1 | 2,24 | 1 de 7 |  | 42 % | -13 % |
| remates | 6+ | 3,15 | 2,24 | 0 de 7 |  | 27 % | -14 % |
| remates | 7+ | 5,0 | 2,24 | 0 de 7 |  | 17 % | -15 % |
| remates | 8+ | 8,0 | 2,24 | 0 de 7 |  | 10 % | -17 % |
| remates | 9+ | 12,5 | 2,24 | 0 de 7 |  | 6 % | -19 % |
| remates | 10+ | 17,0 | 2,24 | 0 de 7 |  | 4 % | -26 % |
| al_arco | 1+ | 1,25 | 0,75 | 3 de 7 |  | 72 % | -11 % |
| al_arco | 2+ | 2,1 | 0,75 | 1 de 7 |  | 42 % | -12 % |
| al_arco | 3+ | 4,4 | 0,75 | 0 de 7 |  | 20 % | -13 % |
| al_arco | 4+ | 9,25 | 0,75 | 0 de 7 |  | 9 % | -18 % |
| al_arco | 5+ | 16,5 | 0,75 | 0 de 7 |  | 4 % | -28 % |

**Lucas Paquetá** (local; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 1,87 | — | 1 de 8 |  | 41 % | -23 % |
| anota_o_asiste | Sí | 1,47 | — | 2 de 8 |  | 54 % | -20 % |
| tarjeta | Sí | 50,0 | — | 1 de 8 |  | 1 % | -26 % |
| asiste | Sí | 2,3 | — | 1 de 8 |  | 35 % | -20 % |
| remates | 4+ | 1,42 | 2,74 | 1 de 8 |  | 54 % | -24 % |
| remates | 5+ | 1,91 | 2,74 | 1 de 8 |  | 40 % | -24 % |
| remates | 6+ | 2,82 | 2,74 | 0 de 8 |  | 27 % | -24 % |
| remates | 7+ | 4,4 | 2,74 | 0 de 8 |  | 17 % | -25 % |
| remates | 8+ | 7,0 | 2,74 | 0 de 8 |  | 11 % | -26 % |
| remates | 9+ | 11,0 | 2,74 | 0 de 8 |  | 7 % | -27 % |
| remates | 10+ | 15,5 | 2,74 | 0 de 8 |  | 5 % | -30 % |
| remates | 11+ | 20,0 | 2,74 | 0 de 8 |  | 3 % | -34 % |
| al_arco | 1+ | 1,15 | 0,97 | 4 de 8 |  | 70 % | -19 % |
| al_arco | 2+ | 1,75 | 0,97 | 2 de 8 |  | 45 % | -21 % |
| al_arco | 3+ | 3,15 | 0,97 | 0 de 8 |  | 24 % | -23 % |
| al_arco | 4+ | 6,3 | 0,97 | 0 de 8 |  | 12 % | -26 % |
| al_arco | 5+ | 12,0 | 0,97 | 0 de 8 |  | 6 % | -31 % |

**Jorge Carrascal** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 1,9 | — | 3 de 9 |  | 44 % | -16 % |
| anota_o_asiste | Sí | 1,31 | — | 4 de 9 |  | 67 % | -12 % |
| tarjeta | Sí | 50,0 | — | 2 de 9 |  | 2 % | -19 % |
| asiste | Sí | 1,67 | — | 1 de 9 |  | 53 % | -12 % |
| remates | 2+ | 1,14 | 2,14 | 4 de 9 |  | 78 % | -11 % |
| remates | 3+ | 1,47 | 2,14 | 2 de 9 |  | 60 % | -12 % |
| remates | 4+ | 2,12 | 2,14 | 1 de 9 |  | 41 % | -13 % |
| remates | 5+ | 3,4 | 2,14 | 1 de 9 |  | 25 % | -14 % |
| remates | 6+ | 5,8 | 2,14 | 0 de 9 |  | 14 % | -19 % |
| remates | 7+ | 9,75 | 2,14 | 0 de 9 |  | 8 % | -25 % |
| remates | 8+ | 15,0 | 2,14 | 0 de 9 |  | 5 % | -28 % |
| remates | 9+ | 20,0 | 2,14 | 0 de 9 |  | 3 % | -33 % |
| al_arco | 1+ | 1,25 | 1,0 | 4 de 9 |  | 71 % | -11 % |
| al_arco | 2+ | 2,07 | 1,0 | 1 de 9 |  | 42 % | -13 % |
| al_arco | 3+ | 4,3 | 1,0 | 1 de 9 |  | 20 % | -15 % |
| al_arco | 4+ | 9,0 | 1,0 | 1 de 9 |  | 9 % | -19 % |
| al_arco | 5+ | 16,5 | 1,0 | 0 de 9 |  | 5 % | -24 % |

**Jorginho** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 2,77 | — | 2 de 8 |  | 30 % | -16 % |
| anota_o_asiste | Sí | 1,82 | — | 3 de 8 |  | 50 % | -10 % |
| tarjeta | Sí | 45,0 | — | 1 de 8 |  | 2 % | -11 % |
| asiste | Sí | 2,45 | — | 1 de 8 |  | 37 % | -10 % |
| remates | 1+ | 1,22 | 0,49 | 4 de 8 |  | 73 % | -11 % |
| remates | 2+ | 1,95 | 0,49 | 0 de 8 |  | 44 % | -14 % |
| remates | 3+ | 3,95 | 0,49 | 0 de 8 |  | 22 % | -15 % |
| remates | 4+ | 8,25 | 0,49 | 0 de 8 |  | 10 % | -19 % |
| remates | 5+ | 15,0 | 0,49 | 0 de 8 |  | 5 % | -23 % |
| remates | 6+ | 21,0 | 0,49 | 0 de 8 |  | 3 % | -33 % |
| al_arco | 1+ | 2,2 | 0,25 | 2 de 8 |  | 40 % | -11 % |
| al_arco | 2+ | 7,2 | 0,25 | 0 de 8 |  | 12 % | -17 % |
| al_arco | 3+ | 17,0 | 0,25 | 0 de 8 |  | 4 % | -27 % |

**Danilo** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 5,0 | — | 0 de 2 | s/m | 17 % | -14 % |
| anota_o_asiste | Sí | 4,0 | — | 0 de 2 | s/m | 26 % | +4 % |
| tarjeta | Sí | 60,0 | — | 0 de 2 | s/m | 1 % | -18 % |
| asiste | Sí | 4,4 | — | 0 de 2 | s/m | 21 % | -7 % |
| remates | 1+ | 1,44 | 0,0 | 0 de 2 | s/m | 62 % | -11 % |
| remates | 2+ | 2,87 | 0,0 | 0 de 2 | s/m | 30 % | -14 % |
| remates | 3+ | 6,7 | 0,0 | 0 de 2 | s/m | 12 % | -18 % |
| remates | 4+ | 14,0 | 0,0 | 0 de 2 | s/m | 5 % | -25 % |
| remates | 5+ | 21,0 | 0,0 | 0 de 2 | s/m | 3 % | -33 % |
| al_arco | 1+ | 2,55 | 0,0 | 0 de 2 | s/m | 35 % | -11 % |
| al_arco | 2+ | 9,5 | 0,0 | 0 de 2 | s/m | 9 % | -13 % |
| al_arco | 3+ | 20,0 | 0,0 | 0 de 2 | s/m | 4 % | -27 % |

**Alex Sandro** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 5,1 | — | 0 de 6 | s/m | 17 % | -16 % |
| anota_o_asiste | Sí | 2,82 | — | 0 de 6 | s/m | 34 % | -5 % |
| tarjeta | Sí | 65,0 | — | 1 de 6 | s/m | 1 % | -9 % |
| asiste | Sí | 3,1 | — | 0 de 6 | s/m | 29 % | -10 % |
| remates | 1+ | 1,19 | 0,34 | 2 de 6 | s/m | 74 % | -11 % |
| remates | 2+ | 1,87 | 0,34 | 0 de 6 | s/m | 47 % | -13 % |
| remates | 3+ | 3,6 | 0,34 | 0 de 6 | s/m | 24 % | -15 % |
| remates | 4+ | 7,4 | 0,34 | 0 de 6 | s/m | 11 % | -19 % |
| remates | 5+ | 14,0 | 0,34 | 0 de 6 | s/m | 5 % | -26 % |
| remates | 6+ | 20,0 | 0,34 | 0 de 6 | s/m | 3 % | -34 % |
| al_arco | 1+ | 1,98 | 0,0 | 0 de 6 | s/m | 44 % | -12 % |
| al_arco | 2+ | 5,8 | 0,0 | 0 de 6 | s/m | 15 % | -15 % |
| al_arco | 3+ | 14,5 | 0,0 | 0 de 6 | s/m | 5 % | -21 % |
| al_arco | 4+ | 22,0 | 0,0 | 0 de 6 | s/m | 3 % | -35 % |

**Guillermo Varela** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 6,1 | — | 0 de 7 |  | 14 % | -16 % |
| anota_o_asiste | Sí | 1,83 | — | 4 de 7 |  | 50 % | -8 % |
| tarjeta | Sí | 70,0 | — | 0 de 7 |  | 1 % | -17 % |
| asiste | Sí | 1,83 | — | 4 de 7 |  | 49 % | -10 % |
| remates | 1+ | 1,27 | 0,0 | 0 de 7 |  | 70 % | -11 % |
| remates | 2+ | 2,15 | 0,0 | 0 de 7 |  | 40 % | -14 % |
| remates | 3+ | 4,6 | 0,0 | 0 de 7 |  | 19 % | -15 % |
| remates | 4+ | 9,75 | 0,0 | 0 de 7 |  | 8 % | -22 % |
| remates | 5+ | 17,0 | 0,0 | 0 de 7 |  | 4 % | -26 % |
| al_arco | 1+ | 2,27 | 0,0 | 0 de 7 |  | 39 % | -11 % |
| al_arco | 2+ | 7,6 | 0,0 | 0 de 7 |  | 11 % | -14 % |
| al_arco | 3+ | 18,0 | 0,0 | 0 de 7 |  | 4 % | -28 % |

**Leo Ortiz** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 6,8 | — | 0 de 10 |  | 12 % | -16 % |
| anota_o_asiste | Sí | 5,0 | — | 0 de 10 |  | 21 % | +5 % |
| tarjeta | Sí | 65,0 | — | 0 de 10 |  | 1 % | -15 % |
| asiste | Sí | 4,4 | — | 0 de 10 |  | 21 % | -10 % |
| remates | 1+ | 1,32 | 0,81 | 6 de 10 |  | 67 % | -12 % |
| remates | 2+ | 2,4 | 0,81 | 2 de 10 |  | 36 % | -13 % |
| remates | 3+ | 5,2 | 0,81 | 1 de 10 |  | 16 % | -15 % |
| remates | 4+ | 11,0 | 0,81 | 0 de 10 |  | 7 % | -25 % |
| remates | 5+ | 18,5 | 0,81 | 0 de 10 |  | 4 % | -30 % |
| al_arco | 1+ | 2,55 | 0,18 | 2 de 10 |  | 35 % | -12 % |
| al_arco | 2+ | 9,5 | 0,18 | 0 de 10 |  | 9 % | -19 % |
| al_arco | 3+ | 20,0 | 0,18 | 0 de 10 |  | 4 % | -27 % |

**Max** (visitante; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 7,1 | — | 1 de 6 | s/m | 11 % | -25 % |
| anota_o_asiste | Sí | 4,25 | — | 2 de 6 | s/m | 20 % | -15 % |
| tarjeta | Sí | 35,0 | — | 1 de 6 | s/m | 2 % | -21 % |
| asiste | Sí | 3,85 | — | 1 de 6 | s/m | 20 % | -21 % |
| remates | 1+ | 1,47 | 1,28 | 5 de 6 | s/m | 55 % | -20 % |
| remates | 2+ | 3,05 | 1,28 | 1 de 6 | s/m | 25 % | -23 % |
| remates | 3+ | 7,3 | 1,28 | 0 de 6 | s/m | 10 % | -29 % |
| remates | 4+ | 15,0 | 1,28 | 0 de 6 | s/m | 4 % | -34 % |
| remates | 5+ | 22,0 | 1,28 | 0 de 6 | s/m | 3 % | -37 % |
| al_arco | 1+ | 2,32 | 0,64 | 3 de 6 | s/m | 34 % | -21 % |
| al_arco | 2+ | 8,0 | 0,64 | 0 de 6 | s/m | 10 % | -24 % |
| al_arco | 3+ | 18,5 | 0,64 | 0 de 6 | s/m | 4 % | -31 % |

**Tulio Eduardo** (visitante; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 8,25 | — | 0 de 10 |  | 9 % | -25 % |
| anota_o_asiste | Sí | 5,6 | — | 1 de 10 |  | 16 % | -9 % |
| tarjeta | Sí | 35,0 | — | 0 de 10 |  | 2 % | -22 % |
| asiste | Sí | 4,4 | — | 1 de 10 |  | 18 % | -20 % |
| remates | 1+ | 1,17 | 2,0 | 8 de 10 | ✓ | 68 % | -20 % |
| remates | 2+ | 1,78 | 2,0 | 5 de 10 |  | 43 % | -23 % |
| remates | 3+ | 3,3 | 2,0 | 4 de 10 |  | 23 % | -23 % |
| remates | 4+ | 6,7 | 2,0 | 1 de 10 |  | 11 % | -26 % |
| remates | 5+ | 12,5 | 2,0 | 0 de 10 |  | 6 % | -31 % |
| remates | 6+ | 19,0 | 2,0 | 0 de 10 |  | 4 % | -34 % |
| al_arco | 1+ | 2,07 | 0,33 | 2 de 10 |  | 38 % | -21 % |
| al_arco | 2+ | 6,4 | 0,33 | 1 de 10 |  | 12 % | -25 % |
| al_arco | 3+ | 16,0 | 0,33 | 0 de 10 |  | 4 % | -30 % |
| al_arco | 4+ | 23,0 | 0,33 | 0 de 10 |  | 3 % | -35 % |

**Giovanni Augusto** (visitante; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 10,25 | — | 1 de 9 |  | 8 % | -15 % |
| anota_o_asiste | Sí | 3,7 | — | 3 de 9 |  | 25 % | -9 % |
| tarjeta | Sí | 37,0 | — | 1 de 9 |  | 2 % | -18 % |
| asiste | Sí | 3,15 | — | 3 de 9 |  | 26 % | -17 % |
| remates | 1+ | 1,47 | 0,68 | 6 de 9 |  | 60 % | -11 % |
| remates | 2+ | 3,05 | 0,68 | 0 de 9 |  | 29 % | -13 % |
| remates | 3+ | 7,3 | 0,68 | 0 de 9 |  | 11 % | -18 % |
| remates | 4+ | 15,0 | 0,68 | 0 de 9 |  | 5 % | -23 % |
| remates | 5+ | 22,0 | 0,68 | 0 de 9 |  | 3 % | -35 % |
| al_arco | 1+ | 2,52 | 0,45 | 4 de 9 |  | 35 % | -12 % |
| al_arco | 2+ | 9,25 | 0,45 | 0 de 9 |  | 9 % | -15 % |
| al_arco | 3+ | 20,0 | 0,45 | 0 de 9 |  | 3 % | -30 % |

**Bruno Tubarao** (visitante; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 10,75 | — | 0 de 7 |  | 7 % | -24 % |
| anota_o_asiste | Sí | 6,7 | — | 0 de 7 |  | 14 % | -7 % |
| tarjeta | Sí | 37,0 | — | 0 de 7 |  | 2 % | -20 % |
| asiste | Sí | 4,4 | — | 0 de 7 |  | 18 % | -22 % |
| remates | 1+ | 1,42 | 0,57 | 3 de 7 |  | 56 % | -20 % |
| remates | 2+ | 2,87 | 0,57 | 0 de 7 |  | 27 % | -24 % |
| remates | 3+ | 6,7 | 0,57 | 0 de 7 |  | 11 % | -27 % |
| remates | 4+ | 14,0 | 0,57 | 0 de 7 |  | 5 % | -31 % |
| remates | 5+ | 21,0 | 0,57 | 0 de 7 |  | 3 % | -33 % |
| al_arco | 1+ | 2,42 | 0,19 | 1 de 7 |  | 32 % | -22 % |
| al_arco | 2+ | 8,75 | 0,19 | 0 de 7 |  | 9 % | -24 % |
| al_arco | 3+ | 19,5 | 0,19 | 0 de 7 |  | 3 % | -32 % |

**Heitor** (visitante; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 10,75 | — | 0 de 4 | s/m | 8 % | -16 % |
| anota_o_asiste | Sí | 6,7 | — | 0 de 4 | s/m | 16 % | +9 % |
| tarjeta | Sí | 37,0 | — | 0 de 4 | s/m | 2 % | -18 % |
| asiste | Sí | 4,4 | — | 0 de 4 | s/m | 20 % | -13 % |
| remates | 1+ | 1,42 | 1,36 | 4 de 4 | s/m | 62 % | -12 % |
| remates | 2+ | 2,87 | 1,36 | 2 de 4 | s/m | 30 % | -13 % |
| remates | 3+ | 6,7 | 1,36 | 0 de 4 | s/m | 12 % | -19 % |
| remates | 4+ | 14,0 | 1,36 | 0 de 4 | s/m | 5 % | -27 % |
| remates | 5+ | 21,0 | 1,36 | 0 de 4 | s/m | 3 % | -32 % |
| al_arco | 1+ | 2,42 | 0,45 | 2 de 4 | s/m | 36 % | -13 % |
| al_arco | 2+ | 8,75 | 0,45 | 0 de 4 | s/m | 9 % | -17 % |
| al_arco | 3+ | 19,5 | 0,45 | 0 de 4 | s/m | 4 % | -27 % |

**David Antunes** (visitante; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 19,0 | — | 0 de 7 |  | 5 % | -14 % |
| anota_o_asiste | Sí | 11,0 | — | 0 de 7 |  | 12 % | +31 % |
| tarjeta | Sí | 23,0 | — | 1 de 7 |  | 4 % | -15 % |
| asiste | Sí | 5,1 | — | 0 de 7 |  | 18 % | -10 % |
| remates | 1+ | 1,75 | 0,6 | 3 de 7 |  | 51 % | -11 % |
| remates | 2+ | 4,45 | 0,6 | 0 de 7 |  | 19 % | -16 % |
| remates | 3+ | 11,25 | 0,6 | 0 de 7 |  | 7 % | -20 % |
| remates | 4+ | 20,0 | 0,6 | 0 de 7 |  | 3 % | -31 % |
| al_arco | 1+ | 3,3 | 0,0 | 0 de 7 |  | 27 % | -12 % |
| al_arco | 2+ | 15,0 | 0,0 | 0 de 7 |  | 5 % | -20 % |
| al_arco | 3+ | 24,0 | 0,0 | 0 de 7 |  | 3 % | -36 % |

**Bruno Matias** (visitante; titular 0,0)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 19,0 | — | 0 de 4 | s/m | — | — |
| anota_o_asiste | Sí | 11,0 | — | 0 de 4 | s/m | — | — |
| tarjeta | Sí | 35,0 | — | 0 de 4 | s/m | — | — |
| asiste | Sí | 5,1 | — | 0 de 4 | s/m | — | — |
| remates | 1+ | 1,82 | — | 2 de 4 | s/m | — | — |
| remates | 2+ | 4,85 | — | 0 de 4 | s/m | — | — |
| remates | 3+ | 12,5 | — | 0 de 4 | s/m | — | — |
| remates | 4+ | 21,0 | — | 0 de 4 | s/m | — | — |
| al_arco | 1+ | 3,3 | — | 0 de 4 | s/m | — | — |
| al_arco | 2+ | 15,0 | — | 0 de 4 | s/m | — | — |
| al_arco | 3+ | 24,0 | — | 0 de 4 | s/m | — | — |

**Eduardo Doma** (visitante; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 25,0 | — | 0 de 8 |  | 3 % | -14 % |
| anota_o_asiste | Sí | 21,0 | — | 0 de 8 |  | 4 % | -13 % |
| tarjeta | Sí | 30,0 | — | 2 de 8 |  | 3 % | -18 % |
| remates | 1+ | 2,5 | 0,36 | 3 de 8 |  | 35 % | -12 % |
| remates | 2+ | 9,25 | 0,36 | 0 de 8 |  | 9 % | -13 % |
| remates | 3+ | 20,0 | 0,36 | 0 de 8 |  | 4 % | -29 % |
| al_arco | 1+ | 4,0 | 0,12 | 1 de 8 |  | 22 % | -12 % |
| al_arco | 2+ | 20,0 | 0,12 | 0 de 8 |  | 4 % | -25 % |

**Victor Caetano** (visitante; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| anota | Sí | 25,0 | — | 0 de 3 | s/m | 3 % | -18 % |
| anota_o_asiste | Sí | 21,0 | — | 0 de 3 | s/m | 4 % | -17 % |
| tarjeta | Sí | 29,0 | — | 1 de 3 | s/m | 3 % | -6 % |
| remates | 1+ | 2,5 | 0,3 | 1 de 3 | s/m | 36 % | -11 % |
| remates | 2+ | 9,25 | 0,3 | 0 de 3 | s/m | 9 % | -14 % |
| remates | 3+ | 20,0 | 0,3 | 0 de 3 | s/m | 3 % | -30 % |
| al_arco | 1+ | 4,0 | 0,0 | 0 de 3 | s/m | 22 % | -13 % |
| al_arco | 2+ | 20,0 | 0,0 | 0 de 3 | s/m | 4 % | -21 % |

**Gabriel Werner** (visitante; titular 0,5)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| tarjeta | Sí | 50,0 | — | 0 de 3 | s/m | 2 % | -25 % |

**Agustín Rossi** (local; titular 0,9)

| Mercado | Escalón | Cuota | Esperado | X de n | Cumple | p modelo (inflada) | EV |
|---|---|---|---|---|---|---|---|
| tarjeta | Sí | 100,0 | — | 0 de 9 |  | 1 % | -5 % |

## Lectura
- **Matheus Aurelio atajadas 4+ @1,33** es la lectura «tipo usuario» del partido (favorito que domina → portero rival trabaja; 7 de 10 de la serie del puesto). Condición dura: once oficial con Matheus.
- **Pedro tiros al arco 1+ @1,06** y **Samuel Lino al arco 1+ @1,07**: cuotas de protección que no pagan; sus escalones 2+ (@1,39 y @1,42) tienen 4 y 5 de 10: no cumplen. Lino «anota o asiste» @1,28 (6 de 10) igual.
- **Tulio remates 1+ @1,17** (8 de 10, 1,96 remates por 90; está en los dos onces): la única que cumple; cuota baja.
- Arrascaeta (7 partidos, minutos cortos: 20, 26) y Paquetá (0,5: solo Flashscore) no tienen respaldo.
- Tarjeta de jugador: 23–100, sin regularidad (nadie pasa de 2 de 9 salvo Eduardo Doma 2 de 8 @30).

## Predicción comprobable (para el guion)
`{"tipo":"atajadas_mas","jugador":"portero visitante","linea":3.5}` (el portero de Chapecoense hace 4 o más atajadas).
