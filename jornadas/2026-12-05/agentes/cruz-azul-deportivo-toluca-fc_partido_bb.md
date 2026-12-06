# Cruz Azul – Deportivo Toluca · BB Boost (estadísticas de partido y de equipo)
Liga MX Apertura, semifinal de VUELTA · 5-dic-2026 22:00 Bogotá · Estadio Azteca · jornada `2026-12-05`, clave `cruz-azul-deportivo-toluca-fc`
Agente: `partido` (modo BB). Escrito ≈ 21:45 Bogotá, antes del partido.

**Fuentes y hora.** Cuotas: `bb/catalogo_cruz_2110.json` (Betano, 21:10 Bogotá del 5-dic; ESAS cuotas mandan; la ficha trae lecturas de la noche del 4-dic y difieren en centésimas). X de 10 y esperados: `fichas/ficha_cruz-azul-deportivo-toluca-fc.json` y `sofascore/cruz-azul-deportivo-toluca-fc.json` (últimos 10 de cada equipo, cualquier sede; 6 directos). Contexto: `bb/contexto_cruz_toluca_2135.md`, `notas/`, `contexto/`, informe del modelo y `bb/cands_*.json` (p del modelo por pata).
**Límites de lectura:** onces NO confirmados (Sofascore, probables); árbitro NO anunciado (no hay archivo en `arbitros/`); precio real del Bet Builder (`mc-leg`) NO leído para ninguna combinación de este documento; el modelo no calculó p de Cruz Azul remates Menos 21,5/22,5/20,5 (su pool llega a Menos 19,5).

## Enfoque de mercados
- **Pesan:** remates y tiros al arco por equipo (Toluca Más / Cruz Menos), porque la eliminatoria deja a Cruz obligado a atacar y a Toluca con ventaja de +1; y BTTS/goles como compañeros. 
- **Pesan poco:** faltas, fueras de juego, saques de meta y saques de banda: **Betano no ofrece líneas de ellos en este partido** (catálogo 197 mercados leído: no existen), solo hay esperado de la ficha (abajo). 
- **Tarjetas:** hay líneas, pero sin árbitro anunciado la ficha de estrategia manda no sugerirlas; se muestran, no se recomiendan.
- Tensión central del partido: **los datos de las últimas 10 salidas** (Toluca remata 18,5 y tira 6,2 al arco por partido; Cruz concede 13,6 y 5,0) **contra el modelo y Betano** (Cruz favorito 65 %, Toluca ≈ 11,5–11,9 remates y ≈ 4 al arco; Betano pone a Cruz en 21,5 remates). Los colchones grandes de abajo (+5) vienen de esa brecha: son colchón contra los datos, no contra el mercado.

## Lectura de partido
Regla del 25-nov: cada punto de las fichas `remates_tiros_arco.md`, `saques_fueras.md` y `tarjetas_faltas.md`, dato leído → a favor / en contra / sin dato. (Origen de cada criterio: tipster sin verificar salvo donde dice lección/medición.)

