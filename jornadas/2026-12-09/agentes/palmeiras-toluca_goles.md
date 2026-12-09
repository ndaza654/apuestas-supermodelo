# Palmeiras SP – Deportivo Toluca FC · Lectura de goles-resultado
Copa Intercontinental FIFA, ronda 2, partido único, Doha, 9-dic-2026 12:00 Bogotá · árbitro Mariani.
Cuotas: `bb/catalogo_0955.json` (leído 9-dic 09:55 Bogotá; fuente Betano). Ficha y modelo: cuotas del 8-dic ~21:18 Bogotá (más viejas). Once: PROBABLE (Sofascore, 8/9-dic), no oficial; el oficial sale ≈ 11:00 y puede cambiar el guion.

## Enfoque de mercados
Goles pesa poco por regularidad (ninguna línea de goles o resultado con cuota ≥ 1,50 cumple 7 de 10 en ambos equipos) y pesa por contexto (eliminatoria, 90 min). Mercados ofrecidos por Betano y analizados: goles totales, por equipo, 1T total y por equipo, 2T total y por equipo, 1X2, doble oportunidad, ambos marcan (partido y 1T), resultado 1T, descanso/final (y su doble oportunidad), resultado + Más/Menos, resultado + ambos marcan, total de goles exacto. NO aparecen en el catálogo (09:55): líneas asiáticas x,25/x,75 ni la entera 2 (regla de líneas jugables: no salen), hándicap (vacío en el catálogo BB), «descanso o final» (estaba en el Betano del 8-dic, no en el catálogo BB: sin cuota fresca).

## Qué cuenta el mercado (eliminatoria)
- El 1X2 es a 90 minutos: «Forma de Clasificación» da «Palmeiras en tiempo normal» a 1,91, idéntica al «1» del 1X2. «Clasifica» (Palmeiras 1,47 / Toluca 2,70) incluye prórroga y penales: NO es un mercado de goles ni de resultado y no se analiza aquí.
- Prórroga/penales NO cuentan para el 1X2 (confirmado por el catálogo). Para goles totales, por equipo y por tiempo, el catálogo no escribe «tiempo normal»; se asume el estándar de Betano (90 min + descuento). Dato sin leer en el reglamento: leerlo en el cupón antes de apostar.
- Empate a 90 min: 26,8 % sin margen (cuota 3,55); Betano ofrece «gana en prórroga» 9,75 / 17 y «en penales» 12 / 12. Un empate pierde todas las patas de victoria y se juega prórroga que no cuenta.
- Sede neutral (Doha): «local/visitante» es nominal; la ficha mezcla sedes, así que no hay sesgo de localía que aplicar.

