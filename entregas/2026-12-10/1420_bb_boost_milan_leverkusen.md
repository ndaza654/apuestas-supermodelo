# BB Boost · AC Milan–Sunderland y Leverkusen–Besiktas (Europa League, 15:00 Bogotá)

**Fecha y hora:** jueves 10-dic-2026, 14:20 (Bogotá). **Cuotas:** catálogo Betano 14:10; precio real del cupón (`mc-leg`) releído 14:17. **Onces:** oficiales de Sofascore leídos ≈14:12 (`jornadas/2026-12-10/onces_oficiales_1415.md`).
**Trabajo:** 8 agentes (córners, partido, tarjetas y goles/resultado de cada partido; archivos `agentes/<clave>_<mercado>_1415.md`), 150 + 8 candidatos del modelo y ~100 combos con precio real. Combos registrados en `bb/bb_boost_resumen.json` con ficha completa (`bb_ficha.py validar`: completos).
**Límites:** no hay directos en ninguno de los dos partidos; la serie de tarjetas son solo amarillas (Betano cuenta puntos); sin estadística por tiempo (no hay 1T/2T); el modelo no conoce los onces oficiales (usa lambdas de Betano del 9-dic); la p de «faltas de Besiktas Más 10,5» no está en el modelo (se estimó 0,65); reglas de tipsters sin resultados verificados.

## Enfoque de mercados
- **Milan–Sunderland:** pesan los mercados «de poco movimiento» (córners y tiros al arco de Milan Menos, saques de meta de Sunderland Menos) porque Milan rota (sin Tomori, Estupiñán, Modrić ni Pulišić; 3 centrales, Camarda de 9) y sus datos dan pocos córners y tiros al arco. Tarjetas pesan por el árbitro Siebert (5,06 amarillas por partido en UEFA). Goles y resultado no tienen ninguna línea ≥1,50 con 7 de 10 en ambos: no entran.
- **Leverkusen–Besiktas:** pesan los mercados de Besiktas «Más» (remates, faltas) y tiros al arco totales Más: Leverkusen domina, Besiktas necesita ganar y sale más ofensivo (sin Ndidi ni Vlahović). Goles y córners no tienen línea ≥1,50 con 7 de 10 en ambos.

## AC Milan – Sunderland
**BB Boost: SÍ cumple, pero el precio queda justo en 5,00 (reconfirmar antes de apostar).**
**Principal (precio real 5,00; pago con boost +25 % = 6,00):**
| Pata | Cuota cupón | X de 10 (Milan · Sunderland) | Efecto del once oficial |
|---|---|---|---|
| Córners Milan Menos 5,5 | 1,65 | 8 · 7 (cumple), colchón +0,7 | leve en contra: carrileros de 3-4-2-1 dan centros |
| Tiros al arco Milan Menos 5,5 | 1,67 | 7 · 7 (cumple), colchón +1,0 | a favor: sin Modrić/Pulišić y con Camarda de 9 |
| Saques de meta Sunderland Menos 8,5 | 1,91 | 8 · 6 (no cumple) | a favor: Sunderland más ofensivo y con la pelota arriba |
- **X de 10 conjunto:** AC Milan 4 de 10 · Sunderland 5 de 10.
- p del modelo 0,179 (estrés 0,161) contra equilibrio 0,167 → EV con boost **+7,4 %** (sin boost −10,5 %). Producto de cuotas 5,32 → precio real 5,00.
- **Qué lo rompe:** Milan domina con sus carrileros y tira o saca córners; dos patas son «Milan Menos» y caen juntas.
**Alternativa (5,00):** Tarjetas Más 3,5 @1,52 + Tiros al arco Milan Menos 5,5 @1,67 + Saques de meta Sunderland Menos 8,5 @1,91. Conjunto 2 · 4 de 10; solo 1 de 3 patas cumple. p 0,176, EV con boost +5,6 %. Sirve si no se quiere depender de los córners.

## Bayer 04 Leverkusen – Besiktas
**BB Boost: SÍ cumple (precio real ≥ 5,00 y cada pata ≥ 1,50), pero la pata de faltas está justo en 1,50.**
**Principal (precio real 5,00; pago 6,00):**
| Pata | Cuota cupón | X de 10 (Leverkusen · Besiktas) | Efecto del once oficial |
|---|---|---|---|
| Tarjetas total Más 3,5 | 1,55 | 6 · 7 (no cumple) | a favor leve: Besiktas obligado a ir; árbitro Schnyder 65 % sobre 3,5 |
| Tiros al arco total Más 9,5 | 1,67 | 7 · 8 (cumple) | mixto: Leverkusen sin Diaby/Tillman, Besiktas más abierto |
| Remates Besiktas Más 10,5 | 1,65 | 7 · 8 (cumple) | a favor: sin Ndidi, con Miretti, Poku y Trossard |
| Faltas Besiktas Más 10,5 | 1,50 | 7 · 8 (cumple) | leve en contra: sin Ndidi baja algo; Schnyder ≈26 faltas por partido |
- **X de 10 conjunto:** Leverkusen 3 de 10 · Besiktas 4 de 10.
- p estimada 0,142 (tres patas por el modelo = 0,218, por 0,65 de faltas) contra equilibrio 0,167 → EV con boost **−14,8 %**: el precio castiga que las patas vayan en la misma dirección. Se entrega porque es el combo mejor respaldado por datos y contexto, pero **no tiene ventaja de precio**.
- **Qué lo rompe:** Leverkusen mata el partido pronto y Besiktas se desinfla (pocos remates), o un árbitro permisivo con menos de 4 tarjetas.
**Alternativa (precio real 5,80):** Córners Leverkusen Más 5,5 @1,70 + tiros al arco total Más 9,5 + remates Besiktas Más 10,5 + faltas Besiktas Más 10,5. Conjunto 3 · 0 de 10 (Besiktas nunca concedió 6+ córners en 10 partidos); p 0,127, EV con boost −11,1 %.
**Combo con EV positivo del modelo que NO se recomienda:** Tarjetas Más 3,5 + Leverkusen Menos 2,5 goles + tiros al arco Besiktas Más 3,5 (precio real 5,50, p 0,164, EV +8,6 %): ninguna pata cumple el 7 de 10 y Leverkusen Menos 2,5 contradice el guion abierto (goles esperados ≈3,9).

## Lectura general
- Los precios reales de Betano bajan mucho cuando las patas se parecen: de ~100 combos con patas sólidas solo 7 (Milan) y 4 (Leverkusen) llegaron a 5,00.
- Milan–Sunderland es el único con ventaja medible, y delgada (+7 %). Leverkusen–Besiktas es el mejor respaldado por datos, pero por debajo del equilibrio del boost.
- Antes de apostar: reconfirmar en el cupón que el total siga ≥ 5,00 y cada pata ≥ 1,50 y que el boost sea +25 %.
