# ESTADO — jornada del miércoles 9-dic-2026 (recolección etapa 1, hecha el 8-dic 21:15–22:45 Bogotá)

Pedido del usuario: los mejores partidos + todos los de la Youth League + los de la Champions asiática. Selección en `seleccion.md` (40 partidos con Betano).

## Qué se leyó
- **Betano** (cuotas y mercados): 40 partidos, **una sola lectura** ≈ 21:17–21:30 del 8-dic. Sin segunda lectura → no hay CLV ni precio real de Bet Builder (`mc-leg`).
- **Sofascore** (equipo y jugadores, fuente principal): 42 partidos (los 40 + 2 Sub-19 que Betano no ofrece: PAOK–Hoffenheim, Dortmund–Inter). Últimos 10 partidos oficiales por equipo; historial por jugador (once probable + dudosos) en los 14 partidos de Nivel A (más Colombia sin jugadores guardados). Cobertura exacta en `sofascore/LEEME.md`.
- **Alineaciones**: Sofascore «probable», leídas ≈ 21:20. Deben releerse ≈ 1 h antes de cada partido (regla del once oficial); hasta entonces no se recomiendan líneas de jugador.
- **Árbitros**: 39 archivos en `arbitros/`; ValueStats con historial en 34, 5 sin historial en ValueStats (se declara en cada ficha). En Champions Elite/Championship el árbitro está anunciado; en Colombia, Segunda y ACL Two la mayoría «sin anunciar» (ACL: nombres de Flashscore).
- **Previas de Flashscore**: 9 previas humanas (todas Champions); Championship solo trae análisis automático y los demás partidos no tienen previa. Lista en `previas_flashscore/_lista.json`. No se recolectaron «Betting Insights» automáticos.
- **Tabla/contexto**: tablas de Sofascore en `tablas/sofascore_tablas.json`; `notas/<clave>.json` ×40 con se_juega, tabla y banderas (`necesita_ganar` / `le_sirve_empate` derivadas por regla de la posición en tabla; son una lectura mía, no un dato de la fuente) y el guion base.

## Qué NO se leyó o es débil (se declara en cada análisis)
- Flashscore no se usó para contrastar estadísticas (`contraste.json`: «sin Flashscore para contrastar»).
- Youth League: muchos partidos sin estadísticas en Sofascore (Stuttgart Sub-19 10 de 10, Super Nova 9, St Patrick's 8, PSV Sub-19 7, Dortmund Sub-19 5); fichas con pocos datos. Ranking: 9 «no apto» y 3 «no ofrece» (Kairat–Hradec, Stuttgart–Lille Sub-19, Maccabi–Sheriff).
- Youth/ACL Two: Betano solo ofrece goles y córners (resultado y ambos marcan); sin tarjetas, remates ni jugadores.
- LASK–Fenerbahce Sub-19: solo 5 de 10 partidos del local con datos (primera coincidencia de Sofascore era otro equipo; se corrigió).
- Mercado `jugador:tarjeta` (extractor pendiente), Serie B, Emperor Cup, Premier League Cup y ligas menores no se recolectaron.
- Goleador: no pedido para esta jornada; solo se guardó lo que Betano ofrece en `betano/`.
- Límites de datos: «entradas» de Sofascore = totales y ganadas (Betano cuenta totales); marcador y jugadores se liquidan con Opta (no es esta fuente); API de Sofascore no oficial.

## Cómo se transfirió
Chrome (extensión) con descargas en `C:\Users\nicol\Downloads` → `device_stage_files` → repo; el navegador integrado no guardaba descargas hoy. Para pasar datos entre orígenes (ValueStats → Sofascore) se usó `window.name`. Cada lote se verificó contra su recuento. Pendiente: mover los `claude_*` de Descargas a `Documents\Claude-Apuestas\recoleccion`.

## Pipeline
`correr_jornada.py` corrido (fichas, modelo, ranking, `registro/lineas.csv`, contexto, `analisis.json`, `informe.html`); `guion_base.py` y `cuotas_guion.py` corridos. `enfoque.md` escrito el 8-dic (borrador a partir del ranking; lectura profunda pendiente de onces oficiales y agentes por mercado).
