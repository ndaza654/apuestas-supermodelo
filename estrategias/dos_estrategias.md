# Foco del usuario (5-dic-2026 11:33): dos estrategias, v1 CONGELADA
El usuario quiere centrarse en (1) **el filtro** y (2) **el BB Boost**, y apostar a diario a ambas. Desde hoy se tratan como una **prueba hacia adelante** (forward test): las reglas de la v1 no se cambian a mitad de camino; las mejoras se proponen como v2 y se miden aparte.

## v1 (reglas congeladas el 5-dic-2026)
**Estrategia 1 · filtro** (captura «Prueba» de Mi estrategia): cuota 1,80–2,00 · ≥ 7 de 10 en ambos equipos (n mínimo 7) · colchón ≥ 10 % de la línea · equipo y jugadores (jugador: ≥ 7 de 10 propio y titular ≥ 0,7) · Más y Menos. Stake de referencia: 10.000 por línea.
**Estrategia 2 · BB Boost:** Bet Builder de un partido, ≥ 3 patas, cada pata ≥ 1,50, total ≥ 5,00 con precio real (`mc-leg`), principal por partido, regla del «X de 10 conjunto»; stake de referencia 10.000 por combo.
**Medición de referencia (en la muestra, 12-nov → 5-dic):** filtro 367 líneas, 59,1 % de acierto contra 53,1 % del precio, ROI plano +11,9 % (IC95 +0,4 % a +22,3 %); BB 53 combos, 24,5 % contra 17,9 %, ROI con boost +59,7 % (IC −11 % a +138 %). Detalle: `entregas/2026-12-05/1135_simulacion_10k_filtro_y_bb.md`.

## Protocolo de la prueba hacia adelante
1. **Antes del partido** se registra cada línea que pasa el filtro y cada BB, con hora y cuota/precio leídos (`registro/lineas.csv`, `bb_boost_resumen.json`); nada se agrega después.
2. **Al día siguiente** se califican y se corre `python3 recoleccion/simular_filtro_plano.py` (marca qué es anterior y posterior al 5-dic); el balance diario reporta las dos estrategias aparte.
3. **Se mide contra el precio, no solo en plata:** acierto frente a la probabilidad de la cuota, ROI plano con intervalo (remuestreo por partido) y, cuando haya dos lecturas, la cuota de cierre (CLV).
4. **Criterios para decidir** (fijados de antemano): a partir de ≥ 150 partidos nuevos del filtro y ≥ 40 combos BB nuevos, el intervalo del ROI plano debe quedar por encima de cero; si el ROI plano nuevo es ≤ 0 con n ≥ 150, se para o se rediseña. El BB se juzga sobre todo por el boost (la ventaja estructural): si Betano cambia o quita el +25 %, deja de valer.
5. **Mejoras (v2) candidatas**, a probar una por una y solo con datos que no se usaron para escogerlas: quitar jugadores (−5,5 % en la muestra), tope de líneas por partido (las del mismo partido caen juntas), dejar fuera tarjetas Más y tiros al arco Más (peores del filtro), usar solo «≥ 7 de 10» sin colchón (el colchón no aportó), una lectura de cuota cerca del inicio.
6. **Dinero:** monto que se pueda perder entero; stake fijo y pequeño frente al capital; nada de subir el stake tras ganar ni de recuperar tras perder; no es un plan de ahorro. Esto no es asesoría financiera.
