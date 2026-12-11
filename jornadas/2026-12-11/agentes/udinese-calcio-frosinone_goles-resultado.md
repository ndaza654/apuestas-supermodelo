# Udinese Calcio – Frosinone · Goles y resultado (Serie A, 11-dic-2026 14:45 Bogotá)

Lectura hecha con lo ya guardado en el repo (sin navegador ni red). Cuotas de Betano leídas 11-dic 11:39 Bogotá (16:39Z); catálogo BB `bb/catalogo_1145.json` 11:45. Once: **probable** de Sofascore 11:42 (oficial ≈ 13:45, sin leer). Muestra de la ficha: últimos 10 de cada equipo (todos de Serie A, sin copa) + **solo 2 directos** (1-0 mayo 2024, 0-0 sep 2023). El precio real del Bet Builder (`mc-leg`) NO se leyó aquí.

## Enfoque de mercados
Pesan: Más 1,5 y Más 2,5 goles (la previa de Flashscore pide «ambos marcan y más de 2,5»), Frosinone (6º, mejor ataque con 32 goles) no pierde, y los goles de Frosinone. El `enfoque` del modelo marca a favor goles Más, ambos marcan, 1T Menos y empate/doble oportunidad; en contra hándicap/victoria (partido parejo). Hándicap y «Descanso o final» no están en el catálogo BB.

## Aviso: modelo = mercado
`alertas` vacío y `historial_vs_mercado` vacío. El modelo parte de las λ de Betano (3,05 modelo contra 3,08 Betano); diferencia media p − p_mercado en 115 líneas de goles/ambos/resultado: 0,5 puntos, máxima 2,0 (hándicap empate −1). No es segunda opinión y no lo uso como argumento. Sistema IA14 (empate ≥3,60 → señal de goles) **sí se activa** (empate @3,70) y propone Goles Más 2,5, pero su historial (42.643 partidos: 56,8 % de acierto contra 56,3 % del precio, ROI −4,0 %) no muestra ventaja.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)
| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Esperado por equipo | Ficha: Udinese 1,30 (0,6 a favor / Frosinone concede 2,0) · Frosinone 2,25 (2,5 / Udinese concede 2,0) · total 3,55. Betano: 1,43 · 1,65 · 3,08. | Colchón de Más 2,5: +1,05 (ficha) o +0,58 (mercado): **a favor**, pero la ficha sobrestima a Frosinone (+0,6 sobre Betano: 4-4 contra Inter y Atalanta, 5-1 Lecce) y subestima a Udinese. |
| 2 | Qué se juega y ritmo | Serie A J15: Udinese 19º (9 pts, 14-30), técnico nuevo, 9 derrotas en 12; Frosinone 6º (24 pts, 32-24). No decisivo ni derbi; `necesita_ganar` de Udinese es lectura mía de la tabla (la fuente no lo trae). | **A favor** de 2T abierto si Udinese no va ganando (2T Más 1,5 @1,80, p 0,517). «Decisivo → 1T cerrado» no aplica. |
| 3 | Bajas y once (probable) | Udinese 3-5-2 con Zaniolo y Ekkelenkamp arriba; ausentes Zanoli, Gueye, Piotrowski, Davis, Bertola; duda Ebosse. Frosinone 4-2-3-1 con Bobček de punta; ausente Bîrligea; duda Kvernadze. | Udinese con cinco ausentes y Zaniolo-Ekkelenkamp como pareja de ataque (sin dato de sus posiciones habituales en el repo): **en contra de que Udinese marque** (BTTS Sí, Udinese Más), a favor de «Udinese Menos 1,5» y de «Frosinone no pierde». Frosinone sin Bîrligea, pero con Ghedjemis, Schmid y Zerbin en el once: efecto sin cuantificar. |
| 4 | Alertas del modelo | `alertas` = [] ; p ≈ p_mercado | **Sin alerta, sin información nueva.** |
| 5 | Ambos marcan | Sí: Udinese 4 de 10 · Frosinone 5 de 10 · directos 0 de 2; No: 6 · 5 · 2 de 2. Cuota Sí 1,52 / No 2,42. Udinese marcó 0 en 5 de sus 10 (0,6 por partido). | **No cumple** (ninguno ≥7). Frecuencia cruda de BTTS en los 20 partidos: 9 de 20 (45 %) frente a 61–63 % que pagan modelo y mercado: el precio está **por encima** de lo que muestran los datos. |
| 6 | Resultado / doble oportunidad | 1: 1 y 3 · X: 2 y 2 (D 1 de 2) · 2: 7 y 5 (D 0 de 2) · 1X: 3 y 5 · **X2: 9 y 7 (D 1 de 2) cumple @1,42** · **12: 8 y 8 (D 1 de 2) cumple @1,27**. Udinese perdió 7 de 10 y ganó 1; Frosinone ganó 5, empató 2, perdió 3. | **X2 y 12 respaldados** (ambos < 1,50). Frosinone gana @2,27: 7 · 5 · 0/2, no cumple. |
| 7 | Descanso/final y 1T/2T | Betano ofrece 1T, 2T, descanso/final (9) y con doble oportunidad (9). Sin goles por tiempo en la ficha. | **Sin dato de regularidad: solo modelo y mercado** (tablas abajo). |
| 8 | Hándicap y asiáticas | Hándicap europeo como sencilla; no en el BB. Cuartos no se muestran. | Sin dato para BB. |

