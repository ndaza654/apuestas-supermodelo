# Estado de la recolección · domingo 6-dic-2026 (hecho el 5-dic 21:51–23:30 Bogotá)

- **Betano:** 45 de 45 partidos, **una sola lectura 5-dic 21:51**. Sin relectura ni alineaciones oficiales (los onces salen después). `raw/bet_*.txt` + `betano/*.json`.
- **Estadísticas de equipo:** Sofascore, últimos 10 de cada equipo + directos (máx. 6), 45 de 45 con 10/10 de forma. Sin segunda fuente de contraste.
- **Árbitro:** 37 de 45 (Sofascore + historial ValueStats, últimos 20). **Sin árbitro anunciado (8):** Daejeon–Ulsan, Gamba–Yokohama, Gangwon–Seúl, Machida–Okayama, Sanfrecce–Vissel, Erzurum–Kocaelispor, Guadalajara–Monterrey, UTA Arad–Voluntari. Nombres emparejados a mano: Bohemios–Zlin (Wulkan), Heerenveen–Cambuur (Makkelie, figura en ValueStats bajo Curazao), Rennes–Brest (Hakim Ben El Hadj).
- **Previas de Flashscore (PREVIEW humana):** 16 de 45 (`previas_flashscore/`); los otros 29 traen solo «Betting Insights» generado con IA o nada, no se recolectan. Bajas cortadas en la lectura: Juventus–Udinese (Udinese) y Newcastle–Sunderland (Sunderland).
- **Tabla y qué se juega:** Sofascore (standings/total y evento), leído 5-dic ~23:25; Gremio–Palmeiras (final de la Copa do Brasil) sin tabla. Notas con solo hechos de la tabla; sin lectura de rotación ni ánimo (no se escribió lo que no se leyó).
- **Historial de jugadores:** no se recolectó (jornada solo de mercados de equipo/partido, igual que el sábado).
- **Guion:** 45 guiones base (`guion_base.py`), todas las predicciones con cuota Betano ≥ 1,35 (`cuotas_guion.json`).
- **Pipeline:** `correr_jornada.py` corrido dos veces (con y sin notas); fichas, contexto, `analisis.json`, `informe.html`, `seleccion.md` (franjas 15/20/10; A 26 · B 14 · C 5).
- **Pendiente para mañana:** relectura de Betano y once oficial cuando el computador esté conectado; no se corre `sugerencias.py` a mitad de jornada.
