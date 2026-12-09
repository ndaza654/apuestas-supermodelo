# Córners · Atlético Nacional – Once Caldas (Primera A, cuadrangular A, fecha 6) · 19:30 Bogotá
Agente `corners` · escrito 9-dic-2026 17:40 Bogotá.
Fuentes leídas: `estrategias/corners.md`; ficha `fichas/ficha_atletico-nacional-once-caldas.md|json` (Sofascore, últimos 10 de cada equipo, cualquier sede, + 6 directos); `sofascore/atletico-nacional-once-caldas.json` (sede L/V por partido, directos con orientación [Nacional, Caldas], estadística de 1T); `notas/`, `contexto/`, `arbitros/`; `onces_probables_col_1735.md` (leído 17:33, sin once oficial, sale ≈ 18:30); catálogo `bb/catalogo_col_1730.json` (cuotas leídas 17:20 Bogotá = 22:20Z; solo estas líneas); `registro/lineas.csv` (p del modelo, cuotas del 02:18Z, casi idénticas al catálogo); `recoleccion/bb_conjunto.py`.
Límites: sin precio real `mc-leg` (el catálogo da cuotas por pata, no el precio del combo); sin once oficial; posesión/centros solo promedios de la ficha; no se leyó nada de prensa; clima no se recolecta.

## Enfoque de mercados (córners)
Partido de Nacional como dominador de campo (posesión 62,8 %, toques en el área 22,4, remates 18,0) contra un Caldas que pasa de 5,3 córners a favor como visitante-contragolpeador y concede 5,3. Total esperado 9,85 (línea central 9,5: sin margen); la única línea de total con «cumple» es Más 8,5 a 1,50. Por equipo, Nacional Más 5,5 queda pegado al esperado (5,35) y Caldas Más 3,5 tiene el mejor colchón (+1,0). El hándicap de córners (-2,5 Nacional) choca con el esperado (diferencia +0,85) y con los directos.

## Lectura de córners (11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo | Origen del criterio |
|---|---|---|---|---|
| 1 | Quién tiene la pelota | Posesión Nacional 62,8 % a favor / 37,2 % concede; Caldas 48,6 / 51,4. xG 1,5 vs 1,2; remates 18,0 vs 13,9. 1X2 Betano 1,75 / 3,75 / 4,70; modelo 60-23-17. Nacional domina. | + para córners de Nacional y para el total moderado; – para Caldas (cede territorio) | tipster + lección 4-nov |
| 2 | Estilo y centros | Centros intentados: Nacional 17,5 (concede 11,9), Caldas 15,1 (concede 15,9). Ninguno pasa de 20 (filtro 1 del video: no cumple). Remates bloqueados Nacional 4,8 (alto: genera córners sin centro). Toques en el área 22,4 vs 16,9. Caldas concede 15,9 centros: Nacional debería centrar más que su media. | Mixto: – en el filtro de centros > 20, + en toques/bloqueados | tipster (video @ingenieroanalista10, sin verificar; correlaciones descriptivas del repo) |
| 3 | Qué concede el rival | Caldas concede 5,3 córners/partido (alto); Nacional concede solo 3,7 (bajo). Ajuste por rival (`ficha_ajustada.py`): no corrido. | + Nacional Más (Caldas concede), – Caldas Más (Nacional concede poco, aunque Caldas hace 5,3) | tipster |
| 4 | Marcador esperado / gol temprano | Nacional necesita ganar (1.º, 40 pts); venía 1G 3E 1P; empates en 7 de 10 de Nacional y 4 de 6 directos. Si Nacional no se adelanta empuja (+ córners suyos); si se adelanta baja el ritmo. Guion existente: ritmo «cerrado», goles Menos 3,5. | + Nacional Más y total ≥ 9 si el 0-0/1-1 se mantiene; – si hay gol temprano local | tipster + notas |
| 5 | Partido desigual | No es muy desigual en córners: esperado 5,35 vs 4,50 (diferencia 0,85). Regla: sumar el esperado de cada equipo (9,85) y preferir córners del dominador a total alto. Lección 4-nov: total alto con dominador falla. | Neutral: no hay motivo para total ≥ 10,5 (Más 10,5 col -0,65) | lección 4-nov |
| 6 | Alineación | Ver «Efecto del once» abajo. | Mixto, sobre todo negativo para el centro-área de Nacional | tipster + regla 8-dic del usuario |
| 7 | Qué se juegan | Nacional necesita ganar (regla por tabla, no leída de prensa); Caldas 5.º, no necesita ganar, 1G 1E 3P últimos 5 (2 goles a favor, 6 en contra). Sin derbi, sin rotación anunciada. | + Nacional Más córners; + total | usuario + tipster |
| 8 | Clima y cancha | Sin dato (no se recolecta clima por decisión del usuario). | sin dato | tipster |
| 9 | Liga y nivel | Primera A colombiana; promedios de la misma liga (Sofascore), sin cruce de ligas. Los 4 enfrentamientos recientes son del mismo cuadrangular. | sin efecto | lección 8-nov |
| 10 | Regularidad y directos | Total Más 8,5: Nacional 7/10, Caldas 8/10, directos 4/6 → CUMPLE. Caldas Más 3,5: 5/10 y 8/10 → no cumple. Nacional Más 5,5: 5/10 y 5/10, directos 1/6 → no cumple. Ninguna otra línea cumple en ambos. | + solo Más 8,5 | usuario (≥ 7 de 10) |
| 11 | Línea y cuota | EV = p·cuota − 1 con la p del modelo (`lineas.csv`): ver tabla. El modelo no le gana al precio en córners (Brier 0,1683 vs 0,1678). Solo Caldas Más 3,5 sale con EV positivo (+5,1 %) y trae alerta del modelo. | informativo | medición |

