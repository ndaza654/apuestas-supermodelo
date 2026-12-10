# AC Milan – Sunderland · estadísticas de partido (remates, tiros al arco, faltas, fueras, saques de meta y de banda)
Especialista `partido` · jornada 2026-12-10 · Europa League 15:00 Bogotá · escrito para el BB Boost.

## Enfoque de mercados
- **Pesan:** tiros al arco de Milan, saques de meta (total y de Sunderland) y remates; son los únicos con líneas de cuota ≥ 1,50 que cumplen 7 de 10 en ambos equipos.
- **No pesan:** faltas (24,95 esperado contra línea 24,5, ninguna cumple y el árbitro apunta a menos) ni fueras de juego (el «Más 1,5» cumple pero paga 1,29).
- **Saques de banda:** sin estrategia guardada (`estrategias/saques_fueras.md`); solo regularidad y esperado.

## Qué se leyó y a qué hora
- Ficha de 10 partidos por equipo (Sofascore), hecha con la alineación PROBABLE de anoche. **Directos: 0** (no hay).
- Once OFICIAL: `onces_oficiales_1415.md` (Sofascore, leído ≈14:12 Bogotá).
- Cuotas: `bb/catalogo_1410.json` (leído 14:07 Bogotá). Las líneas de equipo comparadas coinciden con la ficha de anoche (1,67, 1,70, 1,53, 1,91, etc.). Solo se movió el 1X2: anoche 1,80 / 3,70 / 4,40, ahora 1,95 / 3,55 / 3,95. El mercado ya descuenta la rotación de Milan y el once más ofensivo de Sunderland.
- Árbitro: Siebert D. (ValueStats, 9-dic 22:21). `notas/` y `contexto/` se escribieron con once probable, sin previa de prensa y con la rotación de ambos en «no».
- **No se leyó:** posesión ni remates de los 10 partidos desglosados por rival, formación usada por Milan en esos 10 (no sé si ya jugaba con 3 centrales), historial de goal kicks del árbitro, faltas por partido de Siebert en la Europa League (solo 1–2 partidos).

## Cómo cambia el guion con el once oficial
- **Milan (3-4-2-1):** sin Tomori, Estupiñán ni Modrić. Defensa Terracciano–De Winter–Pavlović, carrileros Hutchinson y Bartesaghi, mediocampo Jashari–Musah, Ramos y Cisse detrás de Camarda (9 joven). Efecto:
  - Menos control y menos calidad en el último pase, así que **menos tiros al arco de calidad de Milan** (a favor de «TA Milan Menos 5,5»).
  - Más centros por las bandas, así que **los córners de Milan no bajan** (en contra de «córners Milan Menos 5,5» que usa el pool; no es mi mercado, se avisa).
  - Camarda, Ramos y Cisse son delanteros de remate fácil: el volumen de remates puede mantenerse aunque pierda precisión. Eso debilita «remates Milan Menos», y es la razón de no combinarla con TA Milan Menos.
- **Sunderland (4-2-3-1):** Isidor de 9, Angulo, Fofana y Talbi (velocidad) detrás. Más transiciones contra una línea de 3. Efecto:
  - Más probabilidad de remates y fueras de juego de Sunderland (su media de fueras es 1,78 a favor).
  - Sunderland hace 8,2 saques de meta propios por partido, la cifra más alta de los dos. Si domina más de lo normal en tramos, sus saques de meta bajan; si lo encierran, suben.
- **Dominio:** Milan en casa con 56 % de posesión media, pero con once rotado y Sunderland en mejor momento (13º con 8 pts contra 20º con 6). No hay un dominador claro (modelo 55–26–20 con once probable; el mercado ya lo bajó). Guion más probable: partido parejo, de bandas, con pocos tiros al arco de Milan y transiciones de Sunderland.

