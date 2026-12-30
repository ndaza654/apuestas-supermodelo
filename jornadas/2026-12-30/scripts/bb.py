import json,itertools,sys
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXAQtfx8j4HgCs7vWaNJbnmu/dia_2026-12-30'
F=json.load(open(B+'/forma.json'))
def odds(mid):
    d=json.load(open(f'{B}/cuotas/oc3_{mid}.json')); o={}
    for m in d['mercados']:
        for l in m['lineas']: o[(m['mercado'],l['sel'])]=l['dec']
    return o
# leg: (name, fn(entry_from_team_perspective, is_local_team)->bool, market key, sel)
def val(e,k,i):
    v=e.get(k); 
    if not v or v[i] is None: return None
    return v[i]
def tot(e,k):
    a,b=val(e,k,0),val(e,k,1)
    return None if a is None or b is None else a+b
def legs(mid):
    o=odds(mid); L=[]
    def add(nm,mk,sel,f):
        q=o.get((mk,sel))
        if q: L.append(dict(n=nm,mk=mk,sel=sel,q=q,f=f))
    for ln in [1.5,2.5,3.5,4.5]:
        add(f'Goles Más {ln}','Total Goals Over/Under',f'Over {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t>ln)(tot(e,'g')))
        add(f'Goles Menos {ln}','Total Goals Over/Under',f'Under {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t<ln)(tot(e,'g')))
    for side,mk,idx in [('L','Total Home Goals',0),('V','Total Away Goals',1)]:
        for ln in [0.5,1.5,2.5]:
            for lado,op in [('Más','Over'),('Menos','Under')]:
                def f(e,s,ln=ln,side=side,lado=lado):
                    i=0 if s==side else 1   # team's own goals if it's that team's match, else rival's goals = goals conceded by the other team
                    v=val(e,'g',i)
                    return None if v is None else (v>ln if lado=='Más' else v<ln)
                add(f'Goles {side} {lado} {ln}',mk,f'{op} {ln}',f)
    add('Ambos marcan Sí','Both Teams To Score','Yes',lambda e,s:None if val(e,'g',0) is None else (e['g'][0]>0 and e['g'][1]>0))
    add('Ambos marcan No','Both Teams To Score','No',lambda e,s:None if val(e,'g',0) is None else not(e['g'][0]>0 and e['g'][1]>0))
    for ln in [7.5,8.5,9.5,10.5,11.5,12.5]:
        add(f'Córners Más {ln}','Total Corners',f'Over {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t>ln)(tot(e,'c')))
        add(f'Córners Menos {ln}','Total Corners',f'Under {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t<ln)(tot(e,'c')))
    for side,mk in [('L','Total Home Corners'),('V','Total Away Corners')]:
        for ln in [1.5,2.5,3.5,4.5,5.5,6.5,7.5]:
            for lado,op in [('Más','Over'),('Menos','Under')]:
                def f(e,s,ln=ln,side=side,lado=lado):
                    i=0 if s==side else 1
                    v=val(e,'c',i)
                    return None if v is None else (v>ln if lado=='Más' else v<ln)
                add(f'Córners {side} {lado} {ln}',mk,f'{op} {ln}',f)
    for ln in [2.5,3.5,4.5,5.5]:
        add(f'Tarjetas Más {ln}','Total Cards',f'Over {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t>ln)(tot(e,'cp')))
        add(f'Tarjetas Menos {ln}','Total Cards',f'Under {ln}',lambda e,s,ln=ln:(lambda t:None if t is None else t<ln)(tot(e,'cp')))
    return L
def h2hflip(e,loc):  # h2h entries are oriented to local team already (ent(local))
    return e
def series(mid,leg):
    o=F[mid]; out={}
    for s in ['L','V']:
        r=[leg['f'](e,s) for e in o['local' if s=='L' else 'visitante']]
        out[s]=[x for x in r if x is not None]
    out['H']=[x for x in (leg['f'](e,'L') for e in o['h2h']) if x is not None]
    return out
def joint(mid,lg):
    o=F[mid]; res={}
    for s in ['L','V']:
        ok=n=0
        for e in o['local' if s=='L' else 'visitante']:
            r=[l['f'](e,s) for l in lg]
            if None in r: continue
            n+=1; ok+=all(r)
        res[s]=(ok,n)
    ok=n=0
    for e in o['h2h']:
        r=[l['f'](e,'L') for l in lg]
        if None in r: continue
        n+=1; ok+=all(r)
    res['H']=(ok,n); return res
if __name__=='__main__':
    mid=sys.argv[1]; Ls=legs(mid); P=F[mid]['partido']; print('##',P)
    good=[]
    for l in Ls:
        s=series(mid,l); kL,nL=sum(s['L']),len(s['L']); kV,nV=sum(s['V']),len(s['V']); kH,nH=sum(s['H']),len(s['H'])
        p=(kL+kV)/max(1,nL+nV); l.update(kL=kL,nL=nL,kV=kV,nV=nV,kH=kH,nH=nH,p=p)
        if l['q']>=1.5: print(f"  {l['n']:24s} @{l['q']:<5} L {kL}/{nL} V {kV}/{nV} H {kH}/{nH} p {p:.2f} ev {p*l['q']-1:+.2f}")
        if l['q']>=1.5 and kL+kV>=int(sys.argv[2]) and min(kL,kV)>=4: good.append(l)
    print('\n solid legs (>=6 both):',[x['n'] for x in good])
    def fam(n): return n.split()[0]+(' '+n.split()[1] if n.split()[1] in ('L','V') else '')
    combos=[]
    for k in (2,3,4):
        for c in itertools.combinations(good,k):
            fams=[fam(x['n']) for x in c]
            if len(set(fams))<k: continue
            # avoid BTTS + goals ambiguity: allow but mark
            prod=1
            for x in c: prod*=x['q']
            if prod<5.0 or prod>9: continue
            j=joint(mid,c); jt=j['L'][0]+j['V'][0]
            pind=1
            for x in c: pind*=x['p']
            combos.append((jt,j,prod,pind,[x['n']+'@'+str(x['q']) for x in c]))
    combos.sort(key=lambda z:(-z[0],-z[3]))
    for z in combos[:25]: print(f"  conj L {z[1]['L']} V {z[1]['V']} H {z[1]['H']} prod {z[2]:.2f} p_ind {z[3]:.3f} |", ' + '.join(z[4]))
