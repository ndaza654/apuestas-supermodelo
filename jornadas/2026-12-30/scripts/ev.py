import json,sys
from bb import *
mid=sys.argv[1]; Ls={l['n']:l for l in legs(mid)}
x12=F[mid]['x12']
def res(i): return lambda e,s,i=i: None if val(e,'g',0) is None else ((e['g'][0]>e['g'][1]) if (i==0)==(s=='L') else (e['g'][0]<e['g'][1])) if i!=1 else e['g'][0]==e['g'][1]
Ls['Gana L']=dict(n='Gana L',q=x12[0],f=lambda e,s:None if val(e,'g',0) is None else ((e['g'][0]>e['g'][1]) if s=='L' else (e['g'][0]<e['g'][1])))
Ls['Gana V']=dict(n='Gana V',q=x12[2],f=lambda e,s:None if val(e,'g',0) is None else ((e['g'][0]>e['g'][1]) if s=='V' else (e['g'][0]<e['g'][1])))
Ls['L o empate']=dict(n='L o empate',q=None,f=lambda e,s:None if val(e,'g',0) is None else ((e['g'][0]>=e['g'][1]) if s=='L' else (e['g'][0]<=e['g'][1])))
Ls['V o empate']=dict(n='V o empate',q=None,f=lambda e,s:None if val(e,'g',0) is None else ((e['g'][0]>=e['g'][1]) if s=='V' else (e['g'][0]<=e['g'][1])))
for grp in sys.argv[2:]:
    c=[Ls[n] for n in grp.split('+')]
    for l in c:
        s=series(mid,l); l.update(kL=sum(s['L']),nL=len(s['L']),kV=sum(s['V']),nV=len(s['V']),kH=sum(s['H']),nH=len(s['H']))
    j=joint(mid,c); prod=1
    for l in c: prod*= (l['q'] or 1)
    desc=' + '.join('%s@%s[%d/%d,%d/%d,H%d/%d]'%(l['n'],l['q'],l['kL'],l['nL'],l['kV'],l['nV'],l['kH'],l['nH']) for l in c)
    print(desc); print('   prod %.2f conj L %s V %s H %s'%(prod,j['L'],j['V'],j['H']))