## Lectura de remates y tiros al arco (`estrategias/remates_tiros_arco.md`)
| Punto | Dato leído | Veredicto |
|---|---|---|
| 1 Dominio (xG, remates, al arco) | xG Milan 1,57 a favor / 1,57 en contra; Sunderland 1,39 / 1,56. xGOT Milan 1,45, Sunderland 0,93. Remates Milan 11,5 / 13,9, Sunderland 11,0 / 14,6. Al arco Milan 4,0 / 4,9, Sunderland 3,3 / 5,0. Toques en el área: Sunderland concede 29,5. | **Sin ventaja clara.** Milan pisa más área y xGOT, Sunderland concede más de lo que genera. A favor de remates y TA Más de Milan, pero el once rotado resta. |
| 2 Necesidad / empate / rotación | Ninguno marcado como «necesita ganar» (Milan 20º, 6 pts; Sunderland 13º, 8 pts, ambos en zona de playoff). **Rotación de Milan: sí (oficial).** | **En contra** de remates y TA Más de Milan, **a favor** de los Menos. |
| 3 Rival que se encierra / concede | Sunderland: posesión 39,7 %, despejes 37,2 por partido (el doble que Milan: 26), concede 14,6 remates y 5,0 al arco (34 %). Milan concede 13,9 y 4,9. | **A favor de remates Más totales** (volumen alto) y **de TA Milan Menos 5,5** (muchos remates lejanos, pocos al arco). |
| 4 Marcador temprano | Sin dato de cuándo marcan. El modelo da «favorito golpea temprano» como guion común de los candidatos. | **Sin dato.** Un gol temprano de Milan baja sus remates y sube los de Sunderland; si es de Sunderland, Milan remata más. |
| 5 Portero rival y bajas ofensivas / once | Maignan (atajadas 2+ cumple 8 de 9) contra Roefs. Bajas Milan: Rabiot, Saelemaekers, Gila, Gabbia, Chukwueze; Pulišić fuera del once. Sunderland sin ausentes en el once. | **A favor** de TA Milan Menos y de remates Más de Sunderland. |
| 6 Liga / nivel | Europa League, ambos de ligas grandes. Los 10 partidos mezclan rivales y competiciones; no se ajustó por rival. | **Sin dato** (no hay ajuste por nivel). |
| 7 Regularidad ≥ 7 de 10 en ambos | Cumplen: TA Milan Menos 5,5 (7/7), remates Milan Menos 16,5 y 17,5 (8/7, cuota < 1,50), remates totales Menos 27,5 / 28,5 (cuota 1,47 / 1,34), Más 21,5 / 22,5 (cuota < 1,50). **Con cuota ≥ 1,50 solo cumple TA Milan Menos 5,5.** | **A favor** solo de esa pata. Remates Milan Menos 15,5 queda en 8/6. |

**Lección propia aplicada:** como máximo una pata de «remates o tiros al arco Menos de un equipo» (se dieron 8 de 17 y caen juntas cuando el guion se invierte). Esa pata es TA Milan Menos 5,5. Remates Milan Menos 15,5 y 14,5 quedan fuera si va esa.

## Lectura de saques de meta, fueras de juego y saques de banda (`estrategias/saques_fueras.md`)
| Punto | Dato leído | Veredicto |
|---|---|---|
| Saques de meta = remates desviados del rival | Total esperado 13,55 (Milan 6,15, Sunderland 7,4; línea Betano 14,5). Total Menos 15,5: 8/7. Sunderland Menos 9,5: 8/7. | **A favor** de Menos. |
| No apostar muchos saques de meta con dominador claro | No hay dominador claro (modelo 55 %, once rotado). | **No aplica** la advertencia. La advertencia tampoco respalda Más. |
| Dato disponible | `gk` está en la ficha (n = 10 y 10). | Dato leído, no inferido. |
| Medición propia | Saques de meta Más 79–82 % en boletos del usuario; «Más» entre 1,50 y 3,00 salió en contra en el registro. | **Sin respaldo** para Menos: la medición del usuario es de Más. Menos no tiene medición propia en el repo. |
| Fueras: ataque con delanteros de profundidad | Esperado 3,05 (línea 2,5). Sunderland genera 1,78 y Milan concede 2,10; Milan genera 1,0 y Sunderland concede 1,22. Sunderland con Isidor y extremos veloces. | **A favor de más fueras de Sunderland**, pero ninguna línea ≥ 1,50 cumple. |
| Fueras Menos funcionó (lección) | Total Menos 2,5 @1,90 con 5/2; local Menos 1,5 @1,31 (cuota < 1,50). | **En contra** (no cumple y esperado 3,05 supera 2,5). |
| Saques de banda | Esperado 38,6 (Milan 19,75, Sunderland 18,85), línea 35,5, Más 6/7 con cuota 1,91. | **Sin estrategia guardada.** Solo regularidad y esperado, sin cumplir. |
| Hándicaps de saques de meta, fueras, banda y tiros al arco | Betano los ofrece (Milan +2,5 saques de meta @1,83; Milan –1,5 tiros al arco @1,80). | **Sin dato:** la ficha no trae su regularidad. |

