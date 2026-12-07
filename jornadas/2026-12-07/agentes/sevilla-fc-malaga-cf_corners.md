# Córners · Sevilla FC – Málaga CF (LaLiga, ronda 15) · 7-dic 15:00 Bogotá
Agente: córners · jornada 2026-12-07 · escrito el 7-dic (sin navegador, solo archivos del repo).
Fuentes leídas: `estrategias/corners.md`, `fichas/ficha_sevilla-fc-malaga-cf.json|md`, `contexto/`, `notas/`, `alineaciones_sofascore/`, `sofascore/` (series por partido con sede), `previas_flashscore/`, `betano/` (cuotas del 6-dic 21:32 Bogotá = 02:32Z; UNA sola lectura, no se releyó) y `bb/bb_boost_resumen.json`.
Límites generales: onces PROBABLES de Sofascore (7-dic 02:46Z), sin oficiales; precio de los combos BB ESTIMADO (no leído en Betano); sin clima (decisión del usuario); sin posesión/centros por partido pasado salvo los promedios de la ficha; criterios de `corners.md` = tipsters sin resultados verificados.

## 0. Cómo leer «Menos 10,0» y «Menos 11,0» en Betano (hallazgo que cambia las cifras)
En la tabla de Betano las líneas enteras repiten el precio de la media línea vecina: Menos 10,0 paga @1,82 igual que Menos 9,5; Más 10,0 paga @2,50 igual que Más 10,5; Menos 11,0 @1,50 = Menos 10,5; Más 11,0 @3,45 = Más 11,5 (lo mismo en Fiorentina). Un Menos con reembolso en el 10 pagaría MENOS que Menos 9,5; como paga igual, **inferencia (no leí las reglas del mercado en Betano): «Menos 10,0» = 9 córners o menos, y con exactamente 10 se pierde; «Menos 11,0» = 10 o menos.** La ficha cuenta igual (L 8/10 y V 6/10 es el mismo conteo de 9,5). Consecuencia: el colchón EFECTIVO es esperado − 9,5 (+1,0 para Menos 10,0) y esperado − 10,5 (+2,0 para Menos 11,0), no los +1,5 / +2,5 que muestra la ficha. Si el cupón real tratara el 10 como devolución, habría que releerlo.

## 1. Veredicto por pata (córners del combo BB)
| Pata | Cuota (6-dic 21:32) | Regularidad (últimos 10, cualquier sede) | Directos | Esperado y colchón | Cumple | Contexto de juego | Veredicto |
|---|---|---|---|---|---|---|---|
| **Total Menos 10,0** (≤ 9) — principal | 1,82 | Sevilla 8/10, Málaga 6/10 (hubo 1 partido de Málaga con exactamente 10 córners: perdería) | 0 en la ficha (ver nota) | 8,5; col ficha +1,5; efectivo +1,0 | NO (visitante 6/10) | Mixto: a favor el 8,5 esperado y que Sevilla concede solo 2,9; en contra que Málaga hace 5,2 y sus partidos suben (4/10 con ≥ 10, tres con 13–14) | **Se sostiene a medias**: la pata más débil del combo, apoyada por el promedio y no por la regularidad ni por el contexto |
| **Total Menos 11,0** (≤ 10) — alternativa | 1,50 (justo el mínimo) | Sevilla 8/10, Málaga 7/10 | 0 en la ficha | 8,5; col ficha +2,5; efectivo +2,0 | **SÍ** (8 y 7) | Mismo contexto, con un córner más de margen | **Mejor respaldada** de las dos. Ojo: está EXACTAMENTE en 1,50; si en el cupón baja de 1,50 el combo deja de cumplir el BB Boost |

p del modelo de la pata (del JSON del combo): 0,57 en Menos 10,0 (cuota 1,82, EV +3,7 %) y 0,69 en Menos 11,0 (cuota 1,50, EV +3,5 %). El modelo no le gana al precio en córners (Brier 0,1683 contra 0,1678 en 16.845 líneas, `corners.md`): se informa, no decide.
Conjunto del principal (córners + Málaga marca + fueras Sevilla Más 1,5): Sevilla 5 de 9, Málaga 4 de 10 juntos (dato del JSON, bajo).

