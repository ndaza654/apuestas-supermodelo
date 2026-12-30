# Bitácora de análisis y métodos · 4 al 13 de noviembre de 2026

Qué se entregó cada día, con qué modelo y qué criterios, qué se midió y qué límites tiene. Hecha el 12-nov a partir de los documentos del proyecto y del repo. Es la versión legible de `registro/metodos.csv`; las líneas del 9, 11 y 12 de noviembre están en `registro/historial_lineas.csv` (323 líneas con cuota, probabilidad y EV; las del 9 y 11 ya tienen resultado real, las del 12 se califican esta noche; la columna de apuesta está vacía).

## 2026-11-04 a 2026-11-08 · Modelo viejo (v1→v2), antes del supermodelo

- **Qué se entregó:** Líneas sugeridas por partido y boletos recomendados; etiquetas VALOR / «justa» / RIESGO
- **Criterios:** Probabilidad propia con promedios; etiqueta VALOR si el modelo veía ventaja sobre el precio; dominio del día en el simulador (corr. gol–remates 0,34)
- **Medido:** 151 líneas calificadas: 72/151 acertadas (48 %) contra ~50 % del precio. VALOR 5/11, «justa» 10/14, RIESGO 8/22. Boletos recomendados 27/51 (53 %) contra 39/77 (51 %) del resto. En vivo 3 de 13 boletos. Por mercado frente al precio: tarjetas +8, tiros al arco +12, fueras +20, faltas −2, córners −1, goles −7, remates −12
- **Límites:** Muestras de 4 a 30 por grupo: alertas, no reglas. No se calificaron líneas de jugador. 4 partidos sin resultado. El detalle por línea está en la hoja Balance_lineas_sugeridas_4-8_nov_2026.xlsx, no en el repo
- **Fuente:** claude/balance_lineas_sugeridas_4-8nov.md

## 2026-11-09 · Modelo v2 con calibración parcial (DOMINIO q 0,15; FORMA_RITMO 40; FORMA_EQUIPO c 24) y convención sim./ajust. de los combos

- **Qué se entregó:** 6 partidos: «justo», «evitar», líneas con valor y 3 combos de misión
- **Criterios:** Probabilidad = 50 % modelo + 50 % mercado; combos con EV simulado y ajustado; «justo» si EV sim ≥ −1 % y ajustado ≥ −7 %; cuota mínima; leer el total del cupón, no la tarjeta
- **Medido:** Boletos «justo» 5/12 (esperados 4,4; +4,65 u); «evitar» 1/7; combos de misión 0/3; 4 líneas con valor 0/4. Brier modelo 0,1900, combinada 0,1917, mercado 0,1937: no distinguible de cero. Día de pocos goles (11 reales contra 17,2 esperados)
- **Límites:** 6 partidos: nada concluyente. No se sabe qué boletos jugó el usuario. 7 errores propios (combos que dependían de la misma idea, stress de una sola pata, Ambos No con stake pese al aviso, entre otros)
- **Fuente:** claude/balance_9nov.md · claude/calibracion_9nov.md

## 2026-11-10 · SM-1 (supermodelo): calibración con 238.858 partidos reales

- **Qué se entregó:** Sin partidos nuevos: reconstrucción del modelo y prueba de los sistemas de tipsters
- **Criterios:** Base = precio de Betano sin margen por método de potencia; simulador minuto a minuto calibrado con 62.164 partidos; corrección de dependencia entre patas; prior de 38 ligas; alertas de discrepancia (15 pts) y de contexto (10 pts); CLV con cuota de cierre; modo en vivo; revisión independiente
- **Medido:** El mercado le gana a los promedios de goles en todas las ligas (log loss 0,969 contra 0,988). Los sistemas de filtros de tipsters (Ingeniero Analista, Jeke, Sharpods): 20 probados en 160.000+ partidos, ninguno supera el margen. Backtest 5-nov: SM-1 iguala al mercado (Brier 0,2322)
- **Límites:** Las cuotas de calibración son europeas, no de Betano.co. Ningún tipster de córners, tarjetas o jugadores tiene historial verificado
- **Fuente:** claude/calibracion_10nov.md · claude/mapa_de_origen_10nov.md

## 2026-11-11 · SM-1.1 y SM-1.2

- **Qué se entregó:** Combi de 6 partidos (2 líneas cada uno); Turquía–Bélgica a fondo. Reglas fijas: primero leer lo que ofrece Betano, jugadores y parejas siempre, enfoque de mercados al inicio
- **Criterios:** Hoja con media esperada por bloque (modelo contra Betano); «Enfoque de mercados» en palabras; cuota mínima del cupón. Confiables ≥1,30 y de más riesgo 1,50–1,70
- **Medido:** El modelo coincide con el mercado en los 6 partidos; la única «ventaja» (Londrina–Náutico) viene del ajuste de contexto, una hipótesis no medida. Turquía–Bélgica: sin valor verificable. Combinar las 6 patas confiables: cuota 6,77, p ~13 %, EV ≈ −12 %
- **Límites:** Resultados de estos partidos sin calificar todavía. Saques de banda 1T daba un falso valor (+16 %) por un defecto del reparto por tiempos
- **Fuente:** claude/combi_11nov.md · claude/turquia_belgica_12nov.md · claude/supermodelo_guia_rapida.md

## 2026-11-12 (mañana) · SM-1.2 + enfoque de mercados

- **Qué se entregó:** 9 partidos con 3 combinadas; 38 líneas en 3 tipos: alta probabilidad, valor y extra
- **Criterios:** Igual a SM-1.2; contexto = árbitro frente a una referencia de 47 partidos, bajas de 1 a 4 días y clima. Cuotas de las 00:05 (cuota mínima obligatoria)
- **Medido:** El modelo casi no se aparta de Betano; el EV de 1,7 % a 6,7 % viene de hipótesis de contexto, sin validar. Las combinadas tienen una pata por partido; la «exótica» (5 patas, ~11 %) es de alta varianza
- **Límites:** Sin calificar: los partidos se juegan el 12-nov. Curazao–Panamá no tenía cuotas. Referencia de árbitros débil (47 partidos de la Nations League). Bug conocido: saques de banda 1T
- **Fuente:** claude/analisis_12nov.md · claude/retrospectiva_12nov.md · jornadas/2026-11-12/picks.json

## 2026-11-12 (tarde) a 2026-11-13 · Fichas por mercado + agentes en el repo (cambio de método)

- **Qué se entregó:** Jornada del 13-nov: 10 partidos aptos, 87 líneas que cumplen (córners 26, goles 23, partido 19, tarjetas 13, jugadores 6) y 12 combinadas
- **Criterios:** Muestra de 7+7 partidos y directos; regularidad «X de 7» (cumple con 5 o más en ambos); colchón informativo; el objetivo es la probabilidad de la línea, no el error de cuota; el modelo SM-1.2 solo se usa en combinadas, 1X2 y alertas
- **Medido:** Nada medido todavía: la jornada del 13-nov se juega después. Registro lado a lado de ficha y modelo en registro/lineas.csv
- **Límites:** Sin estadística de árbitro, de 1T/2T ni de directos en varios partidos; alineaciones en 4 de 11 partidos; tarjetas solo con amarillas. Los criterios vienen de tipsters y medios sin resultados verificados
- **Fuente:** jornadas/2026-11-13/informe_final.md · claude/criterios_por_mercado_12nov.md

## Lo que falta para cerrar el ciclo

- **Qué apostó el usuario:** ningún documento lo registra (el balance del 9-nov ya lo decía). Las columnas `apostada`, `stake` y `resultado` de `historial_lineas.csv` y `lineas.csv` esperan ese dato.
- **Resultados reales:** los del 11-nov ya están (6 de 12 líneas cumplidas, `jornadas/2026-11-11/resultados/`). Faltan los del 12-nov (esta noche) y los de la jornada del 13-nov; se recogen de Flashscore con el navegador del PC.
- **Líneas del 4 al 8-nov:** solo existen como cifras agregadas y en la hoja Balance_lineas_sugeridas_4-8_nov_2026.xlsx (hoja «Líneas», 151 líneas). Esa hoja no está en el repo ni en el proyecto: hay que subirla para pasarla al historial. Las del 9-nov sí se recuperaron (273 líneas, del apéndice del balance).
- **Lectura honesta hasta hoy:** en todas las pruebas el modelo quedó igual al mercado, y ninguna regla de tipsters o de ficha tiene todavía resultados propios que la respalden.


## Libro consolidado (`registro/libro_apuestas.xlsx`)
Hoja de cálculo para filtrar y auditar: «Panorama» (fórmulas), «Líneas» (las 323 de `historial_lineas.csv`, con columnas amarillas de apuesta), «Métodos» (de `metodos.csv`) y, debajo, las hojas del balance real del 4 al 8-nov del usuario (Boletos, Selecciones, Banca…). Se regenera desde los CSV; el valor de 1 u en su hoja es 3.750 COP (CLAUDE.md dice 3.700: por confirmar).

## 12-nov, cierre (resultados y apuestas)
- Resultados reales de los 9 partidos del 12-nov (Flashscore, `jornadas/2026-11-12/resultados/`). De las 38 líneas de `picks.json`: 24 cumplieron, 9 fallaron y 5 fueron asiáticas con pago parcial (media ganada/perdida, no cuentan como acierto ni fallo). Sobre las 33 completas: 73 % (p media del modelo 69 %). Por tipo: alta 7/8, valor 4/7, extra 13/18. Senegal–Sudán (4-1) tumbó 3 de 3 líneas de goles Menos.
- Boletos del usuario 9–12 nov (13; Betano, solo lectura): en `registro/libro_apuestas.xlsx`, hoja «Boletos 9-12». Dinero real 153.875 apostado, 91.375 cobrado, neto −62.500; 2 de 11 ganados. Sumado a 4–8 nov: neto +12.125 en 59 boletos con dinero real.
- 16 líneas del historial fueron patas exactas de un boleto suyo (columna `apostada` = Sí); solo 4 cumplieron. El resto de sus patas (atajadas, tiros al arco, anota o asiste) no está en el análisis de líneas.

## 13-nov · Serbia–Alemania con Boss Builder (+25 %; 3 patas ≥ 1,50; total ≥ 5)
- Entregado: `jornadas/2026-11-13/boss_builder_serbia-alemania.md`. Mejor trío con precio real ≥ 5: Goles Menos 3.5 + Córners Más 9.5 + Ambos marcan No = 5,00 (p modelo ≈ 19–21 %). Se leyeron ~20 precios del Bet Builder en la página; precio × p del modelo ≈ 1,0 (0,76–1,05): el builder no regala ventaja salvo el bono.
- Hallazgo: con «total ≥ 5» el techo de probabilidad es ≈ 20 %; cualquier trío más probable paga menos de 5.
- Error del lector corregido: líneas por equipo de otros periodos («Serbia tarjetas 1T 0.5») se mezclaban con las de partido completo. Jornadas previas (11 y 12-nov) pueden tener líneas mal puestas; releer si se reutilizan.
- Se midió: nada todavía; resultado del partido se califica mañana (la apuesta la decide el usuario).

## 13-nov · tres informes completos por probabilidad (Países Bajos–Grecia, Escocia–Macedonia del Norte, Eslovenia–Suiza)
- Entregado: `jornadas/2026-11-13/informes_completos/<partido>.md` (generados por `recoleccion/informe_completo.py`; enfoque escrito a mano en `notas/`). Cada uno abre con «Enfoque de mercados» y cubre resultado/goles, córners, estadísticas de partido, tarjetas, jugadores (+ atajadas), parejas y tríos con patas ≥ 1,50, ordenado por probabilidad, no por valor contra la cuota.
- Datos: Betano releído 13:06 Bogotá; alineaciones predichas y últimos 7 de cada jugador, equipo y árbitro desde Sofascore (13:06–13:19, `confirmed:false`), comparadas con las probables de Flashscore del 12-nov (diferencias listadas en cada informe). Jugadores sin historial en Sofascore no se analizan.
- Método de jugadores (cambia respecto a Serbia–Alemania): mezcla Poisson (tasa/90 × minutos) + X de 7 + 1/cuota con pesos 35/35/30 en volumen y 25/15/60 en eventos raros (goles, asistencias, tarjeta), porque con 7 partidos los raros se inflaban frente al mercado. Ajuste favorito/no favorito supuesto, sin calibrar.
- Tarjetas: Poisson con esperado de equipos de Sofascore mezclado 65/35 con el promedio del árbitro; discrepa del modelo en varias líneas (confianza baja, se muestran ambas).
- Corrección: las etiquetas «leído ~13:25–13:35» de los json de Sofascore eran anteriores a la hora real; quedaron como «entre 13:06 y 13:19».
- Se midió: nada todavía; se califica con los resultados del 14-nov.

## 14-nov · recolección de los 21 partidos (sin análisis todavía)
- Entregado: datos en `jornadas/2026-11-14/` (Betano 21/21, contexto Flashscore 21/21, XI probable y bajas 16/21, clima 21/21, clasificación 18/21), con hash verificado archivo por archivo contra el navegador (cada archivo se copió por heredoc y se borró y repitió si no coincidía; hubo 2 desajustes por mi transcripción, corregidos). Pipeline corrido (fichas, informes del modelo, ranking, `registro/lineas.csv` con 12.232 líneas de la jornada).
- Fuentes: Betano (API interna de cuotas, leída 13-nov); Flashscore (feed `df_hh/df_st/df_sui` con `x-fsign`, páginas de alineaciones y clasificación); Open-Meteo (pronóstico). Sofascore no se usó; no se evadió ningún bloqueo.
- Ajuste del extractor de Betano: auto-selección de la pestaña `bt` más completa y filtro FXH2/FYH2; el conteo «14 con id» de la lista era 14 de 21 (los otros 7 se ubicaron con el calendario de la página).
- Código: `armar_entrada.py` ahora lee alineaciones, clima y clasificación (+6 pruebas). Clima a la ficha con umbrales fijos (lluvia fuerte ≥ 7,6 mm/h; viento ≥ 30 km/h; el modelo aplica sus multiplicadores solo si se cumplen o si temperatura < 5 °C: Kosovo, Noruega, Rumanía y Suecia).
- Límites: sin historial por jugador (ningún partido pasa de «no apto» en Jugadores), sin XI en 5 partidos (Banfield–Boca y 4 de Colombia), 3 árbitros sin publicar, sin estadísticas de árbitros. Alineaciones solo probables.
- Se midió: nada todavía; se califica con los resultados del 14-nov (agente `calificacion`).

## 13-nov, 21:55 · balance PARCIAL del 12 y 13-nov (boletos, picks del 12-nov y goles del pipeline)
- Entregado: `entregas/2026-11-13/2155_balance-12-13nov_parcial.html` (generado por `recoleccion/balance_html.py`; datos en `jornadas/2026-11-13/balance/`). Libro `registro/libro_apuestas.xlsx`: boletos 65–77 en «Boletos 9-12» (ahora hasta el 13-nov), nueva hoja «Líneas 12-13 nov» (384 líneas de goles calificadas), lecciones 17–19, Panorama actualizado (4–13 nov: 71 boletos reales, −$1.925).
- Boletos 12–13 nov: 17 reales, 5 ganados, neto −$34.050 (apostado $254.375, cobrado $220.325). Simples +$7.375 vs combinadas/dobles −$41.425.
- Líneas de goles del pipeline (368 con resultado completo): «cumple ≥ 5 de 7» 75 % real vs 42 % «no cumple», pero el precio decía 83 % vs 40 %: sin ventaja sobre el mercado. Picks del 12-nov: 24/33 (73 % vs 69 %); «valor» 4/7.
- Límites: sin estadísticas finales del 13-nov (la ventana emergente de inicio de sesión de Betano bloqueó el navegador y Flashscore no se pudo abrir); marcadores de Moldavia, Andorra, Bulgaria, Eslovaquia, Liechtenstein, Luxemburgo y Morelia tomados del título de la página de Flashscore. Sin leer la apuesta abierta de Betano ni la pata que falló en cada boleto. Inter Bogotá–Santa Fe en curso. Pendiente: córners, tarjetas, remates, jugadores y 1T/2T.
- Nuevo: `recoleccion/calificar_lineas.py` (califica líneas de equipo con un JSON de resultados) y `recoleccion/balance_html.py`.

## 13-nov, 22:40 · balance COMPLETO del 12 y 13-nov
- Entregado: `entregas/2026-11-13/2240_balance-12-13nov.html` (reemplaza al parcial de las 21:55). Libro: notas por pata en los boletos 65–77, hoja «Líneas 12-13 nov» con 4.258 líneas calificadas, lecciones 18–22.
- Equipo (1.460 líneas, 14 partidos, estadística final de Flashscore): «cumple ≥ 5 de 7» 73 % real vs 77 % esperado, ROI −7,5 % con 1 u por línea (sin filtro −6,5 %): separa líneas probables, no da valor. Menos 57 % (ROI −0,9 %) vs Más 44 % (ROI −11,7 %).
- Jugadores (4 partidos con alineación, Sofascore): 1.912 líneas con resultado, 848 anuladas por no jugar; solo 5 «cumple» (4 se dieron); las «no cumple» ROI −61 %; probabilidades de remates/al arco sobrestimadas (41 % vs 59 % en remates 1+).
- Patas de tus boletos: tarjetas Más, goles y patas de jugador tumbaron; córners Más ✓ en 7 patas. Sin identificar: 66, 68 (prórroga) y 75. Apuesta abierta (1): pendiente (sesión de Betano expirada; no se entró con credenciales).
- Límites: jugadores solo en 4 de 14 partidos; Estudiantes–Rivadavia con prórroga en el feed; 1T de saques/al arco/fueras sin estadística por tiempo; Inter Bogotá–Santa Fe pendiente.
- Nuevo: `recoleccion/calificar_jugadores.py`; `balance_html.py` muestra «qué pasó con cada pata» (`patas_calificadas.json`).

## 13-nov, 22:08 · auditoría de todo lo que sugerí (combinadas y sencillas)
- Entregado: `entregas/2026-11-13/2208_auditoria-sugerencias.html` (generador `recoleccion/auditoria_html.py`; datos `registro/sugerencias.csv` armado por `recoleccion/sugerencias.py`). Libro: hojas «Sugeridas» (336 filas) y «Auditoría sugeridas» (fórmulas) + 3 lecciones.
- Sencillas 200/283 (71 %) vs 75 % dicho; cuota < 1,50: 78 % pero −13,6 u a 1 u c/u; 1,50–1,99: 53 %. Combinadas del mismo partido 9/29 (31 %) vs 47 % dicho (las del informe final del 13-nov 3/12 vs 59 %); 2 patas 7/21 (33 % vs 55 %); 3 patas 5/21; 5–6 patas 0/3; Bet Builder Serbia–Alemania 0/4; en vivo 9/12 (75 %). Tuyas de mis variantes: 1 de 3.
- 33 de 46 combinadas fallaron, 17 por una sola pata (goles/resultado 19, córners 15, tarjetas 6). Cambios: máx. 2 patas ≥ 70 % c/u, p conjunta por simulación y recortada, no repetir «córners Más + goles Menos» en varios partidos, cuota < 1,50 = protección.
- Límites: 4–8 nov y combos de misión del 9-nov solo como agregados; una combinada del 12-noche (prórroga) y Luis Suárez «anota» sin verificar; cuota de combinadas = producto/estimada (techo).

## 13-nov, 23:10 · análisis e informe de la jornada del 14-nov (21 partidos, sin navegador)
- Entregado: `entregas/2026-11-13/2310_informe-jornada-14nov.html` (generado por `recoleccion/informe_html.py`, con la pestaña nueva «Análisis»: enfoque de mercados, real hasta hoy, sugerencias con filtros). Texto en `jornadas/2026-11-14/informe_final.md`; detalle de los agentes en `jornadas/2026-11-14/agentes/jornada_<agente>.md` (córners, partido, goles-resultado, tarjetas, combinadas).
- Corrección: al recorrer el pipeline, las fichas calificaban con «7 de 10» una muestra de 7 (nada cumplía). Ahora `ficha.py` detecta la muestra real de la jornada (`muestra_de` / `fijar_muestra`) y usa «5 de 7, n mínimo 5» en fichas, ranking, registro e informe. Con eso cumplen 446 líneas de equipo.
- Nuevo: `recoleccion/analisis_jornada.py` (lo corre también `correr_jornada.py`). Aplica la auditoría: p recortada = p del modelo × el menor factor real (mercado-lado y banda de cuota, suavizado con 20 líneas hacia el global); cuota < 1,50 = protección; 1,50–1,99 = sencilla; combinadas de máximo 2 patas del mismo partido (cada una ≥ 70 % recortada, conjunta de la simulación × 0,80, sin familias con alerta, remates y tiros al arco como una sola familia, cada patrón una vez por día); 3 patas solo lotería; tarjetas y jugadores fuera.
- Sugerencias registradas en `registro/sugerencias.csv` como «pendiente» (58): 38 protecciones, 15 sencillas de 1,50–1,99, 4 combinadas de 2 patas, 1 lotería. `sugerencias.py` las califica solas cuando `registro/lineas.csv` tenga el resultado.
- Real hasta hoy usado para recortar (213 líneas con «cumple» calificadas, 12 partidos): 73 % real contra 77 % dicho; córners Más 24 de 39 (62 % contra 76 %), córners Menos 17 de 20, goles Menos 46 de 59 (78 % contra 87 %), goles Más 21 de 30, tiros al arco 18 de 20, tarjetas Menos 7 de 15.
- Lectura: la p del modelo está pegada al mercado (1 punto de diferencia en promedio); con la p recortada ninguna de las 58 sugerencias tiene EV positivo (el mejor, −8 %). Las 4 combinadas quedan en 48–54 % recortada a cuota producto 1,49–1,61; el agente de combinadas recomienda no apostar ninguna.
- Anomalía Mirassol–Atlético-MG: cerrada. Betano publica escaleras de 23 líneas en tiros al arco, remates y saques de meta; no hay línea mal leída. Series de remates del visitante y saques de meta infladas por partidos desiguales.
- Límites: cuotas del 13-nov 19:01–19:15 sin releer; muestra de 7; alineaciones solo probables en 16 partidos; sin historial por jugador, sin estadísticas de árbitro; situación (previa, motivación, rotación) sin leer, los 21 siguen en «reserva». Pruebas: modelo 106, ficha 27, betano 11, recolección 56.
- Se midió: nada todavía; se califica con los resultados del 14-nov.

## 14-nov, 03:49 · auditoría de todo el repo (tarea programada, solo lectura)
- Entregado: `entregas/2026-11-14/0349_auditoria-repo.html` (filtros por severidad, área y veredicto) y `0349_auditoria-repo.md`. Evidencia y scripts en `jornadas/2026-11-14/auditoria/`. Commit auditado: `11ce7af`. No se cambió código ni datos.
- Conclusión: el repo sirve como registro y análisis honesto, pero no demuestra ventaja sobre Betano. 48 hallazgos: 4 críticos (A1 sin ventaja demostrada, A2 el modelo no mejora al precio, C1 datos transcritos por el chat, G1 reglas de stake del libro sin cumplir), 13 altos, 15 medios, 7 bajos y 9 cosas que están bien.
- Medido (12 partidos de equipo, 4 de jugador): apostar todas las líneas ROI −6,5 % (IC por partidos −11 % a −1 %); «cumple» −7,5 % (IC −21 % a +5 %); Brier mercado 0,2020 contra modelo 0,2047; líneas con el modelo 3 puntos o más sobre el mercado: 35 % real contra 44 % del mercado; «cumple» menos mercado −4,1 puntos; jugadores 11,4 % real contra 23 % dicho.
- El «recorte de p» de `analisis_jornada.py` (13-nov) no pasa la validación dejando un partido fuera: Brier 0,1964 recortada contra 0,1808 cruda. Queda marcado para retirar.
- Boletos reales: 71 con dinero, neto −$1.925; 9–13 nov −$76.550 (ROI −23 %); sin los 2 mejores −$345.316; 17 de 23 boletos del 9 al 13-nov superan el máximo de 7.500 de la hoja «Reglas».
- Pendiente de decisión del usuario: regla de banca, retirar «valor»/EV/recorte, medir cuota de cierre, reconstruir recolección y registro. Nada de eso se hizo en esta tarea.

## 14-nov, 04:00 · análisis de la jornada del sábado (21 partidos, corrida programada)
- Entregado: `entregas/2026-11-14/0400_analisis-jornada-14nov.html` (generado por `informe_html.py`) y `.md` (Enfoque de mercados, 5 mejores líneas por partido, combinadas). Detalle de agentes en `jornadas/2026-11-14/agentes/` (córners, goles-resultado, partido, tarjetas, jugadores, combinadas; 8 partidos con análisis profundo, 13 solo con ficha e informe). Combinadas y sencillas nuevas registradas en `recoleccion/sugerencias.py` (pendientes de calificar).
- Datos/método: Betano leído 13-nov 19:02–19:15 Bogotá; muestra de 7 (cumple ≥5 de 7); modelo SM-1.2; reglas de combinadas de la auditoría del 13-nov (máx. 2 patas ≥70 %, p conjunta por simulación recortada 17,5 %, cuota <1,50 = protección).
- Hallazgo: ninguna línea con ≥5 de 7 en ambos equipos y cuota ≥1,50; los EV son todos negativos salvo ruido y córners Chapecoense local Más 3.5 (+2,3 %, 5/7 y 5/7, partido con alerta del modelo). Jugadores: no apto en los 21.
- Límites: alineaciones probables sin releer, 3 árbitros sin publicar, sin estadísticas de árbitro ni historial por jugador, 5 partidos sin alineación, 13 partidos sin análisis profundo.
- Se midió: nada todavía; se califica con los resultados del 14-nov (agente `calificacion`).

