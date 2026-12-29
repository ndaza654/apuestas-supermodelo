import json,glob,os,re,unicodedata
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
def n(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
def num(x):
    try: return float(x)
    except: return 0.0
def g(v,k):
    for kk,vv in v.items():
        if kk.split(': ')[-1]==k: return vv
    return None
J={}
for f in glob.glob(B+'/jug/j_*.json'):
    d=json.load(open(f)); J[d['mid']]=d
res={}
for mid in ['hMlqPKdJ','GWmGwKBC','CrmTS2cf','Ig5PpyyA']:
    h=json.load(open(f'{B}/h2h/h2h_{mid}.json'))
    oc=json.load(open(f'{B}/cuotas/oc2_{mid}.json')) if os.path.exists(f'{B}/cuotas/oc2_{mid}.json') else {'mercados':[]}
    odds={}
    for m in oc['mercados']:
        for p in m.get('jugadores',[]): odds.setdefault(p['jugador'],{})[p['linea']]=p['mejor']
    tab={}
    for side,team in [('ultimos_local',h['local']),('ultimos_visitante',h['visitante'])]:
        for m in h[side]:
            d=J.get(m['mid'])
            if not d: continue
            a,b=[x.strip() for x in m['partido'].split(' - ',1)]
            lado='local' if a==team else 'visitante'
            for p in d['jugadores']:
                if p.get('equipo')!=lado: continue
                v=p.get('valores',{}); mn=num(p.get('min') or g(v,'Minutes played'))
                sot=num(g(v,'Shots on target')); sh=num(g(v,'Total shots'))
                t=tab.setdefault((team,p['jugador']),{'pj':0,'min':0,'sot':[],'sh':[]})
                t['pj']+=1; t['min']+=mn; t['sot'].append(int(sot)); t['sh'].append(int(sh))
    rows=[]
    for (team,pl),t in tab.items():
        sur=n(pl.split()[0]) if pl else ''
        oname=[o for o in odds if n(o.split()[-1])==sur or n(o).endswith(sur)]
        o=odds.get(oname[0]) if oname else {}
        k1=sum(x>=1 for x in t['sot']); k2=sum(x>=2 for x in t['sot'])
        rows.append(dict(eq=team,j=pl,pj=t['pj'],min=int(t['min']),sot=t['sot'],sh=t['sh'],r1=f"{k1}/{t['pj']}",r2=f"{k2}/{t['pj']}",o1=o.get('1+'),o2=o.get('2+'),ev1=round(k1/t['pj']*o['1+']-1,2) if o.get('1+') else None,ev2=round(k2/t['pj']*o['2+']-1,2) if o.get('2+') else None))
    rows.sort(key=lambda r:-(sum(r['sot'])/max(1,r['pj'])))
    res[mid]=rows
    print('\n##',h['local'],'-',h['visitante'])
    for r in rows[:14]: print('  ',r)
json.dump(res,open(B+'/jugadores_resumen.json','w'),ensure_ascii=False)
