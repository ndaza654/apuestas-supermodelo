# -*- coding: utf-8 -*-
"""Simulación histórica de stake plano (pedido del usuario, 5-dic-2026): 10.000 COP a cada línea que pasa el filtro de «Mi estrategia»
(cuota 1,80–2,00 · ≥7 de 10 en ambos equipos · colchón ≥10 % de la línea · equipo y jugadores) y 10.000 a cada BB Boost principal con precio real.
Python3 recoleccion/simular_filtro_plano.py. Es en la muestra (el filtro se eligió viendo estos datos): no prueba ventaja futura."""
import csv,sys,re,math,json,collections
sys.path.insert(0,'/home/claude/apuestas-supermodelo/recoleccion')
import lineas_io as LI
S=10000
def f(x):
    try:return float(x)
    except:return None
def rg(s):
    m=re.match(r'\s*(\d+)\s*de\s*(\d+)',s or '')
    return (int(m.group(1)),int(m.group(2))) if m else (None,None)
need=lambda K,n:math.ceil(K*n/10-1e-9)
cl=lambda v:max(0,min(1,v))
def pasa(r,cmin=1.8,cmax=2.0,K=7,minN=7,col=10):
    c=f(r['cuota'])
    if c is None or c<cmin or c>cmax: return False
    if r['jugador']:
        cc,n=rg(r['reg_local'])
        if n is None or n<minN or cc<need(K,n): return False
        t=f(r['titular'])
        if not(t is not None and t>=.7): return False
        return True
    cl_,nl=rg(r['reg_local']); cv,nv=rg(r['reg_visitante'])
    if nl is None or nv is None or nl<minN or nv<minN: return False
    if cl_<need(K,nl) or cv<need(K,nv): return False
    l=f(r['linea']); co=f(r['colchon'])
    if co is None or l is None: return False
    return co/max(l,1)*100>=col
def sent(r):
    cl_,nl=rg(r['reg_local']); cv,nv=rg(r['reg_visitante'])
    if r['jugador']:
        c,n=rg(r['reg_local']); ra=c/n if n else None
    else: ra=min(cl_/nl,cv/nv) if nl and nv else None
    if ra is None: return 0
    co=f(r['colchon']); l=f(r['linea']); re_=(co/max(l,1)) if (co is not None and l) else 0
    p=f(r['p_modelo']) or 1/f(r['cuota'])/1.06
    fn=cl((min(nl,nv) if not r['jugador'] else nl)/7)
    s=(55 if r['jugador'] else 45)*cl((ra-.4)/.6)*fn+25*cl(re_/.3)+20*cl((p-.4)/.4)
    if not r['jugador']:
        d=r.get('directos','');m=re.match(r'\s*(\d+)\s*de\s*(\d+)',d or '')
        s+= (10*int(m.group(1))/int(m.group(2)) if m and int(m.group(2))>=2 else 5)
        if r['mercado']=='tarjetas' and r['lado']=='Menos': s-=8
    return s
def pl(r):
    c=f(r['cuota']);x=r['resultado']
    return {'cumplió':S*(c-1),'falló':-S,'media ganada':S*(c-1)/2,'media perdida':-S/2}.get(x)
def resumen(rs,nombre):
    rs=[r for r in rs if pl(r) is not None]
    n=len(rs);k=sum(r['resultado']=='cumplió' for r in rs);net=sum(pl(r) for r in rs);st=n*S
    pc=sum(1/f(r['cuota']) for r in rs)/n if n else 0
    print(f"{nombre}: {n} apuestas, {k} ganadas ({100*k/max(n,1):.1f}%), precio {100*pc:.1f}%, apostado ${st:,.0f}, neto ${net:,.0f}, ROI {100*net/max(st,1):+.1f}%")
    return n,k,net,st
rows=[r for r in csv.DictReader(LI.abrir(),delimiter=';') if r['resultado'] in('cumplió','falló','media ganada','media perdida')]
sel=[r for r in rows if pasa(r)]
print('universo calificado',len(rows),'pasan',len(sel))
A=resumen(sel,'A) todas las que pasan')
# B) una por partido+mercado+ámbito/jugador (la mejor por sentido)
best={}
for r in sel:
    k=(r['jornada'],r['partido'],r['mercado'],r['jugador'] or r['ambito'])
    if k not in best or sent(r)>sent(best[k]) or (sent(r)==sent(best[k]) and f(r['cuota'])>f(best[k]['cuota'])): best[k]=r
B=resumen(list(best.values()),'B) una por partido-mercado-equipo (como el dashboard)')
for nom,rs in (('A',sel),('B',list(best.values()))):
    print('--- por día',nom)
    d=collections.defaultdict(lambda:[0,0,0.0])
    for r in rs:
        v=pl(r)
        if v is None: continue
        x=d[r['jornada']];x[0]+=1;x[1]+=r['resultado']=='cumplió';x[2]+=v
    cum=0;peak=0;dd=0
    for j in sorted(d):
        n,k,net=d[j];cum+=net;peak=max(peak,cum);dd=min(dd,cum-peak)
        print(f"{j:16s} {n:4d} {k:4d} ({100*k/n:4.0f}%) neto ${net:>12,.0f}  acumulado ${cum:>12,.0f}")
    print('peor caída desde un máximo',f"${dd:,.0f}")
print('--- por mercado (A)')
m=collections.defaultdict(lambda:[0,0,0.0])
for r in sel:
    v=pl(r)
    if v is None: continue
    key=('jugador:'+r['mercado'].split(':')[-1]) if r['jugador'] else r['mercado']+' '+r['lado']
    x=m[key];x[0]+=1;x[1]+=r['resultado']=='cumplió';x[2]+=v
