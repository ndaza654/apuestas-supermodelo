# -*- coding: utf-8 -*-
"""Candidatos «mini BB de 2 patas» de UN partido (pedido del usuario, 10-dic-2026 12:46): cuota total ≈ 1,80+ (1,70 bajito, 1,65 piso).
Misma base que cuota3_candidatos.py (catálogo Betano + ficha de 10 + registro de líneas), pero con PARES de familias distintas, ambas con «cumple».
Cada pata lleva esperado y p; si el modelo no la calcula (faltas, algunas), p de regularidad = promedio de los dos X de 10 (se marca `p_fuente`).
Uso: python3 recoleccion/cuota2_candidatos.py jornadas/AAAA-MM-DD bb/catalogo_HHMM.json [clave ...] [--min 1.65] [--max 2.4]
Escribe bb/cand2_<clave>.json (pool + pares ordenados)."""
import csv, itertools, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import bb_catalogo as BC, bb_conjunto as CJ, lineas_io as LI
import cuota3_candidatos as C3
from supermodelo.analizar import analizar
from supermodelo import combos as CB
import bb_precios as BP


def main():
    a = sys.argv[1:]
    jornada, cat_rel = a[0], a[1]
    claves = [x for i, x in enumerate(a[2:], 2) if not x.startswith('--') and not a[i - 1].startswith('--')]
    g = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    pmin, pmax = g('--min', 1.65), g('--max', 2.4)
    cat = json.load(open(os.path.join(jornada, cat_rel), encoding='utf8'))
    claves = claves or list(cat.keys())
    fecha = os.path.basename(jornada.rstrip('/'))
    filas = {}
    with open(LI.ACTIVA, encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f, delimiter=';'):
            if r.get('jornada') == fecha:
                filas.setdefault(r['partido'], []).append(r)
    for clave in claves:
        e = json.load(open(os.path.join(jornada, 'entradas', clave + '.json'), encoding='utf8'))
        meta = json.load(open(os.path.join(jornada, 'betano', clave + '.json'), encoding='utf8'))['meta']
        sels = BC.traducir(cat[clave], meta['local'], meta['visitante'])
        nombre = f"{meta['local']} - {meta['visitante']}"
        L = {}
        for r in filas.get(nombre, []):
            try:
                L[(r['mercado'], r['ambito'], round(float(r['linea']), 2), r['lado'])] = r
            except Exception:
                pass
        pool, vistos, selmap = [], set(), {}
        for s in sels:
            x = s['sel']
            if x['mercado'] not in C3.FAM or x.get('ambito') not in ('total', 'local', 'visitante'):
                continue
            if not (1.22 <= s['precio'] <= 1.80):
                continue
            lin = float(x['linea']); lado = 'Más' if x['lado'].lower().startswith('m') and 'menos' not in x['lado'].lower() else 'Menos'
            a_l, n_l = C3.serie(e, 'local', x['mercado'], x['ambito'], lin, lado)
            a_v, n_v = C3.serie(e, 'visitante', x['mercado'], x['ambito'], lin, lado)
            if not (n_l >= 7 and n_v >= 7 and a_l >= 7 and a_v >= 7):
                continue
            k = (x['mercado'], x['ambito'], round(lin, 2), lado)
            if k in vistos:
                continue
            vistos.add(k)
            row = L.get(k) or {}
            try:
                pm = float(row.get('p_modelo')); fuente = 'modelo'
            except Exception:
                pm = (a_l / n_l + a_v / n_v) / 2; fuente = 'regularidad (el modelo no calcula esta línea)'
            pool.append(dict(id=s['id'], mercado=x['mercado'], ambito=x['ambito'], linea=lin, lado=lado, precio=s['precio'], x_local=(a_l, n_l), x_visit=(a_v, n_v),
                             cumple=True, directos=C3.h2h(e, x['mercado'], x['ambito'], lin, lado), esperado=row.get('esperado'), colchon=row.get('colchon'),
                             p=round(pm, 4), p_fuente=fuente, ev=round(pm * s['precio'] - 1, 3), alerta=row.get('alerta_modelo'), nombre=s['nombre']))
            selmap[s['id']] = x
        pares = []
        for t in itertools.combinations(pool, 2):
            if t[0]['mercado'] == t[1]['mercado']:
                continue
            prod = t[0]['precio'] * t[1]['precio']
            if not (pmin <= prod <= pmax):
                continue
            cj = CJ.conjunto(e, [(p['mercado'], p['ambito'], p['linea'], 'mas' if p['lado'] == 'Más' else 'menos') for p in t])
            pp = t[0]['p'] * t[1]['p']
            pares.append(dict(patas=t, producto=round(prod, 2), conjunto=cj, suma=cj['local'][0] + cj['visitante'][0], minimo=min(cj['local'][0], cj['visitante'][0]),
                              p_prod=round(pp, 3), ev_prod=round(pp * prod - 1, 3)))
        pares.sort(key=lambda z: (-z['minimo'], -z['suma'], -z['p_prod']))
        pares = pares[:60]
        # probabilidad conjunta del modelo (con dependencia) para los 12 mejores
        try:
            A = analizar(e, devolver_sim=True, builders=False); S = A.pop('_S')
            for z in pares[:12]:
                try:
                    r = CB.evaluar(A, S, [selmap[p['id']] for p in z['patas']], cuota=None)
                    z['p_joint'] = round(r.get('p_ajust'), 3); z['p_stress'] = round(r.get('p_stress'), 3)
                except Exception as ex:
                    z['p_joint'] = None
        except Exception as ex:
            print('  (sin simulación):', ex)
        out = dict(partido=nombre, hora=cat[clave]['start'], leida=cat[clave]['leida'], pool=pool, pares=[dict(z, patas=list(z['patas'])) for z in pares])
        json.dump(out, open(os.path.join(jornada, 'bb', f'cand2_{clave}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(f"\n## {nombre} · patas cumple {len(pool)} · pares {len(pares)}")
        for z in pares[:4]:
            print(f"  prod {z['producto']} · conj {z['conjunto']['local']}/{z['conjunto']['visitante']} · p_prod {z['p_prod']} p_joint {z.get('p_joint')} · " + ' + '.join(
                f"{p['mercado']}:{p['ambito']} {p['lado']} {p['linea']:g} @{p['precio']} p{p['p']}" for p in z['patas']))


if __name__ == '__main__':
    main()
