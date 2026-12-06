# Cruz Azul – Toluca · goles y resultado para el BB Boost (semifinal de vuelta, 5-dic, 22:00 Bogotá)

Fuentes: `estrategias/goles_resultado.md`; `fichas/ficha_cruz-azul-deportivo-toluca-fc.json` (series de goles de los últimos 10 de cada equipo y 6 directos); `informes/..._resultado.json` (modelo); `bb/catalogo_cruz_2110.json` (Betano, leído 21:10 Bogotá; **todas las cuotas de este archivo son de ese catálogo**); `bb/contexto_cruz_toluca_2135.md`; `notas/` y `contexto/`.
Los «X de 10» de las líneas del catálogo se recalcularon a mano con las series de la ficha (la ficha trae cuotas de la lectura vieja de las 02:55 UTC; las líneas coinciden, las cuotas no). Esperado de la ficha: Cruz 1,95 · Toluca 1,55 · total 3,50.
Límites: onces NO confirmados; árbitro no anunciado; no hay goles por tiempo en la ficha (1T/2T solo modelo y mercado); no se corrió ningún BB real (`mc-leg`) y no se escribió nada fuera de este archivo. La probabilidad conjunta «Poisson» de abajo es mi cálculo rápido con `lambdas_mercado` (2,23 / 1,05), independiente, no es el simulador del repo.

## Enfoque de mercados
Para este partido pesan: goles totales (Más), ambos marcan, victoria de Cruz Azul y goles de Cruz Azul. Los goles por tiempo se leen solo con modelo y contexto. Qué hay en Betano: goles totales 0,5–7,5; goles de cada equipo; 1T total y por equipo; 2T total y por equipo; 1X2; doble oportunidad; resultado 1T; ambos anotan (partido y 1T); resultado + Más/Menos (1,5 a 5,5); resultado + ambos; goles exactos; marcador correcto 1T. **No hay en el catálogo de las 21:10:** descanso/final (el informe viejo lo traía; no usar sin releer) y hándicap de resultado / hándicap 1T (el mercado existe pero con 0 selecciones).

## Qué se juega (de `contexto_cruz_toluca_2135.md`)
Ida: Toluca 2-1. Cruz Azul solo tiene que **ganar los 90 minutos** (cualquier marcador: el global quedaría empatado y pasa por posición; regla de desempate por confirmar). Toluca pasa con empate o victoria. Un gol de Toluca obliga a Cruz a marcar 2. Modelo: primer gol Cruz 68 % / Toluca 28 % / nadie 4 %.

## Lectura de goles-resultado (ficha `estrategias/goles_resultado.md`, punto por punto)

