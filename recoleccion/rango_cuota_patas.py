#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""¿Qué rango de cuota por pata conviene para combos de UN partido? (pedido del usuario, 4-dic-2026 10:56)
Uso: python3 recoleccion/rango_cuota_patas.py            → registro/rango_cuota_patas.json (+ resumen en pantalla)

Con TODAS las líneas de equipo ya calificadas de `registro/lineas.csv` + archivo (lectura común `lineas_io.LI.abrir()`):
  1. Por banda de cuota de la pata: acierto real frente a lo que dice el precio (1/cuota) y ROI plano de la pata suelta, con y sin «cumple».
  2. Combos SIMULADOS de un partido (patas de familias distintas, sin Más y Menos del mismo mercado) con cuota-producto entre 2,4 y 3,4, armados con patas de
     la misma banda: 2 patas de ~1,6, 3 de ~1,4, 4 de ~1,28, 5 de ~1,2, 6 de ~1,15. Por partido se toma el promedio de sus combos (no domina el que tiene más líneas).
     Se compara el acierto del combo con el producto de los aciertos de sus patas (correlación) y con lo que dice el precio del producto.
     Betano baja el precio BB cuando las patas se parecen (5–30 % menos que el producto, medido el 4-dic en 172 cupones): se muestra el ROI al producto y con el
     precio al 90 %.
