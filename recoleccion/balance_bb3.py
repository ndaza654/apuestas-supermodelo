#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Balance de los combos de UN SOLO PARTIDO con cuota total ≥ 3 que armó Claude (pedido del usuario, 4-dic-2026 10:40).
Uso: python3 recoleccion/balance_bb3.py            → registro/balance_bb3.json (+ resumen en pantalla)

Es «una BB Boost sin condiciones»: la única condición es que la cuota total llegue a 3. Junta tres fuentes y las deja marcadas:
  · «bb»       combos de `jornadas/*/bb/bb_boost_resumen.json` (19-nov → hoy; precio REAL de Betano `precio_bb` si se leyó; si no, el producto de cuotas, que
               pesa de más: se marca `precio_tipo = producto` y NO entra en la plata);
  · «manual»   «Bet Builder» y «combinada mismo partido» de `registro/sugerencias.csv` con cuota ≥ 3 (9 → 16-nov, antes de leer el precio real: la cuota es la
               estimada/producto, la plata es optimista; también va marcada);
  · «mision»   «Misión 1 · Bet Builder» (Arma tu apuesta) con cuota ≥ 3.
Plata con stake plano de 1 u por combo: SIN boost = cuota si se dio; CON boost solo los de BB Boost que cumplían (precio real ≥ 5,00 y cada pata ≥ 1,50: pago = precio + 0,25·(precio−1)).
Se cuenta por COMBO y por PARTIDO (el principal: `tipo` principal; si no hay, el primero). Intervalos: Wilson para el acierto y bootstrap para el ROI.
Muestra pequeña: una pista, no una ley. La cuota del 9–16 nov y las misiones no son precio real de cupón."""
import csv, glob, json, math, os, random, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import balance_bb as B   # familia / lado / propio / es_principal

MIN_CUOTA = 3.0
MIN_CUOTA27 = 2.5   # formato «cuota27» (desde el 4-dic): combo de un partido, 3 patas de 1,35–1,50, ~2,5–3,2, SIN boost; se mide aparte
BOOST = 0.25


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 3), round(min(1, c + h), 3)]


def boot_roi(pagos, n_boot=4000, seed=7):
    """pagos: lista de retornos por 1 u (0 si perdió). IC 95 % del ROI por bootstrap."""
    if not pagos:
        return None
    r = random.Random(seed)
    n = len(pagos)
    v = sorted(sum(r.choice(pagos) for _ in range(n)) / n - 1 for _ in range(n_boot))
    return [round(v[int(0.025 * n_boot)], 3), round(v[int(0.975 * n_boot)], 3)]


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def cargar():
    C = []
    # 1) BB de los bb_boost_resumen.json
    for f in sorted(glob.glob(os.path.join(RAIZ, 'jornadas', '*', 'bb', 'bb_boost_resumen.json'))):
        j = f.split(os.sep)[-3]
        d = json.load(open(f, encoding='utf8'))
        for slug, m in d.items():
            if not isinstance(m, dict) or not m.get('combos'):
                continue
            if (m.get('veredicto') or '').upper().startswith('NO ELEGIDO'):
                continue   # partido que Claude descartó a propósito (igual que balance_bb.py)
            if m.get('formato') in ('mini2', 'bbboost_offline'):
                continue   # mini BB de 2 patas (10-dic-2026): medida aparte, todavía sin script
            es27 = m.get('formato') == 'cuota27'
            cs = [c for c in m['combos'] if not B.propio(c)]
            pri = [c for c in cs if B.es_principal(c)]
            if not pri:
                pri = [c for c in cs if re.search(r'principal|elegida|final|^a\b|^a ·|mejor', (c.get('tag') or '').lower())
                       and 'no elegida' not in (c.get('tag') or '').lower() and 'no recomendada' not in (c.get('tag') or '').lower()]
            if not pri and cs:
                pri = cs[:1]
            for c in cs:
                real = c.get('precio_bb')
                prod = c.get('precio_producto')
                cuota = real or prod
                if cuota is None or cuota < (MIN_CUOTA27 if es27 else MIN_CUOTA) - 1e-9:
                    continue
                cq = c.get('cuotas_cupon') or []
                pr = c.get('patas_real') or []
                pat = []
                for i, t in enumerate(c['patas']):
                    r = pr[i] if i < len(pr) else None
                    cl = (cq or c.get('cuotas_catalogo') or [])
                    pat.append({'t': t, 'fam': B.familia(t), 'lado': B.lado(t), 'ok': (r[0] if r else None), 'real': (r[1] if r and len(r) > 1 else ''),
                                'cuota': cl[i] if i < len(cl) else None})
                elegible = bool(real) and real >= 5.0 - 1e-9 and bool(cq) and all(x >= 1.5 - 1e-9 for x in cq)
                C.append({'fuente': 'cuota27' if es27 else 'bb', 'j': j, 'partido': slug, 'principal': c is pri[0] if pri else False, 'n': len(c['patas']), 'cuota': cuota,
                          'precio_tipo': 'real' if real else 'producto', 'boost': False if es27 else elegible, 'res': c.get('resultado'), 'p': c.get('p_prudente') or c.get('p_modelo'),
                          'patas': pat, 'ok': sum(1 for p in pat if p['ok'] is True), 'fal': sum(1 for p in pat if p['ok'] is False), 'tag': c.get('tag') or c.get('tipo') or ''})
    # 2) manuales y misiones de sugerencias.csv
    vistos_p = {}
    for r in csv.DictReader(B_open('registro/sugerencias.csv'), delimiter=';'):
        t = r['tipo']
        fuente = r['fuente']
        if t in ('Bet Builder', 'combinada mismo partido') or t.startswith('Misión 1 · Bet Builder'):
            c = num(r['cuota'])
            if c is None or c < MIN_CUOTA - 1e-9 or r['resultado'] not in ('cumplió', 'falló'):
                continue
            if t == 'combinada mismo partido' and fuente.startswith('jornadas/') and 'sugerencias.json' in fuente:
                continue   # sugerencia automática del pipeline (≤ 2 patas): no es el combo que armó Claude a petición
            n = int(r['n_patas'] or 0)
            if n <= 1 and 'combo de 3 patas' in (r['patas_que_fallaron'] or ''):
                n = 3
            k = (r['fecha_entrega'], r['partidos'].split(' · ')[0])
            es_m = t.startswith('Misión')
            C.append({'fuente': 'mision' if es_m else 'manual', 'j': r['fecha_entrega'], 'partido': r['partidos'], 'principal': k not in vistos_p, 'n': n, 'cuota': c,
                      'precio_tipo': 'estimada', 'boost': False, 'res': r['resultado'], 'p': num(r['p_estimada']), 'patas': [], 'ok': None,
                      'fal': (len([x for x in (r['patas_que_fallaron'] or '').split(' | ') if x.strip()]) if r['resultado'] == 'falló' else 0), 'tag': t})
            vistos_p.setdefault(k, 1)
    return C


def B_open(rel):
    return open(os.path.join(RAIZ, rel), encoding='utf-8-sig', newline='')


def pago(c, boost):
    if c['res'] != 'cumplió':
        return 0.0
    if boost and c['boost']:
        return c['cuota'] + BOOST * (c['cuota'] - 1)
    return c['cuota']


def resumen(lst, con_plata=lambda c: c['precio_tipo'] == 'real'):
    n = len(lst)
    g = sum(1 for c in lst if c['res'] == 'cumplió')
    pl = [c for c in lst if con_plata(c)]
    sin = [pago(c, False) for c in pl]
    con = [pago(c, True) for c in pl]
    imp = [1 / c['cuota'] for c in lst]
    ps = [c['p'] for c in lst if c['p'] is not None]
    return {'n': n, 'ganados': g, 'acierto': round(g / n, 3) if n else None, 'ic95': wilson(g, n),
            'acierto_que_dice_el_precio': round(sum(imp) / n, 3) if n else None, 'cuota_media': round(sum(c['cuota'] for c in lst) / n, 2) if n else None,
            'p_media_de_Claude': round(sum(ps) / len(ps), 3) if ps else None,
            'con_plata': len(pl), 'roi_sin_boost': round(sum(sin) / len(sin) - 1, 3) if sin else None, 'ic95_roi_sin_boost': boot_roi(sin),
            'roi_con_boost': round(sum(con) / len(con) - 1, 3) if con else None, 'ic95_roi_con_boost': boot_roi(con)}


def main():
    C0 = cargar()
    C27 = [c for c in C0 if c['fuente'] == 'cuota27']
    C = [c for c in C0 if c['fuente'] != 'cuota27' and c['res'] in ('cumplió', 'falló')]
    P = [c for c in C if c['principal']]
    banda = lambda c: '3,0–4,9' if c['cuota'] < 5 else '5,0–5,9' if c['cuota'] < 6 else '6,0–6,9' if c['cuota'] < 7 else '7,0+'
    A = {'combos': resumen(C), 'partidos_principal': resumen(P)}
    A['por_fuente_combos'] = {f: resumen([c for c in C if c['fuente'] == f]) for f in ('bb', 'manual', 'mision')}
    A['por_fuente_partidos'] = {f: resumen([c for c in P if c['fuente'] == f]) for f in ('bb', 'manual', 'mision')}
    A['bb_solo_precio_real'] = resumen([c for c in P if c['fuente'] == 'bb' and c['precio_tipo'] == 'real'])
    A['por_banda_de_cuota_partidos'] = {b: resumen([c for c in P if banda(c) == b]) for b in ('3,0–4,9', '5,0–5,9', '6,0–6,9', '7,0+') if any(banda(c) == b for c in P)}
    A['por_patas_partidos'] = {str(n): resumen([c for c in P if c['n'] == n]) for n in sorted({c['n'] for c in P})}
    per = lambda c: 'ant. al 19-nov (manual, cuota estimada)' if c['j'] < '2026-11-19' else ('19–23 nov' if c['j'] <= '2026-11-23' else '24–30 nov' if c['j'] <= '2026-11-30' else '1–3 dic')
    A['por_periodo_partidos'] = {p: resumen([c for c in P if per(c) == p]) for p in ('ant. al 19-nov (manual, cuota estimada)', '19–23 nov', '24–30 nov', '1–3 dic') if any(per(c) == p for c in P)}
    # perdidos y patas (solo BB con patas calificadas)
    bbp = [c for c in P if c['fuente'] == 'bb']
    perd = [c for c in bbp if c['res'] == 'falló']
    A['bb_perdidos'] = {'n': len(perd), 'una_pata': sum(1 for c in perd if c['fal'] == 1), 'dos_patas': sum(1 for c in perd if c['fal'] == 2), 'tres_mas': sum(1 for c in perd if c['fal'] >= 3)}
    pt = {}
    for c in bbp:
        for x in c['patas']:
            if x['ok'] is None:
                continue
            for k in (x['fam'] + ' · ' + x['lado'], x['fam']):
                a = pt.setdefault(k, [0, 0])
                a[1] += 1
                a[0] += 1 if x['ok'] else 0
    A['bb_patas'] = {k: {'ok': v[0], 'n': v[1], 'acierto': round(v[0] / v[1], 3)} for k, v in sorted(pt.items(), key=lambda kv: -kv[1][1])}
    A['bb_patas_total'] = {'ok': sum(v[0] for k, v in pt.items() if ' · ' not in k), 'n': sum(v[1] for k, v in pt.items() if ' · ' not in k)}
    pc = [x['cuota'] for c in bbp for x in c['patas'] if x['ok'] is not None and x['cuota']]
    A['bb_patas_total']['acierto'] = round(A['bb_patas_total']['ok'] / A['bb_patas_total']['n'], 3)
    A['bb_patas_total']['que_dice_el_precio_de_cada_pata'] = round(sum(1 / x for x in pc) / len(pc), 3) if pc else None
    # si se hubiera jugado solo lo que traía las patas «sólidas»: ≥ 2 de 3 patas dadas es el resultado; aquí se ve la distribución de patas dadas
    A['bb_distribucion_patas_dadas'] = {}
    for c in bbp:
        k = f"{c['ok']} de {c['n']}"
        A['bb_distribucion_patas_dadas'][k] = A['bb_distribucion_patas_dadas'].get(k, 0) + 1
    P27 = [c for c in C27 if c['principal']]
    A['cuota27'] = {'min_cuota': MIN_CUOTA27, 'nota': 'Formato «cuota ~2,7 sin boost» (desde el 4-dic-2026): precio = producto de cuotas (estimado, el real suele ser menor); todavía sin partidos calificados.',
                    'combos_registrados': len(C27), 'partidos_registrados': len(P27), 'calificados': resumen([c for c in P27 if c['res'] in ('cumplió', 'falló')], con_plata=lambda c: True) if any(c['res'] in ('cumplió', 'falló') for c in P27) else None}
    out = {'min_cuota': MIN_CUOTA, 'boost': BOOST, 'n_combos': len(C), 'n_partidos': len(P), 'agregados': A,
           'nota': 'Stake plano 1 u. Plata solo con precio real de cupón (bb con precio_bb); los de 9–16 nov y misiones traen cuota estimada y NO entran en la plata. Muestra pequeña.',
           'combos': [{k: v for k, v in c.items() if k != 'patas'} for c in C]}
    json.dump(out, open(os.path.join(RAIZ, 'registro', 'balance_bb3.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for k in ('combos', 'partidos_principal', 'bb_solo_precio_real'):
        print(k, json.dumps(A[k], ensure_ascii=False))
    for g in ('por_fuente_partidos', 'por_banda_de_cuota_partidos', 'por_patas_partidos', 'por_periodo_partidos'):
        print(g)
        for k, v in A[g].items():
            print('  ', k, json.dumps(v, ensure_ascii=False))
    print('perdidos bb', A['bb_perdidos'], '| patas', A['bb_patas_total'], '| dist', A['bb_distribucion_patas_dadas'])


if __name__ == '__main__':
    main()