## Lectura de goles-resultado (los 8 puntos de `estrategias/goles_resultado.md`)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Esperado de goles por equipo | Palmeiras (1,4 a favor + 1,3 que concede Toluca)/2 = **1,35**; Toluca (1,6 + 1,1)/2 = **1,35**; total **2,70** (n 10 y 10; Sofascore). Betano: λ 1,54 / 1,16 (total 2,71). Con xG (n 7 y 10): Palmeiras (1,8 + 1,6)/2 = 1,7; Toluca (1,7 + 0,9)/2 = 1,3; total 3,0. | Sin ventaja clara: el esperado queda pegado a 2,5 (colchón +0,2 Más / −0,2 Menos). **En contra** de Palmeiras Menos 1,5: su xG (1,8) supera sus goles reales (1,4). **Datos y mercado discrepan** en el reparto: los goles reales dicen 1,35/1,35, el mercado 1,54/1,16. |
| 2 | Qué se juega y ritmo | Eliminatoria a partido único, importancia alta; las dos «necesitan ganar» (bandera automática por la regla, no leída de prensa; sin tabla). Rotación no anotada. | Contradictorio: «decisivo → 1T cerrado» (tipster) **a favor** de 1T Menos / 1T empate; «necesita ganar → 2T se abre si no va por delante» **a favor** de 2T Más y de ambos marcan. El mercado ya paga 1T con λ 1,18 y 2T con λ 1,54 (2T = 57 % de los goles esperados). Efecto sobre goles totales: neutro. Ambas son reglas de tipsters sin resultados verificados. |
| 3 | Bajas y once | Probable (NO oficial): Palmeiras 3-4-2-1 (J. López de punta, Arias y Sosa detrás), duda Piquerez; Toluca 5-3-2, baja Iván López (Sofascore, sin detalle de posición). Vitor Roque y Felipe Anderson no figuran en el once probable. | Sin dato suficiente: no se sabe qué puesto ocupa Piquerez/López. Un once más cerrado (Roque y Anderson en banca) apoya Palmeiras Menos 1,5 y total Menos; si el oficial los trae, esa lectura se invierte. Releer a las 11:00. |
| 4 | Alertas del modelo | `alertas: []`, `historial_vs_mercado: {}` (sin historial para medir). El modelo tomó λ del mercado del 8-dic (p_simulación ≈ p_mercado en todas las líneas, ±1–2 pts). Desde entonces el 1X2 se movió: Palmeiras 2,12 → 1,91 (p justa 45,5 % → 49,9 %); X 3,50 → 3,55; Toluca 3,40 → 4,10 (27,7 % → 23,2 %). | **No hay alerta, pero el modelo no aporta evidencia independiente** (es el mercado reajustado) y sus p de 1X2 están desfasadas 4–5 pts. NO se usa como argumento a favor de ninguna línea. Totales casi no se movieron (Más 2,5: 1,88/1,93 → 1,90/1,91). Para resultado, la referencia es el mercado de las 09:55. |
| 5 | Ambos marcan | Sí @1,75: Palmeiras 6/10 y Toluca 6/10 (no cumple); directos: sin (0 en ficha). Cada uno marca en 8/10 y su rival encaja ≥1 en 7/10 y 8/10, pero juntos solo 6/10. Equipo que no deja el arco en cero: Palmeiras encaja en 7/10, Toluca en 8/10. Modelo (8-dic) 54,2 % frente a 53,6 % del mercado. | **Sin cumplir** (6 de 10 no cumple). A favor: ninguno decisivo; en contra: 5-3-2 de Toluca y partido decisivo tienden a cerrar. Sí 1T @4,10 (22,8 %), solo mercado. |
| 6 | Resultado / doble oportunidad | Palmeiras ganó 4/10, no perdió 7/10; Toluca ganó 3/10, no perdió 8/10. 1 @1,91: 4/10 y Toluca perdió 2/10 (no cumple). X2 @1,93: Palmeiras no ganó 6/10 · Toluca no perdió 8/10 (no cumple: Palmeiras 6). 1X @1,26 y 12 @1,29: cumplen (7 y 7 / 7 y 5; 12 no, Toluca empata 5/10) pero la cuota es < 1,50. Directos: ninguno. | Ninguna pata de resultado con cuota ≥ 1,50 cumple. 1X (76,8 % sin margen, 7 de 10 en ambos) es la única que respalda un favorito, pero a 1,26 no sirve de pata BB. |
| 7 | Descanso/final y 1T/2T | Betano ofrece 1T (total, por equipo, resultado, ambos marcan, marcador), 2T (total y por equipo) y descanso/final con y sin doble oportunidad. **No hay estadística de goles por tiempo**: solo modelo (que usa el mismo mercado) y mercado, sin regularidad. | **Sin dato de regularidad.** 1T: empate 42,7 % sin margen (2,15) es el resultado más probable del 1T (con 8-dic, modelo 44,4 %). Descanso/final: «Empate/Palmeiras» 4,75 (17,6 %), «Palmeiras/Palmeiras» 2,95 (28,3 %): margen del mercado 19,7 % (≈ −16,5 % de EV plano): el más caro. |
| 8 | Hándicap | El catálogo BB (09:55) trae «Hándicap» vacío; el Betano del 8-dic tenía el europeo (−3 … +3) y asiáticos. | Sin cuota fresca ni bloque para BB: no se analiza. |

## Directos
`ficha.h2h` no existe: **sin directos** (n 0).

