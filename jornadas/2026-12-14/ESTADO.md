# Estado de la recolección · lunes 14-dic-2026

Pedido de Esteven (13-dic, 22:22 Bogotá): recolectar los datos de los 14 partidos de sus Favoritos de Flashscore para el lunes. Lectura hecha la noche del 13-dic (≈ 22:25 a 22:55 Bogotá). **No se colocó ni se preparó ninguna apuesta.**

## Lo que no se pudo leer (y por qué)

- **Betano: sin leer.** El navegador en la nube recibe «Access restricted» por país y el Chrome del usuario no estaba conectado. Sin cuotas no hay `betano/`, `entradas/`, fichas del pipeline ni modelo SM-1.2: `correr_jornada.py` **no se corrió**.
- **Sofascore: bloqueado (403) desde la nube.** Por eso no hay `sofascore/<clave>.json` nuevos, ni tabla de posiciones, ni historial de jugadores (`jugadores_sofascore/`) para mercados de jugador. Las notas dejan `tabla` e `importancia` vacías.
- **ValueStats: no abrió desde el navegador.** Los árbitros con historial salen de lecturas anteriores guardadas en el repo (fecha en cada archivo).

## Líneas sin cuota (pedido del usuario, 13-dic 23:16 Bogotá)

Esteven pidió las líneas sin esperar las cuotas. `recoleccion/lineas_sin_cuota.py` arma una rejilla de líneas estándar alrededor del esperado de cada mercado de equipo (córners, remates, al arco, faltas, fueras, saques de meta y de banda, tarjetas, goles; total, local y visitante) y la evalúa con las funciones de `ficha.py` (esperado, colchón, X de 10, «cumple» 7 de 10).

- **3.396 líneas** en los 14 partidos; **431 cumplen**. Resumen en `lineas_sin_cuota.md`, todas en `lineas_sin_cuota.csv` y en `registro/lineas.csv` (cuota vacía, `cuotas_leidas` = «sin cuota (Betano no leído)»).
- **Sin cuota de casa:** no hay EV, p_mercado ni modelo. La p es la frecuencia de la ficha (veces que se cumplió en los 20 partidos de los dos equipos) y la cuota justa es 1/p. Sirve para ordenar, no dice que haya valor.
- Las líneas no son las que ofrece Betano: al leer Betano habrá que correr `correr_jornada.py` y esas filas reemplazan estas.
- Sin mercados de jugador, resultado ni ambos marcan.

## Cuotas de otras casas (pedido del usuario, 13-dic 23:32 Bogotá)
Betano sigue sin leerse. Se tomaron cuotas de dos sitios que sí abren desde la nube, solo leyendo (sin cuenta), el 14-dic entre 04:34 y 05:47 UTC:
- **Oddschecker (Reino Unido):** 24 casas, sin exchanges. Goles, córners, tarjetas y remates al arco (total y por equipo) donde existen; 12 de 14 partidos (no tiene Al Sadd–Al Rayyan; U. Católica–Everton da 404).
- **Flashscore, pestaña Odds:** más/menos goles del partido en 14 de 14, con casas de EE. UU. (bet365.us, BetMGM.us, DraftKings, Fanatics); el navegador sale por EE. UU.
- DraftKings no abre (bloqueado). Nadie ofrece faltas, fueras de juego ni saques.
Resultado (`recoleccion/cuotas_otras_casas.py`): 696 líneas con cuota; 124 de las 431 que cumplen; 65 con EV positivo a la mejor cuota y 47 también a la mediana. El EV usa la p de la ficha, no el modelo SM-1.2. Detalle en `cuotas_otras_casas.md` y `.csv`; lo leído en bruto en `cuotas_otras_casas/`. En `registro/lineas.csv` esas 696 filas llevan la cuota, la casa en la nota y p_mercado sin margen.

## Betano leído y mini Bet Builder (pedido del usuario, 14-dic 11:22 Bogotá)
- **Betano leído en el Chrome de Esteven** (sesión abierta por él, solo lectura) el 14-dic a las 11:25–11:32 Bogotá: 13 de 14 partidos (Al Sadd–Al Rayyan no está en Betano). Se pasaron al repo solo las líneas Más/Menos de equipo y del partido completo (filtro cuota 1,20–3,20, sin líneas ,25/,75): `raw/bet_<slug>.txt` → `betano/`. **No se pasaron** resultado, ambos marcan ni jugadores (la herramienta del navegador corta y filtra la salida).
- `correr_jornada.py` corrido: 13 fichas, modelo SM-1.2, 1.556 líneas en `registro/lineas.csv`. Estas filas **reemplazaron** las líneas sin cuota y las 696 de otras casas del 14-dic en `registro/lineas.csv` (siguen en `lineas_sin_cuota.csv` y `cuotas_otras_casas.csv`).
- `armar_entrada.py` acepta ahora alineaciones con solo el nombre (lectura de Flashscore sin pid) y bajas como diccionario.
- Mini BB: candidatos `bb/cand3o_<clave>.json` (`cuota3_offline.py`), precio real de cada combinada con el catálogo Bet Builder y `mc-leg` de Betano a las 11:32. Registrados con `recoleccion/registrar_mini_bb_betano.py` (spec `bb/mini_bb_1150.json`) en `bb/bb_boost_resumen.json`: 13 principales (10 de 3 patas, 3 de 2 patas) y 6 alternativas. Entrega `entregas/2026-12-14/1145_mini_bb_betano.md`. No se apostó ni se añadió nada a un cupón.

