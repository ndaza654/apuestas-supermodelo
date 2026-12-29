import json,os,shutil,csv,io,glob
R='/home/claude/apuestas-supermodelo'
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
J=R+'/jornadas/2026-12-29'
os.makedirs(J,exist_ok=True)
dst=J+'/recoleccion_nube'
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(B,dst,ignore=shutil.ignore_patterns('_scripts'))
os.makedirs(J+'/scripts',exist_ok=True)
for f in glob.glob('/home/user/sc/*.py'):
    if not f.endswith('repo.py'): shutil.copy(f,J+'/scripts/')
LIGA={'Premier League':'Inglaterra Premier League','Championship':'Inglaterra Championship','Liga Portugal':'Portugal Primeira Liga'}
P={}
for l in open(B+'/partidos.txt'):
    mid,par,liga,hora=[x.strip() for x in l.split('|')]; P[mid]=(par,LIGA[liga],'2026-12-29 '+hora.split()[0])
C=json.load(open(B+'/candidatas.json'))
MER={'corners':'corners','tarjetas':'tarjetas','goles':'goles'}
cols='jornada;partido;liga;hora_partido;cuotas_leidas;mercado;ambito;jugador;titular;linea;lado;cuota;esperado;colchon;reg_local;reg_visitante;directos;cumple_ficha;p_modelo;p_mercado;p_simulacion;ev_modelo;alerta_modelo;sistemas_partido;apostada;stake;resultado;cuota_cierre;nota'.split(';')
rows=[]
for mid,par,hora,cand in C:
    pa,li,ho=P[mid]
    for c in cand:
        casa=c['casa'] if isinstance(c['casa'],str) else ', '.join(c['casa'] or [])
        src='Flashscore (casas EE. UU.)' if c['m']=='goles' else 'Oddschecker'
        rows.append(dict(jornada='2026-12-29',partido=pa,liga=li,hora_partido=ho,cuotas_leidas='2026-12-29T17:10Z',mercado=MER[c['m']],ambito='total',linea=str(c['linea']),lado='Más' if c['lado']=='over' else 'Menos',cuota=str(c['q']),esperado=str(c['esp']),colchon=str(round((c['esp']-c['linea']) if c['lado']=='over' else (c['linea']-c['esp']),2)),reg_local=f"{c['L'][0]} de {c['L'][1]}",reg_visitante=f"{c['V'][0]} de {c['V'][1]}",cumple_ficha='sí' if c['L'][0]>=0.7*c['L'][1] and c['V'][0]>=0.7*c['V'][1] else 'no',p_modelo=str(c['p']),p_mercado=str(round(1/c['q'],4)),ev_modelo=str(c['ev']),nota=f"recolección en la nube 29-dic (sin Betano); cuota mejor de {src}: {casa}; p = aciertos combinados de los últimos 10; tarjetas en puntos (amarilla 1, roja 2)"))
JR=json.load(open(B+'/jugadores_resumen.json'))
oc={}
for mid in JR:
    f=f'{B}/cuotas/oc2_{mid}.json'
    if os.path.exists(f):
        for m in json.load(open(f))['mercados']:
            for p in m.get('jugadores',[]): oc.setdefault(mid,{}).setdefault(p['jugador'],{})[p['linea']]=p['mejor']
for mid,rs in JR.items():
    pa,li,ho=P[mid]; lo=pa.split(' - ')[0]
    for r in rs:
        for lin,key in (('1','o1'),('2','o2')):
            if not r.get(key): continue
            k=int(r['r'+lin].split('/')[0]); n=int(r['r'+lin].split('/')[1])
            full=[o for o in oc.get(mid,{}) if o.split()[-1].lower()==r['j'].split()[0].lower()] or [r['j']]
            rows.append(dict(jornada='2026-12-29',partido=pa,liga=li,hora_partido=ho,cuotas_leidas='2026-12-29T17:38Z',mercado='jugador:al_arco',ambito='local' if r['eq']==lo else 'visitante',jugador=full[0],linea=lin,lado='Más',cuota=str(r[key]),reg_local=f"{k} de {n}",cumple_ficha='sí' if n>=4 and k>=0.7*n else 'no',p_modelo=str(round(k/n,3)),p_mercado=str(round(1/r[key],4)),ev_modelo=str(r['ev'+lin]),nota=f"recolección en la nube 29-dic; Flashscore Player stats de sus últimos {n} partidos; cuota mejor de Oddschecker (casa no visible)"))