## Líneas de Betano (todas; cuota fresca 09:55)
*p modelo*: simulación del 8-dic ~21:18 (la cuota de esa hora, no la actual), tomada del informe del modelo. «Sin dato» = Betano la ofrece pero la ficha no la mide (porque es un mercado por tiempo o combinado). «Cumple» = ≥ 7 de 10 en AMBOS. Colchón: Más = esperado − línea; Menos = línea − esperado. EV = p modelo × cuota − 1 (informativo; el modelo está desfasado en 1X2).

### Goles totales (esperado 2,70)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Goles total Más 0.5 | 1.07 | 89.4 | 93.7 | +0.3% | 2.70 | +2.20 | 9/10 · 10/10 | SÍ | NO (<1,50) |
| Goles total Menos 0.5 | 9.00 | 10.6 | 6.3 | -43.3% | 2.70 | -2.20 | 1/10 · 0/10 | no | sí |
| Goles total Más 1.5 | 1.30 | 73.2 | 74.2 | -3.5% | 2.70 | +1.20 | 7/10 · 10/10 | SÍ | NO (<1,50) |
| Goles total Menos 1.5 | 3.55 | 26.8 | 25.8 | -8.4% | 2.70 | -1.20 | 3/10 · 0/10 | no | sí |
| Goles total Más 2.5 | 1.90 | 50.1 | 49.9 | -5.2% | 2.70 | +0.20 | 5/10 · 5/10 | no | sí |
| Goles total Menos 2.5 | 1.91 | 49.9 | 50.1 | -4.3% | 2.70 | -0.20 | 5/10 · 5/10 | no | sí |
| Goles total Más 3.5 | 3.20 | 29.8 | 27.4 | -12.2% | 2.70 | -0.80 | 1/10 · 4/10 | no | sí |
| Goles total Menos 3.5 | 1.36 | 70.2 | 72.6 | -1.3% | 2.70 | +0.80 | 9/10 · 6/10 | no | NO (<1,50) |
| Goles total Más 4.5 | 5.90 | 16.2 | 13.2 | -22.4% | 2.70 | -1.80 | 1/10 · 0/10 | no | sí |
| Goles total Menos 4.5 | 1.14 | 83.8 | 86.8 | -1.0% | 2.70 | +1.80 | 9/10 · 10/10 | SÍ | NO (<1,50) |
| Goles total Más 5.5 | 10.50 | 9.1 | 5.2 | -45.1% | 2.70 | -2.80 | 1/10 · 0/10 | no | sí |
| Goles total Menos 5.5 | 1.05 | 90.9 | 94.8 | -0.5% | 2.70 | +2.80 | 9/10 · 10/10 | SÍ | NO (<1,50) |
| Goles total Más 6.5 | 15.50 | 6.1 | - | - | 2.70 | -3.80 | 1/10 · 0/10 | no | sí |
| Goles total Menos 6.5 | 1.01 | 93.9 | - | - | 2.70 | +3.80 | 9/10 · 10/10 | SÍ | NO (<1,50) |

### Goles de Palmeiras (esperado 1,35; Palmeiras = col. izquierda de X de 10, Toluca concede = derecha)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Palmeiras Más 0.5 | 1.20 | 78.0 | 79.4 | -4.8% | 1.35 | +0.85 | 8/10 · 8/10 | SÍ | NO (<1,50) |
| Palmeiras Menos 0.5 | 4.25 | 22.0 | 20.6 | -12.3% | 1.35 | -0.85 | 2/10 · 2/10 | no | sí |
| Palmeiras Más 1.5 | 1.91 | 48.9 | 45.4 | -13.3% | 1.35 | -0.15 | 2/10 · 5/10 | no | sí |
| Palmeiras Menos 1.5 | 1.83 | 51.1 | 54.6 | -0.0% | 1.35 | +0.15 | 8/10 · 5/10 | no | sí |
| Palmeiras Más 2.5 | 3.70 | 25.3 | 18.9 | -30.0% | 1.35 | -1.15 | 1/10 · 0/10 | no | sí |
| Palmeiras Menos 2.5 | 1.25 | 74.7 | 81.1 | +1.3% | 1.35 | +1.15 | 9/10 · 10/10 | SÍ | NO (<1,50) |
| Palmeiras Más 3.5 | 7.40 | 12.6 | 6.2 | -54.2% | 1.35 | -2.15 | 1/10 · 0/10 | no | sí |
| Palmeiras Menos 3.5 | 1.07 | 87.4 | 93.8 | +0.4% | 1.35 | +2.15 | 9/10 · 10/10 | SÍ | NO (<1,50) |
| Palmeiras Más 4.5 | 11.50 | 8.1 | - | - | 1.35 | -3.15 | 1/10 · 0/10 | no | sí |
| Palmeiras Menos 4.5 | 1.01 | 91.9 | - | - | 1.35 | +3.15 | 9/10 · 10/10 | SÍ | NO (<1,50) |

