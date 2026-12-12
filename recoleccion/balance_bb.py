#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Balance de los BB Boost enviados (regla del usuario, 4-dic-2026): `python3 recoleccion/balance_bb.py` → registro/balance_bb.json

Lee TODOS los `jornadas/*/bb/bb_boost_resumen.json` (combos con `patas_real` ya calificadas por calificar_bb.py) y arma lo que muestra el dashboard
(página «Balance BB Boost»): un combo PRINCIPAL por partido (las alternativas/variantes no cuentan como acierto: se cuenta por partido),
cada pata clasificada por familia y lado, cuántas patas fallaron en los que se perdieron, y el balance de plata con un stake plano.
Reglas: principal = `tipo` que empieza por «principal»; si no hay, la etiqueta con PRINCIPAL/ELEGIDA/FINAL/«A»/«mejor»; si no, el primer combo
(se declara en `como`). Quedan FUERA de la plata: partidos sin combos, el que no cumplía el precio (< 5,00), los cupones propios del usuario y las misiones.
Precio: real de Betano (`precio_bb`); si falta, NO se inventa (el producto de cuotas es mayor que el precio real): ese partido cuenta en acierto pero no en plata.
Pago con boost: stake·precio + 0,25·stake·(precio−1) (el +25 % se supone; algún cupón trajo +50 % o boost apagado: leer el cupón).
"""
import glob, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOST = 0.25


def familia(t):
    s = t.lower()
    pares = [('tiros al arco', 'Tiros al arco'), ('tiros a puerta', 'Tiros al arco'), ('remates', 'Remates'), ('saques de meta', 'Saques de meta'), ('fueras de', 'Fueras de juego'),
             ('córners', 'Córners'), ('corners', 'Córners'), ('tarjeta', 'Tarjetas'), ('faltas', 'Faltas'), ('goles', 'Goles'), ('total de goles', 'Goles'),
             ('ambos', 'Ambos marcan'), ('atajadas', 'Atajadas'), ('anota', 'Jugador (anota/asiste)'), ('asiste', 'Jugador (anota/asiste)'), ('o empate', 'Resultado / doble op.'),
             ('gana ', 'Resultado / doble op.'), ('empate', 'Resultado / doble op.')]
    for k, v in pares:
        if k in s:
            return v
    if re.search(r'tiros al arco|remates', s):
        return 'Remates'
    return 'Otro'


def lado(t):
    s = t.lower()
    if re.search(r'\bmenos\b|anotan no|marcan: no|anotan: no', s) or s.endswith(' no'):
        return 'Menos'
    if re.search(r'\bm[aá]s\b|\+', s):
        return 'Más'
    if 'o empate' in s or 'gana' in s or s.startswith('ambos') or 'total de goles' in s:
        return 'Otro'
    return 'Otro'


def ambito(t):
    s = t.lower()
    if re.search(r'1\.er|2\.º|1t|2t|descanso|tiempo', s):
        return 'por tiempo'
    if re.search(r'totales?\b|total\b', s) or re.match(r'^(goles|córners|corners|tarjetas|remates|faltas|tiros al arco)\s+(m[aá]s|menos)\b', s) or re.match(r'^(saques de meta|fueras de lugar)', s):
        return 'total'
    return 'equipo'


def es_principal(c):
    tp = (c.get('tipo') or '').strip().lower()
    return tp.startswith('principal')


def propio(c):
    tp = (c.get('tipo') or '').lower()
    return 'cupón propio' in tp or 'cupon propio' in tp or 'misión' in tp or tp.startswith('descartado')


def pata_ok(pr):
    return pr[0] if pr else None


def main():
    partidos = []
    for f in sorted(glob.glob(os.path.join(RAIZ, 'jornadas', '*', 'bb', 'bb_boost_resumen.json'))):
        j = f.split(os.sep)[-3]
        d = json.load(open(f, encoding='utf8'))
        for slug, m in d.items():
            if not isinstance(m, dict) or not m.get('combos') or m.get('formato') in ('cuota27', 'mini2', 'bbboost_offline'):
                continue   # «cuota27» = combo de un partido de ~2,7 sin boost (balance_bb3.py), no es BB Boost
            cs = [c for c in m['combos'] if not propio(c)]
            if not cs:
                continue
            pri = [c for c in cs if es_principal(c)]
            como = 'tipo principal'
            if not pri:
                pri = [c for c in cs if re.search(r'principal|elegida|final|^a\b|^a ·|mejor', (c.get('tag') or '').lower()) and 'no elegida' not in (c.get('tag') or '').lower() and 'no recomendada' not in (c.get('tag') or '').lower()]
                como = 'etiqueta'
            if not pri:
                pri = cs[:1]
                como = 'primer combo'
            c = pri[0]
            pr_real = c.get('precio_bb')
            pat = []
            for i, t in enumerate(c['patas']):
                r = (c.get('patas_real') or [None] * 99)[i] if c.get('patas_real') and i < len(c['patas_real']) else None
                pat.append({'t': t, 'fam': familia(t), 'lado': lado(t), 'amb': ambito(t), 'ok': pata_ok(r), 'real': (r[1] if r and len(r) > 1 else ''),
                            'cuota': (c.get('cuotas_cupon') or c.get('cuotas_catalogo') or [None] * 99)[i] if i < len(c.get('cuotas_cupon') or c.get('cuotas_catalogo') or []) else None})
            oks = [p['ok'] for p in pat]
            n = len(pat)
            nok = sum(1 for o in oks if o is True)
            nfal = sum(1 for o in oks if o is False)
            res = c.get('resultado')
            cq = c.get('cuotas_cupon') or []
            ver = (m.get('veredicto') or '')
            # regla corregida el 30-nov: pata ≥ 1,50 y total ≥ 5,00 (el campo `cumple` de los primeros días usaba > 1,50 y > 5,05)
            elegible = (pr_real is None or (pr_real >= 5.0 - 1e-9 and all(x >= 1.5 - 1e-9 for x in cq))) and not ver.upper().startswith('NO ELEGIDO')
            rec = not re.search(r'no recomend|no se puede confirmar|sin poder decir', ver, re.I) and not re.search(r'no recomend', (c.get('tag') or ''), re.I)
            partidos.append({'j': j, 'slug': slug, 'tag': c.get('tag', ''), 'como': como, 'n_combos': len(m['combos']), 'precio': pr_real, 'res': res, 'jugada': c.get('jugada'),
                             'patas': pat, 'n': n, 'ok': nok, 'fal': nfal, 'p_prud': c.get('p_prudente'), 'p_mod': c.get('p_modelo'), 'eq': c.get('p_equilibrio_boost'),
                             'elegible': elegible, 'rec': rec, 'nota': (m.get('veredicto') or '')[:80],
                             'alt': [{'tag': a.get('tag', ''), 'res': a.get('resultado'), 'precio': a.get('precio_bb')} for a in cs if a is not c]})
    # agregados
    val = [p for p in partidos if p['res'] in ('cumplió', 'falló') and p['elegible']]
    con_precio = [p for p in val if p['precio']]

    def pago(p, stake=1.0, boost=BOOST):
        return stake * p['precio'] + boost * stake * (p['precio'] - 1) if p['res'] == 'cumplió' else 0.0

    def resumen(lst):
        g = sum(1 for p in lst if p['res'] == 'cumplió')
        cp = [p for p in lst if p['precio']]
        inv = len(cp)
        ret = sum(pago(p) for p in cp)
        return {'partidos': len(lst), 'ganados': g, 'acierto': round(g / len(lst), 3) if lst else None, 'con_precio': inv,
                'retorno_por_unidad': round(ret / inv, 3) if inv else None, 'roi': round(ret / inv - 1, 3) if inv else None}
    A = {'todos': resumen(val)}
    # por día
    dias = {}
    for p in val:
        dias.setdefault(p['j'], []).append(p)
    A['por_dia'] = {j: resumen(l) for j, l in sorted(dias.items())}
    # por nº de patas
    A['por_patas'] = {}
    for n in sorted({p['n'] for p in val}):
        A['por_patas'][str(n)] = resumen([p for p in val if p['n'] == n])
    # por banda de precio
    def banda(p):
        v = p['precio']
        return None if not v else ('5,0–5,4' if v < 5.5 else '5,5–5,9' if v < 6 else '6,0+')
    A['por_precio'] = {}
    for b in ['5,0–5,4', '5,5–5,9', '6,0+']:
        l = [p for p in val if banda(p) == b]
        if l:
            A['por_precio'][b] = resumen(l)
    # patas
    pt = {}
    for p in val:
        for x in p['patas']:
            if x['ok'] is None:
                continue
            for k in (x['fam'] + ' · ' + x['lado'], x['fam']):
                a = pt.setdefault(k, [0, 0])
                a[1] += 1
                a[0] += 1 if x['ok'] else 0
    A['patas'] = {k: {'ok': v[0], 'n': v[1], 'acierto': round(v[0] / v[1], 3)} for k, v in sorted(pt.items(), key=lambda kv: -kv[1][1])}
    A['patas_total'] = {'ok': sum(v[0] for k, v in pt.items() if ' · ' not in k), 'n': sum(v[1] for k, v in pt.items() if ' · ' not in k)}
    # perdidos: cuántas patas fallaron y cuál
    perd = [p for p in val if p['res'] == 'falló']
    A['perdidos'] = {'n': len(perd), 'una_pata': sum(1 for p in perd if p['fal'] == 1), 'dos_patas': sum(1 for p in perd if p['fal'] == 2), 'tres_mas': sum(1 for p in perd if p['fal'] >= 3)}
    fp = {}
    for p in perd:
        if p['fal'] == 1:
            x = [y for y in p['patas'] if y['ok'] is False][0]
            fp[x['fam']] = fp.get(x['fam'], 0) + 1
    A['perdidos']['familia_de_la_unica_pata'] = dict(sorted(fp.items(), key=lambda kv: -kv[1]))
    # calibración
    cal = [p for p in val if p['p_prud'] is not None]
    A['calibracion'] = {'n': len(cal), 'p_prudente_media': round(sum(p['p_prud'] for p in cal) / len(cal), 3) if cal else None,
                        'ganados': sum(1 for p in cal if p['res'] == 'cumplió'), 'acierto': round(sum(1 for p in cal if p['res'] == 'cumplió') / len(cal), 3) if cal else None,
                        'p_equilibrio_media': round(sum(p['eq'] for p in cal if p['eq']) / max(1, sum(1 for p in cal if p['eq'])), 3)}
    # recomendados vs no recomendados (la propia etiqueta de Claude)
    A['recomendados'] = resumen([p for p in val if p['rec']])
    A['no_recomendados'] = resumen([p for p in val if not p['rec']])
    # jugadas por el usuario
    jug = [p for p in val if p['jugada']]
    A['jugadas'] = resumen(jug)
    # variantes
    allc = [c for p in partidos for c in [{'res': p['res']}] + [{'res': a['res']} for a in p['alt']]]
    A['todas_las_variantes'] = {'combos': len(allc), 'ganados': sum(1 for c in allc if c['res'] == 'cumplió')}
    # plata con stake plano (por defecto 10.000), días acumulados
    out = {'generado': 'ver git', 'boost': BOOST, 'nota': 'Un combo principal por partido; precio real de Betano cuando se leyó; el +25 % del boost se supone. Muestra pequeña: una pista, no una ley.',
           'fuera': [{'j': p['j'], 'slug': p['slug'], 'motivo': 'no cumplía el precio (< 5,00) o sin resultado', 'res': p['res']} for p in partidos if p not in val], 'agregados': A, 'partidos': partidos}
    json.dump(out, open(os.path.join(RAIZ, 'registro', 'balance_bb.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    # historial de mediciones (para ver cómo evoluciona: una fila por corrida con cambios; pedido del usuario 4-dic)
    import csv, datetime
    hp = os.path.join(RAIZ, 'registro', 'balance_bb_historial.csv')
    ult = max((p['j'] for p in val), default='')
    t0 = A['todos']
    fila = [ult, t0['partidos'], t0['ganados'], t0['acierto'], t0['roi'], A['patas_total']['ok'], A['patas_total']['n'], A['perdidos']['una_pata'], A['perdidos']['n']]
    prev = list(csv.reader(open(hp, encoding='utf-8'), delimiter=';')) if os.path.exists(hp) else [['hasta_jornada', 'partidos', 'ganados', 'acierto', 'roi_con_boost', 'patas_ok', 'patas_n', 'perdidos_una_pata', 'perdidos']]
    prev = [r for r in prev if r and r[0] != ult] 
    prev.append([str(x) for x in fila])
    prev = [prev[0]] + sorted(prev[1:])
    with open(hp, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh, delimiter=';', lineterminator='\n').writerows(prev)
    t = A['todos']
    print(f"partidos {t['partidos']} · ganados {t['ganados']} ({t['acierto']:.0%}) · con precio {t['con_precio']} · ROI {t['roi']:+.1%} (boost {BOOST:.0%})")
    print('recomendados:', A['recomendados']); print('no recomendados:', A['no_recomendados']); print('jugadas:', A['jugadas'])
    print('perdidos:', A['perdidos'])
    print('calibración:', A['calibracion'])
    for k, v in list(A['por_patas'].items()):
        print('patas', k, v)
    for k, v in A['por_precio'].items():
        print('precio', k, v)
    for k, v in list(A['patas'].items())[:30]:
        print(f"{k:42s} {v['ok']}/{v['n']} {v['acierto']:.0%}")
    print('fuera:', out['fuera'])
    print('variantes:', A['todas_las_variantes'])


if __name__ == '__main__':
    main()
