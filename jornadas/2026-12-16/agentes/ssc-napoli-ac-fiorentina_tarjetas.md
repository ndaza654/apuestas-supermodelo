# Napoli – Fiorentina (Coppa Italia, 16-dic 15:00 Bogotá) · Lectura de tarjetas

Fuentes: ficha (Sofascore/Flashscore, solo amarillas), ValueStats (Manganiello, leído 15-dic 22:30), cuotas Betano catálogo 14:20 (`bb/catalogo_1420_ssc-napoli-ac-fiorentina.json`), once oficial 14:20 (`onces_oficiales_1420.md`). Betano cuenta puntos (amarilla 1, roja 2); la serie queda POR DEBAJO si hubo rojas. Árbitro: solo ValueStats (nada más del árbitro).

## Mercados de tarjetas que ofrece Betano (14:20) con cuota 1,30–1,60
| Línea | Cuota | Esperado / colchón | Napoli | Fiorentina | Directos | Cumple |
|---|---|---|---|---|---|---|
| Total Más 2,5 | 1,53 | 4,3 / +1,8 | 8 de 10 | 9 de 10 | 3 de 5 | SÍ (ficha) |
| Hándicap Napoli +1,5 | 1,31 | dif. esperada Fio−Nap = −0,3 / +1,8 (cálculo mío con las series de la ficha) | 8 de 10 | 9 de 10 | 4 de 5 (orientación supuesta: 1.º = local) | SÍ (cálculo mío; el hándicap no está en la ficha) |
| Ambos reciben tarjeta Sí | 1,45 | sin esperado | 7 de 10 | 8 de 10 | 3 de 5 | SÍ (cálculo mío) |
| Ambos 2+ tarjetas No | 1,33 | — | 8 de 10 | 5 de 10 | — | NO |
| Total Menos 4,5 | 1,30 | 4,3 / −0,2 | 7 de 10 | 4 de 10 | 5 de 5 | NO |
| Napoli Menos 1,5 | 1,57 | 2,3 / −0,8 | 5 de 10 | 3 de 10 | — | NO |
Fuera de rango o sin cumple: Total Menos 3,5 @1,65 (6/3), Fiorentina Más 1,5 @1,62, Napoli Más 0,5 @1,29 (bajo 1,30). Líneas de 1T: sin estadística por tiempo en la ficha.

## Las 2 mejores
1. **Total Más 2,5 @1,53** (8/10 y 9/10, directos 3/5, esperado 4,3, colchón +1,8). Árbitro: Manganiello 3,1 puntos por partido en 20 (2,7 en los últimos 10), 65 % de sus partidos con ≥ 3 (35 % con 0–2); Coppa Italia este año 2 partidos con 1,0 amarillas pp (muestra mínima, n 2). El árbitro queda por debajo de los 4,3 de la ficha: señal más débil que el 8–9/10 de los equipos.
2. **Hándicap Napoli +1,5 @1,31** (8/10 y 9/10, directos 4/5): gana salvo que la Fiorentina reciba ≥ 2 puntos más que Napoli; Napoli es favorito (57 % modelo, el favorito comete menos faltas) y promedia 2,3 contra 2,0. Alternativa: Ambos reciben tarjeta Sí @1,45 (7/10 y 8/10) pero Napoli quedó sin tarjeta en 3 de sus 10 y se solapa con Más 2,5.

## Lectura de tarjetas (ficha `estrategias/tarjetas_faltas.md`)
1. Árbitro: Manganiello 3,71 amarillas pp en 83 (historial), 3,10 puntos en 20 recientes, 4 penales en 20 (0,20 pp); sobre 3,5 el 35 %, 4,5 el 15 %. A favor de Más 2,5 (65 %), en contra de Más 3,5+. Muestra de Coppa Italia: 2 partidos (confianza baja).
2. Qué se juegan: octavos a partido único, decisivo (notas) → a favor (+ tensión). Sin derbi. Tabla sin leer.
3. Estilo: sin dato de presión/posesión leído; Napoli domina (modelo 57 %) → sin dato más.
4. Marcador: ritmo «abierto», goles esperados 2,9 (guion base); goleada reduce tarjetas → sin dato firme / leve en contra si Napoli se adelanta pronto.
5. Faltas esperadas 22,4 (ficha; umbral 21–26) → neutro (ni sube ni baja).
6. Directos: 5 con 2,4 tarjetas pp → en contra (Más 2,5 se dio 3 de 5).
7. Regularidad: Más 2,5 8 y 9 de 10 → a favor; ambos Sí y hándicap también ≥ 7.
8. Ajuste europeo (amarillas ×1,04) → sin efecto en 2,5.
Límite: la serie solo trae amarillas; en líneas ajustadas Betano puede sumar más. Dependencia entre equipos no modelada. No se hizo el modelo de simulación aparte; p/EV no calculados aquí (usar `bb_ficha.py`).

## Predicción comprobable para el guion
Total de tarjetas (puntos Betano) ≥ 3; Napoli no recibe 2 puntos más que Fiorentina en el partido.
