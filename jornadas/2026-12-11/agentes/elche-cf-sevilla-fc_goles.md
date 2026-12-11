# Elche CF – Sevilla FC · Goles y resultado (LaLiga, 11-dic-2026 15:00 Bogotá)

Lectura hecha con lo ya guardado en el repo (sin navegador ni red). Cuotas de Betano leídas 11-dic 11:39 Bogotá (16:39Z); catálogo BB `bb/catalogo_1145.json` 11:45. Once: **probable** de Sofascore 11:42 (oficial ≈ 14:00, sin leer). Muestra de la ficha: últimos 10 de cada equipo (cualquier sede) + 5 directos (Sofascore). El «precio real» de un Bet Builder (`mc-leg`) NO se leyó aquí: todo lo de BB son cuotas del catálogo y probabilidades conjuntas que calculé yo.

## Enfoque de mercados
Pesan: Sevilla marca primero (la previa de Flashscore), Más/Menos 2,5 (línea partida casi por la mitad: 1,93 / 1,87), Sevilla gana/no pierde y ambos marcan. El `enfoque` del modelo dice «ningún mercado destaca por contexto». Hándicap (Betano lo ofrece como sencilla) y «Descanso o final» NO están en el catálogo BB (hándicap con 0 selecciones): no sirven para el Bet Builder.

## Dos avisos antes de leer números
1. **La ficha de goles está inflada por partidos de copa contra equipos menores.** La fuente no marca la competición; lo inferí por el rival: Elche (FC Cartagena 3-3, UD Pinatar 3-1) y Sevilla (Málaga 6-1, CD Atlético Paso 8-1, Sporting Hortaleza 3-0). Sevilla «promedia 2,9 goles a favor» en la ficha; en sus 7 partidos que parecen de liga son 1,7 a favor y 1,9 en contra. Esperado total: ficha 3,45 · Betano/modelo 2,64 · solo liga (mi cálculo, 8 y 7 partidos) 2,72. El colchón de «Más 2,5» pasa de +0,95 (ficha) a +0,14 (mercado) o +0,22 (solo liga). El X de 10 sigue siendo el de la regla (10 oficiales); lo de «solo liga» es solo para juzgar.
2. **Modelo = mercado.** `alertas` vacío, `historial_vs_mercado` vacío; el modelo parte de las λ de Betano (medias: 2,64 modelo contra 2,64 Betano), la diferencia media p − p_mercado en las 107 líneas de goles/ambos/resultado es 0,4 puntos y la máxima 1,7. No es segunda opinión: confirma el precio, no lo discute. No lo uso como argumento a favor de ninguna línea.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Esperado por equipo | Ficha: Elche 1,35 (1,2 a favor / Sevilla concede 1,5) · Sevilla 2,10 (2,9 / Elche concede 1,3) · total 3,45. Betano: 1,03 · 1,62 · 2,64. Solo liga: 1,30 · 1,42 · 2,72 | **Sin respaldo claro para Más 2,5** (colchón real +0,1/+0,2). A favor de Más 1,5 (colchón +1,1 a +1,9). |
| 2 | Qué se juega y ritmo | LaLiga J16: Elche 19º (11 pts, 17-26), técnico interino tras destituir a Anselmi, 6 derrotas en 7 en casa; Sevilla 5º (25 pts, 28-23). No decisivo ni derbi; `necesita_ganar` de Elche es lectura mía de la tabla (la fuente no lo trae). | **A favor** de segundo tiempo abierto si Elche no va ganando (más goles tardíos, 2T Más 1,5 @2,12, p 0,436); **a favor de Sevilla** en 1X2. «Decisivo → 1T cerrado» no aplica. |
| 3 | Bajas y once (probable) | Elche 4-3-3: Dituro; Sangaré, Chust, Bigas, Revivo; Villar, Lemar, Morcillo; Diangana, Niño, Valera. Ausentes Buonanotte (suspendido), R. Sánchez; duda Boayar; Dituro duda (la ficha lo ve a la vez en el once y como baja). Sevilla 4-2-3-1 con Stassin, Vargas, Fofana, Correia; ausentes A. González y Carmona. | Sevilla con ataque completo y Elche sin dos ausentes: **a favor de Sevilla marca / en contra de Elche marca**. Peso de cada ausente: sin dato en el repo. Si el oficial (≈14:00) cambia, se reevalúa. |
| 4 | Alertas del modelo | `alertas` = [] ; p ≈ p_mercado (ver aviso 2) | **Sin alerta, sin información nueva.** |
| 5 | Ambos marcan | Sí: Elche 4 de 10 (liga 2 de 8) · Sevilla 7 de 10 (liga 5 de 7) · directos 3 de 5. No: 6 de 10 · 3 de 10 · 2 de 5. Cuota Sí 1,78 / No 1,98. Previa: en 11 de 15 de Sevilla marcaron los dos. | **No cumple** ninguno. Sí exige que marque Elche (marcó en 5 de 10, 3 de 8 en liga): ver regla del equipo débil. |
| 6 | Resultado / doble oportunidad | 1: 2 de 10 y 2 de 10 · X: 4 y 3 (D 3 de 5) · 2: 4 y 5 (D 2 de 5) · 1X: 6 y 5 · **X2: 8 y 8 (D 5 de 5) cumple @1,26** · 12: 6 y 7. Elche solo ganó 1 de sus 8 de liga; Sevilla ganó 2 de 7 de liga (3 de sus 5 victorias de las 10 son de copa) | **X2 respaldado** (pero 1,26 < 1,50). «Sevilla gana» sin respaldo (4/5) y con liga a la contra. |
| 7 | Descanso/final y 1T/2T | Betano ofrece 1T, 2T, descanso/final (9) y descanso/final con doble oportunidad (9). Sin goles por tiempo en la ficha. | **Sin dato de regularidad: solo modelo y mercado** (tablas abajo). |
| 8 | Hándicap y asiáticas | Hándicap europeo existe como sencilla; no en el BB. Cuartos (x,25/x,75) no se muestran (regla del 8-dic). | Sin dato para BB. |

