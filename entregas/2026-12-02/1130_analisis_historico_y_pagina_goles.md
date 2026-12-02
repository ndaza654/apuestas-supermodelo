# Análisis histórico del proyecto (4-nov → 2-dic) y diseño de la página de GOLES para tu papá

**Fecha y hora:** 2-dic-2026, ~11:30 Bogotá · **Fuentes:** `registro/` (lineas.csv 332.848 filas, 24 jornadas, 505 partidos; sugerencias.csv; analisis_historial_boletos.json; aprendizaje_combos.json), `jornadas/*/balance/`, backtest de 48.447 partidos con cuota (`pruebas/backtest/datos.json`), 112 precios REALES de Bet Builder de goles leídos en Betano el 2-dic (`analisis/goles/bb_precios_goles_2dic.csv`).
**Límites:** boletos hasta el 1-dic (los de hoy siguen abiertos); Betano no da fecha de boleto; los precios de combos de goles de partidos pasados se **estiman** con un modelo ajustado a 112 precios reales (error típico 2–5 %); el backtest de 48 k partidos es de clubes europeos/Brasil, no de selecciones ni ligas menores. Todo lo de abajo es lectura de datos, no promesa.

---

## 1. Respuesta corta (lo que importa para decidir)

1. **Tu resultado real es +$455.110 en 222 boletos con dinero (ROI +11,2 %), pero no se puede distinguir de suerte.** Con intervalo de confianza del 90 % el ROI va de **−17 % a +40 %**. Quitando solo el boleto más grande baja a **+4,6 %**. Las semanas: +4,9 % · **−59,4 %** · +24,8 % · +44,0 %. La varianza manda.
2. **Lo único que ha rendido es el Bet Builder de UN partido con Boost** (94 boletos, **+37,4 %**; sin el mayor cobro +28,8 %; rango 90 %: **−5,9 % a +81,6 %**). Es la única ventaja estructural (el +25 % de Betano sobre la ganancia) y aun así no está confirmada con esta muestra. **Combinadas entre partidos: 114 boletos, −18,7 %**. Sencillas: 14, −2,4 %.
3. **Nada de lo que construimos (X de 10, «cumple», colchón, modelo, contexto, previas) le gana al precio fuera de muestra.** El acierto de las líneas con «cumple» (≈ 81–83 %) es el mismo que ya paga la cuota (≈ 82 %). En 48 k partidos: Menos 2,5 con «ambos ≥ 7 de 10»: acierto 57,1 % contra 61,2 % que implica la cuota (ROI −6,9 %, igual al de apostar a ciegas −6,6 %).
4. **Para goles, a precios reales de Betano, ninguna de las combinaciones de tu papá da ganancia plana.** «Más» está caro (goles Más: −19,2 % en 11.897 líneas); «Menos» está cerca de justo (−5,8 %, que es básicamente el margen de la casa).
5. **Por eso «que quede súper rentable» no lo puedo prometer, y no sería honesto.** Lo que sí se puede construir es una página de goles que (a) muestre el precio real y la probabilidad honesta de cada combinación, (b) ponga los límites de riesgo que un apostador «sin importar la cuota» necesita, (c) mida el resultado de verdad (la memoria que hoy falta) y (d) señale el pequeño número de casos donde el número sí podría estar a favor, para confirmarlos o descartarlos con datos.

---

## 2. Qué hicimos (línea de tiempo)

| Fecha | Qué se construyó |
|---|---|
| 4–8 nov | Primeras selecciones y picks a mano; libro de apuestas (xlsx). |
| 9–12 nov | Líneas Betano con cuota, p, EV; primeras calificaciones. |
| 13–15 nov | Regla «últimos 10 partidos + directos», «X de 10» y «cumple ≥ 7»; historial por jugador; contexto por partido/mercado; dashboard v2 público. |
| 16 nov | Backtest histórico (50 k partidos): el filtro sube el acierto, pero el precio ya lo descuenta. |
| 18–19 nov | Ambos marcan / 1X2; árbitro obligatorio; BB Boost (precio real con `mc-leg`); aprender de las combinadas. |
| 22–26 nov | «Buena cuota por línea», foco por mercados según tu historial, Sofascore como fuente principal, guion comprobable, previas de Flashscore. |
| 29 nov–1 dic | Cómo lees tú los partidos; reflexión de combinadas; modo «criterio libre». |
| 2 dic | Combinada de 10 con apuesta gratis; este análisis. |

---

## 3. Resultados globales (dinero real, 4-nov → 1-dic)

