# Córners para BB Boost · Millonarios FC – Deportivo Cali (8-dic, 20:15 Bogotá)

Fuentes: catálogo Bet Builder `bb/catalogo_1924.json` (Betano, leído 19:24 Bogotá), ficha `fichas/ficha_millonarios-fc-deportivo-cali.md` (Sofascore, últimos 10 de cada equipo + 6 directos), `sofascore/<clave>.json` (crudo), `onces_oficiales_1935.md` (once OFICIAL, 19:30), `contexto/`, `notas/`, `arbitros/`, `estrategias/corners.md`. Lectura de datos hecha ≈ 19:40.

## Límites declarados (leer primero)
- **La ficha NO trae córners por tiempo** («sin estadística por tiempo no hay ficha de 1T/2T»). El crudo de Sofascore sí trae `stats_1t` por partido; con eso calculé a mano las filas de 1T y 2T (2T = total − 1T, incluye descuento). Es **lectura informativa fuera del pipeline de la ficha**, n = 10 + 10 + 6 directos, mismas reglas (cumple = 7 de 10 en ambos).
- «Hándicap de córners» y «equipo con más córners» tampoco están en la ficha; también calculados a mano del crudo (diferencia de córners por partido).
- Muestras solapadas: los últimos 10 de Millonarios y de Cali son casi todos del cuadrangular y de los mismos 4 equipos (Cali aparece en la serie de Millonarios y viceversa). Datos no independientes; 10 partidos es poco.
- La ficha es del 7-dic noche; el catálogo es de hoy 19:24. En este partido las cuotas de córners no se movieron (total Más 8.5 @1.75, Menos 10.5 @1.35 iguales).
- p·cuota−1 abajo usa «p-frecuencia» = promedio simple de L y V (X/10). No es el modelo; EV solo informativo; no decide.
- Centros, posesión y toques en el área: sin dato (ficha anterior al 25-nov). Árbitro Ortiz Novoa: 5,74 amarillas/partido; no hay córners por árbitro.

## Lectura de corners
| # | Punto de la ficha | Dato leído | Signo |
|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo: Millonarios 66 % · X 22 % · Cali 12 %; 1X2 Betano 1,62 / 3,70 / 6,20. Remates esperados 13,15 vs 11,95; tiros al arco 4,2 vs 3,6. Posesión: sin dato. | + córners del local; (−) total |
| 2 | Estilo / centros | Sin dato de centros. Once oficial Millonarios 4-4-2 con Cuadrado y Estupiñán por banda y dos delanteros (Castro, Contreras); Cali 4-2-3-1 con Dinenno solo, bloque medio y contra. | + leve Millonarios (lectura de once, sin verificar) |
| 3 | Rival concede | Cali concede 4,2 por partido; Millonarios concede solo 3,1 (mejor defensa del grupo). Cali hace 4,9 pero contra un rival que concede 3,1. | = / − para córners de Cali |
| 4 | Marcador esperado | Guion base «cerrado»; ya hay 4 empates en 6 directos. Gol temprano de Millonarios baja el ritmo; si Cali se adelanta, Millonarios empuja. | − total / = |
| 5 | Partido desigual | Esperado local 4,35 vs visitante 4,00: en córners NO hay dominador claro (Millonarios tuvo más córners que su rival en 6 de 10; Cali tuvo menos en 3 de 10). Total esperado 8,35. | − para Más total; − para hándicap amplio |
| 6 | Alineación | Once OFICIAL: Millonarios sale con Cuadrado, Ureña, Estupiñán y Contreras (estaban baja/duda en el probable; 5 de 11 cambios). Cali: 3 cambios, sin ausentes. | + leve Millonarios (más ataque que el probable); no cambia el total |
| 7 | Qué se juegan | Última fecha: Millonarios necesita ganar (1.º con 8 pts); Cali 4.º, sin opción, 3 empates en el cuadrangular. | + córners de Millonarios; − Cali (sin presión) |
| 8 | Clima/cancha | No se recolecta (decisión del usuario). | sin dato |
| 9 | Liga/nivel | Primera A Colombia, cuadrangular; series de los mismos 4 equipos. | sin efecto, pero muestra repetida |
| 10 | Regularidad y directos | Ver tabla. Totales: ninguna línea ≥ 1,50 cumple 7 de 10 en ambos; la única que cumple es Menos 10,5 @1,35. Directos: promedio 9,0 córners (4, 10, 12, 11, 7, 10); 4 de 6 sobre 8,5. | mixto |
| 11 | Línea y cuota | Ver tabla; EV de frecuencia ≈ −0,04 a +0,04 en los totales. | informativo |