## Verificación de la previa de Flashscore («Sevilla marca primero», Aaron Murphy)
- Redacción: apuesta **a favor** de que Sevilla marque el primer gol (no es «ambos»). Cuota en la previa: ninguna. Betano **sí** la ofrece: «Próximo gol (Gol 1)» Sevilla @1,65 (Elche @2,60 · sin goles @8,75), y está en el catálogo BB.
- Argumento de la previa: Sevilla abrió el marcador en 10 de 15 (67 %), Elche marcó primero en 4 de 15 (27 %). **No lo puedo contrastar con la ficha** (no trae «quién marca primero»). Indirecto en la ficha: Sevilla marcó en 9 de 10 (liga 6 de 7) y Elche concedió en 7 de 10 (liga 5 de 8). Elche marcó en 5 de 10 (liga 3 de 8).
- Probabilidad: modelo 0,587; mi cálculo con Poisson y las λ de Betano 0,570; Betano sin margen 0,55–0,57. Cuota 1,65 exige 0,606. p·cuota−1 = −0,03 con el modelo (−0,06 con Poisson). Veredicto: **plausible y respaldada por datos indirectos, pero el precio ya la recoge** (no hay ventaja medible). Riesgo propio: Elche «necesita ganar» y puede salir fuerte; su gol temprano rompería la pata.