Medición de referencia: córners 51 % de acierto en los boletos del usuario (Más 48 %); los puntos 1–9 son criterios de tipsters sin resultados verificados.

## Todas las líneas de córners que ofrece Betano (catálogo 17:30; no se excluye ninguna)
Esperado: Nacional 5,35 (5,4 a favor / 3,7 en contra del rival), Caldas 4,50 (5,3 / 5,3), total 9,85. «L» = últimos 10 de Nacional, «V» = últimos 10 de Caldas, «D» = 6 directos (cualquier sede). p = modelo (`lineas.csv`); EV = p·cuota − 1; equilibrio = 1/cuota.

### Total del partido
| Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV | Equilibrio |
|---|---|---|---|---|---|---|---|---|---|---|
| Más 8,5 | 1,50 | 9,85 | +1,35 | 7 de 10 | 8 de 10 | 4 de 6 | **sí** | 62,2 % | -6,8 % | 66,7 % |
| Menos 8,5 | 2,42 | 9,85 | -1,35 | 3 de 10 | 2 de 10 | 2 de 6 | no | 37,9 % | -8,4 % | 41,3 % |
| Más 9,5 | 1,85 | 9,85 | +0,35 | 4 de 10 | 5 de 10 | 2 de 6 | no | 49,2 % | -9,0 % | 54,1 % |
| Menos 9,5 | 1,85 | 9,85 | -0,35 | 6 de 10 | 5 de 10 | 4 de 6 | no | 50,8 % | -6,0 % | 54,1 % |
| Más 10,5 | 2,37 | 9,85 | -0,65 | 2 de 10 | 4 de 10 | 1 de 6 | no | 37,4 % | -11,3 % | 42,2 % |
| Menos 10,5 | 1,52 | 9,85 | +0,65 | 8 de 10 | 6 de 10 | 5 de 6 | no (V 6) | 62,6 % | -4,9 % | 65,8 % |
Totales de los últimos 10 — Nacional: 13, 11, 7, 9, 10, 8, 9, 5, 10, 9; Caldas: 9, 14, 9, 13, 10, 8, 9, 5, 14, 15; directos: 10, 8, 9, 5, 13, 9. El rango 9–10 (entre las dos líneas Más 8,5 y Menos 10,5) se dio 5 de 10 (Nacional) y 4 de 10 (Caldas): corredor angosto.

