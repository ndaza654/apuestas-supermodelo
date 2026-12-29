import json,statistics as stt
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
F=json.load(open(B+'/forma.json'))
def tot(e,k):
    v=e.get(k)
    if not v or v[0] is None or v[1] is None: return None
    return v[0]+v[1]
def avg(L,k,i):
    xs=[e[k][i] for e in L if e.get(k) and e[k][i] is not None]
    return (sum(xs)/len(xs),len(xs)) if xs else (None,0)
res={}
for mid,o in F.items():
    L,V=o['local'],o['visitante']; r={'partido':o['partido'],'hora':o['hora'],'x12':o['x12']}
    for k in ['g','c','sot','sh','f','cp','off']:
        lf,_=avg(L,k,0); la,_=avg(L,k,1); vf,_=avg(V,k,0); va,_=avg(V,k,1)
        if None in (lf,la,vf,va): continue
        el=(lf+va)/2; ev=(vf+la)/2
        tl=[tot(e,k) for e in L if tot(e,k) is not None]; tv=[tot(e,k) for e in V if tot(e,k) is not None]
        r[k]=dict(esp_l=round(el,2),esp_v=round(ev,2),esp=round(el+ev,2),totL=tl,totV=tv,
                  lf=[e[k][0] for e in L if e.get(k) and e[k][0] is not None],vf=[e[k][0] for e in V if e.get(k) and e[k][0] is not None],
                  la=[e[k][1] for e in L if e.get(k) and e[k][1] is not None],va=[e[k][1] for e in V if e.get(k) and e[k][1] is not None])
    res[mid]=r
json.dump(res,open(B+'/analisis.json','w'),ensure_ascii=False)
for mid,r in res.items():
    print('\n##',r['partido'],r['hora'],r['x12'])
    for k in ['g','c','sot','cp','f']:
        if k in r: x=r[k]; print(f" {k}: esp {x['esp']} ({x['esp_l']}+{x['esp_v']}) totL {x['totL']} totV {x['totV']}")
