# Real Sociedad – Real Madrid · Jugadores
LaLiga · 2-dic-2026 13:00 Bogotá. Onces **probables**: Sofascore (2-dic 02:54 UTC) y Flashscore (03:09 UTC). **Madrid** coincide en 9 de 11 (Camavinga solo en Sofascore; Tchouaméni solo en Flashscore) y **Sociedad** en 7 (portero distinto: Marrero en Sofascore, Remiro en Flashscore; Guedes y Gorrotxategi solo Sofascore; Zakharyan y Ochieng solo Flashscore). Bajas: Madrid Bellingham (sanción), Endrick, Konaté, Rodrygo; Sociedad Aramburu (sanción), Barrenetxea, Herrera, Odriozola (Asencio sin lado fiable).

## Lectura de jugadores (`estrategias/jugadores.md` + `lectura_usuario.md`)
| # | Punto | Dato | Signo |
|---|---|---|---|
| 1 | Once | probable, no oficial; Sociedad con portero y mediocampo en duda | releer ~1 h antes |
| 2 | Esperado | tasa por 90 × minutos | — |
| 3 | Rival | Sociedad concede 12,6 remates y 4,4 al arco; Madrid concede 10,3 y 3,9 | + Mbappé, Vinícius |
| 4 | Guion | Madrid domina (nota y modelo): **Courtois** con poco trabajo y portero de Sociedad con mucho: el portero de Sociedad es la pata de atajadas de «tipo usuario» | ver abajo |
| 5 | Regularidad | los ✓ con titular 0,9 en ambas fuentes: Mbappé (remates 4+, al arco 2+, anota 1+, anota o asiste 1+), Valverde (remates 1+), Cucurella (faltas 1+, 3+), Güler (faltas 1+), Silva (faltas 1+), Martín (entradas), Sarr | — |

## Las que respaldan contexto + titular + historial
| Jugador | Línea | Cuota | X de n | Titular | Por qué |
|---|---|---|---|---|---|
| Kylian Mbappé (RM) | Tiros al arco 2+ | 1,44 | 8 de 10 ✓ | 0,9 | punta del equipo que domina; Sociedad concede 4,4 al arco; 4+ remates @1,36 (9 de 10 ✓) |
| Kylian Mbappé (RM) | Remates 4+ | 1,36 | 9 de 10 ✓ | 0,9 | esperado 4,76 |
| Kylian Mbappé (RM) | Anota 1+ | 1,31 | 9 de 10 ✓ | 0,9 | goleador: solo si el usuario lo pide; la previa pide goles |
| Vinícius Júnior (RM) | Remates 3+ | 1,42 | 4 de 6 | 0,9 | pocos partidos jugados (6): muestra pequeña |
| Álex Remiro / Unai Marrero (RSO) | Atajadas 4+ | 1,52 (Remiro) | 1 de 6 | 0,5 | lectura tipo usuario: portero de Sociedad con trabajo contra un Madrid que remata 7 al arco; **pata de portero no respaldada por la regularidad** y el portero titular no está confirmado (Sofascore dice Marrero, Flashscore Remiro): esperar el once |
| Thibaut Courtois (RM) | Atajadas 2+ | 1,18 | 6 de 9 | 0,9 | protección |
| Marc Cucurella (RM) | Faltas cometidas 1+ | 1,08 | 7 de 10 ✓ | 0,9 | protección |
| Federico Valverde (RM) | Remates 1+ | 1,28 | 7 de 9 ✓ | 0,9 | — |
| Arda Güler (RM) | Remates 1+ / faltas 1+ | 1,22 / 1,30 | 7 de 9 ✓ / 6 de 9 | 0,9 | — |

- Parejas «cualquiera de»: «Mbappé o Oyarzabal anota» @1,20; «Mbappé o Vinícius anota o asiste» @1,12; «Güler o Vinícius asiste» @1,87.
- Evitar: Oyarzabal (al arco 1+ @1,57, 6 de 9: no cumple), Soler, Guedes (titular 0,5), Tchouaméni y Camavinga (titular 0,5), Marrero/Remiro hasta saber quién juega; Vinícius al arco/atajadas de Courtois contra el guion.

**Predicción comprobable:** `{"tipo":"jugador_al_arco","jugador":"Kylian Mbappé","linea":2}`.

## Todas las líneas de Betano de este mercado
Fuente: `registro/lineas.csv` (extracto del partido) + `informes/<clave>_resultado.json` para las selecciones de cuota única. L/V = veces que se dio en los últimos 10 del local/visitante; D = directos; ✓ = ≥ 7 de 10 en ambos.

Formato de escalón: `k+ @cuota (X de n)`; ✓ = la ficha marca «cumple» (≥ 7 de n). «Titular» 0,9 = figura en los dos onces probables (Sofascore y Flashscore); 0,5 = solo en uno; 0,0 = baja o fuera del once. Esperado = tasa por 90 × minutos esperados (modelo). La p del modelo de jugador está inflada 7–26 pts: va solo como referencia.

