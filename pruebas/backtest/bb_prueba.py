# -*- coding: utf-8 -*-
"""Prueba histórica del ARMADO del BB Boost (triples de un partido, familias distintas) con 50.408 partidos.
No hay precios históricos de Bet Builder: el precio de cada pata es un SUPUESTO (mezcla del acierto base de la liga y la forma
de los dos equipos, con margen 6 %; goles 2,5 usa la cuota real). Lo que sí es dato real: cuántas veces SE DIERON las 3 patas juntas.
Compara triples armados con el filtro (≥7 de 10 en ambos + colchón ≥10 %) contra triples al azar con las mismas reglas de precio.
Uso: python3 -I pruebas/backtest/bb_prueba.py"""
import json, os, random, collections, datetime, math
random.seed(7)
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos.json')))
n = D['n']; S = D['stats']; O = D['odds']
def dec(s): return [None if c == '!' else ord(c) - 35 for c in s]
X = {k: dec(v) for k, v in S.items()}
fecha = []; t = 0
for x in D['dfecha']: t += x; fecha.append(t)
yr = [(datetime.date(1970, 1, 1) + datetime.timedelta(days=d)).year for d in fecha]
LG, H, A = [int(c) for c in D['lg']], D['h'], D['a']
FAM = {'goles': ('gH', 'gA'), 'corners': ('cH', 'cA'), 'remates': ('rH', 'rA'), 'tiros': ('tH', 'tA'), 'faltas': ('fH', 'fA'), 'tarjetas': None}
def val(fam, i):
    if fam == 'tarjetas':
        a = (X['yH'][i], X['xH'][i], X['yA'][i], X['xA'][i])
        if None in a: return None
        return (a[0] + 2 * a[1], a[2] + 2 * a[3])
    h, a = X[FAM[fam][0]][i], X[FAM[fam][1]][i]
    return None if h is None or a is None else (h, a)
LINEAS = {  # (familia): [(ámbito, lado, línea)]
 'goles': [('t','Más',1.5),('t','Más',2.5),('t','Más',3.5),('t','Menos',2.5),('t','Menos',3.5),('e','Más',1.5)],
 'corners': [('t','Más',8.5),('t','Más',9.5),('t','Más',10.5),('t','Más',11.5),('t','Menos',9.5),('t','Menos',10.5),('t','Menos',11.5),('t','Menos',12.5),('e','Más',3.5),('e','Más',4.5),('e','Más',5.5),('e','Más',6.5)],
 'remates': [('t','Más',21.5),('t','Más',24.5),('t','Más',27.5),('t','Menos',24.5),('t','Menos',27.5),('e','Más',9.5),('e','Más',11.5),('e','Más',13.5)],
 'tiros': [('t','Más',6.5),('t','Más',8.5),('t','Más',10.5),('t','Menos',8.5),('t','Menos',10.5),('e','Más',3.5),('e','Más',4.5),('e','Más',5.5)],
 'faltas': [('t','Más',22.5),('t','Más',25.5),('t','Menos',25.5),('t','Menos',28.5)],
 'tarjetas': [('t','Más',3.5),('t','Más',4.5),('t','Más',5.5),('t','Menos',4.5),('t','Menos',5.5)]}
