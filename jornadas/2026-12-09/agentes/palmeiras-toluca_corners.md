# Córners · Palmeiras SP – Deportivo Toluca FC (Copa Intercontinental FIFA, ronda 2, partido único, 12:00 Bogotá, Doha)

Hecho el 9-dic-2026 (mañana, Bogotá). Cuotas: `bb/catalogo_0955.json` (Betano, leído 09:55 Bogotá). Estadística: ficha `fichas/ficha_palmeiras-sp-deportivo-toluca-fc.*` (Sofascore, últimos 10 de cada equipo, cualquier sede, **sin directos: 0**; la ficha se generó con cuotas del 8-dic 21:18 Bogotá: el X de 10 y el esperado no dependen de la cuota, pero algunas cuotas cambiaron, se usan las de las 09:55). Once: probable de Sofascore (NO oficial, sale ≈ 11:00). Estrategia leída: `estrategias/corners.md` (criterios de tipsters sin verificar; los córners entran a cualquier cuota).

## Enfoque
Solo córners (total y por equipo) con cuota ≥ 1,50 que Betano ofrece. Ninguna línea ≥ 1,50 cumple el 7 de 10 en ambos equipos (las dos que cumplen: Más 7.5 total @1,28 y Menos 13.0 @1,17 están bajo 1,50; la 13.0 ya no está en el catálogo de las 09:55). El colchón es informativo y no excluye nada.

## Lectura de córners (los 11 puntos)
| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tiene la pelota | Betano 1X2: Palmeiras 1,91 · X 3,55 · Toluca 4,10; «clasifica» 1,47 / 2,70 (Palmeiras favorito). Posesión media en sus últimos 10: Palmeiras 50,7 %, Toluca 58,4 % (Toluca la tiene en Liga MX, ante rivales más flojos). xG: Palmeiras 1,8 a favor / 0,9 en contra (n 7); Toluca 1,7 / 1,6 (n 7): Toluca concede más y Palmeiras remata más dentro del área (11,0 vs 9,4 que concede Toluca). Esperado de córners: Palmeiras 5,3, Toluca 5,65 (lo dicen los datos, no el mercado). | + para Palmeiras (mercado y xG); los córners observados no lo confirman: ver 5. Mixto |
| 2 | Estilo (bandas/centros) | Centros: Palmeiras 17,9 (concede 17,3), Toluca 18,7 (concede 14,7): ninguno pasa de 20 (el filtro del video @ingenieroanalista10). Toluca 5-3-2 con carrileros (Barbosa, Gallardo) y 60,4 pases largos; Palmeiras 3-4-2-1 con carrileros Giay y A. Gabriel. Ambos juegan por fuera. | + leve (carrileros en los dos), sin ventaja clara |
| 3 | Rival concede córners | Palmeiras concede 4,0; Toluca concede 4,4 (poco para ambos). Ajuste por rival (`ficha_ajustada.py`) no corrido: sin dato. Los de Toluca se inflan en casa ante rivales flojos de Liga MX (17 vs Tijuana, 15 vs San Luis); en sus 2 últimos partidos de liguilla vs Cruz Azul: 3 y 4 córners totales. | − (las dos defensas conceden poco; el nivel de rival infla a Toluca) |
| 4 | Marcador esperado / gol temprano | Palmeiras favorito (~49 % en 90 min). Si Palmeiras se adelanta, Toluca empuja (córners suyos); si Toluca se adelanta con 5-3-2, Palmeiras acumula. Partido decisivo: primeros tiempos más cerrados (contexto del repo). Lo esperado en goles 2,7 pegado a la línea 2,5. | + para córners de Toluca si va por detrás; neutro para el total |
| 5 | Partido desigual | No es muy desigual en córners: Palmeiras es bimodal (≥ 9 córners propios en 5 de 10 —Grêmio 11, Coritiba 9, Chapecoense 10, Vasco 9 y 10— y ≤ 3 en 5 de 10 —Estudiantes 2, Flamengo 2, Cruzeiro 1, Santos 3, Remo 5 la excepción—): saca muchos ante rivales que se encierran y pocos ante rivales de nivel. Toluca 7,3 propios pero 2–3 en 4 de 10. Toluca es el de nivel (Intercontinental): es probable el guion «Palmeiras domina, Toluca se encierra» y ahí los córners de Palmeiras suben. | Mixto: aviso para la línea propia de Palmeiras (5 de 10) |
| 6 | Alineación | Palmeiras 3-4-2-1: Giay y A. Gabriel de carrileros, López y Arias detrás de Sosa; duda Piquerez (carrilero/lateral izquierdo y cobrador): si no juega baja el volumen por izquierda. Toluca 5-3-2: Barbosa y Gallardo de carrileros, Díaz–Viñas; baja Ivan López. Once NO oficial; 4 nombres de cada equipo sin casar con el historial de Betano (Murilo, Gabriel A., López J., Piquerez, Juárez F., López E.). | sin dato firme hasta las 11:00 |
| 7 | Qué se juegan | Partido único de eliminación; los dos «necesitan ganar» (regla de posición, no leído de prensa); sin tabla. Prórroga posible: las líneas de Betano son a 90 min (forma de clasificación aparte). | + (empuje de los dos) |
| 8 | Clima y cancha | No se recolecta clima (decisión del usuario); estadio con techo/ambiente controlado no leído. | sin dato |
| 9 | Liga y nivel | Palmeiras: Brasileirão/Copa do Brasil/Libertadores; Toluca: solo Liga MX. Los promedios de Toluca vienen de una liga más floja y de partidos en casa; es la primera vez que ambos enfrentan este nivel en los últimos 10. | − para las líneas altas de Toluca (≥ 4,5) |
| 10 | Regularidad y directos | Directos: **0** (no hay). X de 10 en la tabla de abajo. Ninguna línea ≥ 1,50 llega a 7 de 10 en ambos. | ver tabla |
| 11 | Línea y cuota | Línea principal 9,5 (1,87/1,88); esperado de los datos 10,95 (colchón +1,45). p del modelo y EV en la tabla (el modelo no le gana al precio en córners: Brier 0,1683 contra 0,1678). | informativo |

