# Palmeiras SP - Deportivo Toluca FC · estadísticas del partido (agente `partido`)
Copa Intercontinental FIFA, ronda 2 (partido único, Doha, 12:00 Bogotá). Árbitro Maurizio Mariani. Escrito antes del partido con el once PROBABLE (Sofascore, 9-dic 02:19Z; no oficial; Palmeiras 3-4-2-1 con duda Piquerez; Toluca 5-3-2 sin Ivan López). Cuotas de Betano: `bb/catalogo_0955.json`, leídas 9-dic 09:55 Bogotá (la ficha trae cuotas de 21:18 del 8-dic; algunas se movieron: se usan las de 09:55). Muestra: últimos 10 de cada equipo (Sofascore), 0 directos. Esperado y colchón = ficha. «L» = Palmeiras (local), «V» = Toluca; en líneas de equipo cada lado cuenta la serie del equipo a favor y la del rival en contra.

## Enfoque de mercados
- Betano ofrece de este bloque solo remates y tiros al arco (total y por equipo, más 1+/2+... de jugador). NO ofrece faltas, fueras de juego, saques de banda ni saques de meta en este partido (se buscó por nombre en las 80+ familias del catálogo 09:55 y en `betano/<clave>.json`): esos cuatro quedan solo como lectura de datos, no se pueden usar como pata.
- Ninguna línea de remates/tiros al arco (total ni equipo) cumple 7 de 10 en AMBOS equipos. No se excluye ninguna; se ordena por lo que tiene a favor.
- Palmeiras es el equipo que baja el «cumple»: 4–6 de 10 en casi todo. Toluca sube remates y tiros al arco (7–9 de 10), pero todo su historial es Liga MX (rivales más débiles, 21,6 remates de local frente a 14,4 de visitante). Los números de Toluca no viajan limpios a un neutral contra un rival de Brasil.

## Líneas con cuota ≥ 1,50 (cuotas 09:55)
Remates (esperado total 30,5; Palmeiras 15,75; Toluca 14,75):

| Línea | Lado | Cuota | Esperado | Colchón | Palm | Tol | Cumple |
|---|---|---|---|---|---|---|---|
| Total 27,5 | Más | 1,60 | 30,5 | +3,0 | 5/10 | 8/10 | no |
| Total 28,5 | Más | 1,78 | 30,5 | +2,0 | 5/10 | 8/10 | no |
| Total 29,5 | Más | 2,05 | 30,5 | +1,0 | 5/10 | 7/10 | no |
| Total 28,5 | Menos | 1,95 | 30,5 | -2,0 | 5/10 | 2/10 | no |
| Total 29,5 | Menos | 1,72 | 30,5 | -1,0 | 5/10 | 3/10 | no |
| Palmeiras 14,5 | Más | 1,57 | 15,75 | +1,25 | 5/10 | 6/10 | no |
| Palmeiras 15,5 | Más | 1,85 | 15,75 | +0,25 | 4/10 | 4/10 | no |
| Palmeiras 15,5 | Menos | 1,90 | 15,75 | -0,25 | 6/10 | 6/10 | no |
| Palmeiras 16,5 | Menos | 1,60 | 15,75 | +0,75 | 6/10 | 7/10 | no (Palm 6) |
| Toluca 12,5 | Más | 1,67 | 14,75 | +2,25 | 4/10 | 7/10 | no |
| Toluca 13,5 | Más | 2,05 | 14,75 | +1,25 | 3/10 | 7/10 | no |
| Toluca 13,5 | Menos | 1,72 | 14,75 | -1,25 | 7/10 | 3/10 | no |

(Toluca 14,5 Menos @1,47 y Total/Palm/Toluca líneas de más de 2,0 de cuota con colchón negativo: fuera de la tabla o <1,50.)

Tiros al arco (esperado total 10,1; Palmeiras 5,1; Toluca 5,0):

