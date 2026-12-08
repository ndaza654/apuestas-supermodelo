# Córners para BB Boost — Aston Villa–PSG (el otro partido va en su propio archivo) (8-dic-2026, 15:00 Bogotá)

Lectura hecha el 8-dic con: `estrategias/corners.md`, fichas, `contexto/`, `notas/`, `arbitros/`, `alineaciones_sofascore/` (once PROBABLE de Sofascore leído el 7-dic en la noche; el oficial sale ≈14:00 y NO se ha usado) y cuotas de Betano leídas **8-dic 02:12 UTC (= 7-dic 21:12 Bogotá)**: una sola lectura, las cuotas pueden haberse movido (varias patas están pegadas a 1,50). No se excluyó ninguna línea.

**Límites que valen para todo el documento**
- Muestra: últimos 10 de cada equipo (cualquier sede), Sofascore. Barcelona–City: **0 directos** en la ficha (el feed de Sofascore trae 6 de 2014–2016, no se cuentan: otra plantilla, otra época). Villa–PSG: 3 directos (12-ago-2026 Supercopa, abr-2025 x2).
- «Cumple» = ≥7 de 10 en AMBOS equipos. **Ninguna de las patas de córners con cuota ≥1,50 de estos dos partidos cumple**; lo que sigue es un ranking por cercanía y por contexto, no una validación.
- **1T/2T:** la ficha NO trae estadística por tiempo (así que no hay «cumple» oficial). Aparte, el JSON de Sofascore (`sofascore/<clave>.json`, `forma[].stats_1t.c`) sí guarda córners del 1T; el 2T lo saqué restando (total − 1T). Esas columnas 1T/2T son **lectura propia, fuera del pipeline y sin validar**; úsese como matiz. Betano no ofrece 1T/2T por equipo.
- Filas enteras de 1T (1.0, 2.0, 3.0, 4.0…) están repetidas por el extractor con las cuotas de la media vecina: se omiten (regla «Líneas jugables»); solo x,5.
- «Frec. 20» = veces que el total/lado se dio en los 20 partidos juntos (10+10), una frecuencia cruda, NO la probabilidad del modelo; «p modelo» y «EV modelo» vienen de `registro/lineas.csv` (modelo de goles-córners; fuera de muestra no le gana al precio).
- Faltan posesión y centros (la ficha dice «sin datos de estilo»): puntos 1–2 de la ficha de córners solo con xG y remates.
- Una BB de 3 patas solo de córners NO llega a 5,00 con estas cuotas (producto ≈ 3,8–4,3) y Betano además reduce el precio cuando las patas se parecen: las patas de córners sirven como UNA o DOS patas de un combo mixto.

---

# Aston Villa – Paris Saint-Germain (Champions, fecha 6; Villa Park; árbitro Hernández)

Modelo 26/24/50 %, goles esperados ≈ 3,5. Córners esperados: Villa 4,60 + PSG 5,30 = **9,90** (línea principal 9,5). 3 directos.

## Las 3 mejores patas de córners (ninguna cumple 7 de 10 en ambos)

| # | Pata | Cuota | X de 10 L / V | Directos | Esperado · colchón | p modelo · EV | Cumple |
|---|---|---|---|---|---|---|---|
| 1 | **Total Más 8,5** | 1,55 | totales de Villa >8,5: **8**; de PSG: **5** | 2 de 3 (2, 10, 10) | 9,90 · +1,40 | 61 % · −5 % | no (5) |
| 2 | **Villa córners Más 3,5** | 1,57 | Villa hace ≥4: **7**; PSG concede ≥4: **6** | 1 de 3 (Villa 2, 5, 1) | 4,60 · +1,10 | 60 % · −6 % | no (6) |
| 3 | **PSG córners Más 4,5** | 1,57 | Villa concede ≥5: **6**; PSG hace ≥5: **7** | 2 de 3 (PSG 0, 5, 9) | 5,30 · +0,80 | 60 % · −6 % | no (6) |

Reservas: 1T Más 4,5 @1,93 (Villa-partidos 7, PSG-partidos 6; esp 5,25, col +0,75; p modelo 46 % contra 65 % de frecuencia: lectura propia sin validar); 2T Menos 5,5 @1,53 (5/9; col +0,85); total Más 9,5 @1,93 (6/4); PSG Menos 5,5 @1,67 (5/5); Villa Menos 4,5 @1,62 (4/8).
Por debajo de 1,50 (fuera de BB): total Menos 10,5 @1,47; 1T Más 3,5 @1,42 (8/7, esp 5,25); PSG Menos 6,5 @1,35; 2T Más 3,5 @1,31.