## 2. Lectura de córners (los 11 puntos de `estrategias/corners.md`)
| # | Punto | Dato leído | Signo para Menos total |
|---|---|---|---|
| 1 | Quién tiene la pelota | Modelo: Sevilla 68 / X 21 / Málaga 12; Betano 1X2 Sevilla 1,47. Posesión media: Sevilla 46,5 % (concede 53,5), Málaga 54,1 % (concede 45,9). Betano «más córners»: Sevilla 1,25 · empate 7,8 · Málaga 4,9 (≈ 71 % Sevilla sin margen). Posesión y datos no coinciden con el favorito: Sevilla gana con poca pelota (30 % en Real Sociedad, 4-2). Falta el dato de dónde se tiene la pelota | **Sin señal clara**: el mercado ve a Sevilla acumulando córners; sus números dicen lo contrario |
| 2 | Estilo, centros | Centros por partido: Sevilla 15,2 (concede 14,5), Málaga 18,5 (concede 17,2); toques en el área rival: 26,6 / 23,5. Ninguno pasa los 20 centros del filtro del video; Málaga juega 3-4-2-1 (carrileros) | **A favor** de Menos (filtro de centros no se cumple); formación de Málaga es la parte que empuja hacia arriba |
| 3 | El rival concede | Sevilla concede 2,9 (bajo, solo 8 partidos de liga: 2,88); Málaga concede 4,5 (5,1 en liga, 6,5 como visitante en liga, n 4). `ficha_ajustada.py` no se corrió | **Mixto**: Sevilla cierra bien, Málaga concede |
| 4 | Marcador esperado, gol temprano | Goles esperados 3,6 (ritmo «abierto» en el guion). `corners.md`: partido muy abierto da menos córners que uno trabado; favorito que se adelanta baja el ritmo (Sevilla ganando por 4-2, 3-2 en córners; 8-1 en Copa, 6-3). Pero Málaga «necesita ganar» y si va perdiendo empuja | **A favor** (si Sevilla se adelanta pronto) / **en contra** (si el marcador queda abierto y Málaga empuja) |
| 5 | Partido desigual: sumar equipos | Sevilla 4,45 + Málaga 4,05 = 8,5. Regla: no suponer total alto con un dominador claro | **A favor** |
| 6 | Alineación | Probable Sofascore: Sevilla 4-2-3-1 (bajas González, Carmona), Málaga 3-4-2-1 (bajas Dotor, Lobete, Garrido). El archivo no trae posiciones de las bajas ni de los titulares de banda | **Sin dato** de laterales/extremos titulares |
| 7 | Qué se juegan | Notas: ambos «necesita ganar». Sevilla 5.º (22 pts), Málaga 20.º (5 pts, 18 sin ganar); marcado «derbi» (andaluz) | **Neutral/en contra** de Menos: dos equipos que necesitan ganar empujan |
| 8 | Clima y cancha | No se recolecta (decisión del usuario) | Sin dato |
| 9 | Liga y nivel | LaLiga, ambos de club. La muestra incluye 2 partidos de Copa contra equipos de Tercera por equipo (Sevilla 8-1 y 3-0; Málaga 2-0 y 3-0) que inflan los córners «a favor» (Sevilla hizo 6 y 9). Solo liga: Sevilla 3,6 a favor, Málaga 5,25; esperado solo liga 8,44 | **Neutral**: no cambia el total (8,4–8,5) |
| 10 | Regularidad y directos | Ver tabla; directos 0 en la ficha. Sofascore guarda 6 directos de 2015–2018 con totales 13, 10, 4, 9, 10, 9 (≤ 9 en 3 de 6): demasiado viejos, otras plantillas; no se usan | Menos 10,0 NO cumple (6/10 visitante); Menos 11,0 SÍ |
| 11 | Línea y cuota | Ver tabla completa abajo | informativo |