### A. Remates y tiros al arco (`estrategias/remates_tiros_arco.md`)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Dominio esperado | Datos: xG a favor Cruz 1,9 / Toluca 1,8; posesión media Cruz 52,8 % / Toluca 60,6 %; esperado remates 16,4 vs 16,05, al arco 5,8 vs 5,6. Modelo: Cruz 19,0 remates y 6,5 al arco, Toluca 11,9 y 4,0; Cruz 65 %. Ida: remates Cruz 20–16, al arco 2–6, xG 2,2–1,45. | **Mixto.** A favor de Toluca Más (datos y ida: 6 al arco) y de Cruz Menos al arco; **en contra** de ambos si el modelo/mercado tienen razón (Toluca bajo 11,9). |
| 2 | Necesidad de ganar / rotación | Toluca +1 (2-1 en la ida), pasa con empate; Cruz debe ganar (1-0 le basta solo si el desempate por tabla vale: confirmar). Sin rotación anunciada. | **A favor** de Cruz remates Más / **en contra** de Cruz Menos y de Toluca Más (Toluca puede cerrarse). |
| 3 | Rival que se encierra | Cruz probable 5-3-2, Toluca 4-2-3-1. Toluca como visitante: 5 partidos, remates 19-9-18-14-17, al arco 8-3-7-5-8 (no se encierra del todo). Cruz concede 13,6 remates y 5,0 al arco; Toluca concede 15,7 y 6,0. | **A favor** de Toluca al arco Más 3,5 (Cruz concede 5,0; L 9 de 10). Si Toluca se encierra, sus remates bajan pero Cruz remata más de lejos y menos al arco: **a favor** de Cruz al arco Menos. |
| 4 | Marcador temprano | Modelo: primer gol local 68 %, gol del favorito antes del 35' 47 %. Si Cruz marca primero, el global queda 2-2 y Toluca debe salir (sube Toluca); si marca Toluca (global 3-1), Cruz se vuelca (Cruz sube a 25+). | **En contra** de Cruz remates Menos y de Toluca remates Más en 0-1 temprano; **a favor** de Toluca Más en 1-0 de Cruz. Doble filo, no resuelto. |
| 5 | Portero rival y bajas | Probables: Gudiño (Cruz) y H. González (Toluca). Bajas Toluca: Iván López; duda Everardo López; duda Cruz: Amaury García. No aparecen Ibáñez (Cruz) ni Paulinho/Castro (Toluca, goleadores de la ida). **Onces no confirmados.** | **Sin dato firme.** Hasta el once oficial, las patas de remates de equipo dependen de que sus delanteros jueguen. |
| 6 | Liga / nivel | Liga MX, ambos equipos, muestra del mismo torneo (2 partidos de eliminatoria incluidos). | **Neutro / a favor** (no viaja nada). Ojo: la muestra incluye partidos de 70 % de posesión de Toluca en casa. |
| 7 | Regularidad ≥ 7 de 10 | Ver tablas: Toluca al arco Más 3,5 L9/V9; Toluca remates Más 10,5 L8/V8 y 11,5 L7/V8; Cruz remates Menos 20,5/21,5/22,5 L9/V9–10; total al arco Menos 11,5 L8/V6 (no cumple). | **A favor** en esas cuatro; **no cumple** total al arco Menos 11,5, Cruz al arco Menos 6,5 (6/6), totales de remates. |

Lecciones propias de la ficha: máximo UNA pata «Menos de un equipo» por combo (se dieron 8 de 17); «tiros al arco Más» en cuota 1,50–3,00 salió en contra en el registro (vigilado: la pata de Toluca al arco Más 3,5 @1,62 cae justo ahí).

### B. Saques de meta, saques de banda, fueras de juego (`estrategias/saques_fueras.md`)
| Punto | Dato leído | Veredicto |
|---|---|---|
| Saques de meta | Esperado ficha: Cruz 8,5 + Toluca 9,05 = **17,55**; ida 9–16; **sin línea en Betano**. Con un favorito que domina (modelo), la lección del 4-nov dice no apostar muchos saques totales. | **Sin dato de mercado.** No hay pata posible. |
| Fueras de juego | Esperado **3,55** (Cruz 1,6; Toluca 1,95); ida 1–1; Toluca 2,4 a favor. **Sin línea en Betano.** | **Sin dato de mercado.** |
| Saques de banda | Esperado **38,05**; la ficha de estrategia no tiene criterio propio. **Sin línea en Betano.** | **Sin dato / sin estrategia.** |

