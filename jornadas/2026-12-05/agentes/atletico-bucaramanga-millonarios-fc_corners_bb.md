# Córners para el BB Boost — Atlético Bucaramanga (L) – Millonarios (V) · 5-dic-2026 19:00 Bogotá

Fuentes: `estrategias/corners.md`, `bb/contexto_bb_1710.md` (cuotas BB leídas 17:05; **onces solo probables**, oficiales ≈ 18:00), ficha de las 02:55 (solo para el esperado), `sofascore/<clave>.json` (últimos 10 de cada uno + 5 directos con córners; X de 10 recalculados por mí). Una sola lectura de cuotas.
**Límites:** (a) 1T/2T no tienen ficha ni línea en el pipeline; las X de 10 de 1T/2T las derivé de `stats_1t` de Sofascore (2T = total − 1T), n = 10, fuera del pipeline y sin validar. (b) Los criterios de tipsters no están verificados. (c) Sin centros, sin clima, sin árbitro con dato de córners (ValueStats no cubre Colombia). (d) Directos: 5 con córners (el sexto, Copa 2024, no tiene estadística).

## Enfoque de mercados
Para córners pesa el total (7 de 10 en ambos solo en «Menos») y el 2T Menos 4.5. Los equipos son parejos en córners (Buc 4,4 a favor / 3,6 en contra; Mill 4,2 / 3,1). El esperado de la ficha (7,65) está por debajo de la línea que Betano pone en el medio (8,5): ojo, el mercado ve más córners que el historial de 10.

## 1) Lectura de córners (los 11 puntos de la ficha)
| # | Punto | Dato leído | Signo | Origen |
|---|---|---|---|---|
| 1 | Quién tendrá la pelota | Posesión Buc 51,5 % / Mill 50,9 %; 1X2 con Buc ligero favorito (2,42 / 3,20 / 3,05 ≈ 39 / 30 / 31 % sin margen); xG 1,6 vs 1,2 a favor de Buc. Sin dominador claro. | = (Menos total, Más del local leve) | repo + tipster |
| 2 | Estilo, bandas y centros | Buc 4-3-3 con extremos (Salazar, Batalla) y laterales (A. Gutiérrez, Hinestroza); Mill 4-4-2 con volantes abiertos (Angulo, Chaverra) y laterales Martín/Banguero. **Centros: sin dato.** Remates 14,5 y 14,7 por partido pero solo 4,4 y 4,2 córners. | sin dato (ligero +) | once probable Sofascore 17:08 |
| 3 | Qué concede el rival | Mill concede 3,1 córners (de lo más bajo); Buc concede 3,6. Buc ≥ 5 córners propios contra rival: Mill los concedió ≥ 5 en solo 2 de 10. Ajuste por rival (`ficha_ajustada.py`): no corrido. | − para Más de equipo | repo |
| 4 | Marcador esperado / gol temprano | Mercado de goles: Más 2,5 @2,05 / Menos 1,72 (≈ 46 % Más); Ambos anotan Sí 1,78. Ritmo medio. Buc necesita ganar y va de local; Mill líder con la mejor defensa (GC 1) puede cerrarse. Si Mill se adelanta, Buc empuja (el 24-nov perdió 1-4 y sacó 7 córners contra 3). | + (Buc) / = | repo + tipster |
| 5 | Partido desigual | No lo es (parejo). Esperado por equipo: Buc 3,75, Mill 3,9; total 7,65. | = | repo |
| 6 | Alineación | Buc 4-3-3 sin Sambueza; Mill 4-4-2 sin Contreras, Llinás, Ureña, con Estupiñán en duda. Titulares de banda presentes en ambos. Probables, no oficiales. | = (sin bajas de banda conocidas) | Sofascore 17:08 |
| 7 | Qué se juegan | Cuadrangular B, fecha 5 de 6, solo el líder pasa: Mill 8 pts, Buc 5. Buc necesita ganar; a Mill le sirve el empate. | + (Buc empuja) / − (Mill se encierra) | repo + notas |
| 8 | Clima y cancha | No se recolecta (decisión del usuario). | sin dato | — |
| 9 | Liga y nivel | Primera A, cuadrangulares: partidos de 2 equipos de nivel similar; promedio de córners de la muestra 7,3–8,0 (bajo). No se consultó el promedio de la liga. | = | repo |
| 10 | Regularidad y directos | Total Menos 9.5: L 7, V 7 (cumple), directos 2 de 5 (en contra). Directos: totales 10, 13, 8, 10, 6 (media 9,4; los 3 últimos al alza: Buc 9, 12, 10). | mixto | Sofascore |
| 11 | Línea y cuota | Ver tabla; el mercado implica p ≈ 60 % para Menos 9.5, el historial dice 64–70 %. | informativo | Betano |

Derbi: no. Tendencia: Buc subió a 10,3 de media en sus últimos 3 (contexto del repo), lo que va **contra** el Menos 9.5.

