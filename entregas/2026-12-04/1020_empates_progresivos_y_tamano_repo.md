# Empates progresivos (backtest + seguimiento en papel), monitoreo BB Boost y tamaño del repo (4-dic-2026 ≈ 10:20 Bogotá)

Fuente: backtest de 50.408 partidos (football-data, 5 grandes ligas + Brasil, 2000–2026; no son cuotas de Betano), datos propios del repo (441 partidos con cuota de empate de Betano leída, 18-nov → 3-dic) y un artículo comercial sobre la estrategia (apuestas-deportivas.es, sin cifras de rentabilidad). Detalle completo: `estrategias/empates.md`. Límites: muestra de Betano pequeña; las cuotas del backtest son europeas/brasileñas.

## Empates
- Apostar a todos los empates, 1 u plana: empata el 25,9 %, el precio decía 27,9 % → ROI −7,6 % (−2,8 % desde 2023).
- Mejor filtro (parejo |1−2| ≤ 0,6 + Menos 2,5 ≤ 1,85): +1,3 % global, +6,5 % desde 2018, +7,4 % desde 2023 (n 387): 1,5 errores estándar y salió de probar 10 filtros → no probado.
- La progresión (recuperar lo perdido + 1 u) no cambia el valor esperado: cambia cuánto ganas casi siempre (+1 u) y cuánto pierdes cuando se rompe la racha. Racha media 3,4 partidos; 10 % llega a 7+; hubo una de 29 seguidos sin empate. Tope 8 pasos: monto ≈ 7–10 u y pérdida abierta 21–28 u.
- Con Betano real (441 partidos): empataron 96 (21,8 %), el precio decía 24,9 % → −11,6 % plano.
- Seguimiento en papel: `recoleccion/empates_papel.py` + `registro/empates_papel.csv` (11 candidatos hasta hoy, 6 empates: ruido). No se usa para apostar hasta n ≥ 100 con ROI plano > 0.

## Monitoreo BB Boost
Regla 9b en CLAUDE.md: en cada balance se reporta cómo evoluciona la página «Balance BB Boost»; `registro/balance_bb_historial.csv` guarda una fila por corrida (hoy: 53 partidos, 13 ganados, ROI +64 % con boost, patas 104 de 175, 17 de 40 perdidos por una sola pata).

## Tamaño del repo
`registro/lineas.csv` estaba en 98 MB (límite de GitHub 100). Se archivaron las jornadas 12-nov → 25-nov (40 MB) en `registro/lineas_archivo/`; `lineas.csv` queda en 58 MB. Los scripts que miran todo el historial leen con `recoleccion/lineas_io.py`; el dashboard sale idéntico (mismo hash). Aviso automático en `correr_jornada.py` a partir de 85 MB. El repo entero pesa ~550 MB en `.git`.
