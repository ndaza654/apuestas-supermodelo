# Aston Villa – Everton · Estadísticas del partido (remates, tiros al arco, faltas, fueras, saques de meta y de banda)
Premier League · 2-dic-2026 15:15 Bogotá · árbitro Thomas Bramall.

## Lectura de remates y tiros al arco (`estrategias/remates_tiros_arco.md`)
| # | Punto | Dato | Signo | Origen |
|---|---|---|---|---|
| 1 | Dominio | Villa 14,2 remates a favor, concede 14,6; Everton 12,6 a favor, concede **16,8**; tiros al arco 4,5/4,8 y 4,6/4,7; modelo 17,2 contra 12,0 remates y 5,2 contra 3,8 al arco | + Villa remata más; + Everton llega igual al arco | ficha, modelo |
| 2 | Necesidad | nadie necesita ganar (mitad de tabla) | = | notas |
| 3 | Rival encerrado | Everton despeja mucho (30,4 por partido) y concede remates bloqueados (5,6): muchos remates de Villa, no todos al arco | + remates Villa, = al arco | ficha (estilo) |
| 4 | Marcador temprano | Villa con 8 vallas en blanco en 1T, Everton sin gol en 1T fuera: 1T cerrado | − 1T de al arco | notas |
| 5 | Portero y bajas | Everton sin Tarkowski (roja): defensa con Keane–Branthwaite; Pickford titular; Villa sin Onana/Ruggeri (Sofascore) | + al arco de Villa | alineaciones |
| 6 | Liga | Premier | = | — |
| 7 | Regularidad / directos | Remates total Más 24,5 ✓ (8 y 7 de 10) pero directos 3 de 6 y media de los directos 24,7; tiros al arco total Más 6,5 ✓ (8 y 9 de 10), directos 4 de 6 y media 6,8 | + con cuidado: los directos son más bajos | ficha, contexto |

## Lectura de faltas
- Esperado 24,3 (línea 23,5). Villa comete 11,7 y concede 15,1; Everton comete 10,2. **Bramall** pita en la Premier 2026/27 21,5 faltas por partido (6 partidos) y 21,55 en 2025/26 (22): por debajo de la línea 23,5 (ValueStats). Directos: 26,7 de media.
- No hay línea de faltas que cumpla. Total Más 23,5 @2,00 (7 y 3 de 10) / Menos @1,75 (3 y 7): partido dividido. Lectura: el árbitro y la liga empujan a **Menos**, los directos a Más; no es pata para combinar.

## Lectura de fueras de juego y saques (`estrategias/saques_fueras.md`)
- **Fueras:** esperado 3,3 (Villa 1,0, Everton 2,3); el modelo da 4,2 y los directos 4,8 de media (en contra de Menos). Total Menos 5,5 @1,27 ✓ (9 y 10 de 10) y Everton Menos 4,5 @1,21 ✓; Menos 4,5 @1,57 no cumple (5 y 8). «Fueras Menos funcionó» (lección).
- **Saques de meta:** esperado 14,9 (Villa 7,65, Everton 7,25); el modelo espera más para Everton (8,7) porque Villa remata más. Total Menos 18,5 @1,24 ✓; Everton Menos 8,5 @1,80 ✓ (8 y 8 de 10; D 3 de 6) choca con el modelo (8,7 esperados): se muestra pero no se empuja. «Saques de meta Más» (foco del usuario): ninguna línea Más cumple (total Más 12,5 @1,26: 8 y 6 de 10; Villa Más 5,5 @1,38: 7 y 6). Lección: no apostar saques de meta totales con dominador claro (aquí no lo hay).
- **Saques de banda:** sin estrategia propia. Total 30,5 (Más 1,91 / Menos 1,83; 2 y 6 de 10 en Más), directos 36,8 de media. 1.er tiempo Menos 15,5 lleva **alerta del modelo** (se aleja 22 pts del mercado): no usar.

## Lectura (resumen)
- Las de este bloque con regularidad y algo de contexto: **tiros al arco total Más 6,5 @1,22** (foco del usuario; 8 y 9 de 10; esperado 9,3), **Everton tiros al arco Más 2,5 @1,32** (7 y 8; Everton llega 4,6 al arco por partido y Villa concede 4,8), **Everton remates Más 9,5 @1,28** (8 y 7; Villa concede 14,6) y **fueras total Menos 5,5 @1,27**.
- En contra de todas las «Más»: los directos (remates 24,7 y al arco 6,8 de media). Por eso la línea de al arco se queda en 6,5 y no en 7,5 (@1,42, 8 y 6 de 10).

**Predicción comprobable:** `{"tipo":"mas_remates","equipo":"local"}`, `{"tipo":"al_arco_mas","linea":6.5}`.

