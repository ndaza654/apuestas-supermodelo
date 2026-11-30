# BB Boost · regla corregida (≥ 1,50 y ≥ 5,00) y cuota 5 de Espanyol–Getafe
Fecha y hora: 30-nov-2026 12:35 (Bogotá). Precios: Betano `mc-leg` leídos 12:27 (pata del catálogo 12:20). Límites: onces oficiales sin publicar (~14:00); p de Soria estimada (modelo de jugador sin validar); el % del boost se lee en el cupón.

## Regla corregida (usuario, 12:23)
Cada pata **≥ 1,50** y cuota total **≥ 5,00** son «igual o mayor». Un 5,00 justo cumple. Lo que cuenta es el precio REAL del cupón. Se quitó el «margen» (≥ 1,51 y ≥ 5,05). Corregido en: `CLAUDE.md`, `docs/GUIA_PARA_CHATS_NUEVOS.md`, `recoleccion/bb_precios.py` (el filtro de patas sólidas usaba `>`), `recoleccion/plantillas_v2/analisis_partido.html`, página BB Boost del dashboard (`dashboard/v2/pag_bb.js`) y los textos de condiciones de `jornadas/*/bb/bb_boost_resumen.json`.
Antes dije que el trío «se quedaba en 5,00 justo y no cumplía»: con la regla correcta SÍ cumple.

## Espanyol–Getafe (15:00), 3 patas con precio real ≥ 5,00
| Combo | Precio real | p | Pago con +25 % | EV con boost |
|---|---|---|---|---|
| **Tarjetas Más 5.5 (1,65) + Córners Más 9.5 (2,07) + Tiros al arco Más 6.5 (1,53)** | 5,00 | ≈ 17,3 % | 6,00 | ≈ +4 % |
| Tarjetas Más 5.5 + Córners Más 9.5 + Soria atajadas 3+ (1,75) | 5,70 | ≈ 17,5 % (estimada) | 6,875 | ≈ +20 % (estimado) |
| Tarjetas Más 5.5 + Córners Más 8.5 + Tiros al arco Más 7.5 (1,95) | 5,00 | ≈ 16,7 % | 6,00 | ≈ 0 % |
Equilibrio con +25 %: 16,7 % (5,00) / 14,5 % (5,70). Las de 4 patas anteriores siguen (5,30 y 6,40).
Respaldo de la primera: árbitro Sánchez Martínez 5,6 puntos de tarjeta por partido (superó 5,5 en 60 %); Espanyol con más de 9,5 córners en sus últimos 7 y directos con 11,2; tiros al arco Más 6.5 con 9 de 10 y 9 de 10 (cumple). Débil: córners Más 9.5 solo 7 y 5 de 10 (no cumple, colchón +1,2) y tarjetas 8 y 6; solo 1 de 3 patas cumple el 7 de 10. Los tríos con más patas «cumple» (tiros al arco 6.5 + remates de Getafe 9.5 + otra) no llegan a 5,00 real (3,5–4,35). Lotería: stake mínimo.
Registrado en `jornadas/2026-11-30/bb/bb_boost_resumen.json`.

## Cagliari–Milan: ¿hay algo mejor a cuota 5? (12:35, precios mc-leg)
Se probaron ~65 tríos con precio real. Los de más probabilidad conjunta (goles Más 2.5, ambos marcan, gana Milan, goles del Milan: p ≈ 27–30 %) tienen las patas muy correlacionadas y Betano los paga entre 3,0 y 4,1: no llegan a 5,00. Entre los que sí llegan, nada supera claramente al principal:
- Principal releído: Tarjetas Menos 3.5 + Milan tiros al arco Más 4.5 + Cagliari córners Menos 3.5 = **5,00** (antes 5,10: córners de Cagliari bajó de 2,05 a 2,00), p ≈ 19,1 %.
- Variante: Tarjetas Menos 3.5 + **Córners Milan Más 4.5** + Cagliari córners Menos 3.5 = 5,10, p ≈ 19,4 % (igual dentro del ruido).
- Otros con precio ≥ 5,00 pero menos probables: Tarjetas Menos 3.5 + tiros al arco Más 7.5 + Cagliari córners Menos 3.5 = 5,10 (18,8 %); + gana Milan + Caprile 4+ = 5,80 (15,6 %); Tarjetas Menos 3.5 + gana Milan + Cagliari córners Menos 3.5 = 6,20 (15,6 %).
Conclusión: el principal se mantiene.