## Lectura de faltas (`estrategias/tarjetas_faltas.md`)
| Punto | Dato leído | Veredicto |
|---|---|---|
| 1 Árbitro | Siebert D. (ValueStats): 4,05 amarillas y 0,05 rojas en sus últimos 20 (4,15 pts); 7 penales en esos 20. Faltas por partido: 22,1 en 2026/27 (309 en 14), 22,0 en Champions, 20 en su único Europa League de la temporada. | **En contra de faltas Más** (la línea es 24,5). Confianza baja: 1–2 partidos de Europa League. |
| 2 Qué se juegan | Zona de playoff para los dos, ni derbi ni decisivo. | **Neutro.** |
| 3 Estilo / favorito | Milan comete 10,9 faltas por partido (bajo), recibe 13,6. Sunderland 12,2 / 13,2. | **A favor de Milan Menos faltas.** La lección de Milan 8-nov también pesa en contra de «Milan faltas Más». |
| 4 Marcador | Sin predicción. | **Sin dato.** |
| 5 Faltas esperadas | 24,95 (Milan 12,05, Sunderland 12,9); la zona neutra es 21–26. | **Neutro:** entre 21 y 26, sin sesgo. |
| 6 Directos | Ninguno. | **Sin dato.** |
| 7 Regularidad | Total Más 24,5 (4/7), Menos (6/3), Milan Más 11,5 (4/7), Sunderland 13,5 (5/4 y 5/6). | **Ninguna cumple.** |
| 8 Nivel europeo | Faltas × 1,06 da 26,4 (*tipster*, sin verificar). | **Contradice al árbitro**; no se aplica. |

## Líneas con cuota entre 1,50 y 2,60 de estos mercados
Columnas: **X de 10** = «equipo local · equipo visitante». En un ámbito de equipo, el segundo número es lo que el rival concede. Las líneas con cuota > 2,60 y las de 1T/2T quedan fuera de la tabla (1T/2T no tienen estadística por tiempo). **p** es la del modelo con el once probable, **EV** contra la cuota de la ficha de anoche; el modelo no encuentra ventaja en ninguna (p ≈ p del mercado).

