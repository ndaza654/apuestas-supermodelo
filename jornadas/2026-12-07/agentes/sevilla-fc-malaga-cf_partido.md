# Sevilla – Málaga (LaLiga, 7-dic 15:00 Bogotá) — estadísticas de partido

Revisión de las patas de estadística de los combos BB registrados en `bb/bb_boost_resumen.json`. Fuentes: `fichas/ficha_sevilla-fc-malaga-cf.*`, `sofascore/`, `contexto/`, `notas/`, `arbitros/`, `previas_flashscore/`, `alineaciones` dentro de `sofascore/`. Cuotas del 6-dic ~21:32 Bogotá (una sola lectura, sin relectura); onces PROBABLES (Sofascore 7-dic 02:46 UTC), sin oficiales; sin navegador. Precios de combo estimados (no leídos).

## Enfoque de mercados
Pesan fueras de juego de Sevilla y tiros al arco de Málaga (las dos patas en revisión). Remates/faltas/saques son contexto: Sevilla local favorito (modelo 68 %), Málaga último con 0 victorias en 14; guion abierto (goles esperados 3,6). Árbitro no pesa en fueras ni tiros al arco.

## Pata 1 — Fueras de juego Sevilla Más 1,5 (≥ 2) @1,57 (combo principal)
- Línea/cuota: local Más 1,5 @1,57 (catálogo = cupón estimado). p del modelo de la pata 0,59 (solidez 1,0).
- Esperado 2,22 (Sevilla a favor 2,44; los rivales de Málaga hicieron 2,0 en contra). Colchón +0,72. Precio 1,57 equivale a 64 %; un Poisson simple con media 2,22 da ≈ 65 % (cálculo propio, referencia).
- X de 10: Sevilla 7 de 9 (2,3,2,3,2,5,0,0,5; falta el dato del Levante); Málaga (fueras de sus rivales ≥ 2) 7 de 10 (4,3,2,3,3,2,0,2,1,0). Cumple en ambos. Directos: 0 usables (la ficha trae 0; Sofascore lista 6 de 2015–2018, plantillas distintas, no cuentan).
- Matiz: solo LaLiga, Sevilla 5 de 7 y los rivales de Málaga 5 de 8; los dos Copa (rivales de categoría inferior) suman 2 de 2 y 2 de 2. Últimos 5 de Sevilla: todos ≥ 2. Las dos fallas de Sevilla (0) fueron Osasuna y Real Madrid. Un «exactamente 2» basta, pero 2 es el borde.
- Contexto: Sevilla necesita ganar (+), once probable 4-2-3-1 con un solo delantero (Stassin) y extremos (Vargas, Correia) (+ para fueras); Málaga 3-4-2-1 con 5 defensores (sin dato de línea defensiva: no sé si juega alta o baja); Sevilla promedia 46,5 % de posesión (no domina el balón por promedio). Bajas Sevilla: A. González y Carmona (Sofascore). Sin dato de sede por partido (Sofascore no trae casa/fuera en `forma`).
- Veredicto: APOYA (cumple 7 y 7, colchón corto +0,7, sin directos, sin contexto en contra). El precio ya lo descuenta (64 % contra ≈ 65 % por datos): es una pata de regularidad, no de valor.

## Pata 2 — Tiros al arco Málaga Más 3,5 (≥ 4) @2,42 (combo alternativa)
- p del modelo de la pata 0,38 (solidez 0,6); el precio exige 41 %: el modelo la ve por debajo del precio.
- Esperado 4,8 (Málaga 4,6 a favor; Sevilla concede 5,0). Colchón +1,3.
- X de 10: Sevilla concede ≥ 4 en 6 de 10 (4,9,3,2,5,2,2,8,8,7); Málaga hace ≥ 4 en 7 de 10 (5,5,0,8,5,3,3,6,7,4). NO cumple (6 < 7 en Sevilla). Directos: 0.
- Matiz: Sevilla concedió 4, 9 y 3 en sus últimos 3 (tendencia a la baja de Málaga en remates: 7,3 en los últimos 3 contra 9,5 de promedio, según `contexto`). Cuando Málaga marcó (8 de 10 partidos) tuvo ≥ 4 al arco en 6 de 8; la pata se solapa con «Málaga marca Más 0,5» (conjunto Sevilla 6 de 10 / Málaga 6 de 10 con ambas): Betano descuenta ese solape (precio estimado 5,32 con producto 6,35).
- Contexto: Málaga promedia 54,1 % de posesión (más que Sevilla) y necesita ganar (+); Sevilla favorito que se adelanta baja el ritmo y Málaga empuja (+ para Málaga al arco) o cierra (−); Málaga sin Dotor, Lobete ni Garrido (sin dato de su rol ofensivo: no lo afirmo); Flashscore previa: Sevilla con ≥ 3 al arco en sus 10 de local (apoya otra cosa, no esta).
- Veredicto: NEUTRAL débil (datos a favor por esperado y Málaga 7/10, pero no cumple y el modelo está por debajo del precio). Es la pata más floja del combo alternativo.