## 14-nov, 14:05 y 14:12 · reanálisis de los 8 partidos de la tarde (a pedido del usuario)
- Entregado: `entregas/2026-11-14/1405_reanalisis-bloque-1445.md` (Portugal–Dinamarca, Irlanda del Norte–Ucrania, Rumanía–Polonia, Suecia–Bosnia) y `1412_reanalisis-bloque-1530.md` (los 4 de Primera A). Líneas de 1,35 o más (preferencia 1,45+) con «cumple 5 de 7», tres Bet Builder de Portugal–Dinamarca (3+ patas de 1,50+, producto 5+) y combinadas entre partidos.
- Datos: Betano releído 13:56 (Europa) y 14:06 (Colombia), solo líneas de equipo (jugadores no releídos); la apertura del 13-nov quedó en `jornadas/2026-11-14/raw_13nov/`. Alineaciones oficiales de Flashscore en los 4 de Europa (~14:00–14:02); Colombia sin alineaciones, con la previa de Flashscore. Pipeline recorrido (muestra de 7).
- Método: p del modelo sin recorte (la auditoría del repo marcó el recorte para retirar); conjunta de las combinadas = producto de las p, sin simulación. Ninguna línea con EV positivo; se dijo en cada entrega junto al «real hasta hoy».
- Registro: 45 sugerencias nuevas «pendiente» (`jornadas/2026-11-14/sugerencias_tarde.json`; `sugerencias.py` ahora lee `sugerencias*.json`).
- Hallazgo aparte: la tarea programada de las 3:45 subió su análisis de la jornada a `main` (commit `2e9d503`, `entregas/2026-11-14/0400_*`), no a esta rama. Sin mezclar; pendiente de decisión del usuario.
- Límites: sin noticias fuera de Flashscore, sin estadísticas de árbitro, clima del 13-nov, el precio real del Bet Builder no se leyó.

## 14-nov, 14:25–14:34 · informe interactivo de la tarde y jugadores de Portugal–Dinamarca
- Entregado: `entregas/2026-11-14/1425_informe-tarde.html`, `1430_jugadores-portugal-dinamarca.md` y `1434_informe-tarde-con-jugadores.html`.
- `informe_html.py`: tarjetas `reanalisis*.md` arriba en «Análisis», tablas en el markdown, filtro «Colchón ≥» (equipo y jugadores), «p modelo ≥» en jugadores y columnas p, EV, esperado, colchón e historial en la pestaña Jugadores.
- Historial por jugador: recolectado solo para Portugal–Dinamarca (Flashscore, pestaña «Estadísticas de jugadores», 10 partidos pasados; `jornadas/2026-11-14/jugadores/`). Sofascore respondió 403/404: no se evadió. Datos transcritos por el chat, sin hash.
- Lectura: en jugadores la p del modelo va pegada al precio y el EV ronda −12 %; solo se informó la regularidad (muestras de 4–6, por debajo del mínimo).
- Corrección: las entregas de los dos bloques se hicieron ~14:05 y ~14:12 (se habían nombrado 1430 y 1448 por una hora mal estimada).

## 14-nov, ~19:00–19:15 · balance parcial e informe v2
- Entregado: `entregas/2026-11-14/1910_balance-parcial.{html,md}` y `1910_informe-v2-{A,B,C}.html`. Libro `registro/libro_apuestas.xlsx`: boletos 78–87 y hoja «Líneas 14-nov» (6.273 líneas calificadas).
- Balance: tus 10 boletos liquidados perdieron o fueron cash-out (neto −$98.450); 2 Bet Builders abiertos. Líneas de equipo con cuota ≥ 1,35: 41 % real contra 41 % del mercado; con «cumple» 5 de 7: 73 % contra 59 % (118 líneas, un día, correlacionadas). Sugerencias: 62 de 93 liquidadas.
- Código: `recoleccion/informe_v2.py` + `plantillas_v2/` (tres diseños, un motor; K, N, n mínimo y equipos ajustables; series por partido y gráficos); `calificar_jugadores.casar_flashscore` («Apellido I.» ↔ nombre de Betano); `recoleccion/flashscore_jugadores.js` (recolector de jugadores con todas las columnas de Flashscore).
- Pendiente: calificar Banfield, Chapecoense, Querétaro y Jamaica–México y los 2 BB abiertos; historial de jugadores de los demás partidos.

## 14-nov, ~19:40 · dashboard: tres prototipos
- Entregado: `entregas/2026-11-14/1940_dashboard-prototipos.md` y tres HTML (A «Mando», B «Móvil», C «Laboratorio»). Código en `dashboard/` (`datos.py`, `src/`, `construir_prototipos.py`); plan en `docs/PLAN_DASHBOARD.md`.
- Mismo motor, 16 páginas, datos del repo en memoria; cambia navegación/densidad. Probado con Playwright a 1440 y 390 px sin errores de consola.
- Pendiente: que el usuario elija diseño y señale mejoras; sigue abierta la lista de decisiones (hosting, entrada de apuestas desde el celular, automatización).

## 14-nov, ~21:20 · recolección de la jornada del 15-nov con historial de jugadores (regla nueva)
- Recolectados 13 partidos del domingo (Betano 19:55, Flashscore, alineaciones 20:16). Historial por jugador completo (10 de 10 partidos por equipo) para los 5 partidos con mercado de jugador de estadística; ver `jornadas/2026-11-15/jugadores/LEEME.md` y `ESTADO.md`.
- Regla nueva en `CLAUDE.md`, `recoleccion/README.md` y el skill `analizar-partido`: sin el historial de esos partidos la recolección no está completa.
- Errores de código hallados y corregidos: (1) con nombres ambiguos (Bellingham, Pašalić, Esposito) el cruce escogía «el primero» y marcaba a Jobe como titular en vez de Jude; ahora se usa el id de Flashscore (`alias_jugadores.json`) y, sin alias, no se asigna; (2) la «ı» turca no se normalizaba (Çakır, Yılmaz, Kadıoğlu, Bardakcı sin historial).
- Chipre–Montenegro sin alineación: sin recomendaciones de jugador. 8 de ~21 favoritos de las capturas no se recolectaron.

## 15-nov, 05:05 · dashboard v2 «Mando»
- Rediseño completo en `dashboard/v2/` (generador `dashboard/construir_v2.py`): estrategia del usuario como filtro en vivo con su resultado en lo ya jugado, gráficos por partido con rival/sede/marcador, escalera de líneas, armador de combinadas con probabilidad y avisos, registro de apuestas. Prueba con las jornadas del 14 y 15-nov. El dashboard anterior (`dashboard/src/`) queda sin tocar.

## 15-nov, ~06:50 · dashboard en línea (GitHub Pages) y unión de ramas
- Hecho: flujo `.github/workflows/dashboard.yml` (cada push a `main` reconstruye `dashboard/construir_v2.py` con todo el registro y publica en Pages), regla «Dashboard en línea» en `CLAUDE.md`, revisión de secretos (archivos e historial: sin claves, tokens ni correos personales; sí códigos y montos de boletos). Link previsto: https://ndaza654.github.io/apuestas-supermodelo/
- Unión: `recoleccion/2026-11-14` se fusionó en `main` (avance simple, sin force). Del 14-nov se conservó la versión de la rama (reanálisis de la tarde); de `main` se añadieron las 6 sugerencias de las 4:00 (S494–S499), sus archivos de agentes, bitácora e índice. 39 marcas «cumple» de Banfield–Boca difieren entre ambas versiones y quedó la de la rama.
- Pendiente del usuario: poner el repo público y activar Pages (Settings → Pages → Source: GitHub Actions); desde aquí el proxy bloquea esos ajustes. La primera corrida construyó bien y solo falló en «configure-pages».

## 15-nov, ~07:45 · histórico del 4 al 15-nov en el dashboard
- Entregado: pestaña «Histórico» (7 vistas) y todos los boletos desde el 4-nov en «Mis apuestas»; análisis en `entregas/2026-11-15/0745_historico-4-15nov-en-dashboard.md`. Datos del 4–8 nov extraídos del libro a `registro/historico_libro.json` (`recoleccion/libro_a_json.py`); cuadran con el libro (48 boletos con dinero, +74.625, 110 de 185 selecciones).
- Hallazgo: elegir solo por cuota 1,40–2,20 pierde claro (−18,7 %, rango −22,9 a −12,9). Tu filtro (regularidad + colchón) separa buenas de malas (+26,5 pts, rango +6,2 a +44,8) pero el grupo que pasa no prueba ganar dinero (+6,5 %, rango −10,0 a +20,0; por jornada +1 %, −17 %, +17 %).
- Corrección: un +13,5 % inicial en selecciones 4–8 era un error (cuota del Bet Builder repetida por selección); ahora solo se calcula precio y ganancia con las 53 selecciones de precio propio.
- Límites: 21–42 partidos por capa; cada capa trae criterios distintos; banca solo 4–8; 15-nov sin resultados.

## 15-nov, 13:36–14:30 · relectura de cuotas, onces oficiales, combinadas BB y contexto por mercado
- Relectura de Betano 13:36 (España–Inglaterra y Bélgica–Italia; hash verificado) y onces oficiales de Flashscore 13:40. Lectura anterior guardada en `betano_previo/` y `raw/previo_1955/`. 310 y 394 cuotas movidas (`cambios_cuotas.json`).
- Entregado: 2 combinadas BB por partido (`entregas/2026-11-15/1400_bb-espana-inglaterra_belgica-italia.md`); recomendado España–Inglaterra. Probabilidades de jugador estimadas por regularidad (7–9 partidos), no del modelo.
- Nuevo: `recoleccion/contexto_mercado.py` (contexto del partido y factores a favor/en contra por mercado, con `notas/<clave>.json`), `recoleccion/cambios_cuotas.py`, y en el dashboard «Contexto del partido», «Contexto de <mercado> en este partido» y «Cuotas que se movieron». Notas escritas para los 4 partidos de Liga de Naciones A con tabla leída; los otros 9 quedan «situación sin leer».
- Límites: criterios de tipsters sin verificar (los del proyecto «Apuestas» no están en el repo); sin estadísticas de árbitro; `registro/sugerencias.csv` no se reescribió en la relectura.

## 15-nov-2026 ~14:45 · Dashboard: orden en Jugadores y filtro de colchón
- Jugadores: selector «Ordenar por» (sentido, probabilidad, colchón, regularidad, cuota) y «Dirección» (mayor a menor / menor a mayor); filtro «Colchón desde».
- Todas las líneas: filtros «Colchón desde» y «Colchón hasta» (las líneas sin colchón calculado se excluyen al usar el filtro). El CSV respeta el filtro.
- El colchón sigue siendo informativo: sin filtro puesto no oculta nada.

## 15-nov-2026 ~14:55 · Dashboard: filtros nuevos en «Lo que te envié»
- Modalidad (sencilla, combinada mismo partido, combinada entre partidos, Bet Builder, en vivo, combinada sin detalle), patas (sencilla, doble, triple, 4 o más), cuota desde/hasta, p desde/hasta (%), resultado (con «parcial») y búsqueda de texto.
- Las barras de acierto ahora van por modalidad y por número de patas, y siguen los filtros. Resumen bajo los filtros: cuántas resueltas se dieron frente a lo que decía la cuota.
- `dashboard/datos.py` agrega `n_patas` a cada sugerencia. En combinadas la cuota es la que estimé en «Crear apuesta», no la de Betano.

## 15-nov-2026 ~17:35 · balance del día (boletos 88–94, líneas y sugerencias calificadas)
- Hecho: leídos los boletos de Betano (solo lectura): hoy 5 boletos, $72.500, todos Perdida (n.º 90–94); los BB del sábado n.º 88 (Chapecoense) y 89 (Banfield) también Perdida (−$15.000). Resultados reales de 12 partidos con Flashscore (`jornadas/2026-11-15/resultados/`) y estadística por jugador de 5 partidos (`jugadores_resultado/`); también se completaron los 4 partidos que seguían pendientes del 14-nov (Chapecoense, Banfield, Querétaro, Jamaica).
- Calificado: 4.619 líneas de jugador y 1.714 de equipo del 15-nov en `registro/lineas.csv`; 151 sugerencias del 15-nov en `registro/sugerencias.csv` (bloque `quince()` en `recoleccion/sugerencias.py`: estrategia 01:45, sugerencias 11:45, BB 14:00, en vivo 16:00). Balance HTML: `jornadas/2026-11-15/balance/balance.html` (copia en `entregas/2026-11-15/`).
- Libro: hojas «Líneas 15-nov» y «Sugeridas 15-nov», boletos 88–94 en «Boletos 9-12», 4 lecciones nuevas.
- Hallazgos: en vivo, mi p media 78 % frente a 25 % real (7 de 24; Betano decía 50 %); tu filtro como sencillas 33 de 48 (+10 % plano) pero sus combinadas 0 de 7; modelo pre-partido bien calibrado. Un solo día: pistas, no pruebas.
- Corrección: `calificar_jugadores.py` no reconocía la «ı» turca y anulaba como «no jugó» a Bardakcı, Yılmaz y Kadıoğlu.
- Pendiente: Panamá–Curazao (18:00); goleador/tarjeta por jugador de 7 partidos sin leer; tarjetas de Jamaica–México no vienen en el feed.


## 15-nov-2026 ~18:20 · Histórico reorganizado: selecciones, picks y partidos de todos los días (4–15 nov)
- Problema: Selecciones y Partidos solo traían el 4–8-nov (libro) y Picks solo el 9 y 11. Ahora cada pestaña cubre 4–15-nov y el Resumen trae «Día por día» (boletos, selecciones, partidos con estadísticas, líneas analizadas, sugerencias, documentos) para ver de un vistazo qué hay de cada día.
- Datos nuevos: `registro/crudo_partidos/2026-11-09…15.txt` (77 partidos leídos de los feeds de Flashscore, estadísticas por tiempo y árbitro), `recoleccion/historico_extra.py` → `registro/historico_9-15nov.json` (168 selecciones de los boletos 52–94 y 79 partidos) y `registro/patas_calificadas_9-12nov.json`.
- Rectificaciones en `patas_calificadas.json`: 13-nov entradas 66, 72, 73, 74 (Más 7,5 córners marcado ✓ con el 9 de otro partido; real 5 en Saint Martin–El Salvador → ✗), 75; 14-nov entrada 78.
- Banca: del 4 al 8-nov el saldo real viene del libro; del 9 al 15 se derivó de los boletos (apostado/cobrado), porque la sesión de Betano está cerrada y no se entró con credenciales.
- Límites declarados: (1) los picks del 4–8-nov eran del modelo viejo y sus líneas por partido no quedaron en el repo (solo el agregado: 72 de 151); (2) 10-nov sin entrega del modelo; (3) Sheffield Wednesday–Accrington y Barnsley–Oldham con estadísticas parciales; (4) Guerreros del Pacífico–FC Santiago sin lista de Flashscore (solo marcador 1-1); (5) Atajadas de Flashscore pueden contradecir el marcador (D. Costa 14-nov) → «sin verificar»; (6) en un Bet Builder solo las selecciones con precio propio (84) sirven para precio; (7) pendientes: Panamá–Curazao, goleador/tarjeta por jugador de 7 partidos del 15-nov, tarjetas de Jamaica–México, y las líneas de jugador de partidos no apostados sin estadística por jugador.

## 15-nov-2026 ~18:50 · análisis de tu estrategia (4 jornadas, 45 partidos)
- Filtro (cuota 1,40–2,20, ≥ 7 de 10 en ambos, colchón > 0), líneas de equipo: 209 líneas / 43 partidos, acierto 67,0 % (la cuota decía 61,8 %), ROI plano +9,3 % (IC95 por partido −6,6 % a +22,7 %). Por día: +14,7, −14,5, +16,2, +10,3 %. «No cumple»: 52,8 %, −7,2 %.
- Por mercado: tarjetas +31 % (positivo 4 de 4 días), remates +23 %, goles +10 %, al arco +11 %; **córners 44 % contra 63 % de la cuota (−29 %, n=36)**.
- Boletos reales 4–15-nov: 1–2 patas −2 %; 3–4 patas −46 % (43 boletos, 8 ganados); 5+ patas +59 % solo por el boleto 7 del 4-nov (sin él −$85.010). Boletos de $30.000 o más: 10, 0 ganados, −$393.095.
- Hoy: patas 22 de 31 (71 %), 0 de 5 boletos; el filtro acertó igual que el 12 y el 14 (~69–71 %), no es récord. Informe: `entregas/2026-11-15/1850_analisis-estrategia-usuario.md`.
- Límites: solo 15-nov es prueba hacia adelante; Panamá–Curazao sin cerrar; criterio sin verificar fuera de estos datos.

## 15-nov-2026 ~19:45 · mapa del supermodelo y los tipsters frente a la estrategia
- El supermodelo SM-1.2 y los sistemas de tipsters siguen en el repo y corren en cada jornada. Medido en 5.875 líneas de equipo: Brier mercado 0,1922, modelo 0,1932, simulación 0,1936 (el modelo no mejora al precio); modelo ≥ 3 pts sobre el precio → 41,6 % de acierto (−25,6 %); dentro del filtro 17 líneas, 35 %. Solo pistas. Informe: `entregas/2026-11-15/1945_donde-esta-el-modelo-y-los-tipsters.md`.
- Límites: `criterios_por_mercado_12nov.md` e `idea_chats_por_mercado.md` están en el proyecto «Apuestas», no en el repo; no existe `sombra.csv`.

## 15-nov-2026 ~20:10 · cierre de Panamá–Curazao (2-0)
- Leído de Flashscore: marcador, estadísticas por tiempo, árbitro, goleadores y quién jugó. Agregado a `registro/crudo_partidos/2026-11-15.txt` y `recoleccion/historico_extra.py` (80 partidos en el Histórico). Calificadas 90 líneas de equipo y 36 de goleador (`jornadas/2026-11-15/resultados/resultados_panama_2005.json`, `jugadores_resultado/..._solo_goles.txt`, solo goles y quién jugó); sugerencias pendientes 16 → 8. Sin boleto tuyo en este partido.
- Estrategia: 211 líneas, 66,8 %, ROI +9,0 % en 44 partidos; sin cambios en las conclusiones.

## 15-nov-2026 ~21:55 · recolección de la jornada del 16-nov (etapa 1, sin análisis)
- Hecho: Betano (11 partidos), Flashscore 10+10 y directos, alineaciones probables (3 de 11), tablas y situación (11), árbitros designados (9 de 11) e historial por jugador de los 5 partidos con mercado de estadística (`jornadas/2026-11-16/`; estado en `ESTADO.md`).
- Cobertura del historial: 50 de 78 partidos pasados con tabla; Grecia, Estonia y Bulgaria con 4/10. 28 partidos sin tabla en Flashscore tras 3 intentos.
- Límites: sin alineación en Estonia–Bulgaria y Macedonia–Eslovenia; árbitros con muestra mínima; Canadá–Guatemala con árbitro de país «Esp» sin verificar. Etapa 2 no corrida.

## 16-nov-2026 ~01:05 · análisis (etapa 2) de la jornada del 16-nov
- `correr_jornada.py` completo con muestra de 10: 166 líneas de equipo con «cumple», 33 protecciones (cuota < 1,50), 7 sencillas 1,50–1,99, 3 combinadas de 2 patas (p recortada 46–49 %), 1 lotería; 44 sugerencias registradas como «pendiente». Situación: 9 aptos, 2 reserva (RCA–Benín, Somalia–Ghana).
- Notas de situación ajustadas (importancia «media»→«normal», alta donde la tabla muestra una definición; «necesita ganar» solo donde la tabla lo respalda). `analisis_jornada.py` ahora toma tabla y árbitro de `contexto/` cuando la ficha no los trae.
- Límites: cuotas del 15-nov 20:13–20:14 sin releer; alineaciones en 3 de 11; árbitros sin tasa fiable; historial de jugadores parcial (Grecia 4/10 → sin recomendación de jugador).

## 16-nov-2026 ~02:04 · backtest de la regla «X de N» en ligas de clubes
- `pruebas/backtest/` (preparar_datos.py, motor.js, hallazgos.js, plantilla.html, construir.py): 50.408 partidos (5 grandes + Brasil, 2000/01–2026/27), misma lectura que la ficha (regularidad, esperado, colchón), sin mirar el futuro. Solo % de acierto.
- Medido con 7 de 10 en ambos: córners Más 8.5 70,6 % (base 65,8 %), Más 9.5 63,3 % (54,4 %), goles Más 2.5 59,3 % (50,0 %), remates Más 22.5 76,8 % (63,8 %), tarjetas Más 3.5 75,9 % (61,2 %). A igual colchón, cumplir o no la regularidad cambia 0–4 puntos. Goles 2.5: acierto con filtro 59,8 % = probabilidad de la cuota 59,7 %.
- Límites: sin líneas ni cuotas de Betano; cuotas solo 1X2 y goles 2.5; Brasil solo goles; sin jugadores ni mitades. La primera versión (01:50, `pruebas/calibracion/backtest_*.py`) se retiró: contaba distinto a la ficha.

## 16-nov-2026 ~02:48 · backtest dentro del análisis y del dashboard
- Tarjetas entran a sugerencias y resumen de la ficha (la exclusión era una regla del código, sin respaldo: con «cumple» Más 24/27, Menos 33/45 = lo que decía el modelo). Hoy entran 3 líneas de tarjetas (1 protección, 2 sencillas) y cambia la lotería.
- `registro/tasas_historicas.json` + `recoleccion/tasas_historicas.py`: tasa de clubes por línea, conteo y colchón; en `analisis_jornada.py` es semáforo (`p_hist`, `hist_sem`), no recorta p. Validada con 817 líneas jugadas (`registro/validacion_tasas.json`): Brier modelo 0,1434, histórico 0,1490, mezcla 75/25 0,1423.
- Dashboard: página «Backtest histórico» (explorador con pestañas Hoy y Mi línea). Datos compactos en `pruebas/backtest/datos.json` (van en el repo para que el workflow construya).
- Límites: clubes y cuotas europeas, sin Betano; solo % de acierto; 9 líneas de hoy sin tasa (asiáticas o mercados no medidos).

## 16-nov-2026 ~17:30 · balance del lunes 16-nov
- Tus boletos (capturas de Betano): 11 de hoy, $97.036 apostados (+$15.000 gratis), $6.536 devueltos (cash out $725 y $5.811), neto −$90.500 (≈24,5 u); con Panamá–Curazao (15-nov, $9.000) −$99.500. 25 de 39 patas se dieron; 6 boletos cayeron por una sola pata (fueras de juego, córners ×3, goles Más 1.5 ×2).
- Mis 6 combinadas: 1 ganada (triple de protecciones 1,80), 5 perdidas (BB Grecia–Serbia: goles de ambos fallaron con 1-0; BB Alemania–P. Bajos: córners 5 y tarjetas P. Bajos 1 punto; «Menos goles» con Alemania 5-0 y Suiza 4-0). Combinada 5 con una pata pendiente (Canadá–Guatemala 20:00) ya perdida por las otras dos. Filas en `registro/sugerencias_extra.csv` (las agrega `sugerencias.py`).
- Líneas de equipo (1.194 calificadas): con «cumple» 125/161 (78 %), sin cumplir 477/1.033 (46 %); estrategia de sencillas 20/31 (65 %), ROI +9,6 %. Un solo día.
- Límites: Canadá–Guatemala y jugadores sin calificar; boletos leídos de capturas, patas sin marca inferidas del BB.
- Archivos: `jornadas/2026-11-16/balance/`, `jornadas/2026-11-16/resultados/resultados_1730.json`, libro (hojas «Boletos 16-nov» y «Líneas 16-nov»).


## 17-nov-2026 (recolección, sin análisis)
Prueba de la pila de recolección «todo el día»: 13 partidos (8 Nations League, México–Jamaica, Copa Colombia ×2, Copa Africana ×2). Betano completo, Flashscore (forma, tabla, previa, bajas, probables), Opta (jugadores NL), historial Flashscore (76/78 partidos de clasificatorio), árbitros ValueStats. Opta y Flashscore coinciden en 318/320 cifras de equipo. Detalle y límites en `jornadas/2026-11-17/ESTADO.md`. Sin sugerencias ni líneas registradas.