## Líneas de córners del catálogo (todas; «sirve BB» = cuota ≥ 1,50)
Esperado: local 4,35, visitante 4,00, **total 8,35** (ficha). 1T esperado total 3,70; 2T 4,65 (calculado del crudo). X de n: L = partidos del local, V = del visitante, D = directos (6).

### Total del partido
| Línea | Cuota | Esperado / colchón | L | V | D | Cumple | p-frec · EV | Sirve BB |
|---|---|---|---|---|---|---|---|---|
| Más 6.5 | 1,22 | 8,35 / +1,9 | 6 de 10 | 9 de 10 | 5 de 6 | no | .75 · −0,08 | no (<1,50) |
| Más 7.5 | 1,42 | +0,9 | 5 de 10 | 8 de 10 | 4 de 6 | no | .65 · −0,08 | no |
| **Más 8.5** | 1,75 | −0,1 | 4 de 10 | 7 de 10 | 4 de 6 | no | .55 · −0,04 | sí |
| Más 9.5 | 2,25 | −1,1 | 4 de 10 | 3 de 10 | 4 de 6 | no | .35 · −0,21 | sí |
| Más 10.5 | 3,05 | −2,1 | 3 de 10 | 3 de 10 | 2 de 6 | no | .30 · −0,09 | sí |
| Menos 6.5 / 7.5 | 4,00 / 2,75 | −1,9 / −0,9 | 4·5 de 10 | 1·2 de 10 | 1·2 de 6 | no | .25 / .35 | sí |
| **Menos 8.5** | 2,02 | +0,1 | 6 de 10 | 3 de 10 | 2 de 6 | no | .45 · −0,09 | sí |
| **Menos 9.5** | 1,60 | +1,1 | 6 de 10 | 7 de 10 | 2 de 6 | no (local 6) | .65 · +0,04 | sí |
| Menos 10.5 | 1,35 | +2,1 | 7 de 10 | 7 de 10 | 4 de 6 | **sí** | .70 · −0,06 | no (<1,50) |

### Por equipo (sin Menos en el catálogo)
| Línea | Cuota | Esperado / colchón | Propios | Concedidos rival | D | Cumple |
|---|---|---|---|---|---|---|
| Millonarios Más 5.5 | 2,05 | 4,35 / −1,1 | 4 de 10 | 5 de 10 (Cali) | 2 de 6 | no |
| Cali Más 3.5 | 1,98 | 4,00 / +0,5 | 6 de 10 | 3 de 10 (Millonarios) | 3 de 6 | no |

### Primer tiempo (cálculo del crudo; sin ficha)
| Línea | Cuota | Esperado / colchón | L | V | D | Cumple |
|---|---|---|---|---|---|---|
| Más 3.5 | 1,50 | 3,70 / +0,2 | 5 de 10 | 5 de 10 | 4 de 6 | no |
| Menos 3.5 | 2,47 | −0,2 | 5 de 10 | 5 de 10 | 2 de 6 | no |
| Más 4.5 | 2,10 | −0,8 | 3 de 10 | 2 de 10 | 4 de 6 | no |
| **Menos 4.5** | 1,67 | +0,8 | 7 de 10 | 8 de 10 | **2 de 6** | sí (directos en contra) |
| Más 5.5 / Menos 5.5 | 3,20 / 1,32 | | 1·9 de 10 | 1·9 de 10 | 2·4 de 6 | Menos sí, pero <1,50 |
| Millonarios 1T Más 2.5 / Menos 2.5 | 1,87 / 1,87 | 2,15 | Más 5 de 10 | concedidos por Cali: Más 3 de 10 | 2 de 6 | no |
| Cali 1T Más 1.5 / Menos 1.5 | 1,90 / 1,85 | 1,55 | Más 6 de 10 | concedidos por Millonarios: Más 3 de 10 | 4 de 6 | no |

### Segundo tiempo (cálculo del crudo; sin ficha)
| Línea | Cuota | Esperado / colchón | L | V | D | Cumple |
|---|---|---|---|---|---|---|
| Más 3.5 | 1,39 | 4,65 / +1,2 | 4 de 10 | 7 de 10 | 3 de 6 | no (<1,50) |
| Más 4.5 | 1,88 | +0,2 | 3 de 10 | 7 de 10 | 3 de 6 | no |
| Menos 4.5 | 1,85 | −0,2 | 7 de 10 | 3 de 10 | 3 de 6 | no |
| Más 5.5 | 2,77 | −0,9 | 3 de 10 | 5 de 10 | 2 de 6 | no |
| Menos 5.5 | 1,42 | | 7 de 10 | 5 de 10 | 4 de 6 | no (<1,50) |
Nota: Cali tiene ritmo de 2T (sus 2T: 3,2 propios); Millonarios es más de 1T (2,2 propios en 1T, 2,3 en 2T).