## Verificación de la previa de Flashscore («ambos marcan y más de 2,5», Matt Jones)
- Redacción: **a favor** de ambos marcan **Sí** y goles **Más 2,5**. Cuota en la previa: ninguna. Betano: BTTS Sí @1,52 y Más 2,5 @1,62 (producto 2,46; Betano lo bajará en un BB).
- «Frosinone marcó 3+ en 5 de sus últimos 8»: **verificado** con la serie de la ficha (Inter 4, Parma 3, Lecce 5, Atalanta 4, Sassuolo 4 = 5 de 8; 5 de 10). «Udinese concede 30 goles, segunda peor defensa»: verificado con la tabla (14-30). «101 córners»: fuera de mi mercado, sin contrastar.
- En contra de la previa: los dos pedidos dependen de que **marque Udinese** (5 de 10 con gol, 0,6 por partido, sin Piotrowski ni Davis en el probable) y los 2 directos fueron 1-0 y 0-0 (0 de 2 para BTTS y Más 2,5; n=2 de 2023 y 2024, no pesa). Ficha: Más 2,5 → 5 y 7 de 10 (no cumple); BTTS → 4 y 5 de 10 (no cumple).
- Probabilidad: BTTS Sí 0,626 (mercado 0,627); Más 2,5 0,590 (0,594); juntas (Poisson, mío) **0,504 → cuota justa 1,99**. EV con el modelo: −0,048 y −0,044. Veredicto: **la previa es plausible por el lado de Frosinone y floja por el de Udinese; el precio ya la recoge.**

