# Córners para BB Boost — Barcelona–Manchester City (el otro partido va en su propio archivo) (8-dic-2026, 15:00 Bogotá)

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

# FC Barcelona – Manchester City (Champions, fecha 6; Spotify Camp Nou; árbitro Turpin)

Betano: 1X2 local 1,95 · X 4,30 · visitante 3,30. Modelo 49/22/29 %, goles esperados ≈ 3,9. Córners esperados: Barça 4,85 + City 4,90 = **9,75** (línea principal 9,5).

## Las 3 mejores patas de córners (ninguna cumple 7 de 10 en ambos)

| # | Pata | Cuota | X de 10 L / V | Directos | Esperado · colchón | p modelo · EV | Cumple |
|---|---|---|---|---|---|---|---|
| 1 | **City córners Más 3,5** | 1,50 (justo en el límite) | Barça concede ≥4: **6**; City hace ≥4: **7** | 0 | 4,90 · +1,40 | 62 % · −7 % | no (6) |
| 2 | **Barça córners Menos 5,5** | 1,78 | Barça hace ≤5: **6**; City concede ≤5: **6** | 0 | 4,85 · +0,65 | 54 % · −5 % | no (6/6) |
| 3 | **Total Menos 10,5** | 1,60 | totales de los partidos de Barça ≤10: **6**; de City: **6** | 0 | 9,75 · +0,75 | 58 % · −6 % | no (6/6) |

Reservas (no entran en el top 3): Total Más 9,5 @1,75 (6/8, col +0,25; es lo contrario de la 3: elegir una sola); 2T Menos 5,5 @1,62 (7/4); 2T Más 4,5 @1,60 (3/7); 1T Más 4,5 @1,80 y Menos 4,5 @1,95 (5/5, moneda al aire).
Por debajo de 1,50 y por tanto fuera de BB: City Menos 5,5 @1,35; total Menos 11,5 @1,36; total Más 8,5 @1,44; Barça Más 4,5 @1,47; Barça Menos 6,5 @1,40 (esta sí cumple 8/8).

Ojo con la 1: a 1,50 exacto, si Betano baja a 1,49 deja de ser elegible. Y por sede se debilita: City de visitante hace ≥4 córners en solo 3 de 5; Barça en casa concede ≥4 en 3 de 6 (n pequeñísimo).

## Lectura de córners (los 11 puntos de `estrategias/corners.md`)

| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tiene la pelota | Barça favorito (1,95; modelo 49 %). Últimos 10: xG a favor/en contra Barça 2,68/1,32 y remates 19,6/9,4; City 1,65/1,10 y 14,9/10,7. Pero los córners de Barça no siguen a sus remates: 4,9 con 19,6 remates (City: 5,7 con 14,9). Posesión: sin dato | Domina Barça; córners propios de Barça **− (bajos para su dominio)**, de City **+** |
| 2 | Estilo, centros | Sin centros ni toques en el área (la ficha dice «sin datos»). Ausentes en el probable: Yamal, Pedri, de Jong (Sofascore, sin motivo). Sin Yamal bajaría la presión por la derecha: inferencia mía, no hay dato | sin dato |
| 3 | Qué concede el rival | Barça concede 4,1 (poco); City concede 4,8. Barça hace 4,9 y City 5,7. Ajuste por rival (`ficha_ajustada.py`): no corrido | Barça Menos / City Más moderados: **+/−** |
| 4 | Marcador y gol temprano | Modelo: ritmo abierto, 3,9 goles. En los 10 de Barça hubo victorias amplias con pocos córners (4-1 Celta: 5 totales; 6-1 Alavés: 6) y otras con muchos (5-1 Coruña: 12). Si Barça se adelanta, el partido baja de ritmo; City, que necesita ganar, empuja al final | total **−** (Menos 10,5); City **+** |
| 5 | Partido muy desigual | No lo es tanto (49 vs 29 %): se suman los esperados por equipo (4,85 + 4,90) | neutro |
| 6 | Alineación (probable, no oficial) | Barça 4-2-3-1: Joan García; Koundé, Cubarsí, E. García, Cancelo; Rodri, Gavi; Adeyemi, F. López, Gordon; Raphinha. Bajas: Yamal, Pedri, de Jong; Christensen duda. City 4-2-3-1: Donnarumma; Nunes, Guéhi, Khusanov, Gvardiol; Anderson, Bouaddi; Ndiaye, E. Fernández, Doku; Haaland. Duda: Kovačić, Cherki (no están en el probable). Barça sin sus tres creadores habituales: menos control, más partido de transiciones; Doku/Ndiaye abiertos en City dan juego por banda | City **+** leve; Barça **−** leve (inferencia) |
| 7 | Qué se juegan | City necesita ganar (8.º, 10 pts); Barça 4.º le sirve el empate | City **+**, Barça **−** (el contexto del repo lo da así) |
| 8 | Clima/cancha | No se recolecta (decisión del usuario) | sin dato |
| 9 | Liga y nivel | Barça: 7 de sus 10 son LaLiga, varios rivales flojos (Alavés, Celta, Coruña) → promedios algo inflados. Contra rivales fuertes (Atleti x2, Villa, Madrid, PSG; n=5) Barça hizo 5, 2, 4, 6, 3 córners: ≤5 en 4 de 5 | apoya Barça Menos 5,5 (n=5) |
| 10 | Regularidad y directos | Ver tabla; directos 0 | no cumple en ninguna pata ≥1,50 |
| 11 | Línea y cuota | Principal 9,5 (Más 1,75 / Menos 2,00); esperado 9,75 | colchón ≈ 0 en el total; EV modelo ≈ −5 % en todas |

Árbitro Turpin: 3,3 amarillas y 0,05 rojas por partido (20 recientes), 11 penales en esos 20; sin dato del efecto en córners.

## Cómo afecta el once probable a cada pata (el oficial sale ≈14:00: reevaluar)
- **City Más 3,5:** a favor (necesita ganar, Doku/Ndiaye por fuera, Barça sin Yamal/Pedri/de Jong puede ceder campo). Reevaluar si Cherki/Kovačić entran o si Doku no está.
- **Barça Menos 5,5:** neutro a favor (menos creación = menos presión alta sostenida), pero Raphinha/Gordon/Adeyemi por fuera y Cancelo suben córners; reevaluar con el once.
- **Total Menos 10,5:** sin efecto claro; un once más vertical de ambos lo ayuda, un Barça adelantado temprano también.

## Predicción comprobable para el `guion` (la actual solo trae «tarjetas Más 2,5»)
- `{"tipo":"corners_equipo_mas","equipo":"visitante","linea":3.5}` (cuota 1,50) · `{"tipo":"corners_equipo_menos","equipo":"local","linea":5.5}` (cuota 1,78) · `{"tipo":"corners_menos","linea":10.5}` (cuota 1,60). Calificable con córners finales (Sofascore/Flashscore). Mapear al esquema exacto de `contexto_mercado.py`.

## Todas las líneas de córners de Betano (solo x,5; «L» = Barça, «V» = City; en equipo, L/V son: rival que concede / equipo que hace)

