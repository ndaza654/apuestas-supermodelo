# Goles-resultado · Crystal Palace – Sunderland (EFL Cup, cuartos, partido único) · 16-dic-2026 14:30 Bogotá
Cuotas: catálogo Betano 14:20 (`bb/catalogo_1420_crystal-palace-fc-sunderland.json`). Ficha/regularidad: `fichas/ficha_*.json` (10 + 10 últimos, 2 directos; las cuotas de la ficha son de la lectura de las 03:23 y difieren del catálogo). Once oficial 14:20 leído.

## Enfoque de mercados
Goles totales y 1X2/doble oportunidad pesan; ambos marcan (Sí 1,65 / No 2,15) y los totales de equipo salen fuera de 1,30–1,60. Sin estadística de goles por tiempo: 1T/2T y HT/FT solo modelo y mercado, sin regularidad.

## Lectura de goles-resultado (ficha estrategias/goles_resultado.md, punto por punto)
1. Esperado: Palace 1,55 (1,6 a favor / 1,5 que concede Sunderland), Sunderland 1,40 (0,7 a favor / 2,1 que concede Palace), total 2,95. Modelo con contexto: 2,52 (Betano 2,58). A favor de Más (colchón +1,45 en Más 1,5), neutro en 2,5 (+0,45), en contra de Menos 3,5 (+0,55 pero L 5 de 10).
2. Qué se juega: cuartos a partido único, importancia alta; decisivo = primeros tiempos más cerrados (en contra de goles tempranos, neutro para el total de 90). Eliminatoria: si hay empate va a prórroga/penales; el 1X2 y la doble oportunidad se liquidan a 90 min (Betano separa «Resultado del partido» de «Clasifica»).
3. Bajas y once: Sunderland sin Xhaka, Le Fée, Sadiki, Talbi, Isidor, Ballard; once 3-4-2-1 sin delantero centro de oficio (Brobbey, Angulo en banca) con Tuterov/Rigg/Ta Bi arriba. Palace con Larsen y Nketiah y Mateta en banca; Sarr y Mitchell ausentes. Efecto: ofensivo de Sunderland más débil (goles de equipo visitante Menos y Palace gana a favor); no cambia el total de forma clara.
4. Alertas del modelo: «la simulación sin contexto se aleja 23 pts del mercado» (alerta del partido, aparece en saques de banda 1T). `historial_vs_mercado` vacío. No uso el modelo como argumento a favor; solo se reporta.
5. Ambos marcan: Sí @1,65 (catálogo): Palace 9 de 10, Sunderland 4 de 10, directos 1 de 2 → no cumple. No @2,15: 1 de 10 / 6 de 10. Fuera de rango de cuota de todos modos.
6. Resultado/doble oportunidad (catálogo 14:20): 1 @2,15 (2 de 10 / 5 de 10), X @3,50, 2 @3,35, 1X @1,35 (5 de 10 / 8 de 10, directos 1 de 2: no cumple), X2 @1,72 (8 / 5: no cumple), 12 @1,29 (7 de 10 / 7 de 10, directos 1 de 2: cumple). Modelo p: 1 0,477 · X 0,282 · 2 0,242. Mercado sin margen (sobrerronda 1,050): 1 0,443 · X 0,272 · 2 0,284. Modelo y mercado difieren ≤ 3 pts en el resultado.
7. 1T/2T/HT-FT: solo modelo y mercado (modelo 1T 1,13 goles vs Betano 1,10; 2T 1,39 vs 1,49). Sin regularidad.
8. Hándicap: no se usa.

## Tabla de líneas con cuota 1,30–1,60 (catálogo 14:20) y vecinas
| Selección | Cuota | Esperado / colchón | L / V «X de 10» | Directos (2) | Cumple | p modelo (EV) |
|---|---|---|---|---|---|---|
| Total Más 1,5 | 1,27 (ficha 03:23: 1,34) | 2,95 / +1,45 | 10 / 7 | 1 de 2 | sí | ≈0,73 Poisson λ 2,57 (EV ≈ −7 %); mercado sin margen ≈ 0,75 |
| Doble 12 (no empate a 90') | 1,29 | sin colchón | 7 / 7 | 1 de 2 | sí | 0,718 (EV ≈ −7 %); mercado sin margen 0,728 |
| Doble 1X | 1,35 | sin colchón | 5 / 8 | 1 de 2 | no | 0,759 (EV ≈ +2 %) |
| Total Menos 3,5 | 1,42 | 2,95 / +0,55 | 5 / 8 | 2 de 2 | no | n/d en simulación (no calculado aquí) |
| Sunderland Menos 1,5 | 1,47 | 1,40 / +0,10 | 3 / 9 | 1 de 2 | no | — |
| Sunderland Más 0,5 | 1,35 | 1,40 / +0,90 | 10 / 6 | 1 de 2 | no | — |
Fuera de rango pero con «cumple»: Palace Más 0,5 @1,22, Palace Menos 2,5 @1,20-1,23, Total Menos 4,5 @1,16, Más 0,5 @1,06.

## Resultado
Ninguna pata de goles/resultado cumple 7 de 10 en ambos Y está en 1,30–1,60. Las dos mejores por «cumple» están 0,01–0,03 por debajo del piso: Más 1,5 goles @1,27 (X de 10 conjunto: Palace 10 de 10, Sunderland 7 de 10 - bb_conjunto.py) y 12 @1,29. Las dentro de rango no cumplen (1X, Menos 3,5).
Ojo: Más 1,5 y 12 están correlacionadas (si hay gol no se garantiza que no haya empate 1-1; Palace–Sunderland 1-1 mata solo la 12). Poner las dos juntas ≈ producto 1,64 (no 2,5–3,2): no alcanzan el total del formato cuota27 sin una tercera pata.

## Predicción comprobable para el guion
Más de 1,5 goles totales a 90 minutos (@1,27: cuota < 1,35, «polvo de leche» según regla; sube a Más 2,5 @1,80 con L 8 de 10 / V 4 de 10, no cumple). Palace no pierde a 90' (1X @1,35) sin regularidad de Palace (5 de 10). Marcador esperado ≈ 1-1/2-1.

Límites: n 10 por equipo y 2 directos; sin goles por tiempo; modelo con alerta de 23 pts; cuotas de la ficha y del catálogo difieren (usé catálogo).