## Líneas de goles (todas las de Betano con mi lectura; sin cuartos)
| Línea | Cuota | Esperado | Colchón | L (local) | V (visit.) | D (directos) | Cumple | p modelo | p mercado s/margen | p·cuota−1 | ¿BB ≥1,50? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T total Más 0.5 | 1.42 | - | - | sin estadística por tiempo | | | n/a | 0.682 | 0.679 | -0.031 | no |
| 1T total Menos 0.5 | 2.8 | - | - | sin estadística por tiempo | | | n/a | 0.318 | 0.321 | -0.111 | sí |
| 1T total Más 1.5 | 2.8 | - | - | sin estadística por tiempo | | | n/a | 0.329 | 0.321 | -0.079 | sí |
| 1T total Menos 1.5 | 1.42 | - | - | sin estadística por tiempo | | | n/a | 0.671 | 0.679 | -0.047 | no |
| 1T total Más 2.5 | 6.4 | - | - | sin estadística por tiempo | | | n/a | 0.118 | 0.115 | -0.246 | sí |
| 1T total Menos 2.5 | 1.11 | - | - | sin estadística por tiempo | | | n/a | 0.882 | 0.885 | -0.021 | no |
| 2T total Más 0.5 | 1.26 | - | - | sin estadística por tiempo | | | n/a | 0.774 | 0.773 | -0.025 | no |
| 2T total Menos 0.5 | 3.8 | - | - | sin estadística por tiempo | | | n/a | 0.226 | 0.227 | -0.142 | sí |
| 2T total Más 1.5 | 2.12 | - | - | sin estadística por tiempo | | | n/a | 0.436 | 0.440 | -0.075 | sí |
| 2T total Menos 1.5 | 1.7 | - | - | sin estadística por tiempo | | | n/a | 0.564 | 0.560 | -0.041 | sí |
| 2T total Más 2.5 | 4.35 | - | - | sin estadística por tiempo | | | n/a | 0.187 | 0.192 | -0.186 | sí |
| 2T total Menos 2.5 | 1.21 | - | - | sin estadística por tiempo | | | n/a | 0.813 | 0.808 | -0.017 | no |
| Elche CF Más 0.5 | 1.47 | 1.35 | +0.85 | 5 de 10 | 7 de 10 | 3 de 5 | no | 0.649 | 0.649 | -0.046 | no |
| Elche CF Menos 0.5 | 2.55 | 1.35 | -0.85 | 5 de 10 | 3 de 10 | 2 de 5 | no | 0.351 | 0.350 | -0.106 | sí |
| Elche CF Más 1.5 | 3.2 | 1.35 | -0.15 | 4 de 10 | 4 de 10 | 2 de 5 | no | 0.274 | 0.269 | -0.124 | sí |
| Elche CF Menos 1.5 | 1.32 | 1.35 | +0.15 | 6 de 10 | 6 de 10 | 3 de 5 | no | 0.726 | 0.731 | -0.041 | no |
| Elche CF Más 2.5 | 7.4 | 1.35 | -1.15 | 3 de 10 | 3 de 10 | 0 de 5 | no | 0.083 | 0.081 | -0.383 | sí |
| Elche CF Menos 2.5 | 1.07 | 1.35 | +1.15 | 7 de 10 | 7 de 10 | 5 de 5 | sí | 0.917 | 0.919 | -0.019 | no |
| Total Más 0.5 | 1.07 | 3.45 | +2.95 | 8 de 10 | 9 de 10 | 5 de 5 | sí | 0.929 | 0.923 | -0.006 | no |
| Total Menos 0.5 | 8.75 | 3.45 | -2.95 | 2 de 10 | 1 de 10 | 0 de 5 | no | 0.071 | 0.077 | -0.376 | sí |
| Total Más 1.5 | 1.32 | 3.45 | +1.95 | 7 de 10 | 9 de 10 | 5 de 5 | sí | 0.738 | 0.740 | -0.026 | no |
| Total Menos 1.5 | 3.45 | 3.45 | -1.95 | 3 de 10 | 1 de 10 | 0 de 5 | no | 0.262 | 0.260 | -0.096 | sí |
| Total Más 2.5 | 1.93 | 3.45 | +0.95 | 4 de 10 | 7 de 10 | 3 de 5 | no | 0.496 | 0.491 | -0.042 | sí |
| Total Menos 2.5 | 1.87 | 3.45 | -0.95 | 6 de 10 | 3 de 10 | 2 de 5 | no | 0.504 | 0.508 | -0.058 | sí |
| Total Más 3.5 | 3.25 | 3.45 | -0.05 | 3 de 10 | 6 de 10 | 2 de 5 | no | 0.275 | 0.275 | -0.105 | sí |
| Total Menos 3.5 | 1.34 | 3.45 | +0.05 | 7 de 10 | 4 de 10 | 3 de 5 | no | 0.725 | 0.725 | -0.029 | no |
| Total Más 4.5 | 6.1 | 3.45 | -1.05 | 2 de 10 | 5 de 10 | 0 de 5 | no | 0.131 | 0.129 | -0.203 | sí |
| Total Menos 4.5 | 1.13 | 3.45 | +1.05 | 8 de 10 | 5 de 10 | 5 de 5 | no | 0.869 | 0.871 | -0.018 | no |
| Total Más 5.5 | 10.75 | 3.45 | -2.05 | 1 de 10 | 4 de 10 | 0 de 5 | no | 0.055 | 0.057 | -0.411 | sí |
| Total Menos 5.5 | 1.05 | 3.45 | +2.05 | 9 de 10 | 6 de 10 | 5 de 5 | no | 0.945 | 0.943 | -0.008 | no |
| Sevilla FC Más 0.5 | 1.21 | 2.1 | +1.60 | 7 de 10 | 9 de 10 | 5 de 5 | sí | 0.806 | 0.803 | -0.024 | no |
| Sevilla FC Menos 0.5 | 4.1 | 2.1 | -1.60 | 3 de 10 | 1 de 10 | 0 de 5 | no | 0.194 | 0.197 | -0.206 | sí |
| Sevilla FC Más 1.5 | 1.93 | 2.1 | +0.60 | 4 de 10 | 6 de 10 | 4 de 5 | no | 0.493 | 0.481 | -0.048 | sí |
| Sevilla FC Menos 1.5 | 1.8 | 2.1 | -0.60 | 6 de 10 | 4 de 10 | 1 de 5 | no | 0.507 | 0.519 | -0.088 | sí |
| Sevilla FC Más 2.5 | 3.75 | 2.1 | -0.40 | 2 de 10 | 5 de 10 | 1 de 5 | no | 0.216 | 0.219 | -0.190 | sí |
| Sevilla FC Menos 2.5 | 1.24 | 2.1 | +0.40 | 8 de 10 | 5 de 10 | 4 de 5 | no | 0.784 | 0.781 | -0.028 | no |
| Sevilla FC Más 3.5 | 7.4 | 2.1 | -1.40 | 0 de 10 | 3 de 10 | 0 de 5 | no | 0.076 | 0.081 | -0.438 | sí |
| Sevilla FC Menos 3.5 | 1.07 | 2.1 | +1.40 | 10 de 10 | 7 de 10 | 5 de 5 | sí | 0.924 | 0.919 | -0.011 | no |