### 17-nov-2026 15:00 · Dashboard: filtro propio en «Mi estrategia», orden y estado vacío
- «Mi estrategia» ahora tiene su propio filtro (`ST.est`); lo que se mueva ahí no cambia las otras pestañas (que siguen con `ST.strat`). Botones: «Usar este filtro en todas las pestañas» / «Volver al de las demás pestañas». Presets y «Guardar filtro» actúan sobre el filtro de la pestaña.
- Lista de Estrategia con «Ordenar por» (sentido, probabilidad, cuota, colchón, colchón relativo, regularidad, valor de la línea, mercado, hora) y vista de tabla con columnas ordenables.
- «Todas las líneas»: el estado vacío nombra los filtros activos (p. ej. Resultado «Se dio» en un día sin resultados) con botón «Quitar estos filtros».
- Pendiente anotado: textos fijos «-nov» en pag_historico.js quedarán viejos al cambiar de mes.

## 17-nov-2026 ~17:20 · balance del martes 17-nov
- Tus boletos (Betano → Resueltas, navegador): 8 registrados (n.º 107–114), $96.752 apostados, $56.191 cobrados, neto −$40.561. Los 4 de hoy cayeron ($61.500): Simple BB Dinamarca–Noruega (córners 8 vs Más 9.5), combinada de 4 (Polonia 2 córners y Bosnia–Rumanía 8), combinada de 6 (4 de 10 patas) y combinada de 5 (los 5 grupos fallaron: Ratiu, Gales–Portugal 7 córners, Price/Tóth, Hjulmand, Israel–Austria 13 córners). Ganados: Irlanda U21, Japón–Paraguay, Singapur–Brasil (estaban liquidados y sin registrar).
- Líneas de equipo (1.294 calificadas, 10 partidos): con «cumple» 126/165 (76 %), sin cumplir 530/1.129 (47 %). Jugadores: 4.247 líneas calificadas con Flashscore (343 cumplieron, 1.309 anuladas por no jugar); 318 líneas de México–Jamaica y los dos partidos colombianos siguen pendientes.
- Sugerencias del informe: 28 de 41 sencillas cumplidas, 3 pendientes. Mis picks en vivo (16 líneas añadidas a `registro/sugerencias.csv`): «Menos tarjetas» 3/7; córners/goles 5/6.
- Límites: Flashscore no trae faltas recibidas ni las entradas totales de Betano; los porteros de Rumanía, Austria, Suecia e Irlanda del Norte no vinieron en Flashscore; 2 boletos viejos sin fecha de partido verificada; la cuota 2,02 de «Polonia córners Más 2.5» se transcribió tal cual.
- Archivos: `jornadas/2026-11-17/balance/` (boletos_betano.json, patas_calificadas.json, pendientes.json, balance.html), `jornadas/2026-11-17/resultados/` (resultados_1650.json, jugadores_resultado.txt), libro (hojas «Boletos 17-nov», «Líneas 17-nov», «Sugeridas 17-nov» y 3 lecciones).

## 18-nov-2026 ~22:35 · balance adelantado del miércoles (sin boletos)
- Resultados por investigación web (sin navegador del PC): marcadores de los 11 partidos y estadísticas de equipo parciales en `jornadas/2026-11-18/resultados/resultados_2232.json`.
- Líneas de equipo: 1.446 con resultado; con «cumple» 205/243 (84 %), sin cumplir 506/1.203 (42 %); a igual p del modelo la diferencia es pequeña. Modelo calibrado (27/26, 55/51, 65/64, 75/75, 89/91).
- Sugerencias del informe: 54 se dieron, 17 no, 40 pendientes. Sencillas 1,50–1,99: 7 de 11 con dato. Combinadas mismo partido 2 de 3.
- Límites: sin tus boletos; sin estadística por jugador (solo Kaio Jorge); datos de una sola fuente en Flamengo–Athletico, Corinthians–Botafogo, Häcken–City.
- Archivos: `jornadas/2026-11-18/balance/` (balance.html, pendientes.json), `entregas/2026-11-18/2234_balance-adelantado.md`.


## 2026-11-19 · recolección (sin análisis)
- Recolectados 10 partidos: Champions F ×5, Brasil ×3, MLS Playoffs ×2. Cuotas de Betano ≈08:10 Bogotá. Estado completo: `jornadas/2026-11-19/ESTADO.md`.
- Nuevo: árbitro obligatorio en todos los partidos (ValueStats → `ficha.arbitro`); historial de goleadoras desde incidentes de Flashscore (`goleadores/`).
- Jugadores: Brasil 8–10 de 10 partidos por equipo; MLS 4–9 de 10 (Cincinnati y Seattle cortos); femeninos casi sin tabla en Flashscore (solo goles/asistencias).
- Sin sugerencias enviadas; `registro/sugerencias.csv` no se tocó.


## 2026-11-19 (mañana) · balance completo de la noche del 17 y del 18-nov
- Boletos 115–124 leídos de Betano → Mis apuestas (marca ✓/✗ por selección): los 10 perdidos, apostado 88.939 COP, cobrado 0; 27 de 50 patas se dieron (54 %).
- Resultados reales de Flashscore (feeds df_st/df_su + tablas de jugadores): líneas de equipo de los 17 partidos del 17 y 18-nov calificadas (17-nov 1.462 con resultado, 18-nov 2.448; 2 de Chelsea–PSG 1T sin dato); líneas de jugador 17-nov 3.003 y 18-nov 3.312 (Nations League, México–Jamaica, Brasil ×5 y Champions F ×4).
- Medido: con «cumple ≥ 7 de 10» 79 % (194) el 17-nov y 83 % (403) el 18-nov, sin cumplir 44 % y 40 %. Sugerencias: 17-nov 32 de 48, 18-nov 84 de 115. Jugadores: el modelo daba 22–26 % y se dio 13–14 %.
- Sin tabla de jugadores en Flashscore: Atl. Nacional–Once Caldas, América de Cali–Inter, Utebo–Sabadell, Alcoyano–Mallorca. «anota» de los dos colombianos calificada con incidentes (5 ✓, 35 ✗ jugaron, 57 sin resultado porque no se sabe si jugaron).
- Nuevo: `recoleccion/resultados_flashscore.py`, `recoleccion/jugadores_resultado_pj.py`, `recoleccion/calificar_anota_incidentes.py`, `recoleccion/libro_dia.py` (hojas del libro).
- Libro: hojas «Boletos 17n-18», «Líneas 17-nov» y «Líneas 18-nov» (actualizadas), «Sugeridas 17-nov» y «Sugeridas 18-nov» (reconstruidas desde sugerencias.csv; los id de sugerencias.csv cambian al regenerar), 5 lecciones nuevas.
- Archivos: `jornadas/2026-11-17/balance/` y `jornadas/2026-11-18/balance/` (balance.html, pendientes.json, patas_calificadas.json), `jornadas/2026-11-18/resultados/`.


## 2026-11-19 (10:20) · análisis completo 4–18 nov
- 124 boletos: −416.875 COP en dinero real (117 boletos, ROI −23,5 %); 4–8 +74.625, 9–13 −100.000, 14–18 −391.500. Acierto por pata estable (~60 %); el hundimiento viene de más patas por boleto (4,3 en 14–18), margen de Betano y mala suerte (≈1 % si fueran independientes).
- Filtro «cumple ≥ 7 de 10»: 70–84 % cada día (promedio 81 %), sin tendencia; igual a lo que ya paga el precio (82 %): ROI plano −0,6 %. En 1,40–2,20: 65 % contra 62 % (+5,9 %, ±11 %). «Más»: −15,2 % plano (5.832 líneas); «Menos»: −0,7 % (5.355).
- Segundo paso (cumple + colchón + modelo): no mejora el log-loss del precio fuera de muestra. Herramienta nueva `recoleccion/segundo_paso.py` (validar / ordenar) y `registro/validacion_segundo_paso.json`.
- Jugadores: acierto 12 % contra 24 % del precio (a verificar contra liquidaciones de Betano). Corregido error de calificación de tarjetas de jugador (17 y 18-nov).
- Informe: `entregas/2026-11-19/1020_analisis_4-18nov.md`.


## 2026-11-19 (23:05) · balance del día 19-nov (sin Seattle–RSL, pendiente)
- Boletos 125–131 leídos de Betano → Mis apuestas: 7 liquidados, apostado 118.500 COP, cobrado 201.533 → **+83.033 COP** (1 ganado: doble de 35.000 → 186.533; 1 cash out de 15.000; 5 perdidos). Abierto: Seattle–RSL BB 35.000 @4,00 (pendiente, mañana).
- Calificación con Flashscore (feeds df_st/df_su + Player stats en inglés): 1.831 líneas de equipo (cumple ≥7/10 81,5 % vs no 42,6 %), 2.441 de jugador (1.643 nulas); p del modelo de jugador muy inflada (50–65 % → 30 % real). Sugerencias: 54 de 74 (73 %), ROI plano −3,3 %.
- Patas de tus boletos: cumple 12/15, no cumple 3/7. Fallos típicos: una pata en la mediana (saques de banda 34 vs 36.5, córners 7 vs 8.5), córners Más de femeninas, Ambos anotan Sí, Orlando Menos remates (27 reales vs 12,4 esperados).
- Combinadas/misiones enviadas (no jugadas): BB Boost Vasco A–D ✓ (5,10–5,50), E/F ✗; Vitória A/B ✗; São Paulo ✗; m1 Vitória ✓ 3,25, São Paulo alterna ✓ 3,95, Orlando ✗.
- Libro: hojas «Boletos 19-nov», «Líneas 19-nov», «Sugeridas 19-nov» y 6 lecciones. Pendiente: Seattle–RSL (líneas, sugerencias S7xx, S794, boleto abierto, m1/m2 con Seattle).
- Archivos: `jornadas/2026-11-19/balance/` (balance.html, boletos_betano.json, patas_calificadas.json, pendientes.json, conclusiones.html), `jornadas/2026-11-19/resultados/`.
- (23:25) Nuevo: `recoleccion/calificar_bb.py` califica pata por pata los combos de BB Boost y las misiones (`resultado`, `patas_real`) y el dashboard los muestra en «BB Boost» (SE DIO ✓ / FALLÓ ✗ + valor real). 19-nov: 5 de 17 BB Boost se dieron (Vasco A–D y G); misiones m1 Vitória ✓ y São Paulo alterna ✓, Orlando ✗; Seattle pendiente.
- (23:40) «Lo que te envié» ahora incluye los combos de BB Boost y las misiones (`sugerencias.py → bb_y_misiones()`): 19-nov = 17 BB Boost (5 se dieron) + 7 misiones (2 se dieron, 1 falló, 3 pendientes por Seattle). Regla fija añadida a CLAUDE.md («Lista fija de cada balance») y al agente `calificacion`.

## 19-nov-2026 · Aprender de las combinadas (23:45 Bogotá)
- Nuevo `recoleccion/aprender_combos.py` → `registro/combos_patas.csv` y `registro/aprendizaje_combos.json`: 159 combinadas calificadas (enviadas + boletos tuyos), 40 se dieron (25 %); 72 de 119 perdidas cayeron por una sola pata. 2 patas 43 %, 3 patas 31 %, 4+ patas 4 % (2 de 53). El colchón no predice cuál pata cae (11 de 33 vs ≈ 12,6 por azar); «cumple 7 de 10» sí separa (69 % vs 57 %).
- Reglas: «máx. 2 patas» y «todas las patas cumplen» activas; «evitar pata en la mediana» y «ambos Sí solo con ≥ 7 de 10» en observación (n < 25).
- Integrado en `analisis_jornada.py` (sección «Lo aprendido de las combinadas», columna «Pata de menor colchón») y en el dashboard (Qué funciona y Mi estrategia: «Todo lo enviado y apostado» y «Combinadas: por qué se pierden»). Regla fija añadida a CLAUDE.md y al agente `combinadas`.

## 21-nov-2026 (08:55) · balance del día 20-nov + cierre de Seattle–RSL (19-nov)
- Boletos 132–139 leídos de Betano (Resueltas y Abiertas; ninguna abierta). 20-nov: 7 boletos, $116.000 propios + $15.000 gratis → $220.210 devueltos = **+$104.210** (+$119.585 si el BB Boost de $15.375 del boleto 135 entra en efectivo; por confirmar). Ganaron 3 (BB Bayern–Köln 5,10; combinada de 4 córners/tarjetas 3,02; doble de 2 BB 4,21). Seattle–RSL (1-1) perdió −$35.000 → el 19-nov cierra en +$48.033; los dos días +$152.243.
- Calificado: 6.242 líneas de equipo (38 partidos + Seattle), 3.421 de jugador con las tablas Player stats de 19 partidos (127 líneas sin resultado en 5 partidos sin tabla; solo «anota» con incidentes), sugerencias del informe (sencillas 159/226 = 70,4 %, ROI plano −8,4 %), 8/8 combinadas mismo partido, 13/17 cruzadas, BB Boost 3/15 (las 3 de Bayern–Köln), combinadas enviadas 14:20 (4/4) y 15:52 (8/12). Misiones del 19-nov cerradas con Seattle (m1 Seattle ✗; m2 ✓✓✓).
- Filtro «cumple 7 de 10» en equipo: 80,0 % (772/965) contra 41,4 % sin cumplir; el precio ya descontaba 82,5 %: ROI plano −5,9 %. «Más» con cumple +1,0 %, «Menos» con cumple −10,2 % (lo contrario del acumulado: un día no cuenta). «Menos remates» con cumple 23/53. Modelo en equipo calibrado (±2 pts); en jugador sobreestimado 5–12 pts.
- Herramientas nuevas: `jugadores_resultado_en.py` (tablas EN realineadas → .txt de calificar_jugadores; descuenta goles de prórroga), `calificar_combinadas_enviadas.py` (califica `combinadas_enviadas_HHMM.json` pata por pata), `marcar_apostadas.py` (apostada = Sí desde los boletos), `balance_resumen.py` (cifras de calibración), `calificar_bb.py` ahora califica «Ambos marcan», «X o empate», «Gana» y doble oportunidad, `balance_html.py` acepta `--jornadas AAAA-MM-DD|Prefijo`.
- Libro: hojas «Boletos 20-nov», «Líneas 20-nov», «Sugeridas 20-nov» (y «Líneas 19-nov»/«Sugeridas 19-nov» rehechas con Seattle) + 4 lecciones. Archivos: `jornadas/2026-11-20/balance/`, `jornadas/2026-11-20/resultados/`, `entregas/2026-11-21/0855_balance_20nov.*`.


## 22-nov-2026 (01:45) · balance del 21-nov + histórico 9–21 nov
- Boletos 140–144 leídos de Betano (Abiertas vacío). 21-nov: $102.089 propios → $209.472 = **+$107.383 (+29 u)**; ganó solo el BB de Boca @5,30 con **Bet Builder Boost +50 %** (+$60.452; sin boost +$46.931). Perdieron #140, #141, el gratis #142 y #144 (Once–Nacional BB @5,70 por una pata: tarjetas 1T 3 amarillas de Nacional).
- Calificado: líneas de equipo 13.419 (cumple 82,3 % vs 40,1 %; con cuota < 1,50 ROI −2,5 %; calibración ±0,7 pts), jugadores 7.046 líneas de 35 partidos (4.424 resueltas, 2.622 nulas; 5 partidos sin tabla = 1.047 sin calificar; modelo inflado 7–26 pts), sugerencias 422/594 sencillas, combinadas mismo partido 5/9, cruzadas 3/12, BB Boost 4/22 (Boca 2/4, Once 2/18), combinadas 12:20 2/11.
- Histórico 9–21 nov: −$231.874 (−62,7 u, ROI −19,4 %); 13–18 −$429.000, 19–21 +$259.626. Sugeridas 31 % → 62 %; tus boletos 4,4 → 4,8 patas; BB Boost 12/54 pero 4 de 12 partidos; segundo paso: el precio solo sigue ganando en log-loss (0,5433 vs 0,5449/0,5451); «Menos» y «Más» cambiaron de signo entre 13–18 y 19–21; tarjetas el peor ROI (−13,1 %).
- Libro: hojas «Boletos 21-nov», «Líneas 21-nov», «Sugeridas 21-nov», «Sugeridas 21-nov noche» + 5 lecciones. CLAUDE.md: boost leído del cupón (+50 % en Boca) y «Menos» sin preferencia fija. Archivos: `jornadas/2026-11-21/balance/`, `entregas/2026-11-22/0145_balance_21nov.*`.

## 23-nov-2026 · balance del 22-nov
- Boletos 145–150 leídos de Betano (numeración por orden): propios $129.687 → $207.188 = **+$77.501 (+21 u)**; ganó solo el BB de Liverpool–Man United @5,30 con Boost +25 % (+$34.938). Perdieron #145, #147 (gratis), #148 Getafe (una pata), #149 y #150. Patas 25 de 34 (74 %). Abierto: boleto del 23-nov ($7.500 @7,38).
- Calificado: líneas de equipo 8.739 (cumple 80,6 % vs 40,3 %), jugadores de 15 de 23 partidos (modelo inflado 17–19 pts), sugerencias 224/333 sencillas, BB Boost 3/10 (Liverpool ×2 se agregó al JSON; no se había registrado), combinadas mismo partido 6/8.
- Acumulado 9–22 nov: −$154.373 (ROI ≈ −11,7 %). Sencillas sugeridas 67–74 % todos los días desde el 13-nov; combinadas ≤ 2 patas con «cumple» 24 % → 55–75 %; BB un partido 2/4 vs combinadas multipartido 0/7 en 21–22 nov.
- Archivos: `jornadas/2026-11-22/balance/`, `entregas/2026-11-23/*_balance_22nov.*`. Arreglo: `sugerencias.py` acepta `precio_estimado` numérico.

## 24-nov-2026 (07:50) · balance del 23-nov + análisis del historial de boletos 4–23 nov
- Boletos 151–160 leídos de Betano (Resueltas 16, Abiertas ninguna; numeración por orden): propios $219.442 → $220.642 = **+$1.200**. Ganaron #152 (Inter–Vitória), #156 (doble de 2 BB) y #160 (Taremi + ambos marcan + córners Menos 9.5); #154 y #158 fueron cash out al valor del stake (se habrían perdido); #153 y #159 cayeron por una pata.
- Calificado: líneas de equipo 2.588 (cumple 83,0 % vs 40,3 %; el precio descontaba ≈ 85 %), goleadores con incidentes, sugerencias sencillas 79/108, BB Boost 3/46 (un partido de cinco), combinadas del chat C2 y C3 ✓, C1 y T1 ✗. Líneas de jugador sin tabla (no leída): pendientes.
- Nuevo `recoleccion/analisis_historial_boletos.py` → `registro/analisis_historial_boletos.json`: 160 boletos (4–23 nov), neto −$78.548 (ROI −3,1 %); 45 % de las pérdidas por UNA pata (43 % de ellas por una sola unidad); ≤ 3 patas 25 % ganados vs 4+ 13 %; mercados: córners 31 % de las patas y 51 % de acierto, tiros al arco/faltas/saques de meta/tarjetas Menos los de mayor acierto, remates en 40 boletos con 2 ganados.
- Libro: hoja «Boletos 23-nov», «Líneas 23-nov», «Sugeridas 23-nov» + 4 lecciones. Archivos: `jornadas/2026-11-23/balance/`, `jornadas/2026-11-23/resultados/`, `entregas/2026-11-24/`. CLAUDE.md: regla «Foco por mercados según tu historial».

## 24-nov-2026 (08:45) · líneas de jugador pendientes de 12-nov (noche) a 23-nov
- Tablas Player stats de Flashscore leídas de 63 de 65 partidos con líneas de jugador sin resultado (verificadas contra los totales del partido: 58 de 62 cuadran); calificadas 9 jornadas con `recoleccion/calificar_jugadores_pendientes.py` (nuevo). Pendientes: 57 de goleador del 17-nov (sin tabla), 174 de remates de CFR Cluj–Otelul (la tabla no trae remates).
- Modelo de jugador (12–23 nov, 43.562 líneas jugadas): con todas las líneas acierta 55–70 % de lo que promete (p ≥ 50 % → 45,5 % real contra 64,7 %), pero las 371 que pasan «cumple» + alineación acertaron cerca de la p del modelo (remates 74 % contra 68 %; entradas 76 % contra 76 %) y por debajo de la probabilidad de la cuota; titular acierta más que sin alineación. Detalle: `entregas/2026-11-24/0845_calificacion_jugadores_12-23nov.md`.
- `calificar_jugadores.py`: casa variantes de apellido (Abdullazade/Abdullazada) y limpia la nota «no jugó» al recalificar.

