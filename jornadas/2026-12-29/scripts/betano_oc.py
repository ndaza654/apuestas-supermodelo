# Convierte las cuotas de Oddschecker/Flashscore del 29-dic al formato betano/<clave>.json que lee recoleccion/armar_entrada.py.
# NO son de Betano: meta.fuente lo dice. Mejor cuota disponible por selección.
import json,os,re,glob
R='/home/claude/apuestas-supermodelo'; J=R+'/jornadas/2026-12-29'
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def dec(x):
    try: return round(float(x),2)
    except: pass
    m=re.match(r'\s*(\d+)\s*/\s*(\d+)',str(x or ''))
    return round(int(m.group(1))/int(m.group(2))+1,2) if m else None
HORA={'13:00':'18:00','14:30':'19:30','14:45':'19:45','15:00':'20:00','15:15':'20:15','15:45':'20:45'}
os.makedirs(J+'/betano',exist_ok=True)
rep={}
for line in open(B+'/partidos.txt'):
    mid,par,liga,hora=[x.strip() for x in line.split('|')]
    lo,vi=par.split(' - ',1); sl=slug(par)
    L={}  # (mercado,ambito,linea)->{'mas':..,'menos':..}
    def put(m,a,l,side,q):
        if q is None or l is None: return
        k=(m,a,float(l)); d=L.setdefault(k,{})
        d[side]=max(d.get(side,0),q)
    U={}
    # oc_: corners total todas casas, tarjetas principal
    f=f'{B}/cuotas/oc_{mid}.json'
    if os.path.exists(f):
        for mk in json.load(open(f)).get('mercados',[]):
            t={'corners':'corners','tarjetas':'tarjetas','goles':'goles'}.get(mk.get('tipo'))
            if not t: continue
            a=mk.get('ambito','total')
            for l in mk.get('lineas',[]):
                for s,side in (('over','mas'),('under','menos')):
                    if l.get(s): put(t,a,l['linea'],side,dec(l[s].get('mejor')))
    # fs_: goles O/U y btts (casas EE. UU., sin tachadas)
    f=f'{B}/cuotas/fs_{mid}.json'
    if os.path.exists(f):
        d=json.load(open(f))
        for l in d.get('ou',[]):
            for c in l.get('casas',[]):
                if '*' in c.get('casa',''): continue
                put('goles','total',l['linea'],'mas',dec(c.get('over'))); put('goles','total',l['linea'],'menos',dec(c.get('under')))
        for c in d.get('btts',[]) or []:
            if '*' in c.get('casa',''): continue
            for s,k in (('si','Sí'),('no','No')):
                q=dec(c.get(s))
                if q: U[('ambos',k)]=max(U.get(('ambos',k),0),q)
    # oc3_: resúmenes de Oddschecker
    f=f'{B}/cuotas/oc3_{mid}.json'
    if os.path.exists(f):
        for mk in json.load(open(f)).get('mercados',[]):
            n=mk.get('mercado','').lower()
            if 'both teams' in n:
                for l in mk.get('lineas',[]):
                    s=l.get('sel','').lower(); q=dec(l.get('dec') or l.get('frac'))
                    if q and s.startswith('yes'): U[('ambos','Sí')]=max(U.get(('ambos','Sí'),0),q)
                    if q and s.startswith('no'): U[('ambos','No')]=max(U.get(('ambos','No'),0),q)
                continue
            if any(x in n for x in ['1st half','2nd half','exact','first','last','half']): continue
            t='goles' if 'goal' in n else 'corners' if 'corner' in n else 'tarjetas' if ('card' in n or 'booking' in n) else None
            if not t or 'point' in n: continue
            a='local' if 'home' in n else 'visitante' if 'away' in n else 'total'
            for l in mk.get('lineas',[]):
                m=re.match(r'(over|under)\s+([\d.]+)',l.get('sel','').lower())
                if not m: continue
                put(t,a,float(m.group(2)),'mas' if m.group(1)=='over' else 'menos',dec(l.get('dec') or l.get('frac')))
    lineas=[dict(mercado=k[0],ambito=k[1],linea=k[2],**v) for k,v in sorted(L.items())]
    unicos=[]
    if U: unicos.append(dict(mercado='ambos',opciones={'si':U.get(('ambos','Sí')),'no':U.get(('ambos','No'))}))
    h=json.load(open(f'{B}/h2h/h2h_{mid}.json')); x=h.get('cuota_1x2_1xbet')
    if x: unicos.append(dict(mercado='resultado',opciones={'1':x[0],'X':x[1],'2':x[2]},fuente='1xBet en flashscore.mobi'))
    meta=dict(local=lo,visitante=vi,inicio_utc=f"2026-12-29T{HORA[hora.split()[0]]}:00.000Z",betano_id='',region={'Liga Portugal':'Portugal'}.get(liga,'Inglaterra'),liga=liga,n_mercados=len(lineas)+len(unicos),cuotas_leidas='2026-12-29T17:05Z/19:20Z',fuente='NO es Betano: mejor cuota de Oddschecker UK (córners, tarjetas, goles por equipo, ambos marcan) y Flashscore casas EE. UU. (goles). Betano bloquea el navegador en la nube.')
    json.dump(dict(meta=meta,betano=dict(lineas=lineas,unicos=unicos)),open(f'{J}/betano/{sl}.json','w'),ensure_ascii=False,indent=0)
    rep[par]=(len(lineas),len(unicos),sorted({(x['mercado'],x['ambito']) for x in lineas}))
for k,v in rep.items(): print(k,v)
