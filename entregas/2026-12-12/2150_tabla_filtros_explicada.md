# Tabla explicada de la auditoría de filtros (12-dic, 21:50 Bogotá)

Mismos datos y límites de `entregas/2026-12-12/2145_auditoria_filtros_antes_despues.md` (líneas jugables calificadas hasta el 12-dic; stake plano; cifras en la muestra, no prueban ventaja futura).

**Cómo leer:** «Antes» = 12-nov → 7-dic; «Después» = 8 → 12-dic. **Acierto** = % de líneas que se dieron; **Precio** = % que decían las cuotas (1/cuota); **ROI** = ganancia por cada peso apostado si juegas 1 unidad a cada línea que pasa el filtro. Un filtro tiene ventaja solo si el acierto supera al precio de forma estable.

## 1. Los filtros del dashboard
| Filtro | Qué exige | Antes (n · acierto vs precio · ROI) | Después | Estado |
|---|---|---|---|---|
| Prueba v1 | cuota 1,80–2,00; ≥7 de 10 en ambos equipos (o en el jugador, titular); colchón ≥10 % | 396 · 59,6 % vs 53,1 % · +12,4 % | 159 · 46,5 % vs 53,1 % · −12,6 % | cayó |
| v1 solo equipo | igual, solo líneas de equipo | 336 · 61,3 % vs 53,2 % · +15,7 % | 121 · 47,9 % vs 53,2 % · −10,3 % | cayó |
| v1 solo jugadores | igual, solo líneas de jugador | 60 · 50,0 % vs 52,7 % · −5,5 % | 38 · 42,1 % vs 52,8 % · −19,9 % | mal desde el inicio |
| Tu estrategia | cuota 1,40–2,20; ≥7 de 10; colchón >0 | 3.788 · 62,1 % vs 63,2 % · −1,6 % | 1.245 · 60,1 % vs 62,8 % · −4,3 % | bajó 3 pts |
| Estricta | cuota 1,50–2,20; ≥8 de 10; colchón ≥10 % | 700 · 58,0 % vs 60,5 % · −4,3 % | 254 · 55,9 % vs 59,8 % · −6,4 % | bajó poco |
| Solo regularidad | cuota 1,40–2,20; ≥7 de 10, sin colchón | 3.909 · 62,2 % vs 63,2 % · −1,5 % | 1.278 · 60,1 % vs 62,8 % · −4,3 % | igual que «Tu estrategia» |
| Colchón sin regularidad | cuota 1,40–2,20; ≥5 de 10 en alguno; colchón ≥10 % | 12.749 · 56,7 % vs 61,6 % · −8,0 % | 4.187 · 54,6 % vs 61,3 % · −11,1 % | peor |
| Protección | cuota 1,20–1,50; ≥8 de 10; colchón >0 | 3.607 · 74,2 % vs 77,3 % · −4,1 % | 1.128 · 70,7 % vs 77,2 % · −8,6 % | cayó |
| Sin filtro (base) | cuota 1,80–2,00, sin exigir nada | 12.387 · 42,0 % vs 52,8 % · −20,4 % | 4.292 · 39,0 % vs 52,8 % · −26,2 % | muy negativo |

Glosario: **≥7 de 10** = en 7 o más de los últimos 10 partidos del equipo se cumplió esa línea; **colchón** = cuánto supera lo esperado a la línea, en % de la línea; **cuota 1,80–2,00** = precio de la línea en Betano.

## 2. Por mercado dentro de «Tu estrategia»
| Mercado y lado | Qué es | Antes | Después | Estado |
|---|---|---|---|---|
| Tiros al arco Más | el equipo hace más de X tiros al arco | −3,5 % (241) | +8,7 % (66) | subió |
| Jugador remates Más | el jugador remata 1+/2+… | −12,5 % (190) | +1,5 % (117) | subió |
| Saques de meta Menos | menos de X saques de meta | +9,1 % (103) | +26,0 % (23) | subió, pocas líneas |
| Tarjetas Menos | menos de X puntos de tarjeta | +14,4 % (192) | +4,6 % (55) | positivo, menor |
| Remates Más | el equipo remata más de X | +7,5 % (355) | +2,8 % (95) | cerca de cero |
| Córners Más | más de X córners | +1,9 % (279) | −2,7 % (71) | plano |
| Goles Más / Menos | más o menos de X goles | −0,8 % / −1,9 % | −3,5 % / −5,0 % | plano |
| Tarjetas Más | más de X puntos de tarjeta | +6,6 % (174) | −13,2 % (57) | cayó |
| Fueras de juego Menos | menos de X fueras de juego | +20,7 % (102) | −33,0 % (20) | cayó fuerte |
| Córners Menos | menos de X córners | −9,2 % (244) | −9,8 % (64) | negativo siempre |
| Jugador faltas Más | el jugador comete 1+/2+ faltas | −14,0 % (81) | −27,5 % (59) | negativo claro |
| Jugador tiros al arco Más | el jugador tira al arco 1+/2+ | −25,3 % (96) | −18,1 % (57) | negativo |
| Jugador atajadas Más | el portero ataja X+ | −11,5 % (45) | −23,2 % (25) | negativo |

## 3. Posibles filtros nuevos (cuota baja, 1,40–1,60 o 1,50–1,80)
Dieron ROI positivo en los dos periodos, pero con intervalos que cruzan cero (pueden ser azar):
| Filtro | Qué exige | Antes | Después |
|---|---|---|---|
| Tiros al arco Menos | cuota 1,40–1,60 · ≥8 de 10 | +7,2 % (66) | +9,5 % (30) |
| Tiros al arco Más | cuota 1,40–1,60 · ≥7 de 10 | +3,6 % (152) | +6,2 % (44) |
| Jugador remates Más | cuota 1,40–1,60 · ≥8 de 10 | +7,8 % (38) | +4,9 % (33) |
| Tarjetas Menos | cuota 1,40–1,60 · ≥7 de 10 | +6,8 % (118) | +3,8 % (37) |
| Remates Más | cuota 1,50–1,80 · ≥7 de 10 | +4,6 % (178) | +2,3 % (53) |
| Goles Menos | cuota 1,40–1,60 · ≥7 de 10 | +4,2 % (231) | +0,2 % (53) |

**Conclusión:** ningún filtro supera al precio con el intervalo por encima de cero; la Prueba v1 hacia adelante (desde el 6-dic) lleva 188 líneas en 99 partidos con −6,4 % y todavía no basta para decidir (el criterio pedía 150 partidos).
