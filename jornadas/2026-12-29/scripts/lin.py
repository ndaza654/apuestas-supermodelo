import json,glob,os
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
A=json.load(open(B+'/analisis.json'))
def fnum(x):
    try: return float(x)
    except: return None
def hit(vals,line,over): 
    v=[x for x in vals if x is not None]; return sum((x>line) if over else (x<line) for x in v),len(v)
out=[]
for mid,r in A.items():
    cand=[]
    oc=B+f'/cuotas/oc_{mid}.json'
    if os.path.exists(oc):
        for m in json.load(open(oc)).get('mercados',[]):
            k={'corners':'c','tarjetas':'cp'}.get(m.get('tipo'))
            if not k or m.get('ambito','total')!='total' or k not in r: continue
            for l in m.get('lineas',[]):
                for side in ['over','under']:
                    s=l.get(side)
                    if not s: continue
                    q=fnum(s.get('mejor'))
                    if not q: continue
                    h1=hit(r[k]['totL'],l['linea'],side=='over'); h2=hit(r[k]['totV'],l['linea'],side=='over')
                    p=(h1[0]+h2[0])/max(1,h1[1]+h2[1])
                    cand.append(dict(m=m['tipo'],lado=side,linea=l['linea'],q=q,casa=s.get('casas_mejor'),esp=r[k]['esp'],L=h1,V=h2,p=round(p,2),ev=round(p*q-1,2)))
    fs=B+f'/cuotas/fs_{mid}.json'
    if os.path.exists(fs):
        d=json.load(open(fs))
        for l in d.get('ou',[]):
            if l['linea'] not in (1.5,2.5,3.5): continue
            for side in ['over','under']:
                qs=[(fnum(c.get(side)),c['casa']) for c in l['casas'] if fnum(c.get(side)) and '*' not in c['casa']]
                if not qs: continue
                q,casa=max(qs)
                h1=hit(r['g']['totL'],l['linea'],side=='over'); h2=hit(r['g']['totV'],l['linea'],side=='over')
                p=(h1[0]+h2[0])/max(1,h1[1]+h2[1])
                cand.append(dict(m='goles',lado=side,linea=l['linea'],q=q,casa=casa,esp=r['g']['esp'],L=h1,V=h2,p=round(p,2),ev=round(p*q-1,2)))
    cand.sort(key=lambda c:-c['ev'])
    out.append((mid,r['partido'],r['hora'],cand))
json.dump(out,open(B+'/candidatas.json','w'),ensure_ascii=False)
for mid,p,h,c in out:
    print('\n##',p,h)
    for x in c[:6]: print('  ',x)
