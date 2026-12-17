# Tarjetas para el BB Boost · Panathinaikos - Brighton & Hove Albion (Conference League, 17-dic-2026 15:00 Bogotá)

_Agente `tarjetas` · lee `estrategias/tarjetas_faltas.md`, ficha, contexto, notas, árbitro, `onces_oficiales_1400.md` · cuotas de `registro/lineas.csv` (lectura 18:31Z) · solo medias._

**Límites:** Betano cuenta en puntos (amarilla 1, roja 2); la serie de la ficha (Sofascore/Flashscore, contraste 313/318 cifras iguales) solo trae amarillas, por debajo de los puntos reales si hubo rojas (ayuda a los «Más», amenaza a los «Menos»). Sin estadística por tiempo: las líneas de 1T no tienen X de 10 ni esperado. Del árbitro solo ValueStats (amarillas+rojas con peso 1; no son puntos Betano). Sin directos (`ficha.h2h` vacío, n 0). Dependencia entre equipos no modelada. Criterios de tipsters sin verificar. `bb_conjunto.py` dio cifras que no cuadran con la serie de la ficha (total Más 3,5 «3 y 4 de 10» frente a 7 y 6 de 10): no se usan; los conjuntos de abajo los calculé directo de la serie de la ficha (n 10 por equipo, amarillas).
**Regla de BB Boost:** cada pata ≥ 1,50 y total ≥ 5,00. Muchas patas fuertes pagan menos de 1,50 y no sirven como pata de boost; se marcan.

## Datos base
- Series (propias, concedidas por el rival) Pana: totales por partido 7,4,3,4,2,4,3,9,4,7; Brighton: 4,2,3,3,7,6,8,8,5,3. Esperado Pana 2,3 · Brighton 2,5 · total 4,8 (ficha). Faltas esperadas 26,75.
- Árbitro Milanović (Serbia, ValueStats, n 20 de 93): 3,95 amarillas + 0,35 rojas = 4,30 tarjetas (4,65 puntos); últimos 10: 4,10; superó 3,5 en 60 %, 4,5 en 45 %, 5,5 en 30 %; 0–2 tarjetas en 20 %, 3–5 en 50 %, 6+ en 30 %; locales 1,80 y visitantes 2,15 amarillas; 5 penales en 20 (0,25). En Conference (n 11 de su historial) 3,91 amarillas y 0 rojas (confianza baja, n 11 < 20 de la muestra; historial total 5,17).
- Contexto leído: última jornada de la fase de liga; Pana 11º (9 pts) y Brighton 5º (11 pts), ambos necesitan ganar para el top 8 (la bandera `necesita_ganar` es lectura de la tabla, no dato de la fuente); sin derbi; once oficial sin cambios de peso en Pana (Ounahi, Van Drongelen fuera) y Brighton sin Mitoma, Dunk (sin efecto declarado). Previa Flashscore: ambos marcan + más de 2,5 goles (partido abierto, neutro para tarjetas; goleada de Brighton iría en contra de los Más). Brighton viene bajando (3,0 tarjetas totales en los últimos 3 contra 4,9).

## Candidatas (todas las de equipo/total)
| Línea | Cuota | Esperado | Colchón | Pana (X/10) | Brighton (X/10) | Cumple | p modelo | EV | BB ≥1,50 |
|---|---|---|---|---|---|---|---|---|---|
| **Brighton Más 1,5** | 1,60 | 2,5 | +1,0 | concede ≥2 en 8 | recibe ≥2 en 9 | SÍ | 0,616 | −0,014 | sí |
| **Total Más 2,5** | 1,23 | 4,8 | +2,3 | 9 | 9 | SÍ | 0,815 | +0,003 | no (1,23) |
| **Total Más 3,5** | 1,52 | 4,8 | +1,3 | 7 | 6 | no (6) | 0,663 | +0,008 | sí |
| **Ambos con 2+ Sí** | 2,02 | prod. ingenuo 63 % | – | ≥2 en 7 | ≥2 en 9 | SÍ (en ambos) | – | +0,27 ingenuo | sí |
| Ambos con 1+ Sí | 1,21 | – | – | 9 | 10 | SÍ | – | +0,09 ingenuo | no |
| Pana Menos 3,5 | 1,28 | 2,3 | +1,2 | propias ≤3 en 7 | Bri concede ≤3 en 7 | SÍ | 0,740 | −0,053 | no |
| Total Menos 6,5 | 1,20 | 4,8 | +1,7 | 7 | 7 | SÍ | 0,786 | −0,057 | no |
| Brighton Menos 3,5 | 1,14 | 2,5 | +1,0 | 8 | 7 | SÍ | 0,844 | −0,038 | no |
| Total Menos 5,5 | 1,39 | 4,8 | +0,7 | 7 | 6 | no | 0,660 | −0,082 | no |
| Pana Más 1,5 | 1,35 | 2,3 | +0,8 | 7 | 5 | no | 0,745 | +0,006 | no |
| Total Más 4,5 | 2,02 | 4,8 | +0,3 | 3 | 5 | no | 0,493 | −0,004 | sí, pero débil |
| Total Menos 4,5 | 1,75 | 4,8 | −0,3 | 7 | 5 | no | 0,507 | −0,113 | sí, pero débil |
| 1T Más 0,5 / Más 1,5 / Menos 1,5 | 1,28 / 2,00 / 1,75 | sin dato | sin dato | sin estadística por tiempo | – | n/a | 0,78 / 0,48 / 0,52 | – | solo Más 1,5 y Menos 1,5 |
| Equipo con más tarjetas | Pana 1,90 · X 4,05 · Bri 3,05 | 2,3 vs 2,5 | – | – | – | sin umbral | Pana 36 % · X 19 % · Bri 46 % (ingenuo) | – | no recomendable (muy parejo) |

