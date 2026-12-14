# Convierte la lectura de Flashscore hecha con el navegador (un JSON por partido, ver jornadas/2026-12-13/resultados/flashscore/) en resultados_por_partido.json, mapa_partidos.json y jugadores_resultado.txt.
#   python3 recoleccion/flashscore_lectura_a_resultados.py <carpeta con res/> jornadas/AAAA-MM-DD   (la carpeta debe tener una subcarpeta res/)
# res/*.json (lectura Flashscore 13-dic) -> resultados_por_partido.json, mapa_partidos.json, jugadores_resultado.txt
import json, glob, os, sys
N, J = sys.argv[1], sys.argv[2]
R, M, txt, info = {}, {}, ['# 13-dic-2026: Flashscore (edición EN) leído con el navegador; solo quienes jugaron. "-" = dato no leído (la línea queda sin calificar). entradas = tackles de Flashscore; atajadas = de Goalkeeping o del equipo.'], {}
for f in sorted(glob.glob(os.path.join(N, 'res', '*.json'))):
    d = json.load(open(f)); k = d['clave']; p = d['partido']
    if not str(d.get('estado', '')).startswith('final'):
        info[k] = d.get('estado'); continue
    M[k] = p
    e = {kk: v for kk, v in (d.get('equipo') or {}).items() if v is not None}
    o = {'fuente': 'Flashscore EN (navegador) 13-dic, leído %s' % d.get('leido_utc', '')}
    if d.get('marcador'): o['g'] = d['marcador']
    if d.get('marcador_1t'): o['g1'] = d['marcador_1t']
    for kk in ['c','c1','sh','sh1','sot','sot1','f','f1','off','off1','ti','ti1','gk','gk1','sv','sv1']:
        if kk in e: o[kk] = e[kk]
    tj = [t for t in d.get('tarjetas') or [] if not t.get('staff')]
    seg = [sum(1 for t in tj if t.get('tipo') == 'segunda amarilla' and t.get('lado') == l) for l in 'ha']
    def mn(t):
        try: return int(str(t.get('min')).split('+')[0])
        except: return 99
    seg1 = [sum(1 for t in tj if t.get('tipo') == 'segunda amarilla' and t.get('lado') == l and mn(t) <= 45) for l in 'ha']
    if 'am' in e and 'ro' in e:
        o['am'] = e['am']; o['y'] = [e['am'][i] - seg[i] + 2 * e['ro'][i] for i in range(2)]
    if 'am1' in e and 'ro1' in e:
        o['am1'] = e['am1']; o['y1'] = [e['am1'][i] - seg1[i] + 2 * e['ro1'][i] for i in range(2)]
    R[p] = o
    js = d.get('jugadores') or []
    completo = k not in ('atletico-madrid-valencia-cf',) and js and all(j.get('remates') is not None for j in js) and len(js) >= 26
    if completo:
        txt.append('#' + p)
        for j in js:
            if not j.get('min'): continue
            v = lambda x: '-' if j.get(x) is None else str(int(j[x]))
            txt.append('|'.join([j['lado'], j['jugador'], str(int(j['min']))] + [v(x) for x in ['remates','al_arco','goles','asist','faltas','faltas_rec','entradas','atajadas','amarillas','rojas']]))
        for t in tj:
            if t.get('jugador'): txt.append('@%s|%s|%s' % (p, t['jugador'], t.get('tipo') or 'tarjeta'))
    info[k] = 'jugadores %s' % ('sí' if completo else 'no')
os.makedirs(os.path.join(J, 'resultados'), exist_ok=True)
json.dump(R, open(os.path.join(J, 'resultados', 'resultados_por_partido.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(M, open(os.path.join(J, 'resultados', 'mapa_partidos.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(J, 'resultados', 'jugadores_resultado.txt'), 'w').write('\n'.join(txt) + '\n')
print(len(R), 'partidos;', sum(1 for v in info.values() if v == 'jugadores sí'), 'con jugadores')
for k, v in info.items():
    if v != 'jugadores sí': print(' ', k, v)
