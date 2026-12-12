#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registra en bb/bb_boost_resumen.json los mini BB de 2 patas (formato «mini2») elegidos por los agentes (agentes/<clave>_mini_bb2.json).
Uso: python3 recoleccion/registrar_mini_bb2.py jornadas/AAAA-MM-DD "13:50" "texto de los onces" """
import sys, os, json, glob, datetime
J = sys.argv[1].rstrip('/'); LEIDO = sys.argv[2]; ONCES = sys.argv[3]
R = json.load(open(f'{J}/bb/bb_boost_resumen.json'))
dia = os.path.basename(J)
precios = json.load(open(f'{J}/bb/precios_tarde_1350.json'))['pares']
n = 0
for pth in sorted(glob.glob(f'{J}/agentes/*_mini_bb2.json')):
    clave = os.path.basename(pth)[:-len('_mini_bb2.json')]
    ag = json.load(open(pth)); cand = json.load(open(f'{J}/bb/cand2_{clave}.json'))
    if ag.get('no_arma') or not ag.get('principal'):
        continue
    pool = {p['id']: p for p in cand['pool']}
    ids = [str(i) for i in ag['principal']['ids']]
    patas = [pool[i] for i in ids]
    par = next(z for z in precios[clave] if {p['id'] for p in z['patas']} == set(ids))
    loc, vis = [x.strip() for x in cand['partido'].split(' - ', 1)]
    nom = lambda p: f"{p['ambito']} {p['mercado'].replace('_', ' ')} {p['linea']:g} {p['lado']}"
    hora = (datetime.datetime.fromtimestamp(cand['hora'] / 1000, datetime.timezone.utc) - datetime.timedelta(hours=5)).strftime('%H:%M')
    pp = ag['principal']; cj = par['conjunto']
    ps = [p['p_modelo'] for p in patas]
    c = dict(patas=[nom(p) for p in patas], ids=ids, cuotas_catalogo=[p['precio'] for p in patas], cuotas_cupon=[p['precio'] for p in patas],
             precio_bb=par['precio_real'], precio_producto=par['producto'],
             conjunto=f"{loc} {cj['local'][0]} de {cj['local'][1]} · {vis} {cj['visitante'][0]} de {cj['visitante'][1]} juntos",
             x_de_10='; '.join(f"{nom(p)}: {p['x_local'][0]}/{p['x_local'][1]} y {p['x_visit'][0]}/{p['x_visit'][1]}" for p in patas),
             esperado=[p['esperado'] for p in patas], colchon=[p['colchon'] for p in patas], ev_patas=[p['ev'] for p in patas],
             cumple=False, tipo='principal', tag='principal', monto_sugerido_u=0.25, modo='pedido 10-dic 13:26 (mini BB de 2 patas, tarde 15:00)', formato='mini2',
             p_modelo=par.get('p_modelo'), p_patas=[x for x in ps if x is not None], calidad=ag.get('calidad'), prediccion=pp.get('prediccion'),
             contexto=pp.get('contexto'), rompe=pp.get('rompe'), respaldo=[x.get('respaldo') for x in pp.get('patas', [])],
             alternativa=(ag.get('alternativa') or {}).get('por_que', ''))
    if par.get('p_modelo') is None or any(x is None for x in ps):
        c['sin_modelo'] = 'el modelo no calcula alguna pata o el par'
    else:
        c['p_prudente'] = round(min(par['p_modelo'], 0.95 / par['precio_real']), 3)
    c.setdefault('p_prudente', par.get('p_modelo'))
    R[clave] = dict(partido=cand['partido'], cortos=[loc, vis], hora_bogota=hora, formato='mini2',
                    leido_hora=f'{dia} {LEIDO} (Bogotá): catálogo 13:35 y precio real mc-leg; onces {ONCES}', onces=ONCES,
                    veredicto=f"Mini BB de 2 patas {str(par['precio_real']).replace('.', ',')} real (sin boost); calidad {str(ag.get('calidad','')).upper()}; conjunto {cj['local'][0]}/{cj['local'][1]} y {cj['visitante'][0]}/{cj['visitante'][1]}",
                    nota=pp.get('contexto', ''), combos=[c])
    n += 1
R['leido'] = f'{dia} {LEIDO} (Bogotá)'
json.dump(R, open(f'{J}/bb/bb_boost_resumen.json', 'w'), ensure_ascii=False, indent=1)
print('registrados mini2:', n)