## Qué se leyó

| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Lista de partidos y mid | flashscore.mobi (hoy) | 13-dic 22:35 | 14 de 14 |
| Últimos 10 por equipo | caché del repo (Sofascore de jornadas anteriores + `resultados/`) y partidos nuevos en flashscore.mobi | 13-dic 22:30–22:45 | 28 de 28 equipos con 10 partidos; con estadísticas ≥ 7 de 10 en los 28 (Gaziantep 8, Andorra 9, Braga 9) |
| Kifisia y Teplice | 5 partidos de flashscore.mobi + 5 sacados de la caché de sus rivales (invertidos) | 13-dic 22:50 | 10 de 10 cada uno |
| h2h | flashscore.mobi | 13-dic 22:45 | 14 de 14, solo fecha y marcador (sin estadísticas) |
| Árbitro, estadio, once probable, bajas | flashscore.com ficha del partido | 13-dic 22:40–22:48 | árbitro 12 de 14; once probable y bajas 11 de 14 |
| Historial del árbitro | caché del repo (ValueStats de lecturas anteriores) | según archivo | 7 de 12 árbitros |
| Previas | flashscore.com (fetch de la página) | 13-dic 22:50 | 5 previas (4 humanas con apuesta, 1 IA sin apuesta) |

## Por partido

| Hora | Partido | Partidos con stats (local · visitante) | Árbitro | Once probable | Previa |
|---|---|---|---|---|---|
| 11:00 | Al-Sadd SC – Al Rayyan | 10/10 · 10/10 | no publicado | no | no |
| 12:00 | NK Lokomotiva Zagreb – GNK Dinamo Zagreb | 10/10 · 10/10 | Culina A. (sin historial) | sí | no |
| 12:00 | Kifisia – OFI Creta | 10/10 · 10/10 | Fotias V. (con historial) | sí | no |
| 12:00 | Gaziantep FK – Besiktas JK | 8/10 · 10/10 | Turkmen M. (sin historial) | sí | sí |
| 12:30 | Atalanta – Genoa CFC | 10/10 · 10/10 | Pairetto L. (con historial) | sí | sí |
| 12:30 | FC Otelul Galati – Petrolul Ploiesti | 10/10 · 10/10 | Fesnic H. (con historial) | sí | no |
| 13:00 | Nordsjælland – Lyngby BK | 10/10 · 10/10 | Kehlet J. (sin historial) | no | no |
| 13:00 | FK Teplice – AC Sparta Praha | 10/10 · 10/10 | Volek S. (con historial) | sí | no |
| 14:30 | CD Eldense – FC Andorra | 10/10 · 9/10 | Sanchez J. (sin historial) | sí | no |
| 14:45 | Juventus FC – AC Monza | 10/10 · 10/10 | Marchetti M. (con historial) | sí | sí |
| 15:00 | RCD Espanyol – RC Celta de Vigo | 10/10 · 10/10 | Soto Grado C. (con historial) | sí | sí |
| 15:00 | Hull City – Tottenham Hotspur | 10/10 · 10/10 | Harrington T. (con historial) | sí | sí |
| 15:15 | SL Benfica – SC Braga | 10/10 · 9/10 | Silva D. (sin historial) | sí | no |
| 18:00 | Universidad Catolica – Everton de Vina Del Mar | 10/10 · 10/10 | no publicado | no | no |

## Límites del dato

- Los partidos nuevos leídos en flashscore.mobi traen solo estadísticas del partido completo (sin primer tiempo) y sin nombre de competición; cada archivo lo avisa en `avisos`.
- En Eldense, el partido `4ptMcHmR` (Tenerife, 2-dic) trae estadísticas parciales (sin xG, saques de arco ni atajadas).
- Flashscore no rotula de qué equipo es cada columna de bajas; se tomó izquierda = local (comprobado con captura en tres partidos). Dos dudas quedaron sin equipo: Bran Flores (Otelul–Petrolul) y Kodes P. (Teplice–Sparta).
- La previa de Atalanta da a Kessié fuera y la de Espanyol a Roberto Fernández en duda, pero ambos figuran en el once probable de Flashscore.
- «Silva D.» (Benfica–Braga) no se cruzó con «Oliveira da Silva D.» del repo: puede ser otro árbitro, así que queda sin historial.
- Al Sadd–Al Rayyan (final de la Copa de Qatar) y U. Católica–Everton (final del play-off, estadio El Teniente, neutral) no tienen árbitro ni alineación publicados; Nordsjælland–Lyngby tampoco tiene once probable (la ida la ganó Lyngby 4-0).
- Sin historial de jugadores: los mercados de jugador del 14-dic no tienen base hasta leer Sofascore.

## Archivos

- `flashscore/<clave>.json` (14): forma de los últimos 10 por equipo, h2h, árbitro, estadio, avisos.
- `arbitros/<clave>.json` (14), `notas/<clave>.json` (14), `alineaciones/<clave>.json` (11), `previas_flashscore/` (5 + `_lista.json`).

## BB Boost Hull City – Tottenham (13:55)
Mejora Diaria 25 % Premier League. Principal 5,60 (conjunto 3/10 y 2/10; modelo 14,9 % contra 14,8 % con boost) y alternativa 5,30 (conjunto 4/10 y 0/10; modelo 19,7 % contra 15,7 %), precio real de Betano 13:53. Detalle en `entregas/2026-12-14/1355_bb_boost_hull_tottenham.md`; registro `hull-city-tottenham-hotspur__bbboost`.
