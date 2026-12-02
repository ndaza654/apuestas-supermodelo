import csv,collections,json,math
# 1) ROI plano por mercado y lado (todas las líneas de equipo calificadas, precio de Betano)
g=collections.defaultdict(lambda:[0,0.0,0.0,0.0])
for x in csv.DictReader(open('registro/lineas.csv',encoding='utf-8-sig'),delimiter=';'):
    if x['jugador'] or x['resultado'] not in('cumplió','falló'): continue
    try:c=float(x['cuota']);pm=float(x['p_mercado'])
    except:continue
    k=(x['mercado'],x['lado']);r=g[k];y=1 if x['resultado']=='cumplió' else 0
    r[0]+=1;r[1]+=(c-1) if y else -1;r[2]+=y;r[3]+=pm
print('## ROI plano por mercado y lado (líneas de equipo, todas las cuotas)')
for k,r in sorted(g.items(),key=lambda t:-t[1][0]):
    if r[0]>=1500: print(f'{k[0]:12s} {k[1]:6s} n={r[0]:6d} acierto={r[2]/r[0]*100:5.1f}% p_mercado={r[3]/r[0]*100:5.1f}% ROI={r[1]/r[0]*100:+6.1f}%')
# 2) sugerencias enviadas: ROI plano por modalidad
S=collections.defaultdict(lambda:[0,0.0,0])
for x in csv.DictReader(open('registro/sugerencias.csv',encoding='utf-8-sig'),delimiter=';'):
    if x['resultado'] not in('cumplió','falló'):continue
    try:c=float(x['cuota'])
    except:continue
    t=x['tipo'];t='Bet Builder' if 'Bet Builder' in t else t
    y=1 if x['resultado']=='cumplió' else 0;r=S[t];r[0]+=1;r[1]+=(c-1) if y else -1;r[2]+=y
print('## Lo que Claude sugirió (sin boost): ROI plano por modalidad')
for k,r in sorted(S.items(),key=lambda t:-t[1][0]):
    if r[0]>=10: print(f'{k:36s} n={r[0]:5d} acierto={r[2]/r[0]*100:5.1f}% ROI={r[1]/r[0]*100:+6.1f}%')
d=json.load(open('registro/aprendizaje_combos.json'));print(list(d.keys()))
for k in ('tasa_por_npatas','por_npatas','reglas'):
    if k in d: print(k,json.dumps(d[k],ensure_ascii=False)[:700])
