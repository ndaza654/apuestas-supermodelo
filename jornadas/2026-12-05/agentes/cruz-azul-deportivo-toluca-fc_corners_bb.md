# Córners — Cruz Azul – Toluca (Liga MX, semifinal de vuelta, 5-dic 22:00 Bogotá) · para el BB Boost
Escrito 5-dic-2026 (noche), solo lectura de archivos del repo. **Cuotas: catálogo Betano `bb/catalogo_cruz_2110.json`, leído 21:10 Bogotá** (no las del 4-dic de la ficha). Muestra: últimos 10 de cada equipo (Sofascore, cualquier sede) + 6 directos. Esperado total 11,15 (Cruz Azul 4,8 · Toluca 6,35). Fuentes: `fichas/ficha_...json` (series de córners), `notas/`, `contexto/`, `bb/contexto_cruz_toluca_2135.md`, informe del modelo, `registro/lineas.csv`.
Criterio del repo: «cumple» = ≥ 7 de 10 en AMBOS equipos; colchón informativo; ninguna línea de Betano se excluye. **Para el BB cada pata debe tener cuota ≥ 1,50.**

## Lo primero (hallazgo central)
**Ninguna línea de córners con cuota ≥ 1,50 cumple 7 de 10 en ambos equipos.** Las que cumplen (Más ≤ 8,5 total; Menos ≥ 12,5 total; Cruz Azul Más 3,5; Toluca Más 2,5) pagan 1,06–1,32: no sirven como pata de un BB con piso de 1,50. Si se quiere una pata de córners, es con regularidad parcial y apoyada en contexto (decisión del usuario del 25-nov: córners sin sesgo, a cualquier cuota). Dos patas de córners en el mismo BB tienden a que Betano baje el precio (patas parecidas) y a caer juntas: máximo una.

## Lectura de córners (11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tiene la pelota | 1X2 (21:10): Cruz Azul 1,57 · X 4,25 · Toluca 5,20; modelo local 65 % / X 21 % / V 14 %. Históricos (últimos 10): posesión Toluca 60,6 % vs Cruz Azul 52,8 %; xG 1,9 vs 1,8. En la ida (Toluca 2-1) Cruz Azul tuvo 54 % de posesión y 20 remates. Hoy el local debe atacar con el global en contra. | A favor de córners de Cruz Azul por contexto; los promedios dicen lo contrario (Toluca saca más). Mixto |
| 2 | Estilo / centros | Centros y toques en el área: **sin dato** (pendiente de recolección). Probable Cruz Azul 5-3-2 con 5 defensas (Márquez, Ditta, Piovi, Orozco, Rotondi; los carrileros serían Márquez y Rotondi: inferencia mía, no confirmada). Toluca 4-2-3-1 con Viñas y P. Pérez abiertos. | sin dato |
| 3 | Qué concede el rival | Toluca concede 4,8 córners (últimos 10); Cruz Azul concede 5,0. Mediana: Toluca concede 5,0; Cruz Azul 4,5. Ajuste por nivel de rivales (`ficha_ajustada`): no consultado. | = (nada extremo) |
| 4 | Marcador esperado / gol temprano | Modelo: gol del favorito antes del 35' 47 %; primer gol local 68 %. Si Cruz Azul marca pronto el global se iguala y baja el ritmo; si Toluca marca (ya +1) Cruz Azul empuja y suben los córners. Guion del modelo: «partido abierto» 36 %, «trabado» 11 %. | Mixto |
| 5 | Partido desigual | No es muy desigual en córners: Cruz Azul 4,8 vs Toluca 6,35 esperados (la ficha da más córners al visitante). Regla del repo: sumar el esperado por equipo, no suponer total alto. | = |
| 6 | Alineación | Solo PROBABLES (Sofascore 21:30), no oficiales; sin dato de córners por jugador. Duda Amaury García (CA), Everardo López (Toluca); baja Iván López. | sin dato |
| 7 | Qué se juega | Semifinal de vuelta, ida Toluca 2-1. Cruz Azul (2.º) debe ganar (la regla de desempate de la liguilla está por confirmar); a Toluca (5.º) le sirve el empate. | + Más córners de Cruz Azul; − Toluca cerrado (menos córners propios) |
| 8 | Clima / cancha | No se recolecta (decisión del usuario). | sin dato |
| 9 | Liga | Liga MX; datos de liga de la jornada no consultados en esta pasada. Promedio de córners de los directos: 8,2 (4, 9, 9, 7, 11, 9 con el más reciente primero; solo 1 de 6 sobre 9,5). | − para total alto |
| 10 | Regularidad y directos | Ver tablas: sin línea ≥ 1,50 que cumpla. Totales de los últimos 10: Cruz Azul 9,8 (mediana 10), Toluca 12,5 (mediana 11,5, inflada por dos partidos de 22 y 17 córners). Últimos 5 (más recientes): Cruz Azul 9,2; Toluca 11,0; córners propios de Toluca 5,6 (los 7,7 de 10 los empujan dos partidos de 17 y 15, ya viejos). | Mixto |
| 11 | Línea y cuota | EV = p modelo × cuota fresca − 1 (p del modelo de `lineas.csv`, calculada con la lectura del 4-dic; el modelo no usa la cuota, pero no se recalculó con onces de hoy). | informativo |

