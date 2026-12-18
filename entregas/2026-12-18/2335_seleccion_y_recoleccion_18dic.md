> Entrega del 17-dic-2026 ≈ 23:35 (Bogotá). Selección y recolección (etapa 1) del viernes 18-dic. Cuotas de Betano: una sola lectura ≈ 22:51 del 17-dic. Límites: sin onces oficiales, sin guion, sin análisis; árbitro no anunciado en 4 partidos; ver abajo.

# Estado de la recolección · 18-dic-2026 (viernes)

Recolección hecha el 17-dic entre ≈ 22:45 y 23:30 hora Bogotá. **Una sola lectura de cuotas (Betano ≈ 22:51)**; sin onces oficiales todavía (salen ≈ 1 h antes de cada partido). Sin análisis ni combinadas: solo datos, fichas, ranking y registro de líneas (`registro/lineas.csv`: 12.449 líneas de esta jornada).

## Selección (16 partidos; la propuso Claude, el usuario no dio criterio)
Se leyó el calendario de Betano del día (241 partidos) y los mercados de los 34 con ≥ 200 mercados. Se tomaron los que ofrecen **goles + córners + tarjetas** (y jugadores de estadística salvo Niza y Verona). Fuera: Eerste Divisie (córners y goles solamente), Cottbus–Kiel y Nürnberg–Osnabrück (sin tarjetas), Vancouver–New England (sin tarjetas), J1 League y Coimbra–AVS (sin tarjetas), Istra–Osijek, Köln–Waldhof y las ligas menores con < 150 mercados.

| Hora | Partido | Liga | Betano ofrece | Árbitro | Once | Previa Flashscore | Historial jugadores |
|---|---|---|---|---|---|---|---|
| 03:40 | Sydney FC – Perth Glory | A-League | equipo + jugador | Danaskos T. (ValueStats 38 partidos) | sin publicar | no | sí (34 de 54 guardados: sin once, toda la plantilla) |
| 08:00 | Al-Khaleej – Diriyah | Saudi Pro League J16 | equipo + jugador | **no anunciado** | probable | no | sí (20 de 22) |
| 09:45 | Al Taawoun – Al Faisaly | Saudi Pro League J16 | equipo + jugador | **no anunciado** | probable | no | sí (21 de 22) |
| 10:00 | Farul Constanța – Arges | SuperLiga Rumanía J20 | equipo + jugador | **no anunciado** | sin publicar | no | sí (31 de 49: toda la plantilla) |
| 12:00 | Niza – Toulouse | Coupe de France (ronda de 64) | goles, córners, tarjetas, resultado, goleador | Pignard J. (117) | sin publicar | no | no necesita |
| 12:00 | Amedspor – Göztepe | Süper Lig J16 | equipo + jugador | Çakır O. (59, asignación manual) | probable | no | sí (22 de 22) |
| 12:00 | Kasımpaşa – Fenerbahçe | Süper Lig J16 | equipo + jugador | Ergün O. (50, asignación manual) | probable | no | sí (21 de 22) |
| 12:30 | Frosinone – Lazio | Serie A J16 | equipo + jugador + parejas | Sozza S. (122) | probable | **humana**: Más 3,5 goles | sí (23 de 23) |
| 13:00 | CFR Cluj – Corvinul | SuperLiga Rumanía J20 | equipo + jugador | **no anunciado** | sin publicar | no | sí (31 de 46: toda la plantilla) |
| 14:00 | Telstar – Willem II | Eredivisie J17 | equipo + jugador | Bos A. (124) | probable | no | sí (21 de 22) |
| 14:30 | Bayern – Werder | Bundesliga J14 | equipo + jugador + parejas | Gerach T. (72) | probable | **humana**: Bayern gana y marca en el 1T | sí (22 de 22) |
| 14:30 | Verona – Cremonese | Serie B J18 | goles, córners, tarjetas, resultado, goleador | Galipò S. (69) | probable | no | no necesita |
| 14:45 | Lecce – Inter | Serie A J16 | equipo + jugador + parejas | Sacchi J. L. (84) | probable | **humana**: Inter gana sin recibir gol | sí (21 de 21) |
| 14:45 | Antwerp – OH Leuven | Pro League J15 | equipo + jugador | D'hondt L. (125) | probable | no | sí (21 de 22) |
| 15:00 | West Brom – Sheffield Utd | Championship J22 | equipo + jugador | Donohue M. (139) | probable | no | sí (23 de 24) |
| 23:00 | Wellington – Auckland | A-League J9 | equipo + jugador | Kersey A. (78) | sin publicar | no | sí (28 de 51: toda la plantilla) |

Historial por jugador (regla del 14-nov y del 4-dic): Sofascore, 10 partidos por equipo, solo once probable + dudosos; sin once publicado se guarda toda la plantilla. El archivo de cobertura está en `sofascore/LEEME.md`.