### Por equipo (Betano solo ofrece el lado Más)
| Línea | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | EV |
|---|---|---|---|---|---|---|---|---|---|
| Nacional Más 5,5 | 1,75 | 5,35 | -0,15 | 5 de 10 (propios) | 5 de 10 (Caldas concede) | 1 de 6 | no | 43,9 % (alerta) | -23,2 % |
| Caldas Más 3,5 | 1,78 | 4,50 | +1,00 | 5 de 10 (Nacional concede) | 8 de 10 (propios) | 4 de 6 | no (L 5) | 59,1 % (alerta del modelo: sí) | +5,1 % |
Sede: Nacional de local (5 partidos) hizo 6, 7, 4, 6, 9 (media 6,4) y concedió 5, 2, 4, 3, 1 (3,0): Más 5,5 en 4 de 5 como local; Caldas de visitante (5 partidos) hizo 7, 6, 4, 3, 6 (5,2): Más 3,5 en 4 de 5. Con sede ajustada: Nacional ≈ (6,4 + 5,6 que concede Caldas de visita)/2 = 6,0; Caldas ≈ (5,2 + 3,0)/2 = 4,1. Muestras de 5: indicio, no criterio.
Directos (orden [Nacional, Caldas]): 3-7, 4-4, 6-3, 4-1, 4-9, 4-5 (11-21, 11-17, 11-14, 11-10 de 2026, 05-01-2026 y 22-10-2025). Nacional hizo 4,2 de media (más de 5,5 en 1 de 6); Caldas 4,8 (más de 3,5 en 4 de 6).

### Primer tiempo (la ficha NO tiene estadística por tiempo: «no cumple» no aplica; datos de apoyo, fuera del criterio)
La ficha lo declara sin estadística por tiempo. Sin embargo `sofascore/atletico-nacional-once-caldas.json` trae `stats_1t` en 8 de 10 partidos de Nacional y 7 de 10 de Caldas (faltan los de Copa Colombia y otros): se usa solo como pista con n pequeño. No cumple la regla de 10 partidos y no se puede comparar con el 7 de 10.
| Línea | Cuota | Dato 1T (Sofascore, n pequeño) | p modelo | EV con p modelo |
|---|---|---|---|---|
| 1T total Más 4,5 | 1,85 | 1T total > 4,5: Nacional 6 de 8, Caldas 6 de 7 (12 de 15); media de 1T Nacional 4,9, Caldas 5,6 | 45,9 % | -15,1 % |
| 1T total Menos 4,5 | 1,87 | 3 de 15 | 54,1 % | +1,2 % |
| 1T Nacional Más 2,5 | 1,70 | Nacional propios 1T > 2,5: 5 de 8; Caldas concede > 2,5: 3 de 7 | sin modelo | sin dato |
| 1T Nacional Menos 2,5 | 2,05 | 3 de 8 y 4 de 7 | sin modelo | sin dato |
| 1T Caldas Más 1,5 | 1,75 | Caldas propios 1T > 1,5: 6 de 7; Nacional concede > 1,5: 6 de 8 | sin modelo | sin dato |
| 1T Caldas Menos 1,5 | 1,95 | 1 de 7 y 2 de 8 | sin modelo | sin dato |
Discrepancia a vigilar: el modelo da 46 % a 1T Más 4,5 y los 15 partidos con 1T dan 80 %. Con media total 9,85 y ≈ 50 % de córners en 1T, 4,9 es el centro de la distribución, no 80 %; los partidos sin dato de 1T (sobre todo Copa) pueden sesgar. No se toma el 80 % como probabilidad.