## Tabla de líneas de córners con cuota ≥ 1,50 (Betano 09:55)
«L» = veces de los últimos 10 del local (Palmeiras) en que se cumplió; «V» = del visitante (Toluca). En líneas de equipo: L/V = el equipo propio la cumple (a favor) y el rival la concede; ver nota por línea. EV = p modelo · cuota − 1 (p del modelo de las 21:18 del 8-dic; las cuotas son las de hoy).

### Total del partido (esperado 10,95)
| Lado/Línea | Cuota | Esperado | Colchón | L / V | Cumple | p mod | EV |
|---|---|---|---|---|---|---|---|
| Más 8.5 | 1,52 | 10,95 | +2,45 | 6 / 7 | no (6 de 10) | 62,7 % | −4,7 % |
| Más 9.5 | 1,87 | 10,95 | +1,45 | 6 / 6 | no | 50,2 % | −6,1 % |
| Más 10.5 | 2,42 | 10,95 | +0,45 | 6 / 6 | no | 38,2 % | −7,5 % |
| Más 11.5 | 3,30 | 10,95 | −0,55 | 4 / 5 | no | 27,5 % | −9,3 % |
| Menos 7.5 | 3,45 | 10,95 | −3,45 | 2 / 3 | no | 24,9 % | −14,2 % |
| Menos 8.5 | 2,45 | 10,95 | −2,45 | 4 / 3 | no | 37,3 % | −8,7 % |
| Menos 9.5 | 1,88 | 10,95 | −1,45 | 4 / 4 | no | 49,8 % | −6,4 % |
| Menos 10.5 | 1,52 | 10,95 | −0,45 | 4 / 4 | no | 61,8 % | −6,1 % |
(Bajo 1,50, no tabulados como patas: Más 7.5 @1,28 [8/7, cumple]; Menos 11.5 @1,31 [6/5].)

