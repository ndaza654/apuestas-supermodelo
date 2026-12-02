# Aston Villa – Everton · Jugadores
Premier League · 2-dic-2026 15:15 Bogotá. Onces **probables**: Sofascore (`/lineups`, 2-dic 02:57 UTC) y Flashscore (pestaña Lineups, 03:09 UTC). Coinciden en 9 de 11 por lado; «titular 0,9» = en los dos, «0,5» = solo en uno (Villa: Goretzka/Mbaye solo Sofascore, Joao Gomes/Alysson solo Flashscore; Everton: Röhl/George/O'Brien J. solo Sofascore, Dibling/Grealish solo Flashscore). Bajas: Everton sin Tarkowski (roja) y Nørgaard; Villa sin Onana y Ruggeri.

## Lectura de jugadores (`estrategias/jugadores.md` + `lectura_usuario.md`)
| # | Punto | Dato | Signo |
|---|---|---|---|
| 1 | Once | probable, no oficial; ver titularidad arriba | releer ~1 h antes |
| 2 | Esperado | tasa por 90 × minutos (modelo, ~80 min) | — |
| 3 | Rival | Everton concede 16,8 remates por partido (rematadores de Villa +); Villa concede 4,8 al arco (Barry +) | + Jackson, Manzambi, Barry |
| 4 | Guion | Villa algo superior (modelo 17 contra 12 remates; 5,2 contra 3,8 al arco) → **Pickford** con trabajo; partido parejo → Suzuki también | + Pickford atajadas 3+ |
| 5 | Regularidad | ver tabla; los ✓ con titular 0,9 son Barry (remates 2+, al arco 1+), Garner (remates 1+, faltas 1+), Kamara (faltas 1+) | — |

## Las que respaldan contexto + titular + historial
| Jugador | Línea | Cuota | X de n | Titular | Por qué |
|---|---|---|---|---|---|
| Thierno Barry (EVE) | Tiros al arco 1+ | 1,34 | 9 de 10 ✓ | 0,9 (ambas fuentes) | delantero centro titular; Everton llega 4,6 al arco por partido y Villa concede 4,8 |
| Thierno Barry (EVE) | Remates 2+ | 1,24 | 9 de 10 ✓ | 0,9 | esperado 2,79 |
| Jordan Pickford (EVE) | Atajadas 3+ | 1,42 | 5 de 10 | 0,9 | lectura tipo usuario: Villa remata más (modelo 5,2 al arco de Villa); esperado 2,84 atajadas; regularidad solo 5 de 10 → contexto, no números |
| James Garner (EVE) | Faltas cometidas 1+ | 1,26 | 7 de 10 ✓ | 0,9 | mediocampista del equipo que defenderá más |
| Boubacar Kamara (AVL) | Faltas cometidas 1+ | 1,10 | 7 de 8 ✓ | 0,9 | pivote; cuota de protección |
| Nicolas Jackson (AVL) | Tiros al arco 1+ | 1,21 | 6 de 9 | 0,9 | 9 del equipo que remata más; no cumple (6 de 9) |
| James Garner (EVE) | Remates 1+ | 1,36 | 7 de 10 ✓ | 0,9 | — |
| Kiernan Dewsbury-Hall (EVE) | Remates 1+ | 1,14 | 9 de 10 ✓ | 0,5 | solo en el once de Sofascore: esperar el oficial |

- Parejas: «Nicolas Jackson o Thierno Barry anota» @1,33 (Jackson anotó 3 de 9, Barry 5 de 10; goleador no es foco salvo que el usuario lo pida). «Jackson o Barry anota o asiste» @1,24.
- Evitar: jugadores con titular 0,5 hasta el once oficial (Goretzka, Alysson, Dewsbury-Hall, Grealish, Dibling, George); Suzuki atajadas 2+ @1,30 (6 de 9) solo si el guion fuera de Everton dominando.

**Predicción comprobable:** `{"tipo":"jugador_al_arco","jugador":"Thierno Barry","linea":1}`, `{"tipo":"atajadas","jugador":"Jordan Pickford","linea":3}`.

## Todas las líneas de Betano de este mercado
Fuente: `registro/lineas.csv` (extracto del partido) + `informes/<clave>_resultado.json` para las selecciones de cuota única. L/V = veces que se dio en los últimos 10 del local/visitante; D = directos; ✓ = ≥ 7 de 10 en ambos.

Formato de escalón: `k+ @cuota (X de n)`; ✓ = la ficha marca «cumple» (≥ 7 de n). «Titular» 0,9 = figura en los dos onces probables (Sofascore y Flashscore); 0,5 = solo en uno; 0,0 = baja o fuera del once. Esperado = tasa por 90 × minutos esperados (modelo). La p del modelo de jugador está inflada 7–26 pts: va solo como referencia.

#### Remates

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 0,34 | 1+ @1,47 (2 de 8) · 2+ @3,10 (1 de 8) · 3+ @7,70 (0 de 8) · 4+ @16,00 (0 de 8) · 5+ @22,00 (0 de 8) | 60 % |
| Ian Maatsen | L | 0,9 | 0,78 | 1+ @1,28 (4 de 8) · 2+ @2,30 (3 de 8) · 3+ @5,10 (0 de 8) · 4+ @11,25 (0 de 8) · 5+ @19,00 (0 de 8) · 6+ @23,00 (0 de 8) | 69 % |
| Johan Manzambi | L | 0,9 | 2,25 | 3+ @1,29 (2 de 8) · 4+ @1,75 (1 de 8) · 5+ @2,65 (1 de 8) · 6+ @4,40 (0 de 8) · 7+ @7,50 (0 de 8) · 8+ @12,50 (0 de 8) · 9+ @17,50 (0 de 8) · 10+ @22,00 (0 de 8) | 67 % |
| John McGinn | L | 0,9 | 0,88 | 1+ @1,26 (6 de 10) · 2+ @2,20 (1 de 10) · 3+ @4,85 (0 de 10) · 4+ @10,75 (0 de 10) · 5+ @18,50 (0 de 10) · 6+ @23,00 (0 de 10) | 70 % |
| Nicolas Jackson | L | 0,9 | 2,27 | 3+ @1,44 (4 de 9) · 4+ @2,07 (2 de 9) · 5+ @3,40 (0 de 9) · 6+ @5,90 (0 de 9) · 7+ @10,25 (0 de 9) · 8+ @16,00 (0 de 9) · 9+ @21,00 (0 de 9) | 60 % |
| Pau Torres | L | 0,9 | 0,87 | 1+ @1,62 (5 de 8) · 2+ @3,95 (2 de 8) · 3+ @10,25 (0 de 8) · 4+ @19,50 (0 de 8) · 5+ @24,00 (0 de 8) | 55 % |
| Victor Lindelöf | L | 0,9 | 0,11 | 1+ @1,78 (1 de 8) · 2+ @4,80 (0 de 8) · 3+ @13,00 (0 de 8) · 4+ @21,00 (0 de 8) | 49 % |
| Alysson | L | 0,5 | 2,19 | 2+ @1,21 (6 de 10) · 3+ @1,67 (3 de 10) · 4+ @2,67 (0 de 10) · 5+ @4,75 (0 de 10) · 6+ @8,75 (0 de 10) · 7+ @14,50 (0 de 10) · 8+ @20,00 (0 de 10) · 9+ @23,00 (0 de 10) | 65 % |
| Ibrahim Mbaye | L | 0,5 | 1,76 | 2+ @1,29 (1 de 10) · 3+ @1,90 (1 de 10) · 4+ @3,25 (0 de 10) · 5+ @6,00 (0 de 10) · 6+ @11,00 (0 de 10) · 7+ @17,50 (0 de 10) · 8+ @22,00 (0 de 10) | 61 % |
| Joao Gomes | L | 0,5 | 0,43 | 1+ @1,26 (3 de 9) · 2+ @2,20 (0 de 9) · 3+ @4,85 (0 de 9) · 4+ @10,75 (0 de 9) · 5+ @18,50 (0 de 9) · 6+ @23,00 (0 de 9) | 64 % |
| Leon Goretzka | L | 0,5 | 2,02 | 1+ @1,10 (7 de 10) ✓ · 2+ @1,55 (2 de 10) · 3+ @2,65 (1 de 10) · 4+ @5,20 (0 de 10) · 5+ @10,25 (0 de 10) · 6+ @17,00 (0 de 10) · 7+ @22,00 (0 de 10) | 74 % |
| Hayden Hackney | V | 0,9 | 1,89 | 1+ @1,23 (5 de 9) · 2+ @2,07 (2 de 9) · 3+ @4,40 (0 de 9) · 4+ @9,75 (0 de 9) · 5+ @17,50 (0 de 9) · 6+ @23,00 (0 de 9) | 72 % |
| James Garner | V | 0,9 | 1,16 | 1+ @1,36 (7 de 10) ✓ · 2+ @2,62 (4 de 10) · 3+ @6,30 (2 de 10) · 4+ @13,50 (0 de 10) · 5+ @21,00 (0 de 10) | 65 % |
| Jarrad Branthwaite | V | 0,9 | 0,52 | 1+ @2,12 (4 de 7) · 2+ @6,70 (0 de 7) · 3+ @17,00 (0 de 7) · 4+ @23,00 (0 de 7) | 41 % |
| Michael Keane | V | 0,9 | 0,78 | 1+ @1,78 (2 de 6) · 2+ @4,70 (1 de 6) · 3+ @12,50 (0 de 6) · 4+ @21,00 (0 de 6) | 49 % |
| Thierno Barry | V | 0,9 | 2,79 | 2+ @1,24 (9 de 10) ✓ · 3+ @1,78 (5 de 10) · 4+ @2,92 (2 de 10) · 5+ @5,30 (2 de 10) · 6+ @9,75 (1 de 10) · 7+ @16,00 (0 de 10) · 8+ @21,00 (0 de 10) | 71 % |
| Vitaliy Mykolenko | V | 0,9 | 0,41 | 1+ @2,12 (4 de 9) · 2+ @6,70 (0 de 9) · 3+ @17,00 (0 de 9) · 4+ @23,00 (0 de 9) | 41 % |
| Jack Grealish | V | 0,5 | 0,87 | 1+ @1,22 (3 de 6) · 2+ @2,05 (2 de 6) · 3+ @4,30 (0 de 6) · 4+ @9,50 (0 de 6) · 5+ @17,00 (0 de 6) · 6+ @22,00 (0 de 6) | 66 % |
| Jake O'Brien | V | 0,5 | 0,69 | 1+ @2,12 (3 de 9) · 2+ @6,70 (2 de 9) · 3+ @17,00 (0 de 9) · 4+ @23,00 (0 de 9) | 37 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 1,75 | 1+ @1,14 (9 de 10) ✓ · 2+ @1,75 (5 de 10) · 3+ @3,25 (2 de 10) · 4+ @6,70 (1 de 10) · 5+ @13,00 (1 de 10) · 6+ @20,00 (1 de 10) · 7+ @24,00 (0 de 10) | 71 % |
| Merlin Rohl | V | 0,5 | 0,32 | 1+ @1,19 (2 de 7) · 2+ @1,91 (0 de 7) · 3+ @3,80 (0 de 7) · 4+ @8,25 (0 de 7) · 5+ @15,50 (0 de 7) · 6+ @22,00 (0 de 7) | 68 % |
| Tyler Dibling | V | 0,5 | 1,32 | 1+ @1,19 (4 de 7) · 2+ @1,93 (1 de 7) · 3+ @3,85 (1 de 7) · 4+ @8,25 (0 de 7) · 5+ @15,50 (0 de 7) · 6+ @22,00 (0 de 7) | 68 % |
| Tyrique George | V | 0,5 | 1,48 | 1+ @1,13 (5 de 10) · 2+ @1,67 (3 de 10) · 3+ @3,00 (1 de 10) · 4+ @6,20 (0 de 10) · 5+ @12,00 (0 de 10) · 6+ @19,00 (0 de 10) · 7+ @23,00 (0 de 10) | 72 % |
| Christian Nørgaard | V | 0,0 | — | 1+ @1,78 (0 de 3) · 2+ @4,75 (0 de 3) · 3+ @12,50 (0 de 3) · 4+ @21,00 (0 de 3) | — |

#### Tiros al arco

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 0,00 | 1+ @3,50 (0 de 8) · 2+ @14,50 (0 de 8) · 3+ @24,00 (0 de 8) | 25 % |
| Ian Maatsen | L | 0,9 | 0,11 | 1+ @3,50 (1 de 8) · 2+ @14,50 (0 de 8) · 3+ @24,00 (0 de 8) | 25 % |
| Johan Manzambi | L | 0,9 | 0,70 | 1+ @1,47 (5 de 8) · 2+ @3,05 (0 de 8) · 3+ @7,80 (0 de 8) · 4+ @16,00 (0 de 8) · 5+ @23,00 (0 de 8) | 61 % |
| John McGinn | L | 0,9 | 0,25 | 1+ @2,50 (2 de 10) · 2+ @9,00 (0 de 10) · 3+ @20,00 (0 de 10) | 35 % |
| Nicolas Jackson | L | 0,9 | 1,19 | 1+ @1,21 (6 de 9) · 2+ @2,02 (4 de 9) · 3+ @4,20 (1 de 9) · 4+ @9,25 (0 de 9) · 5+ @16,50 (0 de 9) | 73 % |
| Pau Torres | L | 0,9 | 0,25 | 1+ @4,35 (1 de 8) · 2+ @17,50 (1 de 8) · 3+ @24,00 (0 de 8) | 20 % |
| Victor Lindelöf | L | 0,9 | 0,00 | 1+ @4,35 (0 de 8) · 2+ @17,50 (0 de 8) · 3+ @24,00 (0 de 8) | 20 % |
| Alysson | L | 0,5 | 0,68 | 1+ @1,70 (4 de 10) · 2+ @4,25 (1 de 10) · 3+ @11,25 (0 de 10) · 4+ @20,00 (0 de 10) | 47 % |
| Ibrahim Mbaye | L | 0,5 | 0,50 | 1+ @1,60 (2 de 10) · 2+ @3,80 (0 de 10) · 3+ @10,00 (0 de 10) · 4+ @19,00 (0 de 10) · 5+ @24,00 (0 de 10) | 50 % |
| Joao Gomes | L | 0,5 | 0,29 | 1+ @2,67 (2 de 9) · 2+ @10,00 (0 de 9) · 3+ @21,00 (0 de 9) | 29 % |
| Leon Goretzka | L | 0,5 | 0,20 | 1+ @2,67 (1 de 10) · 2+ @10,00 (0 de 10) · 3+ @21,00 (0 de 10) | 30 % |
| Hayden Hackney | V | 0,9 | 1,08 | 1+ @2,15 (3 de 9) · 2+ @6,90 (1 de 9) · 3+ @17,00 (0 de 9) · 4+ @24,00 (0 de 9) | 41 % |
| James Garner | V | 0,9 | 0,36 | 1+ @3,10 (4 de 10) · 2+ @12,50 (0 de 10) · 3+ @23,00 (0 de 10) | 28 % |
| Jarrad Branthwaite | V | 0,9 | 0,13 | 1+ @3,65 (1 de 7) · 2+ @15,00 (0 de 7) · 3+ @24,00 (0 de 7) | 24 % |
| Michael Keane | V | 0,9 | 0,00 | 1+ @4,70 (0 de 6) · 2+ @19,00 (0 de 6) · 3+ @25,00 (0 de 6) | 19 % |
| Thierno Barry | V | 0,9 | 1,54 | 1+ @1,34 (9 de 10) ✓ · 2+ @2,55 (5 de 10) · 3+ @6,00 (2 de 10) · 4+ @13,00 (0 de 10) · 5+ @21,00 (0 de 10) | 66 % |
| Vitaliy Mykolenko | V | 0,9 | 0,10 | 1+ @5,10 (1 de 9) · 2+ @20,00 (0 de 9) · 3+ @25,00 (0 de 9) | 17 % |
| Jack Grealish | V | 0,5 | 0,52 | 1+ @2,27 (3 de 6) · 2+ @7,60 (0 de 6) · 3+ @18,00 (0 de 6) · 4+ @24,00 (0 de 6) | 35 % |
| Jake O'Brien | V | 0,5 | 0,28 | 1+ @4,00 (2 de 9) · 2+ @16,50 (0 de 9) · 3+ @24,00 (0 de 9) | 20 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 0,37 | 1+ @2,57 (4 de 10) · 2+ @9,25 (0 de 10) · 3+ @20,00 (0 de 10) | 31 % |
| Merlin Rohl | V | 0,5 | 0,16 | 1+ @2,18 (1 de 7) · 2+ @7,10 (0 de 7) · 3+ @17,50 (0 de 7) · 4+ @24,00 (0 de 7) | 36 % |
| Tyler Dibling | V | 0,5 | 0,22 | 1+ @2,18 (1 de 7) · 2+ @7,00 (0 de 7) · 3+ @17,50 (0 de 7) · 4+ @24,00 (0 de 7) | 37 % |
| Tyrique George | V | 0,5 | 0,33 | 1+ @2,27 (2 de 10) · 2+ @7,60 (0 de 10) · 3+ @18,00 (0 de 10) · 4+ @24,00 (0 de 10) | 35 % |
| Christian Nørgaard | V | 0,0 | — | 1+ @4,35 (0 de 3) · 2+ @17,50 (0 de 3) · 3+ @24,00 (0 de 3) | — |

#### Atajadas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Zion Suzuki | L | 0,9 | 2,77 | 2+ @1,30 (6 de 9) · 3+ @1,93 (5 de 9) · 4+ @3,35 (4 de 9) · 5+ @6,30 (3 de 9) · 6+ @11,50 (1 de 9) | — |
| Jordan Pickford | V | 0,9 | 2,84 | 3+ @1,42 (5 de 10) · 4+ @2,05 (3 de 10) · 5+ @3,35 (1 de 10) · 6+ @5,80 (1 de 10) · 7+ @10,00 (1 de 10) | — |

#### Faltas cometidas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 2,05 | 1+ @1,10 (7 de 8) ✓ · 2+ @1,55 (4 de 8) · 3+ @2,65 (3 de 8) · 4+ @5,20 (3 de 8) · 5+ @10,25 (1 de 8) · 6+ @17,00 (0 de 8) · 7+ @22,00 (0 de 8) | 81 % |
| Ian Maatsen | L | 0,9 | 0,89 | 1+ @1,57 (5 de 8) · 2+ @3,60 (3 de 8) · 3+ @9,25 (0 de 8) · 4+ @18,00 (0 de 8) · 5+ @23,00 (0 de 8) | 57 % |
| Johan Manzambi | L | 0,9 | 0,00 | 1+ @1,57 (0 de 8) · 2+ @3,65 (0 de 8) · 3+ @9,50 (0 de 8) · 4+ @18,50 (0 de 8) · 5+ @23,00 (0 de 8) | 56 % |
| John McGinn | L | 0,9 | 1,13 | 1+ @1,27 (6 de 10) · 2+ @2,25 (2 de 10) · 3+ @5,00 (1 de 10) · 4+ @11,00 (0 de 10) · 5+ @18,50 (0 de 10) · 6+ @23,00 (0 de 10) | 70 % |
| Nicolas Jackson | L | 0,9 | 0,54 | 1+ @1,37 (4 de 9) · 2+ @2,67 (1 de 9) · 3+ @6,50 (0 de 9) · 4+ @14,00 (0 de 9) · 5+ @21,00 (0 de 9) | 65 % |
| Pau Torres | L | 0,9 | 0,25 | 1+ @1,70 (2 de 8) · 2+ @4,30 (0 de 8) · 3+ @11,50 (0 de 8) · 4+ @20,00 (0 de 8) | 52 % |
| Victor Lindelöf | L | 0,9 | 0,44 | 1+ @1,70 (3 de 8) · 2+ @4,30 (1 de 8) · 3+ @11,50 (0 de 8) · 4+ @20,00 (0 de 8) | 52 % |
| Alysson | L | 0,5 | 1,78 | 1+ @1,17 (8 de 10) ✓ · 2+ @1,85 (3 de 10) · 3+ @3,65 (1 de 10) · 4+ @7,80 (1 de 10) · 5+ @15,00 (0 de 10) · 6+ @21,00 (0 de 10) | 68 % |
| Ibrahim Mbaye | L | 0,5 | 0,50 | 1+ @1,55 (2 de 10) · 2+ @3,55 (0 de 10) · 3+ @9,25 (0 de 10) · 4+ @18,00 (0 de 10) · 5+ @23,00 (0 de 10) | 51 % |
| Joao Gomes | L | 0,5 | 1,73 | 1+ @1,20 (6 de 9) · 2+ @1,95 (2 de 9) · 3+ @3,95 (2 de 9) · 4+ @8,50 (1 de 9) · 5+ @16,00 (1 de 9) · 6+ @22,00 (0 de 9) | 67 % |
| Leon Goretzka | L | 0,5 | 2,02 | 1+ @1,13 (4 de 10) · 2+ @1,70 (2 de 10) · 3+ @3,10 (2 de 10) · 4+ @6,30 (2 de 10) · 5+ @12,50 (0 de 10) · 6+ @19,50 (0 de 10) · 7+ @23,00 (0 de 10) | 71 % |
| Hayden Hackney | V | 0,9 | 3,50 | 2+ @1,40 (3 de 9) · 3+ @2,22 (2 de 9) · 4+ @4,10 (1 de 9) · 5+ @8,00 (1 de 9) · 6+ @14,00 (1 de 9) · 7+ @20,00 (0 de 9) | 63 % |
| James Garner | V | 0,9 | 1,16 | 1+ @1,26 (7 de 10) ✓ · 2+ @2,22 (4 de 10) · 3+ @4,85 (2 de 10) · 4+ @10,75 (0 de 10) · 5+ @18,50 (0 de 10) · 6+ @23,00 (0 de 10) | 70 % |
| Jarrad Branthwaite | V | 0,9 | 0,64 | 1+ @1,67 (5 de 7) · 2+ @4,20 (0 de 7) · 3+ @11,00 (0 de 7) · 4+ @20,00 (0 de 7) | 53 % |
| Michael Keane | V | 0,9 | 0,52 | 1+ @1,67 (2 de 6) · 2+ @4,20 (0 de 6) · 3+ @11,00 (0 de 6) · 4+ @20,00 (0 de 6) | 53 % |
| Thierno Barry | V | 0,9 | 1,25 | 1+ @1,15 (6 de 10) · 2+ @1,78 (4 de 10) · 3+ @3,40 (3 de 10) · 4+ @7,10 (0 de 10) · 5+ @13,50 (0 de 10) · 6+ @20,00 (0 de 10) | 77 % |
| Vitaliy Mykolenko | V | 0,9 | 0,61 | 1+ @1,55 (5 de 9) · 2+ @3,50 (1 de 9) · 3+ @9,00 (0 de 9) · 4+ @18,00 (0 de 9) · 5+ @23,00 (0 de 9) | 57 % |
| Jack Grealish | V | 0,5 | 1,04 | 1+ @1,30 (3 de 6) · 2+ @2,35 (2 de 6) · 3+ @5,40 (1 de 6) · 4+ @11,75 (0 de 6) · 5+ @19,50 (0 de 6) · 6+ @24,00 (0 de 6) | 62 % |
| Jake O'Brien | V | 0,5 | 0,83 | 1+ @1,52 (4 de 9) · 2+ @3,40 (2 de 9) · 3+ @8,50 (0 de 9) · 4+ @17,50 (0 de 9) · 5+ @23,00 (0 de 9) | 52 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 0,64 | 1+ @1,32 (4 de 10) · 2+ @2,50 (2 de 10) · 3+ @5,80 (1 de 10) · 4+ @12,50 (0 de 10) · 5+ @20,00 (0 de 10) | 61 % |
| Merlin Rohl | V | 0,5 | 0,32 | 1+ @1,42 (2 de 7) · 2+ @2,92 (0 de 7) · 3+ @7,10 (0 de 7) · 4+ @15,00 (0 de 7) · 5+ @22,00 (0 de 7) | 57 % |
| Tyler Dibling | V | 0,5 | 0,88 | 1+ @1,17 (3 de 7) · 2+ @1,87 (1 de 7) · 3+ @3,65 (0 de 7) · 4+ @7,80 (0 de 7) · 5+ @15,00 (0 de 7) · 6+ @21,00 (0 de 7) | 69 % |
| Tyrique George | V | 0,5 | 0,49 | 1+ @1,55 (3 de 10) · 2+ @3,55 (0 de 10) · 3+ @9,00 (0 de 10) · 4+ @18,00 (0 de 10) · 5+ @23,00 (0 de 10) | 52 % |
| Christian Nørgaard | V | 0,0 | — | 1+ @1,33 (1 de 3) · 2+ @2,50 (0 de 3) · 3+ @5,90 (0 de 3) · 4+ @13,00 (0 de 3) · 5+ @20,00 (0 de 3) | — |

#### Entradas

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 3,20 | 2+ @1,23 (6 de 8) · 3+ @1,72 (6 de 8) · 4+ @2,77 (4 de 8) · 5+ @4,85 (3 de 8) · 6+ @8,75 (2 de 8) | 72 % |
| Ian Maatsen | L | 0,9 | 2,44 | 2+ @1,34 (5 de 8) · 3+ @2,00 (4 de 8) · 4+ @3,45 (2 de 8) · 5+ @6,40 (1 de 8) · 6+ @11,50 (1 de 8) | 66 % |
| Johan Manzambi | L | 0,9 | 2,54 | 2+ @1,40 (5 de 8) · 3+ @2,18 (3 de 8) · 4+ @4,00 (1 de 8) · 5+ @7,60 (1 de 8) · 6+ @13,50 (1 de 8) | 63 % |
| John McGinn | L | 0,9 | 1,25 | 1+ @1,12 (5 de 10) · 2+ @1,60 (3 de 10) · 3+ @2,77 (1 de 10) · 4+ @5,40 (1 de 10) · 5+ @10,50 (0 de 10) | 79 % |
| Nicolas Jackson | L | 0,9 | 0,43 | 1+ @1,65 (4 de 9) · 2+ @3,95 (0 de 9) · 3+ @10,00 (0 de 9) · 4+ @19,00 (0 de 9) | 54 % |
| Pau Torres | L | 0,9 | 0,37 | 1+ @1,27 (2 de 8) · 2+ @2,20 (1 de 8) · 3+ @4,80 (0 de 8) · 4+ @10,50 (0 de 8) · 5+ @18,00 (0 de 8) | 70 % |
| Victor Lindelöf | L | 0,9 | 0,33 | 1+ @1,27 (3 de 8) · 2+ @2,20 (0 de 8) · 3+ @4,80 (0 de 8) · 4+ @10,50 (0 de 8) · 5+ @18,00 (0 de 8) | 70 % |
| Alysson | L | 0,5 | 1,23 | 1+ @1,17 (6 de 10) · 2+ @1,80 (2 de 10) · 3+ @3,40 (1 de 10) · 4+ @7,00 (0 de 10) · 5+ @13,50 (0 de 10) | 69 % |
| Ibrahim Mbaye | L | 0,5 | 0,25 | 1+ @1,26 (1 de 10) · 2+ @2,18 (0 de 10) · 3+ @4,70 (0 de 10) · 4+ @10,00 (0 de 10) · 5+ @17,50 (0 de 10) | 64 % |
| Joao Gomes | L | 0,5 | 2,59 | 2+ @1,17 (5 de 9) · 3+ @1,57 (3 de 9) · 4+ @2,35 (2 de 9) · 5+ @3,95 (0 de 9) · 6+ @7,00 (0 de 9) | 68 % |
| Leon Goretzka | L | 0,5 | 1,21 | 1+ @1,12 (5 de 10) · 2+ @1,60 (1 de 10) · 3+ @2,77 (0 de 10) · 4+ @5,40 (0 de 10) · 5+ @10,50 (0 de 10) | 73 % |
| Hayden Hackney | V | 0,9 | 2,15 | 2+ @1,28 (3 de 9) · 3+ @1,85 (1 de 9) · 4+ @3,10 (1 de 9) · 5+ @5,60 (0 de 9) · 6+ @10,00 (0 de 9) | 68 % |
| James Garner | V | 0,9 | 1,79 | 2+ @1,26 (4 de 10) · 3+ @1,80 (4 de 10) · 4+ @2,95 (2 de 10) · 5+ @5,30 (2 de 10) · 6+ @9,50 (0 de 10) | 70 % |
| Jarrad Branthwaite | V | 0,9 | 0,90 | 1+ @1,23 (5 de 7) · 2+ @2,05 (2 de 7) · 3+ @4,20 (0 de 7) · 4+ @9,00 (0 de 7) · 5+ @16,50 (0 de 7) | 72 % |
| Michael Keane | V | 0,9 | 0,78 | 1+ @1,23 (2 de 6) · 2+ @2,05 (1 de 6) · 3+ @4,20 (0 de 6) · 4+ @9,00 (0 de 6) · 5+ @16,50 (0 de 6) | 72 % |
| Thierno Barry | V | 0,9 | 0,19 | 1+ @1,57 (2 de 10) · 2+ @3,55 (0 de 10) · 3+ @9,00 (0 de 10) · 4+ @17,50 (0 de 10) · 5+ @23,00 (0 de 10) | 56 % |
| Vitaliy Mykolenko | V | 0,9 | 1,62 | 2+ @1,33 (4 de 9) · 3+ @1,98 (3 de 9) · 4+ @3,40 (1 de 9) · 5+ @6,30 (0 de 9) · 6+ @11,25 (0 de 9) | 66 % |
| Jack Grealish | V | 0,5 | 0,69 | 1+ @1,24 (2 de 6) · 2+ @2,07 (1 de 6) · 3+ @4,35 (1 de 6) · 4+ @9,25 (0 de 6) · 5+ @16,50 (0 de 6) | 65 % |
| Jake O'Brien | V | 0,5 | 0,97 | 1+ @1,11 (5 de 9) · 2+ @1,60 (2 de 9) · 3+ @2,75 (0 de 9) · 4+ @5,40 (0 de 9) · 5+ @10,50 (0 de 9) | 72 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 1,66 | 1+ @1,07 (7 de 10) ✓ · 2+ @1,44 (6 de 10) · 3+ @2,30 (3 de 10) · 4+ @4,20 (2 de 10) · 5+ @8,00 (0 de 10) | 75 % |
| Merlin Rohl | V | 0,5 | 1,91 | 2+ @1,40 (3 de 7) · 3+ @2,15 (2 de 7) · 4+ @3,95 (1 de 7) · 5+ @7,50 (0 de 7) · 6+ @13,00 (0 de 7) | 56 % |
| Tyler Dibling | V | 0,5 | 2,19 | 2+ @1,42 (4 de 7) · 3+ @2,20 (2 de 7) · 4+ @4,10 (0 de 7) · 5+ @7,80 (0 de 7) · 6+ @13,50 (0 de 7) | 55 % |
| Tyrique George | V | 0,5 | 1,31 | 1+ @1,19 (4 de 10) · 2+ @1,88 (2 de 10) · 3+ @3,65 (2 de 10) · 4+ @7,70 (0 de 10) · 5+ @14,50 (0 de 10) | 68 % |
| Christian Nørgaard | V | 0,0 | — | 1+ @1,08 (1 de 3) · 2+ @1,47 (0 de 3) · 3+ @2,40 (0 de 3) · 4+ @4,45 (0 de 3) · 5+ @8,50 (0 de 3) | — |

#### Anota

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 7 % (p) | 1+ @11,00 (0 de 8) | 8 % |
| Ian Maatsen | L | 0,9 | 11 % (p) | 1+ @7,80 (0 de 8) | 11 % |
| Johan Manzambi | L | 0,9 | 27 % (p) | 1+ @3,00 (1 de 8) | 28 % |
| John McGinn | L | 0,9 | 22 % (p) | 1+ @3,65 (1 de 10) | 23 % |
| Matty Cash | L | 0,9 | 9 % (p) | 1+ @9,00 (0 de 6) | 10 % |
| Nicolas Jackson | L | 0,9 | 47 % (p) | 1+ @1,72 (3 de 9) | 49 % |
| Pau Torres | L | 0,9 | 7 % (p) | 1+ @11,00 (0 de 8) | 8 % |
| Victor Lindelöf | L | 0,9 | 5 % (p) | 1+ @15,50 (0 de 8) | 5 % |
| Alysson | L | 0,5 | 16 % (p) | 1+ @3,30 (2 de 10) | 23 % |
| Ibrahim Mbaye | L | 0,5 | 14 % (p) | 1+ @3,75 (0 de 10) | 21 % |
| Joao Gomes | L | 0,5 | 6 % (p) | 1+ @8,50 (1 de 9) | 9 % |
| Leon Goretzka | L | 0,5 | 7 % (p) | 1+ @7,10 (1 de 10) | 11 % |
| Hayden Hackney | V | 0,9 | 12 % (p) | 1+ @6,70 (1 de 9) | 13 % |
| James Garner | V | 0,9 | 10 % (p) | 1+ @7,80 (1 de 10) | 11 % |
| Jarrad Branthwaite | V | 0,9 | 9 % (p) | 1+ @8,50 (0 de 7) | 10 % |
| Michael Keane | V | 0,9 | 11 % (p) | 1+ @7,80 (0 de 6) | 11 % |
| Thierno Barry | V | 0,9 | 35 % (p) | 1+ @2,27 (5 de 10) | 37 % |
| Vitaliy Mykolenko | V | 0,9 | 6 % (p) | 1+ @15,50 (0 de 9) | 6 % |
| Jack Grealish | V | 0,5 | 10 % (p) | 1+ @5,00 (0 de 6) | 15 % |
| Jake O'Brien | V | 0,5 | 5 % (p) | 1+ @9,75 (0 de 9) | 8 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 15 % (p) | 1+ @3,45 (2 de 10) | 22 % |
| Merlin Rohl | V | 0,5 | 7 % (p) | 1+ @7,10 (0 de 7) | 10 % |
| Tyler Dibling | V | 0,5 | 8 % (p) | 1+ @6,00 (0 de 7) | 12 % |
| Tyrique George | V | 0,5 | 10 % (p) | 1+ @5,00 (0 de 10) | 15 % |
| Christian Nørgaard | V | 0,0 | 0 % (p) | 1+ @8,50 (0 de 3) | — |

#### Anota o asiste

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 23 % (p) | 1+ @4,75 (0 de 8) | 20 % |
| Ian Maatsen | L | 0,9 | 23 % (p) | 1+ @4,90 (0 de 8) | 19 % |
| Johan Manzambi | L | 0,9 | 47 % (p) | 1+ @1,90 (3 de 8) | 46 % |
| John McGinn | L | 0,9 | 38 % (p) | 1+ @2,42 (2 de 10) | 37 % |
| Nicolas Jackson | L | 0,9 | 52 % (p) | 1+ @1,60 (3 de 9) | 53 % |
| Pau Torres | L | 0,9 | 19 % (p) | 1+ @6,50 (1 de 8) | 15 % |
| Victor Lindelöf | L | 0,9 | 15 % (p) | 1+ @10,50 (0 de 8) | 10 % |
| Alysson | L | 0,5 | 24 % (p) | 1+ @2,42 (2 de 10) | 32 % |
| Ibrahim Mbaye | L | 0,5 | 29 % (p) | 1+ @2,07 (2 de 10) | 38 % |
| Joao Gomes | L | 0,5 | 17 % (p) | 1+ @4,00 (2 de 9) | 20 % |
| Leon Goretzka | L | 0,5 | 17 % (p) | 1+ @4,15 (1 de 10) | 20 % |
| Hayden Hackney | V | 0,9 | 31 % (p) | 1+ @3,20 (1 de 9) | 28 % |
| James Garner | V | 0,9 | 20 % (p) | 1+ @5,70 (1 de 10) | 16 % |
| Jarrad Branthwaite | V | 0,9 | 17 % (p) | 1+ @7,20 (0 de 7) | 13 % |
| Michael Keane | V | 0,9 | 20 % (p) | 1+ @5,70 (0 de 6) | 16 % |
| Thierno Barry | V | 0,9 | 43 % (p) | 1+ @1,93 (5 de 10) | 44 % |
| Vitaliy Mykolenko | V | 0,9 | 19 % (p) | 1+ @6,40 (1 de 9) | 15 % |
| Jack Grealish | V | 0,5 | 18 % (p) | 1+ @3,40 (0 de 6) | 23 % |
| Jake O'Brien | V | 0,5 | 12 % (p) | 1+ @6,30 (0 de 9) | 13 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 23 % (p) | 1+ @2,50 (3 de 10) | 31 % |
| Merlin Rohl | V | 0,5 | 16 % (p) | 1+ @4,15 (0 de 7) | 19 % |
| Tyler Dibling | V | 0,5 | 17 % (p) | 1+ @3,85 (1 de 7) | 20 % |
| Tyrique George | V | 0,5 | 18 % (p) | 1+ @3,60 (0 de 10) | 21 % |
| Christian Nørgaard | V | 0,0 | 0 % (p) | 1+ @6,00 (0 de 3) | — |

#### Asiste

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | — | 1+ @5,70 (0 de 8) | 16 % |
| Ian Maatsen | L | 0,9 | — | 1+ @7,10 (0 de 8) | 13 % |
| Johan Manzambi | L | 0,9 | — | 1+ @3,05 (2 de 8) | 29 % |
| John McGinn | L | 0,9 | — | 1+ @4,25 (2 de 10) | 21 % |
| Nicolas Jackson | L | 0,9 | — | 1+ @6,20 (1 de 9) | 13 % |
| Pau Torres | L | 0,9 | — | 1+ @7,80 (1 de 8) | 12 % |
| Victor Lindelöf | L | 0,9 | — | 1+ @10,00 (0 de 8) | 9 % |
| Alysson | L | 0,5 | — | 1+ @4,90 (0 de 10) | 16 % |
| Ibrahim Mbaye | L | 0,5 | — | 1+ @3,10 (2 de 10) | 26 % |
| Joao Gomes | L | 0,5 | — | 1+ @5,20 (1 de 9) | 16 % |
| Leon Goretzka | L | 0,5 | — | 1+ @6,00 (0 de 10) | 14 % |
| Hayden Hackney | V | 0,9 | — | 1+ @4,25 (1 de 9) | 21 % |
| James Garner | V | 0,9 | — | 1+ @8,50 (0 de 10) | 10 % |
| Jarrad Branthwaite | V | 0,9 | — | 1+ @10,75 (0 de 7) | 8 % |
| Michael Keane | V | 0,9 | — | 1+ @8,75 (0 de 6) | 10 % |
| Thierno Barry | V | 0,9 | — | 1+ @5,30 (2 de 10) | 15 % |
| Vitaliy Mykolenko | V | 0,9 | — | 1+ @6,70 (1 de 9) | 13 % |
| Jack Grealish | V | 0,5 | — | 1+ @5,90 (0 de 6) | 13 % |
| Jake O'Brien | V | 0,5 | — | 1+ @8,25 (0 de 9) | 10 % |
| Kiernan Dewsbury-Hall | V | 0,5 | — | 1+ @5,00 (2 de 10) | 15 % |
| Merlin Rohl | V | 0,5 | — | 1+ @6,00 (0 de 7) | 13 % |
| Tyler Dibling | V | 0,5 | — | 1+ @6,10 (1 de 7) | 13 % |
| Tyrique George | V | 0,5 | — | 1+ @6,60 (0 de 10) | 12 % |
| Christian Nørgaard | V | 0,0 | — | 1+ @8,50 (0 de 3) | — |

#### Tarjeta

| Jugador | Eq. | Titular | Esperado | Escalones (cuota · X de n) | p modelo del escalón más bajo |
|---|---|---|---|---|---|
| Boubacar Kamara | L | 0,9 | 6 % (p) | 1+ @15,00 (1 de 8) | 6 % |
| Ian Maatsen | L | 0,9 | 4 % (p) | 1+ @17,50 (2 de 8) | 5 % |
| Johan Manzambi | L | 0,9 | 6 % (p) | 1+ @12,50 (1 de 8) | 7 % |
| John McGinn | L | 0,9 | 5 % (p) | 1+ @15,00 (2 de 10) | 6 % |
| Matty Cash | L | 0,9 | 6 % (p) | 1+ @12,50 (3 de 6) | 7 % |
| Nicolas Jackson | L | 0,9 | 6 % (p) | 1+ @14,00 (2 de 9) | 6 % |
| Pau Torres | L | 0,9 | 3 % (p) | 1+ @23,00 (0 de 8) | 4 % |
| Victor Lindelöf | L | 0,9 | 3 % (p) | 1+ @23,00 (0 de 8) | 4 % |
| Zion Suzuki | L | 0,9 | 4 % (p) | 1+ @23,00 (1 de 9) | 4 % |
| Alysson | L | 0,5 | 2 % (p) | 1+ @19,00 (2 de 10) | 4 % |
| Ibrahim Mbaye | L | 0,5 | 2 % (p) | 1+ @26,00 (0 de 10) | 3 % |
| Joao Gomes | L | 0,5 | 4 % (p) | 1+ @11,50 (4 de 9) | 7 % |
| Leon Goretzka | L | 0,5 | 2 % (p) | 1+ @23,00 (1 de 10) | 3 % |
| Hayden Hackney | V | 0,9 | 8 % (p) | 1+ @9,75 (1 de 9) | 9 % |
| James Garner | V | 0,9 | 7 % (p) | 1+ @11,25 (1 de 10) | 8 % |
| Jarrad Branthwaite | V | 0,9 | 5 % (p) | 1+ @15,00 (1 de 7) | 6 % |
| Jordan Pickford | V | 0,9 | 5 % (p) | 1+ @17,00 (1 de 10) | 5 % |
| Michael Keane | V | 0,9 | 4 % (p) | 1+ @18,50 (0 de 6) | 4 % |
| Thierno Barry | V | 0,9 | 8 % (p) | 1+ @9,75 (0 de 10) | 9 % |
| Vitaliy Mykolenko | V | 0,9 | 5 % (p) | 1+ @15,00 (5 de 9) | 6 % |
| Jack Grealish | V | 0,5 | 4 % (p) | 1+ @12,50 (2 de 6) | 6 % |
| Jake O'Brien | V | 0,5 | 4 % (p) | 1+ @12,00 (0 de 9) | 6 % |
| Kiernan Dewsbury-Hall | V | 0,5 | 4 % (p) | 1+ @13,50 (1 de 10) | 6 % |
| Merlin Rohl | V | 0,5 | 4 % (p) | 1+ @12,00 (0 de 7) | 7 % |
| Tyler Dibling | V | 0,5 | 5 % (p) | 1+ @11,25 (0 de 7) | 7 % |
| Tyrique George | V | 0,5 | 4 % (p) | 1+ @12,00 (1 de 10) | 6 % |
| Christian Nørgaard | V | 0,0 | 0 % (p) | 1+ @9,75 (1 de 3) | — |

#### Parejas «cualquiera de los jugadores…» (Betano; p del modelo inflada, sin regularidad conjunta)

| Pareja | Mercado | Cuota | p modelo | EV |
|---|---|---|---|---|
| Nicolas Jackson o Thierno Barry | anota | 1,33 | 66 % | -12 % |
| Nicolas Jackson o Johan Manzambi | anota | 1,42 | 61 % | -13 % |
| Nicolas Jackson o Alysson | anota | 1,44 | 59 % | -15 % |
| Nicolas Jackson o Kiernan Dewsbury-Hall | anota | 1,45 | 59 % | -14 % |
| Thierno Barry o Johan Manzambi | anota | 1,62 | 54 % | -12 % |
| Thierno Barry o Alysson | anota | 1,67 | 51 % | -15 % |
| Thierno Barry o Kiernan Dewsbury-Hall | anota | 1,70 | 49 % | -17 % |
| Johan Manzambi o Alysson | anota | 1,93 | 43 % | -16 % |
| Kiernan Dewsbury-Hall o Johan Manzambi | anota | 1,95 | 43 % | -15 % |
| Kiernan Dewsbury-Hall o Alysson | anota | 2,05 | 39 % | -20 % |
| Jack Grealish o John McGinn | anota | 2,47 | 34 % | -15 % |
| John McGinn o Tyler Dibling | anota | 2,65 | 32 % | -16 % |
| John McGinn o James Garner | anota | 2,82 | 31 % | -11 % |
| John McGinn o Michael Keane | anota | 2,82 | 31 % | -12 % |
| Jack Grealish o Tyler Dibling | anota | 3,15 | 24 % | -23 % |
| Jack Grealish o James Garner | anota | 3,45 | 24 % | -19 % |
| Jack Grealish o Michael Keane | anota | 3,45 | 23 % | -19 % |
| Tyler Dibling o James Garner | anota | 3,90 | 21 % | -19 % |
| Tyler Dibling o Michael Keane | anota | 3,90 | 21 % | -20 % |
| James Garner o Michael Keane | anota | 4,45 | 19 % | -14 % |
| Nicolas Jackson o Thierno Barry | anota_o_asiste | 1,24 | 72 % | -11 % |
| Nicolas Jackson o Kiernan Dewsbury-Hall | anota_o_asiste | 1,31 | 66 % | -13 % |
| Thierno Barry o Johan Manzambi | anota_o_asiste | 1,32 | 68 % | -10 % |
| Nicolas Jackson o Johan Manzambi | anota_o_asiste | 1,34 | 66 % | -11 % |
| Johan Manzambi o Kiernan Dewsbury-Hall | anota_o_asiste | 1,42 | 61 % | -13 % |
| Thierno Barry o Kiernan Dewsbury-Hall | anota_o_asiste | 1,57 | 55 % | -14 % |
| John McGinn o Alysson | anota_o_asiste | 1,67 | 52 % | -13 % |
| John McGinn o Jack Grealish | anota_o_asiste | 1,75 | 51 % | -12 % |
| Alysson o Jack Grealish | anota_o_asiste | 1,75 | 47 % | -18 % |
| John McGinn o Tyler Dibling | anota_o_asiste | 1,82 | 49 % | -11 % |
| Alysson o Tyler Dibling | anota_o_asiste | 1,82 | 45 % | -18 % |
| Jack Grealish o Tyler Dibling | anota_o_asiste | 2,25 | 36 % | -19 % |
| Joao Gomes o Thierno Barry | tarjeta | 1,85 | 37 % | -31 % |
| Thierno Barry o Johan Manzambi | tarjeta | 1,93 | 36 % | -30 % |
| James Garner o Tyler Dibling | tarjeta | 1,95 | 36 % | -31 % |
| James Garner o Jake O'Brien | tarjeta | 2,02 | 34 % | -30 % |
| Tyler Dibling o Jake O'Brien | tarjeta | 2,02 | 34 % | -32 % |
| Joao Gomes o Johan Manzambi | tarjeta | 2,10 | 33 % | -31 % |
| Nicolas Jackson o James Garner | tarjeta | 2,15 | 33 % | -29 % |
| Nicolas Jackson o Tyler Dibling | tarjeta | 2,15 | 32 % | -30 % |
| Nicolas Jackson o Jake O'Brien | tarjeta | 2,22 | 31 % | -31 % |
| Johan Manzambi o John McGinn | asiste | 2,25 | 40 % | -10 % |
| Johan Manzambi o Alysson | asiste | 2,37 | 36 % | -14 % |
| Johan Manzambi o Kiernan Dewsbury-Hall | asiste | 2,37 | 37 % | -13 % |
| John McGinn o Alysson | asiste | 2,95 | 30 % | -13 % |
| John McGinn o Kiernan Dewsbury-Hall | asiste | 2,95 | 30 % | -12 % |
| Alysson o Kiernan Dewsbury-Hall | asiste | 3,25 | 25 % | -19 % |
| Joao Gomes o Thierno Barry | asiste | 3,50 | 25 % | -14 % |
| Joao Gomes o Boubacar Kamara | asiste | 3,65 | 25 % | -8 % |
| Thierno Barry o Boubacar Kamara | asiste | 3,70 | 25 % | -9 % |
| Joao Gomes o Jack Grealish | asiste | 3,75 | 23 % | -14 % |
| Thierno Barry o Jack Grealish | asiste | 3,85 | 22 % | -17 % |
| Boubacar Kamara o Jack Grealish | asiste | 4,00 | 23 % | -8 % |

## Límites
Una sola lectura de cuotas de Betano (1-dic ~21:55 Bogotá; archivo leído 2-dic 02:53 UTC); onces probables (Sofascore + Flashscore), no oficiales: releer ~1 h antes; tarjetas: Betano cuenta puntos (roja = 2) y la serie de la ficha solo trae amarillas (queda por debajo si hubo rojas); «entradas» de Sofascore no son idénticas a las de Betano; 1T/2T sin estadística por tiempo (solo modelo y mercado, sin «X de 10»); modelo de jugador inflado 7–26 pts (su p no se usa como argumento); los criterios de las fichas de estrategia son de tipsters sin resultados verificados; EV = p·cuota − 1 se informa, no manda; el colchón es informativo y no excluye ninguna línea.