### Hándicap de córners (2 vías) y equipo con más córners
| Selección | Cuota | Dato | p / EV |
|---|---|---|---|
| Nacional -2,5 (gana por 3+) | 1,95 | Esperado de diferencia +0,85 vs 2,5 (colchón -1,65). Nacional ganó por 3+ en córners 5 de 10 partidos; Caldas perdió por 3+ en 3 de 10; directos 2 de 6 (11-14 y 11-10). Como local Nacional 3 de 5, Caldas de visita 2 de 5. | sin modelo; frecuencia ≈ 40 % → EV ≈ -22 % |
| Caldas +2,5 (no pierde por 3+) | 1,65 | Complemento: Nacional no ganó por 3+ en 5 de 10; Caldas no perdió por 3+ en 7 de 10; directos 4 de 6. Colchón +1,65. No cumple 7/10 en ambos (5 y 7). | sin modelo; frecuencia ≈ 60 % → EV ≈ -1 % |
| Equipo con más córners: Nacional | 1,36 | Nacional más córners 6 de 10, empate 1; directos 2 de 6 (Caldas 3, empate 1). Cuota < 1,50: no sirve como pata del BB. | implícita 73,5 % (con margen) |
| Empate | 7,00 | Nacional 1 de 10 empates; Caldas 2 de 10; directos 1 de 6. | — |
| Caldas | 3,70 | Caldas más córners 3 de 10, empate 2; directos 3 de 6. | frecuencia ≈ 30 % → EV ≈ +11 % (n pequeño, sin modelo) |
Mercado «Tiros de Esquina – Triple (9)»: Betano lo lista pero sin selecciones en el catálogo: no se analiza.

## Efecto del once probable (sin once oficial; guion, no solo jugadores)
Nacional 4-2-3-1: Armani; Reyes, N. Parra, Tesillo, Román; M. Uribe, J. Zapata; M. Moreno, James, Sarmiento; Rengifo. Ausentes: Morelos (baja), Cardona, Campuzano, E. Cabrera. Caldas 4-2-3-1 completo (F. Parra; Cuesta, Castaño, Londoño, Patiño; Nieto, Colorado; Barrios, Quiñones, Pipe Gómez; Jefry Zapata), sin ausentes.
- Nacional sin Morelos (9 de referencia): Rengifo es 9 móvil y James/Sarmiento/Moreno juegan por dentro y en circulación: menos juego de centro al área y de rematador de cabeza. Efecto en córners de Nacional: levemente **en contra** del volumen de centros (ya es bajo: 17,5/partido), pero los córners nacen también de remates bloqueados y de toques en el área (22,4), que no dependen del 9. Neto: **sin efecto claro / leve en contra** para Nacional Más 5,5 y el hándicap -2,5.
- Laterales Reyes y Román + extremos Moreno y Sarmiento: Nacional sigue con anchura; la banda sigue siendo vía de córners (**a favor** moderado de Nacional Más y del total ≥ 9). Sin Campuzano (recuperador) y sin Cardona (creativo): menos control del medio, más pelota perdida y contragolpes de Caldas (Barrios, Quiñones): **a favor** de Caldas Más 3,5 y de Caldas +2,5 (Caldas no se queda sin salidas); en contra de un dominio aplastante (apoya que el hándicap -2,5 de Nacional sea difícil).
- Caldas completo con 4-2-3-1 compacto y contraataque: **sin efecto** sobre los córners propios respecto a su media de 5,3 (visitante como jugó los últimos); neutro para el total.
- Dato que falta: ninguna estadística individual de centros/córners cobrados por jugador en la ficha (no se leyó): no se sabe quién cobra los tiros de esquina (sin dato). Si el once oficial trae cambios (sobre todo Rengifo o los extremos), reevaluar Nacional Más y el hándicap.

## Contexto a favor / en contra por línea (leído en `notas/` y `contexto/`)
- Contexto del repo para córners: «Nacional necesita ganar: empuja, centra más» (+); «lo esperado (9,8) pegado a la línea principal 9,5» (=); «Caldas suele hacer 5,3 pero Nacional concede 3,7: algo tiene que ceder» (=).
- Árbitro Ulloa: sin dato de córners en ValueStats (tarjetas 4,65 amarillas, 0,30 rojas y 7 penales en sus últimos 20; faltas ≈ 22,9 por partido en liga): partido con muchas interrupciones y penales; los penales suman un córner solo si el portero ataja: **sin efecto medible**.
- Tabla/importancia alta: ambos pelean el cuadrangular (40 y 33 puntos): partido serio, no de rotación.
- Forma: Nacional con 5 goles a favor y 5 en contra últimos 5; Caldas con 2 y 6: Caldas mal de goles pero estable en córners (5,3).

