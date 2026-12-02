# Cómo armo combinadas entre partidos (protocolo; desde el 1-dic-2026, tras C1–C3)
Origen: `entregas/2026-12-01/2150_reflexion_combinadas_1dic.md`. Hipótesis y reglas «en observación» hasta tener n ≥ 25; la regla de leer `registro/aprendizaje_combos.json` antes de armar sigue vigente.
1. **Contexto primero:** solo entran partidos con `notas/<clave>.json` (qué se juega, bajas/once, árbitro, `guion`). Sin eso, el partido es «reserva» aunque la ficha dé 10/10. El 1-dic, 13 de 18 patas eran de partidos sin contexto.
2. **Lectura del usuario por partido** (quién domina, portero rival, físico) y 1 pata de jugador/portero cuando el contexto la respalda (`lectura_usuario.md`).
3. **Familias distintas** por boleto y máximo 2 patas de conteo Más de córners/tarjetas (hipótesis: el 1-dic córners y tarjetas quedaron 1,4–1,6 bajo lo esperado y fueron 3 de las 5 caídas).
4. **Sin etiquetas por colchón** («más segura / más débil»): no predice cuál cae. Se informa cuota, «cumple», contexto y dependencia de guion.
5. **Línea una unidad más segura al lado de cada pata**, con su cuota real de Betano o «no ofrecida» (en ligas menores la línea mínima suele ser la que ya se juega). El cambio pago/probabilidad lo decide el usuario.
6. **Probabilidad honesta del boleto:** 6 patas ≈ 14–19 % de darse y ≈ 33–36 % de quedar «a una»; 3 patas ≈ 38 %; 2 patas ≈ 52 %. Se dice una vez, sin sermón (decisión del 25-nov).
7. La esperanza de la ficha se infla en bandas altas (córners esperado 10–12 → real 9,9; goles ≥ 3,5 → 3,3): no tomar un colchón grande como margen real.

## Modo criterio libre (desde el 1-dic-2026 21:42; el usuario no da cuota, partidos ni mínimos)
- **Qué se hace:** para todos los partidos del bloque que pida, leer contexto (tabla, qué se juega, once/bajas, árbitro, `guion`) y descartar los que no lo tengan; de los que quedan, armar la mezcla que el histórico respalda: 1–2 BB de un solo partido a fondo (precio real `mc-leg`, X de 10 conjunto) + combinadas de 2–3 patas entre partidos de familias distintas + sencillas si una línea tiene p alta y contexto claro; decir «no jugar» donde no hay respaldo.
- **Qué se entrega:** por boleto, patas con cuota, p conjunta honesta (y la de «quedar a una»), monto sugerido en unidades (1 u = 3.700 COP), la línea una unidad más segura con su cuota real, y de qué guion depende cada pata.
- **Registro:** cada boleto sale al chat solo después de quedar en `bb/bb_boost_resumen.json` o `combinadas_enviadas_HHMM.json` con `modo: criterio_libre`; el balance compara estos boletos con los que arma el usuario solo (aciertos, plata, número de patas).
- **Límite:** la rapidez y la consistencia son la ventaja; no hay ventaja demostrada sobre el precio (ver «Hallazgos 4–18 nov»). Primer día de prueba: 2-dic.