### Goles de Toluca (esperado 1,35; izquierda = lo que concede Palmeiras, derecha = lo que marca Toluca)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Toluca Más 0.5 | 1.47 | 63.6 | 68.6 | +0.8% | 1.35 | +0.85 | 7/10 · 8/10 | SÍ | NO (<1,50) |
| Toluca Menos 0.5 | 2.57 | 36.4 | 31.4 | -19.2% | 1.35 | -0.85 | 3/10 · 2/10 | no | sí |
| Toluca Más 1.5 | 3.10 | 30.2 | 31.8 | -1.4% | 1.35 | -0.15 | 3/10 · 6/10 | no | sí |
| Toluca Menos 1.5 | 1.34 | 69.8 | 68.2 | -8.6% | 1.35 | +0.15 | 7/10 · 4/10 | no | NO (<1,50) |
| Toluca Más 2.5 | 7.20 | 12.9 | 11.0 | -21.1% | 1.35 | -1.15 | 1/10 · 1/10 | no | sí |
| Toluca Menos 2.5 | 1.07 | 87.1 | 89.0 | -4.7% | 1.35 | +1.15 | 9/10 · 9/10 | SÍ | NO (<1,50) |
| Toluca Más 3.5 | 12.00 | 7.8 | - | - | 1.35 | -2.15 | 0/10 · 1/10 | no | sí |
| Toluca Menos 3.5 | 1.01 | 92.2 | - | - | 1.35 | +2.15 | 10/10 · 9/10 | SÍ | NO (<1,50) |

### 1.er tiempo (sin estadística por tiempo: solo mercado y modelo)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| 1T total Más 0.5 | 1.42 | 66.7 | 67.7 | -3.9% | - | - | sin dato | n/d | NO (<1,50) |
| 1T total Menos 0.5 | 2.85 | 33.3 | 32.3 | -7.9% | - | - | sin dato | n/d | sí |
| 1T total Más 1.5 | 2.75 | 34.4 | 32.2 | -11.5% | - | - | sin dato | n/d | sí |
| 1T total Menos 1.5 | 1.44 | 65.6 | 67.8 | -2.4% | - | - | sin dato | n/d | NO (<1,50) |
| 1T total Más 2.5 | 6.30 | 15.0 | 10.9 | -31.2% | - | - | sin dato | n/d | sí |
| 1T total Menos 2.5 | 1.11 | 85.0 | 89.1 | -1.1% | - | - | sin dato | n/d | NO (<1,50) |
| 1T total Más 3.5 | 12.00 | 7.9 | - | - | - | - | sin dato | n/d | sí |
| 1T total Menos 3.5 | 1.02 | 92.1 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 1T Palmeiras Más 0.5 | 1.82 | 51.5 | - | - | - | - | sin dato | n/d | sí |
| 1T Palmeiras Menos 0.5 | 1.93 | 48.5 | - | - | - | - | sin dato | n/d | sí |
| 1T Palmeiras Más 1.5 | 4.80 | 19.5 | - | - | - | - | sin dato | n/d | sí |
| 1T Palmeiras Menos 1.5 | 1.16 | 80.5 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 1T Palmeiras Más 2.5 | 10.50 | 8.9 | - | - | - | - | sin dato | n/d | sí |
| 1T Palmeiras Menos 2.5 | 1.02 | 91.1 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 1T Toluca Más 0.5 | 2.47 | 37.8 | - | - | - | - | sin dato | n/d | sí |
| 1T Toluca Menos 0.5 | 1.50 | 62.2 | - | - | - | - | sin dato | n/d | sí |
| 1T Toluca Más 1.5 | 7.80 | 12.0 | - | - | - | - | sin dato | n/d | sí |
| 1T Toluca Menos 1.5 | 1.06 | 88.0 | - | - | - | - | sin dato | n/d | NO (<1,50) |