Notas: «L» = en cuántos de los últimos 10 del local (Elche) se dio la línea; «V» = ídem del visitante (Sevilla); D = directos (5). Esperado/colchón de la ficha (3,45 total); ver aviso 1. Líneas 1T/2T: sin estadística por tiempo. Líneas de gol de equipo por tiempo (p. ej. Sevilla 1T Más 0,5 @1,83) existen en Betano y no tienen modelo en este informe.

## Ambos marcan y resultado (ficha `resultados`)
| Selección | Cuota | L | V | D | Cumple | p modelo | p mercado s/margen | p·cuota−1 | ¿BB? |
|---|---|---|---|---|---|---|---|---|---|
| BTTS Sí | 1.78 | 4 de 10 | 7 de 10 | 3 de 5 | no | 0.527 | 0.529 | -0.062 | sí |
| BTTS No | 1.98 | 6 de 10 | 3 de 10 | 2 de 5 | no | 0.473 | 0.471 | -0.063 | sí |
| 1 (Elche CF gana) | 4.1 | 2 de 10 | 2 de 10 | 0 de 5 | no | 0.235 | 0.228 | -0.037 | sí |
| X (empate) | 3.55 | 4 de 10 | 3 de 10 | 3 de 5 | no | 0.251 | 0.265 | -0.110 | sí |
| 2 (Sevilla FC gana) | 1.91 | 4 de 10 | 5 de 10 | 2 de 5 | no | 0.514 | 0.507 | -0.017 | sí |
| 1X (Elche CF o empate) | 1.93 | 6 de 10 | 5 de 10 | 3 de 5 | no | 0.486 | 0.493 | -0.063 | sí |
| X2 (Sevilla FC o empate) | 1.26 | 8 de 10 | 8 de 10 | 5 de 5 | sí | 0.765 | 0.772 | -0.036 | no |
| 12 (no hay empate) | 1.29 | 6 de 10 | 7 de 10 | 2 de 5 | no | 0.749 | 0.735 | -0.033 | no |