## 24-nov-2026 (22:00) · balance del 24-nov
- Boletos: solo los 2 enviados por captura (#161 Arsenal–Dortmund BB @5,00 $37.500; #162 Millonarios–Bucaramanga BB @5,00 $33.546): **−$71.046**, ambos perdidos por 2 patas (Arsenal 30 remates y 8 córners; Millonarios 2 pts de tarjetas y 10 córners). Betano «Mis apuestas» sin sesión en el navegador: resultados calculados con Flashscore, no con la liquidación.
- Calificado: líneas de equipo 4.304 (cumple 78,5 % vs 43,9 %; el precio daba 79,5 %; Menos 63 % / Más 37 %), sugerencias sencillas 110/166, combinadas mismo partido 5/7, combinadas del chat: A, B, C ✗ (misma pata de Galatasaray) y D1, D2 ✓, D3 ✗; BB Boost 0/4 combos. Pendiente: América–Cali (2-1 en juego), jugadores de estadística (sin tabla), anota solo con incidentes.
- `calificar_combinadas_enviadas.py` ahora entiende saques de meta y de banda. Archivos: `jornadas/2026-11-24/balance/`, `jornadas/2026-11-24/resultados/`, `entregas/2026-11-24/2200_balance_24nov.*`.

## 24-nov-2026 (23:55) · recolección 25-nov, combis de la mañana y pendientes del 24-nov
- Recolección 25-nov (35 partidos: Champions, Youth, J1, ACL): ver `jornadas/2026-11-25/ESTADO.md`. Historial por jugador de la Champions 72 de 91 partidos leídos (Sabah y Shakhtar 3 de 10: ligas sin Player stats). Árbitros: Champions 9/9; J1 y 7 de ACL sin anunciar.
- Combis de la mañana (C1–C3, 3 patas, cuota 2,97–3,26, p modelo 27–33 %): `jornadas/2026-11-25/combinadas_enviadas_2340.json`. Con «cumple» y cuota ≥ 1,60 solo había 2 líneas (mismo partido): no se pudo hacer de 2 patas a cuota 3.
- 24-nov completado: América 2-1 Cali calificado (equipo 48/46; cumple 8 de 10) y 8.955 líneas de jugador con las tablas Player stats de los 16 partidos (`resultados/jugadores_resultado.txt`, nuevo `recoleccion/jugadores_resultado_top.py` para las tablas leídas con `pjTop`). Jugador con «cumple»: 42 de 63 (67 %) contra 74 % del precio. Balance, libro (Líneas/Sugeridas 24-nov), sugerencias, aprendizaje de combos e historial de boletos rehechos.
- Informe 25-nov con «Enfoque de mercados» (`enfoque.md`) regenerado y revisado sin errores de consola.

## 25-nov-2026 (00:45) · segunda tanda de la recolección del 25-nov (modelo Opus 5.5)
- 9 partidos de la noche (Championship ×3, Brasileirão, Colombia ×2, Boca, Liga MX ×2): Betano, Flashscore (10 + directos), árbitros 7/9, jugadores 10 de 10 en los 10 equipos que lo necesitan (86 partidos leídos, 0 fallos), onces probables, bajas, tabla/fase. Detalle: `jornadas/2026-11-25/ESTADO.md`.
- Nuevo `recoleccion/mercados_por_liga.py` → `registro/mercados_betano_por_liga.{json,md}` (qué mercados da Betano por liga, 44 ligas).
- Errores encontrados y corregidos: filtro por inicial de `arbitros_valuestats.js` (estaba comentado: 2 árbitros del 22-nov mal emparejados, marcados); `ctx_top_a_repo.py --hora` se perdía; enfoque del 25-nov decía que J1/ACL tenían tarjetas en Betano (no las tienen); 3 partidos de Corinthians en la caché con remates incompletos (releídos; control jugador = equipo ahora 100 de 100).

## 25-nov-2026 (08:50) · balance parcial de la mañana (11 partidos)
- Terminados y calificados: Melbourne–Viettel, Gamba–Port, Kashima–Jeonbuk, los 6 de J1 de las 5:00, Urawa–Cerezo y Sabah U19–Barcelona U19. Resultados de Flashscore (`jornadas/2026-11-25/resultados/`, hashes 3695957846 y 373193815); suma de remates/tiros al arco por jugador = total del equipo en los 9 partidos con tabla.
- Líneas de equipo 863 resueltas (50,1 %); con «cumple» 84,5 % (n 97) contra 42,9 % sin él; goles con «cumple» 89 %. Goleador 9,6 % (24 de 249) frente a 17,2 % del modelo. Sencillas sugeridas 21 de 28 (75 %, ROI plano −0,7 %). Combis C1–C3 (3 patas): 0 de 3.
- Sin boletos del usuario (Betano «Mis apuestas» sin sesión). Pendientes: Persib–Seoul y juveniles en juego; los otros 33 partidos del día. Archivos: `jornadas/2026-11-25/balance/`, `entregas/2026-11-25/0850_balance_25nov_manana.*`.

## 25-nov-2026 (11:15) · recolección + informe del 26-nov (Europa League y Conference League, 36 partidos)
- Betano 36/36 (todos con mercados de jugador); equipos 36/36; previas/alineaciones/tabla 36/36; árbitros 36 nombrados, 32 con historial (sin ValueStats: Jollenbeck, Fesnic, Menelaos, Sanchez). Europa/Conference quedaron en `registro/mercados_betano_por_liga.*`.
- Historial por jugador **incompleto**: 136 partidos pasados leídos de 492 (más caché: 315 partidos-equipo con tabla); completo solo en 5 partidos. Control de sumas 309/315 exacto (se quitaron 110 filas de 5 partidos que no cuadraban). El método de iframes dio falsos «sin tabla» en lecturas largas; el método de pestaña de nivel superior sí funcionó pero es ~7 s por partido. Pendiente: ~350 partidos (`flashscore/jugadores_cola.json`).
- Análisis (etapa 2): 1526 líneas de equipo con «cumple», 104 sencillas 1,50–1,99, 8 combinadas de 2 patas, 1 lotería; 362 sugerencias registradas como pendientes. Cuotas sin releer.
- Archivos: `jornadas/2026-11-26/` (ESTADO.md, enfoque.md, informe.html), `entregas/2026-11-25/1115_informe_26nov_europa_conference.*`.

## 25-nov-2026 (12:40) · combi 12:45, BB Boost PSG–Roma y Primera A, mantenimiento
- Relectura de Betano 11:25 (5 partidos; previas en `betano_previo/` y `raw/previo_1130/`) y catálogo BB `bb/bb_catalogo_1140.json`; precios reales con mc-leg.
- Enviados: combi 2 BB ≈ 3,71 (`combinadas_enviadas_1155.json`); BB Boost PSG–Roma 5,70 y Nacional–Medellín 5,70 (`bb/bb_boost_resumen.json`; Santa Fe–Once Caldas descartado).
- Mantenimiento: real − precio ≈ −2 puntos sin efecto del volumen; LaLiga −17; tiros al arco Menos 1,5–3 +11,6 (n 66); tus boletos de 2 patas 40 % ganados. Reglas nuevas en CLAUDE.md («Mantenimiento 25-nov»).

## 25-nov-2026 (13:10) · autocrítica BB Boost 19–24 nov
- 25 partidos, principal ganado 5 (20 %; esperado ≈ 18 %); +32 % con boost, +10 % sin él; patas 45 de 80 (56 %, ≈ precio). Causas de pérdida: guion invertido (6), sin respaldo (4), contexto no respetado (2), varianza por una unidad (5). Reglas nuevas en CLAUDE.md → BB Boost punto 7.

## 25-nov-2026 (12:15) · medición del contexto y regla «contexto manda»
- 35.611 líneas calificadas: situación a favor en totales −6,7 pts frente al precio (67 partidos, IC −13,3 a −0,4); en líneas de equipo +0,9 (IC −5,4 a +7,2); «necesita ganar» no aumenta lo producido sobre el esperado (−0,04 en 52 partidos). Datos a favor +1,6 (dentro del ruido). No se confirma ni se descarta: pocas banderas (20–23 nov sin banderas). Propuesta pendiente: guion comprobable en cada nota. Regla del usuario guardada. Detalle: `entregas/2026-11-25/1215_medicion_contexto.md`.

## 25-nov-2026 (12:35) · auditoría de puntos flojos y guion comprobable
- Regla del usuario corregida (la prioridad no es ganarle a la casa; sin ejemplos). Guion aprobado: `recoleccion/calificar_guion.py` (probado con un caso sintético). Auditoría: banderas de contexto casi ausentes del 20 al 26-nov (4 de 181 partidos salvo 24-nov), cuotas con una sola lectura en 10 de 17 jornadas, modelo = precio (Brier 0,1836 ambos), líneas de jugador ROI plano −61,6 %, boletos de cuota 5–8 −17,8 % con 45 % de lo jugado. Detalle: `entregas/2026-11-25/1235_auditoria_puntos_flojos.md`.

## 25-nov-2026 (12:45) · estrategias por mercado
- Carpeta `estrategias/` con una ficha por mercado; los agentes la leen antes de analizar y escriben la «Lectura de <mercado>» por partido. Córners: 11 puntos. Faltan: posesión y centros (recolección), estrategia de saques de banda, y los videos del usuario.

## 25-nov-2026 (13:30) · videos de estrategias de @ingenieroanalista10
- 4 videos transcritos (Whisper small): Más 2,5 con 2 filtros, córners con 4 filtros, previas Palmeiras–Cruzeiro (2–1, ambos Sí ✓, Más 2,5 ✓) y Atlético-MG–Boca (corregido: Boca 2–0 en 90 min según la API de ESPN; la primera versión decía 0–0 y penales por error de página). Estrategias pasadas a `estrategias/corners.md` y `goles_resultado.md`. Filtro de goles: 59,7 % con local ≤ 1,50 (n 7.986) y 62,5 % con el filtro completo (n 24); no reproduce el 75 %. Córners: centros ↔ córners r = 0,66 (descriptivo). Pendiente: recolectar centros/toques en el área/posesión de los últimos 10. Detalle: `entregas/2026-11-25/1330_videos_estrategias.md`.

## 25-nov-2026 (13:50) · datos por mercado
- Extractor de Flashscore ampliado con 25 estadísticas (posesión, centros, toques en el área, remates dentro/fuera del área, bloqueos, xG/xGOT/xA, ocasiones claras, entradas, duelos, despejes, intercepciones, tiros libres, pases, errores, atajadas, goles evitados…); `ficha.py` suma la sección «Estilo de juego». Catálogo por mercado en `estrategias/datos_por_mercado.md` (pendiente de aprobación del usuario). Hallazgos (171 partidos): entradas ≈ 0 con faltas y tarjetas; tiros libres = faltas del rival (r 0,99); centros ↔ córners 0,66; fueras de juego no se explican con estadísticas de equipo.

## 25-nov-2026 (14:00) · fuentes de datos
- Probadas en el navegador integrado: funcionan Flashscore, ESPN (API pública, 28 estadísticas, once, ciudad), Open-Meteo (clima) y ValueStats; no sirven Transfermarkt (CAPTCHA), Understat (caído), StatsHub (bloqueado), FootyStats árbitros (desactualizado). **Corrección:** la final Atlético-MG–Boca fue 2–0 de Boca en 90 min (ESPN), no 0–0 con penales. Detalle: `estrategias/fuentes_de_datos.md`.

## 25-nov-2026 (14:30) · stack de fuentes
- Opta (Betting Showcase) probado: mismas cifras de equipo que ESPN en la final (remates 9–16, centros 20–16, entradas 13–17…); por jugador trae centros, entradas, faltas cometidas y recibidas, minutos; árbitro y estadio. Los widgets solo cargan con la pestaña «visible» (truco documentado). ESPN trae por jugador faltas recibidas, titularidad y posición. Clima descartado por el usuario. Reparto en `estrategias/stack_de_fuentes.md` y regla en CLAUDE.md.

## 25-nov-2026 (14:25) · regla de páginas y Sofascore
- Regla fija en CLAUDE.md: Betano = cuotas; Flashscore + ESPN + Opta (+ Sofascore) = equipos y jugadores; ValueStats = árbitros. Sofascore funciona desde `www.sofascore.com` con `/api/v1/...` del mismo sitio (≈0,1 s; `api.sofascore.com` sigue dando 403): estadísticas de equipo (≈55), ≈70 por jugador, últimos 30 partidos, ficha del árbitro; cifras idénticas a ESPN y Opta en la final. Detalle: `estrategias/stack_de_fuentes.md`.

- 25-nov 14:58 · BB Boost final PSG–Roma: Goles Más 3.5 + Córners Roma Más 2.5 + Saques de meta Menos 17.5 = 5,40 real (alternativa con Menos 16.5 = 6,60). Once oficial y últimos 10 leídos en Sofascore (fuente principal desde las 14:10); 3 de 3 patas con «cumple». Además: Sofascore integrado en armar_entrada (Flashscore de respaldo) y jornada 26-nov leída completa con Sofascore (36 partidos).

## 2026-11-25 · Mantenimiento: cuotas de jugador inventadas (tablas de Betano)
- **Qué pasó:** desde ~22-nov las líneas de jugador (remates, tiros al arco, entradas, faltas, atajadas, asistencias) salían con cuotas de otros jugadores; Betano las entrega en una tabla por mercado y el extractor las pegaba a un solo jugador.
- **Arreglo:** `betano_extraer.js` + `betano.py` (validez: líneas crecientes, precio no decreciente) + pruebas; limpieza 22–25-nov (`limpiar_escaleras_invalidas.py`, 1.623 filas a `registro/lineas_invalidas.csv`), 26-nov releído (36 partidos). Detalle: `entregas/2026-11-25/1510_mantenimiento_cuotas_jugador_inventadas.md`.
- **Límite:** las calibraciones de jugador del 21–24-nov usaron esas filas; repetir la medición. Boletos del usuario: solo 1 pata afectada (Soria, atajadas 3).

## 25-nov-2026 (18:10) · balance de la tarde (38 de 44 partidos)
- Calificados los 27 de la tarde (Champions ×9, Youth ×7, ACL ×7, Championship ×3, Persib–Seoul) + jugadores de 12 partidos (Flashscore EN). BB Boost PSG–Roma se dio (1 de 1 partido). Sencillas 184/230 (80 %, ROI plano +6,5 %); combinadas mismo partido 5/6; entre partidos 1/5.
- «Cumple» por precio: 1,30–1,50 80 % (precio 73 %), 1,50–2,00 72 % (precio 60 %), < 1,30 −2,4 pts. Tarjetas Más y fueras Más por debajo del precio; Menos de goles/tarjetas/saques/remates por encima. Una sola jornada: pistas.
- Modelo de jugador inflado ≈ 20 pts aun sin las escaleras contaminadas: el problema es del modelo; jugadores fuera de sugerencias hasta recalibrar.
- Arreglo: `calificar_bb.py` ya no busca el partido por palabras sueltas cuando no hay resultado (marcaba «falló» en Santa Fe y Nacional antes de jugarse).
- Pendiente: boletos del usuario (sin sesión de Betano), 6 partidos de la noche, BB de Santa Fe/Nacional y K1–K4.

## 25-nov-2026 (23:00) · análisis del 26-nov
- 12 de 36 partidos a fondo (regularidad en familias distintas, sin alertas del modelo, árbitro leído). Sencillas «cumple» a cuota 1,30–1,50 con goles Menos como eje; tarjetas Menos solo con árbitro a favor; córners Más del favorito local; sin tarjetas Más, fueras Más, córners Menos ni jugadores (lecciones del 25-nov). 3 combinadas de 2 patas, una por bloque (D1–D3). Guion comprobable escrito en los 12 (`notas/`).
- Límites: una lectura de cuotas (25-nov 15:00), sin onces oficiales ni BB Boost (no hay navegador conectado). Detalle: `entregas/2026-11-25/2300_analisis_26nov.md`.
- 23:25 · Revisión con `estrategias/corners.md` y `tarjetas_faltas.md` (no se habían leído a las 23:00): D2 y D3 reemplazadas por D2b y D3b; lectura en `jornadas/2026-11-26/agentes/lectura_corners_tarjetas_2325.md`. Centros, posesión y toques en el área ya salen de Sofascore (antes «faltaban»).

## 26-nov-2026 (10:30) · balance completo del 25-nov (44 de 44 partidos)
- Los 6 partidos de la noche calificados (marcador contrastado Flashscore = Sofascore; jugadores de la noche con Sofascore porque Flashscore se congeló en el navegador integrado). Sencillas sugeridas 213 de 277 (77 %, plano +2,3 %); mismo partido 6 de 8; K1–K4 1 de 4; BB por partido 1 de 3 (PSG–Roma ✓; Santa Fe ✗ por «Once Caldas marca»; Nacional ✗ por una unidad de córners, la alternativa ✓).
- Lección: «visitante marca Más 0,5» con «cumple» 15 de 24 (62 %) y estuvo en 4 combinadas caídas y en el BB elegido; córners Menos y remates Menos con «cumple» siguen por debajo del precio; modelo de jugador inflado ≈ 20 pts con cuotas limpias.
- Límites: sin boletos del usuario (Betano sin sesión); 16 líneas de tarjetas 1T sin calificar. Detalle: `entregas/2026-11-25/1030_balance_25nov_completo.md`, `jornadas/2026-11-25/balance/`.
- 26-nov 10:45 · Betano «Mis apuestas» ya con sesión: 25-nov = 11 boletos (167–177), apostado $207.500, cobrado $227.500, neto +$20.000 (1 ganado: BB PSG–Roma con boost $189.000 + $38.500). 24-nov completado con 4 boletos más (163–166; el 161 era $27.500 a 5,60): neto −$78.700. Historial 4–25 nov: 177 boletos, neto −$137.248 (ROI −4,8 %). Archivos: `jornadas/2026-11-25/balance/boletos_betano.json`, `patas_calificadas.json`, `apostadas_lineas.json`; libro hojas «Boletos 24-nov» y «Boletos 25-nov».
- 26-nov · Tarjetas 1T de Atlético–Viking, Sabah–Barça, Shakhtar–Fenerbahce y Lille–Bayern (16 líneas) calificadas con incidentes con minuto: Flashscore df_su y Sofascore coinciden en 0 tarjetas antes del min 46 (1T 0-0). Antes se habían dejado «sin calificar» sin mirar estas fuentes. ESPN y Opta no consultados. Regla nueva en CLAUDE.md (balances, punto 4).

## 26-nov-2026 (10:10) · misión Betano con Kairat–Mjallby
- Bet Builder de 4 patas (córners Más 7,5, tarjetas Menos 6,5, goles Menos 3,5, Kairat o empate) a precio real 3,15 (p ≈ 27–30 %); alternativa de 3 patas a 3,30. Detalle: `entregas/2026-11-26/1010_mision_kairat_mjallby.md`, `jornadas/2026-11-26/misiones/misiones.json`.

## 26-nov-2026 10:45 · BB Boost Europa League (Olympiacos–Milan, Crystal Palace–Real Sociedad)
- Catálogo BB 10:36 y precios reales mc-leg 10:39 (29 combos); onces probables Sofascore. `jornadas/2026-11-26/bb/bb_boost_resumen.json` (registrado antes de enviarlo).
- Palace–Real Sociedad: PRINCIPAL 5,30 (Córners RS Más 3.5 + Faltas Palace Menos 12.5 + Tiros al arco Palace Menos 5.5; 3 de 3 cumplen; p 16,1 %); alternativa 6,00 (Córners RS Más 4.5 + Tiros al arco RS Más 3.5 + Faltas Palace Menos 12.5).
- Olympiacos–Milan: NO RECOMENDADO (solo 1 pata que cumple sin chocar con el árbitro Kavanagh); si se juega, 5,20 con apuesta mínima.
- Nuevo: `recoleccion/bb_conjunto.py` («X de 10 conjunto») y regla 8 del BB Boost en CLAUDE.md (no cambiar la primera elección sin dato nuevo; contexto = números; fuera gol/resultado del débil).

## 26-nov-2026 11:38 · BB Boost Olympiacos–Milan rehecho por contexto
- El usuario pidió un BB para cada partido (no elegir partido) y aclaró que el contexto pesa al menos tanto como los números y que el objetivo es ganar las apuestas, no a la casa (regla en CLAUDE.md, «Prioridad»).
- Once oficial 11:33 (Milan sin Pulisic, Modrić, Loftus-Cheek, Saelemaekers); Kavanagh confirmado. 22 combos con precio real.
- PRINCIPAL 5,20: Más córners Olympiacos + Milan menos de 1,5 goles + Tarjetas Más 4,5 (en casa de Olympiacos 3 de 5 juntas). Alternativa 5,30 con remates de Milan Menos 12,5. Las de 10:45 quedan «superadas».

## 26-nov-2026 12:30 · Combis de las 12:45
- 3 combinadas entre partidos (3,65 / 3,65 / 3,81), 16 patas distintas de 15 partidos, todas con 7 de 10 en ambos y colchón ≥ 1,8; `combinadas_enviadas_1230.json`.
- 26-nov 12:40: 4 dobles con patas ≥ 1,50 (combinadas_enviadas_1240.json); C1–C3 de las 12:30 cargadas en el cupón por Claude y apostadas por el usuario (C3 entró a 3,71, no 3,81).
- 26-nov 14:20: relectura de Betano 14:10 y onces oficiales (18 partidos de las 15:00), correr_jornada; combis A1–A3 (≥3,50) y B1–B3 (dobles ≥1,50) en combinadas_enviadas_1420.json; BB Palace final 5,10 (Real Sociedad rota). Entrega 1420.
- 26-nov 14:25–14:36: Claude cargó en el cupón el BB Palace (5,40, $35.000) y A1–A3/B1–B3 ($65.000); el usuario apostó cada uno. Cuotas del cupón en combinadas_enviadas_1420.json.
- 26-nov 15:00: **Balance PARCIAL** (16 de 36 partidos terminados: Kairat + 15 de los 17 de las 12:45; Besiktas y Zalgiris en juego, 18 de las 15:00 pendientes). Resultados de Sofascore (`jornadas/2026-11-26/resultados/`), boletos de Betano (6 resueltos: 1 ganado, neto −$20.000; 10 abiertos, $150.000 en juego), 25 patas del usuario marcadas «apostada» (19 se dieron, 76 %), C1–C3/D1–D4/A/B y BB/misión calificados. Filtro «cumple» 83 % contra 40 % en los 16 partidos, pero 89 % contra 86,5 % del precio a cuota < 1,50: no gana al precio. Scripts corregidos: `calificar_combinadas_enviadas.py` y `sugerencias.py` leen patas en formato dict; el emparejamiento por una palabra («Olympique») ya no confunde Lyon con Marseille. Libro: hojas «Líneas/Sugeridas/Boletos 26-nov». Se completa con el balance de la noche.

## 26-nov-2026 16:50 · Recolección de los 4 partidos de la noche
- A petición del usuario: São Paulo–Remo (18:00), Montevideo City–Nacional (19:30), Pachuca–Chivas (20:00) y León–Cruz Azul (22:10) en `jornadas/2026-11-26-noche/`. Betano 15:54 (3 con mercados de jugador, 1 sin), Sofascore 10/10 partidos por equipo con jugadores y onces probables, árbitros (ValueStats; Montevideo solo nombre), notas con tabla/bajas/guion; ESTADO.md con límites.
- Hallazgo: Pachuca–Chivas y León–Cruz Azul son ida de cuartos de la Liguilla (empate global favorece a Chivas y a Cruz Azul); Montevideo City–Nacional es semifinal a partido único de la Copa AUF en Durazno; São Paulo–Remo es la fecha 37 con Remo descendido.

## 26-nov-2026 17:25 · BB Boost São Paulo–Remo
- Onces oficiales 17:11; Betano subió los remates de Remo tras los onces. PRINCIPAL 5,70 (Tarjetas Más 4.5 + Remates Remo Más 8.5 + Córners Remo Más 3.5; 2 de 3 cumplen); alternativa 5,20. bb/bb_boost_resumen.json de la noche.

## 26-nov-2026 18:00 · Balance completo del 26-nov
- 36 de 36 partidos terminados (Sofascore). 16 boletos: 5 ganados, apostado $260.000, cobrado $423.000, **neto +$163.000**; los 3 BB +$225.000 (Palace BB Boost 5,40 → $227.500), combinadas entre partidos −$62.000 (5–6 patas 0 de 3). Histórico desde el 4-nov: 193 boletos, **neto +$25.752 (ROI +0,8 %)**.
- Tus patas 35 de 49 (71 %); 9 de 14 caídas por 1–2 unidades. Líneas que cumplen: 82,6 %; modelo calibrado en equipo. Guion 42 de 57. Combinadas enviadas 8 de 18; sencillas sugeridas 365 de 486.
- Los 10 boletos de la tarde se liquidaron por cálculo (Betano cerró la sesión del navegador). Líneas de jugador sin calificar.

## 26-nov 17:35 · Balance con líneas de jugador y regla «balance = todo»
- El usuario notó que el balance de las 18:00 dejó fuera las líneas de jugador (la regla 4b ya existía; se había dejado «pendiente»). Rehecho: Sofascore lineups/incidents de 35 partidos → `jornadas/2026-11-26/resultados/jugadores_resultado.txt` (+ crudo `jug26_sofa.json`) → `calificar_jugadores.py`: 21.855 líneas (13.962 resueltas, 1.773 cumplidas, 7.893 nulas).
- Hallazgo de proceso: `resultados_por_partido.json` tenía «Nordsjaelland» sin tilde y `lineas.csv` «Nordsjælland»: 270 líneas de equipo de ese partido no se habían calificado; corregido (quedan 86 sin dato: 1T de Nordsjælland, Sunderland, Jablonec).
- Jugadores: tasa real de titular remates 1+ 38,6 %, tiros al arco 1+ 23,3 %; modelo inflado 14–17 pts; precios de jugador del 26-nov con señales de lectura mala (Arokodare «5+ remates @1,31», tarjeta @15,5): sin conclusiones de ROI. Regla nueva en CLAUDE.md.

## 26-nov 18:37 — Pronósticos de Flashscore
Regla nueva en CLAUDE.md (apuesta de la previa solo en partidos con Preview + noticias de pronósticos). Guardados: previa Forest–Chelsea (ambos marcan No) y 6 picks de la noticia Premier J12; página «Pronósticos Flashscore» en el dashboard y `calificar_pronosticos.py`. Pendiente: 10 previas y recolección completa del 27-nov con el computador conectado.

## 26-nov 21:13 — BB Boost León–Cruz Azul
Principal Tarjetas Más 4.5 + Goles Más 2.5 + Córners Menos 10.5 = 5,10 real; alternativa con Tiros al arco Más 9.5 = 5,80. 1 de 3 patas cumple el 7 de 10. Pachuca–Chivas ya en juego (sin BB). Pendiente: calificar en el balance.

## 26-nov 21:33 — BB Boost final León–Cruz Azul
Con onces oficiales y catálogo releído: se mantiene Tarjetas Más 4.5 + Goles Más 2.5 + Córners Menos 10.5 = 5,10. 63 combos con mc-leg. Sin línea de jugador mejor. Árbitro sin anunciar.

## 26-nov 21:55 · Mantenimiento
Dashboard lee Sofascore (jornada noche visible con once, historial y árbitro); 245 vistas sin errores; calificadas tarjetas 1T del 24-nov, Nordsjælland 1T, São Paulo–Remo (equipo, jugador, BB: falló) y Montevideo–Nacional. Pendientes: Pachuca, León. Sin dato: fueras de Jablonec y Sunderland. Detalle: entregas/2026-11-26/2155_mantenimiento_dashboard_y_calificacion.md

## 26-nov 23:45 · Recolección completa del 27-nov + Pronósticos con filtros
19 partidos: Betano (una lectura 22:20–22:22), Sofascore (10+10, directos, once probable, ≈41–76 jugadores por partido), árbitro ValueStats (12 con historial; Sen y Taskinsoy sin página; 5 sin anunciar), notas de contexto + guion, fichas, informe y 205 sugerencias pendientes. 11 previas Flashscore (6 con apuesta, 5 IA sin apuesta) y la noticia Premier J12 contrastada. Página «Pronósticos Flashscore» con filtros (jornada, tipo, estado, origen, mercado, cuota, búsqueda). Parche: `arbitros_vs_decod.py` lee también jornadas solo-Sofascore.

## 27-nov 14:00 · BB Boost Forest–Chelsea (sin navegador)
Principal Faltas Menos 24.5 + Fueras Más 2.5 + Goles Más 2.5 (producto 5,43, precio real sin leer); alternativa con Saques de meta Forest Más 6.5 en lugar de fueras. Tarjetas Menos descartadas por directos y Madley. Registrado en `bb/bb_boost_resumen.json`.

## 27-nov 14:15 · Combinadas de la tarde
V1: Leganés tarjetas Más 5.5 + Werder goles Más 2.5 + Forest fueras Más 2.5 (≈4,15, p ≈22 %); V1b cambia Forest por Southampton tiros al arco Menos 10.5. Guardadas en `combinadas_enviadas_1415.json`.

## 27-nov 19:45 · Recolección completa del 28-nov (35 de 969)
Selección por puntos (filtros duros + regularidad, contexto, liga) de 59 preseleccionados leídos en Betano y Sofascore; 5 descartados por filtro duro (Santa Fe–Nacional, Vélez, Instituto sin tarjetas/tiros al arco en Betano; Málaga sin estadísticas; Al-Ettifaq con 6 de 10). Betano una lectura 18:48–18:51; Sofascore 10+10 en los 35, ≈45–52 jugadores por partido; árbitro ValueStats en 31 (4 sin anunciar); tabla y previa de Flashscore en 35 (30 con Preview: 18 humanas, 12 IA); 6 eliminatorias de vuelta/final con su serie. Notas con guion en los 35, fichas, informe e `seleccion.md`. Reserva: Le Mans–Lille, Motherwell–Hibernian, West Ham–Stoke.

## 28-nov 00:48 · Balance del 27-nov (+ noche del 26-nov)
- 19 partidos del 27-nov + Pachuca–Chivas y León–Cruz Azul (26-nov noche) terminados y calificados con Sofascore (nuevo `recoleccion/sofascore_resultados.js` + `sofascore_resultados_a_repo.py`; tarjetas por incidentes: amarilla 1, roja directa 2, doble amarilla 3; las posteriores al pitazo no cuentan). Control remates y tiros al arco jugadores = equipo: 0 diferencias.
- Equipo 5.002 líneas (2.498 cumplieron; «cumple» 85 % contra 40 % sin él; modelo calibrado). Jugador 7.418 (966). 0 líneas sin calificar salvo 18 de jugador de Montevideo City Torque–Nacional (sin tabla por jugador en Sofascore).
- Combos: V1b, V2, V3 y lotería de 3 protecciones se dieron, V1 falló (fueras 1); BB Boost Forest–Chelsea 0/2 y León–Cruz Azul 0/2; combinada de 3 BB del usuario (5,30) se dio en 7 patas. Pronósticos Flashscore: 6 previas 0/6; noticia: Forest–Chelsea goles Más 2,5 ✓.
- Boletos leídos de Betano (28-nov ~01:10, sesión iniciada por el usuario): 7 resueltos (194–200), 2 ganados; apostado $139.369, cobrado $206.226, neto +$66.857. Acumulado 4–27-nov: 200 boletos, neto +$92.609 (ROI +2,8 %). Combinada de 5 a 8,44 y combinada de 3 BB a 5,30 ganadas; 5 BB sueltos perdidos.
- `calificar_jugadores.py`: apodos de una sola palabra («Nacho», «Zabi») casan si son ficha de un único jugador del plantel. Libro: hojas «Líneas/Sugeridas/Boletos 27-nov» + 2 lecciones.

## 2026-11-28 01:35 — Sábado 28-nov: relectura de cuotas, lecturas, BB Boost y combinadas
Cuotas de 35 partidos releídas 01:15–01:25 (se movieron casi todas; `cambios_cuotas.json`), pipeline recalculado. Entregado: lecturas por mercado de los 35 partidos (`jornadas/2026-11-28/lecturas_28nov.md`), 3 BB Boost con precio real de Betano leído con mc-leg (Leeds–Coventry 6,10, Charlotte–Chicago 5,80, Westerlo–RAAL 5,70; las tres con p del modelo 13–14 % frente a un equilibrio de 13,6–14,5 %, o sea lotería de stake mínimo) y 3 combinadas de 2 patas (Paderborn–Schalke 1,46, Inter–Genoa 1,56, América–Monterrey 1,70). Faltan: onces oficiales y árbitros de Al-Hazem, Al-Ahli, Atlas y América (se leen ~1 h antes). Los combos del modelo con p 19–20 % (Leeds: Leeds Menos tiros/córners + Coventry Más) se descartaron: contradicen el contexto (Leeds local en racha).

## 2026-11-28 09:40 — Misión de fin de semana
Combinada M1: Man United–Brentford Córners Menos 12.0 @1,45 + Rangers Goles local Menos 3.5 @1,40 = 2,03 (p ≈ 53 %); alternativa M1b con Leeds–Coventry Córners Menos 11.0 @1,52 = 2,20. Cuotas releídas 09:33. Archivo: `jornadas/2026-11-28/combinadas_enviadas_0940.json`.

## 2026-11-28 09:50 — Misión: el usuario quería Bet Builder de un solo partido
Rangers–Falkirk Goles Rangers Menos 3.5 + Tiros al arco Más 8.5, precio real 2,15 (p 45 %, conjunto 8 y 7 de 10); alternativa Man United–Brentford Córners Menos 11.5 + Tiros al arco Menos 10.5 a 2,07. `jornadas/2026-11-28/misiones/misiones.json`.

## 2026-11-28 10:35 — BB Boost Palmeiras–Estudiantes (+50 %) y Santa Fe–Nacional (+25 %)
- **Error corregido:** `sofascore_extraer.js` guardaba el marcador con prórroga y penales (`current`); ahora usa `normaltime` (90 minutos, como liquida Betano). Corregidos 10 partidos pasados en los JSON de la jornada 28-nov (Palmeiras–Fluminense 5-4 → 0-1, Vasco–Palmeiras 6-6 → 2-1, Estudiantes–Flamengo 3-2 → 0-0, Nacional–Once Caldas 5-6 → 2-2, entre otros). Las jornadas del 25 al 27-nov pueden tener el mismo error en partidos de copa: pendiente revisar.
- Santa Fe–Nacional recolectado de nuevo (estaba en `descartados/`): Betano 10:11 (solo goles, córners y resultado), Sofascore 10+10+6 con marcador al descanso, árbitro Bismarks Santiago (ValueStats), notas.
- Palmeiras: análisis con los 10 de liga y los 10 de Libertadores de cada equipo. BB principal: Faltas Menos 30.5 + Faltas Estudiantes Menos 17.5 + Tiros al arco Menos 9.5 + Fueras Palmeiras Menos 2.5, precio real 5,70 (modelo 12,4 %; patas sueltas 75–90 % en los datos; conjunto 4 de 9 y 2 de 8).
- Santa Fe–Nacional: Gol 1T + Total 2–4 + Nacional o empate descanso/final + Córners Menos 9.5, precio real 6,30; solo 1 de 4 patas cumple: lotería.

## 2026-11-28 12:53 — Apuesta gratis $10.000
Misión de la mañana ganada (Rangers BB 2,15). Combinada FB1 de 6 líneas (una por partido, molde del boleto 199 del 27-nov), cuota 14.73, p del modelo ≈ 6%. Archivo `jornadas/2026-11-28/combinadas_enviadas_1253.json`.

## 2026-11-28 14:22 — Cambio en la combinada de la apuesta gratis
Palmeiras: Faltas Estudiantes Menos 17.5 → Remates Estudiantes Más 9.5 @1,42 (no repetir pata del BB apostado). Cuota 11.95.

## 2026-11-28 22:00 — Balance del sábado 28-nov (parcial)
- 33 de 36 partidos terminados calificados con Sofascore (`sofascore_resultados.js` + `sofascore_resultados_a_repo.py`, hash verificado; control remates/tiros al arco jugadores = equipo: 0 diferencias de 66). Pendientes: Atlas–Toluca (2-1 en juego), LAFC–St. Louis (3-0 en juego), América–Monterrey (sin empezar).
- Equipo: 10.305 líneas resueltas; «cumple» 81,0 % contra 40,5 % de las que no; frente al precio, −3,1 % plano a cuota < 1,50 y −1,3 % en 1,50–1,99. Modelo de equipo calibrado (±1,3 pts); modelo de jugador inflado 6–22 pts.
- BB Boost 1 de 5 (Santa Fe–Nacional @6,30 ✓; 3 de las 4 caídas por una sola pata); misión Rangers–Falkirk @2,15 ✓; combinada gratis FB1b ✗ (Niza 14 córners); guion 89 de 151 (59 %).
- `calificar_bb.py` ahora califica «Goles 1T» con la serie del 1T (antes usaba el total del partido), «Total de goles A-B» y «X o empate al descanso y al final».
- Boletos 201–206 leídos de una captura de «Mis apuestas» (Betano sin sesión en el navegador integrado): apostado $169.000, cobrado $266.500, neto +$97.500; patas 21 de 27. Histórico 4–28-nov: 206 boletos, neto +$190.109 (ROI +5,5 %). 25 patas marcadas `apostada`.
- Pendiente: pata de América (boleto 204) y revisar si hay boletos fuera de la captura (apuesta gratis).

## 2026-11-29 05:35 — Selección y recolección del domingo 29-nov
- 664 eventos en el calendario de Betano → 77 con mercados → 46 candidatos → **34 elegidos** con los filtros duros y puntos (regularidad 0–4 + contexto 0–3 + liga 0–2; `jornadas/2026-11-29/seleccion.md`). 12 de reserva en `descartados/`.
- Recolección: Betano 28-nov 22:13 (una sola lectura), Sofascore forma 10+10, 6 directos y jugadores (34 de 34), Flashscore tabla/previa/bajas (34 de 34), **34 árbitros leídos en ValueStats**, previas con apuesta (17 de 34; 5 con solo cifras de cuotas; 12 sin Preview), `notas/` con contexto y `guion` para los 34. Noticias de pronósticos de Flashscore: sin leer.
- Código: `paginas_a_notas.py` y `ctx_top_a_repo.py` funcionan sin carpeta `flashscore/` (nombres inferidos de la tabla; lado de las bajas con los jugadores de Sofascore); `correr_jornada.py` corre el contexto antes del análisis (la columna «Tabla» del informe salía vacía).
- Análisis: 1.928 líneas de equipo con «cumple», 381 protecciones, 100 sencillas 1,50–1,99, 8 combinadas de 2 patas y 1 lotería. Líneas de jugador: 13.558 de 27.152 sin once publicado.
- Pendiente: releer cuotas y onces antes de apostar los partidos tempranos; noticias de pronósticos; calificar en el balance del domingo.

## 2026-11-29 05:45 — Combinada de partidos que acaban antes de las 10:00
A (córners Más 4,5 + córners Más 5,0 + goles Más 0,5; cuota 1,09, p ≈ 88 %) y B (córners Más 6,0 + córners Más 7,0 + goles Más 1,5; cuota 1,59, p ≈ 62 %), con cuotas de Betano releídas 05:35 (respaldo en `betano_previo/` y `raw/previo_0540/`). Archivo `jornadas/2026-11-29/combinadas_enviadas_0545.json`.

## 2026-11-29 05:50 — Combinada con cuota ≥ 3 (partidos hasta las 10:00)
Pedido del usuario: cuota mínimo 3. C = remates total Más 26,5 (Udinese–Fiorentina, 1,45) + remates Liverpool Más 13,5 (Everton–Liverpool, 1,38) + goles total Más 2,5 (Swansea–Cardiff, 1,52): cuota 3,04, p modelo ≈ 29 %, EV ≈ −13 %. Cuotas Betano 05:35. Registro en `jornadas/2026-11-29/combinadas_enviadas_0550.json`; se califica en el balance.

## 2026-11-29 06:00 — Balance 28-nov cerrado
- Boleto 207 (BB América–Monterrey 4,00, $27.500, ganado $110.000). 28-nov: 7 boletos, 3 ganados, neto +$180.000. Historial 4–28-nov: 207 boletos, neto +$272.609.
- Cierre de pendientes: 50 partidos de 13–26-nov con Sofascore; 123 líneas cambiaron de calificación (Flashscore traía mal 1T/2T de goles). Libro, dashboard y CLAUDE.md al día.

## 2026-11-29 08:35 — BB Boost Arsenal–Man City
- ~110 combinaciones con precio real de Betano (mc-leg, 08:18–08:27). Principal: ambos marcan Sí + faltas Arsenal Menos 11,5 + córners Más 8,5 + remates City Más 10,5 → precio 5,50, p 14,7 % (equilibrio ≈ 15,1 %). Alternativa: Arsenal gana + ambos marcan + tarjetas Más 4,5 → 5,70, p 16,6 %. Registrado en `jornadas/2026-11-29/bb/bb_boost_resumen.json`; pendiente: onces oficiales ≈ 10:30 y calificar en el balance del 29-nov.

## 2026-11-29 16:55 — Balance parcial 29-nov (25 de 34 partidos)
- Sofascore: 25 partidos terminados, 0 controles de jugadores distintos del total del equipo. Equipo 8.431 líneas resueltas: «cumple» 83,5 % contra 39,9 %; frente al precio −2,1 % plano a cuota < 1,40, +5,6 % en 1,40–1,69 (n 156). Modelo de equipo calibrado (±2,3 pts); jugador inflado −14 a −25 pts.
- BB Boost Arsenal–City 0 de 1 partido (2-2): A cayó por faltas Arsenal Menos 11,5 (18); B, C y D por «gana Arsenal». El boleto del usuario (Donnarumma 3+, 5,20 con boost) se dio; stake sin leer, no entra al historial.
- Combinadas por el chat: A, B y C1 ✓; C y C2 ✗ (C2: córners Más en Aris 6 y Coritiba 7); C3 y C4 pendientes. Sencillas sugeridas 284 de 374 (76 %). Guion 55 de 92 (60 %): «quién domina» 11 de 25.
- Regla de armado reforzada: máximo UNA pata de córners por combinada entre partidos.
- Pendiente: boletos del usuario (Betano sin sesión en el navegador integrado), 9 partidos, C3 y C4.

## 2026-11-29 18:10 — BB Boost Medellín–Once Caldas y combinada 3,46 (jornada `2026-11-29-tarde`)
- Recolección de los 6 partidos de las 18:30 (Betano 17:44 y 18:01; Sofascore 10+10 y 6 directos; onces probables; árbitros de Sofascore). Carpeta propia `jornadas/2026-11-29-tarde/` para no tocar las líneas ya calificadas de `2026-11-29`.
- BB Medellín: principal 7,20 (2-4 goles + tarjetas por equipo + total Menos 6.5, conjunto 7 de 20), alternativa 6,20 (2-3 goles, 8 de 20) y variante con córners 7,60 (5 de 20, no recomendada). Betano no ofrece remates/tiros al arco/porteros en ese partido.
- Combinada D1 cuota 3,46: Audax–Palestino córners Más 8.5, Boca–Gimnasia goles Menos 3.5, Cobresal marca.
- Líneas que el usuario valora (2-4 goles, «X o empate» al descanso y al final) anotadas en `estrategias/lectura_usuario.md`.

## 2026-11-29 21:45 — Balance del 29-nov (parcial)
- 38 partidos calificados con Sofascore (equipo y jugador); 6 boletos resueltos (208–213) neto +$20.000, 2 abiertos (Chivas–Pachuca BB $12.500 @8,00; Cruz Azul–León BB $37.500 @3,85). Pendientes: Cruz Azul–León y Chivas–Pachuca (líneas, BB Boost, sugerencias).
- Equipo: «cumple» 83,9 % contra 40,0 %; jugador: modelo inflado 6–23 pts. Pronósticos Flashscore 6/17; guion 67/116. Previas del 29-nov normalizadas al formato nuevo.
- Libro: hojas «Líneas 29-nov», «Sugeridas 29-nov», «Boletos 29-nov». Entrega: `entregas/2026-11-29/2145_balance_29nov.md`.

## 2026-11-29 22:05 — Selección y recolección del lunes 30-nov
- 122 partidos en Betano; 13 pasan el filtro (goles, córners, tarjetas; 9 con jugadores). Recolectado: Betano, Sofascore (13/13 con 10/10 y 6 directos), Flashscore (previa, tabla, once), árbitros (8 en ValueStats). `jornadas/2026-11-30/seleccion.md` y `ESTADO.md`. Pendiente: guion en notas, onces oficiales y relectura de cuotas.

## 2026-11-30 12:00 — Combinada L1 de las 12:30–13:00
- 4 patas, una por partido (Lecce córners Más 8.0, Besiktas–Galatasaray goles Más 2.25, Odense tarjetas Más 2.5, Craiova–Dinamo remates Menos 30.5), cuota 3,89, p ≈ 23 %. Cuotas de anoche (21:45), sin releer. Registrada en `jornadas/2026-11-30/combinadas_enviadas_1200.json`.

## 2026-11-30 12:40 — BB Boost Cagliari–Milan y Espanyol–Getafe
- Catálogo BB y precios reales (`mc-leg`) leídos 12:20–12:35 (`bb/catalogo_1220.json`). Cagliari–Milan: principal Tarjetas Menos 3.5 + Milan al arco Más 4.5 + Cagliari córners Menos 3.5 = 5,10 (p 0,19; árbitro Di Bello permisivo); alternativa Tarjetas Menos 3.5 + gana Milan + Caprile 4+ = 5,80. Espanyol–Getafe: principal Tarjetas Más 5.5 + córners Más 8.5 + al arco Más 6.5 + Soria 3+ = 5,30 (p ≈ 0,15; árbitro Sánchez Martínez 5,6 pts); alternativa con Getafe remates Más 8.5 = 6,40. Ningún trío de Espanyol pasó de 5,00. Guion escrito en `notas/`. Registrado en `bb/bb_boost_resumen.json`.

## 2026-11-30 12:35 — BB Boost: regla corregida y cuota 5 de Espanyol–Getafe
- El usuario corrigió: pata ≥ 1,50 y total ≥ 5,00 (el límite justo cumple, sin margen). Ajustado en CLAUDE.md, guía, `bb_precios.py`, plantilla, dashboard y JSON. Espanyol–Getafe: Tarjetas Más 5.5 + Córners Más 9.5 + Tiros al arco Más 6.5 = 5,00 real (p ≈ 17 %); con Soria 3+ 5,70 (p estimada). Archivo `entregas/2026-11-30/1235_bb_boost_regla_corregida_espanyol_getafe.md`.

## 2026-12-01 00:10 — Balance 30-nov (con pendientes 29-nov)
- Boletos 214–222: stake 194.375, cobrado 230.292, neto +35.917 (30-nov solo: −11.583, ROI −11,9 %; solo ganó la combinada 222). Patas del usuario 18/25 el 30-nov; 5 de 8 boletos perdidos cayeron por una unidad.
- Líneas de equipo: «cumple» 87,0 % (427/491) frente a 39,9 % sin cumplir; con cuota ≥ 1,50 55,0 % frente a 55,3 % del precio (sin ventaja). Jugadores: modelo inflado 8–21 pts. Guion 10/13; pronósticos Flashscore 1/3. BB: 1 de 2 partidos con combo ganador (Cagliari–Milan, variante córners Milan); Espanyol–Getafe 0-0 perdió 5 de 5.
- Pendiente: Septemvri–Levski aplazado (154 líneas); Nea Salamina–Omonia sin estadísticas de equipo (40 líneas). Archivos: `jornadas/2026-11-30/balance/`, `entregas/2026-12-01/0010_balance_30nov.*`.

## 2026-12-01 03:35 — Selección y recolección del 1-dic
- 236 partidos en Betano; 45 con ≥ 170 mercados leídos; 13 pasan el filtro (goles + córners + tarjetas + 10/10 en Sofascore) y 4 quedan de reserva (solo goles y córners). Coventry–Ipswich, Bayern–Hertha e Inter–Genoa son los únicos con 5 familias que cumplen y mercados de jugador/tiros.
- Recogido: Betano 45, Sofascore 43, Flashscore (tabla/onces) 15, ValueStats 9 árbitros; guion en 13 notas; previa solo en Coventry (gana Ipswich). Nuevo: `recoleccion/seleccion_puntos.py` (puntos de regularidad desde las fichas).
- Archivos: `jornadas/2026-12-01/`, `entregas/2026-12-01/0335_seleccion_y_recoleccion_1dic.md`.

## 2026-12-01 13:25 — BB Boost Coventry–Ipswich e Inter–Genoa
- Catálogo BB y precios reales leídos 13:10–13:20. Coventry: goles Más 2.5 + Ipswich tarjetas Menos 2.5 + fueras Menos 4.5 + saques de meta Menos 16.5 = 6,50. Inter: Inter remates Menos 20.5 + Genoa córners Más 2.5 + fueras Más 3.5 + Inter fueras Más 1.5 = 5,10. Ningún trío con «cumple» llegaba a 5,00. Detalle en `jornadas/2026-12-01/bb/bb_boost_resumen.json`.

## 2026-12-01 22:00 — Balance del 1-dic
- Boletos 223–230: stake 186.372, cobrado 290.456, neto +104.084 (ROI +55,8 %). Ganó el BB Boost Inter–Genoa (5,10, $229.688 con boost +25 %); cash out de la combinada de 3 ($60.768; las 3 patas se dieron); perdieron las 3 combinadas de 6 (13 de 18 patas), Coventry (2/4), Bucaramanga–Cali (0/3) y la combinada de 3 BB. Abierto: misión BB América–Millonarios $30.000 @3,10.
- Equipo: «cumple» 83,5 % (604/723) frente a 40,5 %; a cuota 1,50–1,99 70,3 % frente a 60,5 % del precio (n 74). Jugador: modelo inflado 7–18 pts. Guion 32/67 (ritmo 4/13: 25 de 43 partidos con 3+ goles). Pronóstico Flashscore 0/1.
- Lecciones: «equipo débil o empate» en BB 0 de 5; hándicap de tarjetas explicado (`estrategias/tarjetas_faltas.md`). Libro: hojas «Líneas 1-dic», «Sugeridas 1-dic», «Boletos 1-dic» + 4 lecciones. Archivos: `jornadas/2026-12-01/balance/`, `entregas/2026-12-01/2200_balance_1dic.html`.
- Pendiente: América–Millonarios (106 líneas, BB 5,50, BB 5,10 descartado, misión), Greenock Morton–Ayr (aplazado, 98 líneas), Septemvri–Levski (30-nov), Numancia y Ucrania (F) anota (36 líneas sin tabla de jugadores).

## 2026-12-01 21:50 — Reflexión sobre las combinadas C1–C3
- 13 de 18 patas se dieron; las 5 caídas (4 por una unidad). La idea del usuario (pasar 2 patas ganadas de C3 a C1 y C2) habría dado +$133.146 en vez de −$60.768, pero solo se sabe después: «5 de 6» es el resultado más frecuente de un boleto de 6 patas (33–36 %) y mis patas «débiles» cayeron 1 de 4. Sí mejorable: 13 de 18 patas sin contexto leído, pocas familias, línea «una unidad más segura» sin mostrar. Protocolo en `estrategias/combinadas.md`; archivo `entregas/2026-12-01/2150_reflexion_combinadas_1dic.md`.

## 2026-12-01 21:50 — Decisión: combinadas a criterio de Claude
- El usuario dejará de dar cuota, partidos y mínimos: pedirá «ármate las combinadas de la tarde». Regla en CLAUDE.md y `estrategias/combinadas.md` («Modo criterio libre»); primera prueba el 2-dic, marcada `modo: criterio_libre`.

## 2026-12-01 22:40 — Selección y recolección del 2-dic
- 37 de 209 partidos de Betano (24 tarde, 13 noche) con puntos de selección (regularidad + contexto + liga; sin punto de precio por una sola lectura). Recogido: Betano, Sofascore (10/10 por equipo en los 37), Flashscore (tabla, previa en 9, onces probables, bajas), ValueStats (32 de 33 árbitros anunciados), historial de jugadores (36 partidos), notas de contexto y guion en los 37.
- Límites: una sola lectura de cuotas; onces probables; sin árbitro en AEK–Asteras y 3 de MLS; Brasileirão «última fecha» deducido de la tabla; guion sin validar. Archivos: `jornadas/2026-12-02/` (`seleccion.md`, `ESTADO.md`, `informe.html`), `entregas/2026-12-01/2240_seleccion_y_recoleccion_2dic.md`.

## 2026-12-02 08:35 — Análisis a fondo del 2-dic
- 37 partidos × 6 archivos (corners, partido, goles-resultado, tarjetas, jugadores, lectura) en `jornadas/2026-12-02/agentes/`; índice en `jornadas/2026-12-02/analisis_a_fondo.md`. Cuotas: una sola lectura (1-dic ~21:55); onces probables.
- Hallazgo de contexto: Palmeiras–Coritiba con rotación probable (final de Libertadores el 28-nov); nota actualizada. Guion corregido por los agentes en varios partidos (se confirma/corrige en cada `_lectura.md`; `notas/` no se editó salvo Palmeiras). Cifras contrastadas por muestreo (5 de 5 coinciden con el CSV), no una por una.

## 2026-12-02 10:40 — Combinada con apuesta gratis (criterio libre)
- 9 patas, una por partido, cuota ≈ 12,5, p conjunta ≈ 6 %; archivo `combinadas_enviadas_1040.json`. Primera combinada «criterio libre»; se califica en el balance.

## 2026-12-02 10:30 — Combinada con apuesta gratis v2 (criterio libre)
- Rehecha tras la corrección del usuario: elegida con el índice Sentido de la tabla + contexto leído + directos. 10 patas (una por partido), cuota ≈ 20,6, p conjunta ≈ 3,2 %; núcleo de 5 patas (LIBRE2N) cuota ≈ 4,34, p ≈ 19 %. Archivo `combinadas_enviadas_1030.json` (LIBRE2, LIBRE2N; LIBRE1 queda como la anterior). Se califican en el balance.
- 10:45 · LIBRE2 colocada en Betano como combinada de 10 con $5.000 de apuesta gratis (cuota real 21,02, ganancia potencial $100.136). Se confirmó al pulsar el visto verde del teclado, por error de Claude (la regla es que el usuario da el último clic). Por calificar en el balance.

## 2026-12-02 10:50 — Cierre del balance del 1-dic
- América–Millonarios 0-1 calificado (Sofascore): sencilla «Millonarios gana» 5,20 ganó (+$52.500), misión BB 3,10 cayó por una pata («América o empate» al final; «equipo débil o empate» 0 de 6). Neto real del 1-dic: +$126.584 (ROI +55,3 %). Pendientes: Morton–Ayr y Septemvri–Levski aplazados; Numancia y Ucrania (F) sin jugadores. Libro: hojas «Líneas/Sugeridas/Boletos 1-dic» reconstruidas + lección. Archivos: `jornadas/2026-12-01/balance/`.

## 2026-12-02 11:30 — Análisis histórico (4-nov → 1-dic) y diseño de la página de goles
- ROI real +11,2 % (222 boletos) con IC 90 % −17 % a +40 %; sin el mayor cobro +4,6 %. BB de un partido +37,4 % (−6 % a +82 %), combinadas entre partidos −18,7 %. Ninguna regla de selección vence al precio fuera de muestra; combos de goles de su papá a precio real de BB: −6 % a −15 % plano (único positivo, «favorito + Menos 4,5» +3,9 %, hipótesis por múltiples pruebas). Propuesta de la página «Goles». Archivos: `entregas/2026-12-02/1130_analisis_historico_y_pagina_goles.md`, `analisis/goles/`.

## 2026-12-02 11:58 — Combinada de las 12:00 (LIBRE3)
- 3 patas, 3 partidos, cuota ≈ 2,56, p ≈ 34 %; cuotas de ayer 21:55 sin relectura. Archivos: `jornadas/2026-12-02/combinadas_enviadas_1200.json`, `entregas/2026-12-02/1158_combinada_12pm.md`.

## 2026-12-02 14:45 — Opinión del BB Boost propio (Barça–Atlético)
- Cupón del usuario: ambos anotan Sí + Atlético tiros al arco Más 3,5 + Gordon/Simeone anota o asiste + córners Más 9,5; total 5,00, $30.000. Conjunto bajo (0 de 6 en directos), p ≈ 10–14 % frente a 16,7 % de equilibrio; recomendado stake menor. Archivo: `entregas/2026-12-02/1445_opinion_bb_usuario_barca_atleti.md`.

## 2026-12-02 14:45 — Opinión del 2.º BB Boost propio (Barça–Atlético, 5,60)
- Álvarez tiros al arco 1+ + ambos anotan Sí + remates Menos 31,5 + Gordon/Simeone anota o asiste. Mejor que el 1.º; p ≈ 13–17 % vs equilibrio 14,8 %; boost apagado en la captura. Archivo: `entregas/2026-12-02/1445_opinion_bb_usuario_2_barca_atleti.md`.

## 2026-12-02 14:47 — Opinión del 3.er BB Boost propio (Barça–Atlético, 6,20)
- Álvarez tiros al arco 1+ + remates Menos 31,5 + Gordon/Simeone + Atlético tiros al arco Más 3,5; p ≈ 13–18 % vs equilibrio 13,3 %; la mejor de las tres. Archivo: `entregas/2026-12-02/1447_opinion_bb_usuario_3_barca_atleti.md`.

## 2026-12-02 17:35 — 6 Bet Builder de un partido, cuota ≈ 3 (criterio libre)
- Método nuevo pedido por el usuario: combos de UN partido (3 patas) en vez de combinadas entre partidos; 6 partidos de la noche (Santos–Botafogo, Toluca–Cruz Azul, STL–LAFC, NE–Philadelphia, Gremio–Mirassol, Cruzeiro–Inter), precio real leído en Chrome 17:45, $100.000 repartidos. Alineaciones oficiales pendientes. Archivos: `jornadas/2026-12-02/combinadas_enviadas_1735.json`, `entregas/2026-12-02/1735_bb_un_partido_cuota3_6_partidos.md`.

## 2-dic-2026 17:50 · BB Boost Primera A (Colombia)
Recolección Sofascore + Betano de Once Caldas–Medellín y Nacional–Santa Fe; Once–Medellín descartado (conjunto 0–3 de 10); Nacional–Santa Fe: tarjetas Nacional Más 2,5 + córners Menos 9,5 + goles Menos 2,5, precio real 5,70, p ≈17–20 %, stake $10.000. Onces oficiales pendientes (relectura 19:35). Detalle: `entregas/2026-12-02/1750_bb_boost_colombia.md`.

## 2-dic-2026 18:25 · Balance parcial (24 partidos terminados)
Boletos 234–240 (7 resueltos, los 7 perdidos, −$102.500 propios + $10.000 gratis); 3 abiertos ($50.000). Equipo: calibración ±1,3 pts; cumple 81,8 % contra 40,0 %. Jugador: modelo inflado −13 a −18 pts. Mi BB Barça–Atlético se dio; los 3 cupones del usuario sobre ese partido cayeron por Gordon/Simeone. Combinadas entre partidos enviadas: 1 de 8 cumplida. Griegos y Leverkusen–Leipzig (prórroga) sin jugador calificado. Regla nueva: contexto = regularidad (CLAUDE.md). Detalle: `entregas/2026-12-02/1825_balance_parcial_2dic.md`.

## 2-dic-2026 22:30 · Selección y recolección del 3-dic
10 partidos elegidos de 126 (jornada corta: solo 6 traen goles+córners+tarjetas+remates de equipo); Betano (una lectura 22:00), Sofascore (9 de 10), Flashscore (10), árbitros ValueStats (4 de 10), historial de jugadores en los 8 partidos con mercado de jugador y Sofascore. Pipeline corrido (fichas, contexto, informe.html). Sin análisis todavía. Detalle: `jornadas/2026-12-03/ESTADO.md`.

## 2-dic-2026 23:00 · Balance del 2-dic (37 de 39 partidos)
Resultados Sofascore de los 13 partidos que faltaban (hash verificado, 26 de 26 controles); equipo 10.207 líneas calibradas (49,7 % real contra 49,8 %; cumple 81,6 % contra 39,8 %), jugador inflado (remates 1+ 61 → 44 %; tarjeta subestimada 4 → 11,7 %). Boletos 241–247 (14 propios: 1 ganado, 1 cash out, 12 perdidos; neto −$152.500, ROI −58,9 %; 37 % de la plata en St. Louis–LAFC). BB Boost 2 de 11, BB3 1 de 5, combinadas 3+ patas 0 de 7, pronósticos Flashscore 1 de 9, guion 69 %. Pendiente: Toluca–Cruz Azul y San José–Houston (la doble de $8.775 se liquidó Perdida a las 22:52). Nuevo: `recoleccion/compactar_lineas.py` (lineas.csv pasó de 100 MB; fuente corta en la nota; `calificar_lineas.py` ya la escribe corta). Detalle: `jornadas/2026-12-02/balance/`, `entregas/2026-12-02/2300_balance_2dic.md`.

## 3-dic-2026 12:25 · BB Boost Juventus–Sassuolo (pedido del usuario, Coppa Italia +25 %)
Catálogo y precio real leídos 12:15–12:21 (navegador integrado; Chrome dejó de responder). Principal: Sassuolo remates Más 8,5 + Sassuolo faltas Menos 12,5 + tarjetas Más 2,5 → precio real 5,90, p modelo 13,7 %, 2 de 3 patas cumplen. Plan B: faltas S Menos 12,5 + goles Más 2,5 + córners S Más 3,5 (5,00). Onces oficiales y relectura a las 14:05. Detalle: `entregas/2026-12-03/1225_bb_boost_juventus_sassuolo.md`.

## 3-dic-2026 12:35 · BB Boost Tottenham–Fulham (pedido del usuario, Premier +25 %)
Catálogo y precio real leídos 12:26–12:29 (navegador integrado). Principal: goles Menos 2,5 + tarjetas Más 3,5 + saques de meta Menos 16,5 → precio real 5,10, p modelo 18 %, 2 de 3 patas cumplen. Alternativa: goles Menos 2,5 + Fulham tiros al arco Más 2,5 + Fulham remates Más 10,5 (5,40, 3 de 3 cumplen). Detalle: `entregas/2026-12-03/1235_bb_boost_tottenham_fulham.md`.

## 3-dic-2026 17:25 · BB Boost Monterrey–Chivas (pedido del usuario)
Con los 5 agentes por mercado (goles, partido, córners, tarjetas, jugadores). Sin precio real ni onces oficiales (PC desconectado). Principal: remates Chivas Más 10,5 + córners totales Más 10,5 + tarjetas Más 4,5 (producto 5,75, p ≈ 15 %, solo 1 de 3 patas cumple). Alternativa 4 patas con 3 que cumplen (5,96, p ≈ 14 %). Las tres patas que cumplen juntas dan solo 3,7: no llegan a 5,00.

## 3-dic-2026 23:40 · Selección y recolección del 4-dic
11 partidos elegidos de 17 leídos (303 en Betano; solo 14 de los 45 con ≥ 200 mercados traen goles+córners+tarjetas+remates de equipo). Betano (una lectura ~22:30), Sofascore principal (10/10 + directos), árbitros ValueStats 9 de 11, historial de jugadores en los 11 (Farul–FCSB con datos 36 < 60). Sin previa/tabla/once de Flashscore, sin `guion` y sin noticias web (límite semanal): ranking «reserva» por situación sin leer. `registro/lineas.csv` +12.024 líneas; `sugerencias.py` no corrido.

## 4-dic-2026 00:25 · Recolección completa del 4-dic (14 partidos)
A pedido del usuario se sumaron Pisa–Sampdoria y la Copa de Bélgica (Brugge–Beveren, Union–Westerlo) y se completó lo que faltaba: Flashscore de los 14 (previa, once probable, bajas con motivo; previas humanas con apuesta en Bayern, Toulouse–PSG, Bologna–Roma y Alavés → `previas_flashscore/`), `guion` comprobable en las 14 `notas/`, `enfoque.md`, informe interactivo verificado en el navegador (sin errores), `registro/lineas.csv` con 12.889 líneas de los 14. Pendiente: árbitro de Nassr–Qadsiah y Ahli–Faisaly, onces oficiales, noticias de pronósticos (límite web), relectura de cuotas.

## 4-dic-2026 00:55 · Balance del 3-dic (y cierre de Toluca–Cruz Azul y San José–Houston del 2-dic)
Resultados de 12 partidos con dos fuentes (Sofascore 11 + Flashscore 12; marcadores y estadísticas coinciden en los 8 que tienen ambas; Lyngby, Craiova y Levski solo con Flashscore, límites declarados). Equipo: 2.061 líneas del 3-dic (más 414 de los dos del 2-dic) calibradas (49,5 % real contra 49,8 %; cumple 84,8 % contra 39,9 %, el precio decía 81,9 % y 41,2 %; día de «Menos»: Más 35,9 %, Menos 64,4 %). Jugador: 2.619 líneas, real 11,8 % contra 22,7 % del modelo. Boletos 249–252: 1 ganado (Juventus–Sassuolo BB 5,90 con boost +25 %, $160.313) y 3 perdidos por una pata; apostado $110.313, cobrado $160.313, neto +$50.000; acumulado 252 boletos +$352.610 (ROI +8,0 %). Mis BB Boost: 2 de 3 partidos. Guiones: 29 de 41 (predicciones concretas 20 de 23; «quién domina» 5 de 9, «ritmo» 4 de 9). Barça–Atlético y T2 del 2-dic cerrados. Archivos: `jornadas/2026-12-03/balance/`, `entregas/2026-12-04/0100_balance_3dic.md`.

## 4-dic-2026 01:15 · Página «Balance BB Boost» y cuotas en el guion
Nueva página del dashboard con todos los BB Boost principales (53 partidos, 49 con precio real): 13 se dieron (25 %), ROI +64 % con boost +25 % y stake plano (+36 % sin boost; corrige el +66 % de la hipótesis anterior), 40 perdidos (17 por una sola pata), acierto por familia/lado, por nº de patas y precio, recomendados vs no, calibración de p. Cada predicción del guion lleva ahora la cuota de Betano y su banda (`recoleccion/cuotas_guion.py`; 26-nov→3-dic: ≥ 1,40 acierta 60 % con cuota media 1,66, polvo de leche 80 % con 1,20); en el 4-dic se quitaron 9 predicciones < 1,30. Reglas en CLAUDE.md.

## 4-dic-2026 01:50 · Arreglo del dashboard sin datos
Mi cambio de las cuotas del guion pisó la variable `i` (índice del partido) en `dashboard/datos.py`: los partidos con guion quedaron sin series y el filtro de estrategia daba 0. Corregido y añadida a `pruebas/test_paginas.py` una comprobación de datos (series por partido y líneas por jornada).

## 4-dic-2026 10:20 · Empates en papel, monitoreo BB y archivo de lineas.csv
Backtest de empates en 50.408 partidos (`pruebas/empates/`, ficha `estrategias/empates.md`): plano −7,6 %, filtro parejo + Menos 2,5 +1,3 % sin significancia, la progresión no cambia el valor esperado. Seguimiento en papel (`recoleccion/empates_papel.py`). `balance_bb.py` guarda historial (`registro/balance_bb_historial.csv`). `lineas.csv` (98 MB) pasó a 58 MB al archivar 12–25-nov en `registro/lineas_archivo/` (lector común `lineas_io.py`; dashboard idéntico).

### 4-dic-2026 10:40 — historial de jugadores solo con once + dudosos
Decisión del usuario: sin comprimir el archivo de `lineas.csv` (se sigue archivando); el historial por jugador se limita al once probable/oficial + dudosos (`sofascore_decod.py → filtrar_plantel`, −47 % de jugadores guardados en el 4-dic). Regla en `CLAUDE.md`.

## 4-dic-2026 10:50 · Balance de combos de UN partido con cuota ≥ 3
Nuevo `recoleccion/balance_bb3.py` → `registro/balance_bb3.json` (junta BB Boost 19-nov→3-dic, combos manuales 13–16-nov y misiones). 72 partidos: 19 se dieron (26,4 %, IC 17,6–37,6) frente a 19,6 % del precio; BB con precio real (50): ROI sin boost +40,6 % (IC −24 a +108), con boost +54,2 %; patas 60,6 % vs 58,4 % del precio; solo 13 partidos en la banda 3,0–4,9 (12 con cuota estimada). Hacen falta ≈ 200 partidos para confirmar. Detalle: `entregas/2026-12-04/1050_balance_combos_un_partido_cuota3.md`.

## 4-dic-2026 11:05 · Combos de un partido a ~2,7 (formato «cuota27») y rango de cuota por pata
Nuevo `recoleccion/rango_cuota_patas.py` → `registro/rango_cuota_patas.json` (89.078 líneas de equipo calificadas, 513 partidos): el único esquema simulado que no pierde es 3 patas de 1,35–1,50 con «cumple» en las tres (38,4 % de acierto frente a 35,5 % del precio; ROI +8,4 % al producto, +1,4 % con el precio al 90 %; IC del acierto 33,8–43,1 incluye el precio: pista, no prueba); más patas con cuotas menores y los tríos sin «cumple» pierden 12–22 %. Combos del día en `jornadas/2026-12-04/bb/bb_boost_resumen.json` con `formato: "cuota27"` (Bayern 2,70, PSG 2,64, Sporting 2,65, Farul 2,64 con reservas); `balance_bb.py` los salta (no son BB Boost) y `balance_bb3.py` los mide aparte (`agregados.cuota27`, desde 2,5). Precio real no leído (computador desconectado); sin onces oficiales.

## 4-dic-2026 11:45 · BB Boost Bologna–Roma y Alavés–Espanyol
Dos agentes `combinadas` armaron candidatas (≈ 4.600 combinaciones por partido) y el precio real se leyó con `mc-leg` a las 11:38. Roma: principal ambos marcan Sí + córners Más 9,5 + tarjetas Más 3,5 (real 5,90; alternativa con goles Más 2,5, 6,10); ninguna línea del partido cumple 7 de 10. Espanyol: principal tiros al arco Espanyol Más 2,5 + goles Espanyol Más 0,5 + tarjetas Alavés Más 2,5 + córners Menos 10,5 (real 5,80, 4 patas; p 12 % bajo el equilibrio 14,3 %); alternativa ambos marcan + córners Menos + tarjetas Alavés (5,50). Registrados en `bb_boost_resumen.json`. Onces oficiales y relectura pendientes.

## 4-dic-2026 20:45 · Balance del 4-dic (con boletos de Betano)
14 partidos calificados con Sofascore y contraste de Flashscore (191 de 192 datos de equipo iguales; atajadas Alavés 2 contra 3). Brujas–Beveren y Union–Westerlo sin estadísticas en Sofascore: equipo completado con Flashscore y jugadores solo por incidentes (357 líneas sin resultado); se corrigió una amarilla de Brujas que Sofascore no traía. Sencillas sugeridas 105 de 134 (78 %, ROI plano +6 %; «Más» 87 %, «Menos» 72 %). BB Boost Roma y Espanyol 0 de 2, los dos por una pata (BTTS 1-0; córners Menos 10,5 con 16). Formato cuota27: 3 de 4 (muestra mínima). Guion 45 de 69. Equipo: «cumple» 82,9 % contra 81,1 % del precio. Aviso de datos: «tarjeta» de jugador trae cuotas 15–30 desde el 22-nov (compatible con roja): verificar PTRC. Boletos leídos a las 20:30 con la sesión del usuario: 8 boletos (253–260), apostado $123.500, cobrado $96.925, neto −$26.575 (ROI −21,5 %); 4 de los 6 perdidos por una sola pata; acumulado 260 boletos +$326.035 (+7,2 %). Concentración: $34.000 atados a Bologna–Roma con más de un gol. Nuevos: `recoleccion/completar_resultados_flashscore.py`, `recoleccion/calificar_jugadores_incidentes_sofascore.py`; `calificar_bb.py` entiende «Ambos equipos marcan: Sí/No».


## 4-dic-2026 21:35 · Preparación del sábado 5-dic (45 partidos, solo mercados de partido)
Pedido del usuario (20:29): dividir el día en 00–08 / 08–16 / 16–24 (15 / 20 / 10 partidos), recolectar y analizar solo el partido (goles, resultado, córners, tarjetas, estadísticas), sin historial de jugadores. Recolección: Betano (una sola lectura 20:34–20:37) + Sofascore (10 + 10 partidos por equipo, tabla y qué se juega). Nuevo `recoleccion/sofascore_compacto.py` (decodifica la exportación compacta que se pasa por el chat) y arreglo de `sofascore_decod.py` para exportaciones sin alineación. Resultado: 11.091 líneas, 1.927 con «cumple»; 6 partidos «decisivos» (ronda de descenso K League, semifinal Liga MX y MLS, cuadrangulares de Colombia); córners con alerta del modelo en 8 partidos. Árbitros (ValueStats), previas de Flashscore, onces y segunda lectura de cuotas: pendientes (se declaran en `jornadas/2026-12-05/ESTADO.md`). Nota del usuario: las combinadas entre partidos del 4-dic que Claude envió se dieron pero no las apostó (aprendizaje a medir en el balance, no se cuentan como apuesta).

## 4-dic-2026 23:00 · Sábado 5-dic, versión final de la noche
Con el computador conectado: relectura de Betano (45/45, sin jugadores; líneas principales estables), árbitro anunciado en 33 y historial ValueStats en 31, previas humanas de Flashscore en 14, guion en los 45 (57 predicciones ≥ 1,35, `recoleccion/guion_base.py`), hándicap en `calificar_pronosticos.py`, enfoque/ESTADO/selección reescritos, informe.html regenerado (sin errores). Pendiente: onces oficiales y relectura ≈ 1 h antes de cada franja; 12 árbitros sin anunciar. Entrega: `entregas/2026-12-04/2300_sabado_5dic_completo.md`.

## 5-dic-2026 10:50 · Balance parcial de la mañana (franja 00:00–08:00)
15 partidos terminados (Sofascore), 2.489 líneas de equipo calificadas: banda 1,35–2,00 57,1 % contra 61,5 % del precio (ROI plano −6,8 %); con «cumple» 47 de 62 (75,8 %), sin «cumple» 55,1 %. Sugerencias: protección 62 de 85, sencilla 1,50–1,99 15 de 20; ASIA1 falló (Gwangju 0 goles); guion 20 de 35; previa Chelsea–Liverpool (ambos marcan 2T) falló. Boletos leídos a las 10:45 con la sesión del usuario: 3 resueltos de hoy (Chelsea–Liverpool 9,50 y 4,60 con las 6 patas falladas; combinada de 5 ≈11,78 cayó por 3 de 7), neto −$33.425; acumulado 263 boletos +$292.610 (ROI +6,4 %); 3 abiertos ($40.000). Sin jugadores en las líneas (selección solo partido). Pendiente: Wellington–Adelaide, Anyang/Jeju estadísticas, franjas 2 y 3, mini BB cuota27.

Actualización 11:05: Racing–Deportivo (1-2) y Slovacko–Jablonec (1-2) calificados; 17 partidos terminados: banda 1,35–2,00 57,8 % (519 de 898) contra 61,5 % del precio; con «cumple» 59 de 76 (77,6 %), sin «cumple» 55,6 %. Previa de Racing (ambos marcan) se dio.

## 5-dic-2026 18:47 · Balance con la tarde (40 de 45 partidos)
9.647 líneas de equipo resueltas: banda 1,35–2,00 59,6 % (2.631) contra 61,7 % del precio (ROI plano −3,5 %); con «cumple» 70,9 % (323) contra 66,1 % (+7,3 %), sin «cumple» 58,0 %. Filtro v1 (1,80–2,00 · cumple · colchón ≥ 10 %): 8 de 15, ROI +0,3 % (n minúsculo). Mini BB cuota ~2,7: 4 de 12 principales (precio ≈ 34 %); formato acumulado 7 de 16. Boletos: sencilla Monza–Como ganada (+$27.500), combinada de 3 y combinada de 4 BB perdidas; día −$33.425; acumulado 266 boletos, neto +$292.610, ROI +6,3 %. Pendientes: Bucaramanga–Millonarios y Cali–América (BB 19:00), New England–Columbus, Wellington–Adelaide, Cruz Azul–Toluca; sin releer Betano tras las 10:45.

Actualización 18:59 del balance del 5-dic: boletos leídos de Betano (Resueltas 21, Abiertas 1). Combinada de 3 de $75.000 ganada (+$233.574), sencilla de Como ganada; perdidos: sencilla Celta remates Menos 5,5, combinada de $25.000 (Napoli–Lecce BB), combinada de 3, 4 BB. Día: 9 boletos, $208.425 apostados, $348.574 cobrados, +$140.149. Acumulado 269 boletos, +$466.184, ROI +9,8 %. Abierto: BB Bucaramanga–Millonarios $33.574 @5,60.

## 6-dic-2026 01:20 · Balance final del 5-dic (45 de 45)
Cierre con los 5 partidos que faltaban (Buc–Mill 1-0, Cali–América 2-2, Cruz Azul–Toluca 2-0, New England–Columbus 2-1, Wellington–Adelaide 2-1; Sofascore contrastado con Flashscore) y completadas con Flashscore las estadísticas de Anyang–Gwangju, Jeju–Bucheon, Huachipato–Ñublense, Sportivo Ameliano–Libertad y Tokushima–Jubilo (11.093 líneas de equipo sin ninguna sin resultado). Líneas 1,35–2,00: 59,1 % (2.974) contra 61,7 % del precio (ROI plano −4,3 %); con «cumple» 68,8 % (352) contra 66,3 % (+3,9 %), sin «cumple» 57,9 % contra 61,1 %: separa 10,9 puntos pero sobre el precio solo +2,5. Filtro v1: 8 de 17, −$14.600 (primer día de la prueba hacia adelante); muestra 380 apuestas, 58,7 % contra 53,1 %, ROI +11,1 %. BB Boost: 0 de 3 combos (Buc–Mill, Cali–América); acumulado 57 partidos, 13 ganados (22,8 %) contra equilibrio 14,7 %, ROI con boost +51,7 % con intervalo −18 % a +124 %. Mini BB 4 de 12 principales; formato 7 de 16. Sugerencias sencillas 368 de 491 (75,0 %). Guion 92 de 137 (67 %). Pronósticos de Flashscore 3 de 14. Empates en papel 7 de 13. Boletos: 12, $281.999 apostados, $348.574 cobrados, neto +$66.575 (a las 18:59 iba +$140.149: los tres BB de Colombia, 270–272, perdieron −$73.574); acumulado 272 boletos, neto +$392.610, ROI +8,1 %. Conclusiones, límites y pendientes: `entregas/2026-12-06/0120_balance_5dic_final.md`.

## 6-dic-2026 23:50 · Balance completo del 6-dic (45 de 45)
11.570 líneas de equipo calificadas: 49,9 % contra 52,7 % del precio; calibración del modelo buena (≥0,85 → 91,6 %). Con «cumple» 81,1 % (84,2 % precio); cumple y cuota ≥1,40: 57,1 % contra 62,8 %; córners Más/Menos 40–41 % (lo peor), tarjetas Menos 83 %, goles Más 76 %. Estrategia 1 (filtro v1): 16 de 21 (76,2 % contra 54,1 %, ROI plano +40,4 %, n pequeño). Estrategia 2 BB Boost: 2 de 6 partidos (Tottenham–Arsenal 5,00 ✓, Once–Santa Fe ✓); acumulado 15 de 63 (23,8 %), ROI con boost +57 %, patas 61,1 % contra 58,5 % del precio. Mini BB cuota 3: 4 de 20 (37,3 % precio). Boletos leídos 14:20: neto +$100.000 en 5; los de la tarde/noche NO se leyeron (sin sesión de Betano). Chivas–Monterrey 1-1. Guion 66 de 121; previas Flashscore 3 de 16. Archivos: `jornadas/2026-12-06/balance/`.

## 7-dic-2026 20:10 · Balance del 7-dic (42 de 43; Mardin–Sariyer aplazado) y corrección del 6-dic
5.806 líneas de equipo: 49,0 % contra 52,8 % del precio; con «cumple» 82,4 % (85,1 % precio); córners con cumple 94,1 %, goles 77,3 % (precio 86,6 %). Jugadores: 12,9 % contra 26,6 % del precio y 22,4 % del modelo (sin contar tarjeta de jugador: la cuota leída desde el 22-nov no es la de «recibir tarjeta», falta corregir el extractor). Estrategia 1 (filtro v1): 5 de 10, ROI −5,5 %; desde el 5-dic 49 líneas, 61,2 % contra 53,7 %, ROI +14,9 % (IC −11,2 % a +41,0 %). Estrategia 2 BB Boost: 0 de 2 (Sevilla–Málaga y Fiorentina–Cagliari, ambos por una pata); acumulado 15 de 65 (23,1 %), ROI con boost +51,8 % con IC que cruza cero; córners Menos en BB 5 de 21. Boletos: 7-dic −$50.875 en 2; 6-dic corregido a +$80.875 en 12 boletos (se leyeron los 7 de la noche); los dos días +$30.000. Guion 16 de 26. Sin calificar: Mardin–Sariyer (aplazado), 8 partidos sin estadísticas de equipo y 5 sin tabla de jugadores (ver `entregas/2026-12-07/2010_balance_7dic.md`).

## 8-dic-2026 11:15 · Regla de líneas jugables (solo medias)
Pedido del usuario: no más cuartos (x,25/x,75) ni enteras que se repiten con una media; solo x,5 (y enteras sin media vecina). Módulo `recoleccion/lineas_jugables.py` aplicado en ficha, catálogo BB, dashboard y análisis; jornada 8-dic regenerada. Histórico: −30.304 filas al leer (−7,5 %); filtro v1 345 → 327 líneas. Entrega: `entregas/2026-12-08/1115_regla_lineas_jugables.md`.

## 2026-12-08 12:00 · Mini BB Viking–Feyenoord y Villarreal–Sabah
Cuota27 con onces oficiales (Sofascore 11:50) y precio real mc-leg 11:47. Villarreal–Sabah 2,67 (conjunto 8/10 y 8/10, p modelo 34,4 %); Viking–Feyenoord 2,42 (conjunto 5/10 y 5/10, p 34,8 %). Regla nueva: las alineaciones cuentan como parte del guion. Detalle: entregas/2026-12-08/1200_mini_bb_viking_villarreal.md

## 2026-12-08 17:15 · Mini BB de las dos finales (Cartagena–Envigado, Universitario–Alianza)
Cuota27 sin modelo ni ficha (solo Sofascore + Betano, una lectura 17:10–17:20, precio real mc-leg 17:15, once probable). Universitario–Alianza: 2T Más 0,5 + córners Más 7,5 + tarjetas Menos 7,5 = 3,25 real, conjunto 8 y 7 de 10 (las 3 cumplen; p prudente ≈45 % vs 30,8 % del precio, criterio propio). Cartagena–Envigado: 1T Menos 1,5 + córners Más 8,5 + 2T Más 0,5 = 2,65 real, conjunto 4 y 3 (floja; p ≈34 % vs 37,7 %). Para calificar en el balance: ambos se registran en `bb_boost_resumen.json` (`sin_modelo`). Detalle: `entregas/2026-12-08/1715_mini_bb_finales.md`.

## 2026-12-08 18:03 · Balance del 8-dic (parcial)
19 partidos calificados (9 Champions + 10 Sub-19 con solo goles/tarjetas); pendientes: Cartagena–Envigado, Universitario–Alianza, Millonarios–Cali, América–Bucaramanga. Boletos: Betano sin sesión; solo los 3 cupones del chat (n288 Villa–PSG BB @5,10, n289 Barça–City BB @5,60 $37.500, n290 combinada 5 bloques @14,88 $13.000), todos Perdidos por UNA pata (−$50.500 + stake de n288). Filtro v1: 5 de 19 (26 %). BB Boost 0 de 2; acumulado 15 de 67 (22,4 %), ROI con boost +47 %. Mini BB: Viking ✓✓, Villarreal principal ✗ / alternativa ✓. Equipo: calibrado, con cumple 81,5 % vs 41,1 % sin cumple. Jugador: modelo inflado 7–20 pts. Guion 21 de 41. Detalle: `entregas/2026-12-08/1803_balance_8dic.md`.

## 2026-12-08 19:45 · BB Boost Millonarios–Cali y América–Bucaramanga
Onces oficiales 19:30/19:36, precio real mc-leg 19:37. Principales: Millonarios 4 patas @5,30 (p 0,179); América 3 patas @5,60 (p sim 0,192, hándicaps sin modelo). Pendiente calificar en el balance siguiente.

## 2026-12-08 22:50 · Recolección etapa 1 de la jornada del 9-dic
40 partidos con Betano (14 Nivel A, 4 Nivel B, 16 Youth League, 6 ACL Two) + 2 Sub-19 solo datos. Una lectura de Betano (≈ 21:17–21:30), Sofascore principal (once probable), árbitros ValueStats 34 de 39, previas Flashscore 9 (Champions). Youth con muchos partidos sin estadísticas. Pendiente: onces oficiales, relectura de cuotas y análisis a fondo. Detalle: `jornadas/2026-12-09/ESTADO.md`.

## 2026-12-08 23:55 · Balance completo del 8-dic + mantenimiento de calificación 30-nov → 8-dic
Todo calificado con Flashscore (feeds df_st/df_su, tablas de jugadores pjTop, alineación + incidentes) y Sofascore: Grecia, Youth League, Chipre, Bulgaria, Rumanía, Polonia, Portugal 2, Segunda ES, Colombia y las dos finales; aplazados (Septemvri–Levski, Morton–Ayr, Mardin–Sariyer) = nula. Filtro v1: 438 apuestas, 57,8 % contra 53,2 %, ROI plano +9,2 % (IC −1,1 % a +18,8 %); 5–8 dic hacia adelante 50,7 % (n 73). BB Boost 15 de 69 (21,7 %), ROI con boost +42,5 %. cuota27 12 de 34. Corrección: `calificar_bb.py` califica «goles 2T» como total − 1T. Nuevos: `flashscore_feed_a_resultados.py`, `calificar_jugadores_lineup_incidentes.py`, `merge_jugadores_txt.py`. Regla fija nueva en CLAUDE.md y `estrategias/fuentes_por_liga.md`. Pendiente: Craiova–Dinamo (sin alineación), boletos fuera de los 3 cupones del chat, Youth del 9-dic con Flashscore.

## 2026-12-08 23:58 · Recolección 9-dic: Flashscore para Youth League y ACL Two
Se corrió `flashscore_extraer.js` en los 24 partidos de Youth League y ACL Two del 9-dic (10 s por partido, 3 en paralelo), nuevo `recoleccion/flashscore_ctx_a_jornada.py` (→ `jornadas/2026-12-09/flashscore/<clave>.json`) y se volvió a correr `correr_jornada.py`: ranking «no apto» 14 → 12. Detalle en `jornadas/2026-12-09/ESTADO.md`.

## 2026-12-09 10:30 · BB Boost Palmeiras–Toluca (Copa Intercontinental)
Pedido del usuario con la captura del Bet Builder Boost (mínimo 5,00 y 1,50 por pata, +25 %). Agentes córners, partido, goles-resultado y tarjetas; catálogo 09:55, 150 combos del modelo con precio real `mc-leg`, más 70 combos armados con las patas que respaldan los agentes. Ninguna línea ≥ 1,50 cumple el 7 de 10 en ambos; las patas sólidas «Más» se parecen y Betano baja el precio (< 5,00). Principal: córners Toluca Más 4,5 + tarjetas Palmeiras Más 1,5 + remates Palmeiras Menos 16,5, precio real 5,70, p modelo 18,8 %; alternativa con tiros al arco Toluca Más 4,5 (5,40). Onces probables; releer ≈ 11:00. Archivos: `jornadas/2026-12-09/bb/`, `agentes/palmeiras-toluca_*.md`, `entregas/2026-12-09/1030_bb_boost_palmeiras_toluca.md`.

## 2026-12-09 10:40 · Regla: «X de 10 conjunto» siempre en la respuesta de cualquier Bet Builder
Pedido del usuario (10:17): el conjunto faltó en el chat del BB Boost de Palmeiras–Toluca. Quedó en CLAUDE.md (6c del BB Boost) y `bb_ficha.py validar` exige `conjunto` desde la jornada del 9-dic.

## 2026-12-09 11:05 · BB Boost FINAL Palmeiras–Toluca con onces oficiales
Onces oficiales (Sofascore confirmed 10:50 + Flashscore): Toluca con un solo punta (Paulinho), 5-4-1/3-4-2-1, sin Angulo, Guzmán, Díaz ni Viñas; Palmeiras igual. Se relanzaron los 5 agentes con `onces_oficiales_1055.md` y se repreció con `mc-leg` (10:57). Principal: córners Más 8,5 + tarjetas totales Más 4,5 + Palmeiras Menos 1,5 goles, precio real 5,20, conjunto 3/10 · 2/8, p 18,0 % vs 16,0 % de equilibrio. Alternativa: remates Palmeiras Más 14,5 + tarjetas Toluca Más 2,5 + Palmeiras Menos 1,5, precio 6,60, conjunto 2/10 · 2/8. Ninguna pata cumple 7 de 10 en ambos equipos. Los combos del 10:30 quedaron en `bb/combos_probable_1030.json`.

## 2026-12-09 12:05 · Mini BB (cuota27) de la Champions, 8 partidos, sin Arsenal–Real Madrid
Pedido del usuario 11:45. Catálogo 11:46 (`bb/catalogo_ucl_1146.json`), precio real mc-leg 11:48, onces Sofascore 11:47 (`onces_ucl_1147.md`: confirmados solo Slovan–Shakhtar y Betis–Como). Precios reales 2,27–2,72; en todos la p del modelo (30–39 %) queda por debajo de 1/precio (37–44 %): sin ventaja demostrada. Registrados en `bb/bb_boost_resumen.json` (formato cuota27) antes de enviarse. Pendiente: releer onces oficiales ≈ 14:00 para los de las 15:00 y calificar en el balance.

## 2026-12-09 14:15 · BB Boost Arsenal–Real Madrid con once oficial
Once oficial (Sofascore confirmed 13:53): Vinícius y Rüdiger en la banca. 5 agentes + precio real mc-leg 14:00 (24 combos). Principal: tarjetas Más 3,5 + fueras totales Más 3,5 + saques de meta totales Más 13,5, precio 5,20, conjunto 3/9·5/10, p 17,7 % vs equilibrio 16,0 %. Alternativa 5,60 (SOT Arsenal Menos 5,5). Registrado en `bb/bb_boost_resumen.json` antes de enviarse.

## 2026-12-09 17:50 · BB Boost Nacional–Caldas vs Santa Fe–Medellín (Mejora Diaria Primera A, 19:30)
Catálogo 17:20, mc-leg 17:25, onces probables 17:33 (sin oficial: el navegador se desconectó). 5 agentes + 2 críticos de combinadas, ~270 combos con precio real. Principal Nacional N9 (córners Más 8,5 + hándicap córners Caldas +2,5 + goles Menos 2,5; precio 5,30; 2 de 3 patas cumplen); SFM S2 solo opcional (5,00 justo, 1 de 3 patas cumple). Boost a Nacional–Caldas.

## 2026-12-09 21:55 · Balance del 9-dic (40 partidos)
Resultados con Sofascore (42 partidos) + Flashscore (21: Youth League, Palmeiras–Toluca, Castellón–Eibar, Andorra–Mallorca; tablas de jugador de esos 3, control de remates OK). Líneas de equipo 5.593 y de jugador 10.972 calificadas (3.189 nulas). Filtro v1: 21 apuestas, 11 ganadas, −$5.600; acumulado 459, 57,5 % contra 53,1 %, ROI +8,6 % (IC −1,6 % a +18,1 %); hacia adelante 5–9 dic: 94 apuestas, 51,1 %, ROI −4,4 % (IC −24 % a +16,7 %). BB Boost 0 de 4 (Nacional–Caldas y Santa Fe–Medellín cayeron por el hándicap de córners que no cumplía); acumulado 15 de 72 (20,8 %), ROI con boost +34,5 % (IC −22 % a +99 %). Mini BB Champions: 7 de 8 partidos con algún ganador. Bug corregido en `calificar_bb.py` (equipos con palabra común, «Independiente»). Boletos del usuario sin leer (sin sesión en Betano). Archivos: `jornadas/2026-12-09/balance/`, `entregas/2026-12-09/2155_balance_9dic.md`.

## 2026-12-09 22:45 · Recolección etapa 1 del 10-dic y selección
Betano 40 partidos (una lectura 21:55), Sofascore 40/40 (10/10 por equipo; historial por jugador solo once probable + dudosos), tablas UEL/UECL, 36 previas humanas de Flashscore, 36 árbitros (30 con historial en ValueStats, 6 solo ficha corta de Sofascore). Pipeline corrido (31 aptos en `ranking.md`, 40 guiones). Selección: 16 a fondo (puntos: reg 0–4 + contexto 0–3 + liga 0–2 + precio 0 por una sola lectura), 15 reserva, 9 sin análisis a fondo. Sin análisis de líneas todavía; pendientes: onces oficiales, relectura de cuotas, Flashscore de estadísticas faltantes. `registro/lineas.csv` pasó de 86 a 28 MB al archivar 26-nov→4-dic.

## 2026-12-10 11:35 · Mini BB de los 18 partidos de las 12:45 (un solo documento)
Pedido del usuario 11:10. 6 agentes `combinadas` (3 partidos c/u) sobre `bb/cand3_<clave>.json` (patas con cumple, precio real mc-leg 11:13) + fichas, contexto, árbitro y once probable de Sofascore. 17 combos registrados en `bb_boost_resumen.json` (todos calidad media/floja; ninguno «buena» sobre el precio salvo Getafe con reservas); Brann–Braga no se arma (1 pata cumple). Correcciones: árbitro de Rennes–Dinamo era otra persona (ValueStats 36794); bug de nombres en `cuota3_candidatos.py` dejó a Iberia sin tríos (precio real leído a las 11:30: 2,90). Generador nuevo: `recoleccion/mini_bb_documento.py`; registro: `recoleccion/registrar_mini_bb_agentes.py`. Pendiente: releer onces oficiales ≈11:45.

## 2026-12-10 11:58 · Mini BB 12:45: relectura con onces OFICIALES
Sofascore `confirmed` a las ≈11:48 (17 de 18; Getafe ≈11:55): los probables del 9-dic estaban desactualizados (Ararat 7 cambios, Lugano 6, Kuopio 6, Riga 6/Atalanta 5, Dinamo 5, Palace 5…). Los 6 agentes reevaluaron cada pata; cambiaron de trío Iberia, Lincoln, Celje y Getafe (precio real ya leído en cand3); Ararat–NEC bajó a floja. Archivo: `jornadas/2026-12-10/onces_oficiales_1150.md`. Lección: leer los onces oficiales ANTES de armar (Sofascore los publica ≈1 h antes, a veces antes) y pasarlos a los agentes desde el inicio.

## 2026-12-10 15:30 · Balance 8–10 dic (boletos de Betano + 22 partidos terminados del 10)
Leídos 17 boletos resueltos (2 ganados: +$82.043 y +$13.850) y 3 abiertos ($70.000) de Betano; neto cerrado 8–10 dic −$242.500; historial 304 boletos, neto +$162.610 (ROI +2,9 %). Líneas de los 22 partidos terminados calificadas (equipo: «cumple» 74,3 % contra 43,2 %; jugador: modelo inflado 17–19 pts). Mini BB cuota27 de 12:45: 6 de 18 (33 %). BB Boost: ROI con boost +34,2 % (de +57 % el 6-dic). Pendientes: partidos de las 15:00, Cruz Azul–Chivas y los 3 boletos abiertos. Arreglos: `calificar_bb.py` entiende «al arco»/«saques meta»; `calificar_pronosticos.py` ya no falla con ámbito desconocido. Detalle: `jornadas/2026-12-10/balance/`.

## 2026-12-10 17:45 · Balance de los partidos de las 15:00 (39 de 40 partidos del día) y boletos 8–10 dic
17 partidos de las 15:00 calificados con Sofascore (equipo 9.770 líneas, jugador 21.770 resueltas; sin resultado solo Cruz Azul–Chivas, 21:00). Boletos: las 3 abiertas de las 14:55 perdieron (Leverkusen BB cayó por una pata: faltas Besiktas 10; Milan BB por dos; combinada de 13 por 5 patas) y apareció la combinada de 4 de $17.500, también perdida. 10-dic: 0 de 7, −$117.500; 8–10 dic: 21 boletos, 2 ganados, −$330.000; historial 308 boletos, neto +$75.110 (ROI +1,3 %). BB Boost: 75 partidos, ROI con boost +30,5 % (de +57 % el 6-dic). Mini BB de 2 patas (15:00): 7 de 15; mini cuota27 (12:45): 6 de 18. Nuevo `recoleccion/calificar_mini2.py`; `boletos_8_10dic.py` con los n305–308. Detalle: `jornadas/2026-12-10/balance/`.

## 2026-12-11 18:05 · Balance del 11-dic (14 de 15 partidos; boletos de Betano sin leer)
Resultados de 14 partidos con Sofascore (control de remates por jugador OK en 28 equipos; crudo en `jornadas/2026-12-11/resultados/sofa_resultados_crudo.json`, sha1 6cb9b5a5…). Equipo 3.399 líneas (50,0 %; «cumple» 82,9 % contra 84,7 % que pedía el precio), jugador 6.438 resueltas (13,4 %, modelo inflado 6–20 pts). BB Boost 0 de 2 (Elche por 2 patas, Udinese por una: Udinese marcó 2); 0 de 14 desde el 7-dic, ROI con boost +27,5 % (IC −30 % a +88 %). Mini BB cuota27 1 de 8 (Hamburgo–Schalke). Filtro v1: 6 líneas, 2 ganadas; desde el 6-dic ≈151 líneas, 47,7 %, ROI plano ≈ −10,8 % (umbral n ≥ 150 de la regla del 5-dic). Pendiente: boletos del usuario (Betano sin sesión en el navegador integrado y Chrome desconectado), Auckland–Sydney (629 líneas), sin guion escrito. `calificar_bb.py` no entiende patas de jugador ni «ambos con 2+ tarjetas»: se completaron a mano (Agoumé 6 entradas, Masini 5 faltas). Detalle: `jornadas/2026-12-11/balance/`.

## 2026-12-11 20:30 · Selección y recolección del sábado 12-dic (47 partidos)
Pool de 78 partidos con ≥ 300 mercados en Betano (de 714 del día) → 47 elegidos (8 en 00–08, 36 en 08–16, 3 en 16–24; niveles A 38 · B 8 · C 1). Betano una sola lectura 18:24–18:26; Sofascore equipo + historial por jugador (once probable + dudosos, 1.132 jugadores), tablas de 22 torneos, ValueStats 52 árbitros (14 partidos seleccionados sin árbitro anunciado), 18 previas humanas de Flashscore. Notas de contexto con `recoleccion/notas_sofascore.py` (nuevo: solo hechos leídos). Modelo y registro: 45.144 líneas. Límites: onces probables, sin CLV, sin Flashscore de contraste. Detalle: `entregas/2026-12-11/2030_seleccion_y_recoleccion_12dic.md`.

## 2026-12-11 19:55 — Mini BB del turno hasta las 8 am (12-dic)
9 partidos (Auckland–Sydney de la jornada 11-dic + 8 de la franja 1 del sábado), un agente por partido, precio real `mc-leg` leído 19:45 Bogotá (una sola lectura), onces solo PROBABLES. Calidad: 8 «media» (una con «precio bajo»: Stoke) y 1 «floja» (Erzurum). Central Coast y Erzurum no tenían tríos con cumple ≥7 en ambos equipos (se relajó a 6). Registrados en `bb_boost_resumen.json` (`formato: cuota27`) de 2026-12-11 (Auckland) y 2026-12-12 (8); `bb_ficha.py validar` completo. Entrega: `entregas/2026-12-11/1955_mini_bb_turno_madrugada_12dic.md/.html`. Pendiente: releer onces oficiales y precio ≈1 h antes de cada partido.

## 2026-12-12 01:50 · Relevo de la 1 a.m. del sábado 12-dic
Betano releído 01:03 (46 de 47; Central Coast ya había empezado). Onces 47/47: 1 oficial, 44 probables de Sofascore y 2 de Flashscore. Árbitros 45/47 (faltan Neom–Al-Taawoun y Al-Nassr–Al-Shabab). Precio real de 7 mini BB releído 01:29 (cambios pequeños; corregida la fecha de lectura original a 11-dic). Movimiento principal: Rosario Central 4,15 → 2,85 en la final del Clausura (sede neutral; causa no encontrada). Al-Nassr pasa a las 11:00. 43.769 líneas en `registro/lineas.csv`; pruebas del dashboard superadas. Detalle: `entregas/2026-12-12/0150_relevo_1am_cuotas_onces_arbitros_12dic.md`.

## 12-dic 08:30 · Mini BB cuota27 de 9:00–15:00 (2 documentos)
Pedido del usuario 08:00: mini BB de todos los partidos de 8 am a 4 pm, en dos documentos (8 am–12 m y 12 m–4 pm), solo con lo del Dash de la 1 a.m. Sin releer Betano: precio = producto de cuotas (estimado; no hay `mc-leg`). Candidatos con `recoleccion/cuota3_offline.py` (lee `registro/lineas.csv`: cuota, esperado, colchón, X de 10, directos, p modelo, EV; trío = 3 familias con «cumple»), 9 agentes `combinadas` (`agentes/<clave>_mini_bb3o.json/.md`), documento con `recoleccion/mini_bb3o_documento.py`, registro con `recoleccion/registrar_mini_bb3o.py` (35 combos cuota27 en `bb_boost_resumen.json`, `precio_estimado: true`). Palmeiras–Sundowns «no se arma» (2 patas con cumple). Reglas del usuario (10-dic) aplicadas: calidad por contexto + regularidad (no por 1/precio), esperado/colchón/p/EV en cada línea, sin columna «efecto del once».

## 12-dic 10:30 · BB Boost Manchester City–Chelsea (solo Dash)
Pedido del usuario 10:17 (captura del BB Boost «Mejora Diaria» Premier League: ≥ 1 partido, total 5,00, pata mínima 1,50). Sin releer Betano: el precio real `mc-leg` no se leyó (el producto de cuotas es un techo). Candidatos con `recoleccion/bbboost_offline.py` (líneas de `registro/lineas.csv`; solo patas de equipo; principales = todas las patas «cumple»; máximo una pata remates/tiros al arco Menos) → `bb/candbb_<clave>.json`; 22 combos con todas las patas «cumple» y producto ≥ 5,00. Agentes `partido`, `goles-resultado`, `tarjetas`, `corners`, `jugadores` (`agentes/manchester-city-chelsea-fc_bbboost_*.md`). Elegido A (tiros al arco City Menos 6,5 + tiros al arco Chelsea Más 3,5 + goles City Menos 2,5; 5,49; X de 10 conjunto City 5 · Chelsea 8; p modelo 0,203), B (remates 16,5 en vez de tiros al arco City), C (remates 15,5, 6,43), D (variante con tarjetas, una pata sin cumple). Registrado como formato `bbboost_offline` en `bb_boost_resumen.json` (clave `…__bbboost`, no entra en `balance_bb.py` hasta tener precio real). Documento: `recoleccion/bbboost_offline_documento.py`.
## 2026-12-12 15:00 · BB Boost Rosario Central–River (final del Clausura, 17:00 Bogotá)
Pedido 14:33. 216 combos con precio real mc-leg (14:35–14:40); solo 15 de los 130 primeros y 71 de 86 combos de las 8 patas sólidas llegan a ≥ 5,00. Principal: tiros al arco Más 7,5 + córners Más 8,5 + tarjetas Menos 7,5 + Central Menos 3,5 a 5,70 (conjunto 5·4, p modelo 0,135, EV con boost −7 %). Once probable; releer ≈ 16:00. Detalle: `entregas/2026-12-12/1500_bb_boost_rosario_central_river.md`.

## 2026-12-12 21:20 · Selección y recolección del domingo 13-dic (etapa 1)
Pedido 19:07. 48 partidos de un pool de 101 (31 A, 14 B, 3 C; franjas 6/41/1). Betano 48/48 (lectura 12-dic ≈ 19:10, una sola; la prelectura del 11-dic quedó en `betano_previo/`), Sofascore 48/48 con historial de 10 partidos (1.147 jugadores, filtro once + dudosos; 3 partidos sin once publicado guardan plantilla), once probable 48/48 (3 de Flashscore), árbitros 44/48 (faltan Voluntari–Dinamo, Rapid–UTA, Chivas–Cruz Azul y Sigma Olomouc–Slovácko), 19 previas humanas releídas. Corregidos dos emparejamientos del 11-dic que habían caído en partidos juveniles (Hoffenheim–Bayern y Parma–Fiorentina). `notas_sofascore.py` ya no escribe fechas fijas en `fuentes`. Pendiente: relevo de cuotas y onces oficiales ≈ 1 h antes de cada partido. Detalle: `entregas/2026-12-12/2120_seleccion_y_recoleccion_13dic.md`.

## 2026-12-12 21:45 · Balance del sábado 12-dic (46 de 47 partidos; boletos de Betano sin leer)
Resultados de 46 partidos con Sofascore (crudo en `jornadas/2026-12-12/resultados/sofa_resultados_crudo.json`, sha1 c2f5b3b2…, control de remates por jugador 92 de 92 OK). Equipo 11.868 líneas resueltas (49,8 %; «cumple» 81,6 % contra 83,0 % del precio), jugador 21.918 resueltas (13,0 %, modelo inflado 6–20 pts; tarjeta de jugador al revés: real 13 % contra 4 % del modelo). BB Boost: Rosario Central–River (0-0, River por penales) se dio el principal a 5,70 y sus 6 alternativas; City–Chelsea (BB solo Dash, sin precio real) cayó en 4 de 4. Acumulado BB 78 partidos, 16 ganados (20,5 %), ROI con boost +34,5 % (IC −22 % a +96 %). Mini BB cuota27 19 de 43 (patas 97 de 129; 17 de 24 caídos por una sola pata). Filtro v1: 40 líneas, 24 ganadas, +$49.400; desde el 6-dic 191 líneas, 50,3 % contra 53,2 %, ROI plano −5,9 % (IC −21 % a +9,6 %). Guion 90 de 134 (67 %). Previas de Flashscore 8 de 18 (calificadas a mano con marcador y descanso), noticias 2 de 2. Pendiente: boletos del usuario (Betano sin sesión en el navegador integrado y Chrome desconectado) y Vancouver–St. Louis City (706 líneas, 21:00). `calificar_bb.py` no entiende «equipo tarjetas Menos» ni «goles equipo» ni el formato de patas del BB Dash: se completaron a mano (Rosario 7 combos, City–Chelsea 4). Detalle: `jornadas/2026-12-12/balance/`.

## 2026-12-13 21:00 · Balance del domingo 13-dic (46 de 48 partidos; jugadores en 28; boletos de Betano sin leer)
Pedido del usuario 17:47 (balance normal de todo lo del dashboard, registrado en el repo). Resultados de 46 partidos con Flashscore edición EN leído con el navegador (Sofascore bloqueado desde la nube): stats de equipo del partido y del 1T, incidentes y, en 28 partidos, Player stats por jugador (crudo por partido en `jornadas/2026-12-13/resultados/`). Equipo 10.441 líneas calificadas («cumple» 78,3 % en 1.997 contra 80,4 % del precio), jugador 16.715 (5.105 nulas por no jugar; «cumple» 65,2 % en 227 contra 62,3 %; sin «cumple» 12 %, el modelo sobrestima las props de escalón alto). Boletos: la combinada de 4 @8,11 de $65.000 (captura del usuario) cayó por UNA pata, Soulé 1 remate de 2; las otras seis entraron. Los BB de Palace–United (4 versiones), Napoli–Milan (2) y la combinada @7,36 cayeron, casi siempre por una pata y por una unidad (tarjetas 3 de 4, córners 8 de 9, Bruno 2 de 3, córners Ajax 7 de 9; Zvonarek 0 remates). Pendiente: Guadalajara–Cruz Azul (no había terminado), Jablonec–Bohemios (no figura el 13-dic en Flashscore, probablemente aplazado) y las líneas de jugador de 18 partidos (el lector se quedó sin cupo). Cambio en el generador: `calificar_jugadores.py` acepta «-» = dato no leído (esa línea queda sin calificar en vez de darse por 0). Archivos: `jornadas/2026-12-13/balance/` y `entregas/2026-12-13/2100_balance_13dic.md`.

## 2026-12-13 22:55 · Recolección del lunes 14-dic (14 partidos de Favoritos; sin Betano)
Pedido del usuario 22:22 (recolectar los 14 partidos de sus Favoritos de Flashscore para el lunes). Desde la nube Betano da «Access restricted», Sofascore 403 y ValueStats no abre; el Chrome del usuario no estaba conectado. Se armó `jornadas/2026-12-14/`: forma de los últimos 10 de los 28 equipos (caché Sofascore del repo + `resultados/` + 20 partidos nuevos leídos en flashscore.mobi; Kifisia y Teplice completados con 5 partidos cada uno tomados de la caché de sus rivales), h2h sin estadísticas, árbitro/estadio/once probable/bajas de flashscore.com (árbitro 12 de 14, once 11 de 14), historial de árbitro de lecturas previas del repo (7 de 12) y 5 previas de Flashscore. Sin cuotas no se corrió `correr_jornada.py`: 0 líneas en `registro/lineas.csv` para el 14-dic. Falta leer Betano desde el PC del usuario, Sofascore (tabla y jugadores) y correr la jornada. Detalle en `jornadas/2026-12-14/ESTADO.md`. No se apostó.

## 2026-12-13 23:30 · Líneas sin cuota del 14-dic
Pedido del usuario 23:16 (recoger las líneas sin las cuotas). Nuevo `recoleccion/lineas_sin_cuota.py`: rejilla de líneas estándar de equipo alrededor del esperado, evaluada con `ficha.py` sobre la forma de `jornadas/2026-12-14/flashscore/`. 3.396 líneas en 14 partidos, 431 «cumplen»; p = frecuencia de la ficha y cuota justa = 1/p, sin EV ni modelo. Agregadas a `registro/lineas.csv` con cuota vacía y la marca «sin cuota (Betano no leído)». Si luego se lee Betano, `correr_jornada.py` reemplaza esas filas. No se apostó.

## 2026-12-14 00:55 · Cuotas de otras casas para el 14-dic
Pedido del usuario 23:32 (conseguir cuotas de cualquier otra casa que se pueda ver). Leídas en el navegador, sin cuenta: Oddschecker (24 casas del Reino Unido; goles, córners, tarjetas, remates al arco) en 12 partidos y Over/Under de goles de Flashscore (casas de EE. UU.) en los 14. Copia en bruto en `jornadas/2026-12-14/cuotas_otras_casas/`. Nuevo `recoleccion/cuotas_otras_casas.py`: cruza con las líneas sin cuota, toma la mejor cuota y la mediana, p_mercado sin margen y EV con la p de la ficha. 696 líneas con cuota; 124 de las 431 que cumplen; 65 con EV+ (47 también a la mediana). Actualizadas esas 696 filas de `registro/lineas.csv`. No se apostó nada.


## 2026-12-14 11:45 · Mini Bet Builder del 14-dic con precio real de Betano
Pedido del usuario 11:22 (mini BB de todos los partidos de hoy, con Betano abierto en su Chrome). Betano leído en su Chrome 11:25–11:32 (13 de 14; Al Sadd no está): solo líneas Más/Menos de equipo y partido completo; resultado, ambos y jugadores no se pasaron. `correr_jornada.py` corrido (13 fichas, 1.556 líneas; reemplazaron las filas sin cuota y de otras casas del 14-dic en `registro/lineas.csv`). `armar_entrada.py` acepta alineaciones solo con nombre. Nuevo `recoleccion/registrar_mini_bb_betano.py` (spec → `bb_boost_resumen.json` con precio real mc-leg, conjunto, p modelo y calidad automática). 13 principales + 6 alternativas. Según el modelo solo Lokomotiva–Dinamo (1,70; p 0,63) y Teplice–Sparta (2,95; p 0,34) llegan al precio justo; Betano paga la combinada del mismo partido 10–15 % por debajo del producto. Juventus–Monza y Benfica–Braga flojas (conjunto 3 de 10 y 3 de 9). Detalle: `entregas/2026-12-14/1145_mini_bb_betano.md`. No se apostó.

## 2026-12-14 11:55 · Mini BB del 14-dic explicados pata por pata
Pedido del usuario 11:39. Nuevo `recoleccion/mini_bb_explicado.py`: por pata, los valores de los últimos 10 de cada equipo con ✓/✗ y rival, y en qué partidos se dieron todas las patas juntas (y cuál falló). Enviado en el chat en tres mensajes (12:00; 12:30–13:00; tarde). Entrega `entregas/2026-12-14/1155_mini_bb_explicados.md`. No se apostó.

## 2026-12-14 13:55 · BB Boost Hull City – Tottenham
Pedido del usuario 13:45 (Mejora Diaria 25 % Premier League, total ≥ 5,00 y cada pata ≥ 1,50). Catálogo Bet Builder y precio real mc-leg leídos en su Chrome a las 13:53; 1.252 combinaciones de 3 y 4 patas probadas con precio real. Principal 5,60 (saques de meta total Menos 15,5, saques de Tottenham Menos 6,5, tarjetas Más 3,5, remates totales Más 23,5; conjunto 3/10 y 2/10; modelo 14,9 % contra 14,8 % con boost). Alternativa 5,30 (remates de Tottenham Más 12,5, al arco total Más 7,5, remates totales Más 23,5, goles de Tottenham Menos 1,5; conjunto 4/10 y 0/10; modelo 19,7 % contra 15,7 %). Registrado como `hull-city-tottenham-hotspur__bbboost` (formato bb_boost) en `bb/bb_boost_resumen.json`. Enviado en el chat antes del partido. 14:05: revisada la combinada de Esteven de 6,70 con 4+ atajadas de Tzolakis (juntas 2/10 y 1/10, modelo ≈ 10–14 % contra 14,9 %); se le recomendó la principal. No se apostó.

## 2026-12-15 04:50 · Recolección de los 10 Favoritos del 15-dic
Pedido del usuario 04:01: solo recolección completa (cuotas, estadísticas, árbitros, onces, contexto, guion, líneas), sin análisis. Betano (10/10) 04:04; Flashscore feeds, Sofascore y ValueStats 04:09–04:30; páginas y previas de Flashscore 04:25–04:40; ESPN probado (sin rosters ni árbitros). `correr_jornada.py` corrido (4.865 líneas, 268 con «cumple»); `guion_base.py` en 10 partidos; `sugerencias.csv` no se tocó. Hallazgos: América–Once Caldas es la IDA de la final de Copa Colombia; los 4 partidos de Copa del Rey sin Barcelona no traen mercados de tarjetas, remates ni jugadores en Betano; árbitro de Bologna–Palermo en conflicto (Arena vs Garofalo). Detalle: `jornadas/2026-12-15/ESTADO.md`, `entregas/2026-12-15/0450_recoleccion_15dic.md`.

## 2026-12-15 04:55 · Filtro mini BB
Pedido del usuario 04:42/04:45: un filtro que saque las patas de los mini BB (cuota ≈ 1,30–1,60 con regularidad y contexto). `recoleccion/filtro_bb.py` (hoy + backtest) y página «Filtro mini BB» del dashboard. Backtest en 20.662 patas calificadas: el filtro completo acierta 67,8 % contra 68,2 % del precio (ROI plano −4,5 %): ordena, no supera al precio; bolsillos pequeños en tarjetas, saques de meta y banda 1,40–1,50. 15-dic: 1 candidato de 10 (Man City–Bradford, 5 familias). Entrega: `entregas/2026-12-15/0455_filtro_mini_bb.md`.

## 2026-12-15 19:25 · BB Boost América–Once Caldas
Pedido del usuario 19:11: análisis a fondo del partido con BB Boost. Once oficial, árbitro Ortiz J. (ValueStats 6,2 amarillas últimos 20) y precio real mc-leg leídos 19:12–19:17. Principal 3 patas 5,10 (Goles Menos 2,5 + Once o empate + Córners Más 9,5; conjunto 1 y 2 de 10, EV con boost +11 %) y alternativa 4 patas 7,50. Ninguna combinación ≥ 5,00 tiene buena regularidad conjunta. `bb_conjunto.py` ahora acepta `resultado` (1/X/2/1X/X2/12) y `ambos` (si/no). Entrega: `entregas/2026-12-15/1925_bb_boost_america_once_caldas.md`.

## 2026-12-15 22:30 · Balance 13–15 dic (sin plata) y calificación de todo el registro
Pedido del usuario 21:50: mantenimiento general, calificar todo lo pendiente desde el comienzo, sin balance de plata. Sofascore (54 partidos) + Flashscore/ČTK de respaldo; 568.913 líneas con resultado (0 vacías); Jablonec–Bohemians aplazado (791 líneas nula); Craiova–Dinamo sin asistencias en la fuente (nula). Filtro v1 después del 5-dic: 265 líneas, 50,9 % contra 53,2 % del precio (−2,3 pts): la ventaja de la muestra no se sostuvo; BB después del 5-dic 3 de 24. Detalle: `entregas/2026-12-15/2230_balance_13-15dic_sin_plata.md`, `jornadas/2026-12-15/balance/balance.html`.

## 2026-12-15 22:50 · Selección y recolección del 16-dic (etapa 1)
Pedido del usuario 22:20: selección de partidos y recolección de datos para mañana. Calendario de Betano (193 eventos) → 32 con ≥ 150 mercados → 13 a fondo (7 con mercados de jugador de estadística y 6 de copa/final con goles, córners, tarjetas y goleador). Betano 22:21–22:24 (una lectura), Flashscore y Sofascore 13/13 con 10/10, ValueStats 9/13 árbitros, onces probables, tablas y previas (1 humana: PSG–Sundowns Sundowns +2). Guion de los 13 con cuota ≥ 1,35; `correr_jornada.py` y `filtro_bb.py hoy` corridos (2 candidatos: Napoli–Fiorentina, Al-Fateh–Al-Kholood). Sin análisis con agentes ni combinadas. Pendiente: onces oficiales, árbitros de 4 partidos, releer cuotas ≈ 1 h antes, 19 candidatos no recolectados (incl. Champions femenina ×9). Entrega: `entregas/2026-12-15/2250_seleccion_y_recoleccion_16dic.md`.

## 2026-12-16 04:11 · Recolección de la Champions femenina (etapa 1)
Pedido del usuario 03:45. 9 partidos de la jornada 6 de la fase de liga recolectados (Betano ≈ 03:47; Flashscore y Sofascore 10/10; árbitras ValueStats 8/9, Pesu sin datos; tabla; historial de goleadoras de 18 equipos con hash verificado). Selección rehecha con 22 partidos (A 9 · B 6 · C 7). Sin onces ni previas. Detalle: `entregas/2026-12-16/0411_champions_femenina_recoleccion_16dic.md`.

## 2026-12-16 14:20 · BB Boost Liverpool–Bournemouth
Pedido del usuario 14:09. Once oficial (Sofascore 14:10), catálogo BB 14:09 y mc-leg 14:16; 5 agentes por mercado; ≈ 50 combinaciones con precio real. Principal: goles Menos 3,5 + remates Bournemouth Más 11,5 + fueras Liverpool Más 1,5, precio 5,50, p modelo 16,6 %, X de 10 conjunto 4 y 3. Detalle: `entregas/2026-12-16/1420_bb_boost_liverpool_bournemouth.md`.

## 2026-12-16 14:35 · Mini BB Palace y Napoli + BB Boost Champions femenina
Pedido del usuario 14:19. Onces oficiales 14:20, catálogos 14:20, mc-leg 14:24/14:29. Mini BB Palace 2,87 (conjunto 8 y 6) y Napoli 2,82 (6 y 7); BB Boost City F–Austria F 5,00 justo (córners Menos 11,5 + tarjetas City Más 0,5 + goles City Menos 3,5; conjunto 6 y 3; p modelo 20,2 %). Detalle: `entregas/2026-12-16/1435_mini_bb_palace_napoli_y_bb_champions_femenina.md`.

## 2026-12-17 13:00 · Recolección de 29 partidos
Pedido del usuario 11:29. Betano 11:33–11:35 (una lectura), Sofascore 29/29, Flashscore 29/29, ValueStats 28/28, previas Flashscore 19. Conference League última fecha (18), Copa del Rey (4), EFL Cup, Taça, Crewe, Kongsvinger, Excelsior, Wisla. Límites: Excelsior casi sin estadísticas (9 de 10 sin datos en Sofascore y Flashscore; ESPN solo cubre su copa), BB Boost no identificable en la API de Betano, onces oficiales y relectura de cuotas pendientes, sin guion. Detalle: `entregas/2026-12-17/1300_recoleccion_17dic.md` y `jornadas/2026-12-17/ESTADO.md`.

## 2026-12-17 14:10 · Mini BB Conference/Copa/EFL/Taça
22 mini BB (formato cuota27) a pedido del usuario; precios reales mc-leg (catálogo 13:35, precios 13:40–13:44); onces oficiales leídos 13:52 y 14:00 (`jornadas/2026-12-17/onces_oficiales_1400.md`). Calidad: buena (Atalanta, Braga, Pafos, Estrella Roja), media la mayoría, media-floja Leiria–Porto, Benfica–Tondela, Escaldes–Aarhus. EV por p del modelo negativo en casi todos (−0,2 % a −26 %): el precio ya descuenta lo que ve la ficha. Partido BB Boost pendiente de indicar por el usuario.

## 2026-12-17 14:45 · BB Boost Panathinaikos–Brighton
Elegido por el usuario (14:32). Combo principal 4 patas, precio real 5,30 (cada pata ≥ 1,50), las 4 «cumplen» 7 de 10; conjunto 5/10 y 5/10; p modelo 18 %, EV sin boost −5 %. Alternativa con tarjetas total Más 3,5 (5,00 justo). Once oficial de Brighton rotado. Sin patas de jugador.

## 2026-12-17 19:45 · Balance 16 y 17-dic (sin plata)
51 partidos calificados (Sofascore + Flashscore; Leiria–Porto completado con Flashscore; prórroga de Andorra–Tenerife y Cádiz–Gijón recalculada a los 90). 8.220 líneas de equipo y 14.356 de jugador calificadas, 0 sin resultado (6.401 nulas = no jugó). BB Boost: Panathinaikos–Brighton (córners Brighton 6), Liverpool–Bournemouth (6 goles) y City F–Austria F (0 puntos de tarjetas City) cayeron cada uno por una pata; acumulado 84 partidos, 16 ganados (19,0 %), ROI con boost +24,4 % (IC cruza 0). Mini BB 17-dic 6 de 22 (27 % frente a 34,6 % del precio); «cuota27» acumulado 130 partidos 36,2 % frente a 36,5 %, ROI −0,2 %. «Cumple» no supera al precio (77,9 % frente a 81,6 %); modelo de jugador inflado 8–14 puntos. Detalle: `entregas/2026-12-17/1945_balance_17dic.md`, `jornadas/2026-12-17/balance/`.

## 2026-12-17 23:35 · Selección y recolección del 18-dic
Pedido del usuario 22:45 (sin criterio de partidos). Calendario de Betano (241 partidos) → mercados de los 34 con ≥ 200 → 16 con goles + córners + tarjetas. Betano 22:51 (una lectura), Sofascore 16/16, Flashscore 16/16, ValueStats 12/12 anunciados (4 sin árbitro anunciado), 3 previas humanas, notas de contexto con tabla de Sofascore, fichas, ranking, 12.449 líneas en `registro/lineas.csv`. Límites: sin onces oficiales ni guion; Cluj/Farul/Sydney/Wellington con toda la plantilla (sin once). Detalle: `jornadas/2026-12-18/ESTADO.md`, `entregas/2026-12-18/2335_seleccion_y_recoleccion_18dic.md`.

## 2026-12-18 17:45 · Balance 18-dic (sin plata)
15 de 16 partidos calificados (Sofascore + Flashscore; marcadores coinciden): 3.314 líneas de equipo y 8.599 de jugador; Wellington–Auckland pendiente (154 + 382 líneas, 8 sugerencias). Sin boletos en Betano. BB Boost Bayern–Werder ✗ (cayó en 3 de 4 patas: córners Bayern Menos, córners Werder Más, tarjetas Más 2,5); misión Lecce–Inter ✗ por una pata (tarjetas 0) y alternativa por goles Menos 4,5. «Cumple» 74,4 % frente a 81,4 % del precio (ROI plano −11,6 %). Sugerencias sencillas 126 ✓ / 55 ✗ / 8 pendientes. Acumulado BB Boost 16 de 85 (18,8 %), ROI con boost +22,8 % (IC cruza cero). Lección: la pata «tarjetas Más» calificada floja cayó en los dos combos.

## 2026-12-22 14:15 · Recolección (Braga–Viseu, Inter–Lazio, Sporting–Estoril), mini BB y BB Boost
Pedido del usuario 13:12. Betano 13:12 (catálogo BB 13:26 en formato nuevo `tableLayout`, extractor corregido), Sofascore 10+10 + jugadores (once probable + dudosos), Flashscore 10/10, ValueStats 3/3 árbitros, previa humana solo en Inter–Lazio (Braga y Sporting con previa de IA, sin recolectar). Mini BB (cuota27): Braga 2,52 y Sporting 2,62 (p modelo 35 %, EV −7 a −11 % sin boost; calidad media). BB Boost Inter–Lazio principal 5,40 (córners Lazio Más 3,5 + tarjetas total Menos 5,5 + remates Inter Menos 16,5; p 17,3 %, EV con boost +12,4 %) y alternativa 5,90; Goles Más 2,5 bajó a 1,47 entre lecturas y salió. Once oficial de Flashscore 14:07 (Sofascore no lo confirmó). Entregas en `entregas/2026-12-22/`.

## 2026-12-29 13:35 · Recolección 16 partidos (3 Premier, 12 Championship, Benfica–Sporting) y mejores líneas
Pedido del usuario 11:58. Todo desde el navegador en la nube (Chrome del PC no conectó, sin Betano): flashscore.mobi últimos 5 + directos + estadísticas (≈120 partidos) y caché del repo para los partidos 6–10; árbitro, once y bajas de flashscore.com; Player stats (General + Shots) de los últimos 5 de los 8 equipos de Premier y Portugal; cuotas de Oddschecker (córners, tarjetas, tiros al arco por jugador) y Flashscore EE. UU. (goles). 23 mejores líneas enviadas (sugerencias.json) y 410 líneas con cuota en lineas.csv, pendientes de calificar. Once oficial 13:31: Maddison suplente, se cambió por Kostoulas 1+ al arco. Lección: los ayudantes del navegador en la nube comparten una sola ventana; leer de a uno. Regla nueva del usuario: todo lo que pida queda subido al repo y al dashboard.

## 2026-12-29 15:00 · BB Boost Everton – Manchester City
Pedido del usuario 14:53. Armado con la ficha del 29-dic (regularidad últimos 10 y 5 directos) y `bb_conjunto.py` sobre 10 combinaciones. Principal: Más 2,5 goles @1,62 + Everton marca @1,50 + córners City Menos 5,5 @2,25 (producto 5,47, conjunto 5 de 10 en ambos). Alternativa con tarjetas Más 3,5 (Kavanagh) si el precio real baja de 5,00. Sin precio Betano, sin once oficial y sin p del modelo (falta scipy). Registro en `jornadas/2026-12-29/bb/bb_boost_resumen.json` (`bbboost_offline`); entrega `entregas/2026-12-29/1500_bb_boost_everton_city.md`.

## 2026-12-30 12:55 · BB Boost Manchester Utd – Sunderland y Aston Villa – Liverpool
Pedido del usuario 12:04 (cupón «Mejora Diaria 25 %», ≥ 5,00 y ≥ 1,50 por selección). Recolección en la nube con subagentes de a uno (el navegador es uno solo): flashscore.mobi (últimos 5 + directos + estadísticas), caché del repo (partidos 6–10), flashscore.com (árbitro, once probable, bajas, Player stats de los últimos 5 de cada equipo), Oddschecker UK y Flashscore EE. UU. (cuotas). `correr_jornada.py`: 217 líneas en registro/lineas.csv con regularidad X de 10 y directos. United: Sunderland marca @1,62 + córners Más 8,5 @1,57 + córners Sunderland Más 3,5 @2,10 (producto 5,34, conjunto 4 de 10 · 3 de 10); alternativa con tarjetas Más 4,5 (Attwell). Villa: tarjetas Más 4,5 @2,10 + córners Más 9,5 @1,53 + córners Villa Más 4,5 @1,64 (5,27, conjunto 4 de 10 · 2 de 9 en amarillas); alternativa 4 patas con tarjetas Más 3,5; descartada Menos 3,5 + Liverpool Menos 1,5 por los directos. Sin Betano, sin once oficial, sin p del modelo (falta scipy). Registro en `jornadas/2026-12-30/bb/bb_boost_resumen.json`; entrega `entregas/2026-12-30/1255_bb_boost_united_sunderland_villa_liverpool.md`.
