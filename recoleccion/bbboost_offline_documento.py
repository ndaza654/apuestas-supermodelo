# -*- coding: utf-8 -*-
"""Documento + registro de un BB Boost armado SOLO con el Dash (sin precio real). Lee bb/candbb_<clave>.json (bbboost_offline.py) y agentes/<clave>_bbboost_elegidos.json
(combos elegidos + texto por pata, escrito por Claude tras los agentes). Calcula p_stress/p_patas con el modelo, registra en bb/bb_boost_resumen.json (clave `<clave>__bbboost`,
formato `bbboost_offline`) y escribe entregas/<día>/<HHMM>_bbboost_<clave corta>.md/.html.
Uso: python3 recoleccion/bbboost_offline_documento.py jornadas/AAAA-MM-DD clave HHMM"""
import json, math, os, sys, warnings, html
warnings.filterwarnings('ignore')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
from mini_bb_documento import NOM, CSS, c, pr, md_html


def kk(p):
    return f"{p['mercado']}:{p['ambito']}:{p['linea']:g}:{p['lado']}"


def nom(p, loc, vis):
    quien = {'local': loc, 'visitante': vis}.get(p['ambito'], 'Total')
    return f"{quien} · {NOM.get(p['mercado'], p['mercado'])} {p['lado']} {c(p['linea'])}"


def f(x, d=2):
    return 'sin dato' if x is None else f'{x:.{d}f}'.replace('.', ',')


def sg(x):
    return 'sin dato' if x is None else f'{x * 100:+.0f} %'.replace('.', ',')


