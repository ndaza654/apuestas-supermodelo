import json,glob,os,re,unicodedata,sys
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXAQtfx8j4HgCs7vWaNJbnmu/dia_2026-12-30'
O='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
def n(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
def num(x):
    try: return float(x)
    except: return 0.0
def g(v,k):
    for kk,vv in v.items():
        if kk.split(': ')[-1]==k: return vv
    return None
J={}
for f in glob.glob(O+'/jug/j_*.json')+glob.glob(B+'/jug/j_*.json'):
    d=json.load(open(f)); J[d['mid']]=d
res={}
for mid in sys.argv[1:]:
    h=json.load(open(f'{B}/h2h/h2h_{mid}.json')); info=json.load(open(f'{B}/info/info_{mid}.json'))
    oc=json.load(open(f'{B}/cuotas/oc2_{mid}.json'))
    odds={}
    for m in oc['mercados']:
        for p in m.get('jugadores',[]): odds.setdefault(p['jugador'],{})[p['linea']]=p.get('mejor')
    rows=[]
    for side,team,key in [('ultimos_local',h['local'],'local'),('ultimos_visitante',h['visitante'],'visitante')]:
        xi=info['once_probable'][key]; tab={}
        for m in h[side]:
            d=J.get(m['mid'])
            if not d: print('falta',m['mid']); continue
            a,b=[x.strip() for x in m['partido'].split(' - ',1)]
            lado='local' if a==team else 'visitante'
            for p in d['jugadores']:
                if p.get('equipo')!=lado: continue
                v=p.get('valores',{}); mn=num(p.get('min') or g(v,'Minutes played'))
                t=tab.setdefault(p['jugador'],{'pj':0,'min':0,'sot':[],'sh':[]})
                t['pj']+=1;t['min']+=mn;t['sot'].append(int(num(g(v,'Shots on target'))));t['sh'].append(int(num(g(v,'Total shots'))))
        for pl in xi:
            sur=n(pl.replace('(G)','').split()[0])
            k=[x for x in tab if n(x.split()[0])==sur]
            t=tab.get(k[0]) if k else None
            on=[o for o in odds if n(o).find(sur)>=0]
            o=odds.get(on[0],{}) if on else {}
            if t: rows.append((team,pl,t['pj'],int(t['min']),t['sot'],t['sh'],sum(x>=1 for x in t['sot']),sum(x>=2 for x in t['sot']),o.get('1+'),o.get('2+')))
            else: rows.append((team,pl,'sin historial',o.get('1+'),o.get('2+')))
    print('##',h['local'],'-',h['visitante'])
    for r in rows: print('  ',r)
    res[mid]=rows
json.dump(res,open(B+'/jugadores_resumen.json','w'),ensure_ascii=False,default=str)