| # | Punto | Dato leído | Lectura |
|---|---|---|---|
| 1 | Esperado de goles por equipo | Cruz (2,5 a favor + 1,4 que concede Toluca)/2 = **1,95**; Toluca (1,8 + 1,3)/2 = **1,55**; total **3,50**. Betano prices 3,29 (Más 2,5 @1,57; Más 3,5 @2,37). n 10 + 10. Fuente ficha/Sofascore | **A favor** de Más 2,5 (+1,0), Cruz Más 1,5 (+0,45) y Toluca Más 0,5 (+1,05); Menos 3,5 sin colchón (0,0) |
| 2 | Qué se juega y ritmo | Decisivo; Cruz obligado a ganar, Toluca con ventaja global. Regla del repo: en decisivos el 1.er tiempo suele ser más cerrado (tipster) | **A favor** de Más goles en el 2T y de «Cruz gana» (tiene que ir); **en contra** de ambos marcan/goles en el 1T y de que el partido sea trabado si Toluca se encierra; el guion del repo dice «ritmo abierto», discutible |
| 3 | Bajas y once | Once probable Sofascore sin confirmar. Cruz: sin Ibáñez (marcó en la ida); duda Amaury García. Toluca: baja Iván López, duda Everardo López, sin Paulinho ni Castro en el once probable. `rotacion` = False | **Sin dato firme**: si el once oficial trae a Ibáñez/Paulinho/Castro, sube el gol; si no, baja. Releer ≈ 1 h antes |
| 4 | Alertas del modelo | `alertas` = []. Pero `fuente_objetivos` = «mercado» en goles, tiros y córners: el modelo parte del precio y su p queda a ±1,5 pts de `p_mercado` en cada línea. El modelo tampoco incluye el global (el guion «favorito gana» no sabe que Cruz debe ganar) | **Sin dato independiente**: no cuenta como argumento a favor de ninguna línea; solo se reporta |
| 5 | Ambos marcan | Cruz: marcaron los dos en 7 de 10; Toluca 7 de 10; directos 5 de 6 (todos menos el 1-0). Toluca marcó ≥1 en 9 de 10; Cruz concedió ≥1 en 8 de 10 | **A favor** (cumple). **En contra:** decisivo → el «sí» llega tarde; si Cruz hace 1-0 o 2-0 temprano y se cierra, cae; y depende de que Toluca (equipo débil de este cruce) marque (lección del repo: gol del débil 0 de 5 en BB) |
| 6 | Resultado / doble oportunidad | Cruz ganó 6 de 10 y Toluca perdió 2 de 10 (Cruz gana: no cumple). Toluca empató 5 de 10 (Empate Cruz 2 de 10). Cruz no pierde 8 de 10, Toluca no pierde 8 de 10. Directos: Cruz 2 ganados, Toluca 1, empates 3 | **Mixto**: Cruz es el que tiene que ganar, local y 2.º de la tabla; pero el rival empata a menudo y el empate lo clasifica. El 1X2 sin margen: Cruz 59,8 % · X 22,1 % · T 18,1 % (modelo 64,8 / 21,1 / 14,1) |
| 7 | Descanso/final y 1T/2T | Sin goles por tiempo en la ficha. Mercado 1T total: Más 0,5 72,6 % sin margen; Menos 1,5 58,4 %. 2T: Más 1,5 53,2 %. 1T resultado: Cruz 44,3 / X 37,4 / T 18,3 | **Solo modelo y mercado, sin regularidad.** Descanso/final no está en Betano hoy |
| 8 | Hándicap | El catálogo de las 21:10 trae el hándicap vacío; no hay líneas asiáticas de goles en BB hoy | **Sin dato** |

**Predicción comprobable para el `guion`:** habrá **3 o más goles en los 90 minutos (Más 2,5 @1,57) con gol de los dos equipos**, y Cruz Azul termina con más goles que Toluca. Se falla con cualquier marcador de menos de 3 goles (1-0, 2-0, 0-0, 1-1…) o con una valla en cero (3-0, 4-0, 0-3…): con Poisson independiente la doble Más 2,5 + ambos marcan sale ≈ 49 %, así que falla ≈ 51 %. Predicción de 1T: máximo 1 gol en el primer tiempo (Menos 1,5 @1,62). Todas con cuota ≥ 1,35.

## Tabla de líneas de goles/resultado (cuotas 21:10)
Convenciones: «sm» = probabilidad implícita sin margen (par o conjunto). «L/V/D» = veces que se dio la línea (Cruz = local, Toluca = visitante, para equipo: Cruz = goles de Cruz y concesiones de Toluca). «D» = 6 directos (marcador con Cruz primero; la orientación coincide con la ida 1-2). Cumple = L ≥ 7 y V ≥ 7. Colchón = esperado − línea (Más) o línea − esperado (Menos).

