# Lectura de jugadores · Guadalajara Chivas – CF Monterrey (Liga MX, semifinal Apertura)
Escrito 6-dic-2026 ~19:10 Bogotá (partido 21:07). Fuente: ficha `ficha_guadalajara-chivas-cf-monterrey.md`, `entradas/…json`, `sofascore/…json`, `contexto/…json`, `raw/bet_guadalajara-chivas-cf-monterrey.txt` (Betano leído 6-dic 02:52 UTC = 5-dic 21:52 Bogotá). Ficha leída: `estrategias/jugadores.md` y `estrategias/lectura_usuario.md`.

## Veredicto: jugadores NO entran en este partido
Tres bloqueos independientes, cada uno suficiente:
1. **Betano no ofrece ningún mercado de jugador** en este evento (0 líneas `P|` en la lectura; 495 mercados, todos de equipo/partido). No hay remates, tiros al arco, faltas, atajadas, anota-o-asiste ni goleador de jugador que leer. No se inventan líneas (regla 3).
2. **Sin once**: `alineacion: null`, `fuentes_xi` vacío, contexto dice «Sin alineación publicada: los mercados de jugador no se recomiendan». El oficial sale ≈ 20:05 Bogotá; a las 19:10 no hay ni probable.
3. **Sin historial por jugador**: `jugadores_sofascore/…json` vacío (`{}`), `jugadores_n = 0`, `entradas.jugadores = []`. Sofascore avisó «sin once publicado: se guardó todo el historial» pero no quedó nada. La ficha dice «Ninguna línea de jugador cumple 7 de 10 con muestra suficiente».

## Lectura de jugadores, punto por punto (`estrategias/jugadores.md`)
| # | Punto de la ficha | Dato leído | Veredicto |
|---|---|---|---|
| 1 | Solo con once oficial/probable (fuente y hora) | Ninguno publicado a las 19:10 | **En contra / sin dato** |
| 2 | Esperado = tasa/90 × minutos/90 × factor rival | Sin historial por jugador ni minutos esperados | **Sin dato** |
| 3 | Rival: qué concede al puesto/rol; portero rival para tiros al arco | Solo equipo: Monterrey concede 4,7 tiros al arco y 12,3 remates por partido; Chivas concede 4,3 y 11,2. Sin dato por puesto ni portero | **Sin dato** (equipo: neutro-leve a favor del volumen de tiros) |
| 4 | Guion: delantero del que domina; mediocampista del que defiende comete más faltas | Posesión Chivas 55,6 % / Monterrey 53,0 % (los dos «dominan» en su media): no hay dominador claro; Chivas es 1.º y local, 1X a 1,26 | **Neutro**: sin favorito claro no aplica «atajadas del portero rival» (regla 1 de lectura_usuario) |
| 5 | Regularidad ≤ 10 jugados y minutos | No existe | **Sin dato** |
| 6 | Goleador (solo si el usuario lo pide) | No lo pidió; Betano tampoco lo ofrece aquí | No aplica |

Contexto de este partido (fuente: `contexto/…json`, Sofascore 5-dic 23:35): semifinal, Chivas 1.º (33 pts), Monterrey 6.º (27 pts); decisivo → primeros tiempos cerrados; tarjetas sube en Chivas (7,3 en últimos 3); Monterrey remata más últimamente (31,3 en últimos 3 contra 25,3). Árbitro sin anunciar. Nada de esto sustituye al dato individual que falta.

## Qué sí se puede usar en vez de jugadores (equipo, con regularidad; informativo para el combo)
Cumplen 7 de 10 en ambos y cuota ≥ 1,50 en el cupón potencial: **tiros al arco visitante (Monterrey) Más 3.5 @1,67** (L 7/10, V 8/10, D 5/6; colchón +1,0) y **tiros al arco total Más 8.5 @1,78** (7/10, 8/10, D 5/6; +1,1); córners total Menos 11.5 @1,50 (7/10, 8/10; +0,6) y goles Menos 3.5 @1,37 (<1,50: no sirve como pata BB). Son líneas de equipo: las evalúa el agente correspondiente; aquí solo se dejan como sustituto del hueco de jugadores. Ojo: las dos de tiros al arco son de la misma familia (Betano baja el precio BB cuando las patas se parecen).

## Predicción comprobable para el `guion` (no depende de jugadores)
- «Entre los dos suman ≥ 8 tiros al arco» (esperado 9,6; 7,5 @1,44 y 8,5 @1,78; directos 10,7 de promedio): se califica con el total de tiros al arco del partido. Para el guion la línea con cuota ≥ 1,35 es 7,5 (≥ 8 tiros).
- Si el once oficial (≈ 20:05) trae a los delanteros y extremos de ambos, la lectura de jugadores se reabre solo si el usuario puede leer en Betano un mercado de jugador (hoy no existe) o si hay historial por jugador (hoy no).

## Qué lo cambiaría
Betano publicando mercados de jugador en este evento y un once oficial con historial leído de esos jugadores (Sofascore `jugadores_sofascore`, últimos 10). Sin ambos, «jugadores no entran».