### Equipo con más córners y hándicap (cálculo del crudo)
| Mercado | Cuota | L | V | D | Cumple |
|---|---|---|---|---|---|
| Más córners: Millonarios | 1,40 | 6 de 10 (tuvo más que su rival) | 3 de 10 (Cali tuvo menos que su rival) | 3 de 6 | no (y <1,50) |
| Más córners: Cali | 3,60 | Millonarios tuvo menos que su rival: 2 de 10 | Cali tuvo más: 6 de 10 | 3 de 6 | no |
| Empate en córners | 6,40 | 2 de 10 | 1 de 10 | 0 de 6 | no |
| Hándicap Millonarios −1.5 (gana por ≥2) | 1,65 | 6 de 10 | Cali pierde por ≥2: 3 de 10 | 2 de 6 | no |
| Hándicap Cali +1.5 (no pierde por ≥2) | 1,93 | Millonarios no gana por ≥2: 4 de 10 | Cali: 7 de 10 | 4 de 6 | no (local 4) |
| 1T equipo con más: Millonarios / Cali | 1,53 / 3,35 | 5 de 10 · 4 de 10 | 5 de 10 · 3 de 10 | 3 de 6 · 3 de 6 | no |
| Triple (tiros de esquina) | — | catálogo sin selecciones | | | |

## Efecto del once oficial (regla 8-dic)
- **Millonarios oficial = a favor de córners propios (leve):** vuelven Cuadrado, Ureña, Estupiñán y Contreras; no rota. La serie de 10 pudo incluir partidos sin esos jugadores, así que su promedio (4,5 propios) puede subestimar. Sin dato por jugador para cuantificarlo.
- **Cali oficial = sin efecto en el total / a favor de pocos córners suyos:** 4-2-3-1 con Dinenno solo, bloque medio y contra (lectura del once, sin verificar con datos).
- Para Menos 9,5/10,5: en contra leve (más ataque local); para Millonarios −1,5: a favor leve.

## Contexto a favor y en contra
- **Más (total o de Millonarios):** Millonarios necesita ganar, once completo, favorito 66 %; Cali concede 4,2; directos con 9,0 de promedio y 4 de 6 sobre 8,5.
- **Menos:** guion «cerrado»; 4 de 6 directos empatados; Millonarios concede solo 3,1; el último directo (20-nov) tuvo 4 córners; gol temprano local baja ritmo.
- Árbitro Ortiz Novoa: sin relación probada con córners (sin dato).

## Veredicto (patas fuertes vs débiles, córners sin sesgo)
- **Más usable con datos:** Menos 9.5 total @1,60 (colchón +1,1, local 6 de 10 y visitante 7 de 10: no cumple por 1 partido; directos 2 de 6 en contra; p-frec .65). Es la pata de córners más razonable ≥ 1,50, pero **no cumple 7 de 10**.
- **1T Menos 4.5 @1,67:** cumple 7 y 8 de 10 y colchón +0,8, pero en directos solo 2 de 6 (promedio 1T de los directos 5,0) y es cálculo fuera de ficha. Pata de respaldo mediano.
- **Débiles:** Más 8.5 @1,75 (colchón −0,1, local 4 de 10), hándicap Millonarios −1.5, equipo con más (Millonarios 1,40 < 1,50), córners por equipo (ninguno cumple).
- **Lectura honesta:** los datos empujan a total bajo (8,35 esperado) y el contexto (Millonarios va por todo, once completo) empuja a córners de Millonarios; ninguna pata ≥ 1,50 de córners llega al 7 de 10 en ambos equipos. Si se arma el BB con córners, usar **como máximo una** pata de córners (total Menos 9.5 o 1T Menos 4.5; las dos juntas en este partido: 5 de 10 y 6 de 10, directos 1 de 6, y Betano bajaría el precio por parecerse). La Menos 10.5 (@1,35, la única que cumple) no sirve como pata BB por cuota.

## Predicción comprobable para el `guion`
- `{"tipo":"corners_menos","linea":10.5,"cuota":1.35}` (la de la nota decía 11.0; en catálogo la línea existente es 10.5). p-frecuencia 0,70 (L 7, V 7, D 4/6).
- Secundaria (sin cuota directa ≥ 1,50): `{"tipo":"mas_corners","equipo":"local"}`: Millonarios con más córners que Cali (p ≈ 0,55; datos 6 de 10 y 7 de 10 a favor, directos 3 de 6; un empate cuenta como falla). Marco: guion «cerrado», total ≤ 9 córners.