## Resultado 1T, descanso/final y primer gol (solo modelo y mercado; sin regularidad)
| Mercado | Selección | Cuota | p (modelo si existe) | Nota |
|---|---|---|---|---|
| Resultado 1T | Elche CF | 4.45 | 0.193 (mercado 0.197) | solo modelo y mercado, sin serie por tiempo |
| Resultado 1T | Empate | 2.15 | 0.431 (mercado 0.434) | solo modelo y mercado, sin serie por tiempo |
| Resultado 1T | Sevilla FC | 2.5 | 0.376 (mercado 0.369) | solo modelo y mercado, sin serie por tiempo |
| Descanso/final | Elche CF / Elche CF | 6.8 | 0.118 (mercado 0.120) | p·cuota−1 -0.196; solo modelo y mercado |
| Descanso/final | Elche CF / Empate | 15.5 | 0.046 (mercado 0.048) | p·cuota−1 -0.290; solo modelo y mercado |
| Descanso/final | Elche CF / Sevilla FC | 27 | 0.027 (mercado 0.026) | p·cuota−1 -0.260; solo modelo y mercado |
| Descanso/final | Empate / Elche CF | 8.75 | 0.098 (mercado 0.091) | p·cuota−1 -0.147; solo modelo y mercado |
| Descanso/final | Empate / Empate | 5.1 | 0.157 (mercado 0.165) | p·cuota−1 -0.201; solo modelo y mercado |
| Descanso/final | Empate / Sevilla FC | 4.7 | 0.178 (mercado 0.180) | p·cuota−1 -0.164; solo modelo y mercado |
| Descanso/final | Sevilla FC / Elche CF | 45 | 0.018 (mercado 0.015) | p·cuota−1 -0.195; solo modelo y mercado |
| Descanso/final | Sevilla FC / Empate | 14 | 0.049 (mercado 0.054) | p·cuota−1 -0.313; solo modelo y mercado |
| Descanso/final | Sevilla FC / Sevilla FC | 2.95 | 0.310 (mercado 0.302) | p·cuota−1 -0.087; solo modelo y mercado |
| Primer gol | Elche CF | 2.6 | ver nota | sin serie en ficha (la previa trae 15 partidos) |
| Primer gol | Sin Goles | 8.75 | ver nota | sin serie en ficha (la previa trae 15 partidos) |
| Primer gol | Sevilla FC | 1.65 | ver nota | sin serie en ficha (la previa trae 15 partidos) |

Primer gol (Betano 11:39): Sevilla 1,65 · Elche 2,60 · sin goles 8,75. Modelo: Sevilla 0,587 · Elche 0,345 · nadie 0,069. «Descanso o final» (1 @2,77 · X @1,70 · 2 @1,60) existe como sencilla, no en el BB.

