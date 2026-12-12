# ESTADO · jornada 2026-12-12 (sábado) — relevo de la 1 a.m. (12-dic, 01:00–02:00 Bogotá)

Esto es lo vigente. Más abajo queda el estado de la etapa 1 (11-dic) como historial.

## Qué se releyó
| Dato | Fuente | Hora (Bogotá) | Cobertura |
|---|---|---|---|
| Cuotas y mercados | Betano (API de la página) | 12-dic 01:03 | 46 de 47, 0 errores, 0 avisos. Central Coast–Brisbane no se releyó (empezó 01:00): conserva la lectura del 11-dic 18:24 |
| Alineaciones | Sofascore `/lineups`; Flashscore «Predicted lineups» | 01:02 y 01:20 | **47 de 47 con once**: 1 oficial (Central Coast), 44 probables de Sofascore, 2 probables de Flashscore (Melbourne Victory–Newcastle, Csíkszereda–Farul). Detalle: `onces_lectura_0102.md` |
| Árbitros | Flashscore `df_sui` + Sofascore + ValueStats | 01:05–01:15 | **45 de 47** con árbitro e historial (ayer 33). Palmeiras–Sundowns solo lo da Sofascore |
| Previas | Flashscore | 01:15 | Las 29 sin previa guardada siguen sin previa humana (solo texto de IA o nada); quedan las 18 del 11-dic |
| Noticias con pronósticos | Flashscore UK | 01:20 | 1: Premier J15 (F. Monkhouse) → `noticias/premier-j15-monkhouse.json`: Liverpool–Leeds X2 y City–Chelsea ambos marcan Sí. Sin verificar, no es recomendación |
| Precio real de los mini BB | Betano `mc-leg` | 01:29 | 7 de 8 combos registrados (Central Coast ya había empezado) |

## Cuotas que más se movieron (11-dic ≈18:25 → 12-dic 01:03)
- **Rosario Central–River:** Central 4,15 → **2,85**, River 2,00 → **2,62**; se movió igual en doble oportunidad, empate no válido y tiempos. No se encontró la causa. Es la **final del Clausura en sede neutral** (La Plata): la ficha y el modelo tratan a Central como local.
- New England–Charlotte, remates Menos 25,5: 2,25 → 2,67. Heerenveen–Go Ahead, remates Go Ahead Más 15,5: 3,80 → 4,80. Málaga–Barcelona, fueras de juego Barça Más 2,5: 2,37 → 3,05. Todas las demás en `cambios_cuotas.json` y en el dashboard.

## Mini BB registrados: precio real releído (01:29)
Melbourne 2,65 → 2,57 · Erzurum 2,75 → 2,80 · Csíkszereda 2,90 → 2,92 · Preston 2,45 → 2,47 · QPR 2,37 → 2,37 · Stoke 2,47 → 2,47 · Neom 2,75 → 2,77. El precio registrado no se cambió (es el que se envió); la relectura va en el campo `releido`. Se corrigió la fecha de lectura original, que decía 12-dic 19:45 y era **11-dic** 19:45.

## Cambios que conviene saber
- Al-Nassr–Al-Shabab: ahora **11:00** (antes 12:30).
- Manchester City–Chelsea: Chelsea sin João Pedro ni Jorrel Hato. Liverpool–Leeds: Nmecha en duda. Lens: entra Baidoo, fuera Chávez. Rosario: el probable de Sofascore pone a Campaz, pero Infobae (11-dic) lo da en duda.
- Guion de US Lecce–Sassuolo: se quitó «tarjetas menos de 4,5» (la cuota bajó a 1,34, por debajo de 1,35).

## Lo que falta y por qué
- **Árbitro sin anunciar (2):** Neom–Al-Taawoun y Al-Nassr–Al-Shabab. Se probó Flashscore `df_sui` (sin árbitro), Sofascore `/event` (sin árbitro) y búsqueda web en árabe (nada).
- **Onces oficiales:** solo Central Coast. Releer ≈ 1 h antes de cada partido.
- **Jugadores sin historial:** Alexander Meyer (Dortmund) y Dhari Sayyar Al-Anazi (Al-Shabab) no jugaron en los últimos 10: no se recomiendan sus líneas. Samson Baidoo se agregó.
- Betano recortó plantillas en algunos partidos (30–68 líneas de jugador por partido; Palmeiras pasó de 83 a 51). Sin escaleras rotas.
- Árbitros con muestra corta: Alpaslan Sen (6 partidos), Kelly S. (12). ValueStats no da faltas sin cuenta.
- No se releyeron las tablas de posiciones (son las del 11-dic ≈18:30). Sin contraste de estadísticas de equipo Sofascore–Flashscore.

## Pipeline
`correr_jornada.py` el 12-dic ≈ 01:10–01:30 (más una regeneración de guiones e informe ≈ 01:36): 47 entradas, 47 fichas, 47 modelos, 43.769 líneas en `registro/lineas.csv` (reemplazan las de ayer, que no tenían apuestas ni resultados), 55 predicciones de guion todas ≥ 1,35, `cambios_cuotas.json`, `informe.html`. `registro/sugerencias.csv` no se tocó.

---

# (Historial) Etapa 1 (recolección) hecha el 11-dic-2026, 18:20–20:30 Bogotá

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