## 2) Todas las líneas de córners del BB (cuotas 17:05)
L = Buc (su serie de 10), V = Millonarios (su serie de 10), D = directos (n = 5). Para líneas de equipo: «propio / concede» = veces que el equipo hizo X de 10 / veces que el rival lo concedió. Colchón = esperado − línea (Más) o línea − esperado (Menos), informativo. Cumple = ≥ 7 de 10 en ambos.

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple |
|---|---|---|---|---|---|---|---|---|
| Total 6.5 | Más | 1,24 | 7,65 | +1,15 | 7 | 6 | 4/5 | no (< 1,30) |
| Total 7.5 | Más / Menos | 1,45 / 2,60 | 7,65 | +0,15 / −0,15 | 5 / 5 | 5 / 5 | 4/5 / 1/5 | no |
| Total 8.5 | Más / Menos | 1,82 / 1,93 | 7,65 | −0,85 / +0,85 | 5 / 5 | 3 / 7 | 3/5 / 2/5 | no |
| Total 9.5 | Más / **Menos** | 2,35 / **1,55** | 7,65 | −1,85 / **+1,85** | 3 / **7** | 3 / **7** | 3/5 / **2/5** | **Menos sí** |
| Total 10.5 | Más / Menos | 3,25 / 1,31 | 7,65 | −2,85 / +2,85 | 2 / 8 | 2 / 8 | 1/5 / 4/5 | Menos sí (apoyo) |
| Buc Más 4.5 | Más | 2,15 | 3,75 | −0,75 | 4 propio | 2 concede | 4/5 | no |
| Mill Más 4.5 | Más | 1,98 | 3,9 | −0,60 | 3 concede | 5 propio | 2/5 | no |
| Hándicap Buc +0.5 (Buc ≥ Mill) | | 1,67 | dif. ≈ −0,15 | s/d | 7 | 4 | 3/5 | no |
| Hándicap Mill −0.5 (Mill > Buc) | | 1,91 | dif. ≈ +0,15 | s/d | 3 | 6 | 2/5 | no |
| Más córners Buc / Mill / empate | | 2,15 / 1,91 / 5,70 | — | s/d | 4 / 3 / 3 | 2 / 6 / 2 | 3 / 2 / 0 de 5 | no |
| 1T 3.5 (derivado) | Más / Menos | 1,57 / 2,32 | 3,75 | +0,25 / −0,25 | 6 / 4 | 5 / 5 | 4/5 / 1/5 | no |
| 1T 4.5 (derivado) | Más / Menos | 2,25 / 1,60 | 3,75 | −0,75 / +0,75 | 4 / 6 | 3 / 7 | 4/5 / 1/5 | no (L 6) |
| 2T 3.5 (derivado) | Más / Menos | 1,40 / 2,80 | 3,9 | +0,40 / −0,40 | 5 / 5 | 3 / 7 | 3/5 / 2/5 | no |
| 2T 4.5 (derivado) | Más / **Menos** | 1,90 / **1,85** | 3,9 | −0,60 / **+0,60** | 3 / **7** | 2 / **8** | 2/5 / **3/5** | **Menos sí (derivado)** |

(El esperado de 1T/2T = promedio de las medias de ambas series: 1T 3,9 y 3,6; 2T 4,1 y 3,7. Lo calculé yo, no sale del pipeline.)

## 3) Las 3 mejores patas de córners (cuota ≥ 1,50 para entrar al BB)
1. **Total Menos 9.5 @1,55** — L 7 / V 7 de 10, D 2/5, colchón +1,85. p empírica 64–70 % (14 de 20; con directos 16 de 25); p justa del mercado ≈ 60 %. EV informativo −1 % a +9 %. **Una unidad más segura: Menos 10.5 @1,31** (8 / 8, D 4/5; apoyo, no entra solo al BB). En contra: Buc viene al alza (9, 12, 10) y los directos dan 3 de 5 con 10+ córners.
2. **Segundo tiempo Menos 4.5 @1,85 (derivado)** — L 7 / V 8 de 10, D 3/5. p empírica 72–75 %, p justa ≈ 51 %: esa brecha es demasiado grande para creerla entera (muestra de 10, datos de Sofascore fuera del pipeline, sin validar). Una unidad más segura (Menos 5.5) no existe. Va correlacionada con la pata 1: juntas L 6 / V 7 de 10, D 1/5, así que Betano probablemente baje el precio combinado.
3. **Hándicap Buc +0.5 @1,67** — **no cumple** (L 7 / V 4; D 3/5). Se sostiene solo por contexto: Buc local, necesita ganar y Mill líder que se conforma con el empate; el 24-nov Buc sacó 7 córners contra 3 perdiendo 1-4. No hay línea más segura (solo +0.5). Juntas con la pata 1: 4 / 2 de 10.
Apoyo 1,30–1,49 (no sirve sola): Menos 10.5 @1,31 (8/8); Más 7.5 @1,45 (5/5, D 4/5, no cumple).
Alternativa si se prefiere «ritmo alto»: 1T Más 3.5 @1,57 (6 / 5, D 4/5): no cumple; en los directos el 1T da 5,2 córners de media.

## 4) Predicción comprobable para el `guion`
Total de córners **Menos 9.5** (≤ 9; cuota 1,55 ≥ 1,35): `{"tipo":"corners_menos","linea":9.5}`. Sustituye al Menos 10.0 @1,44 anotado. Mi p ≈ 62 %. No predigo equipo con más córners (parejo; 3 de 5 a favor de Buc en los directos, 0 de 5 empates).

## Honestidad
Ninguna pata de equipo ni de «más córners» cumple. Solo hay 2 patas con «cumple» y cuota ≥ 1,50; la tercera se escoge por contexto. Los directos van en contra del Menos 9.5. El esperado de la ficha (7,65) está bajo la línea principal del mercado (8,5): lo normal es que el esperado se infle en bandas altas, aquí ocurre lo contrario, así que el historial de 10 y el precio discrepan.