| Línea | Lado | Cuota | Esperado | Colchón | Palm | Tol | Cumple |
|---|---|---|---|---|---|---|---|
| Total 8,5 | Más | 1,62 | 10,1 | +1,6 | 4/10 | 9/10 | no |
| Total 9,5 | Más | 2,05 | 10,1 | +0,6 | 4/10 | 8/10 | no |
| Total 9,5 | Menos | 1,72 | 10,1 | -0,6 | 6/10 | 2/10 | no |
| Total 8,5 | Menos | 2,20 | 10,1 | -1,6 | 6/10 | 1/10 | no |
| Palmeiras 4,5 | Más | 1,70 | 5,1 | +0,6 | 4/10 | 7/10 | no |
| Palmeiras 4,5 | Menos | 2,07 | 5,1 | -0,6 | 6/10 | 3/10 | no |
| Palmeiras 5,5 | Menos | 1,55 | 5,1 | +0,4 | 7/10 | 5/10 | no |
| Toluca 3,5 | Más | 1,53 | 5,0 | +1,5 | 5/10 | 9/10 | no (Palm 5) |
| Toluca 3,5 | Menos | 2,40 | 5,0 | -1,5 | 5/10 | 1/10 | no |
| Toluca 4,5 | Más | 2,15 | 5,0 | +0,5 | 5/10 | 9/10 | no |
| Toluca 4,5 | Menos | 1,65 | 5,0 | -0,5 | 5/10 | 1/10 | no |

Directos: 0 (sin historial entre los dos). Por debajo de 1,50 (no sirven de pata BB): Palm arco Más 3,5 @1,31 (6/8: casi cumple), Toluca arco Menos 5,5 @1,31, Palm arco Menos/Toluca remates Menos 14,5 @1,47, total arco Menos 10,5 @1,44.

## Lectura de partido (fichas remates_tiros_arco, saques_fueras, tarjetas_faltas)
### Remates y tiros al arco (ficha `remates_tiros_arco.md`)
1. Dominio esperado. Dato: modelo 47 % Palmeiras / 26 % X / 28 % Toluca; Betano 1,91 / 3,55 / 4,10; Clasifica 1,47 / 2,70. xG de la muestra: Palmeiras 1,8 a favor y 0,9 en contra (7 partidos); Toluca 1,7 y 1,6. Posesión media Toluca 58 % (Liga MX) y Palmeiras 51 %. Efecto: Palmeiras favorito moderado, Toluca llega más a menudo por lo que concede. A favor de Más en total, en contra de «Toluca domina la pelota». Mixto.
2. Necesidad de ganar. Dato: partido único de eliminación, nadie rota (notas: `necesita_ganar` ambos). A favor de Más (ambos empujan). El empate lleva a prórroga: no se sabe si Betano cuenta remates de la prórroga (sin dato; asumir 90 minutos).
3. Rival que se encierra. Dato: Toluca 5-3-2 probable; concede 14,9 remates y 5,6 al arco (inflado por Liga MX abierta: de visitante concede 16,8 remates y 7,6 al arco); Palmeiras concede 11,5 y 4,1 (en casa 10,6 y 3,6). Palmeiras 3-4-2-1 con extremos por dentro. Si Toluca se encierra, más remates lejanos de Palmeiras, pocos al arco: favorece remates Más y tiros al arco Menos de Palmeiras. A favor y en contra a la vez.
4. Marcador temprano. Dato: sin dato predictivo. Gol temprano de Palmeiras = Toluca remata más (favorece Toluca Más, total Más); gol temprano de Toluca = Palmeiras con más remates. Ambos favorecen total Más; castigan «Menos de un equipo» (lección: Menos de un equipo cae junto si el guion se invierte).
5. Portero rival y bajas ofensivas. Dato: once probable. Toluca sin Ivan López (baja); duda Piquerez en Palmeiras. Atajadas medias: Palmeiras 3,0 / Toluca 4,1 (ficha). Sin once oficial: sin efecto confirmado; se revisa ≈ 11:00.
6. Liga/nivel. Dato: Toluca 10 de 10 en Liga MX; Palmeiras 5 Brasileirão, 4 Copa do Brasil, 1 Libertadores. Contra: promedios de Liga MX no viajan (Toluca de local 21,6 remates y 6,2 al arco; de visitante 14,4 y 5,6). Aquí no hay localía. En contra de los «8–9 de 10» de Toluca.
7. Regularidad ≥ 7 de 10 en ambos. Dato: ninguna línea cumple (tablas). Toluca sostiene; Palmeiras no. Mejores sin llegar: Palm remates Menos 16,5 (6/7), Palm arco Menos 5,5 (7/5), total remates Más 27,5 (5/8).
Lección propia: máximo una pata «remates/tiros al arco Menos de un equipo» por combo; remates espejo de los dos equipos, no.