#### Remates

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 2,06 | 1+ @1,30 (5 de 8) · 2+ @2,37 (3 de 8) · 3+ @5,40 (0 de 8) · 4+ @11,75 (0 de 8) · 5+ @19,50 (0 de 8) · 6+ @24,00 (0 de 8) | 68 % |
| Carlos Soler | L | 0,9 | 1,22 | 1+ @1,34 (4 de 7) · 2+ @2,55 (2 de 7) · 3+ @6,00 (1 de 7) · 4+ @13,00 (1 de 7) · 5+ @21,00 (0 de 7) | 66 % |
| Hector Fort | L | 0,9 | 1,23 | 1+ @1,88 (4 de 7) · 2+ @5,40 (1 de 7) · 3+ @14,00 (0 de 7) · 4+ @22,00 (0 de 7) | 47 % |
| Jon Martín | L | 0,9 | 0,32 | 1+ @1,88 (3 de 9) · 2+ @5,30 (0 de 9) · 3+ @14,00 (0 de 9) · 4+ @22,00 (0 de 9) | 47 % |
| Luka Sučić | L | 0,9 | 2,67 | 2+ @1,50 (5 de 9) · 3+ @2,42 (5 de 9) · 4+ @4,70 (1 de 9) · 5+ @9,25 (1 de 9) · 6+ @16,00 (0 de 9) · 7+ @21,00 (0 de 9) | 58 % |
| Mamadou Sarr | L | 0,9 | 0,56 | 1+ @2,10 (4 de 9) · 2+ @6,60 (1 de 9) · 3+ @16,50 (0 de 9) · 4+ @23,00 (0 de 9) | 42 % |
| Mikel Oyarzabal | L | 0,9 | 2,84 | 2+ @1,37 (5 de 9) · 3+ @2,12 (4 de 9) · 4+ @3,85 (3 de 9) · 5+ @7,40 (3 de 9) · 6+ @13,50 (1 de 9) · 7+ @19,50 (1 de 9) · 8+ @23,00 (0 de 9) | 64 % |
| Sergio Gómez | L | 0,9 | 0,72 | 1+ @2,07 (5 de 10) · 2+ @6,30 (1 de 10) · 3+ @16,00 (0 de 10) · 4+ @23,00 (0 de 10) | 43 % |
| Arsen Zakharyan | L | 0,5 | 5,04 | 1+ @1,13 (5 de 5) · 2+ @1,70 (3 de 5) · 3+ @3,10 (0 de 5) · 4+ @6,40 (0 de 5) · 5+ @12,50 (0 de 5) · 6+ @19,50 (0 de 5) · 7+ @23,00 (0 de 5) | 72 % |
| Gonçalo Guedes | L | 0,5 | 3,03 | 2+ @1,31 (8 de 10) ✓ · 3+ @1,98 (6 de 10) · 4+ @3,45 (2 de 10) · 5+ @6,50 (1 de 10) · 6+ @11,75 (1 de 10) · 7+ @18,00 (0 de 10) · 8+ @22,00 (0 de 10) | 60 % |
| Job Ochieng | L | 0,5 | 1,37 | 2+ @1,50 (0 de 7) · 3+ @2,42 (0 de 7) · 4+ @4,65 (0 de 7) · 5+ @9,25 (0 de 7) · 6+ @15,50 (0 de 7) · 7+ @21,00 (0 de 7) | 52 % |
| Jon Gorrotxategi | L | 0,5 | 0,62 | 1+ @1,67 (4 de 10) · 2+ @4,20 (1 de 10) · 3+ @11,00 (1 de 10) · 4+ @20,00 (0 de 10) | 47 % |
| Antonio Rüdiger | V | 0,9 | 0,25 | 1+ @1,72 (1 de 4) · 2+ @4,45 (0 de 4) · 3+ @11,75 (0 de 4) · 4+ @21,00 (0 de 4) | 52 % |
| Arda Güler | V | 0,9 | 2,72 | 2+ @1,19 (6 de 9) · 3+ @1,62 (4 de 9) · 4+ @2,55 (3 de 9) · 5+ @4,50 (2 de 9) · 6+ @8,25 (0 de 9) · 7+ @13,50 (0 de 9) · 8+ @19,50 (0 de 9) · 9+ @23,00 (0 de 9) | 74 % |
| Bernardo Silva | V | 0,9 | 0,89 | 2+ @1,45 (1 de 10) · 3+ @2,37 (0 de 10) · 4+ @4,55 (0 de 10) · 5+ @9,00 (0 de 10) · 6+ @15,50 (0 de 10) · 7+ @21,00 (0 de 10) | 61 % |
| Dean Huijsen | V | 0,9 | 0,24 | 1+ @1,72 (2 de 8) · 2+ @4,45 (0 de 8) · 3+ @11,75 (0 de 8) · 4+ @21,00 (0 de 8) | 51 % |
| Federico Valverde | V | 0,9 | 1,47 | 1+ @1,28 (7 de 9) ✓ · 2+ @2,30 (4 de 9) · 3+ @5,10 (1 de 9) · 4+ @11,25 (0 de 9) · 5+ @19,00 (0 de 9) · 6+ @23,00 (0 de 9) | 69 % |
| Kylian Mbappe | V | 0,9 | 4,76 | 4+ @1,36 (9 de 10) ✓ · 5+ @1,80 (6 de 10) · 6+ @2,62 (4 de 10) · 7+ @4,15 (2 de 10) · 8+ @6,70 (1 de 10) · 9+ @10,75 (1 de 10) · 10+ @15,50 (0 de 10) · 11+ @20,00 (0 de 10) | 64 % |
| Marc Cucurella | V | 0,9 | 0,43 | 1+ @1,70 (3 de 10) · 2+ @4,25 (1 de 10) · 3+ @11,25 (0 de 10) · 4+ @20,00 (0 de 10) | 52 % |
| Vinícius Júnior | V | 0,9 | 2,84 | 3+ @1,42 (4 de 6) · 4+ @2,02 (2 de 6) · 5+ @3,30 (0 de 6) · 6+ @5,70 (0 de 6) · 7+ @10,00 (0 de 6) · 8+ @15,50 (0 de 6) · 9+ @20,00 (0 de 6) | 61 % |
| Yan Diomande | V | 0,9 | 1,92 | 2+ @1,40 (4 de 10) · 3+ @2,20 (3 de 10) · 4+ @4,05 (1 de 10) · 5+ @7,80 (0 de 10) · 6+ @14,00 (0 de 10) · 7+ @20,00 (0 de 10) · 8+ @23,00 (0 de 10) | 62 % |
| Aurélien Tchouaméni | V | 0,5 | 0,77 | 1+ @1,38 (4 de 7) · 2+ @2,72 (1 de 7) · 3+ @6,70 (0 de 7) · 4+ @14,50 (0 de 7) · 5+ @22,00 (0 de 7) | 58 % |
| Eduardo Camavinga | V | 0,5 | 0,49 | 1+ @1,28 (2 de 8) · 2+ @2,30 (0 de 8) · 3+ @5,10 (0 de 8) · 4+ @11,25 (0 de 8) · 5+ @19,00 (0 de 8) · 6+ @23,00 (0 de 8) | 62 % |

