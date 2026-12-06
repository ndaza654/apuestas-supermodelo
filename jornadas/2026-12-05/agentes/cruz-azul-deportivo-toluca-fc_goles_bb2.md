# Cruz Azul – Toluca · goles y resultado, SEGUNDA PASADA con onces oficiales (5-dic, 22:00 Bogotá)

Fuentes: `estrategias/goles_resultado.md`; `bb/contexto_cruz_toluca_2135.md` (ACTUALIZACIÓN 21:36, onces oficiales Sofascore 21:20); `bb/catalogo_cruz_2110.json` (cuotas Betano leídas 21:10, **antes** de los onces: pueden haberse movido); `fichas/ficha_cruz-azul-deportivo-toluca-fc.json` (goles: series de 10 + 10 y 6 directos); `sofascore/cruz-azul-deportivo-toluca-fc.json` (campo `v` = sede; `h2h`); `informes/..._resultado.json` (modelo). Complementa `..._goles_bb.md` (primera pasada, con onces probables).
Límites: no se corrió BB real (`mc-leg`); árbitro no anunciado; `jugadores_sofascore/` está VACÍO (no hay goles por jugador de los últimos 10: no se puede medir cuántos goles de Toluca dependían de Paulinho, Castro, Helinho y Vega; solo se sabe que **los 2 goles de Toluca en la ida los marcaron Paulinho y Castro**); no hay goles por tiempo en la ficha; en el catálogo de las 21:10 NO hay descanso/final ni hándicap (0 selecciones). Poisson independiente = cálculo mío rápido, no el simulador del repo; los λ de Toluca ajustados por bajas (0,85 / 0,70) son **supuestos de sensibilidad míos, no datos**.