### Con cuota ≥ 1,50 (aptas para un BB)
| Selección | Cuota | sm | Modelo p | Esperado | Colchón | L / V / D | Cumple |
|---|---|---|---|---|---|---|---|
| Ambos marcan **Sí** | 1,62 | 57,8 % | 58,9 % | – | – | 7 / 7 / 5 de 6 | **Sí** |
| Goles Más 2,5 | 1,57 | 60,7 % | 62,7 % | 3,50 | +1,0 | 9 / 6 / 4 de 6 | No (V 6) |
| Cruz gana (1) | 1,57 | 59,8 % | 63,9 % | – | – | 6 / 2 / 2 de 6 | No |
| Cruz Azul Más 1,5 goles | 1,52 | 61,4 % | 65,4 % | 1,95 | +0,45 | 8 / 5 / 3 de 6 | No (V 5) |
| Goles Menos 3,5 | 1,60 | 59,7 % | 59,8 % | 3,50 | 0,0 | 4 / 5 / 3 de 6 | No |
| Goles Más 3,5 | 2,37 | 40,3 % | 40,2 % | 3,50 | 0,0 | 6 / 5 / 3 de 6 | No |
| Cruz Azul Más 2,5 goles | 2,55 | 36,6 % | 37,3 % | 1,95 | −0,55 | 5 / 1 / 2 de 6 | No |
| Toluca Más 1,5 goles | 3,05 | 30,7 % | 27,6 % | 1,55 | +0,05 | 4 / 7 / 3 de 6 | No |
| Cruz Azul Menos 1,5 | 2,42 | 38,6 % | 34,6 % | 1,95 | −0,45 | 2 / 5 / 3 de 6 | No |
| Goles Menos 2,5 | 2,42 | 39,3 % | 37,3 % | 3,50 | −1,0 | 1 / 4 / 2 de 6 | No |
| Toluca Menos 0,5 (no marca) | 2,62 | 35,6 % | 35,4 % | 1,55 | −1,05 | 2 / 1 / 1 de 6 | No |
| Ambos marcan No | 2,22 | 42,2 % | 41,1 % | – | – | 3 / 3 / 1 de 6 | No |
| 1X2: Empate | 4,25 | 22,1 % | 21,0 % | – | – | 2 / 5 / 3 de 6 | No |
| 1X2: Toluca gana | 5,20 | 18,1 % | 15,2 % | – | – | 2 / 3 / 1 de 6 | No |
| Toluca o empate | 2,42 | 39,6 % | 36,1 % | – | – | 4 / 8 / 4 de 6 | No |
| Cruz Azul y Más 1,5 | 1,78 | 46,8 % | – | – | – | 6 / 2 / 1 de 6 | No |
| Cruz Azul y Más 2,5 | 2,12 | 40,1 % | – | – | – | 6 / 1 / 1 de 6 | No |
| Cruz Azul / ambos Sí | 2,80 | 29,5 % | – | – | – | 4 / 1 / 1 de 6 | No |
| Cruz Azul / ambos No | 2,95 | 28,0 % | – | – | – | – | – |
| 1T Menos 1,5 goles | 1,62 | 58,4 % | 58,3 % | – | – | sin dato por tiempo | – |
| 1T Más 1,5 goles | 2,27 | 41,6 % | 41,7 % | – | – | sin dato | – |
| 2T Más 1,5 goles | 1,78 | 53,2 % | 53,1 % | – | – | sin dato | – |
| 2T Menos 1,5 goles | 2,02 | 46,8 % | 46,9 % | – | – | sin dato | – |
| 2T Más 2,5 goles | 3,30 | 28,6 % | 26,7 % | – | – | sin dato | – |
| Cruz Azul 1T Más 0,5 | 1,57 | 59,6 % | – | – | – | sin dato | – |
| Toluca 1T Más 0,5 | 2,42 | 38,6 % | – | – | – | sin dato | – |
| Cruz Azul 2T Más 0,5 | 1,38 | 67,8 % | – | – | – | sin dato | – |
| 1T resultado: Cruz | 2,07 | 44,3 % | 48,1 % | – | – | sin dato | – |
| 1T resultado: Empate | 2,45 | 37,4 % | 36,5 % | – | – | sin dato | – |
| 1T resultado: Toluca | 5,00 | 18,3 % | 15,4 % | – | – | sin dato | – |
| Ambos marcan 1T Sí | 3,60 | – | – | – | – | sin dato | – |

(La p del modelo de 1T/2T/1X2 viene del informe con cuotas viejas; se pegó por cercanía de cuota y es de uso orientativo. Los mercados de resultado + goles/ambos tienen 17–21 % de margen, mucho más que separar las patas.)