## Todas las líneas de Betano de este mercado
Fuente: `registro/lineas.csv` (extracto del partido) + `informes/<clave>_resultado.json` para las selecciones de cuota única. L/V = veces que se dio en los últimos 10 del local/visitante; D = directos; ✓ = ≥ 7 de 10 en ambos.

### Remates

#### Remates · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24,5 | Más | 1,22 | 29,1 | 4,6 | 8 de 10 | 7 de 10 | 3 de 6 | ✓ | 78 % | 80 % | -4 % |  |
| 24,5 | Menos | 4,00 | 29,1 | -4,6 | 2 de 10 | 3 de 10 | 3 de 6 | no | 22 % | 20 % | -14 % |  |
| 25,5 | Más | 1,31 | 29,1 | 3,6 | 7 de 10 | 6 de 10 | 3 de 6 | no | 73 % | 74 % | -5 % |  |
| 25,5 | Menos | 3,25 | 29,1 | -3,6 | 3 de 10 | 4 de 10 | 3 de 6 | no | 27 % | 26 % | -11 % |  |
| 26,5 | Más | 1,44 | 29,1 | 2,6 | 6 de 10 | 6 de 10 | 2 de 6 | no | 66 % | 67 % | -5 % |  |
| 26,5 | Menos | 2,67 | 29,1 | -2,6 | 4 de 10 | 4 de 10 | 4 de 6 | no | 34 % | 33 % | -9 % |  |
| 27,5 | Más | 1,60 | 29,1 | 1,6 | 6 de 10 | 6 de 10 | 0 de 6 | no | 59 % | 60 % | -5 % |  |
| 27,5 | Menos | 2,27 | 29,1 | -1,6 | 4 de 10 | 4 de 10 | 6 de 6 | no | 41 % | 40 % | -7 % |  |
| 28,5 | Más | 1,78 | 29,1 | 0,6 | 6 de 10 | 5 de 10 | 0 de 6 | no | 52 % | 53 % | -7 % |  |
| 28,5 | Menos | 1,95 | 29,1 | -0,6 | 4 de 10 | 5 de 10 | 6 de 6 | no | 48 % | 47 % | -7 % |  |
| 29,5 | Más | 2,05 | 29,1 | -0,4 | 6 de 10 | 5 de 10 | 0 de 6 | no | 46 % | 45 % | -7 % |  |
| 29,5 | Menos | 1,72 | 29,1 | 0,4 | 4 de 10 | 5 de 10 | 6 de 6 | no | 54 % | 55 % | -6 % |  |
| 30,5 | Más | 2,40 | 29,1 | -1,4 | 5 de 10 | 4 de 10 | 0 de 6 | no | 39 % | 38 % | -7 % |  |
| 30,5 | Menos | 1,53 | 29,1 | 1,4 | 5 de 10 | 6 de 10 | 6 de 6 | no | 61 % | 62 % | -6 % |  |
| 31,5 | Más | 2,82 | 29,1 | -2,4 | 3 de 10 | 4 de 10 | 0 de 6 | no | 32 % | 31 % | -9 % |  |
| 31,5 | Menos | 1,40 | 29,1 | 2,4 | 7 de 10 | 6 de 10 | 6 de 6 | no | 68 % | 69 % | -5 % |  |
| 32,5 | Más | 3,40 | 29,1 | -3,4 | 3 de 10 | 4 de 10 | 0 de 6 | no | 26 % | 25 % | -11 % |  |
| 32,5 | Menos | 1,29 | 29,1 | 3,4 | 7 de 10 | 6 de 10 | 6 de 6 | no | 74 % | 75 % | -5 % |  |

#### Remates · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13,5 | Más | 1,22 | 15,5 | 2,0 | 6 de 10 | 7 de 10 | 3 de 6 | no | 77 % | 80 % | -6 % |  |
| 13,5 | Menos | 4,05 | 15,5 | -2,0 | 4 de 10 | 3 de 10 | 3 de 6 | no | 23 % | 20 % | -6 % |  |
| 14,5 | Más | 1,34 | 15,5 | 1,0 | 6 de 10 | 7 de 10 | 3 de 6 | no | 69 % | 72 % | -7 % |  |
| 14,5 | Menos | 3,10 | 15,5 | -1,0 | 4 de 10 | 3 de 10 | 3 de 6 | no | 31 % | 28 % | -5 % |  |
| 15,5 | Más | 1,52 | 15,5 | 0,0 | 5 de 10 | 6 de 10 | 3 de 6 | no | 61 % | 63 % | -8 % |  |
| 15,5 | Menos | 2,42 | 15,5 | 0,0 | 5 de 10 | 4 de 10 | 3 de 6 | no | 39 % | 37 % | -5 % |  |
| 16,5 | Más | 1,78 | 15,5 | -1,0 | 4 de 10 | 6 de 10 | 2 de 6 | no | 52 % | 53 % | -8 % |  |
| 16,5 | Menos | 1,98 | 15,5 | 1,0 | 6 de 10 | 4 de 10 | 4 de 6 | no | 48 % | 47 % | -5 % |  |
| 17,5 | Más | 2,12 | 15,5 | -2,0 | 3 de 10 | 5 de 10 | 1 de 6 | no | 43 % | 43 % | -8 % |  |
| 17,5 | Menos | 1,67 | 15,5 | 2,0 | 7 de 10 | 5 de 10 | 5 de 6 | no | 57 % | 57 % | -5 % |  |
| 18,5 | Más | 2,57 | 15,5 | -3,0 | 3 de 10 | 4 de 10 | 0 de 6 | no | 36 % | 35 % | -8 % |  |
| 18,5 | Menos | 1,47 | 15,5 | 3,0 | 7 de 10 | 6 de 10 | 6 de 6 | no | 64 % | 65 % | -5 % |  |
| 19,5 | Más | 3,25 | 15,5 | -4,0 | 2 de 10 | 4 de 10 | 0 de 6 | no | 28 % | 26 % | -9 % |  |
| 19,5 | Menos | 1,31 | 15,5 | 4,0 | 8 de 10 | 6 de 10 | 6 de 6 | no | 72 % | 74 % | -6 % |  |