**Las tres patas 1–3 se solapan casi del todo** (Villa ≥4 y PSG ≥5 ya dan ≥9): en un mismo combo valen como una sola apuesta con tres precios; Betano recorta el precio BB. Sirven mejor una o dos de ellas combinadas con otras familias.

Por sede (n=5 cada una, pistas): Villa en casa hace ≥4 córners en 5 de 5, pero PSG de visitante concede ≥4 en 3 de 5; PSG de visitante hace ≥5 en 4 de 5, Villa en casa concede ≥5 en 3 de 5; total >8,5: Villa en casa 5 de 5, PSG fuera 3 de 5.

## Lectura de córners (los 11 puntos)

| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tiene la pelota | PSG favorito (modelo 50 %). xG a favor/en contra PSG 2,38/1,30, remates 18,2/11,0; Villa 1,68/1,61, remates 14,2/13,9. Directo del 9-abr-2025: PSG 29 remates y 9 córners contra 7 y 1. Posesión: sin dato | Domina PSG; los dos tienen córners propios altos (Villa 5,8, PSG 5,7) **+** |
| 2 | Estilo, centros | Sin centros (la ficha dice «sin datos»). Probable Villa: laterales Cash y Maatsen, Alysson/Manzambi/McGinn, Jackson solo arriba. PSG: Hakimi y Mendes de laterales, ataque Dembélé–F. Torres–Mayulu | sin dato |
| 3 | Qué concede el rival | Villa concede 4,9 (alto); PSG concede 3,4 (bajo). Villa hace 5,8 y PSG 5,7 | PSG Más **+**; Villa Más **−** moderado |
| 4 | Marcador y gol temprano | Ritmo «abierto» (3,5 goles). Si PSG se adelanta baja el ritmo, pero Villa necesita ganar y empuja (el contexto lo marca). Los últimos 3 partidos de PSG: 11,3 córners contra 9,1 de promedio (sube) | **+** moderado |
| 5 | Partido muy desigual | Moderado (50 vs 26 %): se suman los esperados (4,60 + 5,30) | neutro |
| 6 | Alineación (probable, no oficial) | Villa 4-2-3-1: Suzuki; Cash, Lindelöf, Torres, Maatsen; Gomes, Kamara; Alysson, McGinn, Manzambi; Jackson. Bajas: Onana, Ruggeri; Mings duda. PSG 4-3-3: Safonov; Hakimi, Marquinhos, Pacho, Mendes; Zaïre-Emery, Neves, Vitinha; Dembélé, F. Torres, Mayulu. Bajas: Doué, F. Ruiz, Kvaratskhelia (extremos/medio creativo): menos juego por fuera en PSG | PSG córners **−** leve; Villa sin efecto claro |
| 7 | Qué se juegan | Villa 11.º necesita ganar; PSG 2.º le sirve el empate | Villa **+**, PSG **−** |
| 8 | Clima/cancha | No se recolecta | sin dato |
| 9 | Liga y nivel | PSG: 7 de 10 son Ligue 1 (Lorient, Troyes, Le Havre, Toulouse, Nice, Lyon, Strasbourg), así que su 3,4 concedido está bajo por el nivel de rivales. Sus 3 partidos de Champions de los 10 (Roma, Villarreal, Barça): 3, 8 y 2 córners propios. Villa: Premier | cautela para PSG Más (n=3 en Champions) |
| 10 | Regularidad y directos | Ver tabla. Directos: totales 2 / 10 / 10 (promedio 7,3 según el contexto del repo); Supercopa (2-0 córners, 12-ago-2026) muy baja | ninguna pata ≥1,50 cumple; directos favorecen Más 8,5 (2 de 3) |
| 11 | Línea y cuota | Principal 9,5 (Más 1,93 / Menos 1,82); esperado 9,90 | colchón +0,4 en 9,5; EV modelo −5 % |

Árbitro Hernández: 5,3 amarillas y 0,4 rojas por partido en sus últimos 20 (6,1 puntos), 10 penales en 20; muchos parones, sin dato del efecto en córners.

## Cómo afecta el once probable (el oficial sale ≈14:00: reevaluar)
- **Total Más 8,5 / Villa Más 3,5:** a favor por Cash/Maatsen con Alysson y Manzambi abiertos y Jackson de referencia; reevaluar si Mings juega o cambian los extremos.
- **PSG Más 4,5:** a favor Hakimi/Mendes; en contra la ausencia de Doué y Kvaratskhelia (menos regate y centro desde la banda) y que le sirve el empate. Si el oficial trae extremos distintos de los del probable, reevaluar; si viene más cerrado, empeora.

