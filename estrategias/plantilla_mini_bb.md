# Plantilla fija de entrega: mini BB de un partido (formato `cuota27`, cuota ≈ 3, sin boost)

**Formato COMPACTO** (pedido del usuario el 5-dic-2026 23:56, con el ejemplo del 5-dic: «bien explicada = sin tantas palabras, solo lo necesario para que sea entendible, ver qué pata es mejor que otra y qué tan buena es la combi en general»). Se entrega **en el chat** y se guarda igual en `entregas/`. Generador: `python3 recoleccion/mini_bb_informe.py jornadas/AAAA-MM-DD HHMM [--chat] --fecha ... [--pedido ...] [--no-arma ...]`, que lee `bb/bb_boost_resumen.json` + `bb/cand3_*.json`.

## Por partido (siempre igual)
```
**Local – Visitante (hora Bogotá) · precio real · conjunto a/10 y b/10 · combo: buena | media | floja [, precio bajo]**
- Pata 1: mercado lado línea @cuota (X/10 y Y/10, directos d/n, esperado, colchón). Una frase: qué la apoya y qué la contradice.
- Pata 2 / Pata 3: igual.
- Por probabilidad del modelo: la más sólida es la pata N y la más débil la pata M.
- Contexto: tabla, previa, bajas, árbitro, onces (solo lo leído).
- Combo: p del modelo contra lo que exige el precio (1/precio); producto de cuotas. Lo rompe: …
- Alternativa: … (con su precio real).
```
- «X/10 y Y/10»: primero el equipo de la línea (o el local si la línea es total) y luego lo que concede el rival (o el visitante).
- «Combo: buena» = conjunto ≥ 6 en ambos y p modelo ≥ 1/precio; «media» = conjunto ≥ 5 o p ≥ 1/precio; «floja» = el resto; «precio bajo» si p < 80 % de 1/precio.
- Cabecera de la entrega: hora de catálogo y de precio real, formato, cómo leer las series, límites (sin onces, una sola lectura, tarjetas solo amarillas, cuota por pata del cupón no leída). Al final: «No se arma» en una línea.
- Solo hechos leídos; el «conjunto» y la p del modelo no son una probabilidad real ni una ventaja demostrada. Una frase por pata en el combo (`breve` [3], `contexto_breve`, `rompe_breve`, `alternativa`); las cifras salen solas.