#### Remates · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9,5 | Más | 1,28 | 13,6 | 4,1 | 8 de 10 | 7 de 10 | 4 de 6 | ✓ | 74 % | 76 % | -6 % |  |
| 9,5 | Menos | 3,50 | 13,6 | -4,1 | 2 de 10 | 3 de 10 | 2 de 6 | no | 26 % | 24 % | -7 % |  |
| 10,5 | Más | 1,47 | 13,6 | 3,1 | 7 de 10 | 7 de 10 | 2 de 6 | ✓ | 63 % | 65 % | -7 % |  |
| 10,5 | Menos | 2,57 | 13,6 | -3,1 | 3 de 10 | 3 de 10 | 4 de 6 | no | 37 % | 35 % | -6 % |  |
| 11,5 | Más | 1,75 | 13,6 | 2,1 | 7 de 10 | 6 de 10 | 2 de 6 | no | 53 % | 54 % | -7 % |  |
| 11,5 | Menos | 2,00 | 13,6 | -2,1 | 3 de 10 | 4 de 10 | 4 de 6 | no | 47 % | 46 % | -6 % |  |
| 12,5 | Más | 2,15 | 13,6 | 1,1 | 7 de 10 | 6 de 10 | 2 de 6 | no | 43 % | 43 % | -8 % |  |
| 12,5 | Menos | 1,65 | 13,6 | -1,1 | 3 de 10 | 4 de 10 | 4 de 6 | no | 57 % | 57 % | -6 % |  |
| 13,5 | Más | 2,80 | 13,6 | 0,1 | 7 de 10 | 6 de 10 | 1 de 6 | no | 33 % | 31 % | -8 % |  |
| 13,5 | Menos | 1,40 | 13,6 | -0,1 | 3 de 10 | 4 de 10 | 5 de 6 | no | 67 % | 69 % | -6 % |  |
| 14,5 | Más | 3,65 | 13,6 | -0,9 | 5 de 10 | 5 de 10 | 1 de 6 | no | 25 % | 23 % | -9 % |  |
| 14,5 | Menos | 1,25 | 13,6 | 0,9 | 5 de 10 | 5 de 10 | 5 de 6 | no | 75 % | 77 % | -6 % |  |
| 15,5 | Más | 4,90 | 13,6 | -1,9 | 4 de 10 | 3 de 10 | 1 de 6 | no | 18 % | 16 % | -11 % |  |
| 15,5 | Menos | 1,16 | 13,6 | 1,9 | 6 de 10 | 7 de 10 | 5 de 6 | no | 82 % | 84 % | -5 % |  |

### Tiros al arco