## Fuentes leídas
- **Betano** (cuotas de los 16, sin avisos de escaleras inválidas): 53–176 líneas de equipo por partido; Niza 37 y Verona 45 líneas de jugador (solo goleador/tarjeta).
- **Sofascore** (equipo, jugadores, onces, tablas, pregame-form): 16 de 16. Kasımpaşa–Fenerbahçe no salía con los nombres sin tilde: se leyó con «Kasımpaşa»/«Fenerbahçe».
- **Flashscore** (10 + 10 y directos): 16 de 16. Contraste con Sofascore: iguales 281–320 de cada 284–320 celdas; diferencias > 1 en CFR Cluj (12; Concordia Chiajna, Universitatea Cluj, Politehnica Timișoara: tackles y faltas) y Antwerp–OH Leuven (12; partido del 6-dic: remates, tiros al arco, faltas) — las filas con diferencia no cambian la regularidad de 7 de 10 salvo revisión en la ficha.
- **ValueStats** (árbitros): 12 de 12 anunciados. Amedspor y Kasımpaşa necesitaron asignación manual (ValueStats escribe «Türkiye» y el script filtraba «Turkey»).
- **Previas Flashscore:** 3 humanas (Frosinone–Lazio, Bayern–Werder, Lecce–Inter); en 8 partidos (Sydney, Al-Khaleej, Al Taawoun, Amedspor, Kasımpaşa, Telstar, Antwerp, West Brom) la página solo trae el texto «generated using AI», que no es previa, y en 5 (Farul, Niza, Cluj, Verona, Wellington) no hay previa; esos no se recolectan (`previas_flashscore/_lista.json`).

## Límites que se declaran
- **Árbitro no anunciado** (ni Flashscore ni Sofascore): Al-Khaleej, Al Taawoun, Farul y CFR Cluj. El análisis lo declara, no lo inventa.
- **Onces:** probables en 11 partidos; **sin publicar** en Sydney, Farul, Niza, Cluj y Wellington (se guardó toda la plantilla; si el oficial trae a alguien sin historial, esas líneas no se recomiendan hasta releerlo). Los oficiales salen ≈ 1 h antes: releer cuotas y onces antes de jugar.
- **Jugadores con pocos partidos:** Cluj 31 de 46, Farul 31 de 49, Sydney 34 de 54 y Wellington 28 de 51 con ≥ 5 apariciones (mercado de jugador solo con once leído).
- **Sin estadísticas:** Amedspor 2 de 20 y Kasımpaşa 2 de 20 partidos recientes sin estadísticas en ninguna fuente (Süper Lig; probadas Sofascore y Flashscore).
- **BB Boost:** la API de Betano no marca qué partido lo lleva; si dices cuál es, se lee su precio real.
- **Contexto:** las notas salen de la tabla de Sofascore + previa humana + árbitro + ausentes del once probable. «Necesita ganar» es lectura de la posición (no un dato de la fuente). **No hay `guion` escrito** ni rotación leída: se hace al analizar cada partido. Eliminatoria única en Niza–Toulouse (Coupe de France): los mercados se liquidan a los 90 minutos (verificar en el cupón).
- Betano liquida con Opta; Sofascore y Flashscore cuentan «entradas» distinto; Flashscore no trae faltas recibidas.
- Fecha de la «hora» del once: todos los probables son de Sofascore ≈ 22:53–23:10 del 17-dic.

## Qué falta para analizar (no se hizo)
Relectura de cuotas y onces oficiales, guion por partido, agentes por mercado, combinadas, BB Boost y mini BB (se arman cuando digas partidos).

---

## Enfoque de mercados (borrador)

- **Cuándo pesan los mercados de jugador:** solo con once leído; hoy hay 5 partidos sin once publicado (Sydney, Farul, Niza, Cluj, Wellington) y el resto con probable de Sofascore (22:53–23:10 del 17-dic). Releer ≈ 1 h antes.
- **Partidos A (≥ 4 familias con «cumple» a cuota ≥ 1,35, sin alerta):** Sydney–Perth (03:40), Farul–Arges (10:00), Telstar–Willem II (14:00), Bayern–Werder, Antwerp–Leuven y Lecce–Inter (14:30–14:45). Regularidad más contexto: Bayern (4.º, local contra el 7.º), Lecce–Inter (15.º contra el 2.º, previa humana: Inter gana sin recibir gol), Telstar–Willem II (16.º contra 18.º, descenso).
- **Contexto sin números fuertes:** Frosinone–Lazio (6.º en casa invicto contra el líder invicto y mejor visitante; previa humana Más 3,5 goles) y Kasımpaşa–Fenerbahçe (6.º contra 5.º, 27 pts cada uno) pesan por contexto aunque la regularidad dé pocas líneas.
- **Tarjetas:** árbitros de promedio alto: Galipò (Verona–Cremonese, 5,99 amarillas por partido en ValueStats), Ergün (4,94); bajos: Bos (3,02) y Danaskos (3,84).
- **Copa (Niza–Toulouse):** eliminatoria única; los mercados se liquidan a los 90 minutos; Betano no ofrece mercados de remates ni de jugadores de estadística.
- Los criterios son reglas generales de tipsters y medios sin resultados verificados; el colchón es informativo y no excluye ninguna línea.
