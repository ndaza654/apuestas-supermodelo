# Cruz Azul - Toluca · remates, tiros al arco, faltas, fueras, saques (BB2, con onces oficiales)
Semifinal de vuelta Liga MX Apertura · 5-dic-2026 22:00 Bogotá · Estadio Azteca · clave `cruz-azul-deportivo-toluca-fc`
Escrito ≈ 21:50 Bogotá. Agente `partido` (segunda pasada tras los onces OFICIALES).

**Fuentes y hora.** Cuotas: `bb/catalogo_cruz_2110.json` (Betano 21:10; sin relectura posterior; sin precio real `mc-leg`). X de 10 y esperados: ficha `entradas/cruz-azul-deportivo-toluca-fc.json` (últimos 10 de cada equipo, cualquier sede, Sofascore) y la tabla de líneas del documento `_partido_bb.md` (mismas cifras). Contexto: `bb/contexto_cruz_toluca_2135.md` (ACTUALIZACIÓN 21:36). Series por partido recalculadas a mano desde `ficha.forma` (abajo).

## Enfoque de mercados
Pesan remates y tiros al arco (por equipo y total): el contexto nuevo (Toluca sin sus 4 atacantes; Cruz obligada, 1-2 global) empuja Cruz arriba y Toluca abajo. **Faltas, fueras de juego, saques de meta y saques de banda: Betano NO ofrece líneas en este partido** (catálogo de 197 mercados revisado por nombre: solo hay córners, tiros al arco, remates, tarjetas, goles, resultado y jugador). Solo existe el esperado de la ficha (faltas 24,5; fueras 3,55; saques de meta 17,55; saques de banda 38,05): sin mercado no hay pata.

## Lo que los datos dicen y lo que NO pueden decir
**Ausentes de Toluca.** La ficha no trae alineaciones por partido ni historial de jugadores de este partido (`jugadores_hist` vacío; `jugadores_sofascore/` vacío). Lo único: `agentes/..._jugadores_bb.md` tiene minutos de los últimos 4 partidos de Toluca: Paulinho, N. Castro, Helinho y A. Vega jugaron los 4 (63-90 min). **No existe en la muestra ningún partido de Toluca sin esos cuatro (confirmado solo para los últimos 4; los 6 más viejos no tienen alineación en el repo).** Por tanto no se puede medir «cómo le fue a Toluca sin ellos»: los X de 10 de Toluca se hicieron con ellos en cancha (al menos en 4 de 10, probablemente en más).
Indicio de dependencia (n 4, alineación de partidos no verificada con la fecha): en esos 4 partidos los cuatro suman 52 remates y 21 tiros al arco; el equipo hizo 63 y 23 (16/19/19/9 remates; 6/8/6/3 al arco). Es decir ~80 % de los remates y ~90 % de los tiros al arco de Toluca en ese tramo pasaron por ellos (cifra por confirmar: los minutos y las cifras de jugador vienen de otra lectura y pueden no coincidir partido a partido). Suplentes que sí figuran: Viñas (1, 2, 1 remates en 27/85/15 min), Angulo, P. Pérez, J. Díaz (12-45 min, sin cifras en el repo).

**Toluca de visitante (5 partidos).** Remates 19-9-18-14-17 (media 15,4), al arco 8-3-7-5-8 (media 6,2). Concedió 15-21 remates y 6-13 al arco como visitante.
**Toluca vs rivales que supongo de nivel alto** (Cruz ida, América, Tigres, Pachuca, Monterrey; la ficha no trae la tabla, el criterio es mío): remates 16, 9, 10, 18, 17 (media 14,0); al arco 6, 3, 7, 7, 8 (media 6,2). Pachuca fuera 9 remates / 3 al arco (perdió 0-2); Monterrey en casa 10 / 7 (ganó 4-0): los dos partidos con menos remates fueron con marcador decidido o rival que le quitó la pelota.
**Toluca, 10 partidos:** remates 16,19,19,9,10,18,14,32,31,17 (≥10: 9 de 10; ≥11: 8 de 10); al arco 6,8,6,3,7,7,5,6,6,8 (≥4: 9 de 10; ≥3: 10). Los 32 y 31 son en casa con 71-76 % de posesión (no viajan a un Azteca contra un 5-3-2 local).
**Cruz Azul, 10 partidos:** remates 20,17,16,15,18,15,15,10,15,30 (media 17,1; >20 solo 1 de 10, el 30 contra Pumas con 69 % de posesión); en casa solo 3 partidos: 17, 15, 15. Al arco 2,4,8,3,7,5,7,5,9,6 (media 5,6; ≥5: 7 de 10; ≥6: 5 de 10; ≥8: 2 de 10). Cruz concede 9-19 remates (media 13,6) y 1-8 al arco (media 5,0); Toluca concede media 15,7 / 6,0.
**Cruz obligada a atacar:** no hay dato por marcador ni por minuto en la ficha (solo totales del partido y 1T de algunas series); no puedo medir cuánto sube Cruz perdiendo la eliminatoria. Referencia: en la ida Cruz hizo 20 remates (2 al arco) a pesar de ir de visitante.