#### Tiros al arco · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5,5 | Más | 1,11 | 9,3 | 3,8 | 8 de 10 | 10 de 10 | 5 de 6 | ✓ | 88 % | 88 % | -2 % |  |
| 5,5 | Menos | 6,00 | 9,3 | -3,8 | 2 de 10 | 0 de 10 | 1 de 6 | no | 12 % | 12 % | -28 % |  |
| 6,5 | Más | 1,22 | 9,3 | 2,8 | 8 de 10 | 9 de 10 | 4 de 6 | ✓ | 79 % | 80 % | -3 % |  |
| 6,5 | Menos | 3,95 | 9,3 | -2,8 | 2 de 10 | 1 de 10 | 2 de 6 | no | 21 % | 20 % | -18 % |  |
| 7,5 | Más | 1,42 | 9,3 | 1,8 | 8 de 10 | 6 de 10 | 2 de 6 | no | 68 % | 68 % | -4 % |  |
| 7,5 | Menos | 2,75 | 9,3 | -1,8 | 2 de 10 | 4 de 10 | 4 de 6 | no | 32 % | 32 % | -11 % |  |
| 8,5 | Más | 1,72 | 9,3 | 0,8 | 6 de 10 | 5 de 10 | 1 de 6 | no | 55 % | 55 % | -5 % |  |
| 8,5 | Menos | 2,05 | 9,3 | -0,8 | 4 de 10 | 5 de 10 | 5 de 6 | no | 45 % | 45 % | -9 % |  |
| 9,5 | Más | 2,22 | 9,3 | -0,2 | 4 de 10 | 4 de 10 | 1 de 6 | no | 42 % | 41 % | -7 % |  |
| 9,5 | Menos | 1,62 | 9,3 | 0,2 | 6 de 10 | 6 de 10 | 5 de 6 | no | 58 % | 59 % | -6 % |  |
| 10,5 | Más | 2,95 | 9,3 | -1,2 | 4 de 10 | 4 de 10 | 0 de 6 | no | 30 % | 29 % | -10 % |  |
| 10,5 | Menos | 1,36 | 9,3 | 1,2 | 6 de 10 | 6 de 10 | 6 de 6 | no | 70 % | 71 % | -5 % |  |
| 11,5 | Más | 4,10 | 9,3 | -2,2 | 4 de 10 | 3 de 10 | 0 de 6 | no | 21 % | 20 % | -15 % |  |
| 11,5 | Menos | 1,21 | 9,3 | 2,2 | 6 de 10 | 7 de 10 | 6 de 6 | no | 79 % | 80 % | -4 % |  |
| 12,5 | Más | 5,70 | 9,3 | -3,2 | 3 de 10 | 1 de 10 | 0 de 6 | no | 13 % | 13 % | -24 % |  |
| 12,5 | Menos | 1,12 | 9,3 | 3,2 | 7 de 10 | 9 de 10 | 6 de 6 | ✓ | 87 % | 87 % | -3 % |  |
| 13,5 | Más | 7,80 | 9,3 | -4,2 | 1 de 10 | 1 de 10 | 0 de 6 | no | 8 % | 7 % | -39 % |  |
| 13,5 | Menos | 1,06 | 9,3 | 4,2 | 9 de 10 | 9 de 10 | 6 de 6 | ✓ | 92 % | 93 % | -2 % |  |

#### Tiros al arco · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2,5 | Más | 1,10 | 4,6 | 2,1 | 7 de 10 | 8 de 10 | 5 de 6 | ✓ | 88 % | 89 % | -3 % |  |
| 2,5 | Menos | 6,20 | 4,6 | -2,1 | 3 de 10 | 2 de 10 | 1 de 6 | no | 12 % | 11 % | -27 % |  |
| 3,5 | Más | 1,27 | 4,6 | 1,1 | 5 de 10 | 7 de 10 | 3 de 6 | no | 75 % | 76 % | -5 % |  |
| 3,5 | Menos | 3,55 | 4,6 | -1,1 | 5 de 10 | 3 de 10 | 3 de 6 | no | 25 % | 24 % | -10 % |  |
| 4,5 | Más | 1,60 | 4,6 | 0,1 | 5 de 10 | 4 de 10 | 3 de 6 | no | 59 % | 59 % | -6 % |  |
| 4,5 | Menos | 2,25 | 4,6 | -0,1 | 5 de 10 | 6 de 10 | 3 de 6 | no | 41 % | 41 % | -7 % |  |
| 5,5 | Más | 2,20 | 4,6 | -0,9 | 4 de 10 | 3 de 10 | 1 de 6 | no | 42 % | 42 % | -8 % |  |
| 5,5 | Menos | 1,62 | 4,6 | 0,9 | 6 de 10 | 7 de 10 | 5 de 6 | no | 58 % | 58 % | -6 % |  |
| 6,5 | Más | 3,20 | 4,6 | -1,9 | 3 de 10 | 3 de 10 | 1 de 6 | no | 28 % | 27 % | -11 % |  |
| 6,5 | Menos | 1,32 | 4,6 | 1,9 | 7 de 10 | 7 de 10 | 5 de 6 | ✓ | 72 % | 73 % | -5 % |  |
| 7,5 | Más | 4,90 | 4,6 | -2,9 | 2 de 10 | 1 de 10 | 1 de 6 | no | 17 % | 15 % | -19 % |  |
| 7,5 | Menos | 1,15 | 4,6 | 2,9 | 8 de 10 | 9 de 10 | 5 de 6 | ✓ | 83 % | 85 % | -4 % |  |
| 8,5 | Más | 7,40 | 4,6 | -3,9 | 1 de 10 | 1 de 10 | 0 de 6 | no | 9 % | 8 % | -32 % |  |
| 8,5 | Menos | 1,07 | 4,6 | 3,9 | 9 de 10 | 9 de 10 | 6 de 6 | ✓ | 91 % | 92 % | -3 % |  |