## Las 5 mejores patas de córners (con cuota ≥ 1,50, apta como pata de BB)
Orden por respaldo (regularidad + contexto + p), sin excluir las demás (están en las tablas).
1. **Total Más 8,5 @1,50** — única que cumple (7/10 · 8/10), directos 4/6, esperado 9,85, colchón +1,35, p modelo 62,2 % contra 66,7 % que exige el precio (EV -6,8 %). Contexto: Nacional necesita ganar y Caldas concede 5,3 (+); once sin Morelos/centros (leve -). Efecto del once: sin efecto. Cuota exactamente 1,50: comprobar en `mc-leg` que no baje a 1,49.
2. **Caldas Más 3,5 @1,78** — Caldas 8/10 (propios), directos 4/6 (Caldas 4+ en 4 de 6), colchón +1,00, p 59,1 % vs equilibrio 56,2 % (EV +5,1 %, alerta del modelo: sí). Contra: Nacional concede solo 3,7 (5/10, no cumple) y domina la posesión. Efecto del once: a favor (Nacional sin Campuzano/Cardona = más espacio para contragolpes; Caldas completo).
3. **Total Menos 10,5 @1,52** — Nacional 8/10, Caldas 6/10 (no cumple por 1), directos 5/6, colchón +0,65, p 62,6 % vs equilibrio 65,8 % (EV -4,9 %). Es la pata de seguridad contra un partido que se rompe; con Más 8,5 forma un corredor 9–10 (5/10 y 4/10): no sirve junto a ella. Efecto del once: sin efecto.
4. **Hándicap Caldas +2,5 @1,65** — Caldas no perdió por 3+ en 7 de 10, Nacional no ganó por 3+ en 5 de 10, directos 4/6, colchón +1,65; frecuencia ≈ 60 % vs equilibrio 60,6 % (EV ≈ -1 %, sin modelo). Efecto del once: a favor (Nacional sin 9 ni creativo). Compatible con Caldas Más 3,5.
5. **1T Caldas Más 1,5 @1,75** — pista de 1T (n 7–8, fuera del criterio oficial): Caldas 1T > 1,5 en 6 de 7 y Nacional concede > 1,5 en 6 de 8. Sin p del modelo. Alternativa del mismo tipo: 1T total Más 4,5 @1,85 (12 de 15, ver discrepancia con el modelo, 46 %). Dato de 1T, sin estadística oficial de tiempo: se dice así.
Fuera del top 5 pero a mirar: Más 9,5 @1,85 (col +0,35, 4/10 y 5/10, no cumple), Nacional Más 5,5 @1,75 (col -0,15; no cumple; en contra sin Morelos), Caldas «más córners» @3,70 (solo si se busca cuota; n pequeño), Nacional -2,5 @1,95 (en contra: colchón -1,65, directos 2/6). Equipo con más córners Nacional @1,36 no entra a un BB (cuota < 1,50).

