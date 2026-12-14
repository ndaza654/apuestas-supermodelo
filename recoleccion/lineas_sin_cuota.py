# -*- coding: utf-8 -*-
"""Líneas de equipo de una jornada SIN cuotas de Betano (cuando Betano no se pudo leer).

    python3 recoleccion/lineas_sin_cuota.py jornadas/2026-12-14

Lee      jornadas/<día>/flashscore/<clave>.json (o sofascore/<clave>.json): forma de los últimos 10 de cada equipo.
Arma     una rejilla de líneas estándar alrededor del esperado de cada mercado (córners, remates, al arco, faltas, fueras,
         saques de meta y de banda, tarjetas, goles; total, local y visitante) y la evalúa con las MISMAS funciones de ficha.py
         (esperado, colchón, X de 10 de cada equipo, directos, «cumple» 7 de 10).
Escribe  lineas_sin_cuota/<clave>.json, lineas_sin_cuota.csv y lineas_sin_cuota.md en la carpeta de la jornada, y agrega las filas
         a registro/lineas.csv con la columna cuota VACÍA y cuotas_leidas = «sin cuota (Betano no leído)».
Sin cuota no hay EV, p_mercado ni modelo SM-1.2. La probabilidad que se da es la de la ficha: veces que se cumplió la línea en la
muestra combinada de los dos equipos (x_local + x_visitante) / (n_local + n_visitante); «cuota justa» = 1 / esa probabilidad.
Es una frecuencia histórica, no una probabilidad calibrada: sirve para ordenar, no para decir que hay valor.
"""
import os, sys, json, glob, math, csv
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import ficha as FI

MARCA = 'sin cuota (Betano no leído)'

def entrada(fs):
    def prep(L):
        out = []
        for m in L or []:
            m = dict(m); st = dict(m.get('stats') or {})
            if m.get('g') and 'g' not in st:
                st['g'] = m['g']
            m['stats'] = st; out.append(m)
        return out
    forma = fs.get('forma') or {}
    return {'local': fs['local'], 'visitante': fs['visitante'],
            'ficha': {'forma': {'local': prep(forma.get('local')), 'visitante': prep(forma.get('visitante'))}, 'h2h': [h for h in fs.get('h2h') or [] if h.get('stats')]},
            'betano': {'lineas': []}}

def rejilla(mercado, esp):
    L = []
    for amb, ancho in (('total', 2), ('local', 1), ('visitante', 1)):
        x = esp.get(amb)
        if x is None:
            continue
        if mercado == 'goles':
            hs = [0.5, 1.5, 2.5, 3.5, 4.5] if amb == 'total' else [0.5, 1.5, 2.5]
        else:
            c = math.floor(x) + 0.5
            hs = [c + k for k in range(-ancho - 1, ancho + 1)]
            hs = [h for h in hs if h >= 0.5]
        L += [{'mercado': mercado, 'ambito': amb, 'linea': h, 'mas': 2.0, 'menos': 2.0} for h in hs]   # 2.0: marcador interno, se borra abajo
    return L