Pistas de muestra pasada, sin mirar el futuro; son cuotas y resultados reales de Betano, no un backtest de ligas.
Nulas y medias ganadas/perdidas se ignoran."""
import csv, json, math, os, random, sys, itertools, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineas_io as LI

BANDAS = [('< 1,20', 0, 1.20), ('1,20–1,34', 1.20, 1.35), ('1,35–1,50', 1.35, 1.505), ('1,51–1,70', 1.505, 1.71), ('1,71–2,00', 1.71, 2.01), ('> 2,00', 2.01, 99)]
AMBITOS = ('total', 'local', 'visitante')
random.seed(11)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 3), round(min(1, c + h), 3)]


def banda(c):
    for k, a, b in BANDAS:
        if a <= c < b:
            return k
    return None


def cargar():
    L = []
    for r in csv.DictReader(LI.abrir(), delimiter=';'):
        if r['jugador'] or r['resultado'] not in ('cumplió', 'falló') or r['ambito'] not in AMBITOS:
            continue
        c = num(r['cuota'])
        if not c or c < 1.01:
            continue
        L.append({'j': r['jornada'], 'p': r['partido'], 'm': r['mercado'], 'a': r['ambito'], 'lado': r['lado'], 'linea': r['linea'], 'c': c,
                  'ok': r['resultado'] == 'cumplió', 'cum': r['cumple_ficha'] == 'sí'})
    return L


def tabla(L, f=lambda x: True):
    out = {}
    for k, a, b in BANDAS:
        s = [x for x in L if a <= x['c'] < b and f(x)]
        n = len(s)
        g = sum(x['ok'] for x in s)
        if n:
            imp = sum(1 / x['c'] for x in s) / n
            out[k] = {'n': n, 'acierto': round(g / n, 3), 'ic95': wilson(g, n), 'precio': round(imp, 3), 'diferencia_pts': round((g / n - imp) * 100, 1),
                      'roi_plano': round(sum(x['c'] for x in s if x['ok']) / n - 1, 3)}
    return out


def combos(L, lo, hi, n_patas, tope=(2.4, 3.4), solo_cumple=False, por_partido=40):
    """combos simulados de n_patas con todas las patas en [lo, hi): devuelve resumen por partido."""
    por = collections.defaultdict(list)
    for x in L:
        if lo <= x['c'] < hi and (x['cum'] or not solo_cumple):
            por[(x['j'], x['p'])].append(x)
    filas = []
    for k, legs in por.items():
        # una línea por (mercado, ámbito): la de menor cuota (la más cerca del piso) para no repetir
        legs = sorted(legs, key=lambda x: x['c'])
        uniq = {}
        for x in legs:
            uniq.setdefault((x['m'], x['a']), x)
        legs = list(uniq.values())
        if len(legs) < n_patas:
            continue
        cs = list(itertools.combinations(legs, n_patas))
        cs = [c for c in cs if len({x['m'] for x in c}) == n_patas]
        res = []
        for c in cs:
            prod = math.prod(x['c'] for x in c)
            if tope[0] <= prod <= tope[1]:
                res.append((prod, all(x['ok'] for x in c), [x['ok'] for x in c]))
        if not res:
            continue
        if len(res) > por_partido:
            res = random.sample(res, por_partido)
        filas.append({'k': k, 'prod': sum(r[0] for r in res) / len(res), 'hit': sum(r[1] for r in res) / len(res),
                      'una_pata': sum(1 for r in res if not r[1] and sum(1 for o in r[2] if not o) == 1) / len(res),
                      'marg': math.prod(sum(r[2][i] for r in res) / len(res) for i in range(n_patas)), 'ret': sum(r[0] * r[1] for r in res) / len(res),
                      'ret90': sum((1 + 0.9 * (r[0] - 1)) * r[1] for r in res) / len(res)})
    n = len(filas)
    if not n:
        return None
    m = lambda f: sum(f(x) for x in filas) / n
    hit = m(lambda x: x['hit'])
    boots = []
    for _ in range(2000):
        s = [random.choice(filas) for _ in range(n)]
        boots.append(sum(x['hit'] for x in s) / n)
    boots.sort()
    return {'partidos': n, 'cuota_producto_media': round(m(lambda x: x['prod']), 2), 'acierto_combo': round(hit, 3), 'ic95': [round(boots[50], 3), round(boots[1949], 3)],
            'acierto_si_las_patas_fueran_independientes': round(m(lambda x: x['marg']), 3), 'precio_del_producto': round(m(lambda x: 1 / x['prod']), 3),
            'caen_por_una_sola_pata': round(m(lambda x: x['una_pata']), 3), 'roi_al_producto': round(m(lambda x: x['ret']) - 1, 3), 'roi_con_precio_al_90': round(m(lambda x: x['ret90']) - 1, 3)}


def main():
    L = cargar()
    A = {'lineas_calificadas': len(L), 'partidos': len({(x['j'], x['p']) for x in L})}
    A['pata_suelta'] = {'todas': tabla(L), 'cumple': tabla(L, lambda x: x['cum']), 'no_cumple': tabla(L, lambda x: not x['cum'])}
    fam = {}
    for m in sorted({x['m'] for x in L}):
        t = tabla([x for x in L if x['m'] == m and x['lado'] in ('Más', 'Menos')], lambda x: 1.35 <= x['c'] < 1.505)
        if t.get('1,35–1,50') and t['1,35–1,50']['n'] >= 40:
            fam[m] = t['1,35–1,50']
    A['familias_en_1,35–1,50'] = fam
    lados = {}
    for lado in ('Más', 'Menos'):
        t = tabla([x for x in L if x['lado'] == lado], lambda x: 1.35 <= x['c'] < 1.505)
        if t.get('1,35–1,50'):
            lados[lado] = t['1,35–1,50']
    A['lados_en_1,35–1,50'] = lados
    esquemas = [('2 patas ~1,6', 1.505, 1.71, 2), ('3 patas ~1,4', 1.35, 1.505, 3), ('4 patas ~1,28', 1.20, 1.35, 4), ('5 patas ~1,2', 1.12, 1.27, 5), ('6 patas ~1,15', 1.08, 1.23, 6)]
    A['combos_simulados'] = {}
    for nom, lo, hi, n in esquemas:
        A['combos_simulados'][nom] = {'todas_las_patas': combos(L, lo, hi, n), 'solo_patas_con_cumple': combos(L, lo, hi, n, solo_cumple=True)}
    json.dump(A, open(os.path.join(RAIZ, 'registro', 'rango_cuota_patas.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(A['lineas_calificadas'], 'líneas de equipo calificadas en', A['partidos'], 'partidos')
    for g in ('todas', 'cumple', 'no_cumple'):
        print('PATA SUELTA', g)
        for k, v in A['pata_suelta'][g].items():
            print(f"  {k:10s} n={v['n']:6d} acierto {v['acierto']:.1%} precio {v['precio']:.1%} dif {v['diferencia_pts']:+.1f} pts ROI {v['roi_plano']:+.1%}")
    print('FAMILIAS en 1,35–1,50:'); [print(' ', k, v) for k, v in fam.items()]
    print('LADOS:', lados)
    for nom, d in A['combos_simulados'].items():
        for t, v in d.items():
            print(nom, t, json.dumps(v, ensure_ascii=False))


if __name__ == '__main__':
    main()