### C. Tarjetas y faltas (`estrategias/tarjetas_faltas.md`)
| # | Punto | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Árbitro primero | **No anunciado**; no hay `arbitros/cruz-azul-deportivo-toluca-fc.json`; `contexto` dice «sin promedio». | **Sin dato.** La ficha manda: sin árbitro no se sugiere tarjetas. |
| 2 | Qué se juegan | Semifinal de vuelta, decisivo, importancia alta; no es derbi. | **A favor** de Más tarjetas (modelo ×1,10). |
| 3 | Estilo / favorito comete menos faltas | Faltas a favor Cruz 11,7 / Toluca 12,6; Toluca hizo **24 faltas y 5 amarillas en la ida** (su máximo de la muestra; el siguiente es 20). Cruz favorito: pocas faltas. | **A favor** de Toluca con más tarjetas (Betano: equipo con más tarjetas Toluca 1,67). |
| 4 | Marcador | Un partido abierto/de goleada baja tarjetas; liguilla trabada las sube. Modelo: ritmo abierto. | **Mixto.** |
| 5 | Faltas esperadas | **24,5** (Cruz 11,7, Toluca 12,8): entre 21 y 26, zona neutra. **Sin línea de faltas en Betano.** | **Neutro / sin mercado.** |
| 6 | Directos | Amarillas (total de ambos) en los 6 directos, del más reciente al más antiguo: 8 (ida), 5, 3, 2, 6, 5 → total Más 4,5: 4 de 6; Toluca Más 2,5: 2 de 6. | **Neutro.** |
| 7 | Regularidad | Total Más 4,5 @1,47: L7 / V6 de 8 (no cumple y cuota < 1,50). Toluca Más 2,5 @1,50: L7 / V5 de 8 (no cumple). Cruz Menos 3,5 @1,26: L7 / V6 de 8. | **No cumple** ninguna con cuota ≥ 1,50. |
| 8 | Nivel europeo (×1,04) | Liga MX: no aplica. | **No aplica.** |
Nota: la serie son solo amarillas; Betano cuenta puntos; muestra de Toluca n = 8.

### Predicciones comprobables para el `guion` (todas con mercado directo y cuota ≥ 1,35)
1. **Toluca remata al menos 11 veces** (Más 10,5 @1,57; datos 8 de 10 y 8 de 10; modelo 59 %; en riesgo si Toluca se encierra con el 1-0).
2. **Toluca pone al menos 4 tiros al arco** (Más 3,5 @1,62; 9 y 9 de 10; 5 de 6 directos; modelo 57 %).
3. **Cruz Azul remata 21 o menos** (Menos 21,5 @1,85; 9 y 10 de 10; en riesgo si Toluca marca primero).
4. Sin predicción de faltas, fueras de juego, saques de meta/banda (sin línea) ni de tarjetas (sin árbitro).

## Líneas de Betano (cuotas 21:10) con X de 10, esperado y colchón
Leyenda: «Local*» y «Visitante*» = veces que se dio la línea en los últimos 10 del equipo correspondiente; para una línea de Cruz Azul: Local = Cruz hizo eso, Visitante = Toluca concedió eso; para una línea de Toluca: Local = Cruz concedió eso, Visitante = Toluca hizo eso; para totales, el partido completo de cada muestra. «Cumple» = ≥ 7 de 10 en ambos (n mínimo 7). Colchón informativo; ninguna línea se excluye por él. Se muestran las líneas con cuota ≥ 1,20 (las demás están en el catálogo).

### Remates de Cruz Azul (esperado por datos 16.4)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Más 18.5 | 1.30 | -2.1 | 2 de 10 | 4 de 10 | 2 de 6 | no |
| Menos 18.5 | 3.30 | +2.1 | 8 de 10 | 6 de 10 | 4 de 6 | no |
| Más 19.5 | 1.44 | -3.1 | 2 de 10 | 4 de 10 | 2 de 6 | no |
| Menos 19.5 | 2.65 | +3.1 | 8 de 10 | 6 de 10 | 4 de 6 | no |
| Más 20.5 | 1.62 | -4.1 | 1 de 10 | 1 de 10 | 1 de 6 | no |
| Menos 20.5 | 2.20 | +4.1 | 9 de 10 | 9 de 10 | 5 de 6 | SÍ |
| Más 21.5 | 1.88 | -5.1 | 1 de 10 | 0 de 10 | 1 de 6 | no |
| Menos 21.5 | 1.85 | +5.1 | 9 de 10 | 10 de 10 | 5 de 6 | SÍ |
| Más 22.5 | 2.25 | -6.1 | 1 de 10 | 0 de 10 | 1 de 6 | no |
| Menos 22.5 | 1.60 | +6.1 | 9 de 10 | 10 de 10 | 5 de 6 | SÍ |
| Más 23.5 | 2.67 | -7.1 | 1 de 10 | 0 de 10 | 0 de 6 | no |
| Menos 23.5 | 1.44 | +7.1 | 9 de 10 | 10 de 10 | 6 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Más 24.5 | 3.30 | -8.1 | 1 de 10 | 0 de 10 | 0 de 6 | no |
| Menos 24.5 | 1.30 | +8.1 | 9 de 10 | 10 de 10 | 6 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |

### Remates de Toluca (esperado por datos 16.05)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Menos 8.5 | 4.35 | -7.6 | 0 de 10 | 0 de 10 | 1 de 6 | no |
| Más 9.5 | 1.34 | +6.6 | 9 de 10 | 9 de 10 | 5 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Menos 9.5 | 3.10 | -6.6 | 1 de 10 | 1 de 10 | 1 de 6 | no |
| Más 10.5 | 1.57 | +5.6 | 8 de 10 | 8 de 10 | 5 de 6 | SÍ |
| Menos 10.5 | 2.32 | -5.6 | 2 de 10 | 2 de 10 | 1 de 6 | no |
| Más 11.5 | 1.90 | +4.6 | 7 de 10 | 8 de 10 | 5 de 6 | SÍ |
| Menos 11.5 | 1.85 | -4.6 | 3 de 10 | 2 de 10 | 1 de 6 | no |
| Más 12.5 | 2.40 | +3.6 | 6 de 10 | 8 de 10 | 5 de 6 | no |
| Menos 12.5 | 1.53 | -3.6 | 4 de 10 | 2 de 10 | 1 de 6 | no |
| Más 13.5 | 3.10 | +2.6 | 5 de 10 | 8 de 10 | 5 de 6 | no |
| Menos 13.5 | 1.33 | -2.6 | 5 de 10 | 2 de 10 | 1 de 6 | no |
| Más 14.5 | 4.15 | +1.6 | 4 de 10 | 7 de 10 | 5 de 6 | no |
| Menos 14.5 | 1.20 | -1.6 | 6 de 10 | 3 de 10 | 1 de 6 | no |

### Remates totales del partido (esperado por datos 32.45)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Más 29.5 | 1.31 | +3.0 | 6 de 10 | 8 de 10 | 4 de 6 | no |
| Menos 29.5 | 3.25 | -3.0 | 4 de 10 | 2 de 10 | 2 de 6 | no |
| Más 30.5 | 1.42 | +2.0 | 5 de 10 | 6 de 10 | 4 de 6 | no |
| Menos 30.5 | 2.70 | -2.0 | 5 de 10 | 4 de 10 | 2 de 6 | no |
| Más 31.5 | 1.57 | +1.0 | 4 de 10 | 6 de 10 | 3 de 6 | no |
| Menos 31.5 | 2.30 | -1.0 | 6 de 10 | 4 de 10 | 3 de 6 | no |
| Más 32.5 | 1.75 | -0.0 | 3 de 10 | 6 de 10 | 3 de 6 | no |
| Menos 32.5 | 2.00 | +0.0 | 7 de 10 | 4 de 10 | 3 de 6 | no |
| Más 33.5 | 1.98 | -1.0 | 3 de 10 | 5 de 10 | 3 de 6 | no |
| Menos 33.5 | 1.78 | +1.0 | 7 de 10 | 5 de 10 | 3 de 6 | no |
| Más 34.5 | 2.30 | -2.0 | 3 de 10 | 5 de 10 | 3 de 6 | no |
| Menos 34.5 | 1.57 | +2.0 | 7 de 10 | 5 de 10 | 3 de 6 | no |
| Más 35.5 | 2.65 | -3.0 | 3 de 10 | 5 de 10 | 2 de 6 | no |
| Menos 35.5 | 1.44 | +3.0 | 7 de 10 | 5 de 10 | 4 de 6 | no |
| Más 36.5 | 3.15 | -4.0 | 2 de 10 | 4 de 10 | 1 de 6 | no |
| Menos 36.5 | 1.33 | +4.0 | 8 de 10 | 6 de 10 | 5 de 6 | no |
| Más 37.5 | 3.70 | -5.0 | 1 de 10 | 3 de 10 | 1 de 6 | no |
| Menos 37.5 | 1.25 | +5.0 | 9 de 10 | 7 de 10 | 5 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |

### Tiros al arco de Cruz Azul (esperado por datos 5.8)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Menos 3.5 | 6.40 | -2.3 | 2 de 10 | 2 de 10 | 1 de 6 | no |
| Más 4.5 | 1.23 | +1.3 | 7 de 10 | 7 de 10 | 4 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Menos 4.5 | 3.85 | -1.3 | 3 de 10 | 3 de 10 | 2 de 6 | no |
| Más 5.5 | 1.47 | +0.3 | 5 de 10 | 5 de 10 | 3 de 6 | no |
| Menos 5.5 | 2.55 | -0.3 | 5 de 10 | 5 de 10 | 3 de 6 | no |
| Más 6.5 | 1.91 | -0.7 | 4 de 10 | 4 de 10 | 3 de 6 | no |
| Menos 6.5 | 1.83 | +0.7 | 6 de 10 | 6 de 10 | 3 de 6 | no |
| Más 7.5 | 2.62 | -1.7 | 2 de 10 | 2 de 10 | 0 de 6 | no |
| Menos 7.5 | 1.45 | +1.7 | 8 de 10 | 8 de 10 | 6 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Más 8.5 | 3.75 | -2.7 | 1 de 10 | 2 de 10 | 0 de 6 | no |
| Menos 8.5 | 1.24 | +2.7 | 9 de 10 | 8 de 10 | 6 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Más 9.5 | 5.50 | -3.7 | 0 de 10 | 1 de 10 | 0 de 6 | no |

### Tiros al arco de Toluca (esperado por datos 5.6)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Menos 1.5 | 7.20 | -4.1 | 1 de 10 | 0 de 10 | 1 de 6 | no |
| Más 2.5 | 1.25 | +3.1 | 9 de 10 | 10 de 10 | 5 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Menos 2.5 | 3.70 | -3.1 | 1 de 10 | 0 de 10 | 1 de 6 | no |
| Más 3.5 | 1.62 | +2.1 | 9 de 10 | 9 de 10 | 5 de 6 | SÍ |
| Menos 3.5 | 2.22 | -2.1 | 1 de 10 | 1 de 10 | 1 de 6 | no |
| Más 4.5 | 2.32 | +1.1 | 6 de 10 | 9 de 10 | 4 de 6 | no |
| Menos 4.5 | 1.57 | -1.1 | 4 de 10 | 1 de 10 | 2 de 6 | no |
| Más 5.5 | 3.65 | +0.1 | 3 de 10 | 8 de 10 | 3 de 6 | no |
| Menos 5.5 | 1.26 | -0.1 | 7 de 10 | 2 de 10 | 3 de 6 | no |
| Más 6.5 | 5.80 | -0.9 | 2 de 10 | 4 de 10 | 1 de 6 | no |
| Más 7.5 | 8.75 | -1.9 | 2 de 10 | 2 de 10 | 0 de 6 | no |

