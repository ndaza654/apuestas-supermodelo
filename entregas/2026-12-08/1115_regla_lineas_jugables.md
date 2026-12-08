# Regla de líneas jugables (solo medias)
**Fecha y hora:** 8-dic-2026 11:15 (Bogotá). Pedido del usuario 10:59.

**Regla:** salen solo líneas con medio (x,5). Cuartos (x,25 / x,75) nunca. Enteras (8, 9) solo si Betano no ofrece una media pegada (x±0,5) en el mismo partido, mercado y ámbito.
**Dónde vive:** `recoleccion/lineas_jugables.py`; aplicada en `ficha.py`, `bb_catalogo.py`, `dashboard/datos.py` y `analisis_jornada.py`. Documentada en `CLAUDE.md`.
**Efecto medido:** 403.882 → 373.578 filas (−30.304, 7,5 %); filtro v1 histórico 345 → 327 líneas (7 cuartos y 11 enteras repetidas). Jornada 8-dic regenerada: solo medias (Villarreal Sub-19 – Sabah Sub-19 ya no trae 5,75).
**Límites:** el histórico no se reescribe (se omite al leer); los balances ya entregados no se rehacen solos; una entera sin media vecina puede quedar nula.
