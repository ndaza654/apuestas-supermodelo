# Estado de la recolección · miércoles 16-dic-2026

Pedido de Esteven (15-dic, 22:20 Bogotá): selección de partidos y recolección de datos para mañana (16-dic). **Sin análisis con agentes ni combinadas todavía**: solo etapa 1 + `correr_jornada.py` (fichas, ranking, líneas, informe base).

## Cómo se escogieron los partidos (13 el 15-dic + 9 de Champions femenina el 16-dic)

1. Calendario de Betano del 16-dic (día Bogotá): **193 eventos** (`pool_betano.json`).
2. Se pasó a **32 candidatos** con ≥ 150 mercados en Betano y su `mid` de Flashscore (`pool_candidatos.json`); se leyeron todos sus mercados antes de decidir (regla: primero leer qué ofrece Betano).
3. Filtro duro de la regla del 25-nov (goles + córners + tarjetas + tiros al arco o saques de meta; estadísticas de ambos equipos en ≥ 8 de 10; sin amistosos ni rotación anunciada) más lo que pidió el usuario en jornadas anteriores (profundidad sobre cantidad): se recolectaron **13 partidos a fondo**. Nada se descartó en silencio: los demás están listados abajo.

**Recolectados (13):** Atromitos–AEK, Crystal Palace–Sunderland, Liverpool–Bournemouth, Napoli–Fiorentina, Al-Fateh–Al-Kholood, Al-Shabab–Neom, Al-Fayha–Al-Nassr (con mercados de jugador de estadística); Bucaramanga–Santa Fe, PSG–Mamelodi Sundowns, PSV–Vitesse, Girona–Alavés, Arosa–Atlético, Castellón–Albacete (solo goles/córners/tarjetas/resultado y goleador o tarjeta de jugador).

**Recolectados el 16-dic (03:47–04:10 Bogotá), a pedido del usuario (9):** la jornada 6 de la fase de liga de la Champions femenina, todos a las 15:00 Bogotá: Roma–Real Madrid, Bayern–Barcelona, Køge–Benfica, Inter–Arsenal, PSG–Juventus, Servette–Paris FC, Man City–Austria Wien, Lyon–Häcken, Leuven–Chelsea. Betano solo ofrece goles, córners, tarjetas (equipo) y goleadora (`anota`), 27–55 líneas de equipo y 36–47 de jugadora por partido; no hay remates, tiros al arco ni faltas.

**No recolectados, 10 de los 32 candidatos** (no pasaron el filtro de familias o no se incluyeron): Gamba Osaka–Kashiwa, Kashima–Machida, GVVV–Feyenoord, Hoek–AZ, FC Reddis–Real Sociedad, Sant Andreu–Valencia, Rayo Majadahonda–Osasuna, Mirandés–Deportivo, Marítimo–Lusitânia, Jagiellonia–Pogoń (su página de Flashscore no se leyó: no se sabe si traen PREVIEW).

## Qué se leyó

| Dato | Fuente | Hora (Bogotá, 15-dic) | Cobertura |
|---|---|---|---|
| Calendario del día y mercados | Betano (`/api/`, `betano_extraer.js`) | 22:21–22:24 (una sola lectura) | 13 de 13 (más 32 candidatos en la fase de selección); sin avisos de escaleras inválidas |
| Últimos 10 por equipo con estadísticas, directos, árbitro anunciado, estadio | Flashscore (feeds `df_hh/df_st/df_su/df_sui`) | ≈ 22:30–22:45 | 26 de 26 equipos con 10/10; PSG–Sundowns: 2 partidos de Sundowns sin estadísticas (aviso); Arosa–Atlético y PSG–Sundowns sin directos con estadística |
| Lo mismo + jugadores + once probable + ausentes + árbitro | Sofascore (`/api/v1`) | ≈ 22:30 | 13 de 13 (forma 10/10 en ambos lados); contraste con Flashscore: 11 de 13 con ≥ 94 % de cifras iguales; Arosa 236/274 (19 diferencias > 1) y PSG–Sundowns 230/250 (12), ver `sofascore/contraste.json` |
| Historial del árbitro | ValueStats | ≈ 22:30–22:50 | 9 de 13 (Atromitos 29 partidos, Palace 119, Liverpool 98, Napoli 85, PSV 137, Girona 115, Arosa 77, Castellón 99, PSG–Sundowns 29 por Iván Barton) |
| Páginas de partido, previas, bajas, onces probables | Flashscore (páginas) | ≈ 22:30–22:45 | 13 de 13 páginas; 1 previa humana (PSG–Sundowns, hándicap Sundowns +2); Al-Fateh, Al-Fayha y Al-Shabab traen previa generada por IA sin apuesta (se usaron sus hechos como contexto) |
| Tabla y ronda | Sofascore (`/standings`, `/pregame-form`) | ≈ 22:30–22:45 | ligas (Grecia, Arabia, Colombia fase regular); copas sin tabla |