#### Tiros al arco · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,10 | 4,7 | 3,2 | 8 de 10 | 10 de 10 | 6 de 6 | ✓ | 89 % | 89 % | -2 % |  |
| 1,5 | Menos | 6,30 | 4,7 | -3,2 | 2 de 10 | 0 de 10 | 0 de 6 | no | 11 % | 11 % | -29 % |  |
| 2,5 | Más | 1,32 | 4,7 | 2,2 | 7 de 10 | 8 de 10 | 3 de 6 | ✓ | 72 % | 73 % | -4 % |  |
| 2,5 | Menos | 3,20 | 4,7 | -2,2 | 3 de 10 | 2 de 10 | 3 de 6 | no | 28 % | 27 % | -12 % |  |
| 3,5 | Más | 1,78 | 4,7 | 1,2 | 6 de 10 | 7 de 10 | 1 de 6 | no | 53 % | 53 % | -6 % |  |
| 3,5 | Menos | 1,95 | 4,7 | -1,2 | 4 de 10 | 3 de 10 | 5 de 6 | no | 47 % | 47 % | -7 % |  |
| 4,5 | Más | 2,67 | 4,7 | 0,2 | 6 de 10 | 6 de 10 | 0 de 6 | no | 34 % | 33 % | -10 % |  |
| 4,5 | Menos | 1,44 | 4,7 | -0,2 | 4 de 10 | 4 de 10 | 6 de 6 | no | 66 % | 67 % | -5 % |  |
| 5,5 | Más | 4,30 | 4,7 | -0,8 | 4 de 10 | 3 de 10 | 0 de 6 | no | 20 % | 18 % | -16 % |  |
| 5,5 | Menos | 1,19 | 4,7 | 0,8 | 6 de 10 | 7 de 10 | 6 de 6 | no | 80 % | 82 % | -4 % |  |
| 6,5 | Más | 6,90 | 4,7 | -1,8 | 4 de 10 | 2 de 10 | 0 de 6 | no | 10 % | 9 % | -31 % |  |
| 6,5 | Menos | 1,08 | 4,7 | 1,8 | 6 de 10 | 8 de 10 | 6 de 6 | no | 90 % | 91 % | -3 % |  |
| 7,5 | Más | 10,00 | 4,7 | -2,8 | 2 de 10 | 0 de 10 | 0 de 6 | no | 5 % | 4 % | -52 % |  |
| 7,5 | Menos | 1,03 | 4,7 | 2,8 | 8 de 10 | 10 de 10 | 6 de 6 | ✓ | 95 % | 96 % | -2 % |  |

#### Tiros al arco · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4,5 | Más | 2,15 | — | — | — | — | — | — | 40 % | 43 % | -13 % |  |
| 4,5 | Menos | 1,65 | — | — | — | — | — | — | 60 % | 57 % | -2 % |  |

### Faltas

#### Faltas · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 23,5 | Más | 2,00 | 24,3 | 0,8 | 7 de 10 | 3 de 10 | 5 de 6 | no | 47 % | 46 % | -6 % |  |
| 23,5 | Menos | 1,75 | 24,3 | -0,8 | 3 de 10 | 7 de 10 | 1 de 6 | no | 53 % | 54 % | -7 % |  |

#### Faltas · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11,5 | Más | 1,93 | 11,7 | 0,1 | 4 de 10 | 6 de 10 | 3 de 6 | no | 48 % | 48 % | -8 % |  |
| 11,5 | Menos | 1,80 | 11,7 | -0,1 | 6 de 10 | 4 de 10 | 3 de 6 | no | 52 % | 52 % | -6 % |  |

#### Faltas · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11,5 | Más | 1,83 | 12,7 | 1,1 | 10 de 10 | 4 de 10 | 6 de 6 | no | 52 % | 51 % | -5 % |  |
| 11,5 | Menos | 1,90 | 12,7 | -1,1 | 0 de 10 | 6 de 10 | 0 de 6 | no | 48 % | 49 % | -8 % |  |

### Fueras de juego

