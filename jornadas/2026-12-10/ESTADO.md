# ESTADO — jornada del jueves 10-dic-2026 (recolección etapa 1, hecha el 9-dic 21:55–22:40 Bogotá)

Pedido del usuario (9-dic 21:51): «selección y recolección para los partidos de mañana». Selección final en `seleccion.md` (16 a fondo + 15 reserva + 9 sin análisis a fondo, de 40 con Betano). **Todavía no se entrega análisis de líneas:** esto es solo etapa 1 + pipeline.

## Qué se leyó
- **Betano:** 40 partidos, **una sola lectura** (9-dic ≈ 21:55–22:05; `cuotas_leidas` en cada `betano/<clave>.json`), 0 avisos de escaleras inválidas, 124–201 líneas de equipo y 214–304 de jugador por partido (Europa/Conference 36 + Liga MX + 3 de Arabia). Sin segunda lectura: **no hay CLV ni precio real de Bet Builder (`mc-leg`)**. Calendario del día: 124 partidos; se leyeron los 40 de Europa/Conference, Liga MX (Cruz Azul–Chivas) y Arabia con más mercados.
- **Sofascore (fuente principal):** 40 de 40 (Copenhague–Lugano y Aarhus–Twente no salían por nombre; se hallaron como «FC København» y «AGF»). Últimos 10 partidos oficiales por equipo (10/10 en los 40). Historial por jugador: solo once probable + dudosos (regla del 4-dic), 16–32 jugadores por partido; cobertura exacta en `sofascore/LEEME.md`. Algunos partidos del historial sin estadísticas en Sofascore: Diriyah–Fayha 1, Iberia–Estrella Roja 1, Mjällby–Pafos 1, Riga–Atalanta 1, Hearts–Borac 2, Brann–Braga 2 (Flashscore no se usó hoy para rellenarlos: **queda pendiente probarlo en esos 6 si se van a analizar**; Hearts–Borac, Riga–Atalanta e Iberia–Estrella Roja están en reserva, el resto fuera de Nivel A).
- **Alineaciones:** Sofascore «probable» (≈ 21:55–22:00); en Diriyah–Fayha sin once publicado. **Faltan los onces oficiales (≈ 1 h antes de cada partido): hasta entonces no se recomiendan líneas de jugador.**
- **Tablas:** UEL (36 equipos, jornada 6 de 8) y UECL (36, jornada 5 de 6) de Sofascore en `tablas/sofascore_tablas.json`. Liga MX y Arabia: **sin tabla leída**.
- **Previas de Flashscore:** 36 previas humanas (todos los de Europa/Conference); sin Preview: Arabia ×3 y Cruz Azul–Chivas. Guardadas en `previas_flashscore/` con la apuesta que recomienda cada una (criterio de tipsters sin resultados verificados). **Noticias de pronósticos de Flashscore: no se recolectaron hoy.**
- **Árbitros:** 36 anunciados (Sofascore) y buscados en ValueStats: 30 con historial; **6 sin muestra útil** en ValueStats (Al-Emara en Copenhague–Lugano, Malcevs en Salzburg–Sparta, Sariyev en Mjällby–Pafos, Rusz en Brann–Braga: «sin candidato»; Aghayev en Sociedad–Torreense: 1 partido; Petrescu en Benfica–OFI: 0 partidos). Para esos solo hay la ficha corta de Sofascore (partidos, amarillas y rojas totales; sin faltas ni penales). Los 4 de Arabia/México: árbitro sin anunciar.
- **Contexto:** `notas/<clave>.json` ×40 (se_juega, tabla, banderas por regla de posición, previa, árbitro, guion base). Las banderas `necesita_ganar` son mi lectura (≤ 3,5 puestos de un corte), no datos de la fuente; no se leyó prensa ni estado de ánimo.

## Qué NO se leyó o es débil
- Flashscore: solo previas; sin estadísticas de partido ni de jugador de Flashscore (no hubo contraste Sofascore↔Flashscore: «sin Flashscore para contrastar»). «Entradas» de Sofascore = totales y ganadas (Betano cuenta totales).
- Árbitro sin faltas/penales en los 6 casos de arriba; Sofascore no da faltas por partido del árbitro.
- Goleador: no pedido para esta jornada (solo lo que Betano ofrece).
- Liga MX y Arabia: sin tabla, sin previa; Cruz Azul–Chivas no se analiza a fondo hasta leer contexto.
- Una sola lectura de cuotas; el modelo de jugador sigue inflado (balances anteriores).
- `registro/lineas.csv`: archivadas las jornadas 26-nov a 4-dic (`registro/lineas_archivo/`) porque el archivo llegó a 86 MB.

## Pipeline
`correr_jornada.py` (fichas, modelo, ranking: 31 aptos, `registro/lineas.csv`, contexto, `analisis.json`, `informe.html`), `guion_base.py` (40 guiones, 42 predicciones con cuota ≥ 1,35), `cuotas_guion.py` y `seleccion_puntos.py` corridos. `registro/sugerencias.csv` no se reescribe (guarda lo enviado). 

## Pendiente antes de analizar
Onces oficiales y relectura de cuotas ≈ 1 h antes (12:45 y 15:00 Bogotá; Cruz Azul 21:00); Flashscore para los partidos con estadísticas faltantes; agentes por mercado sobre los 16 de Nivel A; `enfoque.md`.