### 2.º tiempo (ídem)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| 2T total Más 0.5 | 1.25 | 75.5 | 78.7 | -1.6% | - | - | sin dato | n/d | NO (<1,50) |
| 2T total Menos 0.5 | 3.85 | 24.5 | 21.3 | -17.9% | - | - | sin dato | n/d | sí |
| 2T total Más 1.5 | 2.07 | 45.4 | 44.8 | -7.3% | - | - | sin dato | n/d | sí |
| 2T total Menos 1.5 | 1.72 | 54.6 | 55.2 | -5.0% | - | - | sin dato | n/d | sí |
| 2T total Más 2.5 | 4.25 | 22.2 | 19.2 | -18.4% | - | - | sin dato | n/d | sí |
| 2T total Menos 2.5 | 1.21 | 77.8 | 80.8 | -2.2% | - | - | sin dato | n/d | NO (<1,50) |
| 2T Palmeiras Más 0.5 | 1.57 | 59.6 | - | - | - | - | sin dato | n/d | sí |
| 2T Palmeiras Menos 0.5 | 2.32 | 40.4 | - | - | - | - | sin dato | n/d | sí |
| 2T Palmeiras Más 1.5 | 3.55 | 26.3 | - | - | - | - | sin dato | n/d | sí |
| 2T Palmeiras Menos 1.5 | 1.27 | 73.7 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 2T Palmeiras Más 2.5 | 8.25 | 11.3 | - | - | - | - | sin dato | n/d | sí |
| 2T Palmeiras Menos 2.5 | 1.05 | 88.7 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 2T Toluca Más 0.5 | 2.05 | 45.6 | - | - | - | - | sin dato | n/d | sí |
| 2T Toluca Menos 0.5 | 1.72 | 54.4 | - | - | - | - | sin dato | n/d | sí |
| 2T Toluca Más 1.5 | 5.90 | 15.8 | - | - | - | - | sin dato | n/d | sí |
| 2T Toluca Menos 1.5 | 1.11 | 84.2 | - | - | - | - | sin dato | n/d | NO (<1,50) |
| 2T Toluca Más 2.5 | 12.00 | 7.8 | - | - | - | - | sin dato | n/d | sí |
| 2T Toluca Menos 2.5 | 1.01 | 92.2 | - | - | - | - | sin dato | n/d | NO (<1,50) |

### Resultado, doble oportunidad, ambos marcan, resultado 1T
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| 1 Palmeiras | 1.91 | 49.9 | 46.5 | -11.2% |  |  | 4/10 · 2/10 | no | sí |
| X | 3.55 | 26.8 | 25.2 | -10.6% |  |  | 3/10 · 5/10 | no | sí |
| 2 Toluca | 4.10 | 23.2 | 28.3 | +16.0% |  |  | 3/10 · 3/10 | no | sí |
| DC Palmeiras SP o Empate | 1.26 | 76.8 | 71.7 | -9.7% | - | - | sin dato | n/d | NO (<1,50) |
| DC Deportivo Toluca FC o Empate | 1.93 | 50.1 | 53.5 | +3.2% |  |  | 6/10 · 8/10 | no | sí |
| DC Palmeiras SP o Deportivo Toluca FC | 1.29 | 73.2 | 74.8 | -3.5% | - | - | sin dato | n/d | NO (<1,50) |
| BTTS Si | 1.75 | 53.6 | 54.2 | -5.2% |  |  | 6/10 · 6/10 | no | sí |
| BTTS No | 2.02 | 46.4 | 45.8 | -7.5% |  |  | 4/10 · 4/10 | no | sí |
| 1T resultado Palmeiras SP | 2.50 | 36.7 | 33.1 | -17.2% | - | - | sin dato | n/d | sí |
| 1T resultado Empate | 2.15 | 42.7 | 44.4 | -4.6% | - | - | sin dato | n/d | sí |
| 1T resultado Deportivo Toluca FC | 4.45 | 20.6 | 22.5 | +0.1% | - | - | sin dato | n/d | sí |
| 1T BTTS Si | 4.10 | 22.8 | - | - | - | - | sin dato | n/d | sí |
| 1T BTTS No | 1.21 | 77.2 | - | - | - | - | sin dato | n/d | NO (<1,50) |

