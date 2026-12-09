# Santa Fe – Medellín · Goles y resultado · 9-dic-2026 17:40 Bogotá (partido 19:30, El Campín)

**Enfoque de mercados:** goles totales / por equipo / 1T / 2T, ambos marcan, 1X2, doble oportunidad, descanso-final y resultado+Más/Menos, para el armado de un BB Boost (mín. 3 patas, cada una >= 1,50, total >= 5,00, +25 %).
**Fuentes y horas:** cuotas = `bb/catalogo_col_1730.json` (leído 17:20 Bogotá; solo líneas ofrecidas). Ficha de 10 + directos = Sofascore leído 8-dic ~21:22 (la ficha lleva cuotas del 8-dic 21:18: **Más 2,5 pasó de 1,83 a 1,70, BTTS Sí de 1,70 a 1,60, Menos 3,5 de 1,36 a 1,44; el mercado se movió hacia más goles**). Modelo = `informes/..._resultado.json` (8-dic) y una corrida nueva `supermodelo` con las cuotas del catálogo 17:20 (simulación 20.000). Once = `onces_probables_col_1735.md` (probable, sin oficial; sale ≈ 18:30). Árbitro = ValueStats (`arbitros/`).
**Límites:** sin navegador (no se leyó el precio real `mc-leg`); sin goles por tiempo en ninguna fuente del repo (1T/2T = solo modelo y mercado); muestras de 10 y de 4–6 por sede: pistas, no leyes; criterios de tipsters sin verificar.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)

| # | Punto de la ficha (origen) | Dato leído | A favor / en contra / sin dato |
|---|---|---|---|
| 1 | Esperado por equipo = (a favor propio + concedido rival)/2 (usuario; tipster: sumar en partidos desiguales) | SF (1,3+1,1)/2 = **1,2**; Medellín (1,4+0,8)/2 = **1,1**; total **2,3** (n 10+10). xG de Sofascore: SF (1,02+1,54)/2 = 1,28; Med (1,00+0,93)/2 = 0,97; total 2,25. Línea principal 2,5: colchón +0,2 a Menos (informativo). **Mercado hoy espera 2,90** (8-dic: 2,73). Partido no desigual (SF 1,98 / Med 3,70) | A favor de **Menos** (datos). En contra: el mercado y el modelo (calibrado al mercado) esperan ≈ 0,6 goles más que los últimos 10 |
| 2 | Qué se juega y ritmo (tipster: decisivo -> 1T cerrado; necesita ganar -> 2T abierto) | Importancia alta; `decisivo` = false, `derbi` = false; `necesita_ganar`/`le_sirve_empate` = false **por regla de tabla, no leído de prensa** (sin previa Flashscore). SF últimos 3: 1,7 goles/partido (prom. 2,1); Med últimos 3: 2,0 (prom. 2,5). `contexto/` dice «Partido decisivo...» aunque la nota dice decisivo=false: **inconsistencia, no se usa** | Tendencia bajista de ambos = a favor de Menos (débil). Lo del 1T cerrado = **sin dato** (el partido no está marcado decisivo). Necesidad de ganar = sin dato |
| 3 | Bajas y once (usuario) | Probable 4-4-2 vs 4-4-2, doble punta en ambos (Bustos/Fagúndez; J. Martínez/Medina). Ausentes SF: Mateo Puerta. Medellín: **Fabra (lateral titular), Escorcia, Hayen Palacios**. Sin once oficial | Medellín sin su lateral izquierdo y con menos recambio: ligera ventaja de gol para SF por esa banda (a favor de SF Más / Medellín concede). Sin efecto claro sobre el total. Rodallega no está en el probable pero el modelo de jugadores le da 85 % titular: dato por aclarar con el oficial (no cambia líneas de equipo) |
| 4 | Alertas del modelo (usuario) | Informe 8-dic: «sim sin contexto a 16 pts del mercado». Corrida 17:20: 2 alertas (15 y 16 pts), **ambas en «Más córners: SF / Medellín»**; ninguna en goles, resultado ni ambos marcan (p_sim a <= 3 pts de p_mercado). `historial_vs_mercado` vacío | Para goles/resultado el modelo coincide con el mercado **por construcción** (se calibra a él): no es una segunda opinión. No se usa como argumento a favor de ninguna línea; sirve solo para correlaciones entre patas y p conjunta |
| 5 | Ambos marcan (usuario / tipster) | Sí: SF 2 de 10, Med 5 de 10, directos 3 de 6. No: SF 8, Med 5, D 3 de 6. SF marcó en 6/10 (4 sin marcar); Med marcó 10/10; portería a cero: SF 4/10, Med 5/10 | **No cumple en ninguno de los dos lados** (el otro equipo da 5). Sí está en contra por SF 2/10; No está a favor por SF 8/10 pero Med 5/10 |
| 6 | Resultado y doble oportunidad: «ganó / no perdió / marcó» | SF ganó 4, no perdió 6, marcó 6 de 10. Med ganó 6, no perdió 6, marcó 10 de 10. Directos (n 6): SF 3, X 1, Med 2. 1: 4/4 (D 3/6); X: 2/0 (D 1/6); 2: 4/6 (D 2/6); 1X 6/4; X2 6/6 (D 3/6); **12: 8/10 cumple (@1,28, < 1,50)** | Sin selección de >= 1,50 que cumpla. Sede: SF en casa (n 4) 2G 1E 1P; Med de visita (n 6) 2G 0E 4P -> mira a favor de SF (pista, n pequeño) |
| 7 | Descanso/final y 1T/2T | Sin goles por tiempo. Solo modelo y mercado. Proxy informativo: xG 1T esperado ≈ 0,88 (SF 0,47 + Med 0,41; n 9–10) frente a línea 1,5; **en las sedes de hoy** (SF casa n 3, Med visita n 6) el xG 1T suma 0,83 y 1,33 | 1T Menos 1,5: a favor (xG), débil. xG no son goles. Sin regularidad |
| 8 | Hándicap Betano = europeo | El catálogo 17:20 trae «Hándicap resultado del partido h=-3» y «Hándicap 1T h=-2» **sin selecciones leídas**; las líneas de hándicap del informe del 8-dic no están confirmadas hoy | Sin dato; no se analiza |

