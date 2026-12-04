#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Backtest de «empates» (flat y progresivos) con los 50.408 partidos de pruebas/backtest/datos.json (5 grandes ligas + Brasil, 2000–2026,
cuotas de football-data: empate `od`, local `oh`, visitante `oa`, Más/Menos 2,5). Solo mide: sin mirar el futuro (filtros con info previa) y con corte
entrenamiento/prueba por temporada. Uso: python3 -I pruebas/empates/backtest_empates.py   → pruebas/empates/resultados.json
Límites: cuotas europeas/brasileñas de cierre (no Betano); un solo libro; el ROI flat de un filtro es el que importa, la progresión no cambia el valor esperado."""
import json, os, sys, datetime, statistics as st

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open(os.path.join(RAIZ, 'pruebas', 'backtest', 'datos.json')))
N = D['n']
dec = lambda s: [None if c == '!' else ord(c) - 35 for c in s]
gH, gA = dec(D['stats']['gH']), dec(D['stats']['gA'])
OD = D['odds']
dias, acc = [], 0
for i, x in enumerate(D['dfecha']):
    acc = x if i == 0 else acc + x
    dias.append(acc)
LIG = [D['ligas'][int(c)] for c in D['lg']]
EQ = D['equipos']
H, A = D['h'], D['a']
M = []
for i in range(N):
    if gH[i] is None or gA[i] is None:
        continue
    od = OD['od'][i] / 100 if OD['od'][i] else None
    oh = OD['oh'][i] / 100 if OD['oh'][i] else None
    oa = OD['oa'][i] / 100 if OD['oa'][i] else None
    u = OD['u25'][i] / 100 if OD.get('u25') and OD['u25'][i] else None
    f = datetime.date(1970, 1, 1) + datetime.timedelta(days=dias[i])
    M.append({'i': i, 'f': f, 'lig': LIG[i], 'h': H[i], 'a': A[i], 'g': (gH[i], gA[i]), 'd': gH[i] == gA[i], 'od': od, 'oh': oh, 'oa': oa, 'u': u,
              'temp': f.year if f.month >= 7 else f.year - 1})
M.sort(key=lambda m: m['f'])
# forma previa: empates en los últimos 10 de cada equipo (solo partidos anteriores)
hist = {}
for m in M:
    for k in ('h', 'a'):
        l = hist.setdefault(m[k], [])
        m['dr_' + k] = (sum(l[-10:]) if len(l) >= 10 else None)
    for k in ('h', 'a'):
        hist[m[k]].append(1 if m['d'] else 0)
    m['dr'] = (m['dr_h'] + m['dr_a']) if m['dr_h'] is not None and m['dr_a'] is not None else None


def flat(sel):
    s = [m for m in M if m['od'] and sel(m)]
    n = len(s)
    if not n:
        return None
    g = sum(m['d'] for m in s)
    ret = sum(m['od'] for m in s if m['d'])
    imp = sum(1 / m['od'] for m in s) / n
    return {'n': n, 'draws': g, 'tasa': round(g / n, 4), 'cuota_media': round(sum(m['od'] for m in s) / n, 3), 'prob_precio': round(imp, 4), 'roi': round(ret / n - 1, 4)}


def progresion(sel, tope=8, objetivo=1.0, desde=None, hasta=None):
    """Una progresión por liga mezclada en orden de fecha: apostar 1 empate (el elegible siguiente) y, si pierde, subir el stake para recuperar lo perdido + `objetivo`
    unidades (stake = (perdido + objetivo)/(cuota−1)); al acertar o llegar al tope de pasos se reinicia (el tope perdido se asume). Devuelve ciclos, tasa de ciclos
    ganados, mayor stake, mayor pérdida acumulada, ROI sobre lo apostado y la racha más larga sin empate."""
    ciclos, gan, perdido, cap_pasos, apostado, ret, maxst, maxper, racha, maxracha = 0, 0, 0.0, 0, 0.0, 0.0, 0.0, 0.0, 0, 0
    paso, per = 0, 0.0
    bank, minbank = 0.0, 0.0
    for m in M:
        if not (m['od'] and sel(m)):
            continue
        if desde and m['temp'] < desde or hasta and m['temp'] > hasta:
            continue
        stake = (per + objetivo) / (m['od'] - 1)
        maxst = max(maxst, stake)
        apostado += stake
        paso += 1
        if m['d']:
            ret += stake * m['od']
            bank += stake * (m['od'] - 1) - per * 0  # el neto del ciclo se calcula abajo
            gan += 1
            ciclos += 1
            bank_net = stake * (m['od'] - 1) - per
            bank += 0
            neto_ciclo = bank_net
            perd_total = per
            per, paso, racha = 0.0, 0, 0
        else:
            per += stake
            racha += 1
            maxracha = max(maxracha, racha)
            maxper = max(maxper, per)
            if paso >= tope:
                ciclos += 1
                cap_pasos += 1
                per, paso, racha = 0.0, 0, 0
    neto = ret - apostado
    return {'ciclos': ciclos, 'ciclos_ganados': gan, 'ciclos_perdidos_por_tope': cap_pasos, 'mayor_stake_unidades': round(maxst, 1), 'mayor_perdida_abierta': round(maxper, 1),
            'racha_max_sin_empate': maxracha, 'apostado': round(apostado, 1), 'neto_unidades': round(neto, 1), 'roi_sobre_apostado': round(neto / apostado, 4) if apostado else None}


def rondas_consecutivas(sel, desde=None, hasta=None):
    s = [m for m in M if m['od'] and sel(m) and (not desde or m['temp'] >= desde) and (not hasta or m['temp'] <= hasta)]
    r, cur = [], 0
    for m in s:
        if m['d']:
            r.append(cur + 1)
            cur = 0
        else:
            cur += 1
    return r


FILTROS = {
    'todos': lambda m: True,
    'cuota empate 3,0–3,6': lambda m: 3.0 <= m['od'] <= 3.6,
    'parejo (|local−visitante| ≤ 0,5 de cuota) + cuota 3,0–3,6': lambda m: m['oh'] and m['oa'] and abs(m['oh'] - m['oa']) <= 0.5 and 3.0 <= m['od'] <= 3.6,
    'parejo + Menos 2,5 ≤ 1,85': lambda m: m['oh'] and m['oa'] and m['u'] and abs(m['oh'] - m['oa']) <= 0.6 and m['u'] <= 1.85,
    'Menos 2,5 ≤ 1,70': lambda m: m['u'] and m['u'] <= 1.70,
    'ambos con 3+ empates en sus últimos 10 (6+ sumados)': lambda m: m['dr'] is not None and m['dr'] >= 6,
    'ambos con 3+ empates (6+) y Menos 2,5 ≤ 1,85': lambda m: m['dr'] is not None and m['dr'] >= 6 and m['u'] and m['u'] <= 1.85,
    'ambos con 4+ empates en los últimos 10 (8+ sumados)': lambda m: m['dr'] is not None and m['dr'] >= 8,
    'favorito claro (local ≤ 1,5)': lambda m: m['oh'] and m['oh'] <= 1.5,
    'cuota empate ≥ 4,0': lambda m: m['od'] >= 4.0,
}


def main():
    out = {'partidos': len(M), 'desde': str(M[0]['f']), 'hasta': str(M[-1]['f']), 'flat': {}, 'por_liga': {}, 'progresion': {}}
    for k, f in FILTROS.items():
        out['flat'][k] = {'todo': flat(f), 'hasta_2017': flat(lambda m, f=f: f(m) and m['temp'] <= 2017), 'desde_2018': flat(lambda m, f=f: f(m) and m['temp'] >= 2018), 'desde_2023': flat(lambda m, f=f: f(m) and m['temp'] >= 2023)}
    for lg in D['ligas']:
        out['por_liga'][lg] = flat(lambda m, lg=lg: m['lig'] == lg)
    for k in ('todos', 'cuota empate 3,0–3,6', 'parejo + Menos 2,5 ≤ 1,85', 'ambos con 3+ empates en sus últimos 10 (6+ sumados)'):
        f = FILTROS[k]
        out['progresion'][k] = {}
        for tope in (5, 6, 8, 10):
            out['progresion'][k][f'tope {tope}'] = {'todo': progresion(f, tope), 'desde_2018': progresion(f, tope, desde=2018)}
        r = rondas_consecutivas(f, desde=2018)
        out['progresion'][k]['rondas_hasta_acertar_desde_2018'] = {'ciclos': len(r), 'media': round(sum(r) / len(r), 2), 'p90': sorted(r)[int(len(r) * .9)], 'max': max(r),
                                                               '>8 pasos': sum(1 for x in r if x > 8), '>10 pasos': sum(1 for x in r if x > 10), '>12 pasos': sum(1 for x in r if x > 12)}
    json.dump(out, open(os.path.join(RAIZ, 'pruebas', 'empates', 'resultados.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(out['partidos'], out['desde'], out['hasta'])
    for k, v in out['flat'].items():
        t, a, b = v['todo'], v['desde_2018'], v['desde_2023']
        print(f"{k[:58]:58s} n={t['n']:6d} tasa {t['tasa']:.3f} cuota {t['cuota_media']:.2f} precio {t['prob_precio']:.3f} ROI {t['roi']:+.3f} | 2018+: {a['roi']:+.3f} (n {a['n']}) | 2023+: {b['roi']:+.3f} (n {b['n']})" if b else k)
    for lg, v in out['por_liga'].items():
        print(lg, v)
    for k, v in out['progresion'].items():
        print(k)
        for kk, vv in v.items():
            print('  ', kk, vv)


if __name__ == '__main__':
    main()