## Tablas de TODAS las líneas de córners de Betano (21:10)
Notación: L = Cruz Azul (local), V = Toluca (visitante); para líneas de equipo: «Propio» = veces que el equipo superó la línea en sus últimos 10 y «Rival concede» = veces que el rival la concedió en sus últimos 10; D = directos (n 6). Colchón Más = esperado − línea; Menos = línea − esperado. *p modelo y EV del modelo del repo (EV = p × cuota − 1; s/d = el modelo no calculó esa línea).
### Total del partido (esperado 11,15)
| Lado | Línea | Cuota | Esperado | Colchón | L (Cruz Azul) | V (Toluca) | D (6) | Cumple 7/10 | p modelo* | EV* | Cuota ≥ 1,50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 5.5 | 1.03 | 11.15 | +5.65 | 9 de 10 | 9 de 10 | 5 de 6 | SÍ | s/d | s/d | no |
| Menos | 5.5 | 9.75 | 11.15 | -5.65 | 1 de 10 | 1 de 10 | 1 de 6 | no | s/d | s/d | sí |
| Más | 6.5 | 1.08 | 11.15 | +4.65 | 9 de 10 | 9 de 10 | 5 de 6 | SÍ | 92% | -1% | no |
| Menos | 6.5 | 7 | 11.15 | -4.65 | 1 de 10 | 1 de 10 | 1 de 6 | no | 8% | -43% | sí |
| Más | 7.5 | 1.17 | 11.15 | +3.65 | 9 de 10 | 8 de 10 | 4 de 6 | SÍ | 85% | -1% | no |
| Menos | 7.5 | 4.7 | 11.15 | -3.65 | 1 de 10 | 2 de 10 | 2 de 6 | no | 15% | -29% | sí |
| Más | 8.5 | 1.31 | 11.15 | +2.65 | 7 de 10 | 8 de 10 | 4 de 6 | SÍ | 76% | -0% | no |
| Menos | 8.5 | 3.3 | 11.15 | -2.65 | 3 de 10 | 2 de 10 | 2 de 6 | no | 24% | -21% | sí |
| Más | 9.5 | 1.52 | 11.15 | +1.65 | 6 de 10 | 7 de 10 | 1 de 6 | no | 66% | -0% | sí |
| Menos | 9.5 | 2.42 | 11.15 | -1.65 | 4 de 10 | 3 de 10 | 5 de 6 | no | 34% | -17% | sí |
| Más | 10.5 | 1.87 | 11.15 | +0.65 | 3 de 10 | 7 de 10 | 1 de 6 | no | 54% | +1% | sí |
| Menos | 10.5 | 1.87 | 11.15 | -0.65 | 7 de 10 | 3 de 10 | 5 de 6 | no | 46% | -14% | sí |
| Más | 11.5 | 2.42 | 11.15 | -0.35 | 2 de 10 | 5 de 10 | 0 de 6 | no | 42% | +3% | sí |
| Menos | 11.5 | 1.52 | 11.15 | +0.35 | 8 de 10 | 5 de 10 | 6 de 6 | no | 58% | -12% | sí |
| Más | 12.5 | 3.25 | 11.15 | -1.35 | 2 de 10 | 3 de 10 | 0 de 6 | no | 32% | +2% | sí |
| Menos | 12.5 | 1.32 | 11.15 | +1.35 | 8 de 10 | 7 de 10 | 6 de 6 | SÍ | 68% | -10% | no |
| Más | 13.5 | 4.4 | 11.15 | -2.35 | 2 de 10 | 3 de 10 | 0 de 6 | no | 23% | -1% | sí |
| Menos | 13.5 | 1.19 | 11.15 | +2.35 | 8 de 10 | 7 de 10 | 6 de 6 | SÍ | 77% | -8% | no |
| Más | 14.5 | 5.9 | 11.15 | -3.35 | 0 de 10 | 3 de 10 | 0 de 6 | no | 15% | -11% | sí |
| Menos | 14.5 | 1.11 | 11.15 | +3.35 | 10 de 10 | 7 de 10 | 6 de 6 | SÍ | 85% | -6% | no |
| Más | 15.5 | 7.8 | 11.15 | -4.35 | 0 de 10 | 3 de 10 | 0 de 6 | no | 10% | -21% | sí |
| Menos | 15.5 | 1.06 | 11.15 | +4.35 | 10 de 10 | 7 de 10 | 6 de 6 | SÍ | 90% | -5% | no |
| Más | 16.5 | 9.75 | 11.15 | -5.35 | 0 de 10 | 3 de 10 | 0 de 6 | no | 6% | -42% | sí |
| Menos | 16.5 | 1.03 | 11.15 | +5.35 | 10 de 10 | 7 de 10 | 6 de 6 | SÍ | 94% | -3% | no |