def main(argv):
    base = argv[0].rstrip('/'); jornada = os.path.basename(base)
    FI.fijar_muestra(10)
    out_dir = os.path.join(base, 'lineas_sin_cuota'); os.makedirs(out_dir, exist_ok=True)
    filas = []
    fuentes = sorted(glob.glob(os.path.join(base, 'flashscore', '*.json'))) or sorted(glob.glob(os.path.join(base, 'sofascore', '*.json')))
    for p in fuentes:
        clave = os.path.basename(p)[:-5]
        if clave.startswith('_'):
            continue
        fs = json.load(open(p, encoding='utf8'))
        e = entrada(fs)
        partido = f"{fs['local']} - {fs['visitante']}"
        res = {'clave': clave, 'partido': partido, 'liga': fs.get('liga'), 'hora_bogota': fs.get('hora_bogota'), 'cuotas': MARCA, 'mercados': []}
        for mer in FI.MERCADOS:
            r0 = FI.ficha_estadistica(e, mer)
            if not r0.get('esperado'):
                res['mercados'].append({'mercado': mer, 'aviso': r0.get('aviso')}); continue
            e['betano']['lineas'] = rejilla(mer, r0['esperado'])
            r = FI.ficha_estadistica(e, mer)
            for l in r.get('lineas', []):
                for lado in ('mas', 'menos'):
                    s = l.get(lado)
                    if not isinstance(s, dict):
                        continue
                    s['cuota'] = None
                    n = s['reg_local']['n'] + s['reg_visitante']['n']
                    x = s['reg_local']['x'] + s['reg_visitante']['x']
                    pf = x / n if n else None
                    s['p_ficha'] = round(pf, 4) if pf is not None else None
                    s['cuota_justa'] = round(1 / pf, 2) if pf else None
                    filas.append({'jornada': jornada, 'partido': partido, 'liga': fs.get('liga') or '', 'hora_partido': f"{jornada} {fs.get('hora_bogota') or ''}".strip(),
                                  'cuotas_leidas': MARCA, 'mercado': mer, 'ambito': l['ambito'], 'jugador': '', 'titular': '', 'linea': l['linea'],
                                  'lado': 'Más' if lado == 'mas' else 'Menos', 'cuota': '', 'esperado': l.get('esperado'), 'colchon': s['colchon'],
                                  'reg_local': s['reg_local']['txt'], 'reg_visitante': s['reg_visitante']['txt'],
                                  'directos': (s['directos'] or {}).get('txt', '') if s.get('directos') else '',
                                  'cumple_ficha': 'sí' if s['cumple'] else 'no', 'p_modelo': '', 'p_mercado': '', 'p_simulacion': '', 'ev_modelo': '',
                                  'alerta_modelo': '', 'sistemas_partido': '', 'apostada': '', 'stake': '', 'resultado': '', 'cuota_cierre': '',
                                  'nota': f"sin cuota de casa; p de la ficha {pf:.2f}, cuota justa {1/pf:.2f}" if pf else 'sin cuota de casa; no se cumplió en la muestra',
                                  '_p': pf or 0, '_clave': clave})
            res['mercados'].append(r)
        json.dump(res, open(os.path.join(out_dir, clave + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    cols = ['jornada', 'partido', 'liga', 'hora_partido', 'cuotas_leidas', 'mercado', 'ambito', 'jugador', 'titular', 'linea', 'lado', 'cuota', 'esperado',
            'colchon', 'reg_local', 'reg_visitante', 'directos', 'cumple_ficha', 'p_modelo', 'p_mercado', 'p_simulacion', 'ev_modelo', 'alerta_modelo',
            'sistemas_partido', 'apostada', 'stake', 'resultado', 'cuota_cierre', 'nota']
    def fmt(v):
        return ('%g' % v) if isinstance(v, float) else ('' if v is None else str(v))
    with open(os.path.join(base, 'lineas_sin_cuota.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(cols + ['p_ficha', 'cuota_justa'])
        for r in filas:
            w.writerow([fmt(r[c]) for c in cols] + [f"{r['_p']:.4f}", f"{1/r['_p']:.2f}" if r['_p'] else ''])
    # registro/lineas.csv: reemplaza las filas de esta jornada
    reg = os.path.join(RAIZ, 'registro', 'lineas.csv')
    viejas = []
    with open(reg, encoding='utf-8-sig') as fh:
        rd = csv.reader(fh, delimiter=';'); head = next(rd)
        viejas = [r for r in rd if r and r[0] != jornada]
    assert head == cols, head
    with open(reg, 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';'); w.writerow(head); w.writerows(viejas)
        w.writerows([[fmt(r[c]) for c in cols] for r in filas])
    # resumen legible: las que cumplen, por partido, de mayor a menor p de la ficha
    ok = [r for r in filas if r['cumple_ficha'] == 'sí']
    md = [f'# Líneas sin cuota · {jornada}', '',
          f'**Sin cuotas de casa (Betano no leído).** {len(filas)} líneas evaluadas en {len(fuentes)} partidos; {len(ok)} «cumplen» (7 de 10 o más en cada equipo).',
          'p = veces que se cumplió en la muestra de los dos equipos (frecuencia, no modelo). Cuota justa = 1/p. Sin EV ni comparación con el mercado.', '']
    for p in fuentes:
        k = os.path.basename(p)[:-5]
        sel = sorted([r for r in ok if r['_clave'] == k], key=lambda r: -r['_p'])
        if not sel:
            continue
        md += [f"## {sel[0]['hora_partido'][-5:]} · {sel[0]['partido']}", '', '| Mercado | Ámbito | Línea | Esperado | Local | Visitante | p | Cuota justa |', '|---|---|---|---|---|---|---|---|']
        md += [f"| {r['mercado']} | {r['ambito']} | {r['lado']} {r['linea']:g} | {r['esperado']} | {r['reg_local']} | {r['reg_visitante']} | {r['_p']:.2f} | {1/r['_p']:.2f} |" for r in sel[:15]]
        if len(sel) > 15:
            md.append(f'\n(+{len(sel) - 15} más en lineas_sin_cuota.csv)')
        md.append('')
    open(os.path.join(base, 'lineas_sin_cuota.md'), 'w', encoding='utf8').write('\n'.join(md))
    print(f'{jornada}: {len(filas)} líneas, {len(ok)} cumplen; registro/lineas.csv actualizado ({len(viejas)} filas de otras jornadas)')
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
