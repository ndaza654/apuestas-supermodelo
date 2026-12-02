import csv,math,collections,random,json,sys
sys.path.insert(0,'analisis/goles')
exec(open('analisis/goles/a4_bb_roi.py',encoding='utf-8').read().split("res={}")[0].replace("print(","(lambda *a,**k:None)("))
random.seed(7)
def muestras(a,ta,ub,filt=None):
    out=[]
    for m,d in M.items():
        ka=(ta,'Más','0.5');kb=('total','Menos',ub)
        if ka in d and kb in d:
            ca,ya,cka,j=d[ka];cb,yb,ckb,_=d[kb]
            if filt and not filt(ca,cb,cka,ckb):continue
            out.append((ca*cb*razon(a,'u'+ub.replace('.',''),ca,cb),ya*yb))
    return out
def boot(v,N,reps=4000):
    pos=0;fin=[]
    for _ in range(reps):
        s=sum((p-1) if y else -1 for p,y in random.choices(v,k=N));fin.append(s);pos+=s>0
    fin.sort();return pos/reps,fin[int(.05*reps)],fin[int(.95*reps)]
casos={'local marca + Menos 3.5':muestras('hM','local','3.5'),'visitante marca + Menos 3.5':muestras('aM','visitante','3.5'),
'local marca + Menos 4.5':muestras('hM','local','4.5'),'favorito (cuota<1.25) marca + Menos 4.5':muestras('hM','local','4.5',lambda ca,cb,a,b:ca<1.25)}
out={}
for k,v in casos.items():
    roi=sum((p-1) if y else -1 for p,y in v)/len(v)
    for N in (50,200):
        pp,lo,hi=boot(v,N);print(f'{k:44s} N={N:3d} apuestas: ROI medio {roi*100:+5.1f}% | prob. de terminar en positivo {pp*100:4.0f}% | rango 90% de unidades: {lo:+6.1f} a {hi:+6.1f}')
        out[f'{k}|{N}']=dict(roi=roi,prob_pos=pp,p5=lo,p95=hi)
json.dump(out,open('analisis/goles/riesgo.json','w'),ensure_ascii=False,indent=1)