## Compatibilidad entre patas en un BB (correlación) — «X de 10 conjunto»
Calculado con `recoleccion/bb_conjunto.py` (Nacional N de 10 · Caldas N de 10; facilidad, no probabilidad; cualquier sede, estadística de partido completo):
| Combo | Nacional | Caldas | Lectura de la correlación |
|---|---|---|---|
| Total Más 8,5 | 7 de 10 | 8 de 10 | pata sola |
| Más 8,5 + Caldas Más 3,5 | 3 de 10 | 7 de 10 | Positiva (Caldas ≥ 4 empuja el total). Compatible; Betano descuenta algo. En Caldas 7/10 se dio; en Nacional solo 3/10 porque sus rivales hicieron 4+ córners en solo 5 de 10 partidos |
| Más 8,5 + Nacional Más 5,5 | 5 de 10 | 5 de 10 | Positiva, pero Nacional Más 5,5 no cumple |
| Caldas Más 3,5 + Nacional Más 5,5 | 1 de 10 | 4 de 10 | Se dan juntas solo en partidos de ≥ 10 córners; casi redundante con Más 9,5 y con el total; **no recomendable** (los dos equipos sacando muchos córners rara vez a la vez en sus muestras) |
| Más 9,5 + Caldas Más 3,5 | 2 de 10 | 5 de 10 | Compatible, pero exigente |
| Más 8,5 + Menos 10,5 | 5 de 10 | 4 de 10 | Corredor 9–10: compatible por estructura, dos patas casi sin ganancia de cuota (1,50 × 1,52) |
| Más 9,5 + Menos 9,5 / Más 8,5 + Menos 9,5 | — | — | Incompatibles / casi excluyentes (Más 8,5 y Menos 9,5 dejan solo 9 córners: 3 de 10 y 3 de 10); no usar |
| Caldas Más 3,5 + Nacional Menos 5,5 (no ofrecida) | 4 de 10 | 4 de 10 | no existe en Betano: solo Más para Nacional |
| Más 8,5 + Caldas 3,5 + Nacional Más 4,5 (no ofrecida) | 1 de 10 | 5 de 10 | no existe |
Reglas de correlación prácticas:
- **Positivamente ligadas** (se dan juntas; Betano baja el precio): total Más con Caldas Más 3,5 o con Nacional Más 5,5; hándicap Nacional -2,5 con Nacional Más 5,5; 1T con total Más.
- **Contrarias entre sí** (no combinar): Nacional -2,5 con Caldas Más 3,5 (si Caldas saca 4+, Nacional necesita 7+); Nacional -2,5 con Caldas +2,5; total Menos con Caldas/Nacional Más.
- **Redundantes**: Nacional Más 5,5 + Caldas Más 3,5 ya implica total ≥ 10 (Más 8,5 y 9,5 quedarían incluidas).
- Precio del BB: tres patas de córners con cuota ≥ 1,50 cuyo producto llega a 5,00 son pocas: Más 8,5 (1,50) · Caldas 3,5 (1,78) · 1T Más 4,5 (1,85) = 4,94 (< 5,00); Caldas 3,5 · 1T Caldas Más 1,5 · 1T total Más 4,5 = 5,76 pero fuertemente correlacionadas (Betano bajará mucho el precio real, como en los 3 remates 5,17 → 3,00). Sin `mc-leg` no se puede afirmar que un combo solo de córners llegue a 5,00; lo realista es **1–2 patas de córners (p. ej. Más 8,5 y/o Caldas Más 3,5) dentro de un BB con otra familia** (lo decide el agente `combinadas`). «X de 10 conjunto» declarado arriba; los 1T no tienen serie oficial y por eso no se calculó el conjunto con ellos.

## Predicción comprobable (para el `guion`)
- Principal: **`{"tipo":"corners_mas","linea":8.5}`** (ya está en el guion): total de córners ≥ 9. Esperado 9,85; se rompe con gol temprano de Nacional y partido trabado.
- Secundaria: `{"tipo":"corners_equipo_mas","equipo":"visitante","linea":3.5}` — Caldas ≥ 4 córners.
- De diferencia: Nacional **no** gana los córners por 3 o más (hándicap Caldas +2,5 se da).
- Sin predicción firme del equipo con más córners (Nacional 6/10 en su muestra; directos Caldas 3, Nacional 2, empate 1); si se escribe, «local o empate» con confianza baja.

## Límites
- Cuotas del 17:20 (catálogo): relectura y precio real `mc-leg` pendientes antes de enviar; cuota 1,50 de Más 8,5 al borde del mínimo del BB.
- Once probable, no oficial (≈ 18:30): reevaluar con Rengifo/James/extremos y Caldas.
- Sin estadística de 1T en la ficha oficial (hay `stats_1t` en Sofascore para 8 y 7 partidos; es solo pista); sin posesión/centros por jugador y sin quién cobra los córners.
- Hándicap y «equipo con más» no están en `lineas.csv`/ficha: sus frecuencias son cálculo propio de las series de la ficha, sin p del modelo.
- Criterios 1–9 de tipsters sin resultados verificados; «cumple» no separó aciertos de fallos en patas del usuario (66 % vs 67 %); n por equipo = 10 partidos con rivales distintos (liga colombiana, muestra de la misma fase del torneo).
