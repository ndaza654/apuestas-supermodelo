# -*- coding: utf-8 -*-
"""Ficha completa de cada combo BB Boost (regla del usuario, 5-dic-2026 19:07: «todos esos datos siempre tienen que ir»).

    python3 recoleccion/bb_ficha.py validar  jornadas/AAAA-MM-DD            # lista lo que falta o no cuadra; sale con 1 si hay problemas
    python3 recoleccion/bb_ficha.py completar jornadas/AAAA-MM-DD [--catalogo bb/catalogo_HHMM.json] [--modelo]
          # completa lo DERIVABLE (producto de cuotas, pago con boost, EV con y sin boost, equilibrio, «cumple») y, con --modelo,
          # corre el modelo sobre los `ids` de cada combo (p_modelo, p_stress, p_patas, p_prudente)

Campos obligatorios de un combo «bb_boost» (los que pinta la página BB Boost del dashboard):
  patas, ids, cuotas_catalogo, cuotas_cupon, producto_cupon, precio_bb (precio REAL del cupón), p_modelo, p_prudente, p_stress, p_patas,
  solidez_patas, solidez, pago_boost, ev_sin_boost, ev_con_boost, p_equilibrio_boost, cumple (true/false según precio ≥ 5,00 y cada pata ≥ 1,50),
  boost_pct, tipo, nota, y x_de_10 o conjunto.
Combos «cuota27» (sin boost): patas, cuotas_cupon o cuotas_catalogo, precio_bb o precio_producto, p_modelo, p_prudente.
Desde el 9-dic el `conjunto` («X de 10 conjunto», `bb_conjunto.py`) es obligatorio y debe ir también en la respuesta al usuario.
Si el modelo no calcula alguna pata (p. ej. la línea de faltas del partido), el combo lleva `"sin_modelo": "<motivo>"` y las p pueden ir vacías: se declara, no se omite en silencio.
No se rellena a ojo: lo que no se puede derivar ni calcular (solidez, x de 10) debe escribirlo quien arma el combo."""
import json, math, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BB = ['patas', 'ids', 'cuotas_catalogo', 'cuotas_cupon', 'producto_cupon', 'precio_bb', 'p_modelo', 'p_prudente', 'p_stress', 'p_patas',
      'solidez_patas', 'solidez', 'pago_boost', 'ev_sin_boost', 'ev_con_boost', 'p_equilibrio_boost', 'cumple', 'boost_pct', 'tipo', 'nota']
C27 = ['patas', 'p_modelo', 'p_prudente']
DESDE = '2026-12-05'   # las jornadas anteriores se guardaron sin este formato y no se tocan


def _lista(c, k):
    v = c.get(k)
    return v if isinstance(v, list) else None


def problemas(c, fmt):
    """→ lista de textos con lo que falta o no cuadra en un combo."""
    P = []
    if fmt in ('cuota27', 'mini2', 'bbboost_offline'):   # bbboost_offline = BB Boost armado solo con el Dash, sin precio real (producto = techo); mini2 = mini BB de 2 patas sin boost (10-dic-2026 tarde)
        for k in C27:
            if c.get(k) in (None, '', []) and not (k.startswith('p_') and c.get('sin_modelo')):
                P.append(f'falta {k}' + ' (o declarar `sin_modelo` con el motivo)')
        if not (c.get('cuotas_cupon') or c.get('cuotas_catalogo')):
            P.append('falta cuotas_cupon/cuotas_catalogo')
        if c.get('precio_bb') in (None, '') and c.get('precio_producto') in (None, ''):
            P.append('falta precio_bb/precio_producto')
        return P
    for k in BB:
        if c.get(k) in (None, '') or c.get(k) == []:
            P.append(f'falta {k}')
    if not (c.get('x_de_10') or c.get('conjunto')):
        P.append('falta x_de_10/conjunto')
    if P:
        return P
    n = len(c['patas'])
    for k in ('ids', 'cuotas_catalogo', 'cuotas_cupon', 'p_patas', 'solidez_patas'):
        if len(c[k]) != n:
            P.append(f'{k} tiene {len(c[k])} elementos y hay {n} patas')
    if not isinstance(c['cumple'], bool):
        P.append('cumple no es true/false')
    else:
        esperado = c['precio_bb'] >= 5.0 and min(c['cuotas_cupon']) >= 1.5
        if c['cumple'] != esperado:
            P.append(f"cumple={c['cumple']} pero precio {c['precio_bb']} y pata mínima {min(c['cuotas_cupon'])} dan {esperado}")
    prod = math.prod(c['cuotas_cupon'])
    if abs(prod - c['producto_cupon']) > 0.06:
        P.append(f"producto_cupon {c['producto_cupon']} ≠ producto de cuotas_cupon {prod:.2f}")
    pago = 1 + (1 + c['boost_pct'] / 100) * (c['precio_bb'] - 1)
    if abs(pago - c['pago_boost']) > 0.02:
        P.append(f"pago_boost {c['pago_boost']} ≠ {pago:.2f}")
    if abs(c['p_prudente'] * pago - 1 - c['ev_con_boost']) > 0.01:
        P.append('ev_con_boost no cuadra con p_prudente × pago − 1')
    if abs(c['p_prudente'] * c['precio_bb'] - 1 - c['ev_sin_boost']) > 0.01:
        P.append('ev_sin_boost no cuadra con p_prudente × precio − 1')
    if abs(1 / pago - c['p_equilibrio_boost']) > 0.002:
        P.append('p_equilibrio_boost ≠ 1/pago_boost')
    return P


