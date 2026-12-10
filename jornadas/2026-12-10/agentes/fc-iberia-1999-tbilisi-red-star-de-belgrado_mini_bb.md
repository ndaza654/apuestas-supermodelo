# Mini BB (cuota ≈ 3) · FC Iberia 1999 – Estrella Roja (Crvena zvezda) · Conference League, jornada 5 de 6 · 12:45 Bogotá (Mikheil Meskhi Stadium, Tiflis)

## Con onces oficiales (11:48 Bogotá) y precio real  [fuente: `onces_oficiales_1150.md`; `cand3` releído 11:30]
**CAMBIA el trío: córners total Menos 10,5 → córners de Iberia Menos 4,5.** Nuevo trío: goles total Menos 3,5 (10357010678) + córners de Iberia Menos 4,5 @1,42 (10989780250) + remates de Iberia Menos 12,5 @1,45 (10986945096) · **precio real 2,72** (producto 3,15) · conjunto Iberia 5 de 9 · Estrella Roja 5 de 8 · calidad **FLOJA** · p independiente 0,276 contra 1/2,72 = 0,368 (**precio bajo**: 75 %).
- **Once oficial:** Iberia 4-3-3 (entra Natchkebia, sale Kobuladze; sin bajas). **Estrella Roja pasa de 3-4-1-2 a 4-2-3-1 con Arnautović, Bukari y Händel de titulares** (salen Bajo, Loizou y Abu Fani); ausentes Avdić y Ristić. El ataque de Estrella Roja es más fuerte de lo que suponía el probable.
- **Goles total Menos 3,5: en contra.** Con Arnautović y Bukari el 3+ de Estrella Roja sube; sigue siendo la pata más débil (p 0,631).
- **Córners total Menos 10,5 (sale): en contra leve.** Bukari y un 4-2-3-1 abierto dan más centros; los 13 y 16 totales de Estrella Roja pesan más.
- **Córners de Iberia Menos 4,5 (entra): a favor.** Si Estrella Roja domina (favorito al 67 %), Iberia casi no saca córners: tuvo 3, 2 y 2 en sus tres partidos europeos; 7/9 y 8/10; esperado 3,49, colchón +1,0 (el más ajustado en unidades, pero depende solo de Iberia).
- **Remates de Iberia Menos 12,5: a favor.** Mismo guion de dominio rival; Iberia sin cambios relevantes.
- **Por qué este y no los otros dos precios leídos:** el de 2,90 (córners total) y el de 3,10 (córners de Estrella Roja Menos 6,5) dependen de que Estrella Roja con Bukari/Arnautović no se vuelque; el de 3,10 tiene el mejor p frente al precio (0,274 vs 0,323, 85 %) pero esa pata de córners propios de Estrella Roja es la más expuesta al once nuevo. Los tres tienen conjunto 5 en Estrella Roja. **Sigue sin recomendarse jugar:** precio bajo y p independiente 0,276; el único argumento a favor es que Betano recorta el precio porque las patas se parecen (correlación positiva), lo que sugiere que la conjunta real es mayor que el producto, sin medirla.

Fuentes y hora: catálogo del Bet Builder leído en Betano el 10-dic 11:11 Bogotá (`bb/catalogo_1245.json`); **precio real (`mc-leg`) NO leído para este partido** (`cand3` quedó sin tríos y no se pidió precio); ficha de 10 partidos (Sofascore); once PROBABLE de Sofascore leído el 9-dic ≈ 22:00 (sin oficial); previa de Flashscore y árbitro ValueStats 9-dic ≈ 22:20. Criterios de tipsters sin resultados verificados.

## Veredicto: NO SE ARMA como mini BB recomendable
Lo mejor posible con lo que hay: **goles total Menos 3,5 + córners total Menos 10,5 + remates de Iberia Menos 12,5** · producto de cuotas 3,19 (**sin precio real; es un techo, no un precio**) · X de 10 conjunto: **Iberia 6 de 9 · Estrella Roja 5 de 8** · calidad **FLOJA**.
IDs: 10357010678 · 10961069612 · 10986945096.

**Por qué no se arma:** (1) no hay precio real de cupón; (2) de las 3 patas con «cumple» que vio `cand3`, dos eran córners (familia repetida) y la tercera goles: no había trío de 3 familias; (3) Estrella Roja da solo 5 en el conjunto (con 8 partidos válidos); (4) la p conjunta del modelo (producto) queda **por debajo** de lo que exige el producto de cuotas (0,270 contra 0,313); (5) la pata de goles es la menos segura (p 0,631).

