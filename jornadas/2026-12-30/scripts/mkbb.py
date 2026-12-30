import json,math,os
from bb import F
R='/home/claude/apuestas-supermodelo'; J=R+'/jornadas/2026-12-30'
def avg(L,k,i):
    xs=[e[k][i] for e in L if e.get(k) and e[k][i] is not None]; return sum(xs)/len(xs)
def esp(mid,k,amb):
    o=F[mid]; L,V=o['local'],o['visitante']
    el=(avg(L,k,0)+avg(V,k,1))/2; ev=(avg(V,k,0)+avg(L,k,1))/2
    return round({'local':el,'visitante':ev,'total':el+ev}[amb],2)
K={'goles':'g','corners':'c','tarjetas':'cp'}
def combo(mid,patas,cuotas,tipo,xd10,conj,cumple_p,rompe,nota):
    esps=[esp(mid,K[p[1]],p[0]) for p in patas]
    col=[round((e-p[2]) if p[3]=='Más' else (p[2]-e),2) for e,p in zip(esps,patas)]
    prod=round(math.prod(cuotas),2); pago=round(1+1.25*(prod-1),2)
    return dict(patas=[f"{a} {m} {l} {s}" for a,m,l,s in patas],ids=[],cuotas_catalogo=cuotas,cuotas_cupon=cuotas,producto_cupon=prod,precio_producto=prod,precio_bb=None,precio_estimado=True,boost_pct=25,pago_boost=pago,p_equilibrio_boost=round(1/pago,4),tipo=tipo,tag=tipo,formato='bbboost_offline',modo='pedido_usuario_30dic',cumple=bool(prod>=5 and min(cuotas)>=1.5),cumple_patas=cumple_p,x_de_10=xd10,conjunto=conj,esperado=esps,colchon=col,solidez_patas=[1.0 if c=='sí' else 0.5 for c in cumple_p],solidez=round(sum(1.0 if c=='sí' else 0.5 for c in cumple_p)/len(cumple_p),2),p_modelo=None,p_prudente=None,p_stress=None,p_patas=[],sin_modelo='El modelo SM necesita scipy, que no está instalado en esta sesión (instalarlo sigue pendiente con el usuario). Precio real de Betano no leído (el producto es el techo; Betano lo baja si las patas se parecen).',monto_sugerido_u=0.25,rompe=rompe,nota=nota)
SIN='Cuotas: mejor cuota de Oddschecker UK (30-dic 17:12–17:22 UTC), NO Betano (bloqueado en la nube). Tarjetas de Oddschecker cuentan tarjetas; Betano cuenta puntos (amarilla 1, roja 2). Once probable de Flashscore (oficial no leído). Conjunto con recoleccion/bb_conjunto.py (tarjetas solo amarillas); en el chat se dio el conjunto en puntos cuando difiere.'
U='zgn0s2Cm'; V='2kB3CsDD'
uP=combo(U,[('visitante','goles',0.5,'Más'),('total','corners',8.5,'Más'),('visitante','corners',3.5,'Más')],[1.62,1.57,2.1],'principal',
 'visitante goles 0.5 Más: United concede en 9 de 10, Sunderland marca en 6 de 10 (D 0 de 3); total corners 8.5 Más: 7 de 10 y 7 de 10 (D 2 de 3); visitante corners 3.5 Más: United concede 4+ en 6 de 10, Sunderland 4+ en 5 de 10 (D 2 de 3)',
 'Manchester Utd 4 de 10 · Sunderland 3 de 10 (todas las patas a la vez)',['sí','sí','no'],
 'Sunderland sin gol (0 de 3 en directos, 8 bajas incluidas Xhaka, Brobbey y Talbi) o Sunderland encerrado sin córners.',
 'Pedido de Esteven 30-dic 12:04 Bogotá: BB Boost con la mayor probabilidad conjunta, regularidad y contexto. Mejor «X de 10 conjunto» de todas las combinaciones de ≥ 5,00 con patas ≥ 1,50. Contexto: United recibió gol en 9 de sus últimos 10 (2+ en 7); partidos de United con 9+ córners 7 de 10. Punto débil: córners de Sunderland (6 y 5 de 10). '+SIN)