## ¿Qué líneas del contexto «a favor de Cruz» tienen respaldo en los datos?
| Línea (Betano 21:10) | Cuota | X de 10 Cruz / Toluca concede | Respaldo en datos |
|---|---|---|---|
| Cruz remates Más 18.5 / 20.5 / 21.5 | 1,30 / 1,62 / 1,88 | 2-4 / 1 / 0-1 de 10 | **NO.** Solo respalda el contexto. Cruz pasó de 20 remates 1 vez en 10 y Toluca concede máximo 21. Betano ya pone la mediana en ~21 (por encima de los datos: 16,4) |
| Cruz tiros al arco Más 4.5 | 1,23 (<1,30) | 7 / 7 de 10; directos 4/6 | **SÍ**, pero cuota baja |
| Cruz tiros al arco Más 5.5 | 1,47 | 5 / 5 de 10; directos 3/6 | **Parcial** (no cumple 7 de 10; esperado datos 5,8, colchón +0,3; el modelo previo daba 6,5) |
| Toluca tiros al arco Menos 3.5 / 4.5 / 5.5 | 2,22 / 1,57 / 1,26 | 1 de 10 (Toluca) / 1 de 10; 4.5: 4 y 1 | **NO** (Toluca hizo ≥4 al arco en 9 de 10). Solo respalda el contexto de las bajas |
| Toluca remates Menos 10.5 / 11.5 / 12.5 / 13.5 | 2,32 / 1,85 / 1,53 / 1,33 | 2 / 2 · 3 / 2 · 4 / 2 · 5 / 2 de 10 | **NO** (solo contexto) |
Conclusión: **ninguna línea de «Cruz Más» ni de «Toluca Menos» tiene respaldo de regularidad;** lo único con datos es Cruz tiros al arco Más 4.5 (1,23, por debajo de 1,30) y, a medias, Más 5.5. El contexto nuevo es real (bajas confirmadas en el once oficial), pero la muestra no contiene ese escenario, y Betano ya lo descuenta en parte (Toluca remates Menos 10.5 paga 2,32).

