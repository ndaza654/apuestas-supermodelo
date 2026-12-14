#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registra mini BB (2 o 3 patas, sin boost) con PRECIO REAL de Betano (mc-leg) a partir de una especificación JSON escrita al armar los combos.
Para cada pata toma de registro/lineas.csv la cuota, X de 10, directos, esperado, colchón, p modelo y EV; calcula el «X de 10 conjunto»
(bb_conjunto) y la p conjunta del modelo (supermodelo.combos.evaluar). Escribe bb/bb_boost_resumen.json (formato cuota27 o mini2).

    python3 recoleccion/registrar_mini_bb_betano.py jornadas/AAAA-MM-DD bb/mini_bb_HHMM.json

Especificación: {"leido": "...", "modo": "...", "partidos": {clave: {"calidad", "contexto", "rompe", "patas": [[mercado, ámbito, lado, línea, "breve"], ...],
"precio_bb", "cuotas_cupon": [...], "alternativa": {"patas": [...], "precio_bb", "cuotas_cupon", "por_que"}}}}"""
import csv, json, os, sys, datetime, warnings
warnings.filterwarnings('ignore')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import bb_conjunto as CJ, lineas_io as LI

J = sys.argv[1].rstrip('/'); SPEC = json.load(open(os.path.join(J, sys.argv[2]), encoding='utf8')); dia = os.path.basename(J)
filas = {}
for r in csv.DictReader(open(LI.ACTIVA, encoding='utf-8-sig', newline=''), delimiter=';'):
    if r['jornada'] == dia:
        filas[(r['partido'], r['mercado'], r['ambito'], r['lado'], float(r['linea'] or 'nan') if r['linea'] else None)] = r
fl = lambda x: float(x) if x not in (None, '') else None
nom = lambda p: f"{p[1]} {p[0].replace('_', ' ')} {p[3]:g} {p[2]}"


def armar(clave, e, meta, P, precio, cupon, tipo, A, S):
    partido = f"{meta['local']} - {meta['visitante']}"
    rows = [filas.get((partido, p[0], p[1], p[2], float(p[3]))) for p in P]
    falta = [nom(p) for p, r in zip(P, rows) if r is None]
    if falta:
        raise SystemExit(f'{clave}: sin fila en lineas.csv para {falta}')
    cj = CJ.conjunto(e, [(p[0], p[1], float(p[3]), 'mas' if p[2] == 'Más' else 'menos') for p in P])
    pm = None
    try:
        from supermodelo import combos as CB
        r = CB.evaluar(A, S, [dict(mercado=p[0], ambito=p[1], linea=float(p[3]), lado='mas' if p[2] == 'Más' else 'menos') for p in P], cuota=None)
        pm = None if r.get('error') else round(r['p_ajust'], 3)
    except Exception as ex:
        print('modelo', clave, ex)
    cat = [fl(r['cuota']) for r in rows]; prod = 1.0
    for x in cupon: prod *= x
    c = dict(patas=[nom(p) for p in P], cuotas_catalogo=cat, cuotas_cupon=cupon, precio_bb=precio, precio_producto=round(prod, 2), precio_estimado=False,
             conjunto=f"{meta['local']} {cj['local'][0]} de {cj['local'][1]} · {meta['visitante']} {cj['visitante'][0]} de {cj['visitante'][1]} juntos",
             x_de_10='; '.join(f"{nom(p)}: {r['reg_local']} y {r['reg_visitante']}" for p, r in zip(P, rows)),
             directos=[r['directos'] for r in rows], esperado=[fl(r['esperado']) for r in rows], colchon=[fl(r['colchon']) for r in rows],
             ev_patas=[fl(r['ev_modelo']) for r in rows], p_patas=[fl(r['p_modelo']) for r in rows], cumple_patas=[r['cumple_ficha'] for r in rows],
             cumple=False, tipo=tipo, tag=tipo, monto_sugerido_u=0.25 if tipo == 'principal' else 0, modo=SPEC['modo'],
             formato='cuota27' if len(P) == 3 else 'mini2', p_modelo=pm, breve=[p[4] if len(p) > 4 else '' for p in P])
    if pm is None:
        c['sin_modelo'] = 'el modelo no calculó la combinación'; c['p_prudente'] = None
    else:
        c['p_prudente'] = round(min(pm, 0.95 / precio), 3); c['ev_sin_boost'] = round(pm * precio - 1, 3); c['p_equilibrio'] = round(1 / precio, 3)
    return c, cj


R = json.load(open(f'{J}/bb/bb_boost_resumen.json')) if os.path.exists(f'{J}/bb/bb_boost_resumen.json') else {}
from supermodelo.analizar import analizar
for clave, sp in SPEC['partidos'].items():
    meta = json.load(open(f'{J}/betano/{clave}.json', encoding='utf8'))['meta']
    e = json.load(open(f'{J}/entradas/{clave}.json', encoding='utf8'))
    A = analizar(e, devolver_sim=True, builders=False); S = A.pop('_S')
    c, cj = armar(clave, e, meta, sp['patas'], sp['precio_bb'], sp['cuotas_cupon'], 'principal', A, S)
    if sp.get('calidad', 'auto') == 'auto':   # plantilla_mini_bb.md: buena = conjunto ≥ 6 en ambos y p ≥ 1/precio; media = conjunto ≥ 5 o p ≥ 1/precio
        pm, eq = c['p_modelo'] or 0, 1 / sp['precio_bb']
        sp['calidad'] = 'buena' if min(cj['local'][0], cj['visitante'][0]) >= 6 and pm >= eq else ('media' if min(cj['local'][0], cj['visitante'][0]) >= 5 or pm >= eq else 'floja')
        if pm < 0.8 * eq: sp['calidad'] += ', precio bajo'
    c.update(calidad=sp['calidad'], contexto=sp['contexto'], rompe=sp['rompe'], contexto_breve=sp['contexto'], rompe_breve=sp['rompe'],
             alternativa=(sp.get('alternativa') or {}).get('por_que', ''))
    combos = [c]
    if sp.get('alternativa'):
        a = sp['alternativa']
        ca, _ = armar(clave, e, meta, a['patas'], a['precio_bb'], a['cuotas_cupon'], 'alternativa', A, S)
        ca['nota'] = a['por_que']; combos.append(ca)
    hora = (datetime.datetime.fromisoformat(meta['inicio_utc'].replace('Z', '+00:00')) - datetime.timedelta(hours=5)).strftime('%H:%M')
    fmt = c['formato']
    R[clave] = dict(partido=f"{meta['local']} - {meta['visitante']}", cortos=[meta['local'], meta['visitante']], hora_bogota=hora, formato=fmt,
                    leido_hora=SPEC['leido'], onces='probables de Flashscore (13-dic noche), sin oficiales al leer',
                    veredicto=f"Mini BB {len(sp['patas'])} patas {str(sp['precio_bb']).replace('.', ',')} real Betano (sin boost); calidad {sp['calidad'].upper()}; conjunto {cj['local'][0]}/{cj['local'][1]} y {cj['visitante'][0]}/{cj['visitante'][1]}",
                    nota=sp['contexto'], combos=combos)
    print(clave[:40], 'precio', sp['precio_bb'], 'p_modelo', c['p_modelo'], 'conjunto', cj['local'][:2], cj['visitante'][:2])
R['leido'] = SPEC['leido']
json.dump(R, open(f'{J}/bb/bb_boost_resumen.json', 'w'), ensure_ascii=False, indent=1)