## Líneas de goles (todas las de Betano con mi lectura; sin cuartos)
| Línea | Cuota | Esperado | Colchón | L (local) | V (visit.) | D (directos) | Cumple | p modelo | p mercado s/margen | p·cuota−1 | ¿BB ≥1,50? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1T total Más 0.5 | 1.33 | - | - | sin estadística por tiempo | | | n/a | 0.732 | 0.729 | -0.027 | no |
| 1T total Menos 0.5 | 3.25 | - | - | sin estadística por tiempo | | | n/a | 0.268 | 0.271 | -0.128 | sí |
| 1T total Más 1.5 | 2.42 | - | - | sin estadística por tiempo | | | n/a | 0.384 | 0.381 | -0.071 | sí |
| 1T total Menos 1.5 | 1.55 | - | - | sin estadística por tiempo | | | n/a | 0.616 | 0.619 | -0.045 | sí |
| 1T total Más 2.5 | 5.3 | - | - | sin estadística por tiempo | | | n/a | 0.148 | 0.148 | -0.215 | sí |
| 1T total Menos 2.5 | 1.15 | - | - | sin estadística por tiempo | | | n/a | 0.852 | 0.852 | -0.020 | no |
| 1T total Más 3.5 | 10.5 | - | - | sin estadística por tiempo | | | n/a | 0.048 | 0.049 | -0.499 | sí |
| 1T total Menos 3.5 | 1.04 | - | - | sin estadística por tiempo | | | n/a | 0.952 | 0.951 | -0.010 | no |
| 2T total Más 0.5 | 1.18 | - | - | sin estadística por tiempo | | | n/a | 0.829 | 0.829 | -0.022 | no |
| 2T total Menos 0.5 | 4.75 | - | - | sin estadística por tiempo | | | n/a | 0.171 | 0.171 | -0.187 | sí |
| 2T total Más 1.5 | 1.8 | - | - | sin estadística por tiempo | | | n/a | 0.517 | 0.528 | -0.070 | sí |
| 2T total Menos 1.5 | 2.0 | - | - | sin estadística por tiempo | | | n/a | 0.483 | 0.471 | -0.034 | sí |
| 2T total Más 2.5 | 3.35 | - | - | sin estadística por tiempo | | | n/a | 0.251 | 0.260 | -0.160 | sí |
| 2T total Menos 2.5 | 1.31 | - | - | sin estadística por tiempo | | | n/a | 0.749 | 0.740 | -0.018 | no |
| Udinese Calcio Más 0.5 | 1.27 | 1.3 | +0.80 | 5 de 10 | 7 de 10 | 1 de 2 | no | 0.767 | 0.762 | -0.026 | no |
| Udinese Calcio Menos 0.5 | 3.55 | 1.3 | -0.80 | 5 de 10 | 3 de 10 | 1 de 2 | no | 0.233 | 0.237 | -0.172 | sí |
| Udinese Calcio Más 1.5 | 2.2 | 1.3 | -0.20 | 1 de 10 | 5 de 10 | 0 de 2 | no | 0.421 | 0.416 | -0.073 | sí |
| Udinese Calcio Menos 1.5 | 1.62 | 1.3 | +0.20 | 9 de 10 | 5 de 10 | 2 de 2 | no | 0.579 | 0.584 | -0.063 | sí |
| Udinese Calcio Más 2.5 | 4.55 | 1.3 | -1.20 | 0 de 10 | 4 de 10 | 0 de 2 | no | 0.170 | 0.174 | -0.227 | sí |
| Udinese Calcio Menos 2.5 | 1.18 | 1.3 | +1.20 | 10 de 10 | 6 de 10 | 2 de 2 | no | 0.830 | 0.826 | -0.020 | no |
| Udinese Calcio Más 3.5 | 9.0 | 1.3 | -2.20 | 0 de 10 | 3 de 10 | 0 de 2 | no | 0.049 | 0.052 | -0.555 | sí |
| Udinese Calcio Menos 3.5 | 1.04 | 1.3 | +2.20 | 10 de 10 | 7 de 10 | 2 de 2 | sí | 0.951 | 0.948 | -0.011 | no |
| Total Más 0.5 | 1.04 | 3.55 | +3.05 | 9 de 10 | 10 de 10 | 1 de 2 | sí | 0.956 | 0.952 | -0.006 | no |
| Total Menos 0.5 | 11.25 | 3.55 | -3.05 | 1 de 10 | 0 de 10 | 1 de 2 | no | 0.044 | 0.048 | -0.499 | sí |
| Total Más 1.5 | 1.21 | 3.55 | +2.05 | 7 de 10 | 9 de 10 | 0 de 2 | sí | 0.804 | 0.810 | -0.027 | no |
| Total Menos 1.5 | 4.5 | 3.55 | -2.05 | 3 de 10 | 1 de 10 | 2 de 2 | no | 0.196 | 0.190 | -0.118 | sí |
| Total Más 2.5 | 1.62 | 3.55 | +1.05 | 5 de 10 | 7 de 10 | 0 de 2 | no | 0.590 | 0.594 | -0.044 | sí |
| Total Menos 2.5 | 2.3 | 3.55 | -1.05 | 5 de 10 | 3 de 10 | 2 de 2 | no | 0.410 | 0.406 | -0.058 | sí |
| Total Más 3.5 | 2.5 | 3.55 | +0.05 | 2 de 10 | 5 de 10 | 0 de 2 | no | 0.366 | 0.370 | -0.085 | sí |
| Total Menos 3.5 | 1.53 | 3.55 | -0.05 | 8 de 10 | 5 de 10 | 2 de 2 | no | 0.634 | 0.630 | -0.030 | sí |
| Total Más 4.5 | 4.35 | 3.55 | -0.95 | 1 de 10 | 5 de 10 | 0 de 2 | no | 0.195 | 0.197 | -0.153 | sí |
| Total Menos 4.5 | 1.22 | 3.55 | +0.95 | 9 de 10 | 5 de 10 | 2 de 2 | no | 0.805 | 0.803 | -0.018 | no |
| Total Más 5.5 | 7.7 | 3.55 | -1.95 | 1 de 10 | 5 de 10 | 0 de 2 | no | 0.089 | 0.095 | -0.315 | sí |
| Total Menos 5.5 | 1.09 | 3.55 | +1.95 | 9 de 10 | 5 de 10 | 2 de 2 | no | 0.911 | 0.905 | -0.007 | no |
| Total Más 6.5 | 12.5 | 3.55 | -2.95 | 1 de 10 | 2 de 10 | 0 de 2 | no | 0.036 | 0.038 | -0.555 | sí |
| Total Menos 6.5 | 1.03 | 3.55 | +2.95 | 9 de 10 | 8 de 10 | 2 de 2 | sí | 0.964 | 0.962 | -0.007 | no |
| Frosinone Más 0.5 | 1.19 | 2.25 | +1.75 | 8 de 10 | 8 de 10 | 0 de 2 | sí | 0.815 | 0.817 | -0.030 | no |
| Frosinone Menos 0.5 | 4.3 | 2.25 | -1.75 | 2 de 10 | 2 de 10 | 2 de 2 | no | 0.185 | 0.183 | -0.205 | sí |
| Frosinone Más 1.5 | 1.9 | 2.25 | +0.75 | 6 de 10 | 7 de 10 | 0 de 2 | no | 0.489 | 0.493 | -0.071 | sí |
| Frosinone Menos 1.5 | 1.85 | 2.25 | -0.75 | 4 de 10 | 3 de 10 | 2 de 2 | no | 0.511 | 0.507 | -0.054 | sí |
| Frosinone Más 2.5 | 3.7 | 2.25 | -0.25 | 3 de 10 | 5 de 10 | 0 de 2 | no | 0.220 | 0.225 | -0.187 | sí |
| Frosinone Menos 2.5 | 1.25 | 2.25 | +0.25 | 7 de 10 | 5 de 10 | 2 de 2 | no | 0.780 | 0.775 | -0.024 | no |
| Frosinone Más 3.5 | 7.4 | 2.25 | -1.25 | 2 de 10 | 4 de 10 | 0 de 2 | no | 0.076 | 0.081 | -0.435 | sí |
| Frosinone Menos 3.5 | 1.07 | 2.25 | +1.25 | 8 de 10 | 6 de 10 | 2 de 2 | no | 0.924 | 0.919 | -0.012 | no |