### Descanso/final (sin estadística por tiempo; margen del mercado 19,7 %)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| HT/FT Palmeiras SP / Palmeiras SP | 2.95 | 28.3 | 26.4 | -22.3% | - | - | sin dato | n/d | sí |
| HT/FT Palmeiras SP / Empate | 14.50 | 5.8 | 5.1 | -26.2% | - | - | sin dato | n/d | sí |
| HT/FT Palmeiras SP / Deportivo Toluca FC | 45.00 | 1.9 | 1.8 | -19.0% | - | - | sin dato | n/d | sí |
| HT/FT Empate / Palmeiras SP | 4.75 | 17.6 | 17.4 | -17.2% | - | - | sin dato | n/d | sí |
| HT/FT Empate / Empate | 5.20 | 16.1 | 15.4 | -19.9% | - | - | sin dato | n/d | sí |
| HT/FT Empate / Deportivo Toluca FC | 8.75 | 9.5 | 11.5 | +0.6% | - | - | sin dato | n/d | sí |
| HT/FT Deportivo Toluca FC / Palmeiras SP | 26.00 | 3.2 | 2.7 | -28.8% | - | - | sin dato | n/d | sí |
| HT/FT Deportivo Toluca FC / Empate | 15.00 | 5.6 | 4.8 | -28.3% | - | - | sin dato | n/d | sí |
| HT/FT Deportivo Toluca FC / Deportivo Toluca FC | 6.90 | 12.1 | 14.9 | +2.8% | - | - | sin dato | n/d | sí |

### Resultado + Más/Menos y resultado + ambos marcan (solo mercado; sin modelo ni regularidad; margen 15–17 %)
| Selección | Cuota 09:55 | p mercado (sin margen) | p modelo* | EV con p modelo | Esperado | Colchón | Palm · Toluca (X de 10) | Cumple | Patas BB (≥1,50) |
|---|---|---|---|---|---|---|---|---|---|
| Res+Goles Palmeiras SP y Más 1.5 | 2.30 | 36.4 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Menos 1.5 | 7.20 | 11.6 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Más 1.5 | 5.20 | 16.1 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Menos 1.5 | 11.25 | 7.4 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Más 1.5 | 4.35 | 19.2 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Menos 1.5 | 9.00 | 9.3 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Más 2.5 | 2.90 | 29.3 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Menos 2.5 | 4.30 | 19.8 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Más 2.5 | 6.50 | 13.1 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Menos 2.5 | 7.90 | 10.8 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Más 2.5 | 11.50 | 7.4 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Menos 2.5 | 4.30 | 19.8 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Más 3.5 | 5.10 | 16.6 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Menos 3.5 | 2.60 | 32.6 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Más 3.5 | 14.00 | 6.1 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Menos 3.5 | 4.85 | 17.5 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Más 3.5 | 11.25 | 7.5 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Menos 3.5 | 4.30 | 19.7 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Más 4.5 | 8.50 | 10.0 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Menos 4.5 | 2.18 | 38.9 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Más 4.5 | 21.00 | 4.0 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Menos 4.5 | 4.25 | 20.0 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Más 4.5 | 50.00 | 1.7 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Menos 4.5 | 3.35 | 25.3 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Más 5.5 | 19.00 | 4.5 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Palmeiras SP y Menos 5.5 | 1.93 | 44.2 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Más 5.5 | 55.00 | 1.6 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Deportivo Toluca FC y Menos 5.5 | 3.80 | 22.4 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Más 5.5 | 45.00 | 1.9 | - | - | - | - | sin dato | n/d | sí |
| Res+Goles Empate y Menos 5.5 | 3.35 | 25.5 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Palmeiras SP / Sí | 3.70 | 22.5 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Palmeiras SP / No | 3.25 | 25.6 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Empate / Sí | 4.35 | 19.1 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Empate / No | 9.00 | 9.3 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Deportivo Toluca FC / Sí | 7.20 | 11.6 | - | - | - | - | sin dato | n/d | sí |
| Res/BTTS Deportivo Toluca FC / No | 7.00 | 11.9 | - | - | - | - | sin dato | n/d | sí |