| Línea | Lado y línea | Cuota | Esperado | Colchón | X de 10 | p | EV | Veredicto | Por qué |
|---|---|---|---|---|---|---|---|---|---|
| Remates Milan | Menos 13.5 | 2.57 | 13.05 | 0.45 | 6 de 10 · 6 de 10 | 0.37 | -5 % | **no** | un equipo por debajo de 7 |
| Remates Milan | Menos 14.5 | 2.05 | 13.05 | 1.45 | 7 de 10 · 6 de 10 | 0.46 | -5 % | **con cuidado** | 7/6, colchón +1,45 pero p 0,46; cuota 2,05 paga el riesgo; segunda pata «Milan Menos» no se junta con TA Milan Menos |
| Remates Milan | Más 14.5 | 1.72 | 13.05 | -1.45 | 3 de 10 · 4 de 10 | 0.54 | -7 % | **no** | un equipo por debajo de 7 |
| Remates Milan | Menos 15.5 | 1.70 | 13.05 | 2.45 | 8 de 10 · 6 de 10 | 0.56 | -6 % | **con cuidado** | Milan 8/10 pero Sunderland concede ≤15 solo 6/10 (14,6 de media); rotación y 3 centrales empujan a favor, el rival no cumple |
| Remates Milan | Más 15.5 | 2.07 | 13.05 | -2.45 | 2 de 10 · 4 de 10 | 0.44 | -8 % | **no** | un equipo por debajo de 7 |
| Remates Milan | Más 16.5 | 2.57 | 13.05 | -3.45 | 2 de 10 · 3 de 10 | 0.36 | -9 % | **no** | un equipo por debajo de 7 |
| Remates Total | Menos 24.5 | 2.20 | 25.5 | -1.0 | 4 de 10 · 3 de 10 | 0.42 | -8 % | **no** | un equipo por debajo de 7 |
| Remates Total | Más 24.5 | 1.62 | 25.5 | 1.0 | 6 de 10 · 7 de 10 | 0.58 | -6 % | **con cuidado** | 6/7 sin cumplir, colchón +1,0; es el guion opuesto a las patas Menos (partido abierto, Sunderland 4-2-3-1 ofensivo) |
| Remates Total | Menos 25.5 | 1.88 | 25.5 | 0.0 | 4 de 10 · 4 de 10 | 0.50 | -7 % | **no** | un equipo por debajo de 7 |
| Remates Total | Más 25.5 | 1.87 | 25.5 | 0.0 | 6 de 10 · 6 de 10 | 0.50 | -6 % | **no** | un equipo por debajo de 7 |
| Remates Total | Menos 26.5 | 1.65 | 25.5 | 1.0 | 5 de 10 · 7 de 10 | 0.57 | -6 % | **no** | 5/7 y colchón +1,0: el esperado (25,5) está en el medio |
| Remates Total | Más 26.5 | 2.15 | 25.5 | -1.0 | 5 de 10 · 3 de 10 | 0.43 | -8 % | **no** | un equipo por debajo de 7 |
| Remates Total | Más 27.5 | 2.55 | 25.5 | -2.0 | 2 de 10 · 3 de 10 | 0.36 | -8 % | **no** | un equipo por debajo de 7 |
| Remates Sunderland | Menos 9.5 | 2.32 | 12.45 | -2.95 | 2 de 10 · 5 de 10 | 0.40 | -7 % | **no** | un equipo por debajo de 7 |
| Remates Sunderland | Más 9.5 | 1.57 | 12.45 | 2.95 | 8 de 10 · 5 de 10 | 0.60 | -6 % | **con cuidado** | Milan concede ≥10 en 8/10 pero Sunderland solo los hace 5/10; colchón +2,95; once ofensivo de Sunderland (Isidor de 9) a favor |
| Remates Sunderland | Menos 10.5 | 1.82 | 12.45 | -1.95 | 2 de 10 · 6 de 10 | 0.51 | -6 % | **no** | un equipo por debajo de 7 |
| Remates Sunderland | Más 10.5 | 1.91 | 12.45 | 1.95 | 8 de 10 · 4 de 10 | 0.49 | -7 % | **no** | 8/4 y cuota 1,91: Sunderland solo 4/10 |
| Remates Sunderland | Menos 11.5 | 1.50 | 12.45 | -0.95 | 2 de 10 · 6 de 10 | 0.62 | -6 % | **no** | un equipo por debajo de 7 |
| Remates Sunderland | Más 11.5 | 2.45 | 12.45 | 0.95 | 8 de 10 · 4 de 10 | 0.38 | -8 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Milan | Menos 4.5 | 2.35 | 4.5 | 0.0 | 7 de 10 · 6 de 10 | 0.40 | -7 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Milan | Más 4.5 | 1.55 | 4.5 | 0.0 | 3 de 10 · 4 de 10 | 0.60 | -7 % | **no** | 3/4, colchón 0,0 |
| Tiros al arco Milan | Menos 5.5 | 1.67 | 4.5 | 1.0 | 7 de 10 · 7 de 10 | 0.57 | -5 % | **sí** | 7/7 cumple, colchón +1,0; Milan rotado sin Modrić/Tomori/Estupiñán y con un 9 de 19 años: menos remate de calidad; límite: Sunderland concede 5,0 de media |
| Tiros al arco Milan | Más 5.5 | 2.12 | 4.5 | -1.0 | 3 de 10 · 3 de 10 | 0.43 | -8 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Total | Menos 8.5 | 1.98 | 8.6 | -0.1 | 5 de 10 · 6 de 10 | 0.47 | -7 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Total | Más 8.5 | 1.78 | 8.6 | 0.1 | 5 de 10 · 4 de 10 | 0.53 | -6 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Total | Menos 9.5 | 1.57 | 8.6 | 0.9 | 5 de 10 · 7 de 10 | 0.60 | -6 % | **no** | 5/7 (Milan 5/10), colchón +0,9; el modelo da 0,60 pero no cumple |
| Tiros al arco Total | Más 9.5 | 2.30 | 8.6 | -0.9 | 5 de 10 · 3 de 10 | 0.40 | -8 % | **no** | un equipo por debajo de 7 |
| Tiros al arco Sunderland | Menos 3.5 | 1.82 | 4.1 | -0.6 | 3 de 10 · 6 de 10 | 0.52 | -6 % | **no** | 3/6, colchón −0,6 |
| Tiros al arco Sunderland | Más 3.5 | 1.93 | 4.1 | 0.6 | 7 de 10 · 4 de 10 | 0.48 | -7 % | **no** | 7/4: Sunderland solo 4/10 con ≥4 al arco |
| Faltas Milan | Menos 11.5 | 1.85 | 12.05 | -0.55 | 6 de 10 · 3 de 10 | 0.50 | -7 % | **no** | un equipo por debajo de 7 |
| Faltas Milan | Más 11.5 | 1.90 | 12.05 | 0.55 | 4 de 10 · 7 de 10 | 0.50 | -6 % | **no** | un equipo por debajo de 7 |
| Faltas Total | Menos 24.5 | 2.00 | 24.95 | -0.45 | 6 de 10 · 3 de 10 | 0.46 | -7 % | **no** | un equipo por debajo de 7 |
| Faltas Total | Más 24.5 | 1.75 | 24.95 | 0.45 | 4 de 10 · 7 de 10 | 0.54 | -6 % | **no** | un equipo por debajo de 7 |
| Faltas Sunderland | Menos 13.5 | 1.85 | 12.9 | 0.6 | 5 de 10 · 6 de 10 | 0.51 | -5 % | **no** | un equipo por debajo de 7 |
| Faltas Sunderland | Más 13.5 | 1.90 | 12.9 | -0.6 | 5 de 10 · 4 de 10 | 0.49 | -8 % | **no** | un equipo por debajo de 7 |
| Fueras de juego Milan | Menos 0.5 | 2.45 | 1.11 | -0.61 | 1 de 10 · 4 de 9 | 0.37 | -9 % | **no** | un equipo por debajo de 7 |
| Fueras de juego Milan | Más 0.5 | 1.50 | 1.11 | 0.61 | 9 de 10 · 5 de 9 | 0.63 | -6 % | **no** | 9/5 (Sunderland concede fuera de juego ≥1 solo 5/9); Milan genera 1,0 de media |
| Fueras de juego Total | Menos 2.5 | 1.90 | 3.05 | -0.55 | 5 de 10 · 2 de 9 | 0.49 | -7 % | **no** | 5/2 |
| Fueras de juego Total | Más 2.5 | 1.85 | 3.05 | 0.55 | 5 de 10 · 7 de 9 | 0.51 | -5 % | **no** | 5/7, colchón +0,55; el 1,5 Más (cuota 1,29) cumple pero paga menos de 1,50 |
| Fueras de juego Sunderland | Menos 1.5 | 1.90 | 1.94 | -0.44 | 5 de 10 · 4 de 9 | 0.49 | -6 % | **no** | un equipo por debajo de 7 |
| Fueras de juego Sunderland | Más 1.5 | 1.85 | 1.94 | 0.44 | 5 de 10 · 5 de 9 | 0.51 | -6 % | **no** | un equipo por debajo de 7 |
| Saques de meta Milan | Menos 5.5 | 2.32 | 6.15 | -0.65 | 3 de 10 · 7 de 10 | 0.41 | -6 % | **no** | un equipo por debajo de 7 |
| Saques de meta Milan | Más 5.5 | 1.57 | 6.15 | 0.65 | 7 de 10 · 3 de 10 | 0.59 | -7 % | **no** | 7/3: Sunderland concede ≥6 solo 3/10 |
| Saques de meta Milan | Menos 6.5 | 1.72 | 6.15 | 0.35 | 5 de 10 · 8 de 10 | 0.55 | -6 % | **no** | 5/8: Milan hace 6,9 saques de meta de media, la línea queda por debajo |
| Saques de meta Milan | Más 6.5 | 2.05 | 6.15 | -0.35 | 5 de 10 · 2 de 10 | 0.45 | -7 % | **no** | un equipo por debajo de 7 |
| Saques de meta Total | Menos 13.5 | 2.55 | 13.55 | -0.05 | 5 de 10 · 5 de 10 | 0.37 | -6 % | **no** | un equipo por debajo de 7 |
| Saques de meta Total | Menos 14.5 | 2.05 | 13.55 | 0.95 | 7 de 10 · 6 de 10 | 0.46 | -6 % | **con cuidado** | 7/6, colchón +0,95; cuota 2,05 |
| Saques de meta Total | Más 14.5 | 1.72 | 13.55 | -0.95 | 3 de 10 · 4 de 10 | 0.54 | -7 % | **no** | 3/4, colchón −0,95 |
| Saques de meta Total | Menos 15.5 | 1.70 | 13.55 | 1.95 | 8 de 10 · 7 de 10 | 0.55 | -6 % | **sí** | 8/7 cumple, colchón +1,95, 10/10 y 9/9 en 16,5; sin dominador claro (modelo 55 %) → la ficha de saques de meta no lo desaconseja |
| Saques de meta Total | Más 15.5 | 2.07 | 13.55 | -1.95 | 2 de 10 · 3 de 10 | 0.45 | -7 % | **no** | un equipo por debajo de 7 |
| Saques de meta Total | Más 16.5 | 2.57 | 13.55 | -2.95 | 1 de 10 · 1 de 10 | 0.36 | -6 % | **no** | un equipo por debajo de 7 |
| Saques de meta Sunderland | Menos 7.5 | 2.55 | 7.4 | 0.1 | 6 de 10 · 5 de 10 | 0.38 | -3 % | **no** | un equipo por debajo de 7 |
| Saques de meta Sunderland | Menos 8.5 | 1.91 | 7.4 | 1.1 | 8 de 10 · 6 de 10 | 0.50 | -5 % | **con cuidado** | 8/6, colchón +1,1; Sunderland genera 8,2 saques de meta propios por partido (los más altos de los dos) |
| Saques de meta Sunderland | Más 8.5 | 1.83 | 7.4 | -1.1 | 2 de 10 · 4 de 10 | 0.50 | -8 % | **no** | 2/4 |
| Saques de meta Sunderland | Menos 9.5 | 1.53 | 7.4 | 2.1 | 8 de 10 · 7 de 10 | 0.61 | -6 % | **sí** | 8/7 cumple, colchón +2,1, p 0,61 (la más alta del pool); pata de cuota 1,53 (justo sobre el mínimo del BB) |
| Saques de meta Sunderland | Más 9.5 | 2.40 | 7.4 | -2.1 | 2 de 10 · 3 de 10 | 0.39 | -8 % | **no** | un equipo por debajo de 7 |
| Saques de banda Milan | Menos 18.5 | 1.82 | 19.75 | -1.25 | 6 de 10 · 4 de 10 | 0.52 | -5 % | **no** | 6/4, colchón −1,25 |
| Saques de banda Milan | Más 18.5 | 1.93 | 19.75 | 1.25 | 4 de 10 · 6 de 10 | 0.48 | -8 % | **no** | 4/6 |
| Saques de banda Total | Menos 35.5 | 1.83 | 38.6 | -3.1 | 4 de 10 · 3 de 10 | 0.52 | -5 % | **no** | un equipo por debajo de 7 |
| Saques de banda Total | Más 35.5 | 1.91 | 38.6 | 3.1 | 6 de 10 · 7 de 10 | 0.48 | -8 % | **con cuidado** | 6/7 sin cumplir, colchón +3,1 (38,6 esperado); sin estrategia guardada de saques de banda; 3 centrales + carrileros dan juego por bandas |
| Saques de banda Sunderland | Menos 16.5 | 1.98 | 18.85 | -2.35 | 5 de 10 · 4 de 10 | 0.48 | -4 % | **no** | un equipo por debajo de 7 |
| Saques de banda Sunderland | Más 16.5 | 1.78 | 18.85 | 2.35 | 5 de 10 · 6 de 10 | 0.52 | -8 % | **no** | 5/6, aunque colchón +2,35: sin cumplir y sin estrategia |

