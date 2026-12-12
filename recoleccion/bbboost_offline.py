# -*- coding: utf-8 -*-
"""Candidatos BB Boost SOLO con lo que hay en el repo (sin releer Betano): líneas de `registro/lineas.csv` → `bb/candbb_<clave>.json`.
Reglas BB Boost del usuario: ≥ 3 patas del mismo partido, cada pata con cuota ≥ 1,50 y producto ≥ 5,00 (el precio REAL `mc-leg` no se leyó: el producto es un techo,
Betano lo baja cuando las patas se parecen). Solo patas de equipo (jugadores no: once sin confirmar). Ordena por «X de 10 conjunto» (cuántos de los últimos 10 de cada
equipo cumplieron TODAS las patas a la vez). Principales: todas las patas con «cumple» (≥ 7 de 10 en ambos equipos). Variantes: una sola pata sin «cumple».
Uso: python3 recoleccion/bbboost_offline.py jornadas/AAAA-MM-DD clave [--pmin 5.0] [--maxpatas 4]"""
import csv, itertools, json, os, re, sys, warnings
warnings.filterwarnings('ignore')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import bb_conjunto as CJ, lineas_io as LI
FAM = {'goles', 'corners', 'tarjetas', 'al_arco', 'remates', 'fueras', 'saques_meta', 'faltas', 'ambos'}


def nd(s):
    m = re.match(r'(\d+) de (\d+)', s or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def conj(e, patas):
    """X de 10 conjunto; 'ambos Sí' se calcula aparte (los dos marcan)."""
    base = [(p['mercado'], p['ambito'], p['linea'], 'mas' if p['lado'] == 'Más' else 'menos') for p in patas if p['mercado'] != 'ambos']
    ambos = [p for p in patas if p['mercado'] == 'ambos']
    F = e['ficha']['forma']; out = {}
    for team in ('local', 'visitante'):
        hit = tot = 0
        for m in (F.get(team) or [])[:10]:
            st = m.get('stats') or {}
            ok = valid = True
            for mer, amb, lin, lado in base:
                p = st.get(CJ.KEY.get(mer, ''))
                if not p or p[0] is None or p[1] is None:
                    valid = False; break
                v = p[0] + p[1] if amb == 'total' else (p[0] if amb == team else p[1])
                ok &= (v > float(lin)) if lado == 'mas' else (v < float(lin))
            for a in ambos:
                g = st.get('g')
                if not g or g[0] is None or g[1] is None:
                    valid = False; break
                both = g[0] > 0 and g[1] > 0
                ok &= both if a['lado'] == 'Sí' else (not both)
            if valid:
                tot += 1; hit += bool(ok)
        out[team] = (hit, tot)
    return out


def main():
    a = sys.argv[1:]; J = a[0].rstrip('/'); dia = os.path.basename(J); clave = a[1]
    g = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    pmin, maxp = g('--pmin', 5.0), g('--maxpatas', 4)
    meta = json.load(open(f'{J}/betano/{clave}.json', encoding='utf8'))['meta']
    nombre = f"{meta['local']} - {meta['visitante']}"
    e = json.load(open(f'{J}/entradas/{clave}.json', encoding='utf8'))
    pool = []
    for r in csv.DictReader(open(LI.ACTIVA, encoding='utf-8-sig', newline=''), delimiter=';'):
        if r['jornada'] != dia or r['partido'] != nombre or r['mercado'] not in FAM or r['ambito'] not in ('total', 'local', 'visitante'):
            continue
        cu = float(r['cuota'])
        if cu < 1.50 or cu > 4.0:
            continue
        if r['mercado'] == 'ambos' and r['lado'] != 'Sí':
            continue
        pool.append(dict(mercado=r['mercado'], ambito=r['ambito'], linea=float(r['linea']) if r['linea'] else 0.0, lado=r['lado'], precio=cu,
                         x_local=nd(r['reg_local']), x_visit=nd(r['reg_visitante']), directos=nd(r['directos']), cumple=r['cumple_ficha'] == 'sí',
                         esperado=float(r['esperado']) if r['esperado'] else None, colchon=float(r['colchon']) if r['colchon'] else None,
                         p_modelo=float(r['p_modelo']) if r['p_modelo'] else None, ev=float(r['ev_modelo']) if r['ev_modelo'] else None, alerta=r['alerta_modelo']))
    cum = [p for p in pool if p['cumple']]
    sin = [p for p in pool if not p['cumple']]

    def combos(base, extra, k_extra):
        res = []
        for n in range(3, maxp + 1):
            for t in itertools.combinations(base + extra, n):
                if sum(1 for p in t if p in extra) != k_extra:
                    continue
                keys = [(p['mercado'], p['ambito']) for p in t]
                if len(set(keys)) < n:
                    continue
                # regla 25-nov (autocrítica BB): máximo UNA pata «remates / tiros al arco Menos» de equipo por combo (caen juntas cuando el guion se invierte)
                if sum(1 for p in t if p['mercado'] in ('remates', 'al_arco') and p['lado'] == 'Menos' and p['ambito'] in ('local', 'visitante')) > 1:
                    continue
                prod = 1.0
                for p in t: prod *= p['precio']
                if prod < pmin or prod > 14:
                    continue
                cj = conj(e, t)
                pm = 1.0
                for p in t: pm = None if (pm is None or p['p_modelo'] is None) else pm * p['p_modelo']
                res.append(dict(patas=t, producto=round(prod, 2), conjunto=cj, suma=cj['local'][0] + cj['visitante'][0], minimo=min(cj['local'][0], cj['visitante'][0]),
                                p_producto=None if pm is None else round(pm, 3)))
        res.sort(key=lambda z: (-z['minimo'], -z['suma'], -(z['p_producto'] or 0)))
        return res

    principales = combos(cum, [], 0)[:60]
    variantes = combos(cum, sin, 1)[:60]
    try:
        from supermodelo.analizar import analizar
        from supermodelo import combos as CB
        A = analizar(e, devolver_sim=True, builders=False); S = A.pop('_S')
        for z in principales[:30] + variantes[:30]:
            try:
                r = CB.evaluar(A, S, [dict(mercado=p['mercado'], ambito=p['ambito'], linea=p['linea'], lado=('mas' if p['lado'] in ('Más', 'Sí') else 'menos')) for p in z['patas']], cuota=None)
                z['p_modelo'] = None if r.get('error') else round(r['p_ajust'], 3)
                z['p_sim'] = None if r.get('error') else round(r.get('p_sim', r['p_ajust']), 3)
            except Exception:
                z['p_modelo'] = None
    except Exception as ex:
        print('modelo no disponible', ex)
    json.dump(dict(partido=nombre, local=meta['local'], visitante=meta['visitante'], inicio_utc=meta['inicio_utc'], n_pool=len(pool), n_cumple=len(cum), pool=pool,
                   principales=principales, variantes=variantes), open(f'{J}/bb/candbb_{clave}.json', 'w', encoding='utf8'), ensure_ascii=False)
    print(clave, 'pool', len(pool), 'cumple', len(cum), 'principales', len(principales), 'variantes', len(variantes))


if __name__ == '__main__':
    main()