## Predicción comprobable para el `guion` (la actual está vacía)
- `{"tipo":"corners_mas","linea":8.5}` (cuota 1,55) · `{"tipo":"corners_equipo_mas","equipo":"local","linea":3.5}` (1,57) · `{"tipo":"mas_corners","equipo":"visitante"}` (PSG con más córners que Villa; esperado 5,30 vs 4,60; sin cuota directa).

## Todas las líneas de córners de Betano (solo x,5; «L» = Villa, «V» = PSG; en equipo, L/V son: rival que concede / equipo que hace)

**Total** (esperado 9.90)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 4.5 | 1.03 | 10 de 10 | 10 de 10 | +5.40 | 100 % | 96 % | -1 % | SÍ | no |
| Menos 4.5 | 10.25 | 0 de 10 | 0 de 10 | -5.40 | 0 % | 4 % | -59 % | no | sí |
| Más 5.5 | 1.07 | 10 de 10 | 9 de 10 | +4.40 | 95 % | 91 % | -2 % | SÍ | no |
| Menos 5.5 | 7.3 | 0 de 10 | 1 de 10 | -4.40 | 5 % | 9 % | -36 % | no | sí |
| Más 6.5 | 1.15 | 9 de 10 | 7 de 10 | +3.40 | 80 % | 84 % | -4 % | SÍ | no |
| Menos 6.5 | 4.9 | 1 de 10 | 3 de 10 | -3.40 | 20 % | 16 % | -21 % | no | sí |
| Más 7.5 | 1.3 | 9 de 10 | 6 de 10 | +2.40 | 75 % | 74 % | -4 % | no | no |
| Menos 7.5 | 3.3 | 1 de 10 | 4 de 10 | -2.40 | 25 % | 26 % | -13 % | no | sí |
| Más 8.5 | 1.55 | 8 de 10 | 5 de 10 | +1.40 | 65 % | 61 % | -5 % | no | sí |
| Menos 8.5 | 2.37 | 2 de 10 | 5 de 10 | -1.40 | 35 % | 39 % | -8 % | no | sí |
| Más 9.5 | 1.93 | 6 de 10 | 4 de 10 | +0.40 | 50 % | 49 % | -6 % | no | sí |
| Menos 9.5 | 1.82 | 4 de 10 | 6 de 10 | -0.40 | 50 % | 51 % | -6 % | no | sí |
| Más 10.5 | 2.55 | 6 de 10 | 4 de 10 | -0.60 | 50 % | 36 % | -7 % | no | sí |
| Menos 10.5 | 1.47 | 4 de 10 | 6 de 10 | +0.60 | 50 % | 64 % | -6 % | no | no |
| Más 11.5 | 3.4 | 4 de 10 | 3 de 10 | -1.60 | 35 % | 26 % | -10 % | no | sí |
| Menos 11.5 | 1.29 | 6 de 10 | 7 de 10 | +1.60 | 65 % | 74 % | -5 % | no | no |
| Más 12.5 | 4.75 | 2 de 10 | 2 de 10 | -2.60 | 20 % | 18 % | -15 % | no | sí |
| Menos 12.5 | 1.16 | 8 de 10 | 8 de 10 | +2.60 | 80 % | 82 % | -5 % | SÍ | no |
| Más 13.5 | 6.5 | 2 de 10 | 1 de 10 | -3.60 | 15 % | 12 % | -23 % | no | sí |
| Menos 13.5 | 1.09 | 8 de 10 | 9 de 10 | +3.60 | 85 % | 88 % | -4 % | SÍ | no |
| Más 14.5 | 8.5 | 1 de 10 | 0 de 10 | -4.60 | 5 % | 7 % | -38 % | no | sí |
| Menos 14.5 | 1.05 | 9 de 10 | 10 de 10 | +4.60 | 95 % | 93 % | -3 % | SÍ | no |

