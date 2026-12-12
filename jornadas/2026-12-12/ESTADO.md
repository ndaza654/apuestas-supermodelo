# ESTADO · jornada 2026-12-12 (sábado) — etapa 1 (recolección) hecha el 11-dic-2026, 18:20–20:30 Bogotá

**Selección:** 47 partidos de un pool de 78 (los que Betano anuncia con ≥ 300 mercados de 714 en el día): 8 en franja 00–08, 36 en 08–16 y 3 en 16–24 (hora Bogotá). Niveles: A 38 · B 8 · C 1 (`seleccion.md`, `seleccion_niveles.json`). Los otros 31 del pool quedan archivados en `*_no_seleccionados/` (2. Bundesliga ×4 sin mercado de tarjetas, Serie B, LaLiga 2 y partidos de baja regularidad). Nada se descartó en silencio.

## Qué se leyó
| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Cuotas y mercados | Betano (API de la página, una sola lectura) | 11-dic 18:24–18:26 | 78/78, 0 errores; 47 conservados en `betano/` |
| Estadísticas de equipo (últimos 10 oficiales + hasta 6 directos) | Sofascore (principal) | 11-dic ≈ 18:30 | 47/47 en 10/10 partidos de forma; 2 correcciones de nombre (Erzurumspor FK–Kasımpaşa, Kalamata–Panetolikos) |
| Historial por jugador (once probable + dudosos) | Sofascore | 11-dic ≈ 19:15–19:50 | 47/47; 1.132 jugadores guardados (≈ 50 % de los leídos); sin once publicado en Central Coast–Brisbane, Melbourne Victory–Newcastle Jets y Csíkszereda–Farul → se guardó toda la plantilla |
| Alineaciones | Sofascore | idem | probables, ninguna oficial; ver límites |
| Tabla / contexto | Sofascore (`tablas/`) | 11-dic | 22 torneos; la Copa Intercontinental (Palmeiras–Sundowns) no tiene tabla |
| Árbitros | ValueStats + Sofascore | 11-dic | 33 de 47 anunciados; **sin anunciar (14):** Central Coast–Brisbane, Melbourne Victory–Newcastle, Csíkszereda–Farul, Neom–Al-Taawoun, Erzurumspor–Kasımpaşa, Málaga–Barcelona, Villarreal–Rayo, Kilmarnock–Dundee, Hradec–Zbrojovka, Al-Nassr–Al-Shabab, Betis–Racing, Eyüpspor–Galatasaray, Artis Brno–Baník, Palmeiras–Sundowns |
| Previas | Flashscore | 11-dic | 18 con PREVIEW humana guardadas (`previas_flashscore/`); 19 solo con texto de IA (no se recolectan) y 10 sin texto |
| Notas de contexto | `recoleccion/notas_sofascore.py` | 11-dic | 47/47 con solo hechos leídos (tabla, necesidad de ganar por posición, derbi de la previa, bajas del once probable); marcadas `generada` |

## Límites que se declaran
- **Una sola lectura de cuotas** (11-dic ≈ 18:25): sin CLV ni relectura; las cuotas de partidos de la tarde pueden haberse movido.
- **Onces probables, no oficiales** (se leen ≈ 1 h antes del partido). Si el oficial trae a alguien omitido del historial, ese jugador queda sin historial y sus líneas no se recomiendan hasta releerlo.
- **Árbitro sin anunciar en 14 partidos** (tabla arriba): sus mercados de tarjetas se leen solo con ficha y contexto.
- ValueStats: las faltas por partido del árbitro requieren cuenta (no se leyeron); tarjetas y rojas sí.
- **Flashscore no se usó para estadísticas de equipo** (solo previas y marcadores): no hay contraste Sofascore–Flashscore en esta jornada («sin Flashscore para contrastar»).
- Betano cuenta entradas totales y Sofascore entradas totales y ganadas: no son idénticas. No hay «faltas recibidas» de Flashscore; sí las de Sofascore.
- No se calculó precio real de Bet Builder (`mc-leg`) para esta jornada; se hará al armar combos.
- Las notas y el guion son lectura de datos, no opinión nueva; criterios de tipsters sin resultados verificados.

## Pipeline
`correr_jornada.py` corrido dos veces el 11-dic (la segunda con historial por jugador): 47 entradas, 47 fichas, 47 modelos, 45.144 líneas en `registro/lineas.csv` (reemplazó las filas de esta jornada), 47 guiones (56 predicciones con cuota de Betano, todas ≥ 1,35), `analisis.json`, `informe.html`. `registro/sugerencias.csv` no se tocó.