## Línea de partido mejor para el guion
- Málaga tiros al arco Más 2,5 (≥ 3) @1,60: Sevilla concede ≥ 3 en 7 de 10, Málaga hace ≥ 3 en 9 de 10; cumple en ambos; colchón +2,3. No sirve para subir el precio del BB (producto del combo con 3 patas queda < 5,00), sirve como predicción de guion (cuota ≥ 1,35).
- Málaga remates Más 7,5 @1,57: 7 de 10 y 8 de 10, cumple, colchón +5,9 (Málaga hizo ≥ 8 en 8 de 10; promedio 14,0). No la propongo como sustituta en el combo: con goles + fueras el conjunto de Sevilla baja a 3 de 9.

## Lectura de partido (puntos de las fichas)
**Remates y tiros al arco** — (1) Dominio: Sevilla 16,6 remates a favor / 6,2 al arco, Málaga 14,0 / 4,6; xG Sevilla 1,73 contra 1,18 (a favor) → favorito en llegadas; posesión al revés (46,5 contra 54,1): a favor de que Málaga también llegue. (2) Necesidad de ganar: ambos «necesita_ganar» → a favor de más remates de los dos. (3) Rival que se encierra: sin dato de bloque bajo de Málaga; Málaga concede 4,9 al arco y Sevilla 5,0 → a favor. (4) Marcador temprano: sin dato; riesgo declarado. (5) Portero y bajas: portero Herrero (Málaga) y Vlachodimos (Sevilla), sin datos de atajadas en ficha para el portero individual; bajas arriba. Once probable, no oficial. (6) Liga/nivel: LaLiga con dos partidos de Copa contra rivales menores dentro de los 10 de cada uno: infla (Sevilla 24 y 30 remates en Copa). (7) Regularidad: cumple en fueras, no en al arco 3,5.
**Saques/fueras** — Saques de meta esperados 15,35 (Sevilla 7,6, Málaga 7,75), sin pata en combos: sin dato de «dominador claro» que lo desmienta; neutral. Saques de banda: 40,0 esperados, sin estrategia (no se evalúa). Fueras: ver pata 1.
**Tarjetas/faltas** — Árbitro Hernández Maeso: 4,53 amarillas por partido (101), últimos 20: 3,7 amarillas, 5 penales; LaLiga 2026/27: 23,5 faltas por partido (n 8), 2025/26 24,8 (n 19). Faltas esperadas 25,05 contra línea 25,5 (colchón +0,5 Menos): sin margen; derbi regional y necesidad de ganar suben tarjetas. Ninguna pata de faltas/tarjetas en los combos de este partido; sin lectura más allá.

## Predicciones comprobables para el `guion`
1. Sevilla ≥ 2 fueras de juego (Más 1,5 @1,57).
2. Málaga ≥ 3 tiros al arco (Más 2,5 @1,60); con ≥ 4 solo como apuesta de mayor riesgo (3,5 @2,42, no cumple).

## Límites
Una sola lectura de cuotas (6-dic ~21:32 Bogotá) y precios del combo estimados; onces probables; sin directos usables; muestra de 10 con 2 partidos de Copa contra rivales menores; fueras de Sevilla n 9; Sofascore y Betano (Opta) pueden contar distinto fueras y tiros al arco; sin sede por partido; sin faltas recibidas; mis Poisson son referencia propia, no el modelo del repo.