#### Tiros al arco

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 1,03 | 1+ @1,93 (4 de 8) · 2+ @5,70 (0 de 8) · 3+ @15,00 (0 de 8) · 4+ @23,00 (0 de 8) | 46 % |
| Carlos Soler | L | 0,9 | 0,46 | 1+ @2,25 (2 de 7) · 2+ @7,30 (1 de 7) · 3+ @18,00 (0 de 7) · 4+ @24,00 (0 de 7) | 40 % |
| Hector Fort | L | 0,9 | 0,00 | 1+ @5,00 (0 de 7) · 2+ @19,50 (0 de 7) · 3+ @25,00 (0 de 7) | 18 % |
| Jon Martín | L | 0,9 | 0,00 | 1+ @5,00 (0 de 9) · 2+ @19,50 (0 de 9) · 3+ @25,00 (0 de 9) | 18 % |
| Luka Sučić | L | 0,9 | 1,12 | 1+ @1,72 (5 de 9) · 2+ @4,45 (3 de 9) · 3+ @11,75 (0 de 9) · 4+ @21,00 (0 de 9) | 51 % |
| Mamadou Sarr | L | 0,9 | 0,11 | 1+ @5,00 (1 de 9) · 2+ @19,50 (0 de 9) · 3+ @25,00 (0 de 9) | 18 % |
| Mikel Oyarzabal | L | 0,9 | 1,20 | 1+ @1,57 (6 de 9) · 2+ @3,60 (3 de 9) · 3+ @9,25 (2 de 9) · 4+ @18,50 (0 de 9) · 5+ @23,00 (0 de 9) | 56 % |
| Sergio Gómez | L | 0,9 | 0,48 | 1+ @3,05 (3 de 10) · 2+ @12,00 (1 de 10) · 3+ @23,00 (0 de 10) | 29 % |
| Arsen Zakharyan | L | 0,5 | 1,26 | 1+ @1,95 (2 de 5) · 2+ @5,70 (0 de 5) · 3+ @15,00 (0 de 5) · 4+ @23,00 (0 de 5) | 41 % |
| Gonçalo Guedes | L | 0,5 | 0,90 | 1+ @1,78 (6 de 10) · 2+ @4,75 (2 de 10) · 3+ @12,50 (0 de 10) · 4+ @21,00 (0 de 10) | 45 % |
| Job Ochieng | L | 0,5 | 0,34 | 1+ @1,85 (1 de 7) · 2+ @5,20 (0 de 7) · 3+ @13,50 (0 de 7) · 4+ @22,00 (0 de 7) | 42 % |
| Jon Gorrotxategi | L | 0,5 | 0,10 | 1+ @4,20 (1 de 10) · 2+ @17,50 (0 de 10) · 3+ @24,00 (0 de 10) | 19 % |
| Antonio Rüdiger | V | 0,9 | 0,25 | 1+ @3,50 (1 de 4) · 2+ @14,50 (0 de 4) · 3+ @24,00 (0 de 4) | 25 % |
| Arda Güler | V | 0,9 | 1,48 | 1+ @1,30 (6 de 9) · 2+ @2,37 (4 de 9) · 3+ @5,50 (2 de 9) · 4+ @12,00 (0 de 9) · 5+ @20,00 (0 de 9) | 69 % |
| Bernardo Silva | V | 0,9 | 0,25 | 1+ @1,53 (2 de 10) · 2+ @3,45 (0 de 10) · 3+ @9,00 (0 de 10) · 4+ @17,50 (0 de 10) · 5+ @23,00 (0 de 10) | 58 % |
| Dean Huijsen | V | 0,9 | 0,12 | 1+ @3,55 (1 de 8) · 2+ @14,50 (0 de 8) · 3+ @24,00 (0 de 8) | 25 % |
| Federico Valverde | V | 0,9 | 0,61 | 1+ @2,07 (5 de 9) · 2+ @6,50 (0 de 9) · 3+ @16,50 (0 de 9) · 4+ @23,00 (0 de 9) | 43 % |
| Kylian Mbappe | V | 0,9 | 2,33 | 2+ @1,44 (8 de 10) ✓ · 3+ @2,30 (6 de 10) · 4+ @4,30 (3 de 10) · 5+ @8,50 (0 de 10) · 6+ @15,00 (0 de 10) | 61 % |
| Marc Cucurella | V | 0,9 | 0,11 | 1+ @3,75 (1 de 10) · 2+ @15,50 (0 de 10) · 3+ @24,00 (0 de 10) | 24 % |
| Vinícius Júnior | V | 0,9 | 0,95 | 1+ @1,34 (3 de 6) · 2+ @2,57 (2 de 6) · 3+ @6,10 (0 de 6) · 4+ @13,50 (0 de 6) · 5+ @21,00 (0 de 6) | 66 % |
| Yan Diomande | V | 0,9 | 0,34 | 1+ @1,50 (3 de 10) · 2+ @3,25 (0 de 10) · 3+ @8,25 (0 de 10) · 4+ @17,00 (0 de 10) · 5+ @23,00 (0 de 10) | 59 % |
| Aurélien Tchouaméni | V | 0,5 | 0,46 | 1+ @3,05 (3 de 7) · 2+ @12,00 (0 de 7) · 3+ @22,00 (0 de 7) | 26 % |
| Eduardo Camavinga | V | 0,5 | 0,25 | 1+ @2,35 (1 de 8) · 2+ @8,00 (0 de 8) · 3+ @19,00 (0 de 8) · 4+ @24,00 (0 de 8) | 35 % |

#### Atajadas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Álex Remiro | L | 0,5 | 2,22 | 4+ @1,52 (1 de 6) · 5+ @2,12 (0 de 6) · 6+ @3,30 (0 de 6) · 7+ @5,50 (0 de 6) · 8+ @9,00 (0 de 6) | — |
| Thibaut Courtois | V | 0,9 | 2,17 | 2+ @1,18 (6 de 9) · 3+ @1,60 (5 de 9) · 4+ @2,47 (3 de 9) · 5+ @4,30 (1 de 9) · 6+ @7,70 (0 de 9) | — |