## Las 6 mejores líneas (cuota ≥ 1,30; ordenadas por respaldo conjunto)
Regla de armado: máximo UNA pata «Menos de un equipo» por combo (lección: 8 de 17). Ninguna de estas tiene precio real `mc-leg` leído.
| # | Línea | Cuota | X de 10 Cruz / Toluca* | Directos | Cumple | Respalda | Riesgo |
|---|---|---|---|---|---|---|---|
| 1 | **Tiros al arco totales Más 8.5** | 1,30 | 9 / 9 (partido completo de cada uno) | 4 de 6 | SÍ | Regularidad: totales de al arco por partido Cruz 8,9,9,11,15,9,11,10,13,11 y Toluca 8,17,11,10,9,13,12,10,11,21 (solo 8 falla en cada una). Contexto: Cruz sube, Toluca baja: se compensan | Si Toluca cae a 2-3 al arco y Cruz no pasa de 6, queda justo; margen de 1 tiro |
| 2 | **Remates Cruz Menos 22.5** (alterna 23.5 @1,44 / 21.5 @1,85) | 1,60 | 9 / 10 | 5 de 6 | SÍ | Regularidad fuerte (Cruz ≥23 remates: 1 de 10; Toluca concede máx. 21). Contra el contexto: Cruz obligada | Va contra el guion «Cruz se vuelca»; es la pata «Menos de un equipo» del combo. Si Toluca marca primero, Cruz sube a 24+ |
| 3 | **Tiros al arco totales Menos 12.5** | 1,34 | 8 / 7 | 5 de 6 | SÍ | Regularidad + contexto: Toluca sin sus rematadores baja el techo; total máximo 21 (Toluca-Tigres, con ellos) | Con Cruz volcada y Toluca en contragolpes, 13+ posible; 8 y 7 de 10 son justos |
| 4 | **Tiros al arco Cruz Azul Más 5.5** | 1,47 | 5 / 5 | 3 de 6 | NO | Contexto (obligada, local, favorita 65 %) + esperado 5,8 (modelo 6,5) | Sin regularidad; en casa Cruz hizo 4, 5, 9 al arco |
| 5 | **Tiros al arco Cruz Azul Menos 7.5** | 1,45 | 8 / 8 | 6 de 6 | SÍ | Regularidad (Cruz ≥8 al arco: 2 de 10) | Es «Menos de un equipo» (no combinar con la #2) y va contra el contexto de volumen de Cruz |
| 6 | **Remates Toluca Más 9.5** | 1,34 | 9 / 9 | 5 de 6 | SÍ en papel | Regularidad histórica: Toluca ≥10 remates en 9 de 10 | **Alto: depende de Paulinho/Castro/Helinho/Vega (ver arriba), que no juegan.** Contexto en contra. Se lista solo para decir que el «cumple» de Toluca no es confiable hoy |
Fuera de la lista por cuota < 1,30: Cruz tiros al arco Más 4.5 @1,23 (7/7, sí cumple y es la mejor respaldada del contexto «Cruz»), Toluca al arco Más 2.5 @1,25, Toluca al arco Menos 5.5 @1,26, total remates Menos 37.5 @1,25, Toluca remates Menos 14.5 @1,20.
**Toluca al arco Más 3.5 @1,62 (9 / 9, cumple) y Toluca remates Más 10.5 @1,57 / 11.5 @1,90: marcadas «no confiables»** por la dependencia de los 4 ausentes; el «X de 10» ya no describe a este Toluca.
*Local* = Cruz, Visitante* = Toluca para líneas de equipo propias; para líneas de Toluca se invierte (ver `_partido_bb.md`).

## Lectura de partido (fichas `remates_tiros_arco.md`, `saques_fueras.md`, `tarjetas_faltas.md`)
### Remates y tiros al arco
| Punto | Dato leído | Veredicto |
|---|---|---|
| 1 Dominio | Cruz xG 1,9 / Toluca 1,8 (datos); modelo Cruz 65 %, 19,0 vs 11,9 remates (previo a onces); ida: remates 20-16, al arco 2-6 | Cruz arriba por modelo y contexto; **datos de los 10 no lo muestran** (Cruz 17,1 vs Toluca 18,5) |
| 2 Necesidad | Cruz debe ganar (1-2); Toluca pasa con empate | **A favor** de Cruz Más y Toluca Menos (contexto, sin dato propio de la muestra) |
| 3 Rival que se encierra | Toluca visitante: 19-9-18-14-17 remates; Cruz concede 13,6 / 5,0 al arco. Toluca sin delanteros probablemente se cierra más | **Mixto:** remates de lejos de Cruz sí, al arco no (Cruz Más 5.5 = 5 de 10) |
| 4 Marcador temprano | Sin dato por minuto. Si Cruz marca primero, global 2-2 y Toluca debe salir; si Toluca marca, Cruz se vuelca | Doble filo, **sin dato** |
| 5 Portero y bajas | Gudiño / H. González (Toluca portero oficial: ver once, en la ficha sigue H. González). Toluca **sin Paulinho, Castro, Helinho, Vega**; Cruz con Ibáñez y G. Fernández | **A favor** Cruz Más / **en contra** de Toluca (la regularidad de Toluca no vale) |
| 6 Liga/nivel | Liga MX ambos | Neutro |
| 7 Regularidad ≥7/10 | Ver tabla de arriba | Cumplen: total al arco Más 8.5 / Menos 12.5, Cruz remates Menos 20.5-23.5, Cruz al arco Menos 7.5/8.5; no cumplen: Cruz remates Más, Cruz al arco Más 5.5, Toluca Menos |
### Saques de meta, fueras de juego, saques de banda
Sin línea en Betano: saques de meta (esperado 17,55; ida 9-16), fueras (3,55; ida 1-1), saques de banda (38,05; la ficha de estrategia no tiene criterio) → **sin dato de mercado, sin pata**. Punto de la ficha «si el rival remata poco el dominador tendrá pocos saques de meta»: aplica a Toluca (menos remates desviados → menos saques de meta de Cruz), pero no hay línea.
### Faltas y tarjetas
Sin línea de faltas. Árbitro no anunciado (sin `arbitros/<clave>.json`): según la ficha de tarjetas no se sugiere tarjetas. Faltas: esperado 24,5 (Cruz 11,7 / Toluca 12,8), zona neutra; Toluca hizo 24 faltas y 5 amarillas en la ida (máx. de la muestra); el favorito comete menos faltas. Tarjetas con cuota ≥ 1,50: ninguna cumple 7 de 10.

## Predicciones comprobables para el `guion` (mercado directo y cuota ≥ 1,35)
1. **Tiros al arco totales: 9 o más** (Más 8.5 @1,30, justo en el límite; si se exige ≥1,35 usar Menos 12.5 @1,34 como alternativa: 12 o menos).
2. **Cruz Azul remata 22 o menos** (Menos 22.5 @1,60; 9 y 10 de 10).
3. **Cruz Azul al arco 5+** (Más 5.5 @1,47; sin cumple; es la lectura del contexto «Cruz obligada»).
4. Sin predicción de faltas, fueras, saques de meta o de banda (sin línea).

## Límites
- No hay muestra de Toluca sin sus cuatro atacantes ni alineaciones por partido en el repo; el efecto de las ausencias solo se estima con los 4 últimos partidos (n 4, alineación de partido no verificada con la fecha).
- «Rivales de nivel alto» es criterio mío (sin tabla en la ficha); n 5.
- Sin datos por minuto/marcador: no se mide cuánto sube Cruz yendo atrás en el global.
- Cuotas de las 21:10, sin precio real del Bet Builder; p del modelo previa a los onces (no recalculada); árbitro sin anunciar; regla de desempate de la liguilla sin confirmar (de ella depende cuánto necesita Cruz).
- Criterios de tipsters sin resultados verificados. El usuario decide y apuesta.
