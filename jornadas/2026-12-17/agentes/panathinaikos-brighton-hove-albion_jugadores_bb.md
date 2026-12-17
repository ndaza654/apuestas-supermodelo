# Lectura de jugadores para el BB Boost · Panathinaikos - Brighton & Hove Albion (15:00 Bogotá)
Fuentes: estrategias/jugadores.md (leída), fichas/ficha_panathinaikos-brighton-hove-albion.json (clave `jugadores`, Sofascore últimos ≤10 partidos jugados), registro/lineas.csv (jornada 2026-12-17), onces_oficiales_1400.md, alineaciones_sofascore/<clave>.json (probable, 11:37 Bogotá), notas/<clave>.json. No se usa la p del modelo de jugador (inflada 17-19 pts). Esperado = tasa/90 × 80 min/90 (la ficha pone 80 min a todos los titulares, titular 0,9).

## Límite del once
- `onces_oficiales_1400.md` dice solo «Panathinaikos: cambios menores, sin efecto en las patas». El repo NO trae el once oficial de este partido (el crudo `onces_17dic_1400.json` queda en el PC del usuario); los nombres de abajo son los del probable de Sofascore (11:37). Un «cambio menor» puede dejar fuera a alguno de estos jugadores: verificar el once antes de usar cualquier pata.
- Brighton: 5º con 11 pts, sin Mitoma, Dunk ni Yalcouyé; once probable joven (Svoboda, Vušković, Hinshelwood, Osman). Riesgo de rotación declarado por la nota del mini BB; las notas dicen «sin rotación anunciada».
- Sin historial en el repo (no se rellena): Dessers, Tetteh (local), Promise David, Kostoulas, Diego Gómez (visitante/otros que Betano ofrece pero no están en once). Pellistri solo 3 partidos, Palmer-Brown 3, Osman 5, Svoboda 5.

## Umbral aplicado
Pata de BB Boost = cuota de cupón ≥ 1,50 y «cumple» (≥ 7 de 10 en los últimos ≤10 jugados, n ≥ 7 declarado). Colchón informativo.

## Líneas de jugador del once que CUMPLEN 7 de 10 (todas por debajo de 1,50)
| Jugador | Línea | Cuota | X de n | Esperado | Colchón | Nota |
|---|---|---|---|---|---|---|
| Vušković (V, central) | faltas 1+ | 1,17 | 9 de 10 | 1,78 | +1,28 | la más regular, cuota 1,17 |
| Groß (V, mediocampo) | remates 1+ | 1,11 | 8 de 10 | 1,82 | +1,32 | 1,11 |
| Ayari (V, mediocampo) | remates 1+ | 1,11 | 8 de 10 | 2,28 | +1,78 | 1,11 |
| Calabria (L, lateral) | faltas 1+ | 1,25 | 8 de 10 | 1,26 | +0,76 | 1,25 |
| Groß (V) | faltas 1+ | 1,20 | 7 de 10 | 1,25 | +0,75 | 1,20 |
| Taborda (L, mediocampo) | remates 1+ | 1,19 | 7 de 10 | 1,60 | +1,10 | 1,19 |
| Kangwa (L) | remates 1+ / faltas 1+ | 1,18 / 1,11 | 7 de 9 / 7 de 9 | 1,78 / 1,56 | +1,28 / +1,06 | n 9 |
Ninguna llega a 1,50: son «polvo de leche»; no suman precio al BB Boost (si se agregan, la pata baja del mínimo 1,50 y el combo deja de cumplir).