#### Faltas cometidas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 0,52 | 1+ @1,32 (2 de 8) · 2+ @2,42 (0 de 8) · 3+ @5,70 (0 de 8) · 4+ @12,50 (0 de 8) · 5+ @20,00 (0 de 8) | 67 % |
| Carlos Soler | L | 0,9 | 0,31 | 1+ @1,32 (2 de 7) · 2+ @2,42 (0 de 7) · 3+ @5,70 (0 de 7) · 4+ @12,50 (0 de 7) · 5+ @20,00 (0 de 7) | 67 % |
| Hector Fort | L | 0,9 | 0,98 | 1+ @1,40 (3 de 7) · 2+ @2,77 (1 de 7) · 3+ @6,80 (0 de 7) · 4+ @14,50 (0 de 7) · 5+ @22,00 (0 de 7) | 63 % |
| Jon Martín | L | 0,9 | 1,07 | 1+ @1,47 (6 de 9) · 2+ @3,10 (2 de 9) · 3+ @7,70 (1 de 9) · 4+ @16,00 (1 de 9) · 5+ @22,00 (0 de 9) | 61 % |
| Luka Sučić | L | 0,9 | 0,14 | 1+ @1,32 (1 de 9) · 2+ @2,42 (0 de 9) · 3+ @5,70 (0 de 9) · 4+ @12,50 (0 de 9) · 5+ @20,00 (0 de 9) | 68 % |
| Mamadou Sarr | L | 0,9 | 0,78 | 1+ @1,40 (5 de 9) · 2+ @2,77 (2 de 9) · 3+ @6,80 (0 de 9) · 4+ @14,50 (0 de 9) · 5+ @22,00 (0 de 9) | 64 % |
| Mikel Oyarzabal | L | 0,9 | 0,66 | 1+ @1,32 (4 de 9) · 2+ @2,42 (2 de 9) · 3+ @5,70 (0 de 9) · 4+ @12,50 (0 de 9) · 5+ @20,00 (0 de 9) | 67 % |
| Sergio Gómez | L | 0,9 | 0,72 | 1+ @1,44 (3 de 10) · 2+ @2,90 (2 de 10) · 3+ @7,30 (1 de 10) · 4+ @15,50 (0 de 10) · 5+ @22,00 (0 de 10) | 62 % |
| Arsen Zakharyan | L | 0,5 | 0,63 | 1+ @1,32 (1 de 5) · 2+ @2,50 (0 de 5) · 3+ @5,80 (0 de 5) · 4+ @12,50 (0 de 5) · 5+ @20,00 (0 de 5) | 61 % |
| Gonçalo Guedes | L | 0,5 | 1,01 | 1+ @1,40 (7 de 10) ✓ · 2+ @2,75 (2 de 10) · 3+ @6,70 (0 de 10) · 4+ @14,50 (0 de 10) · 5+ @22,00 (0 de 10) | 57 % |
| Job Ochieng | L | 0,5 | 3,08 | 1+ @1,10 (5 de 7) · 2+ @1,57 (3 de 7) · 3+ @2,62 (1 de 7) · 4+ @5,20 (0 de 7) · 5+ @10,25 (0 de 7) · 6+ @17,00 (0 de 7) · 7+ @22,00 (0 de 7) | 73 % |
| Jon Gorrotxategi | L | 0,5 | 1,23 | 1+ @1,25 (8 de 10) ✓ · 2+ @2,15 (3 de 10) · 3+ @4,65 (1 de 10) · 4+ @10,25 (0 de 10) · 5+ @18,00 (0 de 10) · 6+ @23,00 (0 de 10) | 64 % |
| Antonio Rüdiger | V | 0,9 | 0,76 | 1+ @1,67 (2 de 4) · 2+ @4,25 (1 de 4) · 3+ @11,25 (0 de 4) · 4+ @20,00 (0 de 4) | 53 % |
| Arda Güler | V | 0,9 | 0,00 | 1+ @1,65 (0 de 9) · 2+ @4,05 (0 de 9) · 3+ @10,75 (0 de 9) · 4+ @19,50 (0 de 9) · 5+ @24,00 (0 de 9) | 53 % |
| Bernardo Silva | V | 0,9 | 0,89 | 1+ @1,34 (4 de 10) · 2+ @2,50 (1 de 10) · 3+ @5,80 (1 de 10) · 4+ @12,50 (1 de 10) · 5+ @20,00 (0 de 10) | 67 % |
| Dean Huijsen | V | 0,9 | 0,47 | 1+ @1,45 (4 de 8) · 2+ @3,05 (0 de 8) · 3+ @7,50 (0 de 8) · 4+ @15,50 (0 de 8) · 5+ @22,00 (0 de 8) | 61 % |
| Federico Valverde | V | 0,9 | 0,49 | 1+ @1,52 (3 de 9) · 2+ @3,35 (1 de 9) · 3+ @8,50 (0 de 9) · 4+ @17,50 (0 de 9) · 5+ @23,00 (0 de 9) | 58 % |
| Kylian Mbappe | V | 0,9 | 0,18 | 1+ @1,52 (2 de 10) · 2+ @3,35 (0 de 10) · 3+ @8,50 (0 de 10) · 4+ @17,50 (0 de 10) · 5+ @23,00 (0 de 10) | 58 % |
| Marc Cucurella | V | 0,9 | 2,13 | 1+ @1,08 (7 de 10) ✓ · 2+ @1,50 (6 de 10) · 3+ @2,50 (4 de 10) · 4+ @4,80 (2 de 10) · 5+ @9,50 (1 de 10) · 6+ @16,00 (0 de 10) · 7+ @22,00 (0 de 10) | 82 % |
| Vinícius Júnior | V | 0,9 | 0,38 | 1+ @1,38 (1 de 6) · 2+ @2,67 (1 de 6) · 3+ @6,50 (0 de 6) · 4+ @14,00 (0 de 6) · 5+ @21,00 (0 de 6) | 64 % |
| Yan Diomande | V | 0,9 | 0,90 | 1+ @1,37 (4 de 10) · 2+ @2,62 (2 de 10) · 3+ @6,30 (2 de 10) · 4+ @13,50 (0 de 10) · 5+ @21,00 (0 de 10) | 64 % |
| Aurélien Tchouaméni | V | 0,5 | 0,92 | 1+ @1,42 (5 de 7) · 2+ @2,90 (1 de 7) · 3+ @7,10 (0 de 7) · 4+ @15,00 (0 de 7) · 5+ @22,00 (0 de 7) | 56 % |
| Eduardo Camavinga | V | 0,5 | 2,96 | 2+ @1,47 (2 de 8) · 3+ @2,37 (2 de 8) · 4+ @4,60 (2 de 8) · 5+ @9,00 (2 de 8) · 6+ @15,50 (1 de 8) · 7+ @21,00 (0 de 8) | 53 % |