#### Fueras de juego · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2,5 | Más | 1,24 | 3,3 | 0,8 | 8 de 10 | 4 de 10 | 6 de 6 | no | 77 % | 78 % | -4 % |  |
| 2,5 | Menos | 3,80 | 3,3 | -0,8 | 2 de 10 | 6 de 10 | 0 de 6 | no | 23 % | 22 % | -13 % |  |
| 3,5 | Más | 1,60 | 3,3 | -0,2 | 6 de 10 | 3 de 10 | 6 de 6 | no | 59 % | 59 % | -6 % |  |
| 3,5 | Menos | 2,25 | 3,3 | 0,2 | 4 de 10 | 7 de 10 | 0 de 6 | no | 41 % | 41 % | -7 % |  |
| 4,5 | Más | 2,30 | 3,3 | -1,2 | 5 de 10 | 2 de 10 | 3 de 6 | no | 40 % | 40 % | -7 % |  |
| 4,5 | Menos | 1,57 | 3,3 | 1,2 | 5 de 10 | 8 de 10 | 3 de 6 | no | 60 % | 60 % | -6 % |  |
| 5,5 | Más | 3,55 | 3,3 | -2,2 | 1 de 10 | 0 de 10 | 2 de 6 | no | 25 % | 24 % | -12 % |  |
| 5,5 | Menos | 1,27 | 3,3 | 2,2 | 9 de 10 | 10 de 10 | 4 de 6 | ✓ | 75 % | 76 % | -5 % |  |
| 6,5 | Más | 5,60 | 3,3 | -3,2 | 0 de 10 | 0 de 10 | 0 de 6 | no | 14 % | 13 % | -21 % |  |
| 6,5 | Menos | 1,12 | 3,3 | 3,2 | 10 de 10 | 10 de 10 | 6 de 6 | ✓ | 86 % | 87 % | -4 % |  |

#### Fueras de juego · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,5 | Más | 1,45 | 1,0 | 0,5 | 7 de 10 | 6 de 10 | 6 de 6 | no | 65 % | 66 % | -6 % |  |
| 0,5 | Menos | 2,62 | 1,0 | -0,5 | 3 de 10 | 4 de 10 | 0 de 6 | no | 35 % | 34 % | -9 % |  |
| 1,5 | Más | 3,00 | 1,0 | -0,5 | 4 de 10 | 2 de 10 | 2 de 6 | no | 30 % | 29 % | -11 % |  |
| 1,5 | Menos | 1,36 | 1,0 | 0,5 | 6 de 10 | 8 de 10 | 4 de 6 | no | 70 % | 71 % | -4 % |  |
| 2,5 | Más | 6,80 | 1,0 | -1,5 | 1 de 10 | 0 de 10 | 0 de 6 | no | 10 % | 9 % | -34 % |  |
| 2,5 | Menos | 1,08 | 1,0 | 1,5 | 9 de 10 | 10 de 10 | 6 de 6 | ✓ | 90 % | 91 % | -2 % |  |

#### Fueras de juego · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2,5 | Más | 1,60 | 2,3 | -0,2 | 5 de 10 | 2 de 10 | 4 de 6 | no | 59 % | 59 % | -6 % |  |
| 2,5 | Menos | 2,25 | 2,3 | 0,2 | 5 de 10 | 8 de 10 | 2 de 6 | no | 41 % | 41 % | -7 % |  |
| 3,5 | Más | 2,45 | 2,3 | -1,2 | 4 de 10 | 2 de 10 | 3 de 6 | no | 37 % | 37 % | -9 % |  |
| 3,5 | Menos | 1,52 | 2,3 | 1,2 | 6 de 10 | 8 de 10 | 3 de 6 | no | 63 % | 63 % | -5 % |  |
| 4,5 | Más | 4,10 | 2,3 | -2,2 | 2 de 10 | 0 de 10 | 2 de 6 | no | 21 % | 20 % | -13 % |  |
| 4,5 | Menos | 1,21 | 2,3 | 2,2 | 8 de 10 | 10 de 10 | 4 de 6 | ✓ | 79 % | 80 % | -5 % |  |

#### Fueras de juego · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,5 | Más | 1,52 | — | — | — | — | — | — | 59 % | 63 % | -11 % |  |
| 1,5 | Menos | 2,45 | — | — | — | — | — | — | 41 % | 37 % | +1 % |  |

### Saques de meta