**Hallazgo técnico (para el que mantiene los candidatos):** `cuota3_candidatos.py` solo encontró 3 patas porque el nombre del local en el meta («FC Iberia 1999 Tbilisi») no coincide con el del catálogo de Betano («Iberia 1999»), y `bb_catalogo.traducir` descartó todas las líneas de equipo del local (córners, remates, tarjetas, goles y tiros al arco de Iberia). Las recalculé a mano con el nombre del catálogo: solo se suman dos con «cumple», **córners de Iberia Menos 4,5 @1,42 (7/9 · 8/10)** y **remates de Iberia Menos 12,5 @1,45 (7/9 · 7/8)**. Con eso hay 5 patas «cumple» (goles, 3 de córners y remates de Iberia) y solo 3 familias.

## Las 3 patas (propuestas, sin precio real)
| Pata | Cuota catálogo | X/10 Iberia · Estrella Roja | Directos | Esperado | Colchón | p modelo | Respaldo |
|---|---|---|---|---|---|---|---|
| Goles total Menos 3,5 | 1,53 | 8/10 · 7/10 | 0 de 0 | 2,6 | +0,9 | 0,631 | regularidad (contexto dividido) |
| Córners total Menos 10,5 | 1,44 | 9/9 · 8/10 | 0 de 0 | 7,9 | +2,6 | 0,657 | regularidad |
| Remates de Iberia Menos 12,5 (máx. 12) | 1,45 | 7/9 · 7/8 | 0 de 0 | 9,71 | +2,79 | 0,651 | ambos (regularidad + contexto de dominio rival) |

Alertas del modelo: ninguna. Muestras de 9 y 8 en la tercera pata (a Iberia le falta el partido del 31-oct sin estadísticas; a Estrella Roja le faltan remates en 2 partidos), cumple por el criterio «n mínimo 7».

## Lectura del partido
- **Tabla / qué se juega:** Iberia 24º (4 pts, 3-5; justo en el corte del 24º); Estrella Roja 19º (5 pts, 7-7), zona de playoff y sin «necesidad de ganar» por la regla de posición. Modelo: 14 % Iberia · 20 % empate · 67 % Estrella Roja; goles esperados ≈ 2,6; Betano paga Estrella Roja 1,37. Importancia «normal».
- **Previa de Flashscore (Ryan Fisher):** «Gana Estrella Roja sin recibir gol» (Iberia no marca desde la jornada 4 y Estrella Roja tiene mucha más experiencia europea). Va **a favor** de goles Menos (Iberia aporta poco) y de «Iberia con pocos remates»; **en contra** de nada de lo que propongo, pero alimenta que Estrella Roja marque 3 si el partido se rompe.
- **Árbitro:** Marek Radina (Chequia), ValueStats: 106 partidos; muestra de 20: 4,38 amarillas + 0,20 rojas por partido (Sofascore: 131 partidos, 586 amarillas, 25 rojas). Es un árbitro de muchas tarjetas: **respalda tarjetas Más, no las patas que propongo**. Tarjetas total Más 3,5 @1,32 tiene Iberia 8/9 pero Estrella Roja 4/9 (no cumple) y conjunto 2–3 en Estrella Roja: no entra.
- **Once probable (Sofascore, sin confirmar):** Iberia 4-3-3 sin bajas (Makaridze; Kobuladze, Amisulashvili, Selimović, Jinjolava; Kardava, Dadiani, Kutsia; Cafe, Dzagania, Sikharulashvili). Estrella Roja 3-4-1-2 (Matheus; Gudelj, Gaštarov, Nakayama; Bajo, Krunić, Loizou, Lučić, Abu Fani; Kostov, Ivanić), solo sin Avdić; ni Arnautović, Dieng, Bukari ni Katai (que Betano lista en sus mercados de jugador) aparecen en el once probable: puede ser banca, no una baja.
- **Estilo (ficha):** Estrella Roja posesión 64 %, 18,9 remates, 12,2 remates dentro del área, xG 2,4 (serie inflada por la liga serbia: 8 de 10 partidos de liga/copa); Iberia concede 13,0 remates y 3,2 córners, y en Europa sus remates fueron 12 (Getafe), 5 (Copenhague) y 7 (Mjällby). Los partidos de Estrella Roja con 11+ córners totales fueron solo dos (13 en Gent y 16 contra OFK Belgrado); contra Escaldes fueron 9.
- **Qué falta:** buen contexto hay (Estrella Roja domina, árbitro de muchas tarjetas), lo que falta son líneas con «cumple» a cuota 1,30–1,55 y de familias distintas: el partido no es «flojo»; este trío sí.

