# Mini BB · Queens Park Rangers – Watford (Championship, 07:30 Bogotá, 12-dic-2026)

Fuentes: catálogo y precio real de Betano (`cand3`, leído 19:44–19:45 Bogotá del 11-dic; una sola lectura, cuota por pata del cupón no leída); ficha de 10 partidos (Sofascore, cuotas de las 18:25); árbitro en ValueStats (18:38) y Sofascore; once PROBABLE de Sofascore (18:30, `confirmada: false`; el oficial sale ≈ 06:30 Bogotá y está pendiente); sin previa de Flashscore (solo texto de IA, no se recolecta); sin posesión ni centros (estilo de juego sin datos). Las tarjetas son solo amarillas (ninguna pata es de tarjetas).
**Directos:** en `cand3` las patas de equipo (córners de Watford, goles, tiros al arco y remates de QPR) salen con directos [0,0]. Los 6 directos sí tienen estadística en `sofascore/…json`; los recalculé con QPR como primer valor y coinciden con la tabla de la ficha (5/6, 5/6, 5/6 y 6/6). El «directos» del trío sale de ahí.

## Principal: córners Watford Más 2,5 + goles QPR Menos 2,5 + tiros al arco QPR Menos 7,5
- **Precio real 2,37** (producto de cuotas 1,40 × 1,44 × 1,32 = 2,66; Betano lo comprime por la correlación goles–tiros). Queda 0,13 por debajo de la banda 2,5–3,2 del formato: se declara, no se baja el criterio en silencio.
- **X de 10 conjunto: Queens Park Rangers 6 de 10 · Watford 6 de 10** (en cuántos de sus últimos 10 se dieron las tres patas a la vez; `bb_conjunto.py`, igual que `cand3`).
- **Calidad: media** (conjunto ≥ 6 en ambos, pero p modelo 0,356 < 1/precio = 0,422; no es «precio bajo»: 84 % de 1/precio, umbral 80 %).
- p del modelo: córners 0,7464 × goles 0,6653 × tiros al arco 0,7162 = 0,356 (producto; subestima la correlación entre goles y tiros al arco de QPR). La pata de córners trae alerta del modelo (simulación 16 pts lejos del mercado): la p conjunta no es fiable.
- Historial: combinadas de 3 patas 119 de 417 (28,5 %), 4+ patas 28 de 239; regla activa «todas las patas con cumple» (las tres cumplen; 71 % contra 52 % de las que no); formato cuota27 con cumple 38,4 % contra 35,5 % del precio, sin significancia. Pata de menor colchón: goles QPR Menos 2,5 (+1,2).

### Pata 1 · Córners Watford Más 2,5 @1,40 (respaldo: ambos, con reservas)
- Regularidad: Watford 7/10, QPR concede 7/10, directos 5/6 (3, 2, 6, 7, 4, 8), esperado 4,1, colchón +1,6. Cumple justo.
- A favor: Watford sacó 4,2 por partido y QPR concede 4,0; Watford (21º, 17 pts) necesita ganar y, si va perdiendo, empuja y centra; el modelo da 64 % a QPR, así que Watford irá por detrás más veces de las que no.
- En contra: desglose por sede: Watford de visitante sacó 3, 8, 1, 2, 2 (3+ en 2 de 5) y QPR en casa concede 5, 4, 2, 1, 8 (3+ en 3 de 5); alerta del modelo en esta línea; historial propio «Más de un equipo que perdió» 2 de 11 (n chico); si QPR marca pronto, baja el ritmo del favorito.
- Once probable: sin efecto claro. Watford 4-3-3 con seis bajas (Zemura, Diatta, Bola, Chikovani, Maamma, Coulibaly; sin motivo ni posición en el archivo) y varios del once con pocos minutos recientes (Vata, Doumbia, Payero). Pendiente oficial.

### Pata 2 · Goles QPR Menos 2,5 @1,44 (respaldo: regularidad)
- Regularidad: QPR 9/10, Watford concede 2 o menos en 7/10, directos 5/6 (QPR 2, 1, 3, 0, 1, 0), esperado 1,3, colchón +1,2.
- A favor: QPR marca 1,2 por partido (0, 0, 1 en los últimos 3); en casa 0, 1, 2, 1, 5; solo el 5-0 a Swansea pasó de 2; Watford concede 1,4 por partido.
- En contra: Watford de visitante concedió 3, 0, 4, 3, 1 (3+ en 3 de 5); el modelo da 2,0 goles a QPR y 3,0 al partido; Watford necesita ganar y abre el segundo tiempo; Backhouse pitó 4 penales en 20 partidos; QPR con cinco bajas (posición y motivo no leídos).
- Once probable: en contra (leve). QPR 4-4-2 con Kone y Burrell arriba (Burrell jugó 5 de 10) y bajas Lloyd, Mbengue, Cirkin, Clarke-Salter y Poku.