### Con cuota < 1,50 (no sirven como pata de BB; se muestran completas)
| Selección | Cuota | sm | L / V / D | Cumple |
|---|---|---|---|---|
| Goles Más 0,5 | 1,04 | – | 10 / 10 / 6 de 6 | Sí |
| Goles Más 1,5 | 1,19 | 80,1 % | 9 / 10 / 5 de 6 | Sí |
| Goles Menos 4,5 | 1,25 | 76,4 % | 7 / 9 / 5 de 6 | **Sí** |
| Goles Menos 5,5 | 1,10 | 86,7 % | 9 / 10 / 5 de 6 | Sí |
| Cruz Más 0,5 | 1,11 | 84,4 % | 9 / 8 / 6 de 6 | Sí |
| Cruz Menos 2,5 | 1,47 | 63,4 % | 5 / 9 / 4 de 6 | No |
| Cruz Menos 3,5 | 1,16 | 80,4 % | 8 / 10 / 6 de 6 | Sí |
| Toluca Más 0,5 (marca) | 1,45 | 64,4 % | 8 / 9 / 5 de 6 | Sí |
| Toluca Menos 1,5 | 1,35 | 69,3 % | 6 / 3 / 3 de 6 | No |
| Toluca Menos 2,5 | 1,08 | 86,6 % | 9 / 9 / 5 de 6 | Sí |
| Cruz o empate (1X) | 1,18 | 81,2 % | 8 / 7 / 5 de 6 | Sí |
| Cruz o Toluca (12) | 1,21 | 79,2 % | 8 / 5 / 3 de 6 | No (V 5) |
| 1T Más 0,5 goles | 1,30 | 72,6 % | sin dato | – |
| 1T Menos 2,5 goles | 1,17 | 80,4 % | sin dato | – |
| 2T Más 0,5 goles | 1,17 | 80,4 % | sin dato | – |
| Cruz Azul 1T Menos 1,5 | 1,27 | 73,7 % | sin dato | – |
| Ambos marcan 1T No | 1,26 | – | sin dato | – |

## Combinaciones de dos y tres patas (X de 10 «conjunto» = todas a la vez; p Poisson independiente, solo para tener un orden)
| Patas | Producto cuotas | L / V / D | p Poisson | Nota |
|---|---|---|---|---|
| Más 2,5 + Ambos Sí | 2,54 | 7 / 5 / 4 de 6 | 49 % | La más fácil de los pares; Toluca 5 de 10 no llega a 7 |
| Cruz Más 1,5 + Más 2,5 | 2,39 | 8 / 4 / 3 | 56 % | Casi la misma pata dos veces: Betano la abarata |
| Cruz gana + Más 2,5 | 2,46 | 6 / 1 / 1 | 46 % | Visitante 1 de 10: Toluca casi nunca pierde con goles |
| Cruz gana + Ambos Sí | 2,54 | 4 / 1 / 1 | 33 % | Difícil por conjunto |
| Cruz gana + Más 2,5 + Ambos Sí | 3,99 | 4 / 1 / 1 | 33 % | Producto < 5,00 y el precio real será menor |
| Cruz gana + Menos 3,5 | 2,51 | 2 / 1 / 1 | 35 % | Descartada por conjunto |

## Contexto de guion (qué pasa según cómo empiece)
- **Cruz se adelanta temprano (≈ 47 % de goles tempranos del favorito según el modelo):** Toluca queda a un gol de quedar eliminado; debe salir. Se abre el partido: favorece Más 2,5 y ambos marcan; Cruz gana sube. Riesgo: 1-0 o 2-0 sin respuesta de Toluca (≈ 18 % de los marcadores) y el partido muere.
- **Toluca marca primero (≈ 28 %):** Cruz necesita 2 goles; partido abierto con ambos marcando ya hecho y Más 2,5 casi seguro; pero «Cruz gana» baja a ≈ 50 % (Poisson).
- **0-0 al descanso (≈ 27 % de 1T sin goles):** Cruz presiona en el 2T con Toluca replegado: 2T Más 1,5 y Más 2,5 siguen vivos, pero ambos marcan depende de un contragolpe.
- **Lo que mata varias patas a la vez:** un 1-0 (o 2-0) de Cruz con Toluca sin tiros: se caen Más 2,5 y ambos marcan, se da Cruz gana. Y el empate 1-1 o 0-0 tumba «Cruz gana» pero no Más/ambos. Por eso Cruz gana + Más 2,5 + ambos marcan no es «tres patas distintas».