### Palmeiras (esperado 5,3; hace 6,2, Toluca concede 4,4) — L = Palmeiras la hace, V = Toluca la concede (n 10)
| Línea | Cuota | Colchón | L / V | Cumple | p mod | EV |
|---|---|---|---|---|---|---|
| Más 5.5 | 1,91 | −0,2 | 5 / 3 | no | 41,0 % | −21,7 % |
| Más 6.5 | 2,70 | −1,2 | 5 / 1 | no | 27,7 % | −25,2 % |
| Más 7.5 | 4,00 | −2,2 | 5 / 1 | no | 18,2 % | −27,2 % |
(Más 4.5 está a 1,47 ahora —estaba 1,53—, bajo 1,50: 6/6, colchón +0,8; Más 3.5 @1,20.) Solo Más (Betano no ofrece Menos de equipo).

### Toluca (esperado 5,65; hace 7,3, Palmeiras concede 4,0) — V = Toluca la hace, L = Palmeiras la concede (n 10)
| Línea | Cuota | Colchón | L (concede Palmeiras) / V (hace Toluca) | Cumple | p mod | EV |
|---|---|---|---|---|---|---|
| Más 3.5 | 1,65 | +2,15 | 4 / 7 | no (4 de 10 el rival) | 64,2 % | +5,9 % |
| Más 4.5 | 2,35 | +1,15 | 4 / 7 | no | 47,4 % | +11,4 % |
| Más 5.5 | 3,65 | +0,15 | 2 / 6 | no | 33,0 % | +20,3 % |
| Más 6.5 | 5,80 | −0,85 | 2 / 4 | no | 21,4 % | +24,4 % |
(Más 2.5 @1,26 bajo 1,50: 6/8.) El EV positivo en las líneas altas de Toluca viene de la media inflada por Liga MX/local (ver puntos 3 y 9): desconfiar.

### Otros mercados de córners que ofrece Betano (sin ficha formal)
- **1T / 2T:** la ficha no tiene estadística por tiempo (así lo dice la ficha). Aviso: Sofascore sí guarda `stats_1t` (córners del 1T) en `sofascore/palmeiras-sp-deportivo-toluca-fc.json`; lo usé SOLO como dato informativo, fuera de la ficha y sin «cumple» oficial. Totales 1T: Palmeiras 5,1 por partido, Toluca 5,5 (2T: 5,1 / 6,2). Cuotas ≥ 1,50: 1T total Más 4.5 @1,87 (5 / 7 de 10), Más 5.5 @2,75 (4 / 6), Menos 3.5 @2,85 (1 / 3), Menos 4.5 @1,87 (5 / 3), 2T total Más 4.5 @1,67 (4 / 7), Más 5.5 @2,35 (3 / 4), Menos 5.5 @1,55 (7 / 6), 2T Menos 4.5 @2,12 (6 / 3), 2T Menos 3.5 @3,30 (3 / 2). 1T Palmeiras Más 2.5 @1,82 (Palmeiras la hace 5 de 10 / Toluca la concede 6); 1T Toluca Más 1.5 @1,65 (Toluca la hace 6 de 10 / Palmeiras concede 6); 1T Palmeiras Menos 2.5 @1,91; 1T Toluca Más 2.5 @2,92. Modelo (sin estadística por tiempo propia): p ≈ 50–60 % en las que rondan 1,65–1,90; el mejor EV del modelo: 2T Más 5.5 @2,35 (+1,3 %) y 1T Menos 4.5 @1,87 (+1,0 %), prácticamente cero.
- **Hándicap de córners 2 vías:** Palmeiras −1.5 @1,82 / Toluca +1.5 @1,85. Sin ficha ni modelo para este mercado. Dato descriptivo con la misma muestra: Palmeiras superó al rival por ≥ 2 córners en 7 de 10; Toluca perdió por ≥ 2 en solo 1 de 10 (pero con rivales flojos). Esperados por equipo de la ficha: Palmeiras 5,3 y Toluca 5,65, es decir, los datos NO ven a Palmeiras +1,5 por delante.
- **Equipo con más córners:** Palmeiras 1,50 · empate 6,80 · Toluca 3,20 (1T: Palmeiras 1,62 · empate 4,20 · Toluca 2,92). Sin ficha ni modelo. Descriptivo: Palmeiras más córners que el rival en 7 de 10, Toluca en 7 de 10 (con 2 empates en córners).