Ofrecidos también y no tabulados por precio: «Total de goles exacto» (0 @9,00 · 1 @4,80 · 2 @3,60 · 3 @4,05 · 4 @5,70 · 5 @10 · 6 @21 · 7+ @15,5; margen ≈ 19 %), «Total de goles» por rangos (0-2 @1,91 … 2-6 @1,29; no son patas útiles), marcador correcto (35 marcadores), próximo gol (Palmeiras 1,65 · sin goles 9,00 · Toluca 2,55), doble oportunidad descanso/final.


## Contexto a favor / en contra por línea de goles-resultado (solo lo leído)
- **A favor de pocos goles / 1T cerrado:** eliminatoria a partido único, importancia alta; estrategia C del repo (finales/cruces a partido único, una sola muestra, no se dio en la final real, tipster sin verificar); Palmeiras concede solo 0,9 xG y 4,9 remates dentro del área (n 10/7) y Toluca va 5-3-2; Palmeiras 9/10 y Toluca 6/10 con total ≤ 3 (no cumple por Toluca); últimos 3 de Palmeiras: 2,0 goles frente a 2,5 de media.
- **A favor de más goles / ambos marcan / 2T:** las dos «necesitan ganar» (bandera automática); Toluca marcó en 8/10 y anotó 2+ en 6/10 (2-2 tres veces); Toluca concede 1,6 xG; xG de Palmeiras 1,8 > goles reales 1,4 (regresión al alza); el mercado reparte 57 % de los goles al 2T; Mariani: 2 penales en 20 partidos (0,10 por partido), efecto menor.
- **Sin dato / sin leer:** tabla (sin), previa de Flashscore (no hay), once oficial (≈ 11:00), forma de los rivales (la regularidad no está ajustada por nivel del rival: Toluca viene de Liga MX y Concacaf, Palmeiras de Brasil/Libertadores; Toluca no se midió contra rivales de ese nivel), posible rotación o cansancio.

## Patas posibles con cuota ≥ 1,50 y qué respalda cada una (ninguna cumple 7 de 10 en ambos)
| # | Pata | Cuota | p mercado / p modelo* | Datos | Contexto | Lectura |
|---|---|---|---|---|---|---|
| 1 | Toluca 1T Menos 0,5 goles | 1,50 justa | 62,2 % / sin modelo | sin dato por tiempo | a favor: decisivo, 5-3-2; en contra: ninguno leído | Es la más probable, pero sin regularidad y en el piso de cuota (si el cupón la baja a 1,49 deja de ser pata BB). Sin dato: no es «cumple». |
| 2 | Palmeiras Menos 1,5 goles | 1,83 | 51,1 % / 54,6 % | Palmeiras 8/10 · Toluca concede ≤1 5/10 (no cumple); esperado 1,35, colchón +0,15 | a favor: defensa 0,9 xG, 3-4-2-1 sin Roque/Anderson probables; en contra: xG 1,8, necesita ganar | Cerca de moneda al aire; EV ≈ 0 con el modelo y −6,5 % con el mercado. |
| 3 | Ambos marcan Sí | 1,75 | 53,6 % / 54,2 % | 6/10 · 6/10 (no cumple); cada equipo marca en 8/10; conjunto de las patas 2 y 3 (Palmeiras exactamente 1 y Toluca ≥ 1): ≈ 4/10 y 3/10 | a favor: se abre en 2T si hay que ganar; en contra: 5-3-2, decisivo | Compatible con la pata 2 pero solo en marcadores muy estrechos (1-1, 1-2, 1-3). |
Otras con p ≈ 50 %: total Más 2,5 @1,90 y Menos 2,5 @1,91 (5/10 y 5/10, colchón ±0,2), 2T Menos 1,5 @1,72 (54,6 %), 2T Palmeiras Más 0,5 @1,57 (59,6 %, sin dato), Palmeiras Más 1,5 @1,91 (2/10 y 5/10: en contra).
Aviso del precio: 1,50 × 1,83 × 1,75 = 4,80 < 5,00 (y Betano baja el precio BB si las patas se parecen). Cambiar la pata 3 por total Más 2,5 @1,90 daría 5,22 de producto, pero Palmeiras Menos 1,5 + Más 2,5 + ambos marcan solo cabe en 1-2, 1-3, 1-1 + 2 de Toluca (muy estrecho).