## Qué respalda y qué contradice cada pata (y cómo la afecta el once)
1. **Goles total Menos 3,5 (máx. 3).** Respalda: Iberia 8/10 y Estrella Roja 7/10; la previa dice que Iberia no marca (0 goles en sus últimos 2). Contradice: Estrella Roja marcó 3+ en 5 de sus últimos 10 (serie inflada por liga), favorito al 67 %, y el mercado ya cobra 0,631 de p. **Once: a favor leve** (Estrella Roja sin ningún delantero de referencia en el once probable; si salen Arnautović o Dieng, pasa a neutro).
2. **Córners total Menos 10,5.** Respalda: Iberia 9/9; esperado 7,9. Contradice: Estrella Roja domina el territorio (5,6 córners propios de media, y 13 y 16 totales en dos partidos); es favorito y juega contra un rival que se encierra. **Once: sin efecto claro** (Estrella Roja 3-4-1-2 con carrileros).
3. **Remates de Iberia Menos 12,5 (máx. 12).** Respalda: Estrella Roja favorita al 67 % con 64 % de posesión; Iberia con 12, 5 y 7 remates en Europa; esperado 9,71. Contradice: muestras de 9 y 8; Iberia sacó 16 y 20 en dos partidos de liga georgiana. **Once: a favor** (4-3-3 de Iberia sin cambios, pero ante un rival que concede solo 7,8 remates de media).

**Pata más frágil:** goles total Menos 3,5 (p 0,631, colchón +0,9). **Más sólida por p:** córners total Menos 10,5 (0,657), aunque es la que más depende de que Estrella Roja no se vuelque. Pata de menor colchón (ficha, absoluto): goles total Menos 3,5 (+0,9); el colchón no predice cuál se cae.

## Conjunta frente al precio
- **X de 10 conjunto: Iberia 6 de 9 · Estrella Roja 5 de 8** (facilidad, no probabilidad; 9 y 8 partidos válidos).
- p del modelo conjunta = **0,270** (producto de las 3 p, independencia) frente a 1/producto de cuotas = 1/3,19 = **0,313** (como precio real no se leyó, uso el producto como techo; el precio real suele quedar igual o por debajo). Con cada pata 5 puntos peor: 0,212. Precio real: **sin leer**.
- Histórico propio: combinadas de 3 patas 111 de 381 (29 %); patas con cumple 72 % (n 994).

## Qué lo rompe
Estrella Roja gana 3-1 o 4-0 (goles Menos 3,5), se vuelca y saca 11+ córners (como en Gent o OFK Belgrado) o Iberia tira 13+ cuando se queda perdiendo y adelanta líneas (remates).

## Calidad: FLOJA
Sin precio real, p por debajo del producto de cuotas, conjunto 5 en Estrella Roja con muestras de 8 y 9, y las tres patas son «Menos» (caen juntas si el partido se rompe); solo la de córners tiene colchón holgado (+2,6).

## Por qué este trío y no los siguientes
- **Pool de `cand3` (único trío «cumple» del archivo):** goles Menos 3,5 + córners total Menos 10,5 + córners de Estrella Roja Menos 6,5 (10989780270 @1,44) · producto 3,17 · conjunto 6/9 y 5/10 · p 0,276 vs 0,315. **Repite familia** (dos de córners muy solapadas: Betano suele recortar el precio de patas parecidas) y no tiene mejor conjunto que el elegido; queda como alternativa sin precio.
- Goles Menos 3,5 + córners de Iberia Menos 4,5 + remates de Iberia Menos 12,5 · conjunto 5/9 y 5/8: peor conjunto.
- Goles + córners total + tarjetas total Más 3,5 (la pata que más respalda el árbitro): conjunto 7/9 en Iberia pero **2 de 9 en Estrella Roja**; no cumple.
- Goles + remates de Iberia (solo 2 patas): conjunto 6/9 y 6/8, pero precio ≈ 2,2 (producto 1,53 × 1,45), fuera del rango del formato.

## Alternativa (sin precio real)
Goles total Menos 3,5 (10357010678) + córners total Menos 10,5 (10961069612) + córners de Estrella Roja Menos 6,5 (10989780270): producto 3,17, conjunto 6/9 y 5/10. **Ninguna alternativa de Iberia tiene precio real leído.**

## Qué haría falta para recomendarlo
Pedir `mc-leg` del trío elegido (y del alternativo) y leer los onces oficiales. Con p independiente de 0,270, el trío solo igualaría el precio si la correlación positiva entre goles Menos, córners Menos y remates Menos fuera fuerte; esa correlación no está medida, así que hoy no hay datos para decir que se supera.

## Límites
Sin precio real; muestra de 9 y 8 en la tercera pata; once probable sin confirmar; una sola lectura del catálogo; series de Estrella Roja inflada por liga serbia; p conjunta = producto de p individuales.