#### Saques de meta · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11,5 | Más | 1,15 | 14,9 | 3,4 | 9 de 10 | 6 de 10 | 3 de 6 | no | 82 % | 85 % | -6 % |  |
| 11,5 | Menos | 4,90 | 14,9 | -3,4 | 1 de 10 | 4 de 10 | 3 de 6 | no | 18 % | 15 % | -11 % |  |
| 12,5 | Más | 1,26 | 14,9 | 2,4 | 8 de 10 | 6 de 10 | 3 de 6 | no | 75 % | 77 % | -6 % |  |
| 12,5 | Menos | 3,65 | 14,9 | -2,4 | 2 de 10 | 4 de 10 | 3 de 6 | no | 25 % | 23 % | -8 % |  |
| 13,5 | Más | 1,40 | 14,9 | 1,4 | 7 de 10 | 6 de 10 | 3 de 6 | no | 67 % | 69 % | -7 % |  |
| 13,5 | Menos | 2,80 | 14,9 | -1,4 | 3 de 10 | 4 de 10 | 3 de 6 | no | 33 % | 31 % | -6 % |  |
| 14,5 | Más | 1,62 | 14,9 | 0,4 | 5 de 10 | 3 de 10 | 3 de 6 | no | 58 % | 58 % | -7 % |  |
| 14,5 | Menos | 2,20 | 14,9 | -0,4 | 5 de 10 | 7 de 10 | 3 de 6 | no | 42 % | 42 % | -7 % |  |
| 15,5 | Más | 1,93 | 14,9 | -0,6 | 5 de 10 | 3 de 10 | 2 de 6 | no | 48 % | 48 % | -7 % |  |
| 15,5 | Menos | 1,82 | 14,9 | 0,6 | 5 de 10 | 7 de 10 | 4 de 6 | no | 52 % | 52 % | -6 % |  |
| 16,5 | Más | 2,37 | 14,9 | -1,6 | 5 de 10 | 3 de 10 | 2 de 6 | no | 40 % | 38 % | -5 % |  |
| 16,5 | Menos | 1,55 | 14,9 | 1,6 | 5 de 10 | 7 de 10 | 4 de 6 | no | 60 % | 62 % | -7 % |  |
| 17,5 | Más | 2,95 | 14,9 | -2,6 | 4 de 10 | 2 de 10 | 1 de 6 | no | 32 % | 29 % | -6 % |  |
| 17,5 | Menos | 1,36 | 14,9 | 2,6 | 6 de 10 | 8 de 10 | 5 de 6 | no | 68 % | 71 % | -7 % |  |
| 18,5 | Más | 3,80 | 14,9 | -3,6 | 3 de 10 | 2 de 10 | 1 de 6 | no | 25 % | 22 % | -6 % |  |
| 18,5 | Menos | 1,24 | 14,9 | 3,6 | 7 de 10 | 8 de 10 | 5 de 6 | ✓ | 75 % | 78 % | -7 % |  |
| 19,5 | Más | 4,90 | 14,9 | -4,6 | 3 de 10 | 2 de 10 | 1 de 6 | no | 19 % | 15 % | -9 % |  |
| 19,5 | Menos | 1,15 | 14,9 | 4,6 | 7 de 10 | 8 de 10 | 5 de 6 | ✓ | 81 % | 85 % | -6 % |  |

#### Saques de meta · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4,5 | Más | 1,18 | 7,7 | 3,1 | 8 de 10 | 6 de 10 | 4 de 6 | no | 79 % | 83 % | -6 % |  |
| 4,5 | Menos | 4,55 | 7,7 | -3,1 | 2 de 10 | 4 de 10 | 2 de 6 | no | 21 % | 17 % | -6 % |  |
| 5,5 | Más | 1,38 | 7,7 | 2,1 | 7 de 10 | 6 de 10 | 3 de 6 | no | 68 % | 70 % | -7 % |  |
| 5,5 | Menos | 2,92 | 7,7 | -2,1 | 3 de 10 | 4 de 10 | 3 de 6 | no | 32 % | 30 % | -5 % |  |
| 6,5 | Más | 1,72 | 7,7 | 1,1 | 6 de 10 | 6 de 10 | 2 de 6 | no | 54 % | 55 % | -8 % |  |
| 6,5 | Menos | 2,05 | 7,7 | -1,1 | 4 de 10 | 4 de 10 | 4 de 6 | no | 46 % | 45 % | -5 % |  |
| 7,5 | Más | 2,27 | 7,7 | 0,1 | 5 de 10 | 5 de 10 | 2 de 6 | no | 40 % | 40 % | -8 % |  |
| 7,5 | Menos | 1,60 | 7,7 | -0,1 | 5 de 10 | 5 de 10 | 4 de 6 | no | 60 % | 60 % | -5 % |  |
| 8,5 | Más | 3,20 | 7,7 | -0,8 | 5 de 10 | 4 de 10 | 1 de 6 | no | 29 % | 27 % | -8 % |  |
| 8,5 | Menos | 1,32 | 7,7 | 0,8 | 5 de 10 | 6 de 10 | 5 de 6 | no | 71 % | 73 % | -6 % |  |
| 9,5 | Más | 4,60 | 7,7 | -1,9 | 5 de 10 | 3 de 10 | 1 de 6 | no | 19 % | 17 % | -11 % |  |
| 9,5 | Menos | 1,17 | 7,7 | 1,9 | 5 de 10 | 7 de 10 | 5 de 6 | no | 81 % | 83 % | -6 % |  |
| 10,5 | Más | 6,60 | 7,7 | -2,9 | 5 de 10 | 1 de 10 | 1 de 6 | no | 13 % | 10 % | -17 % |  |
| 10,5 | Menos | 1,09 | 7,7 | 2,9 | 5 de 10 | 9 de 10 | 5 de 6 | no | 87 % | 90 % | -5 % |  |

