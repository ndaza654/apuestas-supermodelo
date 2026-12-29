# Recolección 29-dic-2026 (16 partidos: 3 Premier, 12 Championship, Benfica–Sporting)
Leído 17:00–18:15 UTC en el navegador en la nube (Chrome del PC no conectó). Sin Betano.
- partidos.txt: lista con mid de Flashscore y hora Bogotá.
- h2h/: últimos 5 de cada equipo, directos, 1X2 1xBet, previa (flashscore.mobi).
- stats/ (+ semana_2026-12-23/_crudo/stats): estadísticas de equipo de esos partidos. forma.json = últimos 10 por equipo (5 de mobi + 5 de la caché del repo al 22-dic). Cardiff, Blackburn y Charlton solo 5 (no están en la caché).
- analisis.json: esperado y totales por partido (goles, córners, al arco, remates, faltas, puntos de tarjeta). candidatas.json: líneas con cuota, aciertos X de 10 y EV.
- info/: árbitro, estadio, once probable (oficial solo Wrexham), bajas y dudas (flashscore.com).
- Árbitros: historial de ValueStats en la caché del repo (_scripts/arb_idx.json); sin historial: Bell J., Reeves T., Verissimo F.
- jug/: tablas de jugadores (General + Shots) de los últimos 5 de Hull, Leeds, Tottenham, Brighton, Everton, City, Benfica, Sporting (falta CrJfxEh4 sin tabla). Sin Defense (entradas/faltas). jugadores_resumen.json: tiros al arco por jugador vs cuota.
- cuotas/: oc_ = Oddschecker córners (todas las casas) y tarjetas (solo línea principal, sin casa); fs_ = Flashscore O/U goles y BTTS (casas EE. UU.) en 9 partidos; oc2_ = tiros al arco por jugador (Oddschecker, sin casa) en los 4 grandes.
- Faltan: cuotas de goles de Wrexham, Birmingham, Southampton, Benfica, Swansea, Watford, West Brom; tiros al arco de partido/equipo (Oddschecker no los ofrece); mercados de Betano.
Scripts en /home/user/sc (arma.py, ana.py, lin.py, jug.py); copia abajo en _scripts/.