#### Entradas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 2,32 | 2+ @1,35 (2 de 8) · 3+ @2,02 (1 de 8) · 4+ @3,60 (1 de 8) · 5+ @6,70 (0 de 8) · 6+ @12,00 (0 de 8) | 66 % |
| Carlos Soler | L | 0,9 | 0,76 | 1+ @1,10 (4 de 7) · 2+ @1,57 (1 de 7) · 3+ @2,65 (0 de 7) · 4+ @5,10 (0 de 7) · 5+ @10,00 (0 de 7) | 81 % |
| Hector Fort | L | 0,9 | 2,45 | 2+ @1,33 (2 de 7) · 3+ @2,00 (1 de 7) · 4+ @3,45 (1 de 7) · 5+ @6,40 (1 de 7) · 6+ @11,50 (0 de 7) | 67 % |
| Jon Martín | L | 0,9 | 2,04 | 1+ @1,12 (8 de 9) ✓ · 2+ @1,62 (6 de 9) · 3+ @2,87 (4 de 9) · 4+ @5,70 (1 de 9) · 5+ @11,00 (0 de 9) | 80 % |
| Luka Sučić | L | 0,9 | 0,84 | 1+ @1,10 (5 de 9) · 2+ @1,57 (1 de 9) · 3+ @2,65 (0 de 9) · 4+ @5,10 (0 de 9) · 5+ @10,00 (0 de 9) | 81 % |
| Mamadou Sarr | L | 0,9 | 1,78 | 1+ @1,11 (7 de 9) ✓ · 2+ @1,57 (3 de 9) · 3+ @2,67 (2 de 9) · 4+ @5,20 (2 de 9) · 5+ @10,00 (2 de 9) | 80 % |
| Mikel Oyarzabal | L | 0,9 | 0,44 | 1+ @1,50 (4 de 9) · 2+ @3,20 (0 de 9) · 3+ @7,80 (0 de 9) · 4+ @16,00 (0 de 9) · 5+ @22,00 (0 de 9) | 60 % |
| Sergio Gómez | L | 0,9 | 1,55 | 2+ @1,39 (3 de 10) · 3+ @2,12 (3 de 10) · 4+ @3,85 (1 de 10) · 5+ @7,30 (0 de 10) · 6+ @13,00 (0 de 10) | 64 % |
| Arsen Zakharyan | L | 0,5 | 0,00 | 1+ @1,18 (0 de 5) · 2+ @1,85 (0 de 5) · 3+ @3,55 (0 de 5) · 4+ @7,40 (0 de 5) · 5+ @14,00 (0 de 5) | 69 % |
| Gonçalo Guedes | L | 0,5 | 0,78 | 1+ @1,26 (5 de 10) · 2+ @2,18 (1 de 10) · 3+ @4,65 (1 de 10) · 4+ @10,00 (0 de 10) · 5+ @17,50 (0 de 10) | 64 % |
| Job Ochieng | L | 0,5 | 2,39 | 1+ @1,11 (4 de 7) · 2+ @1,57 (3 de 7) · 3+ @2,70 (0 de 7) · 4+ @5,20 (0 de 7) · 5+ @10,25 (0 de 7) | 73 % |
| Jon Gorrotxategi | L | 0,5 | 2,57 | 2+ @1,26 (7 de 10) ✓ · 3+ @1,80 (6 de 10) · 4+ @2,95 (2 de 10) · 5+ @5,30 (0 de 10) · 6+ @9,50 (0 de 10) | 62 % |
| Antonio Rüdiger | V | 0,9 | 0,25 | 1+ @1,26 (1 de 4) · 2+ @2,18 (0 de 4) · 3+ @4,65 (0 de 4) · 4+ @10,00 (0 de 4) · 5+ @17,50 (0 de 4) | 71 % |
| Arda Güler | V | 0,9 | 1,61 | 1+ @1,22 (7 de 9) ✓ · 2+ @2,02 (4 de 9) · 3+ @4,15 (2 de 9) · 4+ @8,75 (0 de 9) · 5+ @16,00 (0 de 9) | 73 % |
| Bernardo Silva | V | 0,9 | 1,27 | 1+ @1,16 (8 de 10) ✓ · 2+ @1,78 (2 de 10) · 3+ @3,35 (0 de 10) · 4+ @6,90 (0 de 10) · 5+ @13,00 (0 de 10) | 77 % |
| Dean Huijsen | V | 0,9 | 1,07 | 1+ @1,18 (5 de 8) · 2+ @1,87 (3 de 8) · 3+ @3,60 (1 de 8) · 4+ @7,60 (0 de 8) · 5+ @14,50 (0 de 8) | 75 % |
| Federico Valverde | V | 0,9 | 1,59 | 1+ @1,15 (6 de 9) · 2+ @1,75 (3 de 9) · 3+ @3,20 (3 de 9) · 4+ @6,50 (1 de 9) · 5+ @12,50 (0 de 9) | 77 % |
| Kylian Mbappe | V | 0,9 | 0,00 | 1+ @1,60 (0 de 10) · 2+ @3,65 (0 de 10) · 3+ @9,25 (0 de 10) · 4+ @18,00 (0 de 10) | 56 % |
| Marc Cucurella | V | 0,9 | 3,30 | 3+ @1,44 (7 de 10) ✓ · 4+ @2,05 (4 de 10) · 5+ @3,35 (1 de 10) · 6+ @5,70 (1 de 10) · 7+ @9,75 (1 de 10) | 61 % |
| Vinícius Júnior | V | 0,9 | 1,32 | 1+ @1,34 (3 de 6) · 2+ @2,45 (3 de 6) · 3+ @5,70 (1 de 6) · 4+ @12,50 (0 de 6) · 5+ @20,00 (0 de 6) | 67 % |
| Yan Diomande | V | 0,9 | 2,26 | 1+ @1,09 (7 de 10) ✓ · 2+ @1,52 (7 de 10) ✓ · 3+ @2,50 (3 de 10) · 4+ @4,70 (1 de 10) · 5+ @9,00 (1 de 10) | 81 % |
| Aurélien Tchouaméni | V | 0,5 | 2,31 | 1+ @1,11 (6 de 7) · 2+ @1,57 (3 de 7) · 3+ @2,67 (2 de 7) · 4+ @5,20 (2 de 7) · 5+ @10,00 (1 de 7) | 73 % |
| Eduardo Camavinga | V | 0,5 | 4,20 | 3+ @1,27 (2 de 8) · 4+ @1,67 (2 de 8) · 5+ @2,47 (1 de 8) · 6+ @3,95 (1 de 8) · 7+ @6,60 (1 de 8) | 61 % |

