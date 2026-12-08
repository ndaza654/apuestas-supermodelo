# Estado de la jornada 2026-12-08 (martes) — recolección etapa 1 casi completa (7-dic 23:55 Bogotá)

Hecho el 7-dic 21:00–23:55 (Bogotá). Pipeline corrido con jugadores y árbitros; informe, guiones y análisis generados.

## Qué se leyó
- **Betano** (cuotas y mercados) 7-dic 21:12 Bogotá: 21 partidos (9 Champions, 2 Colombia, 10 Youth League). **Una sola lectura (sin CLV, sin releer cuotas ni precio real BB).**
- **Sofascore** `/api/v1`: últimos 10 de cada equipo (con 1T), directos, estadio, once probable y ausentes (Youth sin once).
- **Historial por jugador (regla obligatoria): LEÍDO en los 9 partidos de Champions** — 207 jugadores (once probable + dudosos, filtrado en el navegador), 10 partidos cada uno; los 22 del once de cada partido tienen historial. 17 de los 207 tienen menos de 5 apariciones (jugadores nuevos o con pocas apariciones): ver `jugadores_sofascore/` y `sofascore/LEEME.md`. Colombia y Youth no ofrecen mercados de jugador de estadística.
- **Árbitros (ValueStats, historial):** 17 de 19 partidos con árbitro anunciado leídos (Champions 9; Youth 8). Sin candidato en ValueStats: AEK U19–Galatasaray U19 y Bayern U19–Slavia U19. Colombia (2 partidos): árbitro no anunciado/no leído. Los árbitros de Youth League se emparejaron por nombre: baja confianza (`nota_confianza` en el archivo).
- **Contexto:** `notas/<clave>.json` en los 21 partidos con tabla de la competición, qué se juega y estado de cada equipo (hechos de la clasificación de Sofascore y las fichas); guion en los 21 (14 predicciones con cuota Betano ≥ 1,35; los otros 9 partidos sin predicción que cumpla). `cuotas_guion.json` hecho.

## Qué NO se leyó (y por tanto no se recomienda o se declara)
- **Flashscore no se usó:** sin previas («PREVIEW»), sin noticias de pronósticos, sin contraste Flashscore↔Sofascore. El contexto sale solo de la tabla de Sofascore; no hay lectura de prensa ni previa de lesiones más allá de los ausentes de Sofascore.
- **Onces:** probables de Sofascore leídos el 7-dic noche; hay que releerlos ~1 h antes. Si el once oficial trae a alguien sin historial, sus líneas de jugador no se recomiendan hasta leerlo. Barcelona: bajas Yamal, Pedri, de Jong; PSG con dudas (Kovačić, Cherki); Man. United y Leipzig con varias bajas.
- **Youth League:** estadísticas de equipo incompletas en varios partidos (ligas juveniles sin estadísticas en Sofascore); ficha de córners «no apto» (datos < 60) en AZ–Rangers, Napoli, Man. United y Viking Sub-19; sin alineaciones ni jugadores.
- **No recolectados:** Championship (8 partidos) y Universitario–Alianza.
- **Pendiente técnico:** extractor de `jugador:tarjeta` (PTRC) en `recoleccion/betano_extraer.js`: las líneas de tarjeta de jugador de Betano no están leídas.

## Transferencia
Los archivos pasaron del navegador al repo por el chat en trozos con hash, todos con el hash completo verificado: Sofascore 33.492 caracteres, Betano 47.112, historial de jugadores 25.052 y árbitros 10.232. El navegador no pudo guardar descargas (computador sin atender).