| Corte | Boletos | ROI | IC 90 % | Sin el mayor cobro |
|---|---:|---:|---|---:|
| Todo | 222 | **+11,2 %** | −16,9 % a +39,8 % | +4,6 % |
| BB de 1 partido | 94 | **+37,4 %** | −5,9 % a +81,6 % | +28,8 % |
| Combinada entre partidos | 114 | −18,7 % | −53,8 % a +21,8 % | −34,7 % |
| Sencilla | 14 | −2,4 % | −65 % a +85 % | −28,8 % |

Por cuota del boleto: **5–8 → +35,8 %** (81 boletos; es donde viven los BB Boost); 3–5 → −10,1 %; 8+ → +11,9 % (47 boletos, 8,5 % de acierto).
Cómo se pierde: 83 de 176 pérdidas fueron **por una sola pata** (35 por una sola unidad de margen); 4+ patas se dan ≈ 14 %.
Patas sueltas (todas): córners 55,5 %, goles 67,6 %, tarjetas 68,5 %, tiros al arco 72,8 %, saques de meta 83 %. **Goles por línea:** Más 0,5 → 70 % (40), Más 1,5 → 68 % (41), Más 2,5 → 76 % (33), **Menos 3,5 → 78 % (18 de 23)**, Menos 2,5 → 64 %, Menos 4,5 → 50 % (8), Menos 1,5 → 38 % (8).
Lo enviado por Claude (sin boost, 24 jornadas): sencillas 4.548 → 72,9 % de acierto, ROI plano **−3,5 %**; combinadas del mismo partido −9,6 %; Bet Builder +5,3 % (n 186, sin boost; muestra pequeña).

## 4. Qué pasa con las líneas (332 k) y con el backtest (48 k)

- ROI plano por mercado-lado (apostar TODAS las líneas de Betano): goles Más −19,2 %, goles Menos −5,8 %, córners Más −8,0 %, córners Menos −6,9 %, tiros al arco Más −6,4 %, remates Más +2,8 % (único positivo), tarjetas Más −18,6 %, tarjetas Menos −8,5 %, fueras Menos −1,7 %. «Más» sistemáticamente más caro que «Menos».
- Backtest 48.447 partidos, Menos 2,5 con la cuota de cierre: sin filtro −6,6 %; «ambos ≥ 7 de 10 con ≤ 2 goles» −6,9 %; cuota 1,30–1,59 «cumple» **−3,0 %** (n 685). Solo 2022–26 con «cumple 7» da −0,4 % (n 238, no concluyente). **El filtro no vence al margen de la casa.**
- La señal «Menos + cumple + cuota 1,30–1,59» que aparecía en Betano (+6,9 %, n 348) **no se confirma** en el backtest (−3,0 %). Se queda como hipótesis.

## 5. Los combos de goles de tu papá a precio REAL de Bet Builder

El precio de Betano **no es el producto de las cuotas**: baja cuando las patas se correlacionan (marcar ↑ goles totales). Ajusté un modelo de la razón precio-real/producto con 112 precios reales (16 partidos × 7 parejas) y lo apliqué a 443–454 partidos con cuotas leídas del repo:

| Combo (siempre Más 0,5 del equipo + total) | Acierto | Precio medio | **ROI plano** |
|---|---:|---:|---:|
| Local marca + Menos 2,5 | 25,1 % | 3,76 | −15,1 % |
| Local marca + **Menos 3,5** | 43,6 % | 2,18 | **−11,2 %** |
| Local marca + Menos 4,5 | 60,7 % | 1,62 | −6,2 % |
| Visitante marca + Menos 2,5 | 22,1 % | 4,79 | −12,4 % |
| Visitante marca + **Menos 3,5** | 38,5 % | 2,73 | **−7,2 %** |
| Visitante marca + Menos 4,5 | 52,4 % | 1,93 | −6,3 % |
| *Favorito local (cuota < 1,25) + Menos 4,5* | 70,6 % | 1,48 | **+3,9 %** (1.ª mitad de la muestra −1,6 %, 2.ª mitad +9,2 %: inestable) |

Con el mismo ROI medio, qué tan probable es terminar en positivo (simulación, 4.000 repeticiones):

| Combo | 50 apuestas | 200 apuestas | Rango 90 % en unidades (200 ap.) |
|---|---:|---:|---|
| Local + Menos 3,5 | 22 % | **7 %** | −45,8 a +2,0 |
| Visitante + Menos 3,5 | 34 % | 20 % | −43,2 a +15,5 |
| Local + Menos 4,5 | 30 % | 12 % | −30,9 a +5,1 |
| Favorito + Menos 4,5 | 65 % | 78 % | −8,5 a +22,9 |

