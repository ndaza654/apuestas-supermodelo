import json,glob,os,re,datetime as dt,sys
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
S2='/mnt/project-files/semana_2026-12-23/_crudo/stats'
C=json.load(open('/mnt/project-files/semana_2026-12-23/_scripts/cache_equipos.json'))
MAP={'Hull':'hullcity','Leeds':'leedsunited','Tottenham':'tottenhamhotspur','Brighton':'brightonhovealbion','Everton':'everton','Manchester City':'manchestercity','Birmingham':'birminghamcity','Southampton':'southampton','West Ham':'westhamunited','Benfica':'benfica','Sporting CP':'sportingcp','Wrexham':'wrexham','Bristol City':'bristolcity','Stoke':'stokecity','Burnley':'burnley','Lincoln':'lincolncity','Derby':'derbycounty','Sheffield Utd':'sheffieldunited','Middlesbrough':'middlesbrough','Bolton':'boltonwanderers','Millwall':'millwall','Portsmouth':'portsmouth','Norwich':'norwichcity','Swansea':'swanseacity','QPR':'queensparkrangers','Watford':'watford','Wolves':'wolverhampton','West Brom':'westbromwichalbion','Preston':'prestonnorthend'}
ST={}
for f in glob.glob(S2+'/st_*.json')+glob.glob(B+'/stats/st_*.json'):
    try: d=json.load(open(f)); ST[d['mid']]=d
    except Exception as e: print('bad',f,e,file=sys.stderr)
def iso(f): return dt.datetime.strptime(f[:10],'%d.%m.%Y').date()
KEYS=['g','c','sh','sot','f','y','cp','off','gk','sv','xg']
def ent(team,m):
    a,b=[x.strip() for x in m['partido'].split(' - ',1)]
    loc = (a==team) if (a==team or b==team) else (team in a)
    mm=re.match(r'(\d+)-(\d+)',m['marcador']); g=[int(mm.group(1)),int(mm.group(2))] if mm else None
    s=ST.get(m['mid']); st=(s or {}).get('stats')
    e={'fecha':str(iso(m['fecha'])),'rival':b if loc else a,'sede':'L' if loc else 'V','mid':m['mid'],'fuente':'mobi'}
    o=lambda v: None if v is None else (v if loc else v[::-1])
    e['g']=o(g)
    if st:
        for k in ['c','sh','sot','f','off','gk','sv','xg','y']: e[k]=o(st.get(k))
        ro=st.get('ro') or [0,0]; ro=o(ro)
        if e['y']: e['cp']=[e['y'][0]+2*(ro[0] or 0), e['y'][1]+2*(ro[1] or 0)]
    return e
def forma(team,ult):
    L=[ent(team,m) for m in ult]
    k=MAP.get(team)
    if k and k in C:
        old=sorted(C[k]['partidos'].values(),key=lambda p:p['fecha'],reverse=True)
        mn=min(x['fecha'] for x in L); fs=set(x['fecha'] for x in L)
        for p in old:
            if len(L)>=10: break
            if p['fecha']>=mn: continue
            if any(abs((dt.date.fromisoformat(p['fecha'])-dt.date.fromisoformat(f)).days)<=1 for f in fs): continue
            st=p.get('stats') or {}
            if not st.get('c'): continue
            e={'fecha':p['fecha'],'rival':p.get('rival'),'comp':p.get('comp'),'mid':p.get('mid'),'g':p.get('g'),'fuente':'repo'}
            for kk in ['c','sh','sot','f','off','gk','sv','xg','y']: e[kk]=st.get(kk)
            r=st.get('r') or st.get('ro') or [0,0]
            if e['y']: e['cp']=[e['y'][0]+2*(r[0] or 0),e['y'][1]+2*(r[1] or 0)]
            L.append(e); fs.add(p['fecha'])
    return L
out={}
for line in open(B+'/partidos.txt'):
    mid,par,liga,hora=[x.strip() for x in line.split('|')]
    h=json.load(open(f'{B}/h2h/h2h_{mid}.json'))
    lo,vi=[x.strip() for x in par.split(' - ',1)]
    fl=forma(h.get('local',lo),h['ultimos_local']); fv=forma(h.get('visitante',vi),h['ultimos_visitante'])
    dd=[ent(h.get('local',lo),m) for m in h.get('h2h',[])[:6]]
    out[mid]=dict(partido=par,liga=liga,hora=hora,local=fl,visitante=fv,h2h=dd,x12=h.get('cuota_1x2_1xbet'),previa=h.get('previa'))
json.dump(out,open(B+'/forma.json','w'),ensure_ascii=False,indent=0)
for mid,o in out.items():
    print(o['partido'], len(o['local']), sum(1 for e in o['local'] if e.get('c')), len(o['visitante']), sum(1 for e in o['visitante'] if e.get('c')), [e['fecha'][5:] for e in o['local']][:10])
