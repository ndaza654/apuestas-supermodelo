# Mini BB · Preston – Middlesbrough FC (Championship, 07:30 Bogotá, 12-dic-2026)

Fuentes: catálogo y precio real de Betano (`cand3`, leído 11-dic 19:45 Bogotá; una sola lectura, cuota por pata del cupón no leída; 14 tríos con precio, el resto sin precio y no elegibles); ficha de 10 partidos y directos (Sofascore, leída 11-dic ≈ 18:30 Bogotá); árbitro Corlett en ValueStats (leído ≈ 18:40) y Sofascore; once PROBABLE de Sofascore (sin oficial: sale ≈ 1 h antes, ≈ 06:30 Bogotá, y hay que releerlo antes de enviar); sin previa de Flashscore (la lista dice que solo hay texto generado con IA, no se recolecta). Las tarjetas son solo amarillas (Betano cuenta rojas como 2). En `cand3` los directos de las líneas por equipo salen en 0/0; aquí se usan los de la ficha (córners 4/6, goles de Middlesbrough 4/6).

## Principal: córners Preston Más 2,5 + goles Middlesbrough Menos 2,5 + tiros al arco totales Menos 11,5
- **Precio real 2,45** (producto de cuotas 1,34 × 1,50 × 1,32 = 2,65; Betano baja el precio al agrupar). Queda 0,05 por debajo del piso de 2,5 del formato.
- **X de 10 conjunto: Preston 6 de 10 · Middlesbrough FC 5 de 10** (en cuántos de sus últimos 10 se dieron las tres patas a la vez; verificado con `bb_conjunto.py`).
- **Calidad: media** (conjunto ≥ 5 en ambos, pero 5 en Middlesbrough no llega a «buena»; la p del modelo no alcanza 1/precio).
- p del modelo: 0,774 × 0,628 × 0,727 = 0,353 (producto; subestima la correlación entre patas) frente a 1/2,45 = 0,408. La p del córner lleva alerta (simulación 0,858 contra 0,697 del mercado): con la p del mercado el producto cae a 0,325, justo en el umbral de «precio bajo» (0,8/2,45 = 0,327). El informe trae 11 alertas (la simulación se aleja 17 a 35 puntos del mercado): las p conjuntas no son fiables.
- Historial: combinadas de 3 patas ≈ 28,5 % (119 de 417; 4+ patas 11,7 %); formato cuota27 con «cumple» 38,4 % contra 35,5 % del precio, sin significancia. «Real hasta hoy» de todas las líneas con cumple (no de estas cuotas): córners Más 82,5 % (n 3.156), goles Menos 87,0 % (n 4.361), tiros al arco Menos 80,4 % (n 2.820). Pata de menor colchón: goles Middlesbrough Menos 2,5 (+0,95). Las tres patas cumplen el 7 de 10 en ambos.

### Pata 1 · Córners Preston Más 2,5 @1,34 (respaldo: ambos)
- Preston 7/10, Middlesbrough (concede) 7/10, directos 4/6, esperado 4,15 (Preston 4,6 a favor, Middlesbrough concede 3,7), colchón +1,65.
- Regularidad: Preston saca 3+ en 7 de 10 (8, 2, 3, 3 y 6 en casa: 4 de 5); Middlesbrough concede 3+ en 7 de 10 (6, 6, 5, 3 y 2 fuera: 4 de 5). Directos de Preston 3, 3, 6, 2, 2, 3.
- A favor: Preston 24º necesita ganar y, si va por detrás, empuja y centra (contexto: «necesita ganar»); en 9 partidos con rival de 17+ remates Preston sacó 3+ córners en 6; en los 7 partidos de Middlesbrough con 16+ remates el rival sacó 3+ en 4.
- En contra: es el equipo débil, no el dominador (`estrategias/corners.md`, punto 5: los córners del dominador son los que tienen sentido; origen: lección 4-nov); Preston se quedó en 2 córners ante Norwich (2-13), West Ham (2-14) y Wrexham (2-8) y en 3 ante Southampton y Sheffield United; Middlesbrough concede solo 3,7; alerta del modelo; 7/10 y 7/10 es el mínimo para «cumple». Sin posesión ni centros recolectados (puntos 1 y 2 de la ficha de córners sin dato).
- Once probable: sin efecto claro (Preston 3-4-2-1 con Burgzorg como único F; ausentes Offiah, Kenny y Erabi —el archivo no da su posición— y Lindsay en duda).

### Pata 2 · Goles Middlesbrough Menos 2,5 @1,50 (respaldo: regularidad)
- Preston (concede) 8/10, Middlesbrough 8/10, directos 4/6, esperado 1,55, colchón +0,95.
- A favor: Middlesbrough marca 1,7 y solo hizo 3+ ante Charlton (3) y Bolton (5); Preston concede 1,4 y 3+ solo ante Sheffield United y Wrexham; fuera de casa Middlesbrough hizo 2, 0, 0, 0 y 5 (4 de 5 con 2 o menos); bajas de Middlesbrough (Ayling, Peart-Harris, McGree, Lankshear) y un solo delantero probable de Preston.
- En contra: los dos 0-4 de los directos (enero-2026 y nov-2023, xG 2,72 y 3,04); xG reciente de Middlesbrough 2,0 por partido (20,0 en 10) contra 17 goles, y Preston concede xG 2,0 (19,8) contra 14 goles: la regresión pide más goles de lo que dice la serie; el árbitro dio 7 penales en 20 partidos; Middlesbrough favorito al 67 %; colchón de solo 0,95.
- Once probable: a favor (leve): Middlesbrough 4-2-3-1 con Conway y Joseph pero sin cuatro jugadores.

