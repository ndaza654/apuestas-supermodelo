# -*- coding: utf-8 -*-
"""Candidatos «mini BB» de UN partido (3 patas, cuota total ≈ 3, sin exigir BB Boost): formato cuota27/cuota3.

Cruza el catálogo del Bet Builder de Betano (cuotas frescas, ids de selección) con la ficha de 10 partidos (X de 10 por equipo, directos,
«X de 10 conjunto») y con registro/lineas.csv (esperado, colchón, p del modelo, alerta). Solo lectura; no coloca nada.

Uso: python3 recoleccion/cuota3_candidatos.py jornadas/AAAA-MM-DD bb/catalogo_HHMM.json [clave ...] [--min 2.6] [--max 3.5] [--top 6] [--minx 7|6|5]
Escribe jornadas/AAAA-MM-DD/bb/cand3_<clave>.json (tríos ordenados) y imprime un resumen por partido.
Reglas: cada pata de equipo/partido (goles, córners, tarjetas*, tiros al arco, remates, fueras, saques de meta, faltas; sin 1T/2T) con cuota
1,30–1,55 (preferida 1,35–1,50), familias (mercados) distintas, las tres con «cumple» (≥ 7 de 10 en ambos equipos; n mínimo 7).
*tarjetas: la ficha solo trae amarillas (Betano cuenta puntos).
"""
import csv, itertools, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import bb_catalogo as BC
import bb_conjunto as CJ
import lineas_io as LI

FAM = {'goles', 'corners', 'tarjetas', 'al_arco', 'remates', 'fueras', 'saques_meta', 'faltas'}


def serie(e, team, mer, amb, lin, lado, n=10):
    """Aciertos y partidos válidos de un equipo (últimos n) para una pata."""
    r = CJ.conjunto(e, [(mer, amb, lin, 'mas' if lado == 'Más' else 'menos')], n)
    return r[team]


def h2h(e, mer, amb, lin, lado):
    H = (e['ficha'].get('h2h') or [])
    k = CJ.KEY.get(mer)
    hit = tot = 0
    for m in H:
        st = m.get('stats') or {}
        p = st.get(k)
        if not p or p[0] is None or p[1] is None:
            continue
        # en h2h «local/visitante» del partido pasado puede estar invertido: solo se usa total
        if amb != 'total':
            continue
        v = p[0] + p[1]
        tot += 1
        hit += (v > float(lin)) if lado == 'Más' else (v < float(lin))
    return hit, tot


def main():
    a = sys.argv[1:]
    jornada, cat_rel = a[0], a[1]
    claves = [x for i, x in enumerate(a[2:], 2) if not x.startswith('--') and not a[i - 1].startswith('--')]
    g = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    pmin, pmax, top = g('--min', 2.6), g('--max', 3.5), g('--top', 6)
    minx = g('--minx', 7)   # 7 = «cumple» estricto; 6 o 5 = pool relajado (la pata lleva `cumple` real y `x_min`); el trío se ordena igual por conjunto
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
        patas = []
        for s in sels:
            x = s['sel']
            if x['mercado'] not in FAM or x.get('ambito') not in ('total', 'local', 'visitante'):
                continue
            if not (1.30 <= s['precio'] <= 1.55):
                continue
            lin = float(x['linea'])
            lado = x['lado']
            lado = 'Más' if lado.lower().startswith('m') and 'menos' not in lado.lower() else 'Menos'
            a_l, n_l = serie(e, 'local', x['mercado'], x['ambito'], lin, lado)
            a_v, n_v = serie(e, 'visitante', x['mercado'], x['ambito'], lin, lado)
            cumple = n_l >= 7 and n_v >= 7 and a_l >= 7 and a_v >= 7
            ok = n_l >= 7 and n_v >= 7 and a_l >= minx and a_v >= minx
            row = L.get((x['mercado'], x['ambito'], round(lin, 2), lado)) or {}
            hh = h2h(e, x['mercado'], x['ambito'], lin, lado)
            patas.append(dict(id=s['id'], mercado=x['mercado'], ambito=x['ambito'], linea=lin, lado=lado, precio=s['precio'], x_local=(a_l, n_l), x_visit=(a_v, n_v),
                              cumple=cumple, ok=ok, directos=hh, esperado=row.get('esperado'), colchon=row.get('colchon'), p_modelo=row.get('p_modelo'), alerta=row.get('alerta_modelo'),
                              nombre=s['nombre']))
        vistos, buenas = set(), []
        for p in patas:
            k = (p['mercado'], p['ambito'], p['linea'], p['lado'])
            if p['ok'] and k not in vistos:
                vistos.add(k)
                buenas.append(p)
        trios = []
        for t in itertools.combinations(buenas, 3):
            if len({p['mercado'] for p in t}) < 3:
                continue
            prod = t[0]['precio'] * t[1]['precio'] * t[2]['precio']
            if not (pmin <= prod <= pmax):
                continue
            cj = CJ.conjunto(e, [(p['mercado'], p['ambito'], p['linea'], 'mas' if p['lado'] == 'Más' else 'menos') for p in t])
            pm = 1.0
            for p in t:
                try:
                    pm *= float(p['p_modelo'])
                except Exception:
                    pm = None
                    break
            trios.append(dict(patas=[{k: v for k, v in p.items()} for p in t], producto=round(prod, 2), conjunto=cj, suma=cj['local'][0] + cj['visitante'][0],
                              minimo=min(cj['local'][0], cj['visitante'][0]), p_modelo=round(pm, 3) if pm else None))
        trios.sort(key=lambda z: (-sum(p['cumple'] for p in z['patas']), -z['minimo'], -z['suma'], -(z['p_modelo'] or 0)))
        json.dump(dict(partido=nombre, hora=cat[clave]['start'], leida=cat[clave]['leida'], n_patas_cumple=len(buenas), pool=buenas, trios=trios[:150]), open(os.path.join(jornada, 'bb', f'cand3_{clave}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(f"\n## {nombre} · patas con cumple 1,30–1,55: {len(buenas)} · tríos {len(trios)}")
        for z in trios[:top]:
            print(f"  prod {z['producto']} · conjunto {z['conjunto']['local']}/{z['conjunto']['visitante']} · p {z['p_modelo']} · " + ' + '.join(
                f"{p['mercado']}:{p['ambito']} {p['lado']} {p['linea']:g} @{p['precio']}({p['x_local'][0]}/{p['x_local'][1]},{p['x_visit'][0]}/{p['x_visit'][1]})" for p in z['patas']))


if __name__ == '__main__':
    main()