**Total** (esperado 9.75)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 5.5 | 1.06 | 8 de 10 | 10 de 10 | +4.25 | 90 % | 92 % | -2 % | SÍ | no |
| Menos 5.5 | 8.0 | 2 de 10 | 0 de 10 | -4.25 | 10 % | 8 % | -38 % | no | sí |
| Más 6.5 | 1.12 | 6 de 10 | 10 de 10 | +3.25 | 80 % | 86 % | -3 % | no | no |
| Menos 6.5 | 5.6 | 4 de 10 | 0 de 10 | -3.25 | 20 % | 14 % | -24 % | no | sí |
| Más 7.5 | 1.24 | 6 de 10 | 10 de 10 | +2.25 | 80 % | 77 % | -4 % | no | no |
| Menos 7.5 | 3.75 | 4 de 10 | 0 de 10 | -2.25 | 20 % | 23 % | -14 % | no | sí |
| Más 8.5 | 1.44 | 6 de 10 | 9 de 10 | +1.25 | 75 % | 65 % | -6 % | no | no |
| Menos 8.5 | 2.65 | 4 de 10 | 1 de 10 | -1.25 | 25 % | 35 % | -8 % | no | sí |
| Más 9.5 | 1.75 | 6 de 10 | 8 de 10 | +0.25 | 70 % | 54 % | -6 % | no | sí |
| Menos 9.5 | 2.0 | 4 de 10 | 2 de 10 | -0.25 | 30 % | 46 % | -7 % | no | sí |
| Más 10.5 | 2.25 | 4 de 10 | 4 de 10 | -0.75 | 40 % | 42 % | -7 % | no | sí |
| Menos 10.5 | 1.6 | 6 de 10 | 6 de 10 | +0.75 | 60 % | 58 % | -6 % | no | sí |
| Más 11.5 | 3.0 | 4 de 10 | 2 de 10 | -1.75 | 30 % | 31 % | -8 % | no | sí |
| Menos 11.5 | 1.36 | 6 de 10 | 8 de 10 | +1.75 | 70 % | 69 % | -6 % | no | no |
| Más 12.5 | 4.15 | 0 de 10 | 1 de 10 | -2.75 | 5 % | 21 % | -13 % | no | sí |
| Menos 12.5 | 1.21 | 10 de 10 | 9 de 10 | +2.75 | 95 % | 79 % | -4 % | SÍ | no |
| Más 13.5 | 5.7 | 0 de 10 | 1 de 10 | -3.75 | 5 % | 14 % | -22 % | no | sí |
| Menos 13.5 | 1.12 | 10 de 10 | 9 de 10 | +3.75 | 95 % | 86 % | -3 % | SÍ | no |
| Más 14.5 | 7.5 | 0 de 10 | 0 de 10 | -4.75 | 0 % | 9 % | -33 % | no | sí |
| Menos 14.5 | 1.07 | 10 de 10 | 10 de 10 | +4.75 | 100 % | 91 % | -3 % | SÍ | no |
| Más 15.5 | 9.75 | 0 de 10 | 0 de 10 | -5.75 | 0 % | 5 % | -52 % | no | sí |
| Menos 15.5 | 1.03 | 10 de 10 | 10 de 10 | +5.75 | 100 % | 95 % | -2 % | SÍ | no |

**Local** (esperado 4.85)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 2.5 | 1.08 | 8 de 10 | 9 de 10 | +2.35 | 85 % | 89 % | -4 % | SÍ | no |
| Menos 2.5 | 6.9 | 2 de 10 | 1 de 10 | -2.35 | 15 % | 11 % | -26 % | no | sí |
| Más 3.5 | 1.22 | 6 de 10 | 7 de 10 | +1.35 | 65 % | 78 % | -5 % | no | no |
| Menos 3.5 | 4.0 | 4 de 10 | 3 de 10 | -1.35 | 35 % | 22 % | -10 % | no | sí |
| Más 4.5 | 1.47 | 5 de 10 | 6 de 10 | +0.35 | 55 % | 63 % | -8 % | no | no |
| Menos 4.5 | 2.55 | 5 de 10 | 4 de 10 | -0.35 | 45 % | 37 % | -5 % | no | sí |
| Más 5.5 | 1.98 | 4 de 10 | 4 de 10 | -0.65 | 40 % | 46 % | -8 % | no | sí |
| Menos 5.5 | 1.78 | 6 de 10 | 6 de 10 | +0.65 | 60 % | 54 % | -5 % | no | sí |
| Más 6.5 | 2.8 | 2 de 10 | 2 de 10 | -1.65 | 20 % | 32 % | -9 % | no | sí |
| Menos 6.5 | 1.4 | 8 de 10 | 8 de 10 | +1.65 | 80 % | 68 % | -5 % | SÍ | no |
| Más 7.5 | 4.15 | 2 de 10 | 0 de 10 | -2.65 | 10 % | 21 % | -12 % | no | sí |
| Menos 7.5 | 1.2 | 8 de 10 | 10 de 10 | +2.65 | 90 % | 79 % | -5 % | SÍ | no |
| Más 8.5 | 6.2 | 1 de 10 | 0 de 10 | -3.65 | 5 % | 13 % | -20 % | no | sí |
| Menos 8.5 | 1.1 | 9 de 10 | 10 de 10 | +3.65 | 95 % | 87 % | -4 % | SÍ | no |
| Más 9.5 | 8.75 | 1 de 10 | 0 de 10 | -4.65 | 5 % | 8 % | -31 % | no | sí |
| Menos 9.5 | 1.05 | 9 de 10 | 10 de 10 | +4.65 | 95 % | 92 % | -3 % | SÍ | no |