Notas: «L» = en cuántos de los últimos 10 del local (Udinese) se dio la línea; «V» = ídem del visitante (Frosinone); D = directos (n = 2). Esperado de la ficha (3,55 total). Líneas 1T/2T: sin estadística por tiempo. Líneas de gol de equipo por tiempo existen en Betano y no tienen modelo en este informe.

## Ambos marcan y resultado (ficha `resultados`)
| Selección | Cuota | L | V | D | Cumple | p modelo | p mercado s/margen | p·cuota−1 | ¿BB? |
|---|---|---|---|---|---|---|---|---|---|
| BTTS Sí | 1.52 | 4 de 10 | 5 de 10 | 0 de 2 | no | 0.626 | 0.627 | -0.048 | sí |
| BTTS No | 2.42 | 6 de 10 | 5 de 10 | 2 de 2 | no | 0.374 | 0.373 | -0.095 | sí |
| 1 (Udinese Calcio gana) | 2.95 | 1 de 10 | 3 de 10 | 1 de 2 | no | 0.336 | 0.322 | -0.008 | sí |
| X (empate) | 3.7 | 2 de 10 | 2 de 10 | 1 de 2 | no | 0.247 | 0.254 | -0.088 | sí |
| 2 (Frosinone gana) | 2.27 | 7 de 10 | 5 de 10 | 0 de 2 | no | 0.417 | 0.424 | -0.053 | sí |
| 1X (Udinese Calcio o empate) | 1.65 | 3 de 10 | 5 de 10 | 2 de 2 | no | 0.583 | 0.576 | -0.038 | sí |
| X2 (Frosinone o empate) | 1.42 | 9 de 10 | 7 de 10 | 1 de 2 | sí | 0.664 | 0.678 | -0.058 | no |
| 12 (no hay empate) | 1.27 | 8 de 10 | 8 de 10 | 1 de 2 | sí | 0.753 | 0.746 | -0.043 | no |

