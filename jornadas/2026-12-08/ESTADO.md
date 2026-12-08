# Estado de la jornada 2026-12-08 (martes) — recolección etapa 1 PARCIAL

Hecho el 7-dic 21:00–22:45 (Bogotá). **Es recolección y selección, no un análisis entregable**: el pipeline corrió solo para armar fichas/ranking, pero faltan las lecturas de contexto y los onces.

## Qué se leyó
- **Betano** (cuotas y mercados) 8-dic 02:12Z = 7-dic 21:12 Bogotá: 21 partidos (9 Champions, 2 Colombia, 10 Youth League). Champions: ≈ 200 líneas de equipo y ≈ 230–320 líneas de jugador por partido. Una sola lectura (sin CLV).
- **Sofascore** `/api/v1`: últimos 10 partidos oficiales de cada equipo (9 estadísticas de equipo con 1T), directos (hasta 6), árbitro (ficha corta), estadio y once probable/ausentes en los 21 partidos de nivel A/B; Youth League sin once (aún no publicado).

## Qué NO se leyó (y por tanto no se recomienda)
- **Historial por jugador (regla obligatoria): NO recolectado** en ninguno de los 9 partidos de Champions. Las líneas de jugador (remates, tiros al arco, entradas, faltas, atajadas, asistencias) **no se recomiendan** hasta traerlo. Colombia y Youth no ofrecen mercados de jugador de estadística.
- **Contexto (tabla, qué se juega, previas Flashscore, noticias):** sin leer → `notas/` vacío, todos los partidos «reserva» y sin guion. Ninguna sugerencia de `analisis.json` debe usarse todavía.
- **Árbitro:** solo la ficha corta de Sofascore (partidos, amarillas, rojas). Sin historial ValueStats (tarjetas/faltas por partido). Colombia (ambos partidos): árbitro no anunciado.
- **Onces:** probables de Sofascore (leídos 7-dic noche); hay que releerlos ~1 h antes. Barcelona: bajas Yamal, Pedri, de Jong y otros; PSG con dudas (Kovačić, Cherki); Man. United y Leipzig con varias bajas — por confirmar con alineación oficial.
- **Youth League:** estadísticas de equipo incompletas (partidos de liga juvenil nacional sin estadísticas en Sofascore, p. ej. Villarreal U19, Sabah U19); cobertura 10/10 partidos pero con huecos de estadísticas; ficha de córners «no apto» (datos < 60) en AZ–Rangers, Napoli, Man. United y Viking Sub-19.
- Flashscore no se usó (sin contraste Flashscore↔Sofascore).

## Transferencia
Los archivos pasaron del navegador al repo por el chat en trozos con hash (Sofascore 33.492 caracteres; Betano 47.112), ambos verificados con el hash completo. El navegador no pudo guardar descargas porque el computador estaba sin atender.