### Cruz Azul (local) — esperado 4,8 (4,8 a favor propio; Toluca concede 4,8)
| Lado | Línea | Cuota | Esperado | Colchón | Propio (Cruz Azul) | Rival concede | D (6) | Cumple | p modelo* | EV* | ≥1,50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 3.5 | 1.17 | 4.8 | +1.30 | 8 de 10 | 7 de 10 | 4 de 6 | SÍ | 77% | -10% | no |
| Más | 4.5 | 1.37 | 4.8 | +0.30 | 5 de 10 | 7 de 10 | 2 de 6 | no | 64% | -12% | no |
| Más | 5.5 | 1.75 | 4.8 | -0.70 | 4 de 10 | 3 de 10 | 2 de 6 | no | 50% | -12% | sí |
| Más | 6.5 | 2.4 | 4.8 | -1.70 | 2 de 10 | 1 de 10 | 1 de 6 | no | 36% | -13% | sí |
| Más | 7.5 | 3.5 | 4.8 | -2.70 | 2 de 10 | 1 de 10 | 0 de 6 | no | 25% | -14% | sí |
| Más | 8.5 | 5.1 | 4.8 | -3.70 | 0 de 10 | 1 de 10 | 0 de 6 | no | 16% | -17% | sí |
| Más | 9.5 | 7.3 | 4.8 | -4.70 | 0 de 10 | 1 de 10 | 0 de 6 | no | 11% | -21% | sí |