## Resultado 1T, descanso/final y primer gol (solo modelo y mercado; sin regularidad)
| Mercado | Selección | Cuota | p (modelo si existe) | Nota |
|---|---|---|---|---|
| Resultado 1T | Udinese Calcio | 3.35 | 0.268 (mercado 0.268) | solo modelo y mercado, sin serie por tiempo |
| Resultado 1T | Empate | 2.27 | 0.405 (mercado 0.409) | solo modelo y mercado, sin serie por tiempo |
| Resultado 1T | Frosinone | 2.82 | 0.327 (mercado 0.323) | solo modelo y mercado, sin serie por tiempo |
| Descanso/final | Udinese Calcio / Udinese Calcio | 4.75 | 0.182 (mercado 0.180) | p·cuota−1 -0.134; solo modelo y mercado |
| Descanso/final | Udinese Calcio / Empate | 13.5 | 0.058 (mercado 0.057) | p·cuota−1 -0.222; solo modelo y mercado |
| Descanso/final | Udinese Calcio / Frosinone | 24 | 0.028 (mercado 0.030) | p·cuota−1 -0.330; solo modelo y mercado |
| Descanso/final | Empate / Udinese Calcio | 6.9 | 0.127 (mercado 0.119) | p·cuota−1 -0.124; solo modelo y mercado |
| Descanso/final | Empate / Empate | 5.9 | 0.133 (mercado 0.142) | p·cuota−1 -0.213; solo modelo y mercado |
| Descanso/final | Empate / Frosinone | 5.7 | 0.144 (mercado 0.147) | p·cuota−1 -0.181; solo modelo y mercado |
| Descanso/final | Frosinone / Udinese Calcio | 29 | 0.028 (mercado 0.025) | p·cuota−1 -0.194; solo modelo y mercado |
| Descanso/final | Frosinone / Empate | 13.5 | 0.056 (mercado 0.057) | p·cuota−1 -0.241; solo modelo y mercado |
| Descanso/final | Frosinone / Frosinone | 3.6 | 0.244 (mercado 0.244) | p·cuota−1 -0.121; solo modelo y mercado |
| Primer gol | Udinese Calcio | 2.07 | ver nota | sin serie en ficha (la previa trae 15 partidos) |
| Primer gol | Sin Goles | 11.25 | ver nota | sin serie en ficha (la previa trae 15 partidos) |
| Primer gol | Frosinone | 1.85 | ver nota | sin serie en ficha (la previa trae 15 partidos) |

Primer gol (Betano 11:39): Udinese 2,07 · Frosinone 1,85 · sin goles 11,25; modelo: Udinese 0,446 · Frosinone 0,509 · nadie 0,045 (Poisson mío: Frosinone 0,513). «Descanso o final» (1 @2,12 · X @1,75 · 2 @1,80) existe como sencilla, no en el BB.

