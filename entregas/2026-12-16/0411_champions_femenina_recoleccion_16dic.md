# Recolección de la Champions femenina del 16-dic (9 partidos)

**Fecha y hora:** miércoles 16-dic-2026, 04:11 Bogotá. Pedido del usuario (03:45): «Recolecta los de las champions femenina también».
**Cuotas:** Betano, una sola lectura ≈ 03:47 Bogotá (hash verificado). Sin relectura ni CLV.
**Sin análisis con agentes ni combinadas:** solo etapa 1 + `correr_jornada.py` (fichas, ranking, líneas, informe base).

## Qué se recolectó (9 de 9, jornada 6 de la fase de liga, todos a las 15:00 Bogotá)
Roma–Real Madrid · Bayern–Barcelona · Køge–Benfica · Inter–Arsenal · PSG–Juventus · Servette–Paris FC · Man City–Austria Wien · Lyon–Häcken · Leuven–Chelsea.

| Dato | Fuente | Cobertura |
|---|---|---|
| Mercados y cuotas | Betano | 9/9; solo goles, córners, tarjetas (equipo) y goleadora (`anota`): 27–55 líneas de equipo, 36–47 de jugadora |
| Últimos 10 por equipo + directos + árbitra + estadio | Flashscore | 9/9, forma 10/10; directos: Roma 1, Bayern 5, PSG 2, Servette 1, el resto 0; Servette y Leuven con 2 partidos sin estadísticas |
| Equipo y jugadoras, once, ausentes | Sofascore | 9/9, forma 10/10; 41–50 jugadoras por partido (sin once publicado se guarda toda la plantilla) |
| Árbitras | ValueStats | 8/9 (Pesu, Roma–Real Madrid: sin candidato); muestras cortas (3–10 partidos) salvo Huerta de Aza y Ferrieri Caputi (82, probablemente con partidos masculinos) |
| Tabla y qué se juega | Sofascore + Flashscore | 9/9 |
| Historial de goleadoras (últimos 10 de cada equipo) | Flashscore incidentes `df_su` | 18/18 equipos, 147 partidos, 512 goles; hash 790009615 verificado; cruce con la línea `anota` de Betano 11–18 por equipo |
| Previas Flashscore | Flashscore | ninguno de los 9 trae PREVIEW |

## Tabla tras 5 jornadas
1 Barcelona 13 pts (26-3) · 2 Lyon 13 (22-0) · 3 Bayern 11 · 4 Chelsea 11 · 5 City 9 · 6 Real Madrid 9 · 7 Juventus 9 · 8 Arsenal 8 · 9 Roma 7 · 10 Benfica 6 · 11 PSG 5 · 12 Paris FC 5 · 13 Køge 4 · 14 Inter 4 · 15 Servette 3 · 16 Häcken 2 · 17 Leuven 2 · 18 Austria Wien 1. Los cortes exactos de cuartos y playoffs no se leyeron (la leyenda de Flashscore solo dice «Promotion – QF» y «Promotion – Play Offs 1/8»).

## Selección con todos los partidos (22)
Niveles A 9 · B 6 · C 7. De la Champions femenina, con la regularidad: Inter–Arsenal, Leuven–Chelsea y PSG–Juventus 2 familias con «cumple»; Roma–Real Madrid, Bayern–Barça, Lyon–Häcken y Servette–Paris FC 1. Filtro mini BB: 2 partidos candidatos de 22 (32 patas pasan). `analisis.json`: 519 líneas con «cumple», 109 protecciones, 33 sencillas 1,50–1,99, 6 combinadas, 149 sugerencias. `informe.html` con 22 partidos y 10.183 líneas.

## Enfoque de mercados (Champions femenina)
Betano no ofrece remates, tiros al arco ni faltas: pesan goles, córners y goleadora. Barcelona y Lyon dominan la tabla; City y Chelsea reciben a los últimos de la tabla; PSG recibe a una Juventus con más puntos. Roma–Real Madrid, Bayern–Barça y Lyon–Häcken no traen predicción de guion con cuota ≥ 1,35. Detalle en `jornadas/2026-12-16/enfoque.md`.

## Límites
- Onces y ausentes sin publicar en los 9; una sola lectura de cuotas.
- Estadios con discrepancias entre Flashscore y Sofascore en Bayern, Køge, Inter, PSG, City, Lyon y Leuven.
- Goleadoras sin minutos ni titularidad: «sin gol» no prueba que jugó; las líneas `anota` sin coincidencia de nombre quedan sin historial.
- Noticias/pronósticos de Flashscore no revisados; no hay previas. Criterios de tipsters sin resultados verificados.
- No recolectados (10 candidatos): Gamba–Kashiwa, Kashima–Machida, GVVV–Feyenoord, Hoek–AZ, FC Reddis–Real Sociedad, Sant Andreu–Valencia, Rayo Majadahonda–Osasuna, Mirandés–Deportivo, Marítimo–Lusitânia, Jagiellonia–Pogoń.