Crudo en el PC del usuario: `Documents\Claude-Apuestas\recoleccion\` (`pool_16dic.json`, `bet_16dic.json`, `fs_16dic.json`, `sf_16dic.json`, `vs_16dic.json`, `vs2_16dic.json`, `vs3_16dic.json`, `sfctx_16dic.json`, `fsctx_16dic.json`); transcritos al repo con hash verificado.

## Por partido

| Hora | Partido | Competición | Betano ofrece | Árbitro | Once | Previa | Historial jugadores |
|---|---|---|---|---|---|---|---|
| 09:30 | Al-Fateh – Al-Kholood | Saudi Pro League J16 | equipo + jugador (remates, al arco, asist., tarjeta, goleador) | no anunciado | probable | IA sin apuesta | sí (18 de 20 con ≥ 5 apariciones) |
| 09:45 | Al-Shabab – Neom | Saudi Pro League J16 | ídem | no anunciado | probable | IA sin apuesta | sí (18 de 21) |
| 11:00 | Al-Fayha – Al-Nassr | Saudi Pro League J16 | ídem | no anunciado | probable | IA sin apuesta | sí (21 de 21) |
| 11:00 | PSG – Mamelodi Sundowns | Copa Intercontinental FIFA, final (Doha) | goles, córners, tarjetas, resultado, hándicap, goleador | Iván Barton (Sofascore; Flashscore sin anunciar) | probable | **humana**: Sundowns +2 | no necesita (solo goleador) |
| 12:00 | Atromitos – AEK | Super League Grecia | equipo (9 fam.) + jugador | Katsikogiannis (Flashscore; Sofascore «sin anunciar») | probable | no | sí (22 de 23) |
| 13:00 | Castellón – Albacete | Copa del Rey 1/16 | goles, córners, tarjetas, resultado, goleador | Sánchez López R. | sin publicar | no | no necesita |
| 13:00 | Girona – Alavés | Copa del Rey 1/16 | ídem | Alberola J. | sin publicar | no | no necesita |
| 14:30 | Crystal Palace – Sunderland | EFL Cup, cuartos | equipo (9 fam.) + jugador (incl. entradas, faltas) | Bramall T. | probable | no | sí (17 de 22) |
| 15:00 | Arosa – Atlético Madrid | Copa del Rey 1/16 | goles, córners, tarjetas, resultado, goleador | Sesma M. | probable | no | no necesita |
| 15:00 | Liverpool – Bournemouth | EFL Cup, cuartos | equipo (9 fam.) + jugador (incl. entradas, faltas) | Tierney P. | probable (rotado) | no | sí (18 de 21) |
| 15:00 | PSV – Vitesse | KNVB Beker 1/16 | goles, córners, tarjetas, resultado, goleador | Nagtegaal M. | sin publicar | no | no necesita |
| 15:00 | Napoli – Fiorentina | Coppa Italia, octavos | equipo (7 fam.) + jugador | Manganiello G. | probable | no | sí (15 de 22) |
| 19:30 | Bucaramanga – Santa Fe | Clausura Primera A, **final (vuelta)** | goles, córners, tarjetas, resultado, goleador | no anunciado | probable | no | no necesita (solo goleador/tarjeta) |

Líneas guardadas en `registro/lineas.csv`: 10.183 filas de esta jornada con los 22 partidos (519 líneas con «cumple» 7 de 10 en ambos en `analisis.json`). Fichas, `ranking.md`, `analisis.json`, `informe.html`, `informe_final.md`, `seleccion.md`, `filtro_bb.md` generados con lo leído; guion de los 13 (`notas/<clave>.json → guion`; 14 predicciones con cuota de Betano ≥ 1,35).

## Hechos del contexto que cambian la lectura

- **Bucaramanga–Santa Fe es la VUELTA de la final del Clausura**: ida 13-dic Bucaramanga 2-0 (Flashscore h2h). Las posiciones de la tabla (13º y 7º) son de la fase regular.
- **Liverpool sale con un once probable muy rotado** en Flashscore y Sofascore (Mamardashvili, Frimpong, Jacquet, Tsimikas, Nyoni, Ngumoha, Koumas; Van Dijk, Ekitiké y Leoni fuera). El ranking lo marca «no apto» (situación 44 < 45 por rotación esperada): es un puntaje automático; los datos y 33 líneas con «cumple» están guardados.
- **Eliminatorias a partido único** (EFL Cup, Coppa Italia, KNVB, Copa del Rey, Intercontinental): si hay empate hay prórroga/penales; los mercados de Betano se liquidan en 90 minutos (verificar la regla en el cupón).
- **Napoli sin De Bruyne** según Sofascore («fuera»), pero Flashscore lo pone como dudoso: releer con los onces oficiales.
- **PSG–Sundowns**: Flashscore sin árbitro, Sofascore con Iván Barton (Salvador; 4,06 amarillas y 0,39 rojas por partido en 20 partidos de ValueStats); Doué y Kvaratskhelia ausentes, Beraldo dudoso (Sofascore).


## Champions femenina 16-dic (9 partidos, añadidos a las 04:10 Bogotá)

| Dato | Fuente | Hora (Bogotá, 16-dic) | Cobertura |
|---|---|---|---|
| Mercados y cuotas | Betano | ≈ 03:47 (una sola lectura) | 9 de 9 |
| Últimos 10 por equipo, directos, árbitro anunciado, estadio | Flashscore | ≈ 03:48–03:55 | 9 de 9 (10/10 en ambos lados; directos: Roma 1, Bayern 5, PSG 2, Servette 1, resto 0; Servette y Leuven con 2 partidos sin estadísticas) |
| Lo mismo + jugadoras + once + ausentes | Sofascore | ≈ 03:51–03:53 | 9 de 9 (10/10); Roma–Real Madrid y Køge–Benfica con id de evento explícito (nombres «W» vs «F») |
| Árbitras | ValueStats | ≈ 03:55 | 8 de 9. **Pesu A. (Roma–Real Madrid): sin candidato en ValueStats.** Gasperotti (10 partidos), Martinčić (9), Antoniou (9), Georgieva (3), Grigonė (4), Cvetković (5): muestras cortas; Huerta de Aza y Ferrieri Caputi (82 partidos cada una) probablemente incluyen partidos masculinos |
| Tabla (5 PJ) y qué se juega | Sofascore + Flashscore | ≈ 03:51–03:55 | 9 de 9; última jornada de la fase de liga; la leyenda de Flashscore marca «Promotion – QF» y «Promotion – Play Offs 1/8» sin decir los cortes exactos |
| Historial de goleadoras | Flashscore incidentes (`df_su`), 147 partidos de los últimos 10 de cada equipo | ≈ 04:05 | 18 de 18 equipos (10 de 10 partidos); cruce con la línea `anota` de Betano 11–18 de 18–25 por equipo (el resto, por nombre no coincide: jugadoras sin gol en los últimos 10 o nombre distinto) |
| Previas / noticias Flashscore | Flashscore | ≈ 03:55 | Ninguno de los 9 trae PREVIEW; noticias no revisadas |

**Límites de la Champions femenina:** onces y ausentes sin publicar (se guardaron todas las jugadoras: no hay filtro de once); una sola lectura de cuotas; estadios con discrepancias entre Flashscore y Sofascore en Bayern, Køge, Inter, PSG, City, Lyon y Leuven; goleadoras sin minutos ni titularidad («sin gol» no prueba que jugó); cortes de clasificación sin confirmar.

## Lo que NO se pudo leer (y por qué)

- **Onces oficiales**: ninguno (salen ≈ 1 h antes). Castellón, Girona y PSV sin once probable en Sofascore ni en Flashscore (por eso se guardó el historial de todos los jugadores de esos tres, ver LEEME de `sofascore/`). Todos los demás son probables, no oficiales: releer ≈ 1 h antes y actualizar `raw/lu_<clave>.txt` y `onces_oficiales_HHMM.md`.
- **Árbitro sin anunciar** en Flashscore ni Sofascore: Al-Fateh–Al-Kholood, Al-Shabab–Neom, Al-Fayha–Al-Nassr y Bucaramanga–Santa Fe (≈ 22:40). Atromitos–AEK: Flashscore da Katsikogiannis y Sofascore «sin anunciar»; ValueStats sí lo tiene.
- **Historial de jugadores**: solo once probable + dudosos (regla del 4-dic). Si el once oficial trae a alguien omitido (sobre todo Liverpool, por su once rotado; 21–29 jugadores omitidos por partido en los 10 con once probable, ver `jugadores_omitidos` en `sofascore/<clave>.json`), ese jugador no tiene historial y sus líneas no se recomiendan hasta releerlo. «Faltas recibidas» no existe en Flashscore y «entradas» de Sofascore son totales y ganadas (Betano cuenta totales).
- **Cuotas**: una sola lectura (15-dic 22:21–22:24); no hay CLV. Releer ≈ 1 h antes del partido con el usuario conectado.
- **Opta/ESPN**: no se consultaron (no hay onces ni árbitros publicados aún).
- **Pronósticos de Flashscore (noticias)**: no se revisaron en esta pasada.
- **Sin tabla**: copas (Palace, Liverpool, Napoli, PSG, PSV, Girona, Arosa, Castellón).
- **Criterios de tipsters sin resultados verificados**; la selección por niveles ordena el trabajo, no promete ventaja (filtro mini BB del 15-dic: 67,8 % contra 68,2 % del precio).
