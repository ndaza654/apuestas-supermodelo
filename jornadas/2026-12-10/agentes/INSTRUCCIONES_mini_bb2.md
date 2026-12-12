# Mini BB de 2 patas (tarde 10-dic, 15:00 Bogotá) — instrucciones para cada agente

Tarea: para CADA partido que te toque, escoge el MEJOR mini BB de 2 patas entre `agentes/<clave>_paquete2.json` → `pares_con_precio_real` (solo esos tienen precio real de Betano; no inventes otros) y escribe `agentes/<clave>_mini_bb2.json` y `agentes/<clave>_mini_bb2.md`.

Reglas del usuario (hoy, no negociables):
1. Precio real del par: objetivo ≥ 1,80; 1,70–1,79 «por bajito» aceptable; 1,65–1,69 mínimo. Bajo 1,65 no se elige. Si ningún par con precio ≥ 1,65 tiene respaldo, di «no se arma» con el motivo (y muestra el mejor con lo que le falta).
2. Los once probables son SOLO contexto general ligero. NO escribas «a favor / en contra / sin efecto del once» por pata. No pesan más que el contexto, la regularidad o la probabilidad. Las patas ya son de equipo/partido (sin jugadores), así que no dependen del once; menciona el once solo si de verdad cambia el guion del partido (una línea en `contexto`).
3. PROBABILIDAD = contexto bueno + regularidad buena que la respalden. Una cuota baja NO garantiza buena probabilidad. No uses «1/precio», «exige el precio» ni «p vs precio» como criterio de calidad. La `p_modelo` y el EV (p·cuota − 1, con p de los datos/modelo) se informan como cifras, pero la calidad la decide: (a) regularidad X de 10 de ambos equipos y directos, (b) contexto leído del partido y del mercado (tabla, qué se juega, árbitro, bajas, estilo, previa de Flashscore), (c) coherencia de las dos patas en un mismo guion.
4. CADA pata debe llevar: cuota, X de 10 local y visitante, directos, esperado, colchón (informativo), p_modelo y EV. Si algún dato falta en el paquete, dilo; nunca lo dejes vacío en silencio (el paquete ya trae esperado/colchón/p/EV de todas).
5. Mejor familias distintas y que no se contradigan en el guion (ej.: no «goles Más» con «tiros al arco Menos»). Usa el criterio de `estrategias/<mercado>.md` del mercado de cada pata (léelo antes, breve) y deja una predicción comprobable.
6. Lee, por partido y solo lo necesario: `contexto/<clave>.json`, `notas/<clave>.json`, `arbitros/<clave>.json`, `previas_flashscore/<clave>.json` (si existe), `fichas/<clave>*` (resumen), y el once probable en `sofascore/<clave>.json` (campo alineacion; solo contexto). Ojo: tarjetas en la ficha son solo amarillas (Betano cuenta puntos: amarilla 1, roja 2). Si un dato no se leyó (p. ej. árbitro sin historial), dilo.
7. «Contexto ≥ regularidad»: un partido con buen contexto no es «flojo» aunque falte regularidad; solo es flojo si faltan las dos.

Formato de salida JSON (campos exactos):
{"clave":..., "partido":..., "calidad":"buena|media|floja|no_se_arma",
 "principal":{"ids":[id1,id2],"precio_real":2.02,"conjunto":"<Local> N de M · <Visitante> N de M (todas las patas a la vez, últimos 10)",
   "patas":[{"id":...,"texto":"Córners total Más 7,5 @1,28","x_local":"9/10","x_visit":"7/10","directos":"…","esperado":9.8,"colchon":2.3,"p_modelo":0.746,"ev":-0.045,
             "respaldo":"regularidad|contexto|ambos","por_que":"UNA frase: qué la apoya (regularidad + contexto de ESTE partido)","debil":"UNA frase: qué la puede romper"}, {…}],
   "contexto":"2–3 líneas: qué se juega, guion esperado, árbitro/previa si hay",
   "p_modelo_par":0.55,"ev_par":-0.02,"mas_solida":"nombre de la pata","mas_debil":"nombre de la pata",
   "rompe":"qué rompe el combo","prediccion":"predicción comprobable del guion (ej. «más de 8 córners totales»)"},
 "alternativa":{"ids":[...],"precio_real":…,"texto":"…","por_que":"…"} o null,
 "no_arma":null o "motivo","limites":"qué no se leyó o es débil"}
El .md es el mismo contenido legible (≤ 25 líneas por partido). Devuelve al chat SOLO: por partido una línea con el combo escogido, el precio, la calidad y el límite principal. No hagas git ni toques otros archivos. Tienes ~25 minutos: sé rápido y concreto.