**Dato extra que contradice parcialmente:** la previa de Flashscore dice «Málaga: 8 de sus últimos 9 con más de 8,5 córners». Con las series de Sofascore de la ficha cuento 6 de los últimos 9 (7 de 10 con ≥ 9). No pude conciliar la diferencia (otra fuente/otro conteo). Con cualquiera de los dos conteos, los partidos de Málaga tienden a 9 o más: es el riesgo real de Menos 10,0.

**Por sede (n muy pequeño, solo informativo):** Sevilla en casa en liga hizo 5,0 y concedió 3,25 (n 4, totales 9, 9, 11, 4); Málaga de visitante en liga hizo 3,75 y concedió 6,5 (n 4, totales 5, 13, 9, 14). Con eso el esperado sube a ≈ 9,25 (liga y sede) o 8,7 (sede, n 4 y 6): colchón de solo +0,25 a +0,8 para el corte de 9. Apoya más Menos 11,0 que Menos 10,0.

## 3. ¿Contexto apoya o contradice?
- **Menos 10,0:** ni apoya ni contradice con firmeza; el promedio y el «sumar equipos» la apoyan, pero el rendimiento de Málaga (partidos de 13–14 córners), el «necesita ganar» de ambos y el posible 9,25 por sede la dejan al límite. Sin respaldo de regularidad (6/10). Vale como pata de «lotería razonable», no como la sólida del combo.
- **Menos 11,0:** el contexto la apoya con un colchón más real y cumple 7 de 10 en ambos.
- Qué la rompe: Sevilla sin adelantarse, Málaga empujando con carrileros y centros (18,5 por partido) y un 2-2 o 3-2 abierto; o un partido que se parta con goles pero con muchos saques de esquina de Málaga al cierre.

## 4. ¿Otra línea de córners encaja mejor con el guion?
Guion (notas): domina local, ritmo abierto, goles ≈ 3,6, predicción ya escrita «córners Menos 11,0 @1,50».
| Candidata | Cuota | L / V | Esperado y col | Comentario |
|---|---|---|---|---|
| Total Menos 11,0 (≤ 10) | 1,50 | 8 / 7 SÍ | 8,5 · efectivo +2,0 | La que mejor une guion y regularidad |
| Total Menos 11,5 / 12,0 | 1,29 | 9 / 7 SÍ | efectivo +3,0 / +3,5 | Más seguras, pero a 1,29 no cumplen la cuota mínima de pata 1,50 del BB; sirven como sencilla |
| Sevilla (local) Menos 6,5 | 1,62 | 7 / 8 SÍ | 4,45 · col +2,0 | Cumple y encaja con un Sevilla de pocos córners (promedio liga 3,6); choca con «domina» y con Betano 1,25 de más córners suyo |
| Sevilla Menos 7,5 | 1,33 | 9 / 9 SÍ | col +3,0 | Muy segura, cuota baja |
| Málaga (visitante) Más 2,5 | 1,45 | 6 / 8 no | 4,05 · col +1,6 | Encaja con «Málaga empuja»; no cumple (Sevilla concede ≥ 3 en 6/10) |
| Málaga Menos 3,5 | 1,70 | 7 / 4 no | col −0,6 | Contradicha por el esperado |
| Sevilla Más 4,5 | 1,31 | 5 / 5 no | col −0,1 | Sin respaldo de datos aunque Sevilla domine; el «dominador» no lo muestran las cifras |
| «Más córners» Sevilla (3 vías) | 1,25 | cálculo propio: Sevilla superó al rival en 7 de 10 (1 empate); Málaga superó al suyo en 5 de 10 | — | Mercado distinto que la ficha no evalúa; cuota 1,25 |
Conclusión: **Total Menos 11,0** es la línea de córners que mejor encaja con el guion; Menos 10,0 solo si se quiere más cuota aceptando 6/10.

## 5. Predicción comprobable (para el `guion`)
- `{"tipo":"corners_menos","linea":11.0}`: total ≤ 10 córners (ya está en `notas/`; cuota 1,50).
- Sugerida adicional, sin cuota decente para jugarla: `{"tipo":"mas_corners","equipo":"local"}` (Sevilla termina con más córners que Málaga; Betano 1,25; 7/10 propio).
- Para la pata del principal: `{"tipo":"corners_menos","linea":10.0}` se califica como ≤ 9 (10 exacto = falla).