## Total de goles en rango (catálogo BB). p = Poisson independiente con las λ del modelo (cálculo mío); L/V/D = series de la ficha
| Rango de goles | Cuota | p Poisson (λ del modelo) | p·cuota−1 | L (local en 10) | V (visit. en 10) | D | Cumple |
|---|---|---|---|---|---|---|---|
| 0-2 | 2.3 | 0.408 | -0.062 | 5 de 10 | 3 de 10 | 2 de 2 | no |
| 0-3 | 1.53 | 0.632 | -0.033 | 8 de 10 | 5 de 10 | 2 de 2 | no |
| 0-4 | 1.22 | 0.804 | -0.020 | 9 de 10 | 5 de 10 | 2 de 2 | no |
| 1-2 | 2.3 | 0.361 | -0.169 | 4 de 10 | 3 de 10 | 1 de 2 | no |
| 1-3 | 1.55 | 0.585 | -0.093 | 7 de 10 | 5 de 10 | 1 de 2 | no |
| 1-4 | 1.26 | 0.757 | -0.046 | 8 de 10 | 5 de 10 | 1 de 2 | no |
| 1-5 | 1.13 | 0.863 | -0.025 | 8 de 10 | 5 de 10 | 1 de 2 | no |
| 2-4 | 1.5 | 0.614 | -0.078 | 6 de 10 | 4 de 10 | 0 de 2 | no |
| 2-5 | 1.31 | 0.720 | -0.057 | 6 de 10 | 4 de 10 | 0 de 2 | no |
| 2-6 | 1.23 | 0.774 | -0.048 | 6 de 10 | 7 de 10 | 0 de 2 | no |
| 3-4 | 2.12 | 0.396 | -0.161 | 4 de 10 | 2 de 10 | 0 de 2 | no |
| 3-5 | 1.75 | 0.501 | -0.123 | 4 de 10 | 2 de 10 | 0 de 2 | no |
| 3-6 | 1.62 | 0.555 | -0.101 | 4 de 10 | 5 de 10 | 0 de 2 | no |
| 5-6 | 4.4 | 0.159 | -0.299 | 0 de 10 | 3 de 10 | 0 de 2 | no |
| 0-1 | 4.5 | 0.189 | -0.149 | 3 de 10 | 1 de 10 | 2 de 2 | no |
| 2-3 | 2.07 | 0.443 | -0.084 | 5 de 10 | 4 de 10 | 0 de 2 | no |
| 4-6 | 2.65 | 0.331 | -0.123 | 1 de 10 | 3 de 10 | 0 de 2 | no |
| 7+ | 12.5 | 0.037 | -0.536 | 1 de 10 | 2 de 10 | 0 de 2 | no |

## Resultado + total y resultado + ambos marcan (catálogo BB; p Poisson mía)
| Resultado + total | Cuota | p Poisson | p·cuota−1 |
|---|---|---|---|
| Udinese Calcio y Más 1.5 | 3.35 | 0.265 | -0.113 |
| Udinese Calcio y Menos 1.5 | 11.75 | 0.066 | -0.225 |
| Frosinone y Más 1.5 | 2.6 | 0.354 | -0.079 |
| Frosinone y Menos 1.5 | 10 | 0.077 | -0.233 |
| Empate y Más 1.5 | 4.1 | 0.192 | -0.214 |
| Empate y Menos 1.5 | 11.25 | 0.046 | -0.477 |
| Udinese Calcio y Más 2.5 | 4 | 0.218 | -0.128 |
| Udinese Calcio y Menos 2.5 | 7.5 | 0.113 | -0.154 |
| Frosinone y Más 2.5 | 3.1 | 0.291 | -0.098 |
| Frosinone y Menos 2.5 | 6.1 | 0.140 | -0.147 |
| Empate y Más 2.5 | 8.75 | 0.083 | -0.274 |
| Empate y Menos 2.5 | 5.1 | 0.155 | -0.208 |
| Udinese Calcio y Más 3.5 | 6.9 | 0.119 | -0.181 |
| Udinese Calcio y Menos 3.5 | 4.2 | 0.212 | -0.109 |
| Frosinone y Más 3.5 | 5.2 | 0.167 | -0.134 |
| Frosinone y Menos 3.5 | 3.4 | 0.264 | -0.101 |
| Empate y Más 3.5 | 8.75 | 0.083 | -0.274 |
| Empate y Menos 3.5 | 5.1 | 0.155 | -0.208 |
| Udinese Calcio y Más 4.5 | 10 | 0.074 | -0.256 |
| Udinese Calcio y Menos 4.5 | 3.5 | 0.257 | -0.102 |
| Frosinone y Más 4.5 | 7.8 | 0.103 | -0.198 |
| Frosinone y Menos 4.5 | 2.77 | 0.328 | -0.091 |
| Empate y Más 4.5 | 32 | 0.019 | -0.385 |
| Empate y Menos 4.5 | 3.7 | 0.219 | -0.190 |
| Udinese Calcio / Sí (res/ambos) | 4.55 | 0.185 | -0.157 |
| Udinese Calcio / No (res/ambos) | 6 | 0.146 | -0.126 |
| Empate / Sí (res/ambos) | 4.1 | 0.192 | -0.214 |
| Empate / No (res/ambos) | 11.25 | 0.046 | -0.477 |
| Frosinone / Sí (res/ambos) | 3.7 | 0.236 | -0.129 |
| Frosinone / No (res/ambos) | 4.55 | 0.195 | -0.111 |

