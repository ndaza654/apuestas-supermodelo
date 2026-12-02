# -*- coding: utf-8 -*-
"""ROI estimado de las combinaciones de goles del papá con el precio REAL de Bet Builder.
Precio real = producto de cuotas × razón(pata_a, pata_b, cuotas) ajustada con 112 precios leídos en Betano el 2-dic (bb_precios_goles_2dic.csv).
Resultados: partidos con líneas calificadas en registro/lineas.csv (12-nov a 1-dic)."""
import csv,math,collections,json,sys
import numpy as np
R=list(csv.DictReader(open('analisis/goles/bb_precios_goles_2dic.csv',encoding='utf-8-sig'),delimiter=';'))
K={'visitante marca (Más 0.5)':'aM','local marca (Más 0.5)':'hM','total Menos 3.5':'u35','total Menos 2.5':'u25','total Menos 4.5':'u45'}
fit={}
for key in set((x['pata_a'],x['pata_b']) for x in R):
    v=[x for x in R if (x['pata_a'],x['pata_b'])==key]
    X=np.array([[1,math.log(float(x['cuota_a'])),math.log(float(x['cuota_b']))] for x in v]);y=np.array([math.log(float(x['razon_real_sobre_producto'])) for x in v])
    b,res,_,_=np.linalg.lstsq(X,y,rcond=None);pred=X@b;r2=1-((y-pred)**2).sum()/((y-y.mean())**2).sum()
    fit[(K[key[0]],K[key[1]] if key[1] in K else 'aM')]=(b,r2)
    print(key,'R2=%.2f'%r2,'coef',np.round(b,3),'err típico %.1f%%'%(100*np.std(y-pred)))
def razon(a,b,ca,cb):
    bb,_=fit[(a,b)];return math.exp(bb[0]+bb[1]*math.log(ca)+bb[2]*math.log(cb))
M=collections.defaultdict(dict)
for x in csv.DictReader(open('registro/lineas.csv',encoding='utf-8-sig'),delimiter=';'):
    if x['mercado']=='goles' and x['ambito'] in('total','local','visitante') and x['resultado'] in('cumplió','falló'):
        try:c=float(x['cuota'])
        except:continue
        M[(x['jornada'],x['partido'])][(x['ambito'],x['lado'],x['linea'])]=(c,1 if x['resultado']=='cumplió' else 0,x['cumple_ficha'],x['jornada'])
def tabla(a,ta,ub,filt=None,label=''):
    out=[]
    for m,d in M.items():
        ka=(ta,'Más','0.5');kb=('total','Menos',ub)
        if ka in d and kb in d:
            ca,ya,cka,j=d[ka];cb,yb,ckb,_=d[kb]
            if filt and not filt(ca,cb,cka,ckb):continue
            pr=ca*cb*razon(a,'u'+ub.replace('.',''),ca,cb)
            out.append((pr,ya*yb,ca*cb,j))
    if len(out)<50:return None
    n=len(out);h=sum(o[1] for o in out)/n;roi=sum((o[0]-1) if o[1] else -1 for o in out)/n
    ant=[o for o in out if o[3]<'2026-11-25'];des=[o for o in out if o[3]>='2026-11-25']
    r=lambda v:sum((o[0]-1) if o[1] else -1 for o in v)/len(v)*100 if v else float('nan')
    print(f'{label:60s} n={n:4d} acierto={h*100:5.1f}% precio medio={sum(o[0] for o in out)/n:4.2f} (prod {sum(o[2] for o in out)/n:4.2f}) ROI={roi*100:+6.1f}% | antes {r(ant):+6.1f}% después {r(des):+6.1f}%')
    return dict(n=n,acierto=h,roi=roi)
res={}
for team,a in (('local','hM'),('visitante','aM')):
    for ub in ('2.5','3.5','4.5'):
        res[f'{team}+U{ub}']=tabla(a,team,ub,label=f'{team} marca + total Menos {ub} (precio real estimado)')
print('--- con filtros')
for team,a in (('local','hM'),('visitante','aM')):
    for ub in ('3.5','4.5'):
        tabla(a,team,ub,filt=lambda ca,cb,cka,ckb:cka=='sí' and ckb=='sí',label=f'[cumple en las 2 patas] {team} marca + Menos {ub}')
        tabla(a,team,ub,filt=lambda ca,cb,cka,ckb:ca<1.25,label=f'[equipo favorito, cuota<1.25] {team} marca + Menos {ub}')
        tabla(a,team,ub,filt=lambda ca,cb,cka,ckb:cb>=1.4,label=f'[Menos con cuota>=1.40] {team} marca + Menos {ub}')