### Pata 3 · Tiros al arco totales Menos 11,5 @1,32 (respaldo: ambos)
- Preston 10/10, Middlesbrough 8/10, directos 6/6, esperado 8,4, colchón +3,1.
- A favor: totales de los partidos de Preston 4, 9, 7, 11, 6, 10, 7, 6, 9 y 7 (máximo 11); Middlesbrough superó 11 solo en 2 de 10 (16 y 15, hace 7-8 semanas); directos 9, 5, 10, 7, 7 y 8; Preston hace 2,4 al arco por partido y Middlesbrough concede 3,0; p del modelo 0,727 igual a la del mercado (0,731), sin alerta; Preston con un solo F probable.
- En contra: Preston necesita ganar; Middlesbrough lleva 6,2 al arco por partido (8 en West Ham, 12 en Bolton y Cardiff) y Preston concede 5,2; si Middlesbrough se adelanta y el partido se abre, 12+ es posible.
- Once probable: a favor (leve): Preston con un solo F y tres ausentes, Middlesbrough con cuatro bajas.

### Mejor y peor pata (por regularidad y contexto)
- **Mejor: pata 3 (tiros al arco totales Menos 11,5).** Regularidad (10/10 y 8/10, directos 6/6, colchón +3,1) y contexto (Preston de un solo delantero y 2,4 al arco por partido) apuntan al mismo lado, sin alerta; aguanta tanto un 0-4 como un 1-1.
- **Peor: pata 1 (córners Preston Más 2,5).** Mínimo de regularidad en ambos (7/10), única con alerta del modelo y contexto partido en dos: Preston empuja por necesidad, pero dominado se quedó en 2 córners tres veces y es el equipo débil. Segunda más débil: goles de Middlesbrough (colchón +0,95, xG por encima de la serie, dos 0-4 en los directos).

### Contexto
Championship, jornada 21: Preston 24º (14 pts, 20-34) en casa contra Middlesbrough 2º (39 pts, 37-23). Preston necesita ganar (lectura propia por zona de descenso, no dato de la fuente); Middlesbrough sin presión; ni derbi ni decisivo; sin rotación anunciada. Modelo 13 % / 20 % / 67 %. Directos: 2 Preston, 2 Middlesbrough, 2 empates. Árbitro Corlett: ValueStats 20 partidos con 4,7 amarillas y 0 rojas, 70 % de sus partidos con más de 3,5 tarjetas, 7 penales en 20; Sofascore 91 partidos con 438 amarillas. Los factores de `contexto/` están escritos para Más: para las dos patas de Menos se leen al revés (p. ej. «los datos esperan 8,4 tiros al arco» apoya la pata 3).

### Qué lo rompe
Middlesbrough se adelanta pronto y golea como en los dos 0-4 de los directos (caen goles y, con Preston pasivo, también sus córners: el mismo guion «Middlesbrough domina»), o el partido se abre con 12+ tiros al arco.

### Por qué este trío y no otro
Es el de mejor conjunto entre los 14 con precio real (6/5, suma 11, empatado en suma con el de goles totales Menos 3,5 de 2,40 que va 5/6) y el más cercano al rango de precio; las tres patas cumplen, de tres familias, sin patas de remates/tiros Menos de un equipo. Frente a goles totales Menos 3,5, la pata de goles de Middlesbrough tiene mejor regularidad (8/8 contra 7/8) y directos (4/6 contra 3/6). Los tríos de 2,65 a 3,05 bajan a conjunto 5/5 o menos; los que no llevan córners (2,10 a 2,37) quedan bajo el rango y apilan el mismo guion cerrado (goles Menos + tiros Menos + remates Menos); los dos con tiros al arco y remates de Preston Menos a la vez rompen la regla de una sola pata de ese tipo.

## Alternativa: córners Preston Más 2,5 + goles Middlesbrough Menos 2,5 + tiros al arco Preston Menos 4,5
- Precio real **3,05** (producto 2,91; Betano paga más que el producto porque córners Más de Preston y tiros al arco Menos de Preston van en direcciones opuestas), conjunto **Preston 5 de 10 · Middlesbrough 5 de 10**, calidad media, p modelo 0,316 contra 1/3,05 = 0,328 (la más cercana al precio de los 14).
- Pata nueva @1,45: 9/10 y 9/10, directos 6/6, esperado 2,7, colchón +1,8 (Preston solo pasó de 4 tiros al arco una vez, con 6; Middlesbrough concede más de 4 una vez). Costo: conjunto menor y una tensión de guion («Preston empuja» contra «Preston no remata»).
- Otros con precio real: goles totales Menos 3,5 + córners Preston Más 2,5 + tiros al arco totales Menos 11,5 @2,40 (5/6); goles totales Menos 3,5 + córners + tiros al arco Preston Menos 4,5 @2,82 (5/5).
- Sin precio leído (no elegible tal cual): cambiar córners por tarjetas totales Más 2,5 @1,40. Preston 8/10 y Middlesbrough 6/10 (no cumple), directos 5/6, esperado 4,4, árbitro de 4,7 amarillas por partido y Preston necesitado; conjunto con goles de Middlesbrough Menos 2,5 + tiros al arco totales Menos 11,5: Preston 7 de 10 · Middlesbrough 4 de 10. Habría que leer su precio real en Betano.

## No pude evaluar
Once oficial; cuota por pata del cupón; precio de tríos fuera de los 14; posesión y centros (para córners); posición de los ausentes (el archivo no la trae); faltas del árbitro (ValueStats las pide con cuenta); la lectura de precio es de las 19:45 del 11-dic y debe releerse junto al once oficial.