### Tiros al arco totales (esperado por datos 11.4)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Menos 6.5 | 6.90 | -4.9 | 0 de 10 | 0 de 10 | 0 de 6 | no |
| Menos 7.5 | 4.70 | -3.9 | 0 de 10 | 0 de 10 | 0 de 6 | no |
| Más 8.5 | 1.30 | +2.9 | 9 de 10 | 9 de 10 | 4 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Menos 8.5 | 3.30 | -2.9 | 1 de 10 | 1 de 10 | 2 de 6 | no |
| Más 9.5 | 1.52 | +1.9 | 6 de 10 | 8 de 10 | 4 de 6 | no |
| Menos 9.5 | 2.42 | -1.9 | 4 de 10 | 2 de 10 | 2 de 6 | no |
| Más 10.5 | 1.85 | +0.9 | 5 de 10 | 6 de 10 | 2 de 6 | no |
| Menos 10.5 | 1.88 | -0.9 | 5 de 10 | 4 de 10 | 4 de 6 | no |
| Más 11.5 | 2.35 | -0.1 | 2 de 10 | 4 de 10 | 1 de 6 | no |
| Menos 11.5 | 1.55 | +0.1 | 8 de 10 | 6 de 10 | 5 de 6 | no |
| Más 12.5 | 3.10 | -1.1 | 2 de 10 | 3 de 10 | 1 de 6 | no |
| Menos 12.5 | 1.34 | +1.1 | 8 de 10 | 7 de 10 | 5 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Más 13.5 | 4.20 | -2.1 | 1 de 10 | 2 de 10 | 1 de 6 | no |
| Menos 13.5 | 1.20 | +2.1 | 9 de 10 | 8 de 10 | 5 de 6 | SÍ (cuota < 1,50: no sirve de pata BB) |
| Más 14.5 | 5.70 | -3.1 | 1 de 10 | 2 de 10 | 0 de 6 | no |

### Tarjetas totales (solo amarillas en la serie; Betano cuenta puntos) (esperado por datos 5.93)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Más 3.5 | 1.23 | +2.4 | 8 de 10 | 6 de 8 | 4 de 6 | no |
| Menos 3.5 | 3.95 | -2.4 | 2 de 10 | 2 de 8 | 2 de 6 | no |
| Más 4.5 | 1.47 | +1.4 | 7 de 10 | 6 de 8 | 4 de 6 | no |
| Menos 4.5 | 2.57 | -1.4 | 3 de 10 | 2 de 8 | 2 de 6 | no |
| Más 5.5 | 1.87 | +0.4 | 4 de 10 | 5 de 8 | 2 de 6 | no |
| Menos 5.5 | 1.87 | -0.4 | 6 de 10 | 3 de 8 | 4 de 6 | no |
| Más 6.5 | 2.50 | -0.6 | 4 de 10 | 4 de 8 | 1 de 6 | no |
| Menos 6.5 | 1.50 | +0.6 | 6 de 10 | 4 de 8 | 5 de 6 | no |
| Más 7.5 | 3.50 | -1.6 | 3 de 10 | 3 de 8 | 1 de 6 | no |
| Menos 7.5 | 1.28 | +1.6 | 7 de 10 | 5 de 8 | 5 de 6 | no |

### Tarjetas de Cruz Azul (esperado por datos 2.7)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Más 1.5 | 1.37 | +1.2 | 6 de 10 | 5 de 8 | 6 de 6 | no |
| Menos 1.5 | 2.95 | -1.2 | 4 de 10 | 3 de 8 | 0 de 6 | no |
| Más 2.5 | 2.07 | +0.2 | 5 de 10 | 5 de 8 | 4 de 6 | no |
| Menos 2.5 | 1.70 | -0.2 | 5 de 10 | 3 de 8 | 2 de 6 | no |
| Más 3.5 | 3.60 | -0.8 | 3 de 10 | 2 de 8 | 1 de 6 | no |
| Menos 3.5 | 1.26 | +0.8 | 7 de 10 | 6 de 8 | 5 de 6 | no |

### Tarjetas de Toluca (esperado por datos 3.23)
| Línea | Cuota | Colchón | Local* | Visitante* | Directos | Cumple 7/10 |
|---|---|---|---|---|---|---|
| Más 2.5 | 1.50 | +0.7 | 7 de 10 | 5 de 8 | 2 de 6 | no |
| Menos 2.5 | 2.50 | -0.7 | 3 de 10 | 3 de 8 | 4 de 6 | no |
| Más 3.5 | 2.20 | -0.3 | 5 de 10 | 4 de 8 | 1 de 6 | no |
| Menos 3.5 | 1.62 | +0.3 | 5 de 10 | 4 de 8 | 5 de 6 | no |
| Más 4.5 | 3.55 | -1.3 | 3 de 10 | 2 de 8 | 1 de 6 | no |
| Menos 4.5 | 1.27 | +1.3 | 7 de 10 | 6 de 8 | 5 de 6 | no |