**Local** (esperado 4.60)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 1.5 | 1.07 | 8 de 10 | 8 de 10 | +3.10 | 80 % | 91 % | -3 % | SÍ | no |
| Menos 1.5 | 7.5 | 2 de 10 | 2 de 10 | -3.10 | 20 % | 9 % | -32 % | no | sí |
| Más 2.5 | 1.23 | 7 de 10 | 8 de 10 | +2.10 | 75 % | 77 % | -5 % | SÍ | no |
| Menos 2.5 | 3.9 | 3 de 10 | 2 de 10 | -2.10 | 25 % | 23 % | -12 % | no | sí |
| Más 3.5 | 1.57 | 7 de 10 | 6 de 10 | +1.10 | 65 % | 60 % | -6 % | no | sí |
| Menos 3.5 | 2.32 | 3 de 10 | 4 de 10 | -1.10 | 35 % | 40 % | -7 % | no | sí |
| Más 4.5 | 2.2 | 6 de 10 | 2 de 10 | +0.10 | 40 % | 42 % | -9 % | no | sí |
| Menos 4.5 | 1.62 | 4 de 10 | 8 de 10 | -0.10 | 60 % | 58 % | -5 % | no | sí |
| Más 5.5 | 3.35 | 6 de 10 | 0 de 10 | -0.90 | 30 % | 26 % | -11 % | no | sí |
| Menos 5.5 | 1.3 | 4 de 10 | 10 de 10 | +0.90 | 70 % | 74 % | -4 % | no | no |
| Más 6.5 | 5.2 | 6 de 10 | 0 de 10 | -1.90 | 30 % | 15 % | -20 % | no | sí |
| Menos 6.5 | 1.14 | 4 de 10 | 10 de 10 | +1.90 | 70 % | 85 % | -4 % | no | no |
| Más 7.5 | 7.8 | 3 de 10 | 0 de 10 | -2.90 | 15 % | 9 % | -34 % | no | sí |
| Menos 7.5 | 1.06 | 7 de 10 | 10 de 10 | +2.90 | 85 % | 91 % | -3 % | SÍ | no |

**Visitante** (esperado 5.30)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 2.5 | 1.1 | 8 de 10 | 9 de 10 | +2.80 | 85 % | 88 % | -3 % | SÍ | no |
| Menos 2.5 | 6.3 | 2 de 10 | 1 de 10 | -2.80 | 15 % | 12 % | -23 % | no | sí |
| Más 3.5 | 1.26 | 8 de 10 | 7 de 10 | +1.80 | 75 % | 75 % | -5 % | SÍ | no |
| Menos 3.5 | 3.65 | 2 de 10 | 3 de 10 | -1.80 | 25 % | 25 % | -10 % | no | sí |
| Más 4.5 | 1.57 | 6 de 10 | 7 de 10 | +0.80 | 65 % | 60 % | -6 % | no | sí |
| Menos 4.5 | 2.32 | 4 de 10 | 3 de 10 | -0.80 | 35 % | 40 % | -7 % | no | sí |
| Más 5.5 | 2.12 | 5 de 10 | 5 de 10 | -0.20 | 50 % | 44 % | -8 % | no | sí |
| Menos 5.5 | 1.67 | 5 de 10 | 5 de 10 | +0.20 | 50 % | 56 % | -6 % | no | sí |
| Más 6.5 | 3.05 | 3 de 10 | 4 de 10 | -1.20 | 35 % | 30 % | -10 % | no | sí |
| Menos 6.5 | 1.35 | 7 de 10 | 6 de 10 | +1.20 | 65 % | 70 % | -5 % | no | no |
| Más 7.5 | 4.55 | 1 de 10 | 3 de 10 | -2.20 | 20 % | 19 % | -15 % | no | sí |
| Menos 7.5 | 1.18 | 9 de 10 | 7 de 10 | +2.20 | 80 % | 81 % | -4 % | SÍ | no |
| Más 8.5 | 6.8 | 0 de 10 | 1 de 10 | -3.20 | 5 % | 11 % | -24 % | no | sí |
| Menos 8.5 | 1.08 | 10 de 10 | 9 de 10 | +3.20 | 95 % | 89 % | -4 % | SÍ | no |
| Más 9.5 | 9.5 | 0 de 10 | 1 de 10 | -4.20 | 5 % | 7 % | -35 % | no | sí |
| Menos 9.5 | 1.04 | 10 de 10 | 9 de 10 | +4.20 | 95 % | 93 % | -3 % | SÍ | no |

