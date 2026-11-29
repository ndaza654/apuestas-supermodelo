# Cómo lee el usuario los partidos (casos y reglas; empezado el 29-nov-2026)

Fuente: el usuario, con sus propias palabras. Son lecturas de contexto, **sin validar**: se miden en cada balance (n pequeño). No sustituyen la regularidad; pesan al menos tanto (ver «Prioridad: no es ganarle a la casa»).

## Casos
| Fecha | Partido | Lo que leyó | Qué eligió | Resultado |
|---|---|---|---|---|
| 29-nov | Arsenal–Man City | El Arsenal es muy fuerte y va a atacar → tirará mucho al arco; Donnarumma, en partido bueno, hace varias atajadas. Partido muy físico y con pocas faltas esperadas en la Premier → no le convenció «Arsenal faltas Menos 11,5». | Cambió faltas por **Donnarumma atajadas 3+** (BB con ambos anotan, remates City, córners Más 8,5; 5,20 con boost). | Se dio (4 atajadas). Las variantes de Claude cayeron (faltas 18; «gana Arsenal», 2-2). |
| 28-nov | América–Monterrey | Lectura del tiro al arco de Zendejas (jugador titular y ofensivo). | Zendejas tiros al arco 1+ dentro del BB. | Se dio (1). |

## Reglas que se desprenden (hipótesis a medir)
1. **Favorito claro que va a dominar → atajadas del portero rival** (3+ si el portero es bueno y titular) y tiros al arco/remates del favorito. Se lee quién llega más, no solo el promedio de 10 partidos.
2. **Partido físico / árbitro permisivo → no «faltas Menos»**; mirar cuántas faltas pita realmente la liga y el árbitro.
3. **Jugadores sí entran a las combinadas** cuando la lectura de contexto los respalda y hay once probable/confirmado: portero rival del dominador, delantero o extremo titular del equipo que domina (tiros al arco 1+). No se usa la p del modelo de jugador (inflada); se usa contexto + titular + su historial de 10 partidos.
4. **Antes de cada combo:** por partido, escribir «cómo lo leería el usuario» (quién domina, qué le pasa al portero rival, qué tan físico es) y proponer 1 pata de jugador respaldada por eso, además de las de equipo.

## Qué cifra respalda (historial del usuario 4–28-nov, n pequeño)
Atajadas 16 de 23 patas (≈ 70 %), tiros al arco de jugador 5 de 7, anota o asiste 6 de 6, remates de jugador 4 de 5; goleador «anota» solo 6 de 15 (40 %).

## Cómo se sigue aprendiendo
Cada vez que el usuario cambie o elija una línea, una frase del porqué → se agrega un caso aquí. En cada balance se califican las «lecturas tipo usuario» (patas de jugador y de portero propuestas con este criterio) contra el resultado y contra las patas armadas solo con los datos.

## Líneas que al usuario le gustaron (29-nov, para tenerlas presentes en partidos con pocos mercados)
- **«Total de goles 2-4»** (Santa Fe–Nacional del 28-nov, BB a 6,30; en Medellín–Once Caldas paga 1,53): un rango en vez de Más/Menos; se dio en 19 de 26 partidos de la forma de Medellín y Once Caldas. Útil cuando el partido no ofrece remates ni jugadores.
- **«X o empate» al descanso y al final** (Nacional): doble oportunidad en las dos mitades al equipo más débil o más cerrado; en Medellín–Once Caldas, «Once Caldas o empate / Once Caldas o empate» paga 1,90 y «Medellín o empate / Medellín o empate» 1,47 (por debajo de 1,51 no entra al BB Boost). Sin estadística por tiempo no hay «X de 10» de esta línea: se juega por contexto.
- **Chile y los córners:** el usuario siente que la liga chilena tiene más córners. Con los 4 partidos del 29-nov el esperado promedia 10,3 (Brasil 11,4, Premier 10,5); se revisa por partido y se vuelve a medir.
- **Boca «muy superior» (29-nov):** lo respaldan remates y tiros al arco (no ofrecidos), no goles ni córners (cumple solo Menos 3.5 goles).