## Enfoque de mercados
Pesa el **resultado de Cruz Azul y sus goles** (obligado a ganar, local, favorito, onces con Ibáñez y G. Fernández arriba), no los goles de Toluca. Los mercados de «Toluca marca» pierden respaldo por las 4 bajas de ataque.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`)
| # | Punto | Dato leído → lectura |
|---|---|---|
| 1 | Esperado | Cruz (2,5 a favor + 1,3 que concede Toluca)/... = ficha 1,95; Toluca 1,55; total 3,50 (n 10+10; ficha/Sofascore). Sede: Toluca de VISITANTE 5 partidos, 7 goles (1,4/p), marcó en 4 de 5 y encajó 8 (1,6/p); Cruz de LOCAL solo 3 partidos (2-2, 2-1, 5-0): concedió 3 (1,0/p), encajó en 2 de 3. **n 3 y 5: sin valor estadístico.** → Esperado de Toluca (1,55) **en contra** (se calculó con los atacantes que no están); esperado de Cruz **a favor** de Cruz Más 1,5 (+0,45) |
| 2 | Qué se juega y ritmo | Cruz va 1-2: necesita ganar; Toluca pasa con empate. Decisivo → 1T más cerrado (tipster). → **A favor** de Cruz gana / goles de Cruz en el 2T; **en contra** de 1T con muchos goles y de que Toluca «se suelte» a marcar |
| 3 | Bajas y once | Oficial: Cruz 5-3-2 con Ibáñez + G. Fernández (la primera pasada decía «sin Ibáñez»: queda corregido). Toluca sin Paulinho, N. Castro, Helinho ni Vega (ni en banca); juegan Angulo, J. Díaz, Viñas. → **En contra** de Toluca marca / ambos marcan. Ojo: el 7 de 10 de Toluca (marcó ≥1 en 9 de 10; ambos marcan 7 de 10) se jugó CON esos atacantes: **depende de ellos** |
| 4 | Alertas del modelo | `alertas` = [] pero `fuente_objetivos` = mercado y el modelo no sabe de las bajas ni del global → **sin dato independiente**, no sirve como argumento a favor; su p es la del precio |
| 5 | Ambos marcan | Cruz 7/10, Toluca 7/10, directos 5/6 (cumple en datos históricos). Toluca de visitante 4 de 5 marcó. **A favor** histórico; **en contra** por bajas y porque Cruz, si va ganando, cierra (guion del repo: gol del equipo débil 0 de 5 en BB) |
| 6 | Resultado / DC | Cruz ganó 6/10 (no cumple); Toluca perdió 2/10. Cruz no pierde 8/10; Toluca no pierde 8/10. Directos: Cruz 2, Toluca 1, empates 3 (últimos 6, incl. ida 1-2). → Regularidad **mixta**; contexto (local, obligado, rival sin ataque titular) **a favor**. Sin margen: Cruz 59,8 % · X 22,1 % · T 18,1 % |
| 7 | 1T/2T, descanso/final | Solo modelo y mercado (sin regularidad). Descanso/final no está en Betano hoy |
| 8 | Hándicap | Vacío en el catálogo: sin dato |

**Predicción comprobable para el `guion`:** Cruz Azul gana en los 90 min con **al menos 2 goles propios** (Cruz Más 1,5 @1,52) y Toluca marca **como máximo 1**; total ≤ 3 goles. Falla con empate/derrota o con 1-0.

## ¿Ambos marcan Sí sigue siendo defendible? 
**Menos que antes; ya no como pata base.** (a) Toluca marcó en 9 de 10 y 4 de 5 de visitante, pero los 2 goles de la ida fueron de Paulinho y Castro, ausentes; (b) Cruz sí sigue recibiendo (8 de 10 con ≥1 concedido, directos 5/6 con ambos); (c) mi sensibilidad: con λ Toluca 0,85 → p ≈ 51 % (EV −17 % a 1,62); con 0,70 → ≈ 45 %; solo con el λ de mercado 1,05 → 58 % (EV −5 %). Con 1,62 el equilibrio es 61,7 %: **no alcanza en ningún escenario** que yo pueda calcular. Si el usuario la mantiene, que sea consciente de que su 7 de 10 no descuenta las bajas. Lo que sostiene a Toluca: Angulo/J. Díaz/Viñas siguen, el 5-3-2 de Cruz deja espacios y Toluca puede salir al contragolpe (contexto leído, sin dato numérico).

## Tabla (cuota ≥ 1,30; cuotas 21:10)
p_mod = informe del modelo; p_sens = mi Poisson con Toluca λ 0,85 (Cruz 2,23). EV = p·cuota − 1 (informativo). Cumple = L ≥ 7 y V ≥ 7 de 10.
| Línea | Cuota | sm | p_mod / p_sens | EV (mod / sens) | X de 10 L/V/D | Cumple | Respaldo | Riesgo |
|---|---|---|---|---|---|---|---|---|
| **Cruz Azul gana** | 1,57 | 59,8 % | 63,9 / 68,7 | +0,3 / +7,9 % | 6 / 2 / 2 de 6 (ganó / Toluca perdió) | No | Contexto fuerte (obligado, local, rival sin 4 atacantes); regularidad débil | Empate o 1-0 con gol de Toluca (empate 22 %) |
| **Cruz Más 1,5 goles** | 1,52 | 61,4 % | 65,4 / 65,3 | −0,7 / −0,7 % | 8 / 5 / 3 de 6 | No (V 5) | Contexto + Cruz 8/10; colchón +0,45; **no depende** de los atacantes de Toluca | 1-0 (Cruz con Toluca a cero y sin 2.º gol) |
| **Goles Menos 3,5** | 1,60 | 59,7 % | 59,8 / 62,9 | −4,3 / +0,6 % | 4 / 5 / 3 de 6 | No | Sube con las bajas de Toluca | Colchón 0,0 y 4/10 local: historial dice que se pasa; goleada de Cruz |
| Goles Más 2,5 | 1,57 | 60,7 % | 62,7 / 59,4 | −1,6 / −6,7 % | 9 / 6 / 4 de 6 | No (V 6) | Cruz obligado + colchón +1,0 | Pierde si Toluca no marca y Cruz hace 1-0/2-0 |
| Ambos marcan Sí | 1,62 | 57,8 % | 58,9 / 51,1 | −4,6 / −17,2 % | 7 / 7 / 5 de 6 | Sí (histórico) | Regularidad; cae con las bajas | Ver arriba |
| Cruz gana y Más 1,5 (resultado+goles) | 1,78 | 46,8 % | – / 58,4 | – / +4,0 % | 6 / 2 / 1 de 6 | No | Quita el 1-0 del «Cruz gana» | Sigue siendo 1-0 → pierde con 1 gol total; precio ya incluye correlación (no sumar patas) |
| Menos 4,5 goles (cuota 1,25 < 1,30, solo referencia) | 1,25 | – | – | – | 7 / 9 de 10 (cumple) | Sí | única de goles que cumple | cuota baja |

Otras ≥ 1,30 sin regularidad (solo modelo/mercado): 1T Menos 1,5 @1,62 (sm 58,4 %, modelo 58,3 %), 2T Más 1,5 @1,78 (53,2 %), Cruz 1T Más 0,5 @1,57 (59,6 %), Cruz 2T Más 0,5 @1,38 (67,8 %), 1T Más 0,5 @1,30. Toluca marca (Más 0,5 @1,45; L 8 / V 9 de 10 cumple, pero con atacantes que no están): **sin respaldo hoy**. «Cruz o empate» @1,18 y «Cruz o Toluca» @1,21: bajo 1,30.

## Lectura corta
1. **Cruz gana y Cruz Más 1,5** son las líneas con mejor contexto y que no dependen de que Toluca marque; ninguna cumple el 7 de 10 (6/10 y V 5/10): respaldadas por contexto, no por regularidad. Más 1,5 de Cruz es la más estable ante las bajas (p 65 % en todos los escenarios).
2. **Ambos marcan Sí** debería salir de la base o ir con aviso: su regularidad vino con los atacantes ausentes y el EV es negativo en los escenarios con bajas. **Menos 3,5** gana respaldo con las bajas pero su regularidad histórica es floja (colchón 0,0).
3. Combinación coherente con el contexto (si se arma combo sin boost): Cruz gana + Menos 3,5, o Cruz Más 1,5 + Menos 3,5 (p conjunta mía con Toluca λ 0,85–0,70: Cruz gana + Menos 3,5 ≈ 40–44 %; Cruz Más 1,5 + Menos 3,5 ≈ 30–33 %; producto de cuotas ≈ 2,5, no es precio real): no llega a 3,80 solo con goles; hay que sumar patas de otras familias que cumplan (tiros al arco/remates de Cruz suben, según el contexto).