### Saques de meta, saques de banda y fueras de juego (ficha `saques_fueras.md`)
- Saques de meta: esperado 18,35 (Palmeiras 8,5; Toluca 9,85; series Palm 15–23, Toluca 10–27). Dominador claro: no lo hay. Sin línea en Betano. Sin dato de cuota, sin pata.
- Fueras: esperado 2,95 (Palmeiras 1,36; Toluca 1,59; Toluca hace 2,4 de visitante en Liga MX: 5, 4, 5, 9 en algunos partidos). Palmeiras con 3 centrales y línea media de campo; Toluca con dos delanteros ofrece fueras. Sin línea en Betano. «Fueras Menos» funcionó en tus boletos pero aquí no existe el mercado.
- Saques de banda: esperado 37,75 (Palmeiras 20,65; Toluca 17,1). Sin estrategia propia guardada y sin línea en Betano. Sin dato.

### Faltas (ficha `tarjetas_faltas.md`, solo faltas)
1. Árbitro. Dato: Mariani, 145 partidos (4,03 amarillas por partido), últimos 20 con 4,05 tarjetas (4,35 pts Betano), 2 penales. Faltas por partido: Champions 27,5 en 2026/27 (4 partidos) y 19,9 en 2025/26 (8); Serie A 23–25. Neutral a ligeramente permisivo. Sin dato propio de Copa Intercontinental.
2. Qué se juegan: decisivo, ambos necesitan ganar. Sube tensión y faltas tácticas (a favor de faltas Más).
3. Estilo: Palmeiras comete 15,4 faltas por partido (en casa 15,0; fuera 15,8) y Toluca 11,9 (12,2 y 11,6). Palmeiras es el que más comete aun siendo favorito, contra la regla «el favorito comete menos».
5. Faltas esperadas: 25,75 (Palmeiras 13,75, Toluca 12,0): rango medio, ni sube ni baja tarjetas por sí solo. Series totales: Palmeiras 19–35, Toluca 14–35.
7. Regularidad: sin línea de Betano; no se calcula X de 10.
Sin mercado de faltas en Betano: no es pata de BB.

