# Jugadores — Once Caldas – Independiente Santa Fe (6-dic, 18:30 Bogotá)

Lectura del especialista de jugadores. Veredicto: **jugadores no entran** (sin once, sin historial, sin mercado de jugador en Betano).

## Lo que se verificó (hechos del repo)
- **Betano:** `raw/bet_once-caldas-independiente-santa-fe.txt` (leído 5-dic 21:52 Bogotá) trae 14 líneas de equipo/partido (L) y 14 únicos (U). **Cero líneas `P|` de jugador**: Betano no ofrece remates, tiros al arco, faltas, atajadas, anota/asiste ni goleador de jugador en este partido, o no se leyeron. No hay cuota de jugador que evaluar.
- **Once probable/confirmado:** ninguno. `alineaciones_sofascore/` está vacía; `contexto/<clave>.json` dice «Sin alineación publicada: los mercados de jugador no se recomiendan». ESTADO.md: sin once oficial; el oficial sale ≈ 17:30 y no hay relectura.
- **Historial por jugador:** `jugadores_sofascore/once-caldas-independiente-santa-fe.json` está vacío ({}); ESTADO.md: «historial de jugadores: no se recolectó» (jornada solo de equipo/partido). `ficha.jugadores = []`: «Ninguna línea de jugador cumple 7 de 10 con muestra suficiente».

## Lectura de jugadores (ficha `estrategias/jugadores.md`, punto por punto)
| Punto | Dato leído | Veredicto |
|---|---|---|
| 1. Once oficial/probable (fuente y hora) | Ninguno publicado ni leído | En contra (sin dato) |
| 2. Esperado = tasa/90 × minutos/90 × factor rival | Sin tasas ni minutos por jugador | Sin dato |
| 3. Qué concede el rival al puesto / portero rival | Sin datos de jugador; solo equipo: Santa Fe concede 4,5 córners | Sin dato de jugador |
| 4. Guion (delantero del que domina, mediocampista del que defiende) | Mercado 1X2: Once Caldas 2,05, X 3,30, Santa Fe 3,85; goles esperados 2,1 vs línea 2,2 (partido parejo, 1T cerrado) | Sin dominador claro: no respalda a ningún jugador concreto |
| 5. Regularidad ≤ 10 jugados y minutos | Sin historial | Sin dato |
| 6. Goleador (solo si el usuario lo pide) | No pedido; sin mercado `an`/`aoa` leído | No aplica |

## Lectura tipo usuario (lectura_usuario.md, regla 3-4)
Portero rival del dominador o delantero titular del que domina: aquí no hay favorito claro (local 2,05; Santa Fe 3,85 pero 3.º del grupo con 5 pts y mejor GF) y ni siquiera hay once. La regla 3 exige once probable + historial: no se cumple. No se propone pata de jugador.

## Predicción comprobable para el guion (equipo, no jugador)
- Partido de pocos goles y 1T cerrado: **goles 1T Menos de 1,5** (cuota 1,33 del 1T 1,5: ver `lineas.csv`; la línea Más 0,5 1T paga 1,50). Se comprueba con el marcador al descanso (≤ 1 gol en el 1T).
- Ninguna predicción de jugador: sin datos no se escribe.

## Qué haría falta para que entren jugadores
1. Once oficial ≈ 17:30 (Sofascore `/event/<id>/lineups`, o Flashscore).
2. Historial de los 22 titulares (últimos 10 partidos, minutos/remates/al arco/faltas) con `sofascore_decod.py`, y 40–70 líneas `P|` de Betano.
3. Solo entonces: X de 10 propio ≥ 7, minutos esperados, y contexto; sin usar la p del modelo de jugador (inflada 7–26 puntos).

## Límites
No se abrieron los JSON crudos de Betano ni Flashscore. Solo hubo una lectura de Betano (5-dic 21:52). No se descartó ninguna línea de Betano por colchón; simplemente no hay líneas de jugador.
