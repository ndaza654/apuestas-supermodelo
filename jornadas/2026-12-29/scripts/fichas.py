import json,os,re
R='/home/claude/apuestas-supermodelo'; J=R+'/jornadas/2026-12-29'
B='/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29'
F=json.load(open(B+'/forma.json'))
LIGA={'Premier League':'Inglaterra Premier League','Championship':'Inglaterra Championship','Liga Portugal':'Portugal Primeira Liga'}
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
os.makedirs(J+'/entradas',exist_ok=True); os.makedirs(J+'/flashscore',exist_ok=True)
mapa={}
K=['c','sh','sot','f','off','gk','sv','xg','y','cp']
def conv(e):
    st={k:e.get(k) for k in K if e.get(k) is not None}
    return {'fecha':e['fecha'],'rival':e.get('rival'),'comp':e.get('comp'),'v':e.get('sede'),'mid':e.get('mid'),'g':e.get('g') or [0,0],'stats':st,'fuente':e.get('fuente')}
for line in open(B+'/partidos.txt'):
    mid,par,liga,hora=[x.strip() for x in line.split('|')]
    o=F[mid]; lo,vi=par.split(' - ',1); sl=slug(par)
    inf=json.load(open(f'{B}/info/info_{mid}.json'))
    json.dump({'local':lo,'visitante':vi,'liga':LIGA[liga],'fecha':'2026-12-29 '+hora.split()[0],'estadio':inf.get('estadio'),'cuotas_leidas':'Sin Betano: cuotas de Oddschecker y Flashscore (casas EE. UU.) leídas 29-dic 12:05–14:10 Bogotá','fuente':'recolección en la nube 29-dic'},open(f'{J}/entradas/{sl}.json','w'),ensure_ascii=False,indent=1)
    json.dump({'mid':mid,'local':lo,'visitante':vi,'arbitro':inf.get('arbitro'),'arbitro_pais':inf.get('arbitro_pais'),'estadio':inf.get('estadio'),'capacidad':inf.get('capacidad'),
               'n':[len(o['local']),len(o['visitante'])],'forma':{'local':[conv(e) for e in o['local'] if e.get('g')],'visitante':[conv(e) for e in o['visitante'] if e.get('g')]},'h2h':[conv(e) for e in o['h2h'] if e.get('g') and e.get('c')],
               'once_probable':inf.get('once_probable'),'bajas':inf.get('bajas'),'dudas':inf.get('dudas'),
               'avisos':['tarjetas en y = amarillas; cp = puntos (roja 2)','partidos 1-5 de flashscore.mobi 29-dic; 6-10 de la caché del repo al 22-dic']},open(f'{J}/flashscore/{sl}.json','w'),ensure_ascii=False,indent=1)
    mapa[sl]={'mid':mid,'fs_local':lo,'fs_visit':vi,'betano_id':'','betano':par,'liga':LIGA[liga]}
json.dump(mapa,open(J+'/mapa_partidos.json','w'),ensure_ascii=False,indent=1)
print(len(mapa))