hist = {f: collections.defaultdict(list) for f in FAM}   # fam -> equipo -> [(a favor, en contra)]
base = collections.defaultdict(lambda: [1, 2])            # (liga, leg) -> [aciertos, n] con prior suave
MARG = 1.06
legs_out = []   # por partido: lista de dicts de patas
def ok(v, lado, ln): return v > ln if lado == 'Más' else v < ln
filas = []
for i in range(n):
    h, a, lg = H[i], A[i], LG[i]
    legs = []
    for fam in FAM:
        v = val(fam, i); hh, ha = hist[fam][h], hist[fam][a]
        for amb, lado, ln in LINEAS[fam]:
            key = (lg, fam, amb, lado, ln)
            pb = base[key][0] / base[key][1]
            if len(hh) >= 10 and len(ha) >= 10:
                H10, A10 = hh[-10:], ha[-10:]
                if amb == 't':
                    ch = sum(ok(f + c, lado, ln) for f, c in H10); ca = sum(ok(f + c, lado, ln) for f, c in A10)
                    esp = sum(f for f, c in H10) / 10 + sum(c for f, c in H10) / 10
                    esp = (sum(f + c for f, c in H10) + sum(f + c for f, c in A10)) / 20
                    ex = esp
                    outs = [(None, v and v[0] + v[1], ch, ca, ex)]
                else:
                    outs = []
                    # local: su 'a favor' y lo que concede el visitante; visitante: al revés
                    chL = sum(ok(f, lado, ln) for f, c in H10); caL = sum(ok(c, lado, ln) for f, c in A10)
                    exL = (sum(f for f, c in H10) + sum(c for f, c in A10)) / 20
                    chV = sum(ok(f, lado, ln) for f, c in A10); caV = sum(ok(c, lado, ln) for f, c in H10)
                    exV = (sum(f for f, c in A10) + sum(c for f, c in H10)) / 20
                    outs = [('L', v and v[0], chL, caL, exL), ('V', v and v[1], chV, caV, exV)]
                for lado_e, real, c1, c2, ex in outs:
                    if real is None: continue
                    col = (ex - ln) if lado == 'Más' else (ln - ex)
                    rel = col / ln
                    pf = (c1 + c2) / 20
                    pm = min(.97, max(.03, .5 * pb + .5 * pf))
                    precio = 1 / pm / MARG; pp = precio
                    if fam == 'goles' and amb == 't' and ln == 2.5:
                        o = O['o25'][i] if lado == 'Más' else O['u25'][i]
                        if o: precio = o / 100
                    legs.append(dict(pp=pp, fam=fam, key=key + (lado_e,), precio=precio, pm=pm, gana=ok(real, lado, ln),
                                     filtro=(c1 >= 7 and c2 >= 7 and rel >= .10), rel=rel))
    # actualizar históricos y bases DESPUÉS de armar
    for fam in FAM:
        v = val(fam, i)
        if v is None: continue
        hist[fam][h].append((v[0], v[1])); hist[fam][a].append((v[1], v[0]))
        for amb, lado, ln in LINEAS[fam]:
            key = (lg, fam, amb, lado, ln)
            if amb == 't':
                r = base[key]; r[1] += 1; r[0] += ok(v[0] + v[1], lado, ln)
            else:
                for x in v:
                    r = base[key]; r[1] += 1; r[0] += ok(x, lado, ln)
    filas.append((yr[i], legs))
print('partidos con patas:', sum(1 for y, l in filas if l))
STAKE = 10000
def boot(xs, B=1500):
    m = len(xs); o = []
    for _ in range(B): o.append(sum(random.choice(xs) for _ in range(m)) / m)
    o.sort(); return o[int(.025 * B)], o[int(.975 * B)]
def triple(legs, modo):
    c = [l for l in legs if l['precio'] >= 1.5 and (l['filtro'] or modo == 'azar')]
    por = collections.defaultdict(list)
    for l in c: por[l['fam']].append(l)
    fams = list(por)
    if len(fams) < 3: return None
    if modo == 'filtro':
        best = sorted((max(por[f], key=lambda l: l['rel']) for f in fams), key=lambda l: -l['rel'])[:3]
    else:
        fs = random.sample(fams, 3); best = [random.choice(por[f]) for f in fs]
    return best

print()
# 1) ¿Qué tan generoso es el precio supuesto? Se compara con la cuota REAL en goles 2,5 (única con cuota real).
g=[(l['precio'],l['pp'],l['gana']) for y,ls in filas for l in ls if l['fam']=='goles' and l['key'][2]=='t' and l['key'][4]==2.5 and l['filtro']]
if g:
    k=len(g); print(f'Patas goles 2,5 que pasan el filtro: {k}. Acierto {100*sum(x[2] for x in g)/k:.1f}%. ROI con cuota REAL {100*sum((x[0]-1) if x[2] else -1 for x in g)/k:+.1f}% · con el precio SUPUESTO del backtest {100*sum((x[1]-1) if x[2] else -1 for x in g)/k:+.1f}%  (la diferencia es lo que el precio supuesto regala)')