## Las 7 mejores líneas de goles/resultado (ordenadas por respaldo, no por cuota)
BB = cuota ≥ 1,50 en el catálogo. Ninguna línea de goles/resultado con cuota ≥ 1,50 cumple el 7 de 10 en ambos.

| # | Línea | Cuota | BB | Esperado / colchón | L · V · D | Cumple | p modelo | p·cuota−1 | Contexto (una frase) y efecto del once |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Goles Más 1,5 | 1,21 | no | 3,55 (+2,0) · mercado 3,08 (+1,6) | 7 · 9 · 0/2 | sí | 0,804 | −0,027 | Frosinone marca en 8 de 10 y Udinese concede en 8 de 10; Udinese con 5 ausentes no cambia el piso de 2 goles. |
| 2 | Frosinone o empate (X2) | 1,42 | no | n/a | 9 · 7 · 1/2 | sí | 0,664 | −0,058 | Udinese 1 victoria en 10 y 9 derrotas en 12; Udinese sin cinco jugadores: a favor. |
| 3 | No hay empate (12) | 1,27 | no | n/a | 8 · 8 · 1/2 | sí | 0,753 | −0,043 | Ambos equipos solo empataron 2 de 10; partido de goles en ambas áreas. |
| 4 | Frosinone Más 0,5 goles | 1,19 | no | 2,25 (+1,75) · mercado 1,65 (+1,15) | 8 · 8 · 0/2 | sí | 0,815 | −0,030 | Mejor ataque (32); Bobček de punta y sin Bîrligea, efecto sin cuantificar. |
| 5 | **Goles Más 2,5** (previa) | 1,62 | **sí** | 3,55 (+1,05) · mercado 3,08 (+0,58) | 5 · 7 · 0/2 | no | 0,590 | −0,044 | Frosinone 7 de 10 con Más 2,5 y Udinese concede 2,0; Udinese solo 5 de 10 y 2 directos sin goles. |
| 6 | **Frosinone Más 1,5 goles** | 1,90 | **sí** | 2,25 (+0,75) · mercado 1,65 (+0,15) | 6 · 7 · 0/2 | no (por 1) | 0,489 | −0,072 | Frosinone ≥2 goles en 7 de 10 y Udinese concede ≥2 en 6 de 10; la ficha lo infla frente al mercado. |
| 7 | **Ambos marcan Sí** (previa) | 1,52 | **sí** | n/a | 4 · 5 · 0/2 | no | 0,626 | −0,048 | Exige gol de Udinese (0 en 5 de 10, sin Piotrowski ni Davis): equipo débil; dato crudo 45 % contra 61–63 % del precio. |

