# -*- coding: utf-8 -*-
"""UN documento con los mini BB de 2 patas (pedido del usuario, 10-dic-2026 12:46): precio real (mc-leg), esperado y EV en cada línea.
Uso: python3 recoleccion/mini2_documento.py jornadas/AAAA-MM-DD HHMM "<título>" --precios bb/precios_HHMM.json --req bb/req_precios_HHMM.json --catalogo bb/catalogo_HHMM.json [--leido "..."] [--onces "..."]
Lee agentes/<clave>_mini2.json, bb/cand2_<clave>.json; escribe entregas/<jornada>/<HHMM>_mini_bb2_documento.md/.html y guarda los combos en bb/mini2_resumen.json (aparte de bb_boost_resumen.json, que valida fichas de BB Boost)."""
import sys, os, json, glob, html, argparse, datetime
import markdown
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bb_conjunto as CJ
NOM = {'goles': 'Goles', 'al_arco': 'Tiros al arco', 'remates': 'Remates', 'corners': 'Córners', 'tarjetas': 'Tarjetas', 'fueras': 'Fueras de juego', 'saques_meta': 'Saques de meta', 'faltas': 'Faltas'}
c = lambda x: f'{float(x):g}'.replace('.', ',')
pr = lambda x: f'{float(x):.2f}'.replace('.', ',')
pc = lambda x: f'{float(x) * 100:.0f} %' if x is not None else '—'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('jornada'); ap.add_argument('hhmm'); ap.add_argument('titulo')
    ap.add_argument('--precios'); ap.add_argument('--req'); ap.add_argument('--catalogo'); ap.add_argument('--leido', default=''); ap.add_argument('--onces', default='')
    a = ap.parse_args(); J = a.jornada.rstrip('/'); dia = os.path.basename(J)
    precios = json.load(open(f'{J}/{a.precios}')); req = json.load(open(f'{J}/{a.req}')); cat = json.load(open(f'{J}/{a.catalogo}'))
    ev_de = req['ev']; filas = []; secs = []; reg = {}
    for f in sorted(glob.glob(f'{J}/agentes/*_mini2.json')):
        d = json.load(open(f)); k = d['clave']; cd = json.load(open(f'{J}/bb/cand2_{k}.json'))
        pool = {p['id']: p for p in cd['pool']}; pares = {tuple(sorted(z['patas'][i]['id'] for i in (0, 1))): z for z in cd['pares']}
        ordp = req['by'][k]; px = precios[str(ev_de[k])]
        precio_de = {tuple(sorted(par)): px[i] for i, par in enumerate(ordp)}
        nombre = cd['partido']; loc, vis = nombre.split(' - ')
        hora = (datetime.datetime.utcfromtimestamp(cd['hora'] / 1000) - datetime.timedelta(hours=5)).strftime('%H:%M')
        pri = d.get('principal')
        if not pri:
            secs.append(f"## {nombre} · {hora}\n\n**No se arma:** {d.get('no_se_arma')}\n"); filas.append(f"| {nombre} | {hora} | no se arma | — | — | — | — | — | — |"); continue
        ids = pri['ids']; real = precio_de.get(tuple(sorted(ids))); nota_precio = ''
        if real is None or real < 1.65:
            alt = [(par, precio_de[tuple(sorted(par))]) for par in ordp if precio_de.get(tuple(sorted(par))) and precio_de[tuple(sorted(par))] >= 1.65 and tuple(sorted(par)) != tuple(sorted(ids))]
            nota_precio = f" El principal elegido por el análisis paga {pr(real) if real else 'sin precio'} en el cupón (< 1,65); se muestra el siguiente par que sí llega." if alt else ''
            if alt:
                ids = alt[0][0]; real = alt[0][1]
        z = pares.get(tuple(sorted(ids)))
        patas = {p['id']: p for p in pri['patas']}
        cambio = tuple(sorted(ids)) != tuple(sorted(pri['ids']))
        L = []
        pj = None; prod_cat = 1.0; pp = 1.0
        for i in ids:
            p = pool.get(i); prod_cat *= p['precio']; pp *= p['p']
        if z: pj = z.get('p_joint') or z['p_prod']; fuente_pj = 'simulación del modelo con dependencia' if z.get('p_joint') else 'producto de las dos (sin correlación)'
        else: pj = round(pp, 3); fuente_pj = 'producto de las dos (sin correlación)'
        exige = 1 / real; evc = pj * real - 1
        cj = z['conjunto'] if z else None
        if not cj:
            e = json.load(open(f'{J}/entradas/{k}.json', encoding='utf8'))
            cj = CJ.conjunto(e, [(pool[i]['mercado'], pool[i]['ambito'], pool[i]['linea'], 'mas' if pool[i]['lado'] == 'Más' else 'menos') for i in ids])
        cjt = f"{cj['local'][0]}/{cj['local'][1]} · {cj['visitante'][0]}/{cj['visitante'][1]}" if cj else '—'
        sec = [f"## {nombre} · {hora}", '',
               f"**Combo (2 patas): precio real {pr(real)}** (producto de cuotas del catálogo {pr(prod_cat)}) · X de 10 conjunto {cjt} · p conjunta {pc(pj)} ({fuente_pj}) frente a {pc(exige)} que exige el precio · EV {evc:+.0%} · calidad **{pri['calidad']}**.{nota_precio}", '']
        for n, i in enumerate(ids, 1):
            p = pool[i]; q = patas.get(i)
            quien = {'local': loc, 'visitante': vis}.get(p['ambito'], 'Total')
            tit = f"{quien} · {NOM[p['mercado']]} {p['lado']} {c(p['linea'])} @{pr(p['precio'])}"
            esp = (q or {}).get('esperado') or p.get('esperado') or '—'
            sec.append(f"**Pata {n}: {tit}**")
            dx = f", directos {p['directos'][0]}/{p['directos'][1]}" if p['directos'][1] else ''
            sec.append(f"- Cifras: {loc} {p['x_local'][0]}/{p['x_local'][1]} · {vis} {p['x_visit'][0]}/{p['x_visit'][1]}{dx}; esperado {esp}" + (f"; colchón {p['colchon']}" if p.get('colchon') else '') + '.')
            fu = 'modelo' if p['p_fuente'] == 'modelo' else 'regularidad (el modelo no calcula esta línea)'
            sec.append(f"- p {pc(p['p'])} ({fu}) · exige {pc(1 / p['precio'])} · **EV {p['ev']:+.0%}**.")
            if q:
                sec.append(f"- Respaldo: {q['respaldo']}. {q['contexto']}")
                sec.append(f"- Once: {q['once']}.")
                sec.append(f"- Riesgo: {q['riesgo']}")
            sec.append('')
        if cambio:
            sec += [f"**Nota:** el par principal del análisis pagaba menos de 1,65 en el cupón; este par es la alternativa del análisis que sí llega. {(d.get('alternativa') or {}).get('texto', '')}", '', f"**Contexto:** {pri['contexto_breve']}", '', f"**Qué lo rompe:** {pri['rompe_breve']}", '']
        elif pri:
            sec += [f"**Contexto:** {pri['contexto_breve']}", '', f"**Qué lo rompe:** {pri['rompe_breve']}", '', f"**Por qué este par:** {pri['por_que']}", '']
        alt = d.get('alternativa')
        if alt and not cambio: sec += [f"**Alternativa:** {alt['texto']}", '']
        secs.append('\n'.join(sec))
        filas.append(f"| {nombre} | {hora} | " + ' + '.join(f"{ {'local': loc, 'visitante': vis}.get(pool[i]['ambito'], 'Total')} {NOM[pool[i]['mercado']].lower()} {pool[i]['lado'].lower()} {c(pool[i]['linea'])}" for i in ids) + f" | **{pr(real)}** | {cjt} | {pc(pj)} | {pc(exige)} | {evc:+.0%} | {pri['calidad']} |")
        reg[k] = dict(partido=nombre, hora_bogota=hora, formato='mini2', ids=list(ids), precio_bb=real, p_conjunta=pj, exige=round(exige, 3), ev=round(evc, 3), conjunto=cjt, calidad=pri['calidad'])
    cab = [f"# {a.titulo}", '', f"**{dia} · documento {a.hhmm[:2]}:{a.hhmm[2:]} (Bogotá).** {a.leido}", '',
           f"**Onces:** {a.onces}", '',
           "Formato `mini2`: Bet Builder de UN partido, **2 patas** de familias distintas, cuota total ≈ 1,80 o más (1,70 bajito; 1,65 piso), sin boost. Cada pata con «cumple» (≥ 7 de 10 en ambos equipos), buscando líneas que dependan poco de los 11. El usuario decide y apuesta.", '',
           "**Cómo leer:** la probabilidad buena no es la cuota baja: es regularidad + contexto que la respalden. El EV es p × cuota − 1 con la p del modelo (o, si el modelo no calcula la línea, la de regularidad: promedio de los dos X de 10) y el precio de catálogo; el del combo usa el precio real del cupón. El once pesa menos que contexto, regularidad y probabilidad.", '',
           "**Límites:** una sola lectura de precios; la p del modelo no está validada (en balances el precio le gana en log-loss); la p conjunta es del modelo con dependencia solo donde el simulador la calculó, si no, producto sin correlación; 3 partidos con once probable; Milan–Sunderland y Leverkusen–Besiktas quedaron fuera por pedido del usuario.", '',
           '## Resumen', '', '| Partido | Hora | Combo | Precio real | X de 10 conjunto | p conjunta | Exige | EV | Calidad |', '|---|---|---|---|---|---|---|---|---|'] + filas + ['']
    md = '\n'.join(cab) + '\n' + '\n\n'.join(secs) + '\n'
    out = f'entregas/{dia}/{a.hhmm}_mini_bb2_documento'
    os.makedirs(f'entregas/{dia}', exist_ok=True)
    open(out + '.md', 'w', encoding='utf8').write(md)
    body = markdown.markdown(md, extensions=['tables'])
    css = 'body{font:15px/1.5 system-ui,sans-serif;max-width:900px;margin:0 auto;padding:14px;color:#1b1b1b}table{border-collapse:collapse;width:100%;font-size:13px;display:block;overflow-x:auto}th,td{border:1px solid #ccc;padding:4px 6px;text-align:left}th{background:#f1f1f1}h2{margin-top:1.6em;border-top:2px solid #333;padding-top:8px}'
    open(out + '.html', 'w', encoding='utf8').write(f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(a.titulo)}</title><style>{css}</style>{body}')
    json.dump(reg, open(f'{J}/bb/mini2_resumen.json', 'w'), ensure_ascii=False, indent=1)
    print('ok', out, len(reg), 'combos')


if __name__ == '__main__':
    main()