## Total de goles en rango (catálogo BB). p = Poisson independiente con las λ del modelo (cálculo mío, no es del modelo); L/V/D = series de la ficha
| Rango de goles | Cuota | p Poisson (λ del modelo) | p·cuota−1 | L (local en 10) | V (visit. en 10) | D | Cumple |
|---|---|---|---|---|---|---|---|
| 0-2 | 1.87 | 0.510 | -0.047 | 6 de 10 | 3 de 10 | 2 de 5 | no |
| 0-3 | 1.34 | 0.729 | -0.024 | 7 de 10 | 4 de 10 | 3 de 5 | no |
| 0-4 | 1.13 | 0.873 | -0.014 | 8 de 10 | 5 de 10 | 5 de 5 | no |
| 1-2 | 1.98 | 0.438 | -0.133 | 4 de 10 | 2 de 10 | 2 de 5 | no |
| 1-3 | 1.42 | 0.657 | -0.067 | 5 de 10 | 3 de 10 | 3 de 5 | no |
| 1-4 | 1.2 | 0.801 | -0.039 | 6 de 10 | 4 de 10 | 5 de 5 | no |
| 1-5 | 1.12 | 0.877 | -0.018 | 7 de 10 | 5 de 10 | 5 de 5 | no |
| 2-4 | 1.5 | 0.612 | -0.082 | 5 de 10 | 4 de 10 | 5 de 5 | no |
| 2-5 | 1.36 | 0.688 | -0.065 | 6 de 10 | 5 de 10 | 5 de 5 | no |
| 2-6 | 1.3 | 0.721 | -0.063 | 7 de 10 | 7 de 10 | 5 de 5 | sí |
| 3-4 | 2.27 | 0.363 | -0.177 | 2 de 10 | 2 de 10 | 3 de 5 | no |
| 3-5 | 1.95 | 0.439 | -0.145 | 3 de 10 | 3 de 10 | 3 de 5 | no |
| 3-6 | 1.83 | 0.472 | -0.137 | 4 de 10 | 5 de 10 | 3 de 5 | no |
| 5-6 | 6 | 0.109 | -0.345 | 2 de 10 | 3 de 10 | 0 de 5 | no |
| 0-1 | 3.45 | 0.261 | -0.100 | 3 de 10 | 1 de 10 | 0 de 5 | no |
| 2-3 | 1.98 | 0.468 | -0.074 | 4 de 10 | 3 de 10 | 3 de 5 | no |
| 4-6 | 3.35 | 0.253 | -0.152 | 3 de 10 | 4 de 10 | 2 de 5 | no |
| 7+ | 16 | 0.018 | -0.707 | 0 de 10 | 2 de 10 | 0 de 5 | no |