#### Anota

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 15 % (p) | 1+ @5,30 (2 de 8) | 16 % |
| Carlos Soler | L | 0,9 | 15 % (p) | 1+ @5,30 (0 de 7) | 16 % |
| Hector Fort | L | 0,9 | 9 % (p) | 1+ @9,00 (0 de 7) | 9 % |
| Jon Martín | L | 0,9 | 9 % (p) | 1+ @9,00 (0 de 9) | 10 % |
| Luka Sučić | L | 0,9 | 25 % (p) | 1+ @3,15 (3 de 9) | 27 % |
| Mamadou Sarr | L | 0,9 | 7 % (p) | 1+ @12,00 (1 de 9) | 7 % |
| Mikel Oyarzabal | L | 0,9 | 26 % (p) | 1+ @3,10 (2 de 9) | 28 % |
| Sergio Gómez | L | 0,9 | 9 % (p) | 1+ @9,00 (1 de 10) | 10 % |
| Arsen Zakharyan | L | 0,5 | 10 % (p) | 1+ @5,00 (1 de 5) | 15 % |
| Gonçalo Guedes | L | 0,5 | 13 % (p) | 1+ @3,85 (2 de 10) | 20 % |
| Job Ochieng | L | 0,5 | 12 % (p) | 1+ @4,25 (0 de 7) | 18 % |
| Jon Gorrotxategi | L | 0,5 | 6 % (p) | 1+ @9,00 (0 de 10) | 9 % |
| Antonio Rüdiger | V | 0,9 | 11 % (p) | 1+ @7,20 (1 de 4) | 12 % |
| Arda Güler | V | 0,9 | 28 % (p) | 1+ @2,87 (3 de 9) | 29 % |
| Bernardo Silva | V | 0,9 | 13 % (p) | 1+ @5,80 (1 de 10) | 14 % |
| Dean Huijsen | V | 0,9 | 11 % (p) | 1+ @7,20 (0 de 8) | 12 % |
| Federico Valverde | V | 0,9 | 14 % (p) | 1+ @5,80 (3 de 9) | 15 % |
| Kylian Mbappe | V | 0,9 | 62 % (p) | 1+ @1,31 (9 de 10) ✓ | 65 % |
| Marc Cucurella | V | 0,9 | 8 % (p) | 1+ @9,75 (0 de 10) | 9 % |
| Vinícius Júnior | V | 0,9 | 38 % (p) | 1+ @2,12 (1 de 6) | 40 % |
| Yan Diomande | V | 0,9 | 30 % (p) | 1+ @2,70 (3 de 10) | 31 % |
| Aurélien Tchouaméni | V | 0,5 | 8 % (p) | 1+ @6,10 (0 de 7) | 12 % |
| Eduardo Camavinga | V | 0,5 | 5 % (p) | 1+ @9,75 (0 de 8) | 8 % |

#### Anota o asiste

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 26 % (p) | 1+ @3,75 (3 de 8) | 24 % |
| Carlos Soler | L | 0,9 | 30 % (p) | 1+ @3,25 (0 de 7) | 28 % |
| Hector Fort | L | 0,9 | 22 % (p) | 1+ @5,10 (1 de 7) | 19 % |
| Jon Martín | L | 0,9 | 19 % (p) | 1+ @6,50 (1 de 9) | 15 % |
| Luka Sučić | L | 0,9 | 32 % (p) | 1+ @2,72 (3 de 9) | 32 % |
| Mamadou Sarr | L | 0,9 | 15 % (p) | 1+ @9,75 (1 de 9) | 11 % |
| Mikel Oyarzabal | L | 0,9 | 38 % (p) | 1+ @2,32 (4 de 9) | 38 % |
| Sergio Gómez | L | 0,9 | 23 % (p) | 1+ @4,85 (2 de 10) | 19 % |
| Arsen Zakharyan | L | 0,5 | 18 % (p) | 1+ @3,40 (1 de 5) | 23 % |
| Gonçalo Guedes | L | 0,5 | 21 % (p) | 1+ @2,77 (4 de 10) | 28 % |
| Job Ochieng | L | 0,5 | 25 % (p) | 1+ @2,42 (1 de 7) | 33 % |
| Jon Gorrotxategi | L | 0,5 | 14 % (p) | 1+ @5,40 (1 de 10) | 16 % |
| Antonio Rüdiger | V | 0,9 | 21 % (p) | 1+ @5,50 (1 de 4) | 17 % |
| Arda Güler | V | 0,9 | 54 % (p) | 1+ @1,67 (6 de 9) | 53 % |
| Bernardo Silva | V | 0,9 | 35 % (p) | 1+ @2,77 (1 de 10) | 32 % |
| Dean Huijsen | V | 0,9 | 21 % (p) | 1+ @5,50 (0 de 8) | 17 % |
| Federico Valverde | V | 0,9 | 31 % (p) | 1+ @3,25 (3 de 9) | 28 % |
| Kylian Mbappe | V | 0,9 | 67 % (p) | 1+ @1,25 (10 de 10) ✓ | 69 % |
| Marc Cucurella | V | 0,9 | 25 % (p) | 1+ @4,40 (1 de 10) | 22 % |
| Vinícius Júnior | V | 0,9 | 52 % (p) | 1+ @1,70 (1 de 6) | 51 % |
| Yan Diomande | V | 0,9 | 52 % (p) | 1+ @1,75 (4 de 10) | 50 % |
| Aurélien Tchouaméni | V | 0,5 | 16 % (p) | 1+ @4,10 (1 de 7) | 20 % |
| Eduardo Camavinga | V | 0,5 | 17 % (p) | 1+ @4,20 (1 de 8) | 20 % |

