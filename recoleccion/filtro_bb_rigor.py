# Prueba del 15-dic: ¿subir la regularidad mínima y el colchón separa el acierto del precio? Uso: python3 recoleccion/filtro_bb_rigor.py
import sys; sys.path.insert(0,'recoleccion')
import filtro_bb as F
filas=F.cargar(True)
cal=[r for r in filas if r['_k'] and r['_k']['cuota'] and r['resultado'] in ('cumplió','falló')]
def x(r,k):
    try: return int(r[k].split(' de ')[0]), int(r[k].split(' de ')[1])
    except: return 0,0
def cr(r):
    c=F.num(r['colchon']); l=F.num(r['linea']) or 1
    return None if c is None else c/max(l,1)
def show(t,L):
    s=F.resumen(L)
    if s['n']<30: print(f"{t:55s} n={s['n']}"); return
    print(f"{t:55s} n={s['n']:5d} acierto {s['tasa']*100:5.1f}% precio {s['precio_dice']*100:5.1f}% dif {s['dif_pts']:+5.1f} cuota {s['cuota_media']:.2f} ROI {s['roi_plano']*100:+5.1f}%  IC {s['ic95'][0]*100:.0f}-{s['ic95'][1]*100:.0f}")
for K in (7,8,9,10):
    A=[r for r in cal if min(x(r,'reg_local')[0],x(r,'reg_visitante')[0])>=K and x(r,'reg_local')[1]>=10 and x(r,'reg_visitante')[1]>=10 and F.num(r['colchon']) and F.num(r['colchon'])>0]
    show(f"ambos ≥ {K} de 10 + colchón>0",A)
    for cm in (0.10,0.20,0.30):
        B=[r for r in A if cr(r) is not None and cr(r)>=cm]
        show(f"   … y colchón relativo ≥ {int(cm*100)} %",B)
    C=[r for r in A if r['_k']['contexto'] and r['_k']['sin_alerta']]
    show(f"   … + contexto a favor y sin alerta",C)