## Resultado + total y resultado + ambos marcan (catálogo BB; p Poisson mía)
| Resultado + total | Cuota | p Poisson | p·cuota−1 |
|---|---|---|---|
| Elche CF y Más 1.5 | 5.3 | 0.165 | -0.123 |
| Elche CF y Menos 1.5 | 10.75 | 0.073 | -0.215 |
| Sevilla FC y Más 1.5 | 2.32 | 0.397 | -0.079 |
| Sevilla FC y Menos 1.5 | 7.1 | 0.116 | -0.176 |
| Empate y Más 1.5 | 4.45 | 0.177 | -0.215 |
| Empate y Menos 1.5 | 8.75 | 0.072 | -0.372 |
| Elche CF y Más 2.5 | 6.7 | 0.128 | -0.140 |
| Elche CF y Menos 2.5 | 7.5 | 0.110 | -0.173 |
| Sevilla FC y Más 2.5 | 2.92 | 0.303 | -0.114 |
| Sevilla FC y Menos 2.5 | 4.25 | 0.210 | -0.108 |
| Empate y Más 2.5 | 12 | 0.058 | -0.299 |
| Empate y Menos 2.5 | 4.25 | 0.190 | -0.193 |
| Elche CF y Más 3.5 | 14.5 | 0.056 | -0.194 |
| Elche CF y Menos 3.5 | 4.75 | 0.183 | -0.131 |
| Sevilla FC y Más 3.5 | 5.2 | 0.157 | -0.181 |
| Sevilla FC y Menos 3.5 | 2.6 | 0.356 | -0.075 |
| Empate y Más 3.5 | 11.75 | 0.058 | -0.313 |
| Empate y Menos 3.5 | 4.25 | 0.190 | -0.193 |
| Elche CF y Más 4.5 | 22 | 0.032 | -0.296 |
| Elche CF y Menos 4.5 | 4.2 | 0.207 | -0.132 |
| Sevilla FC y Más 4.5 | 8.5 | 0.086 | -0.272 |
| Sevilla FC y Menos 4.5 | 2.18 | 0.428 | -0.068 |
| Empate y Más 4.5 | 55 | 0.010 | -0.458 |
| Empate y Menos 4.5 | 3.35 | 0.238 | -0.201 |
| Elche CF / Sí (res/ambos) | 7.5 | 0.112 | -0.162 |
| Elche CF / No (res/ambos) | 6.7 | 0.127 | -0.150 |
| Empate / Sí (res/ambos) | 4.45 | 0.177 | -0.215 |
| Empate / No (res/ambos) | 8.75 | 0.072 | -0.372 |
| Sevilla FC / Sí (res/ambos) | 3.75 | 0.224 | -0.162 |
| Sevilla FC / No (res/ambos) | 3.2 | 0.290 | -0.073 |

## Las 7 mejores líneas de goles/resultado (ordenadas por respaldo, no por cuota)
Criterio: regularidad (X de 10) + contexto + probabilidad; BB = cuota ≥ 1,50 en el catálogo. Ninguna línea de goles/resultado con cuota ≥ 1,50 cumple el 7 de 10 en ambos.

| # | Línea | Cuota | BB | Esperado / colchón | L · V · D | Cumple | p modelo | p·cuota−1 | Contexto (una frase) y efecto del once |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Goles Más 1,5 | 1,32 | no | 3,45 (+1,9) · mercado 2,64 (+1,1) | 7 · 9 · 5/5 | sí | 0,738 | −0,026 | Elche necesita ganar y Sevilla marca (9 de 10); once sin cambio relevante para 2 goles. |
| 2 | Sevilla o empate (X2) | 1,26 | no | n/a | 8 · 8 · 5/5 | sí | 0,765 | −0,036 | Elche 19º, interino, 1 victoria en 8 de liga; Elche sin Buonanotte y con Dituro en duda: a favor. |
| 3 | **Sevilla marca primero** (previa) | 1,65 | **sí** | sin serie en ficha | previa 10/15 vs 4/15 | n/d | 0,587 (Poisson 0,570) | −0,03 | Sevilla marcó en 9 de 10, Elche concedió en 7 de 10; ataque completo de Sevilla: a favor; riesgo: Elche sale a ganar. |
| 4 | Goles Más 2,5 | 1,93 | **sí** | 3,45 (+0,9) · mercado (+0,1) · liga (+0,2) | 4 · 7 · 3/5 | no | 0,496 | −0,042 | 2T abierto si Elche no gana (a favor) contra Elche 5 de 8 en liga sin marcar (en contra); colchón real mínimo. |
| 5 | Sevilla gana (1X2: 2) | 1,91 | **sí** | n/a | 4 · 5 · 2/5 | no | 0,514 | −0,018 | 5º contra 19º con interino a favor; solo 2 victorias de Sevilla en 7 de liga en contra. |
| 6 | Ambos marcan Sí | 1,78 | **sí** | n/a | 4 · 7 · 3/5 | no | 0,527 | −0,062 | Sevilla 11 de 15 con BTTS (previa) pero depende de que marque Elche (equipo débil). |
| 7 | Sevilla Más 1,5 goles | 1,93 | **sí** | 2,10 (+0,6) · mercado 1,62 (+0,1) · liga 1,42 (−0,1) | 4 · 6 · 4/5 | no | 0,493 | −0,048 | Misma lectura que Más 2,5; su colchón desaparece sin los partidos de copa. |