## Qué sirve como pata de BB (cada pata con su efecto del once probable)
No hay patas que cumplan 7 de 10 en ambos. Orden por lo que respalda cada una:
1. **Toluca tiros al arco Más 3,5 @1,53** (mejor). Toluca 9/10 (todos ≥4 salvo 3; de visitante 4 de 5), Palmeiras concede ≥4 en 5/10 (en casa 3,6 de media; últimos tres 2, 2 y 3). Colchón +1,5 (esperado 5,0). Contexto a favor: necesita ganar, delanteros Viñas y Díaz. En contra: Palmeiras concede poco al arco en sus últimos tres; Toluca con 5-3-2 puede ceder la pelota; histórico solo Liga MX. Once: sin efecto confirmado (baja Ivan López de Toluca; hay un «López E.» en su once probable que Sofascore no casó con Betano: revisar con el oficial).
2. **Remates totales Más 27,5 @1,60**. 5/10 Palmeiras y 8/10 Toluca; colchón +3,0 (esperado 30,5), el mayor de la lista. Totales de Palmeiras 23–36 con 5 de 10 sobre 27,5 (contra Cruzeiro, Libertadores y Copa do Brasil bajó a 23–25); los de Toluca 24–46. Contexto a favor: partido de eliminación, ambos van por ganar. En contra: la serie de Toluca la inflan los partidos de Liga MX con 31–32 remates propios en casa; con rival fuerte y neutral puede bajar a ~14. Conjunto con la pata 1: Palmeiras 4/10, Toluca 7/10.
3. **Palmeiras remates Menos 16,5 @1,60** (o Palmeiras arco Menos 5,5 @1,55; una sola, y NO ambas). Palm 6/10, Toluca concede ≤16 en 7/10; colchón +0,75. Efecto del once: 3-4-2-1 con extremos interiores, Palmeiras 15,4 de visitante y 17,8 en casa; Palmeiras es el favorito y puede abrir el marcador y bajar el ritmo. En contra: es una pata «Menos de un equipo» (máximo una por combo); si Palmeiras va 0-1, remata mucho más. No se puede combinar con la pata 2: conjunto 2/10 Palmeiras y 5/10 Toluca; sí con la 1 (conjunto 3/10 Palmeiras, 7/10 Toluca).
Alternativas flojas: Toluca remates Más 12,5 @1,67 (Toluca 7/10 pero Palm concede ≥13 en solo 4/10); total arco Más 8,5 @1,62 (Palm 4/10; los tres partidos más recientes de Palmeiras sumaron 5, 5 y 7 tiros al arco).
Descartadas por lógica: remates o arco «espejo» de los dos equipos (Palm Más + Toluca Más) y combinar remates Toluca Más con arco Toluca Más (misma familia; Betano baja el precio BB).

Combinaciones medidas (X de 10 conjunto, ya con `bb_conjunto.py`; facilidad, no probabilidad): arco Toluca Más 3,5 + remates total Más 27,5 = Palm 4/10, Toluca 7/10; + goles total Más 1,5 = 3/10 y 7/10; + córners total Más 8,5 = 2/10 y 7/10; + tarjetas total Más 4,5 = 3/10 y 5 de 8.
Precio: los tres tipos de pata estadística (1,53 · 1,60 · 1,62) multiplican ≈ 3,97 y la familia es la misma: no alcanza 5,00; hacen falta patas de otras familias y no se calculó precio real aquí (`mc-leg`).

## Predicciones comprobables para el `guion` (cuotas del 09:55)
- Toluca registra 4 o más tiros al arco (Más 3,5 @1,53, vale ≥ 1,35).
- Remates totales de los dos: 28 o más (Más 27,5 @1,60).
- Palmeiras 16 o menos remates (Menos 16,5 @1,60), condicionada a que Palmeiras no vaya perdiendo.
- Sin predicción de faltas, fueras, saques de banda o de meta (Betano no los ofrece).

## Límites de la muestra
- n = 10 por equipo, 0 directos. Toluca: 10 de 10 de Liga MX; Palmeiras: Brasileirão, Copa do Brasil y Libertadores. Cumple 7 de 10: ninguna línea de remates ni tiros al arco; los «8–9 de 10» de Toluca pesan poco sin la pata de Palmeiras.
- Once NO oficial; hay que releerlo ≈ 11:00 y comparar con `alineaciones_sofascore`. No se leyó si Betano liquida remates y tiros al arco con prórroga.
- Faltas, fueras, saques de banda y de meta: datos en la ficha, pero Betano no ofrece esas líneas en este partido (catálogo 09:55).
- Cuotas de la ficha (21:18 del 8-dic) difieren de las del 09:55 en varias líneas (p. ej. Palm arco Más 4,5: 1,57 → 1,70; Menos 5,5: 1,65 → 1,55; total arco Más 8,5: 1,57 → 1,62): se usaron las de 09:55.
- Precio real del BB (`mc-leg`) no leído por este agente; criterios de tipsters sin resultados verificados.
