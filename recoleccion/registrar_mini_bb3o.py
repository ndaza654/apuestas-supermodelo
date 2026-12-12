#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registra en bb/bb_boost_resumen.json los mini BB cuota27 (3 patas) elegidos por los agentes (agentes/<clave>_mini_bb3o.json) con bb/cand3o_<clave>.json.
Precio = producto de cuotas (estimado: no se releyó Betano). Uso: python3 recoleccion/registrar_mini_bb3o.py jornadas/AAAA-MM-DD "texto de lectura" """
import sys, os, json, glob, datetime
J = sys.argv[1].rstrip('/'); LECT = sys.argv[2]
R = json.load(open(f'{J}/bb/bb_boost_resumen.json')); dia = os.path.basename(J); n = 0
for pth in sorted(glob.glob(f'{J}/agentes/*_mini_bb3o.json')):
    clave = os.path.basename(pth)[:-len('_mini_bb3o.json')]
    ag = json.load(open(pth)); cd = json.load(open(f'{J}/bb/cand3o_{clave}.json'))
    if ag.get('no_arma') or not ag.get('principal') or ag['principal'].get('trio') is None:
        continue
    z = cd['trios'][ag['principal']['trio']]; P = z['patas']; loc, vis = cd['local'], cd['visitante']
    nom = lambda p: f"{p['ambito']} {p['mercado'].replace('_', ' ')} {p['linea']:g} {p['lado']}"
    hora = (datetime.datetime.fromisoformat(cd['inicio_utc'].replace('Z', '+00:00')) - datetime.timedelta(hours=5)).strftime('%H:%M')
    cj = z['conjunto']; pm = z.get('p_modelo'); pp = ag['principal']
    c = dict(patas=[nom(p) for p in P], cuotas_catalogo=[p['precio'] for p in P], cuotas_cupon=[p['precio'] for p in P], precio_producto=z['producto'], precio_estimado=True,
             conjunto=f"{loc} {cj['local'][0]} de {cj['local'][1]} · {vis} {cj['visitante'][0]} de {cj['visitante'][1]} juntos",
             x_de_10='; '.join(f"{nom(p)}: {p['x_local'][0]}/{p['x_local'][1]} y {p['x_visit'][0]}/{p['x_visit'][1]}" for p in P),
             esperado=[p['esperado'] for p in P], colchon=[p['colchon'] for p in P], ev_patas=[p['ev'] for p in P], p_patas=[p['p_modelo'] for p in P],
             cumple=False, tipo='principal', tag='principal', monto_sugerido_u=0.25, modo='pedido 12-dic 08:00 (mini BB 9:00–15:00 con datos del Dash de la 1 a.m.)', formato='cuota27',
             p_modelo=pm, calidad=ag.get('calidad'), prediccion=pp.get('prediccion'), contexto=pp.get('contexto'), rompe=pp.get('rompe'), respaldo=[x.get('respaldo') for x in pp.get('patas', [])],
             alternativa=(ag.get('alternativa') or {}).get('por_que', ''))
    if pm is None:
        c['sin_modelo'] = 'el modelo no calculó el trío'
        c['p_prudente'] = None
    else:
        c['p_prudente'] = round(min(pm, 0.95 / z['producto']), 3)
    R[clave] = dict(partido=cd['partido'], cortos=[loc, vis], hora_bogota=hora, formato='cuota27', leido_hora=LECT, onces='probables de Sofascore (solo contexto)',
                    veredicto=f"Mini BB {str(z['producto']).replace('.', ',')} estimado (cuota27 sin boost, precio = producto de cuotas); calidad {str(ag.get('calidad','')).upper()}; conjunto {cj['local'][0]}/{cj['local'][1]} y {cj['visitante'][0]}/{cj['visitante'][1]}",
                    nota=pp.get('contexto', ''), combos=[c])
    n += 1
R['leido'] = LECT
json.dump(R, open(f'{J}/bb/bb_boost_resumen.json', 'w'), ensure_ascii=False, indent=1)
print('registrados', n)
