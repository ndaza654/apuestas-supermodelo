> Entrega 15-dic-2026 ≈ 22:30 (Bogotá) · Balance **sin plata** (el usuario retiró el dinero) + mantenimiento general de calificación.
> Fuentes: Sofascore (`/api/v1`, 54 partidos, 15-dic), Flashscore (feeds df_st/df_su y alineación del DOM) y ČTK para el aplazamiento de Jablonec. Cuotas: las ya registradas en `registro/lineas.csv` (sin relectura de Betano hoy).
> Límites: ver al final. Informe interactivo: `jornadas/2026-12-15/balance/balance.html` (13–15 dic, 51.512 líneas con resultado).

# Balance del 15-dic (13 → 15 dic) · sin plata

**Alcance:** solo dinámica del modelo y del sistema (el usuario retiró el dinero: no hay stake, ROI ni boletos). Se calificó **todo** el registro: 568.913 líneas desde el 12-nov, 0 sin resultado. «Nula» = el jugador no jugó, partido aplazado o fuente sin el dato (declarado en la nota de cada línea).

## 1 · Calificación (mantenimiento general)


- Se cerró el atraso: 30-nov, 3-dic, 4-dic, 7-dic, 10-dic, 11-dic, 12-dic, 13-dic, 14-dic y 15-dic (54 partidos leídos de Sofascore: resultado, estadísticas, alineaciones, incidentes).
- **Jablonec–Bohemians (13-dic): aplazado** (terreno no apto; ČTK 13-dic + Sofascore «postponed») → 791 líneas «nula».
- **U. Católica–Everton (14-dic)** y **América–Once Caldas (15-dic)**: Sofascore sin estadísticas de equipo; córners completados con Flashscore (df_st). Goleador y tarjetas de América con la alineación de Sofascore + incidentes de Flashscore.
- **Craiova–Dinamo (3-dic, Copa de Rumanía)**: Sofascore sin alineación; se usó la alineación e incidentes de Flashscore (hat-trick de Al Hamlawi, 8 amarillas). **Asistencias: la fuente no las registra** → líneas «asiste / anota o asiste» en «nula» (salvo Al Hamlawi, que anotó). Remates y tiros al arco por jugador: sin tabla; el Dinamo tuvo 0 tiros al arco (todas sus líneas «falló»).
- Lazio–Roma (13-dic): el bloque de jugadores venía con nombres abreviados y no casaba; se reemplazó por el de Sofascore (322 líneas calificadas).


## 2 · Estrategia 1 · filtro v1 (congelada el 5-dic)


- Hasta el 5-dic: 382 líneas, **58,6 %** contra 53,1 % del precio (+5,6 pts).
- **Después del 5-dic (la prueba hacia adelante): 265 líneas, 50,9 % contra 53,2 % del precio (−2,3 pts, IC ±6).** La ventaja de la muestra inicial **no se sostuvo**: queda en ruido. Solo equipo 52,2 % (−1,1), jugador 46,8 % (−6,3, n 62). Por mercado (n pequeño, pistas): remates +4,1 pts (n 63), faltas +6,2 (n 20), tarjetas +5,4 (n 17); córners −15 (n 26) y goles −17 (n 22).
- 13–15 dic: 74 líneas, 52,7 % (−0,5 pts) → igual al precio.


## 3 · Estrategia 2 · BB Boost


- 15-dic América–Once Caldas: **no se dio** (1-0; cayeron «Once Caldas o empate» y «córners Más 9,5», que tuvo 5). El «X de 10 conjunto» era 1 y 2 de 10: la señal de facilidad baja ya lo advertía.
- Acumulado (80 combos con precio real): 20,0 % contra 18,2 % del precio; **después del 5-dic: 3 de 24 (12,5 %)**. Perdidos por una sola pata: 30 de 65.
- Mini BB «cuota27» (106 partidos): 37,7 % contra 36,9 % del precio (+0,8): igual al precio.


## 4 · Guion y pronósticos


- Guion comprobable: 13-dic 78 de 124 predicciones (63 %); 15-dic 15 de 28 (54 %). El guion acierta más lo que paga poco (polvo de leche 80 %, «revisar» ≥1,40 64 % con cuota media 1,56 — lo que el precio ya decía).
- Pronósticos Flashscore: 13-dic 7 de 19, 14-dic 1 de 4, 15-dic 0 de 1.


## 5 · Lectura honesta

Con todo calificado, ni el filtro v1 ni el BB muestran ventaja sobre el precio fuera de la muestra de selección; la regla escrita (n ≥ 150 partidos del filtro con IC por encima de 0) todavía no se cumple a favor: con 265 líneas nuevas el resultado es ≤ 0. No se cambia la v1 a mitad de camino; las variantes (quitar jugador, tope por partido) se miden aparte como v2. Límites: Flashscore no trae faltas recibidas; entradas de Flashscore ≠ entradas totales de Betano; asistencias de la Copa de Rumanía sin dato; criterios de tipsters sin resultados verificados.


## Archivos tocados
- `recoleccion/fusionar_resultados.py` (nuevo: fusiona resultados nuevos con los guardados sin pisarlos y normaliza «A vs B» → «A - B»).
- `recoleccion/calificar_lineas.py` y `calificar_jugadores.py`: variable `LINEAS_CSV` para calificar jornadas ya archivadas (`registro/lineas_archivo/`).
- `registro/lineas.csv` + archivo del 26-nov al 4-dic, `jornadas/<día>/resultados/*`, `registro/sugerencias.csv`, `balance_bb*.json`, `aprendizaje_combos.json`, `empates_papel.csv`.
- Libro `registro/libro_apuestas.xlsx` NO se amplió esta vez (32 MB, sin boletos; el dashboard y `registro/` llevan la memoria).
