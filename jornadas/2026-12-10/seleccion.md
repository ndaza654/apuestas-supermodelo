# Selección — jueves 10-dic-2026 (hora Bogotá) · PRELIMINAR

Hecha el 9-dic ≈ 21:50 con el calendario de Betano del 10-dic (124 partidos; `/api/sports/upcoming/calendar/FOOT/?day=1796878800000`) y la lectura de mercados de los 40 con más de 300 mercados o de Europa/Conference League (`mercados_dia.js`, una sola lectura, 0 errores). Chrome del usuario (ventana propia de Claude).

**Estado: solo se hizo la lectura de mercados y esta selección.** No se recolectó Sofascore, Flashscore, árbitros, tablas ni alineaciones: este chat no está vinculado al computador del usuario y sin el puente de archivos no se pueden bajar los datos del navegador al repo (los volúmenes no caben por el chat). Todo lo de abajo es lectura de Betano; el 10-dic no se debe analizar hasta completar la etapa 1.

## Qué ofrece Betano (los 36 de Europa/Conference + 4)
Todos los partidos de Europa League y Conference League traen goles, córners, tarjetas, tiros al arco, remates y **mercados de jugador de estadística** (remates, tiros al arco, faltas; asistencias; entradas solo en Anderlecht–Hoffenheim, Jagiellonia–Crystal Palace, Celje–Olympiacos, Leverkusen–Besiktas, Milan–Sunderland, Bournemouth–Plzen y Benfica–OFI Creta). Sin faltas de jugador: Kuopio–CSKA Sofia y Egnatia–Zalgiris. Los de Arabia (Pro League) traen goles, córners, tarjetas y remates/tiros al arco de jugador (sin faltas). Cruz Azul–Chivas: goles, córners, tarjetas, remates y tiros al arco de jugador, sin faltas ni entradas.

## Nivel A propuesto — a fondo (14): historial por jugador obligatorio (regla del 14-nov)
| Hora | Partido | Competición | Mercados Betano leídos |
|---|---|---|---|
| 12:45 | Olympique Marseille – Celta de Vigo | Europa League | 518 |
| 12:45 | RSC Anderlecht – Hoffenheim | Europa League | 545 |
| 12:45 | Jagiellonia Bialystok – Crystal Palace | Europa League | 536 |
| 12:45 | Hapoel Beer Sheva – Juventus | Europa League | 483 |
| 12:45 | NK Celje – Olympiacos | Europa League | 533 |
| 12:45 | AC Omonia – Celtic | Europa League | 496 |
| 15:00 | Bayer Leverkusen – Besiktas | Europa League | 547 |
| 15:00 | Olympique Lyon – Union Saint-Gilloise | Europa League | 518 |
| 15:00 | AC Milan – Sunderland | Europa League | 565 |
| 15:00 | AFC Bournemouth – Viktoria Plzen | Europa League | 532 |
| 15:00 | SL Benfica – OFI Creta | Europa League | 571 |
| 15:00 | Real Sociedad – Uniao Torreense | Europa League | 493 |
| 15:00 | Brighton – AS Mónaco | Europa League | 480 |
| 15:00 | Red Bull Salzburg – Sparta Praga | Europa League | 529 |
Criterio provisional (solo Betano): clubes de ligas grandes o con mercados de entradas, y los 15:00 por tener más mercados. **Falta lo que de verdad decide** (tabla de la fase de liga, qué se juega, estadísticas de 10 partidos con ≥ 8 por equipo, árbitro, onces): la lista se confirma o se cambia al recolectar.

## Nivel B — mercados de equipo y jugador, para ver si la recolección alcanza
Conference League 12:45: Trabzonspor–Jablonec, Kuopio–CSKA Sofia, FC Copenhague–Lugano, Riga–Atalanta, Brann–Braga, Getafe–Inter Club d'Escaldes, Iberia 1999–Estrella Roja, Friburgo–Panathinaikos, Lincoln Red Imps–Midtjylland, Ararat-Armenia–NEC (Europa), Rennes–Dinamo Zagreb (Europa), AZ Alkmaar–Sturm Graz (Europa). 15:00: Lech Poznan–Ferencvaros, Levski Sofia–Lillestrom, Thun–Gent, Egnatia–Zalgiris, Mjällby–Pafos, Sint-Truiden–Ajax, Aarhus–Twente, Hajduk Split–Nordsjælland, Hearts–Borac. Otros: Kairat–Universitatea Craiova (Conference, 10:30), Cruz Azul–Chivas (Liga MX, 21:00), Pro League de Arabia (Abha–Al Riyadh 07:30, Al Faisaly–Al Khaleej 09:45, Diriyah–Al Fayha 12:30).

## Fuera de la selección
Los otros 84 partidos del día (Egipto, Arabia 2.ª, Uganda, Túnez, Israel, Escocia, etc.) traen 24–140 mercados, sin mercados de jugador de estadística; no se recolectan.

## Límites
Una sola lectura de Betano (≈ 21:45 del 9-dic): sin CLV ni precio real de Bet Builder. Selección sin leer Sofascore/Flashscore. Los mercados «leídos» son los distintos que entrega la API por partido (unión de varias pestañas), no el total anunciado.