gal=[(l['precio'],l['pp'],l['gana']) for y,ls in filas for l in ls if l['fam']=='goles' and l['key'][2]=='t' and l['key'][4]==2.5]
k=len(gal); print(f'  (todas las patas goles 2,5, sin filtro: {k}; ROI real {100*sum((x[0]-1) if x[2] else -1 for x in gal)/k:+.1f}% · supuesto {100*sum((x[1]-1) if x[2] else -1 for x in gal)/k:+.1f}%)')
OFF = 100*(sum((x[1]-1) if x[2] else -1 for x in g)/len(g) - sum((x[0]-1) if x[2] else -1 for x in g)/len(g)) if g else 0
# 2) Triples del filtro SIN exigir precio >= 5 (no alcanza con precio supuesto) y control al azar con el mismo rango de precio
def trip(legs, modo):
    c=[l for l in legs if l['precio']>=1.5 and (l['filtro'] or modo=='azar')]
    por=collections.defaultdict(list)
    for l in c: por[l['fam']].append(l)
    fams=list(por)
    if len(fams)<3: return None
    if modo=='filtro': return sorted((max(por[f],key=lambda l:l['precio']) for f in fams),key=lambda l:-l['precio'])[:3]
    fs=random.sample(fams,3); return [random.choice(por[f]) for f in fs]
print()
print('Triples de un partido (3 familias distintas, cada pata con precio ≥ 1,50), 10.000 por combo, SIN boost y CON boost +25 % (precio del combo = producto × factor)')
for per,f in (('2000–2026',lambda y:True),('2015–2026',lambda y:y>=2015)):
    for modo in ('filtro','azar'):
        res=[]
        for y,legs in filas:
            if not f(y) or not legs: continue
            tr=trip(legs,modo)
            if tr: res.append((all(l['gana'] for l in tr), math.prod(l['precio'] for l in tr), math.prod(l['pm'] for l in tr), sum(l['gana'] for l in tr)))
        m=len(res)
        print(f'{per} · {modo:6s} · {m} combos · patas {100*sum(r[3] for r in res)/(3*m):.1f}% · 3 de 3 {100*sum(r[0] for r in res)/m:.1f}% · precio medio del producto {sum(r[1] for r in res)/m:.2f}')
        for h in (1.0,.70):
            for boost in (0,1):
                net=[]
                for gdo,P,pm,_ in res:
                    P2=P*h; net.append(STAKE*((1.25 if boost else 1)*(P2-1)) if gdo else -STAKE)
                ev=[x/STAKE for x in net]; lo,hi=boot(ev,800)
                print(f'      precio {int(h*100)}% del producto, {"con" if boost else "sin"} boost: ${sum(net):+,.0f} en ${m*STAKE:,.0f} jugados, ROI {100*sum(ev)/m:+.1f}% (IC {100*lo:+.1f} a {100*hi:+.1f})')
print(f'\nAjuste de realismo: el precio supuesto regala ≈ {OFF:.1f} puntos de ROI por pata frente a la cuota real (en goles 2,5).')

# 3) Solo combos que cumplirían la regla del BB Boost (precio del cupón ≥ 5,00, cada pata ≥ 1,50), filtro vs azar con el MISMO precio
print('\nSolo combos con precio de cupón ≥ 5,00 (regla BB Boost). Filtro = patas elegidas con el filtro; azar = patas al azar pero con precio ≥ 1,50')
for per,f in (('2000–2026',lambda y:True),('2015–2026',lambda y:y>=2015)):
    for h in (1.0, .70):
        for modo in ('filtro','azar'):
            res=[]
            for y,legs in filas:
                if not f(y) or not legs: continue
                for _ in range(1 if modo=='filtro' else 3):
                    tr=trip(legs,modo)
                    if tr:
                        P=math.prod(l['precio'] for l in tr)*h
                        if P>=5.0: res.append((all(l['gana'] for l in tr),P,sum(l['gana'] for l in tr)))
                    if modo=='filtro': break
            m=len(res)
            if m<30: print(f'{per} · precio {int(h*100)}% · {modo}: {m} combos (muy pocos)'); continue
            net=[STAKE*1.25*(P-1) if g else -STAKE for g,P,_ in res]; ev=[x/STAKE for x in net]; lo,hi=boot(ev,800)
            be=100/(1+1.25*(sum(r[1] for r in res)/m-1))
            print(f'{per} · precio {int(h*100)}% · {modo:6s}: {m:6d} combos, ganó {100*sum(r[0] for r in res)/m:4.1f}% (equilibrio ≈ {be:4.1f}%), ${sum(net):+,.0f} en ${m*STAKE:,.0f}, ROI {100*sum(ev)/m:+.1f}% (IC {100*lo:+.1f} a {100*hi:+.1f})')