Directos: sin dato en todas.

## Conjuntos (calculados de la serie de la ficha, amarillas, n 10 por equipo; facilidad, no probabilidad)
- Total Más 3,5 + Brighton Más 1,5: Pana 5 de 10 · Brighton 6 de 10.
- Total Más 2,5 + Brighton Más 1,5 + Pana Menos 3,5: Pana 5 · Brighton 6 (de 10; Total Más 2,5 casi siempre se cumple con Brighton ≥2).
- Brighton Más 1,5 + Pana ≥ 2 (ambos con 2+): Pana 5 · Brighton 5 (de 10): el producto ingenuo 63 % está inflado; dentro de los mismos partidos queda en 50 %, igual al precio (49,5 %).
- Brighton Más 1,5 + Pana Menos 3,5: Pana 6 · Brighton 6.
- Total Más 3,5 + Total Menos 5,5 (ventana 4–5 puntos): solo Pana 4 · Brighton 2 → no combinar.

## Lectura de tarjetas (punto a punto de `estrategias/tarjetas_faltas.md`)
1. Árbitro: 4,30 tarjetas (4,10 las últimas 10) y 60 % sobre 3,5; 45 % sobre 4,5 → a favor de Más 2,5 y Más 3,5; en contra de Más 4,5+; neutro-a-favor de Menos 5,5 (solo 30 % lo supera); visitantes 2,15 amarillas contra 1,80 de locales → a favor de Brighton Más 1,5. Conference n 11 y promedio menor (3,91): confianza baja.
2. Qué se juegan: ambos necesitan ganar → a favor de Más.
3. Estilo: Brighton favorito (1X2 1,85) y comete menos faltas; Brighton concede solo 8,8 faltas y Pana hace 18: sin dato firme → neutro, matiz a favor de tarjetas a Pana (se lleva la presión).
4. Marcador: previa dice abierto (neutro); goleada Brighton en contra de Más.
5. Faltas esperadas 26,75 (≥ 26) → a favor de Más.
6. Directos: sin dato.
7. Regularidad: Brighton Más 1,5, Total Más 2,5, Menos 3,5 de Pana, ambos con 1+/2+ cumplen; Total Más 3,5 y Menos 5,5 no (6 de 10 de Brighton).
8. Nivel europeo ×1,04: 4,8 → 5,0, sin cambio.

## Las mejores patas y qué las rompe
1. **Brighton Más 1,5 @1,60** (única de buena cuota que cumple y respalda ref + contexto): 9 de 10 + 8 de 10, col +1,0, ref visitantes 2,15. La rompe: Brighton controlando con pocas faltas (recibe 3,0 en los últimos 3) o marcador temprano que enfría el partido.
2. **Total Más 3,5 @1,52** (no cumple por 6 de 10 de Brighton, pero col +1,3, árbitro 60 %, faltas 26,8, ambos necesitan ganar): la rompe un partido limpio/goleada temprana (≤ 3 puntos: pasó en 3 de 10 de Pana y 4 de 10 de Brighton).
3. **Ambos con 2+ Sí @2,02** (cumple 7 y 9; sirve de pata 3 con precio): ojo, el conjunto real es 5 y 5 de 10, el precio está justo; la rompe que Pana (7 de 10) se quede en 1 punto.
4. Alternativa sólida pero de poca cuota (no sirve como pata de boost, sí en un BB sin boost o 2 patas): **Total Más 2,5 @1,23** (9 y 9 de 10, col +2,3) y **Pana Menos 3,5 @1,28** (7 y 7).
Evitar: ventanas «Más 3,5 + Menos 5,5», Más 4,5+, equipo con más tarjetas, 1T (sin dato por tiempo; el 1T Más 0,5 @1,28 es probable pero no se puede respaldar).
**Predicción comprobable para el guion:** 4–5 puntos totales; Brighton ≥ 2 puntos; Total Más 2,5 se da. Lo que invalida: roja temprana (suma 2 puntos: ayuda a los Más, rompe Menos 5,5/Pana Menos 3,5).