#### Saques de meta · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5,5 | Más | 1,15 | 7,2 | 1,8 | 9 de 10 | 7 de 10 | 5 de 6 | ✓ | 82 % | 85 % | -6 % |  |
| 5,5 | Menos | 5,00 | 7,2 | -1,8 | 1 de 10 | 3 de 10 | 1 de 6 | no | 18 % | 15 % | -9 % |  |
| 6,5 | Más | 1,30 | 7,2 | 0,8 | 7 de 10 | 6 de 10 | 3 de 6 | no | 72 % | 74 % | -7 % |  |
| 6,5 | Menos | 3,35 | 7,2 | -0,8 | 3 de 10 | 4 de 10 | 3 de 6 | no | 28 % | 26 % | -5 % |  |
| 7,5 | Más | 1,55 | 7,2 | -0,2 | 4 de 10 | 4 de 10 | 3 de 6 | no | 59 % | 61 % | -8 % |  |
| 7,5 | Menos | 2,35 | 7,2 | 0,2 | 6 de 10 | 6 de 10 | 3 de 6 | no | 41 % | 39 % | -5 % |  |
| 8,5 | Más | 1,95 | 7,2 | -1,2 | 2 de 10 | 2 de 10 | 3 de 6 | no | 47 % | 48 % | -8 % |  |
| 8,5 | Menos | 1,80 | 7,2 | 1,2 | 8 de 10 | 8 de 10 | 3 de 6 | ✓ | 53 % | 52 % | -5 % |  |
| 9,5 | Más | 2,57 | 7,2 | -2,2 | 1 de 10 | 2 de 10 | 1 de 6 | no | 36 % | 35 % | -7 % |  |
| 9,5 | Menos | 1,47 | 7,2 | 2,2 | 9 de 10 | 8 de 10 | 5 de 6 | ✓ | 64 % | 65 % | -6 % |  |
| 10,5 | Más | 3,55 | 7,2 | -3,2 | 1 de 10 | 2 de 10 | 0 de 6 | no | 26 % | 24 % | -7 % |  |
| 10,5 | Menos | 1,27 | 7,2 | 3,2 | 9 de 10 | 8 de 10 | 6 de 6 | ✓ | 74 % | 76 % | -6 % |  |
| 11,5 | Más | 5,00 | 7,2 | -4,2 | 1 de 10 | 2 de 10 | 0 de 6 | no | 18 % | 15 % | -9 % |  |
| 11,5 | Menos | 1,15 | 7,2 | 4,2 | 9 de 10 | 8 de 10 | 6 de 6 | ✓ | 82 % | 85 % | -6 % |  |

#### Saques de meta · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6,5 | Más | 1,65 | — | — | — | — | — | — | 55 % | 57 % | -9 % |  |
| 6,5 | Menos | 2,15 | — | — | — | — | — | — | 45 % | 43 % | -4 % |  |

### Saques de banda

#### Saques de banda · total

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30,5 | Más | 1,91 | 29,1 | -1,4 | 2 de 10 | 6 de 10 | 6 de 6 | no | 48 % | 49 % | -8 % |  |
| 30,5 | Menos | 1,83 | 29,1 | 1,4 | 8 de 10 | 4 de 10 | 0 de 6 | no | 52 % | 51 % | -5 % |  |

#### Saques de banda · local

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15,5 | Más | 1,75 | 15,3 | -0,1 | 3 de 10 | 8 de 10 | 5 de 6 | no | 52 % | 54 % | -8 % |  |
| 15,5 | Menos | 2,02 | 15,3 | 0,1 | 7 de 10 | 2 de 10 | 1 de 6 | no | 48 % | 46 % | -4 % |  |

#### Saques de banda · visitante

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14,5 | Más | 1,95 | 13,8 | -0,8 | 4 de 10 | 5 de 10 | 3 de 6 | no | 47 % | 47 % | -8 % |  |
| 14,5 | Menos | 1,78 | 13,8 | 0,8 | 6 de 10 | 5 de 10 | 3 de 6 | no | 53 % | 53 % | -6 % |  |

#### Saques de banda · 1.er tiempo

| Línea | Lado | Cuota | Esperado | Colchón | L | V | D | Cumple | p modelo | p mercado | EV | Alerta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15,5 | Más | 1,75 | — | — | — | — | — | — | 43 % | 54 % | -26 % | sí |
| 15,5 | Menos | 2,00 | — | — | — | — | — | — | 57 % | 46 % | +15 % | sí |

## Límites
Una sola lectura de cuotas de Betano (1-dic ~21:55 Bogotá; archivo leído 2-dic 02:53 UTC); onces probables (Sofascore + Flashscore), no oficiales: releer ~1 h antes; tarjetas: Betano cuenta puntos (roja = 2) y la serie de la ficha solo trae amarillas (queda por debajo si hubo rojas); «entradas» de Sofascore no son idénticas a las de Betano; 1T/2T sin estadística por tiempo (solo modelo y mercado, sin «X de 10»); modelo de jugador inflado 7–26 pts (su p no se usa como argumento); los criterios de las fichas de estrategia son de tipsters sin resultados verificados; EV = p·cuota − 1 se informa, no manda; el colchón es informativo y no excluye ninguna línea.