Alternativas ≥1,50 sin respaldo de regularidad: Menos 2,5 @1,87 (6 · 3 · 2/5, p 0,504) · BTTS No @1,98 (6 · 3 · 2/5, p 0,473) · 1X @1,93 (6 · 5 · 3/5, p 0,486, **equipo débil**) · total 2-4 @1,50 (5 · 4 · 5/5) · Empate al descanso @2,15 (solo modelo p 0,431) · descanso/final Sevilla/Sevilla @2,95 (p 0,310).

## Regla del equipo débil (0 de 5 en BB)
Propuestas que dependen del equipo débil (Elche), marcadas y **no recomendadas como pata**: Elche o empate (1X @1,93), Elche Más 0,5 (@1,47, 5 de 10 y 3 de 8 en liga), Ambos marcan Sí (necesita gol de Elche), descanso/final con Elche. Las patas de Sevilla (primer gol, gana, X2) son del equipo fuerte: no caen en esa regla, pero «Sevilla gana» no tiene respaldo de regularidad.

## Combinaciones solo de goles/resultado para BB (probabilidad conjunta mía, Poisson con λ del modelo; el precio real sigue sin leer)
| Combo | Producto de cuotas | p conjunta | Cuota justa | Lectura |
|---|---|---|---|---|
| Sevilla marca primero + Sevilla gana + Más 2,5 | 6,08 | 0,236 | 4,24 | Mismo guion (Sevilla marca y gana con goles). Precio real casi seguro < 5,00. |
| Sevilla marca primero + Más 2,5 + BTTS Sí | 5,67 | 0,221 | 4,53 | Necesita gol de Elche; la pata débil. |
| Sevilla gana + Sevilla Más 1,5 + Sevilla marca primero | 6,08 | 0,329 | 3,04 | Patas muy solapadas: Betano la va a bajar mucho. |
| Sevilla marca primero + Sevilla gana (2 patas, no BB) | 3,15 | 0,445 | 2,25 | Referencia de cuánto se solapan. |
Conclusión honesta: con solo goles/resultado no se llega a 5,00 con patas respaldadas; si va en un BB, la familia de goles debería aportar una pata (primer gol Sevilla o Más 1,5 con X2 solo si otra familia sube el precio) y el precio real hay que leerlo con `mc-leg`. El producto de cuotas no es el precio.

## Cuota y estrategias externas
- p·cuota−1 de todas las líneas es negativo (−0,02 a −0,06 en las principales): el margen de la casa; no decide.
- Estrategia A del tipster (Más 2,5 si local ≤1,50 y 1T Más 1,5 ≤2,15): no aplica (local 4,10; 1T Más 1,5 @2,80). Sistema IA14 (empate ≥3,60): empate @3,55, no se activa. Estrategias B y C: no aplican.

## Predicción comprobable para el guion (cuotas de Betano 11:39)
1. **Sevilla marca el primer gol** (@1,65, p 0,57–0,59).
2. **Goles totales entre 2 y 4** (@1,50, p 0,61 Poisson; cubre Más 1,5 sin Más 5).
3. Control (polvo de leche, <1,35): **Elche marca como mucho 1 gol** (Menos 1,5 @1,32, p 0,726) y **Sevilla no pierde** (X2 @1,26).
Falla si: Elche abre el marcador, o hay 0-1 gol, o más de 4.

## Límites
Series con partidos de copa (aviso 1); competición inferida, no leída. Once probable, no oficial. Sin estadística de goles por tiempo ni de «quién marca primero» en la ficha. Directos (5) son de 2022 a ene-2026. Modelo anclado al mercado. Precio real BB no leído. Probabilidades de rangos y de resultado+total son Poisson independiente (mías, sin validar). Los criterios de tipsters no tienen resultados verificados.
