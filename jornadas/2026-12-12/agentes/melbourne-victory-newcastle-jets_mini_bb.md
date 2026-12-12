# Mini BB · Melbourne Victory – Newcastle Jets (A-League, 03:40 Bogotá del sábado 12-dic-2026)

Fuentes: catálogo y precio real de Betano (`cand3`, mc-leg leído 11-dic 19:45 Bogotá; una sola lectura, cuota por pata del cupón no leída; cuotas de la ficha leídas ≈ 18:25); ficha de 10 partidos por equipo y 6 directos (Sofascore); notas y contexto del repo (tabla de Sofascore, 11-dic ≈ 18:30). **Sin once ni ausentes en Sofascore** (se guardó toda la plantilla en el historial de jugadores; el once oficial sale ≈ 1 h antes, ≈ 02:40 Bogotá, y no se ha leído). **Árbitro sin anunciar** (uno de los 14 partidos sin árbitro de la jornada; sin dato de ValueStats). Sin previa de Flashscore guardada para este partido. Las tarjetas son solo amarillas (Betano cuenta la roja como 2).

Límites de los datos que cambian la lectura:
- Las dos series de 10 mezclan A-League con Champions asiática: Melbourne con Persib, Seoul y Viettel; Newcastle con Kobe, Kashiwa, Shanghai Port, Kyoto, Gamba y Kashima. Newcastle concedió 1-7, 2-5 y 1-3 con japoneses, lo que infla lo que «concede» en tiros, goles y remates (6,1 tiros al arco, 3,0 goles). En A-League puro son 6 partidos de Melbourne y 4 de Newcastle.
- El `cand3` trae los directos de las patas de equipo (local, visitante) en 0/0 por un fallo del cálculo; en este informe se usan los de la ficha (3/6, 6/6 y 4/6).
- La tabla dice 6 partidos para Melbourne y 4 para Newcastle: es un desfase por la Champions asiática; «Newcastle necesita ganar» es lectura del repo desde su posición (11º de 12), no un dato de la fuente.

## Principal: córners Menos 12,5 + tiros al arco Melbourne Menos 6,5 + tarjetas Newcastle Menos 2,5
- **Precio real 2,65** (producto de cuotas 1,31 × 1,47 × 1,40 = 2,70; Betano baja el precio al agrupar).
- **X de 10 conjunto: Melbourne Victory 6 de 10 · Newcastle Jets 7 de 10** (en cuántos de sus últimos 10 se dieron las tres patas a la vez; es facilidad, no probabilidad). Melbourne falla con Sydney (3 amarillas del rival), Seoul (7 tiros al arco), Adelaide (3 amarillas) y Wellington (13 córners); Newcastle falla con Kyoto (14 córners), Gamba (7 tiros del rival) y Kashima (10): las tres veces, contra japoneses de Champions. En A-League puro Newcastle da 4 de 4 y Melbourne 3 de 6.
- **Calidad: media** (conjunto ≥ 6 en ambos, pero la p del modelo no alcanza 1/precio).
- p del modelo: 0,7207 × 0,6517 × 0,6847 = **0,322** (producto; subestima la correlación entre córners y tiros al arco, que bajan juntos) frente a 1/2,65 = **0,377**. Es el 85 % de lo que exige el precio: no entra en «precio bajo» (< 80 %), pero tampoco llega a «buena». Ninguna de las tres patas trae alerta del modelo; la tasa histórica en clubes (semáforo, no recorta p) da 85 % a favor en córners, 73 % sin discrepancia en tiros al arco y 68 % sin discrepancia en tarjetas.
- Historial: combinadas de 3 patas ≈ 28,5 % de acierto (119 de 417; 4+ patas 11,7 %); regla activa «todas las patas con cumple»: las tres cumplen; formato cuota27 con cumple 38,4 % contra 35,5 % del precio, sin significancia.

### Pata 1 · Córners totales Menos 12,5 @1,31 (respaldo: regularidad; contexto mixto)
- Regularidad: Melbourne 9/10, Newcastle 9/10, directos 4/6, esperado 9,5 (4,7 + 4,8), colchón +3,0. p modelo 0,72.
- A favor: solo 1 de 10 de cada equipo pasó de 12 (Wellington 13, Kyoto 14); en A-League los totales de Melbourne fueron 6, 6, 10, 8, 6 y 13 y los de Newcastle 11, 10, 12 y 11; 4 de 6 directos por debajo (14, 14, 11, 10, 10, 8).
- En contra: Newcastle necesita ganar y empuja y centra si va perdiendo; dos directos llegaron a 14 y su promedio (11,2) está sobre el 9,5 esperado; no hay línea más segura con cuota útil (13,5 paga 1,19). Estilo de juego (posesión, centros): sin dato en esta recolección.
- Once: sin dato (sin once publicado); no cambia por sí solo un total de córners.