## Lectura (2–3 líneas)
- A favor de Más: esperado 10,95 contra línea principal 9,5, los dos «necesitan ganar», carrileros en los dos 5-3-2/3-4-2-1, Palmeiras favorito frente a una defensa de 5 (córners de Palmeiras). En contra: ninguna línea ≥ 1,50 cumple 7 de 10, los dos conceden poco (4,0 / 4,4), los números de Toluca vienen de local en Liga MX (en sus 2 últimos de liguilla solo 3 y 4 córners totales), Palmeiras es bimodal (≥ 9 o ≤ 3) y el once no es oficial. El modelo ve EV negativo casi en todo el total y en Palmeiras; solo ve EV positivo en Toluca (inflado).
- Para una pata de BB las únicas con cuota ≥ 1,50 y colchón claramente positivo son el total Más 8.5/9.5 y Toluca Más 3.5; las tres son la misma «familia» (córners) y se correlacionan: en BB más de 2 patas de córners baja el precio real.

## Las 3 mejores patas de córners (si el BB las necesita)
1. **Toluca Más 3.5 @1,65** — Toluca la hizo en 7 de 10 (4 de 10 Palmeiras la concedió), esperado 5,65, colchón +2,15, modelo 64 % (EV +5,9 %). Debilidad: 3 de esos 7 fueron en casa contra rivales flojos y en los 5 últimos solo 2 de 5 (10 y 7).
2. **Total Más 8.5 @1,52** — 6 de 10 Palmeiras, 7 de 10 Toluca (no cumple por 1), esperado 10,95, colchón +2,45, modelo 63 %. La cuota está justo sobre 1,50: confirmar en el cupón (`mc-leg`) que no baje de 1,50.
3. **Total Más 9.5 @1,87** — 6 / 6, colchón +1,45, modelo 50 %, EV −6 %; es la alternativa a la 8.5 (más precio, menos margen; no usar las dos).

## Predicción comprobable para el `guion`
- `{"tipo":"corners_mas","linea":8.5}` (total ≥ 9 córners; cuota 1,52 ≥ 1,35).
- `{"tipo":"corners_equipo_mas","equipo":"visitante","linea":3.5}` (Toluca ≥ 4; cuota 1,65).
- Equipo con más córners: Palmeiras (cuota 1,50), convicción baja: los datos esperados dan Toluca 5,65 contra Palmeiras 5,3.

## Límites
- Muestra de 10 por equipo, sin directos (0). Todas las líneas ≥ 1,50: «no cumple» 7 de 10 en ambos.
- Once probable, no oficial (oficial ≈ 11:00 Bogotá): releer y reevaluar, sobre todo Piquerez y los carrileros.
- Los promedios de Toluca vienen solo de Liga MX; los de Palmeiras de Brasil/Libertadores: el ajuste por rival no se corrió.
- 1T/2T: sin estadística por tiempo en la ficha; las cifras de 1T/2T arriba son de Sofascore `stats_1t`, informativas y sin validar. Hándicap y «equipo con más córners»: sin ficha ni modelo.
- No se recolecta clima. La línea 13.0 total de la ficha de anoche ya no está en el catálogo de las 09:55 y no se incluye.
- Criterios de tipsters/medios sin resultados verificados; el modelo en córners no le gana al precio.