### Toluca (visitante) — esperado 6,35 (7,7 a favor propio; Cruz Azul concede 5,0)
| Lado | Línea | Cuota | Esperado | Colchón | Propio (Toluca) | Rival concede | D (6) | Cumple | p modelo* | EV* | ≥1,50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Más | 2.5 | 1.16 | 6.35 | +3.85 | 9 de 10 | 9 de 10 | 6 de 6 | SÍ | 85% | -1% | no |
| Más | 3.5 | 1.39 | 6.35 | +2.85 | 8 de 10 | 6 de 10 | 4 de 6 | no | 73% | +2% | no |
| Más | 4.5 | 1.83 | 6.35 | +1.85 | 8 de 10 | 5 de 10 | 3 de 6 | no | 58% | +6% | sí |
| Más | 5.5 | 2.6 | 6.35 | +0.85 | 7 de 10 | 4 de 10 | 1 de 6 | no | 43% | +13% | sí |
| Más | 6.5 | 4 | 6.35 | -0.15 | 4 de 10 | 3 de 10 | 0 de 6 | no | 30% | +21% | sí |
| Más | 7.5 | 6.3 | 6.35 | -1.15 | 3 de 10 | 3 de 10 | 0 de 6 | no | 20% | +28% | sí |
| Más | 8.5 | 9 | 6.35 | -2.15 | 3 de 10 | 1 de 10 | 0 de 6 | no | 13% | +21% | sí |
### Otras líneas de córners de Betano (sin estadística por tiempo, ni de hándicap en la ficha)
**1T y 2T: no hay estadística por tiempo en la muestra, por lo tanto NO se puede evaluar regularidad (X de 10 = sin dato) ni colchón de datos.** Solo el modelo (esperado 1T 5,0 con Betano 5,4; 2T 6,0 con Betano 5,8; promedio del modelo, no de los últimos 10).
| Mercado | Selección | Cuota 21:10 | p modelo* | EV* | Nota |
|---|---|---|---|---|---|
| Córners 1T total | Más 4,5 | 1,62 | 58 % | −5 % | sin dato por tiempo |
| Córners 1T total | Menos 5,5 | 1,60 | 59 % | −5 % | sin dato por tiempo |
| Córners 1T total | Menos 4,5 | 2,20 | 42 % | −8 % | sin dato por tiempo |
| Córners 1T total | Más 3,5 | 1,27 | 76 % | −4 % | < 1,50 |
| Córners 2T total | Más 5,5 | 1,95 | 53 % | +3 % | sin dato por tiempo |
| Córners 2T total | Menos 5,5 | 1,80 | 47 % | −15 % | sin dato por tiempo |
| Córners 2T total | Más 4,5 | 1,47 | 69 % | +2 % | < 1,50 |
| Córners 2T total | Menos 6,5 | 1,40 | 63 % | −12 % | < 1,50 |
| 1T Cruz Azul | Más 2,5 | 1,70 | s/d | s/d | p del modelo para 1T por equipo: no está en el registro |
| 1T Cruz Azul | Más 1,5 | 1,23 | s/d | s/d | < 1,50 |
| 1T Toluca | Más 1,5 / Más 2,5 | 1,47 / 2,40 | s/d | s/d | |
| 1T equipo con más córners | Cruz Azul 1,67 · X 4,30 · Toluca 2,70 | | s/d | s/d | |
| Equipo con más córners (partido) | Cruz Azul 1,62 · X 6,80 · Toluca 2,77 | | s/d | s/d | ver abajo |
| Hándicap córners 2 vías | Cruz Azul −1,5 @1,98 · Toluca +1,5 @1,70 | | s/d | s/d | ver abajo |
| Córners «Triple 5» | sin selecciones en el catálogo | | | | no se pudo leer |
(Registro `lineas.csv` trae las cuotas 1T/2T de la lectura del 4-dic; aquí se usan las de 21:10 con la p modelo de la misma línea.)

**Equipo con más córners y hándicap (cálculo a mano con las series, cada equipo contra SUS rivales, no contra el otro):** diferencia de córners propia en los últimos 10: Cruz Azul ganó el duelo de córners 4 de 10 (empató 0); Toluca lo ganó 6 de 10 (empató 2). Cruz Azul −1,5 (necesita diferencia ≥ 2): 4 de 10 en Cruz Azul; Toluca +1,5 (no perder por 2 o más): 9 de 10 en Toluca, y Cruz Azul no llegó a +2 en 6 de 10. L 6 / V 9: no cumple. El contexto (local que persigue) empuja a Cruz Azul, los datos a Toluca; el n es pequeño y cada serie es contra rivales distintos.