### Directos (Sofascore, n 6, desde la óptica de SF)
2026-11-20 0-1 (en Medellín) · 2026-10-05 1-0 · 2026-03-23 2-1 · 2025-10-20 1-1 · 2025-10-01 Copa 0-3 · 2025-09-24 Copa 2-1. Goles 1,1,3,2,3,3: Más 1,5 4/6; Más 2,5 3/6; **Menos 3,5 6/6**; ambos marcan 3/6. Es lo único que apoya «Menos 3,5/4,5» de forma pareja; para 2,5 empata (3/3).

### Tensión central: «cualquier sede» contra «las sedes de hoy» (n pequeño)
- Últimos 10 de cada uno (criterio del repo): Menos 2,5 SF 8/10, Med 4/10; Más 2,5 SF 2/10, Med 6/10.
- Solo la sede de hoy: **SF en casa (n 4): 3,00 goles/partido, 2 de 4 con Menos 2,5; Medellín de visita (n 6): 3,00 goles/partido, 1 de 6 con Menos 2,5, BTTS 4 de 6**; SF de visita 1,50 y Med en casa 1,75 por partido (los números bajos de la ficha vienen de ahí).
- Mercado: Más 2,5 bajó a 1,70. Lectura honesta: los datos «cualquier sede» miran a Menos; las sedes y el mercado miran a Más. **Ninguna línea de goles total >= 1,50 cumple 7 de 10 en ambos.**
- Árbitro Ortega (ValueStats, últimos 20): 12 penales (0,60 por partido) y 0,55 rojas por partido (sin media de liga en el repo para compararlas): empuja la varianza hacia más goles/BTTS y expulsión (el modelo da 15,8 % de expulsión antes del 70').

## Tabla por línea (cuota 17:20; X de 10 de la ficha del 8-dic; p = modelo con cuotas 17:20 (p_ajust), mercado = sin margen)
EV = p·cuota − 1 (informativo). L = Santa Fe, V = Medellín (en líneas de equipo, V = lo que Medellín concede). «cumple» = >= 7 en ambos.

| Línea | Cuota | Esperado / colchón | L | V | Directos | Cumple | p modelo | p mercado | EV |
|---|---|---|---|---|---|---|---|---|---|
| Goles Más 0,5 | 1,05 | – | 10 | 10 | 6/6 | sí (< 1,50) | 0,925 | – | – |
| Más 1,5 | 1,23 | 2,3 / +0,8 | 7 | 7 | 4/6 | sí (< 1,50) | 0,77 | 0,76 | −0,05 |
| Menos 1,5 | 3,85 | −0,8 | 3 | 3 | 2/6 | no | 0,23 | 0,24 | −0,11 |
| **Más 2,5** | **1,70** | −0,2 | 2 | 6 | 3/6 | no | 0,540 | 0,549 | −0,08 |
| **Menos 2,5** | **2,07** | +0,2 | 8 | 4 | 3/6 | no | 0,460 | 0,451 | −0,05 |
| Más 3,5 | 2,67 | −1,2 | 1 | 2 | 0/6 | no | 0,318 | 0,35 | −0,15 |
| Menos 3,5 | 1,44 | +1,2 | 9 | 8 | 6/6 | sí (< 1,50) | 0,686 | 0,67 | −0,01 |
| Más 4,5 / Menos 4,5 | 4,60 / 1,17 | −2,2 / +2,2 | 1/9 | 0/10 | 0/6 · 6/6 | Menos sí (< 1,50) | 0,13 / 0,87 | – | – |
| SF Más 0,5 / Menos 0,5 | 1,18 / 4,50 | – | 6 | 5 | 4/6 | no | – | – | – |
| **SF Más 1,5** | **1,83** | −0,3 | 3 | 4 | 2/6 | no | 0,506 | 0,51 | −0,07 |
| **SF Menos 1,5** | **1,91** | +0,3 | 7 | 6 | 4/6 | no (V 6) | 0,494 | 0,49 | −0,06 |
| SF Menos 2,5 | 1,28 | +1,3 | 8 | 8 | 6/6 | sí (< 1,50) | 0,80 | – | – |
| Med Más 0,5 | 1,37 | +0,6 | 6 | 10 | 5/6 | no | 0,67 | – | – |
| Med Más 1,5 / Menos 1,5 | 2,65 / 1,44 | −0,4 / +0,4 | 2/8 | 3/7 | 1/6 · 5/6 | Menos sí (< 1,50) | 0,32 / 0,68 | – | – |
| **Ambos marcan Sí** | **1,60** | – | 2 | 5 | 3/6 | no | 0,578 | 0,577 | −0,07 |
| **Ambos marcan No** | **2,18** | – | 8 | 5 | 3/6 | no | 0,422 | 0,423 | −0,08 |
| **1 (SF gana)** | **1,98** | – | 4 | 4 | 3/6 | no | 0,494 | 0,483 | −0,02 |
| X | 3,70 | – | 2 | 0 | 1/6 | no | 0,261 | 0,259 | −0,03 |
| 2 (Medellín gana) | 3,70 | – | 4 | 6 | 2/6 | no | 0,243 | 0,259 | −0,10 |
| 1X | 1,31 | – | 6 | 4 | 4/6 | no | 0,75 | – | – |
| **X2** | **1,88** | – | 6 | 6 | 3/6 | no | 0,506 | 0,518 | −0,05 |
| 12 | 1,28 | – | 8 | 10 | 5/6 | sí (< 1,50) | 0,73 | – | – |
| **1T Menos 1,5** | **1,53** | solo modelo/mercado | – | – | – | sin dato | 0,638 | 0,610 | −0,02 |
| 1T Más 1,5 | 2,40 | idem | – | – | – | sin dato | 0,362 | 0,39 | −0,13 |
| 1T Más 0,5 / Menos 0,5 | 1,33 / 3,10 | idem | – | – | – | sin dato | 0,69 / 0,29 | – | – |
| **2T Menos 1,5** | **1,82** | idem | – | – | – | sin dato | 0,534 | 0,517 | −0,03 |
| **2T Más 1,5** | **1,95** | idem | – | – | – | sin dato | 0,467 | 0,483 | −0,09 |
| 1T SF Más 0,5 / Med Más 0,5 | 1,75 / 2,20 | idem | – | – | – | sin dato | 0,535 / – | – | −0,06 |
| 2T SF Más 0,5 / Med Más 0,5 | 1,55 / 1,91 | idem | – | – | – | sin dato | 0,609 / 0,476 | – | −0,06 / −0,09 |
| Resultado 1T: SF / Empate / Med | 2,45 / 2,25 / 3,90 | idem | – | – | – | sin dato | 0,356 / 0,433 / – | 0,37 / 0,40 | −0,13 / −0,03 / – |
| Descanso/final (p_sim) | SF/SF 3,00 · X/SF 5,10 · X/X 5,70 · Med/Med 6,00 · X/Med 8,25 | idem | – | – | – | sin dato | 0,291 · 0,173 · 0,151 · 0,126 · 0,099 | 0,33 · 0,20 · 0,18 · 0,17 · 0,12 | −0,13 · −0,12 · −0,14 · −0,25 · −0,19 |
| SF y Menos 3,5 | 2,87 | idem | – | – | – | sin dato | 0,330 | 0,348 | −0,05 |
| SF y Más 1,5 | 2,30 | idem | – | – | – | sin dato | 0,393 | 0,435 | −0,10 |
| SF y Más 2,5 / y Menos 2,5 | 2,80 / 4,90 | idem | – | – | – | sin dato | 0,312 / 0,184 | 0,357 / 0,204 | −0,13 / −0,10 |
| Empate y Menos 2,5 / y Más 1,5 | 4,80 / 4,30 | idem | – | – | – | sin dato | 0,180 / 0,200 | 0,208 / 0,233 | −0,14 |
| Med y Menos 3,5 | 4,75 | idem | – | – | – | sin dato | 0,176 | 0,211 | −0,16 |

Notas de la tabla: las p de filas sin negrita y sin cuota nueva (1X, 12, SF Menos 2,5, Med Más 0,5, Menos 4,5) vienen del informe del 8-dic (cuotas de ese día); p_sim de resultado+goles y descanso/final salen de la simulación cruda (el traductor del repo no los trae como patas; sin ajuste de margen). «Más/Menos 1,5 de Medellín» y demás líneas < 1,50 se muestran pero no sirven al BB. No hay Hándicap legible.

## Las 6 mejores patas >= 1,50 para el BB (goles/resultado)
Orden por respaldo disponible (ninguna cumple 7 de 10 en ambos equipos; las que sí cumplen están todas bajo 1,50).

| # | Pata | Cuota | X de 10 SF · Med · directos | p modelo (p mercado) | EV | A favor | En contra | Efecto del once |
|---|---|---|---|---|---|---|---|---|
| 1 | **1T Menos 1,5** | 1,53 | sin dato (solo modelo/mercado) | 0,638 (0,610) | −0,02 | La de mayor p del paquete; xG 1T esperado ≈ 0,88; dos 4-4-2 espejo (duelos, balón dividido) | Sin regularidad; en las sedes de hoy el xG 1T es 0,83 (SF casa, n 3) y 1,33 (Med visita, n 6); el modelo está +2,8 pts sobre el mercado | Medellín sin Fabra/Escorcia/H. Palacios: sin efecto claro en 1T |
| 2 | **SF Menos 1,5 goles** | 1,91 | 7 · 6 · 4/6 (casi cumple) | 0,494 (0,49) | −0,06 | Única de >= 1,50 con 7/10 en un equipo y directos 4/6; SF marcó 0 o 1 gol en 7 de sus últimos 10 (de visita solo marca 0,67 por partido) | SF en casa promedia 2,25 goles (n 4) y Medellín pierde un lateral: **la pata choca con «SF gana»** (juntas solo 1-0, p 0,104) | Sin Fabra, SF puede atacar por esa banda: en contra de esta pata, a favor de SF Más 1,5 |
| 3 | **SF gana (1)** | 1,98 | 4 · 4 · 3/6 | 0,494 (0,483) | −0,02 | Local; Med de visita 2G 4P (n 6); Medellín con 3 bajas; EV de lo menos malo | No cumple; SF ganó 4 de 10; en casa 2G 1E 1P (n 4) | Bajas de Medellín a favor |
| 4 | **2T Menos 1,5** | 1,82 | sin dato | 0,534 (0,517) | −0,03 | Segunda en p de las pata de goles; compatible con casi todo salvo 2T Más | Sin regularidad; los dos equipos marcan más en el 2T (xG 2T SF 1,19 / Med 1,54 por partido, n 9–10) | Sin efecto |
| 5 | **Menos 2,5** | 2,07 | 8 · 4 · 3/6 | 0,460 (0,451) | −0,05 | Datos (esperado 2,3, colchón +0,2), tendencia bajista de ambos, 8/10 de SF | Med 4/10; sedes de hoy 3,00 goles (n 4 y n 6); el mercado la paga más cara cada hora (Más 2,5 1,83->1,70) | Sin efecto en total |
| 6 | **SF y Menos 3,5** (resultado + goles, un solo mercado) | 2,87 | sin dato (SF 3/10, Med 2/10 si se arma con la serie) | 0,330 (0,348) | −0,05 | Mete «SF gana» y el techo de goles en una sola pata de 2,87 (cubre 1-0, 2-0, 2-1, 3-0); sube mucho el precio del combo | Baja p; el 1-0 y el 2-1 son lo más típico, pero el 0 de SF en 4 de 10 | Bajas de Medellín a favor |

Fuera de las 6 (con motivo): **Más 2,5 (1,70, p 0,540) y Ambos marcan Sí (1,60, p 0,578)** son el lado «abierto» que respaldan las sedes de hoy, el mercado y el árbitro (penales), pero no cumplen (SF 2/10 en ambas); **BTTS No (2,18, SF 8, Med 5)** queda 7.º. **X2 / Medellín gana / Medellín Más 1,5 / empate y Menos 2,5**: fuera por la regla del equipo débil (Medellín o empate / Westerlo o empate / Cali o empate = 0 de 5 en BB) y porque Medellín de visita viene 2G 4P. Descanso/final: la única >= 5,00 por sí sola sin tocar a Medellín es X/SF (5,10, p 0,173); EV −0,12.

## Compatibilidad entre patas (simulación 20.000, p conjunta / producto de p; 1,00 = independientes)
- **Correlación alta (precio real de Betano bajará mucho frente al producto):** Menos 2,5 + BTTS No 1,77 · SF Menos 1,5 + Menos 2,5 1,68 · Menos 2,5 + 2T Menos 1,5 1,56 · 1T Menos 1,5 + Menos 2,5 1,40. Ejemplo: 1T Menos 1,5 + 2T Menos 1,5 + SF Menos 1,5 = producto 5,32 pero p conjunta 0,304 (justa 3,3): **casi seguro no llega a 5,00 en el cupón**.
- **Correlación baja o negativa (conservan precio):** 1T Menos 1,5 + SF gana 0,94 · SF gana + Menos 2,5 0,80 · 1T Menos 1,5 + 2T Menos 1,5 0,99 · SF gana + 2T Menos 1,5 0,93.
- **Excluyentes o casi:** SF gana + X2 (imposible); Menos 2,5 + Más 2,5; SF gana + SF Menos 1,5 (solo 1-0, p 0,104); Menos 2,5 + BTTS Sí (p 0,119).
- No se puede combinar (Betano, a confirmar con el catálogo): 1X2 con doble oportunidad ni con «resultado + Más/Menos» ni con descanso/final (mismo evento de resultado).
- Combos de solo goles/resultado (p conjunta p_sim; **precio real sin leer**): 
  - A) SF gana + Menos 2,5 + 1T Menos 1,5: producto 6,27; p 0,167 (justa 6,0); conjunto con series completas solo SF gana+Menos 2,5 = SF 2 de 10, Med 0 de 10; es el que más probablemente llegue a 5,00 real.
  - B) SF y Menos 3,5 + 1T Menos 1,5: producto 4,39, p 0,251 (justa 3,98); necesita una tercera pata >= 1,50 de otra familia (tarjetas/córners) para sumar el 3.er mercado y superar 5,00.
  - C) SF y Menos 3,5 + 1T Menos 1,5 + 2T Menos 1,5: producto 7,99; p 0,142 (justa 7,0); 3 patas de un mismo guion (cerrado + SF gana).
  - D) Lado abierto: Más 2,5 + SF Más 1,5 + 2T Más 1,5: producto 6,07; p 0,318 (justa 3,1): correlación alta, el precio real bajará; X de 10 conjunto Más 2,5 + SF Más 1,5 = SF 2, Med 4.
  - EV al producto no vale: con p_sim conjunta el EV de A es +0,05 y los demás dependen del precio real.
