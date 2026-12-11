# ESTADO — jornada del viernes 11-dic-2026 (recolección etapa 1, hecha el 11-dic 00:00–01:00 Bogotá)

Pedido del usuario (11-dic 00:00): «selección y recolección de los partidos de mañana». Se interpretó «mañana» como el viernes 11-dic (el día que empezaba a esa hora). **Todavía no se entrega análisis de líneas.**

## Qué se leyó
- **Betano:** calendario del 11-dic con 244 partidos (`calendario_betano_filas.json`). Se leyeron los **15 con mercados completos de jugador** (≥ 500 mercados): A-League ×3, Arabia ×3, Súper Lig (Çorum–Amedspor), Superliga rumana (Cluj), Bundesliga, Serie A, Ligue 1, Pro League belga, LaLiga, Championship y Primeira Liga. **Una sola lectura** (00:03 Bogotá; `cuotas_leidas`), 0 avisos de escaleras inválidas, 137–173 líneas de equipo y 132–389 de jugador por partido. No se leyeron: Eredivisie/Eerste Divisie (14 partidos), Ligue 2, Segunda, Serie C, Ekstraklasa, 3. Liga, Austria, Suiza, Baréin, etc. (≤ 230 mercados: sin mercados de jugador completos).
- **Sofascore:** 15 de 15, últimos 10 partidos por equipo (10/10), 3–6 directos. Historial por jugador: once probable + dudosos; **sin once publicado** (Adelaide–Macarthur, Perth–Melbourne City, Auckland–Sydney, Cluj) se guardó toda la plantilla con minutos (35/60, 29/69, 29/47, 29/46 jugadores). Detalle y cobertura en `sofascore/LEEME.md`. Viseu–Arouca (3 partidos) y Çorum–Amedspor (2) traen partidos del historial sin estadísticas en Sofascore: **pendiente probarlos en Flashscore** (regla «nunca sin estadísticas sin probar todas las fuentes»).
- **Tablas:** Sofascore standings (`tablas/sofascore_tablas.json`) para los 15.
- **Previas de Flashscore:** 4 previas humanas (Auxerre–Toulouse, Hamburgo–Schalke, Udinese–Frosinone, Elche–Sevilla), en `previas_flashscore/`. Los otros 11 no tienen previa humana (6 traen solo texto generado con IA, que no se recolecta; 5 sin texto).
- **Árbitros:** ValueStats para los 8 anunciados (Macedo, Delajod, Ward, González Esteban, Hempel, Ledda, Calzavara, Bîrsan). **No anunciados a las 00:35:** Adelaide, Perth, Auckland, Al-Qadsiah, Al-Kholood, Al-Ittihad, Çorum. Se releen cuando salgan.
- **Notas de contexto** (`notas/`): tabla, qué se juega, bajas de Sofascore, previa y árbitro; los «necesita ganar» son mi lectura de la posición.

## Límites
- Onces: todos PROBABLES de Sofascore (o sin publicar); el oficial sale ≈ 1 h antes. Sin él, no se recomiendan líneas de jugador que dependan del once; los jugadores que Sofascore omite (banca) no tienen historial.
- Sin segunda lectura de Betano: no hay CLV ni precio real de Bet Builder (`mc-leg`).
- Flashscore no se usó para estadísticas de equipo (Sofascore es la principal); sin contraste entre las dos fuentes hoy.
- Sin `guion` por partido: falta escribirlo antes de analizar.