## Las 5 mejores líneas (cuota 21:10; ordenadas por respaldo conjunto: regularidad + contexto + p del modelo)
| # | Línea | Cuota | Esperado / colchón | X de 10 (L / V / directos) | Cumple | p modelo | Qué la respalda | Riesgo principal |
|---|---|---|---|---|---|---|---|---|
| 1 | **Toluca tiros al arco Más 3,5** | 1,62 | 5,6 / +2,1 | 9 / 9 / 5 de 6 | SÍ | 57 % | **Ambas**: regularidad (Toluca 9 de 10 con ≥ 4; fuera 4 de 5) y contexto (Cruz concede 5,0 al arco; ida 6; Toluca saldrá a contragolpear o a empatar el global) | Toluca se cierra con ventaja y 0-0/1-0 temprano de Cruz lo apaga; once sin Paulinho/Castro. Cuota en el tramo 1,50–3,00 de «al arco Más», vigilado |
| 2 | **Toluca remates Más 10,5** | 1,57 | 16,05 / +5,6 | 8 / 8 / 5 de 6 | SÍ | 59 % | **Regularidad** (fuera 4 de 5; ida 16) y contexto parcial (si Cruz marca primero, Toluca debe salir) | El modelo y Betano esperan ≈ 11,5–11,9: el colchón de +5,6 es contra los datos, no contra el mercado. Si Toluca defiende el +1, 9–10 remates son normales (Pachuca fuera 9, Monterrey 10) |
| 3 | **Cruz Azul remates Menos 22,5** (alternativa 21,5 @1,85) | 1,60 (1,85) | 16,4 / +6,1 (+5,1) | 9 / 10 / 5 de 6 | SÍ | no calculada (pool del modelo llega a Menos 19,5, p 37 % @2,65) | **Regularidad**; el contexto va **en contra** (Cruz obligado a atacar) | Es el guion invertido: si Toluca marca primero, Cruz se vuelca (su única salida sobre 21 en 10 partidos fue el 30 contra Pumas, con 69 % de posesión). Máximo UNA pata «Menos de un equipo» por combo |
| 4 | **Toluca remates Más 11,5** | 1,90 | 16,05 / +4,6 | 7 / 8 / 5 de 6 | SÍ (justo) | 48 % | **Regularidad** justa; mismo contexto que #2 | Cumple en el límite (7 de 10 del lado de Cruz) y el modelo le da menos de la mitad |
| 5 | **Ambos marcan: Sí** (compañera, es de goles) | 1,62 | sin línea | 7 / 7 / 5 de 6 | SÍ | 58 % | **Ambas**: regularidad y goles esperados 3,5; Cruz obligado y Toluca con gol en 8–9 de 10 | Decisivo = primeros tiempos cerrados; 1-0 Cruz sin gol de Toluca la cae. Cruz en casa: BTTS 2 de 3 |

Fuera de las 5 (se muestran, no cumplen o no sirven): tiros al arco totales Menos 11,5 @1,55 (L8 / V6, colchón +0,1, p 62 %: **no cumple**); Cruz al arco Menos 6,5 @1,83 (6/6, p 52 %: no cumple); Toluca al arco Más 4,5 @2,32 (L6 / V9: no cumple, p 39 %); remates totales Más/Menos 31,5 (no cumple); tarjetas Toluca Más 2,5 @1,50 (p 68 % del modelo, L7 / V5 de 8, **sin árbitro**: reserva si se anuncia y ValueStats lo respalda); Cruz al arco Menos 7,5 @1,45 (cumple 8/8 pero cuota < 1,50: no sirve de pata BB).

