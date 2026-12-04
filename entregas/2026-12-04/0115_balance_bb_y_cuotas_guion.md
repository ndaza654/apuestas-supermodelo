# Balance de las BB Boost + cuotas en el guion (4-dic-2026 ≈ 01:15 Bogotá)

Fuente: `jornadas/*/bb/bb_boost_resumen.json` (patas calificadas con resultado real, Sofascore/Flashscore), `registro/lineas.csv` (cuotas de Betano de la lectura de cada jornada, una sola lectura). Límites: el +25 % del boost es un supuesto (algún cupón trajo +50 % o el boost apagado); partidos sin precio real leído no entran en la plata; muestra pequeña.

## 1. Balance BB Boost (dashboard → «Balance BB Boost»)
- **53 partidos** con un combo principal (se cuenta por partido, no por variante); 49 con precio real de Betano.
- **Se dieron 13 (24%)**; el equilibrio del boost es ≈ 15%; mi p prudente media fue 16% (calibración: se dieron 21%).
- Con stake plano de $10.000 por partido y boost +25 %: ROI **+64%** (≈ +$313.750 sobre $490.000). Sin boost: **+36 %**. Corrección: antes dije +66 % con 55 partidos; al aplicar la regla corregida del 30-nov (pata ≥ 1,50 y total ≥ 5,00) y sacar los 2 que no eran BB válidos (América–Deportivo Cali 3,6; América–Millonarios «no elegido») quedan 53 y +64 %.
- **Perdidos 40:** 17 por UNA sola pata, 16 por dos, 7 por tres o más. La única pata que cayó: Tiros al arco 6, Córners 5, Goles 2, Tarjetas 2, Faltas 2.
- Patas (principales): 104 de 175 (59%). Mejores: Goles · Más 10/13, Remates · Más 11/15, Faltas · Menos 6/9, Remates · Menos 8/13, Tarjetas · Más 9/16; peor: córners Menos 3/15 (20 %).
- Por precio: 5,0–5,4 → 6 de 18; 5,5–5,9 → 4 de 19; 6,0+ → 2 de 12 (menos patas y más probabilidad rinden mejor que el precio alto). Recomendados 11 de 43, no recomendados 2 de 10.
- Lo que se puede aprender (pistas): la mitad de las pérdidas son por una unidad en una sola pata → línea una unidad más segura en la pata de menor margen; no repetir córners Menos; fueras de juego Menos, tarjetas Menos y goles Más son las patas más firmes.

## 2. Cuotas en el guion (dashboard → Partido → Resumen → «Guion del partido»)
- Cada predicción lleva la cuota de Betano de su misma jornada y una banda: **< 1,30 polvo de leche · 1,30–1,34 justa · 1,35–1,39 aceptable · ≥ 1,40 vale revisar**. «Quién tiene más remates/córners» no tiene mercado directo en Betano: sale «sin cuota directa» (no se inventa cuota). Si queda < 1,35 se muestra la alternativa ≥ 1,35 con su «X de 10».
- Cubre 26-nov → 4-dic (426 predicciones calificadas): polvo de leche 66/83 (80 %, cuota media 1,20), justa 22/30 (73 %), aceptable 19/23 (83 %), **≥ 1,40: 116/192 (60 %, cuota media 1,66 = lo que el precio ya decía)**, sin mercado directo 72/86 (84 %).
- Regla nueva en CLAUDE.md: los guiones nuevos llevan predicciones con mercado directo de cuota ≥ 1,35. Aplicada ya a los guiones del 4-dic: se quitaron 9 predicciones de polvo de leche (gana Bayern 1,16, Sporting 1,17, Al-Ahli 1,25, Brugge 1,25, Union 1,24, no pierde Roma 1,22, Slavia 1,19, Alavés 1,26 y goles Más 2,5 de Bayern 1,22); quedan guardadas en `predicciones_orig` de cada nota. Las alternativas con línea entera o sin «cumple» no se pusieron en su lugar (la calificación del guion no hace push en línea entera).
- Código: `recoleccion/cuotas_guion.py` (+ `--medir` → `registro/guion_cuotas.json`), `recoleccion/balance_bb.py` (→ `registro/balance_bb.json`), `dashboard/v2/pag_bbbalance.js`, `dashboard/datos.py`, `dashboard/v2/pag_partido.js`, `correr_jornada.py` (genera `cuotas_guion.json`).