## Lecciones del repo aplicadas
- Fuera patas de gol/resultado del débil: Toluca marca (@1,45), Toluca o empate (@2,42), 1T Toluca. **Ambos marcan Sí** depende de que Toluca marque: se muestra y se rankea, pero con ese riesgo (Toluca no es un equipo flojo: marcó en 9 de 10, empata 5 de 10, es 5.º y va por delante; no es el mismo caso que Once Caldas o Bucaramanga, pero la pata cae si se cierra).
- Máximo una pata de cada familia correlacionada; no repetir «Cruz gana» + «Cruz Más 1,5» + «Más 2,5» (tres versiones de la misma historia).
- Contexto = regularidad: Cruz gana tiene contexto fuerte (obligado, local, 2.º) y regularidad débil (6 de 10 y 2 de 10); no se llama «floja», se dice qué la respalda.
- Si menos de 2 de 3 patas cumplen el 7 de 10 el combo queda «no recomendado» por la regla del 25-nov: con goles/resultado solo Ambos Sí cumple en este partido (más Menos 4,5 y varias de cuota baja). Eso lo decide quien arme el combo completo.

## Las 5 mejores líneas (goles/resultado) para el BB
1. **Ambos marcan Sí @1,62** · 7 y 7 de 10, directos 5 de 6, cumple · respalda regularidad + algo de contexto (los dos necesitan gol) · p modelo 58,9 % (sm 57,8 %) · EV −4,6 % · riesgo: 1-0/2-0 temprano o Toluca encerrado (lección del débil).
2. **Goles Más 2,5 @1,57** · 9 / 6 de 10 (no cumple por Toluca), directos 4 de 6, colchón +1,0 · respalda regularidad (Cruz) + contexto (global obliga) · p 62,7 % (sm 60,7 %) · EV −1,6 % · riesgo: 1T cerrado y 1-0/2-0.
3. **Cruz Azul gana @1,57** · 6 / 2 de 10, directos 2 de 6, no cumple · respalda solo contexto (obligado, local, 2.º de la tabla) · p modelo 63,9 % pero sm 59,8 % (diferencia de 4 pts por cómo se quita el margen; el modelo parte del precio) · EV ≈ 0 a −6 % · riesgo: Toluca empata 5 de 10 y el empate lo clasifica; se cae con 1-1 o 0-0.
4. **Cruz Azul Más 1,5 goles @1,52** · 8 / 5 de 10, directos 3 de 6, colchón +0,45 · respalda regularidad de Cruz + contexto (debe marcar) · p 65,4 % (sm 61,4 %) · riesgo: Toluca concede ≥2 solo en 5 de 10; muy parecida a Más 2,5 y Cruz gana si se combinan.
5. **Goles 1T Menos 1,5 @1,62** · sin regularidad (solo modelo/mercado: 58,3 % / 58,4 %) · respalda contexto («decisivo: 1T cerrado», tipster sin verificar) y encaja con Más 2,5 (los goles caen en el 2T) · EV −5,6 % · riesgo: Cruz abre rápido y el partido se rompe en 1T (el modelo da 47 % de gol temprano del favorito). Alternativa: **2T Más 1,5 @1,78** (53 %, sin dato por tiempo).
Menos 3,5 @1,60 (59,7 %, colchón 0,0, 4 y 5 de 10) queda fuera del top porque no tiene ni regularidad ni colchón.

## Cómo se arma con esto (sin precio real todavía)
- Mi aporte natural al BB: **Más 2,5 + Ambos Sí** (producto 2,54; conjunto 7/5/4 de 6) y, como tercera pata, una de otra familia (córners, tiros al arco, tarjetas) con cuota ≥ 2,0 para que el producto pase de 5,00. Con solo goles/resultado no se llega a 5,00 sin repetir la misma pata (Cruz gana + Más 2,5 + Ambos Sí = 3,99). Betano bajará el precio del BB cuando las patas se parecen: **hay que leer `mc-leg`** antes de decir «cumple».
- En la ficha, fuera de mi mercado, pero de apoyo: Toluca tiros al arco Más 3,5 (9 y 9 de 10) y Toluca remates Más 10,5/11,5 cumplen; los revisarían los agentes de remates/tiros.
- «Cruz gana» solo si el contexto leído del once oficial refuerza (Ibáñez y Cruz completo); si no, Más 2,5 y ambos marcan ya cubren el guion de «partido abierto» sin depender del 1X2.

## Pendiente / límites
- Onces oficiales (≈ 21:00) y árbitro sin confirmar; releer cuotas y precio BB real.
- Regla de desempate de la liguilla por confirmar (si el empate global no clasifica a Cruz, el guion cambia: necesitaría 2+ goles de ventaja).
- n = 10 y 6; criterios de tipsters sin resultados verificados; el modelo parte del precio y no añade información independiente.