## Qué aguanta y qué no (límites)
- **Sí (3 patas):** saques de meta total Menos 15,5 (1,70), saques de meta Sunderland Menos 9,5 (1,53) y tiros al arco Milan Menos 5,5 (1,67). Las tres juntas dan 4,34, **no llegan a 5,00**. Necesitan una cuarta pata o cambiar una por su línea vecina.
- **Combo de estos mercados con más respaldo:** TA Milan Menos 5,5 + SM total Menos 15,5 + SM Sunderland Menos 8,5 (1,91; 8/6): producto 5,42, p ajustada del modelo 0,236 (0,215 con estrés), dos de tres patas cumplen. Debilidad: **dos patas son saques de meta** (correlación 1,51), y Betano puede bajar el precio real (hay que leer `mc-leg`). Si el precio cae de 5,00 no sirve.
- **Los tres «sí» comparten un solo guion:** «pocos remates fallados y pocos al arco de Milan». Si Milan o Sunderland dominan y disparan mucho, caen juntas. La correlación ya está en la p de la simulación.
- **Alternativa con familia distinta:** TA Milan Menos 5,5 + SM total Menos 15,5 + saques de banda Más 35,5 (1,91): producto 5,42, p sin calcular (el modelo no la rankeó entre las 150). La tercera pata no cumple (6/7) y no tiene estrategia.
- **Contexto vs regularidad:** el contexto (rotación de Milan, Sunderland ofensivo) respalda TA Milan Menos. La mejor pata «a favor» por contexto y por números es TA Milan Menos 5,5; la de menos peso es saques de banda.
- **Cuidado con córners (fuera de mi alcance):** el once con carrileros apunta a más córners de Milan. «Córners Milan Menos 5,5» del pool tiene el guion contrario.
- **Límites:** ficha con once probable; directos 0; árbitro con muestra europea corta; el modelo trata saques de meta y remates como casi independientes y los once oficiales no se reintrodujeron.

## Predicciones comprobables para el `guion`
1. Milan hace **5 o menos tiros al arco** (Menos 5,5 @1,67).
2. **15 o menos saques de meta** entre los dos (Menos 15,5 @1,70).
3. Sunderland hace **10 o más remates** (Más 9,5 @1,57; con cuidado) y **el total de remates está entre 22 y 28** (esperado 25,5).
4. Faltas totales **≤ 24** (esperado 24,95, árbitro 22 por partido): sin cuota ≥ 1,50 que cumpla, solo se comprueba.
