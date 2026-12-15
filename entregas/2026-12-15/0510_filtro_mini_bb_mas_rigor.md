# Filtro mini BB: ¿más regularidad y más colchón? · 15-dic-2026 05:10 (Bogotá)
Fuente: todo lo calificado en `registro/lineas.csv` + archivo, patas de equipo/partido en cuota 1,30–1,60 (script `recoleccion/filtro_bb_rigor.py`). Límite: contexto histórico casi solo de datos; criterios sin verificar.

```
ambos ≥ 7 de 10 + colchón>0                             n= 5035 acierto  68.9% precio  68.4% dif  +0.5 cuota 1.41 ROI  -3.2%  IC 68-70
   … y colchón relativo ≥ 10 %                          n= 4823 acierto  68.9% precio  68.4% dif  +0.4 cuota 1.41 ROI  -3.2%  IC 68-70
   … y colchón relativo ≥ 20 %                          n= 3703 acierto  68.8% precio  68.6% dif  +0.2 cuota 1.40 ROI  -3.5%  IC 67-70
   … y colchón relativo ≥ 30 %                          n= 2482 acierto  68.9% precio  68.7% dif  +0.2 cuota 1.40 ROI  -3.5%  IC 67-71
   … + contexto a favor y sin alerta                    n= 1609 acierto  67.7% precio  68.2% dif  -0.5 cuota 1.41 ROI  -4.5%  IC 65-70
ambos ≥ 8 de 10 + colchón>0                             n= 1947 acierto  68.9% precio  68.8% dif  +0.0 cuota 1.40 ROI  -3.7%  IC 67-71
   … y colchón relativo ≥ 10 %                          n= 1927 acierto  69.0% precio  68.9% dif  +0.1 cuota 1.40 ROI  -3.6%  IC 67-71
   … y colchón relativo ≥ 20 %                          n= 1661 acierto  69.4% precio  68.9% dif  +0.4 cuota 1.40 ROI  -3.2%  IC 67-72
   … y colchón relativo ≥ 30 %                          n= 1221 acierto  70.1% precio  69.1% dif  +1.0 cuota 1.40 ROI  -2.3%  IC 68-73
   … + contexto a favor y sin alerta                    n=  652 acierto  65.5% precio  68.7% dif  -3.2 cuota 1.40 ROI  -8.4%  IC 62-69
ambos ≥ 9 de 10 + colchón>0                             n=  460 acierto  69.6% precio  69.5% dif  +0.1 cuota 1.39 ROI  -3.4%  IC 65-74
   … y colchón relativo ≥ 10 %                          n=  460 acierto  69.6% precio  69.5% dif  +0.1 cuota 1.39 ROI  -3.4%  IC 65-74
   … y colchón relativo ≥ 20 %                          n=  439 acierto  69.7% precio  69.5% dif  +0.2 cuota 1.39 ROI  -3.1%  IC 65-74
   … y colchón relativo ≥ 30 %                          n=  368 acierto  69.6% precio  69.5% dif  +0.1 cuota 1.39 ROI  -3.4%  IC 65-74
   … + contexto a favor y sin alerta                    n=  161 acierto  63.4% precio  69.5% dif  -6.2 cuota 1.39 ROI -12.2%  IC 56-70
ambos ≥ 10 de 10 + colchón>0                            n=   42 acierto  71.4% precio  70.9% dif  +0.6 cuota 1.36 ROI  -2.3%  IC 56-83
   … y colchón relativo ≥ 10 %                          n=   42 acierto  71.4% precio  70.9% dif  +0.6 cuota 1.36 ROI  -2.3%  IC 56-83
   … y colchón relativo ≥ 20 %                          n=   42 acierto  71.4% precio  70.9% dif  +0.6 cuota 1.36 ROI  -2.3%  IC 56-83
   … y colchón relativo ≥ 30 %                          n=   36 acierto  75.0% precio  71.1% dif  +3.9 cuota 1.36 ROI  +2.9%  IC 59-86
   … + contexto a favor y sin alerta                    n=18
```
Lectura: subir el X de 10 sube el acierto, pero el precio sube igual (68,4 % → 69,5 %): la diferencia con el precio queda en ≈ 0. Mejor bolsillo: ambos ≥ 8 de 10 con colchón ≥ 30 % (+1,0 pt, n 1.221, IC que incluye al precio); 10 de 10 + colchón ≥ 30 % da +3,9 con solo 36 patas. El filtro de contexto tal como está codificado resta (−3 a −6 pts).
