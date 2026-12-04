# Arreglo del dashboard: «0 líneas pasan tu estrategia» (4-dic-2026 ≈ 01:50 Bogotá)

Fuente: el propio repo (construcción de `dashboard/construir_v2.py`, comprobada en navegador sin cabeza). Sin cuotas ni análisis nuevos.

**Qué pasó:** al añadir la cuota a cada predicción del guion (commit 479472f) usé la variable `i` en `dashboard/datos.py` como contador de las predicciones, y `i` era también el índice del partido que se usa más abajo para guardar las series de regularidad (`SER[i]`), el historial de jugadores y el resto. Los partidos con guion quedaron sin series y el filtro «tu estrategia» daba 0 líneas (28-nov, 2-dic, 3-dic, 4-dic…), «0/8 partidos con historial». No dio ningún error de JavaScript, por eso las pruebas anteriores pasaron.

**Arreglo:** contador renombrado (`qi`). Ahora 28-nov 271, 30-nov 67, 1-dic 80, 2-dic 274, 3-dic 38 (7/8 con historial), 4-dic 90 líneas pasan el filtro por defecto.

**Prueba nueva** (`pruebas/test_paginas.py`): falla si algún partido con estadísticas de equipo no tiene series de regularidad, o si una jornada con partidos no da ninguna línea ni con un filtro muy laxo (K = 6). Así un fallo de datos silencioso no llega al link.