uA=combo(U,[('visitante','goles',0.5,'Más'),('total','corners',8.5,'Más'),('total','tarjetas',4.5,'Más')],[1.62,1.57,2.0],'alternativa',
 'visitante goles 0.5 Más: 9 de 10 y 6 de 10 (D 0 de 3); total corners 8.5 Más: 7 de 10 y 7 de 10 (D 2 de 3); total tarjetas 4.5 Más (puntos): 5 de 10 y 5 de 10 (D 2 de 3)',
 'Manchester Utd 1 de 10 · Sunderland 2 de 10 (bb_conjunto, solo amarillas; en puntos 2 de 10 · 2 de 10)',['sí','sí','no'],
 'Partido con menos de 5 tarjetas pese a Attwell, o Sunderland sin gol.',
 'Alternativa con el árbitro: Attwell 5,05 tarjetas por partido en sus últimos 20 (Más 4,5 en 55 %), 5,70 en los últimos 10 (ValueStats, caché del repo 11-dic). Patas poco parecidas: el precio real debería quedar cerca del producto, pero 5,09 deja poco margen. '+SIN)
vP=combo(V,[('total','tarjetas',4.5,'Más'),('total','corners',9.5,'Más'),('local','corners',4.5,'Más')],[2.1,1.53,1.64],'principal',
 'total tarjetas 4.5 Más (puntos): 6 de 10 y 5 de 9 (D 1 de 3); total corners 9.5 Más: 6 de 10 y 9 de 10 (D 2 de 3); local corners 4.5 Más: Villa 5+ en 7 de 10, Liverpool concede 5+ en 6 de 10 (D 1 de 3)',
 'Aston Villa 4 de 10 · Liverpool 2 de 9 (bb_conjunto, solo amarillas; en puntos 4 de 10 · 3 de 9)',['no','no','sí'],
 'Partido limpio de Madley (Más 4,5 solo en 30 % de sus últimos 20) o Liverpool que domina y Villa sin córners.',
 'Contexto: Villa 5.º a 2 puntos de Liverpool, invicto en 13 de Premier; Madley 4,75 amarillas por partido en Premier 26/27 (3,70 tarjetas en sus últimos 20). Se descartó Goles Menos 3,5 + Liverpool Menos 1,5 + Tarjetas Más 3,5 (conjunto 6 de 10 · 3 de 9) porque los directos lo contradicen: 4,8 goles de media en los últimos 9 en Villa Park y Liverpool marcó 2+ en sus últimas 9 visitas (previa de Flashscore). Punto débil: tarjetas Más 4,5. '+SIN)
vA=combo(V,[('total','tarjetas',3.5,'Más'),('total','corners',9.5,'Más'),('local','corners',4.5,'Más'),('visitante','corners',4.5,'Más')],[1.5,1.53,1.64,1.62],'alternativa',
 'total tarjetas 3.5 Más (puntos): 9 de 10 y 6 de 9 (D 2 de 3); total corners 9.5 Más: 6 de 10 y 9 de 10; local corners 4.5 Más: 7 de 10 y 6 de 10; visitante corners 4.5 Más: 6 de 10 y 7 de 10 (D 2 de 3)',
 'Aston Villa 3 de 10 · Liverpool 1 de 9 (bb_conjunto, solo amarillas; en puntos 3 de 10 · 2 de 9)',['sí','no','no','no'],
 'Pocos córners: tres patas de córners caen juntas.',
 'Alternativa de 4 patas con tarjetas Más 3,5 (la pata más regular, 15 de 19) y córners repartidos; Betano bajará el precio por las 3 patas de córners (producto 6,10). '+SIN)
out={'leido':'Cuotas de otra casa (Oddschecker UK y Flashscore EE. UU.) leídas 30-dic 12:10–12:25 Bogotá; sin precio real Betano'}
for k,par,cortos,h,P,A in [('manchester-utd-sunderland__bbboost','Manchester Utd - Sunderland',['Manchester Utd','Sunderland'],'14:30',uP,uA),('aston-villa-liverpool__bbboost','Aston Villa - Liverpool',['Aston Villa','Liverpool'],'15:15',vP,vA)]:
    out[k]=dict(partido=par,cortos=cortos,hora_bogota=h,formato='bbboost_offline',leido_hora='2026-12-30 12:55 Bogotá: armado con los últimos 10 de cada equipo y 3 directos con estadísticas; once probable, oficial no leído',
        promo='BB Boost (cupón del usuario 30-dic 12:02): Mejora Diaria 25 %, cuota total ≥ 5,00 y cada selección ≥ 1,50',
        veredicto=f"BB Boost {len(P['patas'])} patas, producto {P['producto_cupon']} (precio real Betano sin leer): cumple por producto; conjunto {P['conjunto'].split(' (')[0]}",
        nota=P['nota'],combos=[P,A])
os.makedirs(J+'/bb',exist_ok=True)
json.dump(out,open(J+'/bb/bb_boost_resumen.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:[(c['producto_cupon'],c['esperado'],c['colchon']) for c in v['combos']] for k,v in out.items() if k!='leido'}))