## 6. Todas las líneas de córners de Betano (cuotas 6-dic 21:32; sin excluir ninguna)
Formato: @cuota · col (esperado − línea, o línea − esperado en Menos; con las líneas enteras como las muestra la ficha) · L = veces que se cumplió en los últimos 10 de Sevilla · V = idem Málaga (en ámbito «local/visitante» es lo que hizo/concedió ese equipo según la ficha) · D directos.

**Total del partido** (esperado 8.5)

| Línea | Más | Menos |
|---|---|---|
| 5.0 | @1.07 · col +3.5 · L 6/10 · V 9/10 | @10.5 · col -3.5 · L 3/10 · V 0/10 |
| 5.5 | @1.07 · col +3.0 · L 6/10 · V 9/10 | @7.2 · col -3.0 · L 4/10 · V 1/10 |
| 6.0 | @1.16 · col +2.5 · L 6/10 · V 9/10 | @7.2 · col -2.5 · L 4/10 · V 1/10 |
| 6.5 | @1.16 · col +2.0 · L 6/10 · V 9/10 | @4.85 · col -2.0 · L 4/10 · V 1/10 |
| 7.0 | @1.3 · col +1.5 · L 5/10 · V 7/10 | @4.85 · col -1.5 · L 4/10 · V 1/10 |
| 7.5 | @1.3 · col +1.0 · L 5/10 · V 7/10 | @3.3 · col -1.0 · L 5/10 · V 3/10 |
| 8.0 | @1.55 · col +0.5 · L 5/10 · V 7/10 | @3.3 · col -0.5 · L 5/10 · V 3/10 |
| 8.5 | @1.55 · col +0.0 · L 5/10 · V 7/10 | @2.35 · col +0.0 · L 5/10 · V 3/10 |
| 9.0 | @1.93 · col -0.5 · L 2/10 · V 4/10 | @2.35 · col +0.5 · L 5/10 · V 3/10 |
| 9.5 | @1.93 · col -1.0 · L 2/10 · V 4/10 | @1.82 · col +1.0 · L 8/10 · V 6/10 |
| 10.0 | @2.5 · col -1.5 · L 2/10 · V 3/10 | @1.82 · col +1.5 · L 8/10 · V 6/10 |
| 10.5 | @2.5 · col -2.0 · L 2/10 · V 3/10 | @1.5 · col +2.0 · L 8/10 · V 7/10 · CUMPLE |
| 11.0 | @3.45 · col -2.5 · L 1/10 · V 3/10 | @1.5 · col +2.5 · L 8/10 · V 7/10 · CUMPLE |
| 11.5 | @3.45 · col -3.0 · L 1/10 · V 3/10 | @1.29 · col +3.0 · L 9/10 · V 7/10 · CUMPLE |
| 12.0 | @4.75 · col -3.5 · L 0/10 · V 3/10 | @1.29 · col +3.5 · L 9/10 · V 7/10 · CUMPLE |
| 12.5 | @4.75 · col -4.0 · L 0/10 · V 3/10 | @1.16 · col +4.0 · L 10/10 · V 7/10 · CUMPLE |
| 13.0 | @6.5 · col -4.5 · L 0/10 · V 2/10 | @1.16 · col +4.5 · L 10/10 · V 7/10 · CUMPLE |
| 13.5 | @6.5 · col -5.0 · L 0/10 · V 2/10 | @1.09 · col +5.0 · L 10/10 · V 8/10 · CUMPLE |
| 14.0 | @8.5 · col -5.5 · L 0/10 · V 0/10 | @1.09 · col +5.5 · L 10/10 · V 8/10 · CUMPLE |
| 14.5 | @8.5 · col -6.0 · L 0/10 · V 0/10 | @1.05 · col +6.0 · L 10/10 · V 10/10 · CUMPLE |
| 15.0 | @10.5 · col -6.5 · L 0/10 · V 0/10 | @1.05 · col +6.5 · L 10/10 · V 10/10 · CUMPLE |

**Local (equipo)** (esperado 4.45)