## Patas de goles/resultado que SÍ cumplen pero NO sirven para BB
Todas por debajo de 1,50: total Más 1,5 @1,30 (7/10 · 10/10), Toluca Más 0,5 @1,47 (7/10 · 8/10; es la única línea de gol del equipo débil con respaldo), Palmeiras Más 0,5 @1,20 (8/10 · 8/10), Palmeiras/Toluca Menos 2,5 @1,25/1,07, total Menos 4,5 @1,14 y Menos 5,5 @1,05, 1X @1,26 (7/10 · 7/10). Servirían solo en un formato de cuota por pata 1,35–1,50 (`cuota27`): Toluca Más 0,5 (1,47) es la única en ese rango.

## Regla del equipo débil (Toluca)
Fuera: Toluca gana @4,10 (3/10 · Palmeiras perdió 3/10), X2 @1,93 (Palmeiras no ganó 6/10), Toluca Más 1,5 @3,10 (3/10 · 6/10), Toluca Más 0,5 en 1T/2T @2,47/@2,05 (sin dato), Toluca +hándicap (sin catálogo), Toluca/Toluca descanso-final @6,90. El modelo daba +16 % de EV a «Toluca gana» y +3 % a X2, pero eso viene del precio del 8-dic (desfasado) y no cuenta. Se mantiene Toluca Más 0,5 @1,47 solo como referencia (cumple, <1,50).

## Modelo vs mercado (punto 4, resumen)
p_resultado del modelo: Palmeiras 46,6 % · X 25,6 % · Toluca 27,9 %; mercado 09:55 sin margen: 49,9 % · 26,8 % · 23,2 % (margen 4,9 %). Diferencia en Toluca: +4,7 pts, por el movimiento del mercado desde el 8-dic, no por una señal del modelo. Sin alertas, pero el modelo no es independiente del mercado (parte de él) y no se usa como argumento.

## Predicción comprobable para el `guion`
Palmeiras domina el balón sin ser claro (posesión de Palmeiras 50,7 % frente a 58,4 % de Toluca en sus propios partidos: lo dice la ficha, la sede neutral no se midió). Predicciones, con cuota Betano 09:55:
1. Palmeiras anota como máximo 1 gol en los 90 min (Menos 1,5 @1,83; 8 de 10 en su serie).
2. El 1T termina con ≤ 1 gol en total (Menos 1,5 1T @1,44; sin dato por tiempo, cuota ≥ 1,35).
3. Total de goles ≤ 3 (Menos 3,5 @1,36; Palmeiras 9/10, Toluca 6/10).
Se califican con el marcador a 90 min y el 1T (sin prórroga). Si el once oficial trae a Roque y Felipe Anderson, bajar la confianza en 1 y 3.

## Límites
- Cuotas del catálogo del 9-dic 09:55; ficha y modelo con cuotas del 8-dic ~21:18; sin relectura en el cupón (precio BB real `mc-leg` no leído aquí).
- Once probable, no oficial: Piquerez en duda, Iván López baja (sin detalle de posición); lo que cambie el oficial debe reevaluarse.
- Muestra de 10 por equipo (n 7 en xG de Palmeiras), cualquier sede y rival; no está ajustada por nivel del rival; no hay directos; no hay estadística de goles por tiempo (1T/2T solo mercado y modelo); «Cumple» exige 7 de 10 en ambos.
- Las reglas de tipsters (decisivo = 1T cerrado, necesita ganar = 2T abierto) no tienen resultados verificados; el criterio C («final a partido único»), una muestra.
- Las banderas `necesita_ganar` de las dos son automáticas (sin tabla ni previa).
- Las p de modelo son de las cuotas del 8-dic y, en 1X2 y resultado 1T, no sirven para decidir. Margen de Betano: 4,9 % en 1X2, 6,6 % ambos marcan, 5–6 % en totales, 17–20 % en descanso/final y resultado combinado.