#### Asiste

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | — | 1+ @6,60 (1 de 8) | 14 % |
| Carlos Soler | L | 0,9 | — | 1+ @5,20 (0 de 7) | 17 % |
| Hector Fort | L | 0,9 | — | 1+ @6,70 (1 de 7) | 14 % |
| Jon Martín | L | 0,9 | — | 1+ @9,00 (1 de 9) | 10 % |
| Luka Sučić | L | 0,9 | — | 1+ @7,60 (0 de 9) | 11 % |
| Mamadou Sarr | L | 0,9 | — | 1+ @10,75 (0 de 9) | 9 % |
| Mikel Oyarzabal | L | 0,9 | — | 1+ @4,85 (2 de 9) | 18 % |
| Sergio Gómez | L | 0,9 | — | 1+ @6,30 (1 de 10) | 14 % |
| Arsen Zakharyan | L | 0,5 | — | 1+ @6,10 (0 de 5) | 13 % |
| Gonçalo Guedes | L | 0,5 | — | 1+ @5,40 (2 de 10) | 15 % |
| Job Ochieng | L | 0,5 | — | 1+ @3,70 (1 de 7) | 22 % |
| Jon Gorrotxategi | L | 0,5 | — | 1+ @7,20 (1 de 10) | 11 % |
| Antonio Rüdiger | V | 0,9 | — | 1+ @9,00 (0 de 4) | 10 % |
| Arda Güler | V | 0,9 | — | 1+ @2,42 (4 de 9) | 37 % |
| Bernardo Silva | V | 0,9 | — | 1+ @3,85 (0 de 10) | 23 % |
| Dean Huijsen | V | 0,9 | — | 1+ @9,00 (0 de 8) | 10 % |
| Federico Valverde | V | 0,9 | — | 1+ @4,85 (0 de 9) | 19 % |
| Kylian Mbappe | V | 0,9 | — | 1+ @4,40 (3 de 10) | 19 % |
| Marc Cucurella | V | 0,9 | — | 1+ @5,40 (1 de 10) | 17 % |
| Vinícius Júnior | V | 0,9 | — | 1+ @3,75 (0 de 6) | 23 % |
| Yan Diomande | V | 0,9 | — | 1+ @2,80 (3 de 10) | 32 % |
| Aurélien Tchouaméni | V | 0,5 | — | 1+ @6,70 (1 de 7) | 12 % |
| Eduardo Camavinga | V | 0,5 | — | 1+ @5,10 (1 de 8) | 16 % |

#### Tarjeta

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Benat Turrientes | L | 0,9 | 9 % (p) | 1+ @9,25 (1 de 8) | 9 % |
| Carlos Soler | L | 0,9 | 6 % (p) | 1+ @14,00 (1 de 7) | 6 % |
| Hector Fort | L | 0,9 | 6 % (p) | 1+ @15,00 (0 de 7) | 6 % |
| Jon Martín | L | 0,9 | 5 % (p) | 1+ @14,50 (3 de 9) | 6 % |
| Luka Sučić | L | 0,9 | 6 % (p) | 1+ @14,00 (1 de 9) | 6 % |
| Mamadou Sarr | L | 0,9 | 11 % (p) | 1+ @7,50 (5 de 9) | 12 % |
| Mikel Oyarzabal | L | 0,9 | 5 % (p) | 1+ @16,50 (2 de 9) | 5 % |
| Sergio Gómez | L | 0,9 | 6 % (p) | 1+ @15,00 (0 de 10) | 6 % |
| Arsen Zakharyan | L | 0,5 | 3 % (p) | 1+ @16,50 (0 de 5) | 5 % |
| Gonçalo Guedes | L | 0,5 | 3 % (p) | 1+ @16,50 (1 de 10) | 5 % |
| Job Ochieng | L | 0,5 | 3 % (p) | 1+ @18,00 (0 de 7) | 4 % |
| Jon Gorrotxategi | L | 0,5 | 4 % (p) | 1+ @13,00 (1 de 10) | 6 % |
| Unai Marrero | L | 0,5 | 2 % (p) | 1+ @24,00 (1 de 4) | 3 % |
| Álex Remiro | L | 0,5 | 2 % (p) | 1+ @24,00 (1 de 6) | 3 % |
| Antonio Rüdiger | V | 0,9 | 5 % (p) | 1+ @17,00 (1 de 4) | 5 % |
| Arda Güler | V | 0,9 | 4 % (p) | 1+ @21,00 (0 de 9) | 4 % |
| Bernardo Silva | V | 0,9 | 4 % (p) | 1+ @19,00 (1 de 10) | 4 % |
| Dean Huijsen | V | 0,9 | 9 % (p) | 1+ @8,50 (2 de 8) | 10 % |
| Federico Valverde | V | 0,9 | 5 % (p) | 1+ @16,50 (0 de 9) | 5 % |
| Kylian Mbappe | V | 0,9 | 6 % (p) | 1+ @14,00 (2 de 10) | 6 % |
| Marc Cucurella | V | 0,9 | 6 % (p) | 1+ @15,50 (2 de 10) | 6 % |
| Thibaut Courtois | V | 0,9 | 3 % (p) | 1+ @28,00 (0 de 9) | 3 % |
| Vinícius Júnior | V | 0,9 | 8 % (p) | 1+ @10,50 (0 de 6) | 8 % |
| Yan Diomande | V | 0,9 | 4 % (p) | 1+ @20,00 (1 de 10) | 4 % |
| Aurélien Tchouaméni | V | 0,5 | 4 % (p) | 1+ @14,00 (2 de 7) | 5 % |
| Eduardo Camavinga | V | 0,5 | 4 % (p) | 1+ @14,50 (1 de 8) | 5 % |