- X de 10 conjunto (solo patas de goles completos; 1T/2T no se pueden calcular): SF gana + Menos 2,5 = SF 2 · Med 0; SF gana y Menos 3,5 = 3 · 2; Menos 2,5 + SF Menos 1,5 = 7 · 4; Menos 2,5 + BTTS No = 6 · 4; Más 2,5 + SF Más 1,5 = 2 · 4.

## Lectura (3 líneas)
1. Los últimos 10 miran a **Menos** (Menos 3,5 9/10 y 8/10, directos 6/6), pero toda línea que cumple cuesta < 1,50; entre las >= 1,50 ninguna cumple, y las sedes de hoy (SF en casa, Medellín de visita, 3,0 goles cada uno) y el movimiento del mercado miran a Más. El modelo repite el mercado, no lo contradice.
2. Para el BB lo más sólido de esta ficha es una pata de 1T Menos 1,5 (p 0,64) más «SF gana» en una forma de baja correlación (A o B), y recibir el resto del precio de córners/tarjetas; evitar tres patas de «Menos» juntas (el precio real caerá bajo 5,00).
3. Contexto leído: solo importancia alta, ausentes y árbitro (penales); necesidad de ganar y ritmo no se leyeron de prensa; no hay previa. Con el once oficial se reevalúa SF gana y SF Menos/Más 1,5.

## Predicción comprobable para el `guion` (cuota >= 1,35)
- **Principal:** «Menos de 3,5 goles» (<= 3) @1,44 (cumple 9/10 y 8/10, directos 6/6, p modelo 0,686; banda «vale revisar»). Falla si hay 4 o más goles.
- **Secundaria (sin regularidad, solo modelo/mercado):** «Primer tiempo con 0 o 1 gol» @1,53 (p 0,64). Falla si hay 2+ goles antes del descanso.
- Registrar en `notas/independiente-santa-fe-independiente-medellin.json` -> `guion.predicciones`; la existente ya trae `goles_menos 3,5` (cuota 1,36 de la lectura del 8-dic; hoy 1,44).