**Visitante** (esperado 4.90)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 1.5 | 1.06 | 9 de 10 | 10 de 10 | +3.40 | 95 % | 92 % | -3 % | SÍ | no |
| Menos 1.5 | 8.0 | 1 de 10 | 0 de 10 | -3.40 | 5 % | 8 % | -34 % | no | sí |
| Más 2.5 | 1.19 | 8 de 10 | 10 de 10 | +2.40 | 90 % | 79 % | -6 % | SÍ | no |
| Menos 2.5 | 4.3 | 2 de 10 | 0 de 10 | -2.40 | 10 % | 21 % | -11 % | no | sí |
| Más 3.5 | 1.5 | 6 de 10 | 7 de 10 | +1.40 | 65 % | 62 % | -7 % | no | sí |
| Menos 3.5 | 2.5 | 4 de 10 | 3 de 10 | -1.40 | 35 % | 38 % | -6 % | no | sí |
| Más 4.5 | 2.05 | 3 de 10 | 6 de 10 | +0.40 | 45 % | 45 % | -8 % | no | sí |
| Menos 4.5 | 1.72 | 7 de 10 | 4 de 10 | -0.40 | 55 % | 55 % | -5 % | no | sí |
| Más 5.5 | 3.05 | 3 de 10 | 5 de 10 | -0.60 | 40 % | 29 % | -12 % | no | sí |
| Menos 5.5 | 1.35 | 7 de 10 | 5 de 10 | +0.60 | 60 % | 71 % | -4 % | no | no |
| Más 6.5 | 4.75 | 2 de 10 | 5 de 10 | -1.60 | 35 % | 17 % | -17 % | no | sí |
| Menos 6.5 | 1.16 | 8 de 10 | 5 de 10 | +1.60 | 65 % | 83 % | -4 % | no | no |
| Más 7.5 | 7.3 | 1 de 10 | 3 de 10 | -2.60 | 20 % | 10 % | -30 % | no | sí |
| Menos 7.5 | 1.07 | 9 de 10 | 7 de 10 | +2.60 | 80 % | 90 % | -3 % | SÍ | no |