**1.er tiempo (total)** (esperado 5.25)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 1.5 | 1.04 | 10 de 10 | 10 de 10 | +3.75 | 100 % | 94 % | -2 % | SÍ | no |
| Menos 1.5 | 9.0 | 0 de 10 | 0 de 10 | -3.75 | 0 % | 6 % | -45 % | no | sí |
| Más 2.5 | 1.16 | 9 de 10 | 9 de 10 | +2.75 | 90 % | 82 % | -5 % | SÍ | no |
| Menos 2.5 | 4.75 | 1 de 10 | 1 de 10 | -2.75 | 10 % | 18 % | -13 % | no | sí |
| Más 3.5 | 1.42 | 8 de 10 | 7 de 10 | +1.75 | 75 % | 64 % | -9 % | SÍ | no |
| Menos 3.5 | 2.72 | 2 de 10 | 3 de 10 | -1.75 | 25 % | 36 % | -3 % | no | sí |
| Más 4.5 | 1.93 | 7 de 10 | 6 de 10 | +0.75 | 65 % | 46 % | -12 % | no | sí |
| Menos 4.5 | 1.82 | 3 de 10 | 4 de 10 | -0.75 | 35 % | 54 % | -1 % | no | sí |
| Más 5.5 | 2.87 | 4 de 10 | 3 de 10 | -0.25 | 35 % | 28 % | -18 % | no | sí |
| Menos 5.5 | 1.39 | 6 de 10 | 7 de 10 | +0.25 | 65 % | 72 % | -1 % | no | no |
| Más 6.5 | 4.55 | 3 de 10 | 3 de 10 | -1.25 | 30 % | 16 % | -27 % | no | sí |
| Menos 6.5 | 1.17 | 7 de 10 | 7 de 10 | +1.25 | 70 % | 84 % | -2 % | SÍ | no |
| Más 7.5 | 7.1 | 1 de 10 | 3 de 10 | -2.25 | 20 % | 8 % | -41 % | no | sí |
| Menos 7.5 | 1.08 | 9 de 10 | 7 de 10 | +2.25 | 80 % | 92 % | -1 % | SÍ | no |
| Más 8.5 | 9.75 | 0 de 10 | 1 de 10 | -3.25 | 5 % | 4 % | -61 % | no | sí |
| Menos 8.5 | 1.03 | 10 de 10 | 9 de 10 | +3.25 | 95 % | 96 % | -1 % | SÍ | no |

**2.º tiempo (total)** (esperado 4.65)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 1.5 | 1.03 | 10 de 10 | 10 de 10 | +3.15 | 100 % | 96 % | -1 % | SÍ | no |
| Menos 1.5 | 10.0 | 0 de 10 | 0 de 10 | -3.15 | 0 % | 4 % | -63 % | no | sí |
| Más 2.5 | 1.12 | 10 de 10 | 8 de 10 | +2.15 | 90 % | 89 % | -1 % | SÍ | no |
| Menos 2.5 | 5.7 | 0 de 10 | 2 de 10 | -2.15 | 10 % | 11 % | -34 % | no | sí |
| Más 3.5 | 1.31 | 9 de 10 | 5 de 10 | +1.15 | 70 % | 75 % | -1 % | no | no |
| Menos 3.5 | 3.25 | 1 de 10 | 5 de 10 | -1.15 | 30 % | 25 % | -20 % | no | sí |
| Más 4.5 | 1.67 | 6 de 10 | 2 de 10 | +0.15 | 40 % | 59 % | -2 % | no | sí |
| Menos 4.5 | 2.1 | 4 de 10 | 8 de 10 | -0.15 | 60 % | 41 % | -13 % | no | sí |
| Más 5.5 | 2.4 | 5 de 10 | 1 de 10 | -0.85 | 30 % | 41 % | -1 % | no | sí |
| Menos 5.5 | 1.53 | 5 de 10 | 9 de 10 | +0.85 | 70 % | 59 % | -10 % | no | sí |
| Más 6.5 | 3.65 | 3 de 10 | 1 de 10 | -1.85 | 20 % | 27 % | -2 % | no | sí |
| Menos 6.5 | 1.26 | 7 de 10 | 9 de 10 | +1.85 | 80 % | 73 % | -8 % | SÍ | no |
| Más 7.5 | 5.6 | 2 de 10 | 1 de 10 | -2.85 | 15 % | 15 % | -14 % | no | sí |
| Menos 7.5 | 1.12 | 8 de 10 | 9 de 10 | +2.85 | 85 % | 85 % | -5 % | SÍ | no |
| Más 8.5 | 8.25 | 0 de 10 | 0 de 10 | -3.85 | 0 % | 8 % | -30 % | no | sí |
| Menos 8.5 | 1.05 | 10 de 10 | 10 de 10 | +3.85 | 100 % | 92 % | -4 % | SÍ | no |
