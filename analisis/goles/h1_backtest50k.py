import json,math,collections,datetime
d=json.load(open('pruebas/backtest/datos.json'))
n=d['n']
def dec(s): return [None if c=='!' else ord(c)-35 for c in s]
gH=dec(d['stats']['gH']);gA=dec(d['stats']['gA'])
od={k:d['odds'][k] for k in d['odds']}
day=[];t=0
for i,x in enumerate(d['dfecha']): t=x if i==0 else t+x; day.append(t)
H=d['h'];A=d['a'];lg=[int(c) for c in d['lg']]
hist=collections.defaultdict(list) # team -> list of (gf,ga)
rows=[]
for i in range(n):
    h,a=H[i],A[i]
    if gH[i] is None or gA[i] is None: continue
    hh=hist[h][-10:];ha=hist[a][-10:]
    if len(hh)==10 and len(ha)==10:
        tot_h=[gf+ga for gf,ga in hh];tot_a=[gf+ga for gf,ga in ha]
        rows.append(dict(i=i,day=day[i],lg=lg[i],gh=gH[i],ga=gA[i],
           u25h=sum(t<=2 for t in tot_h),u25a=sum(t<=2 for t in tot_a),u35h=sum(t<=3 for t in tot_h),u35a=sum(t<=3 for t in tot_a),
           sh=sum(gf>=1 for gf,ga in hh),sa=sum(gf>=1 for gf,ga in ha),
           oh=od['oh'][i]/100,od=od['od'][i]/100,oa=od['oa'][i]/100,o25=od['o25'][i]/100,u25=od['u25'][i]/100))
    hist[h].append((gH[i],gA[i]));hist[a].append((gA[i],gH[i]))
print(len(rows))
yr=lambda r:datetime.date.fromordinal(r['day']+datetime.date(1970,1,1).toordinal()).year
import pickle;pickle.dump(rows,open('/tmp/claude-0/-home-claude/c53d9b89-4877-57c7-835a-ec0c5b00a54b/scratchpad/g/h1.pkl','wb'))
# Under 2.5 con cuota real (u25)
def test(name,f,price_key):
    v=[r for r in rows if f(r) and r[price_key]>1]
    if not v: return
    y=[1 if r['gh']+r['ga']<=2 else 0 for r in v] if price_key=='u25' else None
    roi=sum((r[price_key]-1) if yy else -1 for r,yy in zip(v,y))/len(v)
    imp=sum(1/r[price_key] for r in v)/len(v)
    print(f'{name:48s} n={len(v):6d} acierto={sum(y)/len(v)*100:5.1f}% implícita(sin margen)={imp*100:5.1f}% ROI={roi*100:+5.1f}%')
print('## Under 2.5 con la cuota de cierre (football-data), todas las ligas con dato')
test('todos',lambda r:True,'u25')
for K in (6,7,8):
    test(f'ambos equipos ≥{K} de 10 con 2 goles o menos',lambda r,K=K:r['u25h']>=K and r['u25a']>=K,'u25')
test('ambos ≥7 y cuota 1.30-1.59',lambda r:r['u25h']>=7 and r['u25a']>=7 and 1.30<=r['u25']<1.6,'u25')
test('NO cumple y cuota 1.30-1.59',lambda r:not(r['u25h']>=7 and r['u25a']>=7) and 1.30<=r['u25']<1.6,'u25')
test('cuota 1.30-1.59 todos',lambda r:1.30<=r['u25']<1.6,'u25')
test('cuota 1.60-2.19 y cumple 7',lambda r:r['u25h']>=7 and r['u25a']>=7 and 1.6<=r['u25']<2.2,'u25')
# por temporadas recientes
for y0,y1 in ((2012,2017),(2018,2021),(2022,2026)):
    test(f'cumple7 {y0}-{y1}',lambda r,y0=y0,y1=y1:r['u25h']>=7 and r['u25a']>=7 and y0<=yr(r)<=y1,'u25')
