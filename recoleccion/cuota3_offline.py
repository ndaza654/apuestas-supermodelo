# -*- coding: utf-8 -*-
"""Candidatos mini BB (cuota27: 3 patas, familias distintas) SOLO con lo que hay en el repo (sin releer Betano): líneas de `registro/lineas.csv`
(cuota de la última lectura, esperado, colchón, X de 10, directos, p modelo, EV) → `bb/cand3o_<clave>.json`. Precio = PRODUCTO de cuotas (estimado; el real de Betano
suele ser algo menor cuando las patas se parecen: no se leyó). Uso: python3 recoleccion/cuota3_offline.py jornadas/AAAA-MM-DD clave [clave...] [--min 2.55] [--max 3.4]"""
import csv, itertools, json, os, re, sys, warnings
warnings.filterwarnings('ignore')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import bb_conjunto as CJ, lineas_io as LI
FAM = {'goles', 'corners', 'tarjetas', 'al_arco', 'remates', 'fueras', 'saques_meta', 'faltas'}


def nd(s):
    m = re.match(r'(\d+) de (\d+)', s or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def main():
    a = sys.argv[1:]; J = a[0].rstrip('/'); dia = os.path.basename(J)
    g = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    pmin, pmax = g('--min', 2.55), g('--max', 3.4)
    claves = [x for i, x in enumerate(a[1:], 1) if not x.startswith('--') and not a[i - 1].startswith('--')]
    filas = {}
    for r in csv.DictReader(open(LI.ACTIVA, encoding='utf-8-sig', newline=''), delimiter=';'):
        if r['jornada'] == dia and r['mercado'] in FAM and r['ambito'] in ('total', 'local', 'visitante'):
            filas.setdefault(r['partido'], []).append(r)
    for clave in claves:
        meta = json.load(open(f'{J}/betano/{clave}.json', encoding='utf8'))['meta']
        nombre = f"{meta['local']} - {meta['visitante']}"
        e = json.load(open(f'{J}/entradas/{clave}.json', encoding='utf8'))
        pool = []
        for r in filas.get(nombre, []):
            cu = float(r['cuota'])
            if not (1.28 <= cu <= 1.60):
                continue
            xl, xv = nd(r['reg_local']), nd(r['reg_visitante']); dr = nd(r['directos'])
            pool.append(dict(mercado=r['mercado'], ambito=r['ambito'], linea=float(r['linea']), lado=r['lado'], precio=cu, x_local=xl, x_visit=xv, directos=dr,
                             cumple=r['cumple_ficha'] == 'sí', esperado=float(r['esperado']) if r['esperado'] else None, colchon=float(r['colchon']) if r['colchon'] else None,
                             p_modelo=float(r['p_modelo']) if r['p_modelo'] else None, ev=float(r['ev_modelo']) if r['ev_modelo'] else None, alerta=r['alerta_modelo']))
        cum = [p for p in pool if p['cumple']]
        trios = []
        for t in itertools.combinations(cum, 3):
            if len({p['mercado'] for p in t}) < 3:
                continue
            prod = t[0]['precio'] * t[1]['precio'] * t[2]['precio']
            if not (pmin <= prod <= pmax):
                continue
            cj = CJ.conjunto(e, [(p['mercado'], p['ambito'], p['linea'], 'mas' if p['lado'] == 'Más' else 'menos') for p in t])
            pm = 1.0
            for p in t:
                pm = None if (pm is None or p['p_modelo'] is None) else pm * p['p_modelo']
            trios.append(dict(patas=t, producto=round(prod, 2), conjunto=cj, suma=cj['local'][0] + cj['visitante'][0], minimo=min(cj['local'][0], cj['visitante'][0]),
                              p_producto=None if pm is None else round(pm, 3)))
        trios.sort(key=lambda z: (-z['minimo'], -z['suma'], -(z['p_producto'] or 0)))
        trios = trios[:60]
        # p del modelo (simulación) para los 25 mejores
        try:
            from supermodelo.analizar import analizar
            from supermodelo import combos as CB
            A = analizar(e, devolver_sim=True, builders=False); S = A.pop('_S')
            for z in trios[:25]:
                try:
                    r = CB.evaluar(A, S, [dict(mercado=p['mercado'], ambito=p['ambito'], linea=p['linea'], lado=('mas' if p['lado'] == 'Más' else 'menos')) for p in z['patas']], cuota=None)
                    z['p_modelo'] = None if r.get('error') else round(r['p_ajust'], 3)
                except Exception:
                    z['p_modelo'] = None
        except Exception as ex:
            print('modelo no disponible', clave, ex)
        json.dump(dict(partido=nombre, local=meta['local'], visitante=meta['visitante'], inicio_utc=meta['inicio_utc'], n_pool=len(pool), n_cumple=len(cum), pool=pool, trios=trios),
                  open(f'{J}/bb/cand3o_{clave}.json', 'w', encoding='utf8'), ensure_ascii=False)
        print(clave[:40], 'pool', len(pool), 'cumple', len(cum), 'trios', len(trios))


if __name__ == '__main__':
    main()