## Líneas con cuota ≥ 1,50 (candidatas a pata) y por qué NO pasan
| Jugador | Línea | Cuota | X de n | Esperado | Colchón | Veredicto |
|---|---|---|---|---|---|---|
| Groß (V) | remates 2+ | 1,62 | 6 de 10 | 1,82 | +0,32 | no cumple (6/10) |
| Ayari (V) | remates 2+ | 1,60 | 5 de 10 | 2,28 | +0,78 | no cumple |
| Groß (V) | al arco 1+ | 1,87 | 6 de 10 | 0,77 | +0,27 | no cumple |
| Ayari (V) | al arco 1+ | 1,80 | 6 de 10 | 1,08 | +0,58 | no cumple |
| Calabria (L) | remates 1+ | 1,75 | 5 de 10 | 1,26 | +0,76 | no cumple |
| Costinha (V) | remates 1+ | 1,78 | 4 de 8 | 0,67 | +0,17 | no cumple |
| Verbruggen (V, portero) | atajadas 3+ | 1,80 | 4 de 9 | 2,37 | −0,13 | no cumple, colchón negativo |
| Rastoder (L) | al arco 1+ | 1,67 | 4 de 10 | 0,94 | +0,44 | no cumple |
| Rutter (V) | remates 3+ | 1,60 | 3 de 9 | 3,28 | +0,78 | no cumple |
| Hinshelwood (V) | remates 2+ | 1,44 | 4 de 9 | 2,96 | +1,46 | no cumple y < 1,50 |
| Vušković (V) | faltas 2+ | 1,83 | 3 de 10 | 1,78 | −0,22 | no cumple |
| Andrés (V) | faltas 2+ | 1,44 | 5 de 8 | 2,26 | +0,76 | no cumple, < 1,50 |
| Groß (V) | faltas 2+ | 1,95 | 5 de 10 | 1,25 | −0,25 | no cumple |
| Jagušić (L) | remates 2+ | 1,72 | 3 de 8 | 3,01 | +1,51 | no cumple |

## Atajadas (guion: Panathinaikos local necesita ganar y domina; Brighton con bajas y rotación posible)
- Iñaki Peña (L): 2+ @1,17, 6 de 10, esperado 1,78; 3+ @1,60, 2 de 10. No cumple y 1,17 es polvo.
- Verbruggen (V): 2+ @1,25, 5 de 9, esperado 2,37; 3+ @1,80, 4 de 9, colchón −0,13. Ninguna llega a 7 de 10.

## Anota / asiste / tarjeta (regularidad y cuota)
- Anota: mejor Rastoder 3 de 10 @3,25; Rutter 0 de 9 @2,52; Osman 2 de 5 @3,70. Anota o asiste: Rutter 1 de 9 @1,78; Ayari 2 de 10 @2,55; Groß 3 de 10 @2,40; Rastoder 3 de 10 @2,57; Jagušić 3 de 8 @2,60; Taborda 3 de 10 @2,60. Ninguno cerca de 7 de 10; sin dato sólido para meterlos al combo (y la previa de Flashscore dice ambos marcan, pero eso es equipo, no jugador).
- Tarjeta (cuotas 9–30): Andrés 4 de 8 @9,75; Kangwa 3 de 9 @10,25; Louza 2 de 8 @9,0; Costinha 3 de 8 @11,25; Boscagli 3 de 7 @12. Árbitro Milanović: 5,17 amarillas por partido (ValueStats, 93 partidos). Contexto apoya tarjetas de equipo, pero a nivel jugador la regularidad máxima es 4 de 8 y la cuota ≥ 9: fuera.

## Conclusión
NINGUNA pata de jugador pasa (cuota ≥ 1,50 y 7 de 10) en este partido. Las líneas que sí cumplen el 7 de 10 pagan 1,11–1,25 y bajarían el BB por debajo del mínimo por pata. La más cercana por regularidad y cuota: Groß remates 2+ @1,62 (6 de 10, colchón +0,32) y, por cuota baja pero regular, Vušković faltas 1+ @1,17 (9 de 10). Para el combo del partido (córners Brighton Menos, goles Menos 3,5, tarjetas Brighton Más 1,5) las patas de equipo son las que tienen respaldo; el once del Brighton es joven y puede rotar, lo que también castiga cualquier pata individual.

## Predicción comprobable para el guion
- Groß remates 1+ y Ayari remates 1+ (ambos si salen en el once); Vušković con ≥ 1 falta cometida; Verbruggen con 2+ atajadas. Todas con cuota < 1,30 o sin cumplir: pronóstico de lectura, no pata. Se califican con Sofascore/Opta; si el jugador no está en el once oficial: nula.

## Límites
Historiales de 3 a 10 partidos (n < 10 en varios); «remates» de Sofascore incluyen bloqueados (Betano usa Opta); «faltas» = cometidas; esperado sin factor del rival (no hay dato de qué concede cada rival por puesto); once oficial no verificable en el repo.
