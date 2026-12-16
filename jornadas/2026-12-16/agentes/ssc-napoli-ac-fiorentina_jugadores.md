# Napoli – Fiorentina (Coppa Italia, 16-dic 15:00 Bogotá) · Lectura de jugadores (mini BB cuota27)

Fuentes: once OFICIAL Sofascore `/lineups` confirmed, `onces_oficiales_1420.md` (14:20 Bogotá); cuotas Betano `betano/ssc-napoli-ac-fiorentina.json` (leídas 15-dic ~22:23 Bogotá, una sola lectura; el catálogo BB `bb/catalogo_1420_...` es de 14:20); historial `jugadores_sofascore/ssc-napoli-ac-fiorentina.json` (últimos ≤10 partidos con min>0).

## Enfoque de mercados (jugadores)
Betano ofrece de jugador: remates, tiros al arco (escaleras), atajadas (solo 2 porteros), anota, anota o asiste, asiste, tarjeta, y 1T de remates/tiros al arco. NO ofrece faltas ni entradas por jugador.
En el catálogo BB (`bb/catalogo_1420_...`) los mercados de jugador aparecen como tipos permitidos (`allowed` incluye 595 remates, 596 tiros al arco, 1000115 atajadas, 593 asistencias, 1000680/1000681 1T), pero con 0 selecciones cargadas para remates/tiros/atajadas: NO se pudo confirmar que la atajada de Milinković-Savić entre al Bet Builder ni su precio en el cupón. Hay que verificarlo con `mc-leg`.

## Aviso de calidad: la ficha usa el once PROBABLE, no el oficial
La ficha (`## Jugadores`) trae McTominay remates 3+ @1,20 (9 de 10) y tiros al arco 1+ @1,22: **McTominay está en la BANCA en el once oficial** (también Højlund, Politano, Neres/De Bruyne ausentes). Esas líneas no valen. Faltan además de historial titulares oficiales: Marianucci, Di Lorenzo, Giovane (Napoli) y Á. Jiménez, Njie (Fiorentina) — omitidos por el filtro de once probable; sin historial sus líneas no se recomiendan.

## Lectura punto por punto (estrategias/jugadores.md)
1. Once oficial: Napoli 3-4-3 (Milinković-Savić, Marianucci, Badiashile, Marín, Di Lorenzo, Lobotka, Anguissa, Spinazzola, Lucca, Giovane, A. Santos); Fiorentina 4-3-3 (De Gea, Dodô, Drăguşin, Viery, Jiménez, Fagioli, Atta, Brescianini, Njie, Beto, Gnonto). Napoli muy rotado (Meret, De Bruyne, Neres fuera; McTominay y Højlund suplentes).
2. Esperado = tasa/90 × minutos: solo calculable para quien tiene minutos de titular.
3. Rival/guion: Napoli favorito (1X2 2,00 / 3,60 / 3,65) pero xG Napoli 1,6 vs Fiorentina 1,7 y tiros al arco Fiorentina 5,3 a favor, Napoli concede 5,1 → ≈5,2 al arco esperados contra el portero local; con un Napoli rotado, el visitante no se encierra.
4. Regularidad ≤10 partidos y minutos (abajo).

## Líneas de jugador con cuota 1,28–1,65 y titular oficial
| Jugador | Línea @cuota | Historial (≥k de n, valores) | Lectura |
|---|---|---|---|
| V. Milinković-Savić (P, titular oficial; 90' en los 8) | atajadas 2+ @1,42 | **7 de 8** [6,6,2,1,5,2,5,5]; media 3,8; esperado ≈3,8; colchón +2,3 (vs 1,5) | **A favor**: regularidad, tiros al arco rivales ≈5,2, Fiorentina no se encierra, portero titular (Meret fuera, no hay duda de minutos). En contra: n=8 (<10, Sofascore trajo 8), un 1; si Napoli domina y Fiorentina remata poco baja. Cumple 7 de 10 en proporción (7/8), pero no «7 de 10» literal. |
| David de Gea (P, titular) | atajadas 4+ @1,50 | 3 de 10 [1,2,3,2,4,0,3,9,5,2] | **En contra**: no cumple. |
| Lucca (delantero) | remates 3+ @1,45 / al arco 1+ @1,28 | 2 de 7 / 4 de 7, pero con minutos de suplente (8–29'; solo un 90') | Sin dato fiable de titular: no entra. |
| Beto | remates 2+ @1,30 | 2 de 10 (mayoría suplente) | En contra. |
| Gnonto | remates 2+ @1,65 | 2 de 8 | En contra. |
| Fagioli | remates 1+ @1,40 | 3 de 7 | No cumple. |
| Brescianini | remates 1+ @1,40 | 3 de 8 | No cumple. |
| Spinazzola | remates 1+ @1,45 | 1 de 4 | No cumple. |
| Giovane, Di Lorenzo, Á. Jiménez (al arco/remates 1+ @1,37–1,55) | — | SIN historial (omitidos por el filtro) | No se recomiendan. |
| Lobotka, A. Santos | remates 1+ @1,36 / 3+ @1,45 | n 2 y 1 (minutos de suplente) | Sin muestra. |
| McTominay | remates 3+ @1,20, al arco 1+ @1,22 | 9 de 10 / 7 de 10 | **Suplente en el once oficial**: fuera (y cuota <1,30). |

## Veredicto
**Única pata de jugador que merece considerarse: Milinković-Savić atajadas 2+ @1,42** (7 de 8, colchón +2,3, titular oficial). Es de familia distinta a goles/córners/tarjetas. Pendiente: confirmar que el mercado entra al Bet Builder y su precio real (`mc-leg`) ≥1,30; en un BB Betano puede bajar el precio al combinarla con tiros al arco/goles del mismo partido. Ninguna otra línea de remates/tiros al arco/faltas cumple (faltas por jugador no existen en Betano). Para la p: sin usar el modelo de jugador (inflado).

## Predicción comprobable para el guion
Milinković-Savić hace ≥2 atajadas (esperado ≈3-4); Fiorentina ≥4 tiros al arco totales. Se comprueba con Opta/Sofascore al terminar.
