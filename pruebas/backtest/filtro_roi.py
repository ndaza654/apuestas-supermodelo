# -*- coding: utf-8 -*-
"""ROI real del filtro (≥7 de 10 + colchón ≥10 % de la línea + cuota 1,80–2,00) sobre las cuotas reales del backtest (50.408 partidos, 6 ligas).
Solo goles totales 2,5 (Over25/Under25) y 1X2 traen cuota en football-data: los demás mercados (córners, remates, tarjetas…) NO tienen cuota
histórica y no se pueden medir en plata. Uso: python3 -I pruebas/backtest/filtro_roi.py"""
import json, os, random, collections, datetime, math
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos.json')))
n = D['n']
def dec(s): return [None if c == '!' else ord(c) - 35 for c in s]
gH, gA = dec(D['stats']['gH']), dec(D['stats']['gA'])
fecha = []; t = 0
for x in D['dfecha']: t += x; fecha.append(t)
yr = [(datetime.date(1970, 1, 1) + datetime.timedelta(days=d)).year for d in fecha]
H, A = D['h'], D['a']; O = D['odds']
hist = collections.defaultdict(list)    # equipo -> [(gf, ga)]
def ult(e): return hist[e][-10:]
R = []   # (año, tipo, cuota, gana, K_ok, col_ok)
def cnt(h, f): return sum(1 for g in h if f(g))
for i in range(n):
    h, a = H[i], A[i]
    if gH[i] is not None and gA[i] is not None:
        hh, ha = ult(h), ult(a)
        if len(hh) >= 7 and len(ha) >= 7:
            tot = gH[i] + gA[i]
            esp = (sum(g[0] for g in hh) / len(hh) + sum(g[1] for g in ha) / len(ha)) / 2 + (sum(g[0] for g in ha) / len(ha) + sum(g[1] for g in hh) / len(hh)) / 2
            need = lambda m: math.ceil(7 * m / 10 - 1e-9)
            for lado, odd in (('Más', O['o25'][i]), ('Menos', O['u25'][i])):
                if not odd: continue
                c = odd / 100
                f = (lambda g: g[0] + g[1] > 2.5) if lado == 'Más' else (lambda g: g[0] + g[1] < 2.5)
                kok = cnt(hh, f) >= need(len(hh)) and cnt(ha, f) >= need(len(ha))
                col = (esp - 2.5) if lado == 'Más' else (2.5 - esp)
                gana = tot > 2.5 if lado == 'Más' else tot < 2.5
                R.append((yr[i], 'goles 2,5 ' + lado, c, gana, kok, col / 2.5 >= .10))
        hist[h].append((gH[i], gA[i])); hist[a].append((gA[i], gH[i]))
def roi(rs):
    k = len(rs)
    if not k: return None
    return k, sum(r[3] for r in rs) / k, sum(1 / r[2] for r in rs) / k, sum((r[2] - 1) if r[3] else -1 for r in rs) / k
def boot(rs, B=2000):
    random.seed(1); xs = [((r[2] - 1) if r[3] else -1) for r in rs]; m = len(xs); o = []
    for _ in range(B): o.append(sum(random.choice(xs) for _ in range(m)) / m)
    o.sort(); return o[int(.025 * B)], o[int(.975 * B)]
def mostrar(nom, rs):
    x = roi(rs)
    if not x: print(f'{nom:48s} sin datos'); return
    lo, hi = boot(rs) if len(rs) > 30 else (float('nan'),) * 2
    print(f'{nom:48s} n={x[0]:5d} acierto {100*x[1]:5.1f}% precio {100*x[2]:5.1f}% ROI plano {100*x[3]:+6.1f}%  IC95 [{100*lo:+.1f}, {100*hi:+.1f}]')
B = [r for r in R if 1.8 <= r[2] <= 2.0]
print('partidos con ≥7 partidos previos de ambos y cuota Over/Under 2,5:', len(R) // 2)
for per, f in (('2000–2014', lambda r: r[0] <= 2014), ('2015–2019', lambda r: 2015 <= r[0] <= 2019), ('2020–2026', lambda r: r[0] >= 2020), ('TODO', lambda r: True)):
    print('==', per)
    S = [r for r in B if f(r)]
    mostrar('cuota 1,80–2,00 sin filtro', S)
    mostrar('  + ≥7 de 10 en ambos', [r for r in S if r[4]])
    mostrar('  + colchón ≥10 % solo', [r for r in S if r[5]])
    mostrar('  + FILTRO COMPLETO (7 de 10 y colchón ≥10 %)', [r for r in S if r[4] and r[5]])
    for lado in ('Más', 'Menos'):
        mostrar('     filtro completo, ' + lado, [r for r in S if r[4] and r[5] and r[1].endswith(lado)])