## Combos BB posibles (solo con estas estadísticas; precio real SIN leer)
Condición: cada pata ≥ 1,50, total real ≥ 5,00. El producto es solo un techo: Betano baja el precio cuando las patas se parecen (en este caso Toluca remates + Toluca al arco son del mismo equipo y se mueven juntas). **Hay que leer `mc-leg` antes de enviar y correr `bb_ficha.py completar/validar`** (ficha completa obligatoria, regla del 5-dic).

| Opción | Patas (cuotas) | Producto | X de 10 conjunto L / V / D | Lectura |
|---|---|---|---|---|
| **A** | Toluca al arco Más 3,5 (1,62) + Toluca remates Más 11,5 (1,90) + Cruz remates Menos 21,5 (1,85) | 5,69 | 6 / 8 / 5 de 6 | 3 patas, 3 con «cumple» (una de ellas justa), una sola pata «Menos de un equipo». Es la que más se acerca al guion «Toluca contragolpea, Cruz chuta de lejos». Margen de precio pequeño sobre 5,00 |
| **B** | Toluca al arco Más 3,5 (1,62) + Toluca remates Más 10,5 (1,57) + Cruz remates Menos 20,5 (2,20) | 5,60 | 7 / 7 / 5 de 6 | Mejor conjunto histórico, pero Cruz Menos 20,5 queda a 0,5 de lo que hizo en la ida (20) y el modelo espera 19,0: patas más frágil |
| **C** | Toluca al arco Más 3,5 (1,62) + Toluca remates Más 11,5 (1,90) + BTTS Sí (1,62) + Cruz remates Menos 22,5 (1,60) | 7,98 | 5 / 7 / 5 de 6 | 4 patas; el conjunto de Cruz baja a 5 de 10: más precio, menos facilidad |
| (modelo) | Goles Más 2,5 + BTTS Sí + Toluca al arco Más 3,5 + Toluca remates Más 11,5 | 7,83 | n/c | Primer candidato del modelo (p simulada 23,3 %, cuota justa 4,23); incluye Goles Más 2,5 (L9 / V6: no cumple) |

Cuota 1,50–1,99 en todas las patas: no hay pata «polvo de leche». Con 3 patas = lotería, stake mínimo (regla BB). Ninguna combinación lleva fouls, fueras, saques de meta ni tarjetas.

## Lo que se pide leer antes de enviar
1. **Onces oficiales (~21:00 en adelante):** Ibáñez, Paulinho, Castro; si Toluca no alinea a sus rematadores, #1/#2/#4 se revisan; si Cruz juega con tres centrales, #3 pierde margen.
2. **Precio real `mc-leg`** de A, B y C; si ningún precio llega a 5,00 con las patas de Toluca juntas, cambiar una por BTTS o por Cruz Menos 20,5.
3. **Árbitro** (ValueStats) solo si se quiere abrir tarjetas.
4. Confirmar el desempate de la liguilla (de él depende cuánto necesita Cruz el 1-0).

## Límites de la muestra
- Series de 10 partidos por equipo (Toluca tarjetas n = 8; amarillas, no puntos). Cruz en casa **solo 3 partidos** de sus últimos 10 y Toluca fuera **5**: los splits de sede son pistas, no X de 10.
- Los directos (6) incluyen un Campeón de Campeones y partidos de 2025; peso bajo.
- El modelo (Cruz favorito 65 %) y los datos de equipo (Toluca remata más que Cruz) no coinciden; las tablas de colchones de arriba miden contra los datos. La tasa histórica de «cumple» no es validada en este mercado (los criterios vienen de tipsters sin resultados verificados); «Menos de un equipo» tiene 8 de 17 en los BB propios.
- p del modelo salen de las simulaciones de candidatos de las 21:10 (`bb/cands_*.json`); EV con boost, p prudente y equilibrio no se calcularon aquí (falta `bb_ficha.py` con el precio real).
- Faltas, fueras, saques de meta/banda: sin línea en Betano; solo esperado. No hay estrategia propia para saques de banda.