## Las 5 mejores líneas de córners para el BB (cuota ≥ 1,50), con respaldo
| # | Línea | Cuota | X de 10 L / V (D) | Colchón | p modelo / EV | Cumple | Qué respalda | Riesgo principal |
|---|---|---|---|---|---|---|---|---|
| 1 | Total Más 9,5 | 1,52 | 6 / 7 (D 1 de 6) | +1,65 | 66 % / −0 % | no (Cruz Azul 6) | Contexto: local obligado a ir por el partido, semifinal; esperado 11,15; los dos son de ≥ 10 en 6–7 de sus últimos 10. Regularidad parcial | Directos (solo 1 de 6 sobre 9,5; ida con 4 córners en 36 remates) y Cruz Azul con gol temprano que apague el ritmo |
| 2 | Toluca Más 4,5 | 1,83 | 8 (propio) / 5 (Cruz Azul concede) (D 3 de 6) | +1,85 | 58 % / +6 % | no (Cruz Azul concede 5 de 10) | Regularidad del propio Toluca (8 de 10) y ventaja: Toluca es el que sacó más córners en promedio; contexto parcial (si Toluca marca o Cruz Azul le da la pelota) | Toluca va con +1 y puede cerrarse; en los últimos 5 solo 3 de 5 y 5,6 de media; en la ida sacó 3; el 7,7 está inflado por 17 y 15 |
| 3 | Total Menos 11,5 | 1,52 | 8 / 5 (D 6 de 6) | +0,35 | 58 % / −12 % | no (Toluca 5) | Directos (6 de 6 bajo 11,5, promedio 8,2) y ida de 4 córners; Toluca cerrado | Colchón mínimo; el modelo lo valora por debajo del precio; partido abierto 36 % del modelo y Toluca con totales de 20 y 22 en el historial. Es la cara opuesta de la 1: no combinar |
| 4 | Hándicap córners Toluca +1,5 | 1,70 | 6 / 9 | n/a | s/d | no (Cruz Azul 6) | Toluca perdió el duelo de córners por 2+ solo 1 de 10; Cruz Azul solo ganó por 2+ 4 de 10 | Calculado a mano; el modelo no lo cubre; si Cruz Azul domina de verdad (local, obligado) 2+ de diferencia es lo esperable |
| 5 | Córners 1T Menos 5,5 | 1,60 | sin dato | (modelo 5,0) | 59 % / −5 % | no evaluable | Partido decisivo: primeros tiempos más cerrados (contexto del repo); Toluca con ventaja | No hay estadística por tiempo; local obligado puede abrir fuerte los primeros 45' |
Menciones: Cruz Azul Más 5,5 @1,75 (propio 4 / Toluca concede 3, colchón −0,7, p 50 %, EV −12 %: el contexto la pide, los datos no); Total Menos 10,5 @1,87 (L 7 / V 3); Total Más 10,5 @1,87 (L 3 / V 7).

## Predicción comprobable (para el `guion` de la nota)
1. `{"tipo":"corners_mas","linea":9.5}` total del partido ≥ 10 córners (cuota 1,52). Lectura: local obligado + eliminatoria; se rompe con el gol temprano de Cruz Azul o si es un partido trabado como la ida (4).
2. `{"tipo":"corners_mas","equipo":"visitante","linea":4.5}` Toluca ≥ 5 córners (1,83).
3. La nota ya tenía `corners_menos 13.0 @1,38` (4-dic): sigue siendo coherente (total ≤ 13, p 74 %) pero ya no es 1,38 sino ≈ 1,32 (Menos 12,5 @1,32 y Menos 13,5 @1,19 hoy).
(No pongo «equipo con más córners»: Betano paga Cruz Azul 1,62 y los datos del equipo dicen Toluca; no hay lectura que decida.)

## Si el BB lleva una pata de córners
- Recomendación de lectura: UNA sola, la 1 (Total Más 9,5 @1,52) si el contexto de «local obligado» es la hipótesis del combo, o la 2 (Toluca Más 4,5 @1,83) si la hipótesis es que Toluca sí sale a ganar su pelota. No mezclar las dos ni con goles Más (misma hipótesis: tres patas con el mismo guion).
- Las patas del partido que sí cumplen 7 de 10 están fuera de córners (con cuotas de la ficha del 4-dic; releer en el catálogo): remates de Toluca Más 10,5 (8 / 8, D 5 de 6) y tiros al arco de Toluca Más 3,5 (9 / 9). Cuotas del catálogo de las 21:10: tiros al arco Toluca Más 3,5 @1,62; remates Toluca Más 10,5 @1,57. Los precios BB reales de combinaciones salen del `mc-leg`, no de este archivo.

## Límites
- Cuotas de las 21:10; pueden haberse movido; el precio real del BB no se leyó aquí.
- Sin posesión/centros/toques en el área de los últimos 10 y sin árbitro anunciado; once solo probable (Sofascore); no hay dato de córners por jugador ni de cobradores.
- Sin estadística por tiempo: las líneas de 1T/2T no se evalúan con X de 10.
- p y EV del modelo salen de `registro/lineas.csv` (lectura del 4-dic); el modelo de córners no le gana al precio en el histórico (Brier 0,1683 contra 0,1678); los criterios de tipsters no están verificados.
- Cada equipo, en sus últimos 10, contra rivales distintos y en cualquier sede; la ficha no separa casa/visita de córners. Dos partidos extremos de Toluca (22 y 17 córners totales) mueven su promedio.
- Mi cálculo a mano de hándicap y «equipo con más» usa las series de cada equipo, no enfrentamientos entre los dos.