def main():
    J, clave, hhmm = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
    dia = os.path.basename(J)
    cand = json.load(open(f'{J}/bb/candbb_{clave}.json', encoding='utf8'))
    E = json.load(open(f'{J}/agentes/{clave}_bbboost_elegidos.json', encoding='utf8'))
    loc, vis = cand['local'], cand['visitante']
    pool = {kk(p): p for p in cand['pool']}
    todos = cand['principales'] + cand['variantes']
    from supermodelo.analizar import analizar
    from supermodelo import combos as CB
    ent = json.load(open(f'{J}/entradas/{clave}.json', encoding='utf8'))
    A = analizar(ent, devolver_sim=True, builders=False); S = A.pop('_S')
    out = []
    for cb in E['combos']:
        patas = [pool[k] for k in cb['legs']]
        z = next(z for z in todos if {kk(p) for p in z['patas']} == set(cb['legs']))
        r = CB.evaluar(A, S, [dict(mercado=p['mercado'], ambito=p['ambito'], linea=p['linea'], lado=('mas' if p['lado'] in ('Más', 'Sí') else 'menos')) for p in patas], cuota=None)
        prod = round(math.prod(p['precio'] for p in patas), 2)
        pm = round(r['p_ajust'], 3); ps = round(r['p_stress'], 3); pp = [round(v, 2) for v in r['p_patas']]
        pago = round(1 + 1.25 * (prod - 1), 2)
        pprud = round(min(pm, 0.95 / prod), 3)
        out.append(dict(cb=cb, patas=patas, z=z, prod=prod, pm=pm, ps=ps, pp=pp, pago=pago, pprud=pprud, lo=round(prod * 0.90, 2),
                        ev_con=round(pprud * pago - 1, 3), ev_sin=round(pprud * prod - 1, 3), ev_pm_con=round(pm * pago - 1, 3), eq=round(1 / pago, 4),
                        cj=f"{loc} {z['conjunto']['local'][0]} de {z['conjunto']['local'][1]} · {vis} {z['conjunto']['visitante'][0]} de {z['conjunto']['visitante'][1]}"))
    # ---------- registro ----------
    rutaR = f'{J}/bb/bb_boost_resumen.json'
    R = json.load(open(rutaR, encoding='utf8'))
    combos = []
    for o in out:
        cb = o['cb']; ps = o['patas']
        combos.append(dict(
            patas=[nom(p, loc, vis) for p in ps], cuotas_catalogo=[p['precio'] for p in ps], cuotas_cupon=[p['precio'] for p in ps], producto_cupon=o['prod'], precio_producto=o['prod'],
            precio_estimado=[o['lo'], o['prod']], precio_bb=None, p_modelo=o['pm'], p_prudente=o['pprud'], p_stress=o['ps'], p_patas=o['pp'],
            solidez_patas=[1.0 if p['cumple'] else 0.5 for p in ps], solidez=round(sum(1.0 if p['cumple'] else 0.5 for p in ps) / len(ps), 2),
            pago_boost=o['pago'], ev_sin_boost=o['ev_sin'], ev_con_boost=o['ev_con'], p_equilibrio_boost=o['eq'], boost_pct=25,
            cumple=all(p['cumple'] for p in ps) and o['prod'] >= 5.0 and min(p['precio'] for p in ps) >= 1.5,
            conjunto=o['cj'] + ' juntos', x_de_10='; '.join(f"{nom(p, loc, vis)}: {p['x_local'][0]}/{p['x_local'][1]} y {p['x_visit'][0]}/{p['x_visit'][1]}" for p in ps),
            tipo=cb['tipo'], tag=cb['tag'], formato='bbboost_offline', calidad=cb['calidad'], nota=cb['nota_precio'], breve=cb['breve'],
            modo=f'pedido {dia[8:]}-dic 10:17: BB Boost de {loc}–{vis} solo con el Dash (sin lectura de Betano)'))
    R[clave + '__bbboost'] = dict(partido=cand['partido'], cortos=[loc, vis], hora_bogota='12:30', formato='bbboost_offline',
        leido_hora='Dash del 12-dic 01:03 Bogotá (cuotas), once PROBABLE de Sofascore (01:02); sin releer Betano ni precio real mc-leg',
        onces='PROBABLES (Sofascore 12-dic 01:02, sin confirmar)', veredicto=E['veredicto'], nota=E['contexto'], combos=combos)
    json.dump(R, open(rutaR, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    # ---------- documento ----------
    M = [f"# BB Boost · {cand['partido']}", '',
         f"**Premier League j15 · sábado 12-dic, 12:30 Bogotá.** Hecho {E['hecho']} con lo que hay en el Dash (cuotas Betano leídas 12-dic 01:03, fichas de 10 partidos, contexto, once probable de Sofascore 01:02). **No se releyó Betano: el precio real del cupón no se conoce.** Lo mostrado como precio es el *producto de las cuotas* (techo); Betano suele pagar menos cuando las patas se parecen. El usuario decide y apuesta.", '',
         '## Enfoque de mercados', E['enfoque'], '',
         '## Resultado', E['resultado'], '']
    for i, o in enumerate(out):
        cb = o['cb']; z = o['z']
        M += [f"## {cb['tag']} · producto {pr(o['prod'])} (techo) · calidad {cb['calidad']}", '',
              f"**Precio estimado {pr(o['lo'])}–{pr(o['prod'])}** (producto {pr(o['prod'])}; real no leído). **X de 10 conjunto: {o['cj']}** (en cuántos de sus últimos 10 se dieron TODAS las patas a la vez; facilidad, no probabilidad). Cumple BB Boost con el producto: **{'sí' if combos[i]['cumple'] else 'no'}** (pendiente del precio real ≥ 5,00 y cada pata ≥ 1,50 en el cupón).", '',
              '| Pata | Cuota | X de 10 (City · Chelsea) | Directos | Esperado | Colchón | p modelo | EV | ¿Cumple? |', '|---|---|---|---|---|---|---|---|---|']
        for p in o['patas']:
            d = p['directos']
            M.append(f"| {nom(p, loc, vis)} | {pr(p['precio'])} | {p['x_local'][0]}/{p['x_local'][1]} · {p['x_visit'][0]}/{p['x_visit'][1]} | {d[0]}/{d[1]} | {f(p['esperado'], 1)} | {f(p['colchon'], 1)} | {f(p['p_modelo'], 3)} | {sg(p['ev'])} | {'sí' if p['cumple'] else '**no**'} |")
        M += ['', *[f"- {t}" for t in cb['breve']], '',
              f"**p del modelo (conjunta, con dependencia):** {f(o['pm'], 3)} · estrés {f(o['ps'], 3)} · p prudente {f(o['pprud'], 3)} (tope 0,95 ÷ precio). **Con boost +25 % (verifica el % en el cupón):** pago ≈ ×{pr(o['pago'])} si el precio fuera el producto; equilibrio {f(o['eq'] * 100, 1)} % · EV con p prudente {sg(o['ev_con'])} · con p modelo {sg(o['ev_pm_con'])} · sin boost {sg(o['ev_sin'])}. Las cifras de EV son un supuesto (precio = techo): con el precio real bajan.", '',
              f"**Más sólida:** {cb['solida']} · **más débil:** {cb['debil']}.", f"**Qué lo rompe:** {cb['rompe']}", f"**Predicción comprobable:** {cb['prediccion']}", f"**Precio:** {cb['nota_precio']}", '']
    M += ['## Contexto del partido', E['contexto'], '', '## Qué dijo cada agente (resumen; el detalle está en `agentes/`)', *[f"- {t}" for t in E['agentes']], '',
          '## Opciones descartadas', *[f"- {t}" for t in E['descartadas']], '', '## Límites que se declaran', *[f"- {t}" for t in E['limites']], '']
    md = '\n'.join(M)
    os.makedirs(f'RAIZ_TMP', exist_ok=True) if False else None
    base = f'{RAIZ}/entregas/{dia}/{hhmm}_bbboost_{E["corto"]}'
    os.makedirs(os.path.dirname(base), exist_ok=True)
    open(base + '.md', 'w', encoding='utf8').write(md)
    body = md_html(md)
    open(base + '.html', 'w', encoding='utf8').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BB Boost ' + html.escape(E['corto']) + '</title><style>' + CSS +
        'table{display:block;overflow-x:auto}</style><main>' + body + '</main>')
    print('ok', base)
    for o in out:
        print(o['cb']['tag'], 'prod', o['prod'], 'pm', o['pm'], 'ps', o['ps'], 'pprud', o['pprud'], o['cj'])


if __name__ == '__main__':
    main()