#### Parejas «cualquiera de los jugadores…» (Betano; p del modelo inflada, sin regularidad conjunta)

| Pareja | Mercado | Cuota | p modelo | EV |
|---|---|---|---|---|
| Kylian Mbappe o Mikel Oyarzabal | anota | 1,20 | 74 % | -11 % |
| Kylian Mbappe o Luka Sučić | anota | 1,21 | 73 % | -12 % |
| Kylian Mbappe o Gonçalo Guedes | anota | 1,23 | 71 % | -13 % |
| Vinícius Júnior o Yan Diomande | anota | 1,53 | 57 % | -13 % |
| Vinícius Júnior o Arda Güler | anota | 1,55 | 56 % | -13 % |
| Yan Diomande o Arda Güler | anota | 1,75 | 50 % | -13 % |
| Vinícius Júnior o Carlos Soler | anota | 1,80 | 49 % | -12 % |
| Mikel Oyarzabal o Luka Sučić | anota | 1,91 | 45 % | -14 % |
| Vinícius Júnior o Sergio Gómez | anota | 1,93 | 45 % | -13 % |
| Mikel Oyarzabal o Gonçalo Guedes | anota | 2,07 | 40 % | -16 % |
| Luka Sučić o Gonçalo Guedes | anota | 2,10 | 39 % | -17 % |
| Yan Diomande o Carlos Soler | anota | 2,10 | 42 % | -13 % |
| Arda Güler o Carlos Soler | anota | 2,18 | 40 % | -13 % |
| Yan Diomande o Sergio Gómez | anota | 2,35 | 37 % | -12 % |
| Arda Güler o Sergio Gómez | anota | 2,45 | 36 % | -12 % |
| Carlos Soler o Sergio Gómez | anota | 3,80 | 23 % | -13 % |
| Kylian Mbappe o Vinícius Júnior | anota_o_asiste | 1,12 | 80 % | -11 % |
| Kylian Mbappe o Arda Güler | anota_o_asiste | 1,14 | 79 % | -10 % |
| Kylian Mbappe o Yan Diomande | anota_o_asiste | 1,14 | 79 % | -10 % |
| Arda Güler o Vinícius Júnior | anota_o_asiste | 1,27 | 72 % | -9 % |
| Arda Güler o Yan Diomande | anota_o_asiste | 1,28 | 71 % | -9 % |
| Yan Diomande o Vinícius Júnior | anota_o_asiste | 1,30 | 70 % | -9 % |
| Mikel Oyarzabal o Luka Sučić | anota_o_asiste | 1,75 | 51 % | -10 % |
| Mikel Oyarzabal o Gonçalo Guedes | anota_o_asiste | 1,80 | 49 % | -12 % |
| Gonçalo Guedes o Luka Sučić | anota_o_asiste | 1,87 | 46 % | -14 % |
| Dean Huijsen o Mamadou Sarr | tarjeta | 1,50 | 48 % | -28 % |
| Mamadou Sarr o Vinícius Júnior | tarjeta | 1,60 | 45 % | -29 % |
| Dean Huijsen o Vinícius Júnior | tarjeta | 1,70 | 42 % | -29 % |
| Kylian Mbappe o Jon Gorrotxategi | tarjeta | 2,32 | 30 % | -31 % |
| Aurélien Tchouaméni o Jon Gorrotxategi | tarjeta | 2,32 | 29 % | -33 % |
| Kylian Mbappe o Aurélien Tchouaméni | tarjeta | 2,37 | 29 % | -31 % |
| Arda Güler o Yan Diomande | asiste | 1,67 | 54 % | -10 % |
| Arda Güler o Vinícius Júnior | asiste | 1,87 | 48 % | -9 % |
| Arda Güler o Bernardo Silva | asiste | 1,88 | 48 % | -9 % |
| Yan Diomande o Vinícius Júnior | asiste | 2,02 | 45 % | -9 % |
| Yan Diomande o Bernardo Silva | asiste | 2,05 | 44 % | -9 % |
| Vinícius Júnior o Bernardo Silva | asiste | 2,40 | 38 % | -9 % |
| Kylian Mbappe o Mikel Oyarzabal | asiste | 3,00 | 29 % | -12 % |
| Kylian Mbappe o Federico Valverde | asiste | 3,00 | 30 % | -10 % |
| Kylian Mbappe o Carlos Soler | asiste | 3,10 | 29 % | -10 % |
| Mikel Oyarzabal o Federico Valverde | asiste | 3,20 | 30 % | -5 % |
| Mikel Oyarzabal o Carlos Soler | asiste | 3,30 | 27 % | -9 % |
| Federico Valverde o Carlos Soler | asiste | 3,30 | 30 % | -2 % |

## Límites
Una sola lectura de cuotas de Betano (1-dic ~21:55 Bogotá; archivo leído 2-dic 02:53 UTC); onces probables (Sofascore + Flashscore), no oficiales: releer ~1 h antes; tarjetas: Betano cuenta puntos (roja = 2) y la serie de la ficha solo trae amarillas (queda por debajo si hubo rojas); «entradas» de Sofascore no son idénticas a las de Betano; 1T/2T sin estadística por tiempo (solo modelo y mercado, sin «X de 10»); modelo de jugador inflado 7–26 pts (su p no se usa como argumento); los criterios de las fichas de estrategia son de tipsters sin resultados verificados; EV = p·cuota − 1 se informa, no manda; el colchón es informativo y no excluye ninguna línea.