**1.er tiempo (total)** (esperado 4.95)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 1.5 | 1.04 | 10 de 10 | 10 de 10 | +3.45 | 100 % | 94 % | -2 % | SÍ | no |
| Menos 1.5 | 9.5 | 0 de 10 | 0 de 10 | -3.45 | 0 % | 6 % | -42 % | no | sí |
| Más 2.5 | 1.14 | 9 de 10 | 9 de 10 | +2.45 | 90 % | 83 % | -5 % | SÍ | no |
| Menos 2.5 | 5.3 | 1 de 10 | 1 de 10 | -2.45 | 10 % | 17 % | -12 % | no | sí |
| Más 3.5 | 1.36 | 7 de 10 | 6 de 10 | +1.45 | 65 % | 67 % | -8 % | no | no |
| Menos 3.5 | 3.0 | 3 de 10 | 4 de 10 | -1.45 | 35 % | 33 % | -2 % | no | sí |
| Más 4.5 | 1.8 | 5 de 10 | 5 de 10 | +0.45 | 50 % | 49 % | -11 % | no | sí |
| Menos 4.5 | 1.95 | 5 de 10 | 5 de 10 | -0.45 | 50 % | 51 % | -1 % | no | sí |
| Más 5.5 | 2.6 | 4 de 10 | 5 de 10 | -0.55 | 45 % | 31 % | -19 % | no | sí |
| Menos 5.5 | 1.45 | 6 de 10 | 5 de 10 | +0.55 | 55 % | 69 % | -0 % | no | no |
| Más 6.5 | 4.05 | 2 de 10 | 3 de 10 | -1.55 | 25 % | 18 % | -26 % | no | sí |
| Menos 6.5 | 1.21 | 8 de 10 | 7 de 10 | +1.55 | 75 % | 82 % | -1 % | SÍ | no |
| Más 7.5 | 6.4 | 2 de 10 | 1 de 10 | -2.55 | 15 % | 10 % | -39 % | no | sí |
| Menos 7.5 | 1.1 | 8 de 10 | 9 de 10 | +2.55 | 85 % | 90 % | -1 % | SÍ | no |
| Más 8.5 | 9.0 | 1 de 10 | 0 de 10 | -3.55 | 5 % | 4 % | -61 % | no | sí |
| Menos 8.5 | 1.04 | 9 de 10 | 10 de 10 | +3.55 | 95 % | 96 % | -1 % | SÍ | no |

**2.º tiempo (total)** (esperado 4.80)

| Línea | Cuota | L | V | Colchón | Frec. 20 | p modelo | EV modelo | Cumple 7/10 | Elegible BB (cuota ≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Más 2.5 | 1.1 | 7 de 10 | 10 de 10 | +2.30 | 85 % | 90 % | -1 % | SÍ | no |
| Menos 2.5 | 6.2 | 3 de 10 | 0 de 10 | -2.30 | 15 % | 10 % | -36 % | no | sí |
| Más 3.5 | 1.27 | 5 de 10 | 9 de 10 | +1.30 | 70 % | 78 % | -1 % | no | no |
| Menos 3.5 | 3.55 | 5 de 10 | 1 de 10 | -1.30 | 30 % | 22 % | -22 % | no | sí |
| Más 4.5 | 1.6 | 3 de 10 | 7 de 10 | +0.30 | 50 % | 62 % | -1 % | no | sí |
| Menos 4.5 | 2.25 | 7 de 10 | 3 de 10 | -0.30 | 50 % | 38 % | -15 % | no | sí |
| Más 5.5 | 2.22 | 3 de 10 | 6 de 10 | -0.70 | 45 % | 45 % | -1 % | no | sí |
| Menos 5.5 | 1.62 | 7 de 10 | 4 de 10 | +0.70 | 55 % | 55 % | -11 % | no | sí |
| Más 6.5 | 3.3 | 2 de 10 | 3 de 10 | -1.70 | 25 % | 29 % | -3 % | no | sí |
| Menos 6.5 | 1.3 | 8 de 10 | 7 de 10 | +1.70 | 75 % | 71 % | -8 % | SÍ | no |
| Más 7.5 | 5.1 | 1 de 10 | 1 de 10 | -2.70 | 10 % | 18 % | -10 % | no | sí |
| Menos 7.5 | 1.14 | 9 de 10 | 9 de 10 | +2.70 | 90 % | 82 % | -6 % | SÍ | no |
| Más 8.5 | 7.8 | 0 de 10 | 0 de 10 | -3.70 | 0 % | 10 % | -24 % | no | sí |
| Menos 8.5 | 1.06 | 10 de 10 | 10 de 10 | +3.70 | 100 % | 90 % | -4 % | SÍ | no |