with open(R+'/registro/lineas.csv','a',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter=';',lineterminator='\r\n',extrasaction='ignore')
    for r in rows: w.writerow({c:r.get(c,'') for c in cols})
print(len(rows),'filas')
# sugerencias enviadas
S=[('Wrexham - Blackburn','corners','total','9.5','Menos',2.0,'Córners Menos 9.5',0.6,'13:00'),
('Hull - Leeds','corners','total','8.5','Más',1.52,'Córners Más 8.5',0.75,'14:30'),
('Hull - Leeds','goles','total','2.5','Menos',1.80,'Goles Menos 2.5',0.65,'14:30'),
('Hull - Leeds','jugador:al_arco','local','1','Más',1.80,'Belloumi tiros al arco 1+',0.8,'14:30'),
('Tottenham - Brighton','goles','total','2.5','Menos',2.10,'Goles Menos 2.5',0.7,'14:30'),
('Tottenham - Brighton','corners','total','10.5','Menos',1.83,'Córners Menos 10.5',0.65,'14:30'),
('Tottenham - Brighton','jugador:al_arco','visitante','1','Más',1.60,'Kostoulas tiros al arco 1+ (reemplaza a Maddison, suplente)',0.8,'14:30'),
('Middlesbrough - Bolton','corners','total','10.5','Menos',2.0,'Córners Menos 10.5',0.65,'14:45'),
('Middlesbrough - Bolton','goles','total','2.5','Menos',2.75,'Goles Menos 2.5',0.55,'14:45'),
('Bristol City - Stoke','corners','total','10.5','Más',2.10,'Córners Más 10.5',0.6,'14:45'),
('West Brom - Preston','corners','total','10.5','Más',1.80,'Córners Más 10.5',0.6,'14:45'),
('West Brom - Preston','tarjetas','total','4.5','Más',2.38,'Tarjetas Más 4.5',0.55,'14:45'),
('Derby - Sheffield Utd','tarjetas','total','4.5','Menos',1.83,'Tarjetas Menos 4.5',0.55,'14:45'),
('Millwall - Portsmouth','tarjetas','total','4.5','Más',2.20,'Tarjetas Más 4.5',0.5,'14:45'),
('Swansea - QPR','corners','total','9.5','Más',1.75,'Córners Más 9.5',0.6,'14:45'),
('Norwich - Charlton','goles','total','1.5','Más',1.21,'Goles Más 1.5 (protección)',1.0,'14:45'),
('Birmingham - Cardiff','corners','total','10.5','Más',1.80,'Córners Más 10.5',0.6,'15:00'),
('Everton - Manchester City','tarjetas','total','3.5','Más',1.73,'Tarjetas Más 3.5',0.59,'15:15'),
('Everton - Manchester City','jugador:al_arco','visitante','2','Más',1.73,'Haaland tiros al arco 2+',1.0,'15:15'),
('Everton - Manchester City','goles','total','2.5','Más',1.58,'Goles Más 2.5',0.75,'15:15'),
('Southampton - West Ham','corners','total','10.5','Más',1.84,'Córners Más 10.5',0.65,'15:15'),
('Benfica - Sporting CP','jugador:al_arco','local','2','Más',2.0,'Pavlidis tiros al arco 2+',1.0,'15:45'),
('Benfica - Sporting CP','jugador:al_arco','local','1','Más',1.73,'Schjelderup tiros al arco 1+',1.0,'15:45')]
sug=[]
for pa,me,am,li,la,q,t,p,h in S:
    clave=[pa,me,am,li,la]
    sug.append(dict(tipo='sencilla',etiqueta='mejor línea del partido',nombre=t,partidos=pa,cuota=q,p=p,p_modelo=p,patas=[dict(partido=pa,texto=t,cuota=q,clave=clave)]))
json.dump(dict(jornada='2026-12-29',entrega='recolección y mejores líneas (29-dic 12:35–13:35)',p_es='p = aciertos de los últimos 10 (jugadores: últimos 4–5)',nota='Cuotas de Oddschecker y Flashscore (sin Betano); jugadores con Flashscore Player stats.',sugerencias=sug),open(J+'/sugerencias.json','w'),ensure_ascii=False,indent=1)
print(len(sug),'sugerencias')