def validar_jornada(jor):
    ruta = os.path.join(jor, 'bb', 'bb_boost_resumen.json')
    if not os.path.exists(ruta):
        return {}
    d = json.load(open(ruta, encoding='utf-8'))
    out = {}
    for k, m in d.items():
        if not isinstance(m, dict) or 'combos' not in m:
            continue
        fmt = m.get('formato', 'bb_boost')
        for i, c in enumerate(m['combos']):
            p = problemas(c, fmt)
            # regla del usuario 9-dic-2026: «X de 10 conjunto» obligatorio en TODO Bet Builder (desde la jornada del 9-dic)
            if os.path.basename(jor.rstrip('/')) >= '2026-12-09' and not re.search(r'\d+ de \d+', str(c.get('conjunto') or '')):
                p = list(p) + ['falta conjunto («X de 10 conjunto»: Local N de M · Visitante N de M juntos; bb_conjunto.py)']
            if p:
                out[f"{k} · combo {i + 1} ({c.get('tipo', '?')})"] = p
    return out


def derivar(c):
    """Completa lo que se calcula con aritmética a partir del precio real y las cuotas del cupón."""
    cc = c.get('cuotas_cupon') or c.get('cuotas_catalogo')
    if not cc or not c.get('precio_bb'):
        return c
    c.setdefault('cuotas_cupon', cc)
    c['producto_cupon'] = round(math.prod(cc), 2)
    c.setdefault('precio_producto', c['producto_cupon'])
    c.setdefault('boost_pct', 25)
    c['pago_boost'] = round(1 + (1 + c['boost_pct'] / 100) * (c['precio_bb'] - 1), 2)
    c['p_equilibrio_boost'] = round(1 / c['pago_boost'], 4)
    if c.get('p_modelo') is not None:
        c['p_prudente'] = round(min(c['p_modelo'], 0.95 / c['precio_bb']), 3)
        c['ev_sin_boost'] = round(c['p_prudente'] * c['precio_bb'] - 1, 3)
        c['ev_con_boost'] = round(c['p_prudente'] * c['pago_boost'] - 1, 3)
    c['cumple'] = bool(c['precio_bb'] >= 5.0 and min(cc) >= 1.5)
    return c


def modelo(jor, clave, cat_ruta, c):
    sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
    from supermodelo.analizar import analizar
    from supermodelo import combos as CB
    import bb_catalogo as BC, bb_precios as BP
    e = json.load(open(os.path.join(jor, 'entradas', clave + '.json'), encoding='utf-8'))
    cat = json.load(open(cat_ruta, encoding='utf-8'))[clave]
    legs = BC.traducir(cat, e['local'], e['visitante']); BP.refrescar_entrada(e, legs)
    por_id = {str(l['id']): l for l in legs}
    A = analizar(e, devolver_sim=True, builders=False); S = A.pop('_S')
    sels = [por_id[str(i)]['sel'] for i in c['ids']]
    x = CB.evaluar(A, S, sels, cuota=None)
    if x.get('error'):
        raise ValueError(x['error'])
    c['p_modelo'] = round(x['p_ajust'], 3); c['p_stress'] = round(x['p_stress'], 3); c['p_patas'] = [round(v, 2) for v in x['p_patas']]
    return c


def main(arg):
    if len(arg) < 2 or arg[0] not in ('validar', 'completar'):
        print(__doc__); return 2
    jor = arg[1] if os.path.isabs(arg[1]) else os.path.join(RAIZ, arg[1])
    if arg[0] == 'completar':
        cat = None
        if '--catalogo' in arg:
            cat = os.path.join(jor, arg[arg.index('--catalogo') + 1])
        ruta = os.path.join(jor, 'bb', 'bb_boost_resumen.json')
        d = json.load(open(ruta, encoding='utf-8'))
        for k, m in d.items():
            if not isinstance(m, dict) or m.get('formato', 'bb_boost') != 'bb_boost':
                continue
            for c in m['combos']:
                if '--modelo' in arg and cat and c.get('ids'):
                    try:
                        modelo(jor, k.split('__')[0], cat, c)   # «<slug>__bbboost» = segundo registro del mismo partido
                    except Exception as ex:
                        print(f'  modelo no pudo con {k}: {ex}')
                derivar(c)
        json.dump(d, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    mal = validar_jornada(jor)
    for k, v in mal.items():
        print('FALTA/NO CUADRA', k, '→', '; '.join(v))
    print('BB: todos los combos completos' if not mal else f'BB: {len(mal)} combos con problemas')
    return 1 if mal else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
