"""IC del ROI de tus boletos por tipo (bootstrap), sobre las mismas lecturas de analisis_historial_boletos.cargar()."""
import sys,random,json,collections
sys.path.insert(0,'recoleccion')
import analisis_historial_boletos as A
B=A.cargar()
B=B[0] if isinstance(B,tuple) else B
random.seed(11)
def tipo(b):
    if b['partidos_n']>1: return 'combinada entre partidos'
    return 'simple' if A.npatas(b)==1 else 'BB un partido'
G=collections.defaultdict(list)
for b in B:
    s=b.get('stake') or 0
    if b.get('gratis') or s<=0: continue  # solo dinero real
    G[tipo(b)].append((s,b.get('cobrado') or 0))
    G['TODOS'].append((s,b.get('cobrado') or 0))
out={}
for k,v in G.items():
    roi=(sum(c for s,c in v)/sum(s for s,c in v)-1)
    r=[]
    for _ in range(4000):
        m=random.choices(v,k=len(v));r.append(sum(c for s,c in m)/sum(s for s,c in m)-1)
    r.sort();lo,hi=r[int(.05*4000)],r[int(.95*4000)]
    # sin el mayor cobro
    w=sorted(v,key=lambda x:-x[1])[0]
    v2=[x for x in v if x is not w]
    roi2=sum(c for s,c in v2)/sum(s for s,c in v2)-1
    print(f'{k:26s} n={len(v):3d} ROI {roi*100:+6.1f}% | IC90 {lo*100:+6.1f}% a {hi*100:+6.1f}% | sin el mayor cobro {roi2*100:+6.1f}%')
    out[k]=dict(n=len(v),roi=roi,ic90=[lo,hi],roi_sin_mayor=roi2)
json.dump(out,open('analisis/goles/ic_boletos.json','w'),ensure_ascii=False,indent=1)
