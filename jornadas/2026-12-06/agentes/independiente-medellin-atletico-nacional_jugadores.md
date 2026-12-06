# Independiente Medellín – Atlético Nacional · Jugadores (6-dic-2026, 18:30 Bogotá)

Escrito el 6-dic (tarde) por el agente `jugadores`. Fuentes leídas en el repo: `estrategias/jugadores.md`, `estrategias/lectura_usuario.md`, ficha (clave `jugadores` = lista vacía), `jugadores_sofascore/<clave>.json` (contiene `{}`), `alineaciones_sofascore/` (carpeta vacía), `contexto/<clave>.json`, `notas/<clave>.json`, `ESTADO.md`, `raw/bet_<clave>.txt` (conteo de líneas `P|` = 0) y el catálogo BB `bb/catalogo_1500.json` (leído 6-dic 19:59 UTC = 14:59 Bogotá).

## Veredicto
**Jugadores no entran en este partido.** Tres razones, cualquiera basta:
1. **Sin once probable ni confirmado.** `alineaciones_sofascore/` está vacía, `notas/` dice «sin onces oficiales», `contexto` dice «Sin alineación publicada: los mercados de jugador no se recomiendan». El once oficial sale ≈ 17:30 Bogotá; no estaba en el repo al escribir esto.
2. **Sin historial por jugador.** `jugadores_sofascore/<clave>.json` = `{}`; `ESTADO.md`: «Historial de jugadores: no se recolectó (jornada solo de mercados de equipo/partido)». No hay minutos, remates ni «X de 10» de ningún jugador. No se rellena.
3. **Betano no ofrece mercados de jugador de estadística en este partido.** La lectura de cuotas (6-dic 02:52 UTC) trae 0 líneas `P|`. En el catálogo BB solo hay «Anotar en cualquier momento» (vacío, sin selecciones), «Jugador que anota 2 o más goles» (Morelos 6,40; Rengifo 11,75; el resto ≥ 14) y «Hat-trick» (Morelos 24+). No hay remates, tiros al arco, faltas, atajadas ni anota o asiste. Las dos que existen son lotería de cuota alta, sin historial: fuera.

## Lectura de jugadores (cada punto de `estrategias/jugadores.md`)
| Punto de la ficha | Dato leído | Veredicto |
|---|---|---|
| 1. Once oficial/probable (fuente y hora) | Ninguno publicado en el repo (carpeta de alineaciones vacía; notas «sin onces oficiales», escritas 5-dic 23:45). Una sola lectura de Betano, sin relectura. | Sin dato → en contra (no se recomienda nada) |
| 2. Esperado = tasa/90 × minutos/90 × factor rival | Sin tasas por jugador ni minutos esperados. | Sin dato |
| 3. Rival: qué concede al puesto; portero rival | Solo nivel de equipo (ficha): Medellín concede 14,2 remates y 5,2 tiros al arco por partido; Nacional concede 9,7 y 3,0. Sin datos de porteros ni de puestos. | Equipo: a favor de volumen de Nacional; jugador: sin dato |
| 4. Guion: delantero del que domina; mediocampista del que defiende | Domina Nacional (posesión 62,7 % contra 46,3 %; remates esperados 15,25 contra 10,6; tiros al arco 5,35 contra 3,65; xG 1,4 contra 0,9). Clásico decisivo (Group A, Nacional 1.º, Medellín 2.º, 6 pts cada uno), árbitro Wilmar Roldán (4,9 amarillas por partido, 8 penales en 20). | A favor en abstracto del delantero/extremo de Nacional y del portero de Medellín; imposible concretar sin once ni historial |
| 5. Regularidad en últimos ≤ 10 partidos jugados y minutos | Sin historial de ningún jugador. | Sin dato |
| 6. Goleador (solo si el usuario lo pide) | No lo pidió para esta jornada. Betano solo ofrece «2+ goles» y «hat-trick» (cuotas ≥ 6,40) y «anotar en cualquier momento» vacío. | No aplica |

## Cruce con la lectura del usuario (`lectura_usuario.md`, regla 1 y 3)
La regla «favorito que domina → atajadas del portero rival / tiros al arco del favorito» apuntaría aquí a **atajadas del portero de Medellín** y **tiros al arco de un delantero de Nacional**. Pero Betano no ofrece ninguna de las dos en este partido, y sin once ni historial no hay jugador que nombrar. Equivalente de equipo que sí existe en el repo: la ficha no trae línea de remates ni tiros al arco de equipo en las cuotas leídas (solo goles, córners, tarjetas, 1X2, ambos marcan). Por tanto, esa lectura no se puede convertir en pata.

## Predicción comprobable para el `guion` (sin cuota directa, no se inventa precio)
- Nacional termina con más tiros al arco que Medellín (esperado 5,35 contra 3,65; sin mercado directo en Betano: «sin cuota directa»).
- Nacional tiene más posesión que Medellín (62,7 % contra 46,3 % de promedio).
- No es una pata apostable; solo sirve para calificar la lectura de quién domina.

## Qué cambiaría el veredicto
Solo si (a) sale el once oficial ≈ 17:30 y (b) se recolecta el historial de los 22 titulares y (c) Betano publica un mercado de jugador de estadística. Con la ventana de 1 h y sin tiempo para (b) y (c), lo realista es **no jugadores** para el BB de este partido: las patas viables son de equipo (ver agentes `goles`, `corners`, `partido`).

## Límites declarados
- Una sola lectura de Betano (6-dic 02:52 UTC para cuotas de línea; catálogo BB 14:59 Bogotá). Sin relectura posterior.
- No se leyó Sofascore/Flashscore en vivo en esta tarea (sin navegador); solo lo que está en el repo.
- No se usó la p del modelo de jugador (inflada 7–26 puntos).