| Línea | Más | Menos |
|---|---|---|
| 2.5 | @1.05 · col +1.9 · L 6/10 · V 8/10 | @8.75 · col -1.9 · L 4/10 · V 2/10 |
| 3.5 | @1.14 · col +0.9 · L 5/10 · V 7/10 | @5.2 · col -0.9 · L 5/10 · V 3/10 |
| 4.5 | @1.31 · col -0.1 · L 5/10 · V 5/10 | @3.25 · col +0.1 · L 5/10 · V 5/10 |
| 5.5 | @1.65 · col -1.1 · L 4/10 · V 2/10 | @2.15 · col +1.1 · L 6/10 · V 8/10 |
| 6.5 | @2.2 · col -2.0 · L 3/10 · V 2/10 | @1.62 · col +2.0 · L 7/10 · V 8/10 · CUMPLE |
| 7.5 | @3.15 · col -3.0 · L 1/10 · V 1/10 | @1.33 · col +3.0 · L 9/10 · V 9/10 · CUMPLE |
| 8.5 | @4.6 · col -4.0 · L 1/10 · V 1/10 | @1.17 · col +4.0 · L 9/10 · V 9/10 · CUMPLE |
| 9.5 | @6.7 · col -5.0 · L 0/10 · V 1/10 | @1.09 · col +5.0 · L 10/10 · V 9/10 · CUMPLE |
| 10.5 | @9.0 · col -6.0 · L 0/10 · V 0/10 | @1.04 · col +6.0 · L 10/10 · V 10/10 · CUMPLE |

**Visitante (equipo)** (esperado 4.05)

| Línea | Más | Menos |
|---|---|---|
| 1.5 | @1.15 · col +2.5 · L 9/10 · V 9/10 · CUMPLE | @5.0 · col -2.5 · L 1/10 · V 1/10 |
| 2.5 | @1.45 · col +1.6 · L 6/10 · V 8/10 | @2.6 · col -1.6 · L 4/10 · V 2/10 |
| 3.5 | @2.07 · col +0.6 · L 3/10 · V 6/10 | @1.7 · col -0.6 · L 7/10 · V 4/10 |
| 4.5 | @3.35 · col -0.5 · L 1/10 · V 5/10 | @1.3 · col +0.5 · L 9/10 · V 5/10 |
| 5.5 | @5.7 · col -1.4 · L 0/10 · V 5/10 | @1.12 · col +1.4 · L 10/10 · V 5/10 |
| 6.5 | @8.75 · col -2.5 · L 0/10 · V 4/10 | @1.05 · col +2.5 · L 10/10 · V 6/10 |

**1T y 2T (Betano las ofrece; la ficha NO tiene estadística por tiempo: sin X de 10, sin esperado, sin colchón, sin cumple)**

- 1T (Más/Menos): 1.0 1.04/15.0 · 1.5 1.04/9.25 · 2.0 1.15/9.25 · 2.5 1.15/4.9 · 3.0 1.4/4.9 · 3.5 1.4/2.82 · 4.0 1.88/2.82 · 4.5 1.88/1.87 · 5.0 2.8/1.87 · 5.5 2.8/1.4 · 6.0 4.4/1.4 · 6.5 4.4/1.19 · 7.0 6.8/1.19 · 7.5 6.8/1.08 · 8.0 9.5/1.08 · 8.5 9.5/1.04 · 9.0 12.0/1.04
- 2T (Más/Menos): 1.5 1.03/9.75 · 2.5 1.13/5.5 · 3.5 1.33/3.15 · 4.5 1.72/2.05 · 5.5 2.45/1.52 · 6.5 3.75/1.24 · 7.5 5.9/1.11 · 8.5 8.75/1.05

## 7. Límites
Una sola lectura de Betano (6-dic 21:32); precio del combo estimado (no `mc-leg`). Onces sin confirmar. Directos útiles: ninguno. n por sede = 4–6. Copa contra Tercera dentro de la muestra. 1T/2T sin estadística en la ficha (el archivo de Sofascore trae un campo `stats_1t`, la ficha no lo usa; no se analizó). Sin centros ni posesión por partido pasado (solo promedios). Criterios de `corners.md` = tipsters sin verificar.