Más: Frosinone gana @2,27 (7 · 5 · 0/2, p 0,417, −0,053, BB) · Udinese Menos 1,5 @1,62 (9 · 5 · 2/2, p 0,579, −0,063, BB; Udinese marca ≤1 en 9 de 10 pero Frosinone concede ≥2 en 5 de 10) · Más 3,5 @2,50 (2 · 5 · 0/2, p 0,366) · total 2-4 @1,50 · 1T Menos 1,5 @1,55 (solo modelo p 0,616) · 2T Más 1,5 @1,80 (p 0,517) · descanso/final Frosinone/Frosinone @3,60 (p 0,244).

## Regla del equipo débil (0 de 5 en BB)
Propuestas que dependen del equipo débil (Udinese), marcadas y **no recomendadas como pata**: Ambos marcan Sí (@1,52, pedido por la previa), Udinese o empate (1X @1,65: 3 y 5 de 10, p 0,583), Udinese Más 0,5 (@1,27: 5 de 10; el precio da 0,77 contra 50 % de los datos), Udinese Más 1,5 (@2,20), Udinese/Udinese al descanso/final (@4,75). Frosinone (el equipo fuerte) no cae en esa regla; sus patas de resultado (X2, 12) están respaldadas pero pagan menos de 1,50.

## Combinaciones solo de goles/resultado para BB (probabilidad conjunta mía, Poisson con λ del modelo; el precio real sigue sin leer)
| Combo | Producto de cuotas | p conjunta | Cuota justa | Lectura |
|---|---|---|---|---|
| BTTS Sí + Más 2,5 + Frosinone gana | 5,59 | 0,236 | 4,25 | Incluye la pata débil (BTTS) y Frosinone gana sin cumplir. |
| BTTS Sí + Más 2,5 + Frosinone Más 1,5 | 4,68 | 0,372 | 2,69 | Producto < 5,00 y muy solapada: no llega a 5,00 con precio real. |
| Frosinone gana + Más 2,5 + Frosinone Más 1,5 | 6,99 | 0,291 | 3,44 | Sin gol de Udinese; patas solapadas, Betano la bajará bastante. |
| Frosinone gana + Udinese Menos 1,5 + Más 2,5 | 5,96 | 0,224 | 4,46 | No depende del débil; Udinese Menos 1,5 con 9 de 10 de Udinese. |
| BTTS Sí + Más 2,5 (2 patas, no BB) | 2,46 | 0,504 | 1,99 | Referencia: lo que pide la previa vale 0,50. |
Conclusión honesta: igual que en el otro partido, con solo goles/resultado no hay una combinación ≥ 5,00 con patas que cumplan. La más defendible por datos es «Frosinone gana + Udinese Menos 1,5 + Más 2,5» (no necesita gol de Udinese), pero depende del precio real tras la correlación.

## Cuota y estrategias externas
- p·cuota−1 negativo en todas las principales (−0,03 a −0,07): margen de la casa; no decide.
- Estrategia A del tipster (Más 2,5 si local ≤1,50 y 1T Más 1,5 ≤2,15): no aplica (local @2,95; 1T Más 1,5 @2,42). IA14: ver arriba (sin ventaja medida). B y C: no aplican.

## Predicción comprobable para el guion (cuotas de Betano 11:39)
1. **Frosinone no pierde** (X2 @1,42, 9 y 7 de 10, p 0,664).
2. **Al menos 3 goles** (Más 2,5 @1,62, p 0,59; no cumple).
3. **Udinese marca como mucho 1 gol** (Menos 1,5 @1,62, p 0,58; Udinese 9 de 10, Frosinone 5 de 10).
Falla si: Udinese gana, o hay 0-2 goles, o Udinese marca 2 o más.

## Límites
Solo 2 directos (2023 y 2024, plantillas distintas). Once probable, no oficial. Sin estadística de goles por tiempo ni de primer gol en la ficha. Modelo anclado al mercado. Precio real BB no leído. Probabilidades de rangos, resultado+total y combos son Poisson independiente (mías, sin validar; no capturan que un equipo débil se encierra ni la correlación que Betano aplica). El 6-1/8-1 de copa no afecta a este partido (los 20 son de Serie A). Los criterios de tipsters no tienen resultados verificados.