for k,(n,w,net) in sorted(m.items(),key=lambda z:-z[1][0])[:16]: print(f"{k:28s} {n:4d} {100*w/n:4.0f}% neto ${net:>11,.0f} ROI {100*net/(n*S):+.0f}%")
json.dump({'A':A,'B':B},open('/tmp/sim_filtro.json','w'))

print('=== EXTRA: intervalos y comparaciones')
import random
random.seed(7)
def boot(rs,B=4000):
    g=collections.defaultdict(list)
    for r in rs:
        v=pl(r)
        if v is not None: g[(r['jornada'],r['partido'])].append(v)
    ks=list(g);out=[]
    for _ in range(B):
        t=0;n=0
        for _ in ks:
            x=g[random.choice(ks)];t+=sum(x);n+=len(x)
        out.append(t/(n*S))
    out.sort();return out[int(.025*B)],out[int(.975*B)],len(ks)
lo,hi,nk=boot(sel);print(f'IC95 ROI (remuestreo por partido, {nk} partidos): {100*lo:+.1f}% a {100*hi:+.1f}%')
def roi(rs):
    rs=[r for r in rs if pl(r) is not None];n=len(rs)
    return n,100*sum(r['resultado']=='cumplió' for r in rs)/n,100*sum(pl(r) for r in rs)/(n*S)
print('base: todas 1,80–2,00 sin filtro %d líneas  hit %.1f%% ROI %+.1f%%'%roi([r for r in rows if 1.8<=(f(r['cuota']) or 0)<=2.0]))
print('solo ≥7 de 10 (equipo, sin colchón) %d hit %.1f%% ROI %+.1f%%'%roi([r for r in rows if not r['jugador'] and pasa(r,col=-1e9)]))
print('solo colchón ≥10 %% (sin regularidad) %d hit %.1f%% ROI %+.1f%%'%roi([r for r in rows if not r['jugador'] and (lambda co,l: co is not None and l and co/max(l,1)*100>=10 and 1.8<=(f(r['cuota']) or 0)<=2.0)(f(r['colchon']),f(r['linea']))]))
a=[r for r in sel if r['jornada']<='2026-11-25'];b=[r for r in sel if r['jornada']>'2026-11-25']
print('12–25 nov %d hit %.1f%% ROI %+.1f%%'%roi(a));print('26 nov–5 dic %d hit %.1f%% ROI %+.1f%%'%roi(b))
print('solo equipo %d hit %.1f%% ROI %+.1f%%'%roi([r for r in sel if not r['jugador']]));print('solo jugador %d hit %.1f%% ROI %+.1f%%'%roi([r for r in sel if r['jugador']]))
print('Más %d hit %.1f%% ROI %+.1f%%'%roi([r for r in sel if r['lado']=='Más']));print('Menos %d hit %.1f%% ROI %+.1f%%'%roi([r for r in sel if r['lado']=='Menos']))
print('partidos distintos',len(set((r['jornada'],r['partido']) for r in sel)),'| líneas por día max',max(collections.Counter(r['jornada'] for r in sel).values()))

print('=== BB BOOST')
d=json.load(open('/home/claude/apuestas-supermodelo/registro/balance_bb.json'))
P=d['partidos'];print(len(P),P[0].keys())
tot=collections.defaultdict(lambda:[0,0,0.0,0.0])
n=g=0;nb=0.0;ns=0.0;cp=0
rowsbb=[]
for p in P:
    pr=p.get('precio')
    if not pr or p.get('res') not in('cumplió','falló'): continue
    w=p['res']=='cumplió'
    boost=S*(1+1.25*(pr-1)) if w else 0
    sin=S*pr if w else 0
    rowsbb.append((p['j'],p['slug'],pr,w,boost-S,sin-S,p.get('jugada')))
print(len(rowsbb),'partidos con precio')
k=sum(1 for r in rowsbb if r[3]);b1=sum(r[4] for r in rowsbb);b2=sum(r[5] for r in rowsbb);st=len(rowsbb)*S
print(f'BB: {len(rowsbb)} combos, {k} ganados ({100*k/len(rowsbb):.1f}%), apostado ${st:,.0f}; neto CON boost ${b1:,.0f} (ROI {100*b1/st:+.1f}%); SIN boost ${b2:,.0f} (ROI {100*b2/st:+.1f}%); precio medio {sum(r[2] for r in rowsbb)/len(rowsbb):.2f}; acierto que dice el precio {100*sum(1/r[2] for r in rowsbb)/len(rowsbb):.1f}%')
dd=collections.defaultdict(lambda:[0,0,0.0])
for r in rowsbb:
    x=dd[r[0]];x[0]+=1;x[1]+=r[3];x[2]+=r[4]
cum=0;peak=0;mdd=0
for j in sorted(dd):
    cum+=dd[j][2];peak=max(peak,cum);mdd=min(mdd,cum-peak);print(f'{j:18s} {dd[j][0]:2d} combos {dd[j][1]:2d} ganados neto ${dd[j][2]:>10,.0f} acumulado ${cum:>11,.0f}')
print('peor caída BB',f'${mdd:,.0f}')
# bootstrap BB
random.seed(3);B=[]
for _ in range(4000):
    s_=0
    for _ in rowsbb: r=random.choice(rowsbb);s_+=r[4]
    B.append(s_/(len(rowsbb)*S))
B.sort();print(f'IC95 ROI BB con boost: {100*B[100]:+.0f}% a {100*B[3900]:+.0f}%')
