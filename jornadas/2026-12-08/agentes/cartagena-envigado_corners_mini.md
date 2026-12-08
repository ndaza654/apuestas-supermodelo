# Lectura de corners · Real Cartagena (L) – Envigado · final Primera B, vuelta · 8-dic-2026 17:45 Bogota
Fuente unica: `jornadas/2026-12-08/playoffs/DATOS.md` (Sofascore + Betano, una sola lectura 17:10-17:20). Sin ficha del pipeline, sin once, sin arbitro, sin directos (solo la ida, que ya esta en los dos «ultimos 10»), sin posesion ni centros, sin corners por tiempo. Calculo hecho a mano desde las filas (co = corners equipo-rival).

## Corners totales del partido (suma de las dos cifras de co)
- Cartagena (10): 13,12,6,9,15,9,10,13,11,5 -> media 10,3. Propios 5,6 / concedidos 4,7.
- Envigado (10): 13,7,11,7,15,13,12,9,11,11 -> media 10,9. Propios 4,4 / concedidos 6,5.
- Aviso de muestra: el partido del 4-dic (ida, 13 corners) esta en las dos listas; no son 20 partidos independientes.

| Linea (Betano) | Cuota | Cartagena | Envigado | Cumple (>=7 y >=7) | Esperado | Colchon | p cruda (X de 20) | p*cuota-1 |
|---|---|---|---|---|---|---|---|---|
| Mas 8,5 | 1,47 | 8 de 10 | 8 de 10 | SI | 10,6 | +2,1 | 80 % | +17,6 % |
| Mas 9,5 | 1,78 | 6 de 10 | 7 de 10 | NO (Cartagena 6) | 10,6 | +1,1 | 65 % | +15,7 % |
| Mas 10,5 | 2,30 | 5 de 10 | 8 de 10 | NO | 10,6 | +0,1 | 65 % | +49,5 % (p cruda, sin respaldo) |
| Menos 10,5 | 1,55 | 5 de 10 | 3 de 10 | NO | 10,6 | -0,1 | 40 % | -38,0 % |
| 1T Mas 4,5 | 1,82 | sin estadistica por tiempo | | n/a | n/a | n/a | n/a | n/a |
Esperado: Cartagena (5,6+6,5)/2 = 6,05; Envigado (4,4+4,7)/2 = 4,55; total 10,6. Betano no ofrece corners por equipo en este partido. Las p son frecuencias crudas de muestra pequena (no modelo, no recortadas); el EV es solo informativo.

Desglose sede (n 4-6, solo orientativo): Cartagena de local 12,25 de media (11,15,11,12; todos >= 11); de visitante 9,3. Envigado de visitante 11,0, de local 10,8.

## Lectura de corners (ficha estrategias/corners.md)
1. Posesion/dominio: Betano 1X2 1,57/3,55/6,10 y «Cartagena o empate» 1,13 -> Cartagena domina; posesion sin dato. A favor (corners de Cartagena).
2. Estilo/centros: sin dato (centros no recolectados). Sin dato.
3. Rival concede: Envigado concede 6,5 (alto; 7+ en 7 de 10 partidos); Cartagena concede 4,7. A favor del Mas.
4. Marcador: Cartagena pierde 0-1 el global y necesita ganar; empuja, Envigado se encierra. A favor de corners de Cartagena y del Mas total. Riesgo: gol temprano de Cartagena (Envigado sigue encerrado, ritmo no baja mucho) o dos goles que cierren la serie.
5. Desigualdad: moderada (favorito 1,57), no extrema; sumar esperados (10,6). Neutro/leve a favor.
6. Alineacion: no publicada. Sin dato.
7. Que se juegan: final, Cartagena necesita ganar; Envigado le sirve el 0-0. A favor del Mas.
8. Clima/cancha: sin dato.
9. Liga/nivel: Primera B, ambos equipos de la misma liga (la ida tuvo 13). Neutro.
10. Regularidad/directos: Mas 8,5 cumple 8/10 y 8/10; ida 13 corners (7-6). Directos: solo la ida (n 1).
11. Linea y cuota: Mas 8,5 @1,47 entra en la banda de pata del mini BB (1,35-1,50).

## Contexto
Cartagena local y obligado: mas ataque y balon parado; Envigado, con ventaja, cierra y juega al contragolpe, pero concede muchos corners (6,5) y en la ida igual saco 6. Un bloque bajo contra un equipo que centra es el guion que mas corners da. Los dos equipos suman 10,3-10,9 de total medio, por encima de 8,5 con holgura.

## Que lo rompe
- Partido trabado/lento (Cartagena fue 0-0 al descanso en 7 de 10; final = cautela inicial) con pocos centros.
- Gol temprano de Cartagena y Envigado sin salir, o expulsion temprana que corte el ritmo.
- Lluvia/cancha pesada (sin dato).
- En Mas 8,5 el fallo seria <= 8 corners: en la muestra paso 4 de 20 equipo-partidos (Cartagena 6 y 5; Envigado 7 y 7).

## Recomendacion
- **Pata: Mas 8,5 @1,47** (cumple en ambos, colchon +2,1, contexto a favor). Es la unica linea de corners que cumple.
- Mas 9,5 @1,78: colchon +1,1 pero Cartagena 6/10 (no cumple); segunda opcion solo si se quiere cuota mas alta, asumiendo el menor respaldo.
- **Evitar: Menos 10,5 @1,55** (5/10 y 3/10, colchon -0,1, y va contra el contexto de Cartagena atacando) y Mas 10,5 @2,30 (Cartagena 5/10, colchon +0,1).
- Corners 1T Mas 4,5 @1,82: sin estadistica por tiempo; no se puede evaluar.
- Si el BB lleva dos patas de corners, Betano baja el precio; con una sola pata de corners, que no se junte con otra de la misma familia.

## Prediccion comprobable para el guion
- `{"tipo":"corners_mas","linea":8.5}` (esperado 10,6).
- `{"tipo":"mas_corners","equipo":"local"}` (Cartagena 6,05 contra Envigado 4,55).
Limite: tipsters sin verificar; n 10 por equipo, una lectura de cuotas, sin once.