**Cuidado con el único positivo:** salió de mirar ~12 combinaciones; con tantas pruebas, una positiva aparece por azar con frecuencia. Es una hipótesis para vigilar (necesita confirmarse en datos nuevos), no un sistema.

Sobre «sin importar la cuota»: con las combinaciones de arriba el patrón es matemático, no de mala suerte: a cuota baja se pierde poco por apuesta pero se acierta mucho (la ilusión de «casi siempre gano»), y una sola caída borra 3–5 ganadas. Con ROI plano de −6 % a −11 % y apuestas sin tope, el saldo esperado es negativo y la racha mala es larga.

## 6. Lo que SÍ es una ventaja estructural y cómo encaja con goles

El **BB Boost (+25 % sobre la ganancia)** sube el EV de un combo de precio justo de ≈ −8 % a ≈ +3 % (precio 2) o ≈ +11 % (precio 5). Condiciones: **mínimo 3 selecciones, cada una ≥ 1,50, precio total ≥ 5,00** (leer el % en el cupón). Para goles solos es difícil: las patas típicas de tu papá (equipo marca Más 0,5, Menos 3,5/4,5) suelen estar **por debajo de 1,50**. Candidatas de goles con cuota ≥ 1,50: Más 2,5 / Más 3,5 totales, Más 1,5 de un equipo, Menos 2,5, ambos marcan Sí, resultado. Pero las patas de goles se correlacionan y Betano baja el precio justo ahí. Esto hay que medirlo con precios reales, no suponerlo.

## 7. Propuesta de la página de goles («Goles» — para tu papá)

**Principio:** una herramienta de lectura y control, no un tragamonedas de «picks seguros».

1. **Hoy (por partido):** las 7 parejas estándar de él (local/visitante marca + Menos 2,5/3,5/4,5 y los totales sueltos) con **precio real de Bet Builder**, **probabilidad honesta** (cuotas sin margen + historial 10 partidos + tasa histórica de 48 k partidos) y la bandera «a favor / neutra / en contra del precio». Sin recomendaciones por encima de lo que los datos aguantan.
2. **Panel «BB Boost de goles»:** cuáles combos de 3 patas cumplen las condiciones del boost, con su EV estimado y el «X de 10 conjunto».
3. **Riesgo y plata:** monto sugerido como % fijo de un banco que él define (0,5–1 % por apuesta), tope diario, y el gráfico de «qué tan feo puede ponerse» (como la tabla 5) para cada combo, para que vea lo que significa cuota baja repetida.
4. **Su historial:** donde él anota o pegamos sus boletos; ROI acumulado con intervalo de confianza y comparación contra lo que predijimos (calibración). Es la pieza que hoy falta: no tenemos NINGUNA de sus apuestas reales.
5. **Tablero de hipótesis:** «favorito + Menos 4,5», «Menos + cumple 1,30–1,59» y goles Más 2,5 con contexto: cada una con n, ROI y semáforo; solo pasan a «recomendada» con n ≥ 100 y el intervalo sin cruzar cero.

**Qué necesito de ti/él para hacerla bien:** (a) sus últimos 30–50 boletos (captura o lista: partido, selección, cuota, monto, resultado) para ver qué hace de verdad; (b) con qué banco juega y qué pérdida mensual tolera; (c) si apuesta antes del partido o también en vivo.

## 8. Conclusión de todo el proyecto

- **Lo que hay:** una cadena de recolección y cálculo muy completa y auditable (24 jornadas, 332 k líneas calificadas, backtest, dashboard) que sabe **medir** — y por eso puede decir sin humo que el acierto alto de las líneas filtradas ya viene descontado en la cuota.
- **Lo que no hay:** evidencia de ventaja sobre el precio en ninguna regla de selección. El +11 % de tus boletos viene de pocos BB Boost y es indistinguible de suerte; la parte estructural es el +25 %, no el análisis.
- **Qué haría distinto:** menos volumen de combinadas entre partidos (−18,7 %); BB Boost de 1 partido como producto principal pero contados por **partido** y con precio real; medir CLV (dos lecturas de cuota); y para goles de tu papá: transparencia de riesgo antes que promesa de rentabilidad.
- **Una nota de cuidado, sin sermón:** apostar «sin importar la cuota» y sin tope es el patrón que más fácil arruina un banco; la página debería traer límites por defecto.

*Archivos: `analisis/goles/` (a4_bb_roi, a5_global, a6_riesgo, a7_ic_boletos, h1_backtest50k; resultados en `riesgo.json`, `ic_boletos.json`).*