### Pata 2 · Tiros al arco Melbourne Menos 6,5 @1,47 (respaldo: regularidad)
- Regularidad: Melbourne 9/10, Newcastle concede ≤ 6 en 7/10, directos 3/6, esperado 4,55 (3,0 a favor de Melbourne y 6,1 en contra de Newcastle), colchón +1,95. p modelo 0,65.
- A favor: Melbourne hizo 7+ en 1 de 10 (3,0 de media; 2,8 en sus 6 partidos de A-League); de los 4 partidos de A-League de Newcastle, 3 concedieron 4 o menos (Perth 3, Wellington 4, Macarthur 4, Central Coast 5) y las tres veces que concedió 7+ fueron con japoneses (15, 10, 7).
- En contra: en 3 de 6 directos Melbourne llegó a 7+ (7, 9 y 8, todos de 2023 a 2025, otras plantillas); el guion lo da como el que domina y Newcastle concede 16,9 remates por partido; si Newcastle se adelanta o va perdiendo, el partido se abre.
- Once: sin dato, pero es la pata que más depende de él (delantero y extremos titulares de Melbourne); releerlo antes de enviar.

### Pata 3 · Tarjetas Newcastle Menos 2,5 @1,40 (respaldo: ambos)
- Regularidad: Melbourne concede ≤ 2 en 7/10, Newcastle 9/10, directos 6/6, esperado 1,7, colchón +0,8. p modelo 0,68.
- A favor (contexto): Newcastle sacó 3+ amarillas en 1 de 10 (1,5 de media; 1,25 en A-League); en los 6 directos tuvo 2 o menos; faltas esperadas bajas (20,6; ≤ 21 baja las tarjetas); Melbourne concede 1,9 amarillas por partido.
- En contra: la serie solo cuenta amarillas y la roja suma 2 en Betano (una roja de Newcastle persiguiendo el marcador la rompe); árbitro sin anunciar, así que no se puede leer su promedio (la ficha de tarjetas pide mirarlo primero); colchón +0,8, el menor del trío; Melbourne concede 3 amarillas en 3 de 10 (Sydney, Seoul, Adelaide).
- Once: sin dato (laterales y mediocampistas de contención de Newcastle).

## Mejor y peor pata (por regularidad y contexto, no por p del modelo)
- **Mejor: pata 1 (córners Menos 12,5).** La regularidad más sólida (9/10 y 9/10), el mayor colchón (+3,0) y la que menos depende del once; el contexto es mixto (Newcastle empuja) pero el esperado queda 3 córners por debajo.
- **Peor: pata 2 (tiros al arco Melbourne Menos 6,5).** Directos 3/6 en 7+, el guion que da a Melbourne como el que domina, la única pata que depende de cómo ataque un solo equipo y sin once publicado. La pata 3 es la segunda más débil por el colchón +0,8, el árbitro sin anunciar y el riesgo de roja.

## El combo
Los tres «Menos» son de partido de bajo volumen: comparten guion y caen juntos si el partido es de ida y vuelta, como los directos (4,3 goles y 11,2 córners de promedio; 14 córners en 2 de 6). La tarjeta de Newcastle es la más independiente de las tres. No hay pata de jugador (sin once publicado: regla de jugadores). El guion automático dice «domina el local, ritmo abierto»; es una lectura derivada de los goles esperados (3,4), no escrita a mano, y se tensa con las patas 1 y 2; su propia predicción de córners es Menos 11,5 (@1,52), en línea con la pata 1. Ambos marcan Sí (@1,45; 8/10 y 8/10, directos 5/6, cumple) es la otra pata del guion, pero está en la familia goles y no entró al pool con precio real.

## Qué lo rompe
Un partido de ida y vuelta que lleve los córners a 13+ y a Melbourne a 7+ tiros al arco (dos patas a la vez), o una roja o una tercera amarilla de Newcastle persiguiendo el marcador.

## Por qué este trío y no otro
Es el único del pool con conjunto ≥ 6 en ambos equipos y precio real 2,65 dentro de la ventana 2,5–3,2. Los otros siete tienen al menos un equipo en 3–5 de 10: los cuatro con tarjetas totales Más 2,5 dejan a Newcastle en 3–5; el que cambia solo córners 12,5 por 11,5 (precio real 3,05) queda 5/10 y 6/10; el de córners 11,5 + tiros al arco Newcastle + tarjetas Newcastle pone dos patas del mismo equipo y deja a Melbourne en 4/10. Con un solo trío con conjunto de 6, no hay señal clara de que sea mucho mejor que los demás; se elige por regularidad, contexto y precio, y se dice que la calidad es media.

## Alternativa: córners Menos 11,5 + tiros al arco totales Menos 11,5 + tarjetas Newcastle Menos 2,5
- Precio real **2,87** (producto 2,94), conjunto **Melbourne 5 de 10 · Newcastle 8 de 10**, calidad media (p modelo 0,292 frente a 1/2,87 = 0,348).
- Cambia los tiros de un solo equipo por los tiros al arco totales Menos 11,5 @1,38: 10/10 y 9/10, esperado 8,4, colchón +3,1, directos 3/6, tasa histórica 88 % a favor; no depende de cómo ataque Melbourne. A cambio, córners baja a 11,5 @1,52 (7/10 y 8/10, colchón +2,0, directos 4/6) y el conjunto de Melbourne baja a 5.
- Variante sin precio real leído: córners 12,5 + tiros al arco totales 11,5 + tarjetas Newcastle 2,5 tiene conjunto Melbourne 6/10 y Newcastle 9/10 (producto 2,53); no se leyó su precio, así que no se recomienda sin releerlo.

## No pude evaluar
Once oficial y probable (Sofascore no los publica), ausentes, árbitro (sin anunciar), posesión y centros, cuota por pata del cupón, previa de Flashscore (no hay), directos de equipo en el `cand3` (en 0/0, se usaron los de la ficha) y p del modelo conjunta real (solo el producto de las tres).
