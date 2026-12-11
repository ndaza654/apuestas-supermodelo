#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registra en bb/bb_boost_resumen.json los combos cuota27 elegidos por los agentes (agentes/<clave>_mini_bb.json) con los datos de bb/cand3_<clave>.json.
Uso: python3 recoleccion/registrar_mini_bb_agentes.py jornadas/AAAA-MM-DD "11:13" "oficiales|probables (texto)" ["texto del pedido"]
Si el partido ya tiene un BB Boost registrado, el mini BB se guarda como «<clave>__minibb». """
import sys, os, json, glob, re, datetime
J = sys.argv[1].rstrip('/'); LEIDO = sys.argv[2]; ONCES = sys.argv[3]
MODO = sys.argv[4] if len(sys.argv) > 4 else 'mini BB cuota27'
R = json.load(open(f'{J}/bb/bb_boost_resumen.json'))
dia = os.path.basename(J)
for pth in sorted(glob.glob(f'{J}/agentes/*_mini_bb.json')):
    clave = os.path.basename(pth)[:-len('_mini_bb.json')]
    ag = json.load(open(pth)); cand = json.load(open(f'{J}/bb/cand3_{clave}.json'))
    if ag.get('no_arma') or not ag.get('principal'):
        continue
    ids = [str(i) for i in ag['principal']['ids']]
    trio = next((t for t in cand['trios'] if {p['id'] for p in t['patas']} == set(ids)), None)
    if not trio or not trio.get('precio_real'):
        continue
    pm = {p['id']: p for p in trio['patas']}
    patas = [pm[i] for i in ids]
    loc, vis = [x.strip() for x in cand['partido'].split(' - ', 1)]
    def nom(p):
        return f"{p['ambito']} {p['mercado'].replace('_', ' ')} {p['linea']:g} {p['lado']}"
    hora = (datetime.datetime.fromtimestamp(cand['hora'] / 1000, datetime.timezone.utc) - datetime.timedelta(hours=5)).strftime('%H:%M')
    cj = trio['conjunto']
    ps = [None if p.get('p_modelo') in (None, 'None', '') else float(p['p_modelo']) for p in patas]
    pp = ag['principal']
    c = dict(patas=[nom(p) for p in patas], ids=ids, cuotas_catalogo=[p['precio'] for p in patas], cuotas_cupon=[p['precio'] for p in patas],
             precio_bb=trio['precio_real'], precio_producto=trio['producto'],
             conjunto=f"{loc} {cj['local'][0]} de {cj['local'][1]} · {vis} {cj['visitante'][0]} de {cj['visitante'][1]} juntos",
             x_de_10='; '.join(f"{nom(p)}: {p['x_local'][0]}/{p['x_local'][1]} y {p['x_visit'][0]}/{p['x_visit'][1]}" for p in patas),
             cumple=False, tipo='principal', tag='principal', monto_sugerido_u=0.25, modo=MODO, formato='cuota27',
             p_modelo=trio.get('p_modelo'), p_patas=[x for x in ps if x is not None], calidad=pp.get('calidad'),
             breve=pp.get('breve'), contexto_breve=pp.get('contexto_breve'), rompe_breve=pp.get('rompe_breve'),
             efecto_once=pp.get('efecto_once'), respaldo=pp.get('respaldo'), alternativa=(ag.get('alternativa') or {}).get('texto', ''))
    if trio.get('p_modelo') is None or any(x is None for x in ps):
        c['sin_modelo'] = 'el modelo no calcula alguna pata (p. ej. faltas): p_modelo ausente o producto de las p disponibles'
    else:
        c['sin_modelo'] = 'p_modelo = producto de las p por pata (sin correlación); no es la simulación'
    destino = clave if (clave not in R or R[clave].get('formato') == 'cuota27') else clave + '__minibb'   # si el partido ya tiene un BB Boost registrado, el mini BB va en un segundo registro
    R[destino] = dict(partido=cand['partido'], cortos=[loc, vis], hora_bogota=hora, formato='cuota27',
                    leido_hora=f'{dia} {LEIDO} (Bogotá): catálogo y precio real mc-leg; onces {ONCES}', onces=ONCES,
                    veredicto=f"Mini BB {str(trio['precio_real']).replace('.', ',')} real (cuota27 sin boost); calidad {str(pp.get('calidad','')).upper()}; conjunto {cj['local'][0]}/{cj['local'][1]} y {cj['visitante'][0]}/{cj['visitante'][1]}",
                    nota=pp.get('contexto_breve', ''), combos=[c])
R['leido'] = f'{dia} {LEIDO} (Bogotá)'
json.dump(R, open(f'{J}/bb/bb_boost_resumen.json', 'w'), ensure_ascii=False, indent=1)
print('registrados', sum(1 for k in R if k != 'leido'))