### Pata 3 · Tiros al arco QPR Menos 7,5 @1,32 (respaldo: regularidad)
- Regularidad: QPR 10/10, Watford concede 9/10, directos 5/6 (QPR 8, 3, 5, 1, 7, 1), esperado 4,1, colchón +3,4.
- A favor: QPR hizo 4,0 por partido con máximo 7 en los 10 y nunca más de 5 en casa (4, 3, 4, 5, 5); Watford concede 4,2 y solo Sheffield le hizo 9.
- En contra: cuota baja (1,32) y por debajo de la justa del modelo (72 %); QPR es favorito (64 %), el modelo le espera 6,1 tiros al arco y 17,6 remates, y Watford concede 1,8 de xG por partido contra 1,6 que genera QPR; en 1 de 6 directos llegó a 8; si se adelanta pronto y Watford se abre, sube su volumen.
- Once probable: sin efecto (el 4-4-2 no cambia que su máximo reciente es 7).

### Mejor y peor pata (por regularidad y contexto)
- **Mejor: pata 3 (tiros al arco QPR Menos 7,5).** QPR 10/10 y Watford 9/10, colchón +3,4 (el mayor), directos 5/6 y en casa nunca pasó de 5; depende poco de que Watford empuje o de que haya goles.
- **Peor: pata 1 (córners Watford Más 2,5).** Cumple justo (7 y 7), Watford de visitante sacó 3+ córners en 2 de 5, hay alerta del modelo y el historial propio de ese guion es 2 de 11; solo la apoya que Watford necesita ganar.

### Contexto
QPR 10º (29 pts, 27-22) en casa contra Watford 21º (17 pts, 17-33), que necesita ganar; no es derbi ni decisivo, sin rotación anunciada; modelo: QPR 64 %, empate 21 %, Watford 15 %; gol de QPR antes del 35′ 46 %. Árbitro Backhouse (ValueStats: 20 partidos con 4,4 amarillas y 0,1 rojas, 4 penales; 122 partidos con 4,26 amarillas); no afecta a ninguna pata salvo el riesgo de penal en goles. Sin previa humana de Flashscore y sin posesión ni centros recolectados.

### Qué lo rompe
QPR se adelanta pronto y el partido se abre: 3+ goles de QPR y 8+ tiros al arco suyos caen juntos (mismo guion; el modelo da 46 % al gol temprano). O Watford se queda en 0-2 córners, como en 3 de sus 5 salidas.

### Por qué este trío y no otro
Es el de mejor conjunto de los 11 con precio real (6 y 6; los demás 5 y 5 o 5 y 6) y trae tres familias distintas (córners, goles, tiros al arco) con una sola pata de tiros al arco Menos de un equipo. Costo: goles QPR Menos y tiros al arco QPR Menos comparten guion (QPR produce poco), pero el pool con «cumple» solo tiene 6 patas (5 Menos y 1 de córners), así que cualquier trío comparte guion; las otras patas con cuota 1,30–1,55 y cumple no existen (goles Watford Menos 1,5 @1,27, córners Más 7,5 @1,25 y remates Watford Más 7,5 @1,24 quedan bajo 1,30). Los tríos de 2,00 a 2,12 llevan dos patas de remates/tiros Menos de QPR (regla del 25-nov) y tienen precio bajo.

## Alternativa: córners Watford Más 2,5 + goles QPR Menos 2,5 + tiros al arco totales Menos 10,5
- Precio real **2,60** (producto 2,82), dentro de la banda; conjunto **QPR 5 de 10 · Watford 5 de 10**, calidad media (p modelo 0,333 contra 1/2,60 = 0,385).
- Pata nueva @1,40: QPR 9/10, Watford 7/10, directos 4/6, esperado 7,65, colchón +2,9; el modelo espera 9,3 tiros al arco totales. Depende de los dos equipos (Watford sí remata si necesita ganar): menos sólida que la de QPR sola, un punto menos de conjunto y 0,23 más de precio.
- Otra opción en banda: córners + goles QPR Menos 2,5 + remates QPR Menos 19,5 @2,62 (conjunto 5 y 6), pero «remates Menos bajo 1,50» está vigilado en contra en el registro.

## No pude evaluar
Once oficial (≈ 06:30 Bogotá); posición y motivo de las bajas; cuota de cada pata en el cupón; p del modelo fiable para córners (alerta); posesión y centros (córners); previa humana de Flashscore (no hay); directos de `cand3` en [0,0] en patas de equipo (recalculados de Sofascore).
