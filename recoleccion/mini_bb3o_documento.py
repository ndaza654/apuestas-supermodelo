#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Documento de mini BB (cuota27, 3 patas) SOLO con datos del repo (12-dic-2026): precio = producto de cuotas (estimado), sin releer Betano.
Uso: python3 recoleccion/mini_bb3o_documento.py jornadas/AAAA-MM-DD HHMM "<título>" --grupo doc1|doc2 [--fecha "…"] [--avisos "…"]
Lee bb/grupos_mini3o.json, bb/cand3o_<clave>.json y agentes/<clave>_mini_bb3o.json/.md; escribe entregas/<día>/<HHMM>_mini_bb_<grupo>.html/.md.
Cada pata: cuota, X de 10 (ambos), directos, esperado, colchón, p modelo, EV. Calidad por regularidad + contexto (no por precio). Sin «efecto del once»."""
import sys, os, json, html, argparse, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mini_bb_documento import NOM, CSS, c, pr, pct, js
SIN = 'sin dato'


def nom(p, loc, vis):
    quien = {'local': loc, 'visitante': vis}.get(p['ambito'], 'Total')
    return f"{quien} · {NOM.get(p['mercado'], p['mercado'])} {p['lado']} {c(p['linea'])}"


def num(x, d=2):
    return SIN if x in (None, '', 'None') else f'{float(x):.{d}f}'.replace('.', ',')


def evs(x):
    return SIN if x in (None, '', 'None') else f'{float(x) * 100:+.0f} %'.replace('.', ',')


def xx(p):
    return f"{p['x_local'][0]}/{p['x_local'][1]} · {p['x_visit'][0]}/{p['x_visit'][1]}"


def dd(p):
    d = p.get('directos') or [0, 0]
    return f'{d[0]}/{d[1]}' if d[1] else 'sin directos'


def cj(z):
    k = z['conjunto']
    return f"{k['local'][0]} de {k['local'][1]} · {k['visitante'][0]} de {k['visitante'][1]}"


def hora(cd):
    t = datetime.datetime.fromisoformat(cd['inicio_utc'].replace('Z', '+00:00')) - datetime.timedelta(hours=5)
    return t.strftime('%H:%M')


def cargar(J, claves):
    filas = []
    for k in claves:
        cd = js(f'{J}/bb/cand3o_{k}.json'); ag = js(f'{J}/agentes/{k}_mini_bb3o.json')
        md = open(f'{J}/agentes/{k}_mini_bb3o.md', encoding='utf8').read() if os.path.exists(f'{J}/agentes/{k}_mini_bb3o.md') else ''
        loc, vis = cd['local'], cd['visitante']
        f = dict(clave=k, cd=cd, ag=ag, md=md, loc=loc, vis=vis, hora=hora(cd))
        if ag and ag.get('principal') and ag['principal'].get('trio') is not None and not ag.get('no_arma'):
            f['z'] = cd['trios'][ag['principal']['trio']]
        if ag and ag.get('alternativa') and ag['alternativa'].get('trio') is not None:
            f['za'] = cd['trios'][ag['alternativa']['trio']]
        filas.append(f)
    filas.sort(key=lambda x: (x['hora'], x['loc']))
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('jornada'); ap.add_argument('hhmm'); ap.add_argument('titulo'); ap.add_argument('--grupo', required=True)
    ap.add_argument('--fecha', default='sábado 12-dic-2026'); ap.add_argument('--avisos', default='')
    a = ap.parse_args()
    J = a.jornada.rstrip('/'); dia = os.path.basename(J)
    G = js(f'{J}/bb/grupos_mini3o.json')
    filas = cargar(J, G[a.grupo])
    ok = lambda f: 'z' in f
    e = html.escape
    intro = (f'**{a.fecha}** · partidos con inicio en el tramo indicado (hora Bogotá). Todo sale de lo que ya estaba en el Dash/repo (lectura de cuotas del 12-dic 01:03, Sofascore, Flashscore, ValueStats): '
             '**no se releyó Betano**, así que el precio de cada combo es el **producto de las cuotas** (estimado: el precio real del cupón suele ser algo menor cuando las patas se parecen). '
             'Alineaciones: probables de Sofascore, solo como contexto ligero (las patas son de equipo/partido).')
    como = ('Formato `cuota27`: Bet Builder de un partido, 3 patas de familias distintas, cuota por pata ≈ 1,30–1,55, sin boost. **Calidad = regularidad (X de 10 de cada equipo) + contexto del partido**; '
            'una cuota baja no prueba buena probabilidad. Cada pata trae esperado, colchón, p del modelo y valor esperado (EV = p·cuota − 1, con la p de los datos, no la del precio). El usuario decide y apuesta.')
    # ---------- Markdown ----------
    M = [f'# {a.titulo}', '', intro, '', como, '', '## Resumen', '', '| Hora | Partido | Combo (3 patas) | Precio estimado | X de 10 conjunto | Calidad |', '|---|---|---|---|---|---|']
    for f in filas:
        ag = f['ag'] or {}
        if ok(f):
            M.append(f"| {f['hora']} | {f['loc']} – {f['vis']} | " + ' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['z']['patas']) + f" | {pr(f['z']['producto'])} | {cj(f['z'])} | {ag.get('calidad','—')} |")
        else:
            M.append(f"| {f['hora']} | {f['loc']} – {f['vis']} | {(ag.get('no_arma') or 'sin análisis').replace('|','/')} | — | — | no se arma |")
    M.append('')
    for f in filas:
        ag = f['ag'] or {}
        M += [f"## {f['hora']} · {f['loc']} – {f['vis']}", '']
        if ag.get('no_arma'):
            M += [f"**No se arma:** {ag['no_arma']}", '']
        if ok(f):
            pp = ag['principal']; z = f['z']
            M += [f"**Precio estimado {pr(z['producto'])}** (producto de cuotas) · calidad **{ag.get('calidad')}** · X de 10 conjunto: {cj(z)} · p modelo del trío {pct(z.get('p_modelo')) if z.get('p_modelo') is not None else SIN}", '',
                  '| Pata | Cuota | X de 10 (local · visitante) | Directos | Esperado | Colchón | p modelo | EV | Respaldo |', '|---|---|---|---|---|---|---|---|---|']
            for i, p in enumerate(z['patas']):
                q = (pp.get('patas') or [{}] * 3)[i] if i < len(pp.get('patas') or []) else {}
                M.append(f"| {nom(p, f['loc'], f['vis'])} | {pr(p['precio'])} | {xx(p)} | {dd(p)} | {num(p.get('esperado'))} | {num(p.get('colchon'))} | {pct(p.get('p_modelo')) if p.get('p_modelo') is not None else SIN} | {evs(p.get('ev'))} | {q.get('respaldo','—')} |")
            M.append('')
            for i, p in enumerate(z['patas']):
                q = (pp.get('patas') or [{}] * 3)[i] if i < len(pp.get('patas') or []) else {}
                M.append(f"- **{nom(p, f['loc'], f['vis'])}:** {q.get('por_que','')} _Débil:_ {q.get('debil','')}")
            M += ['', f"- **Contexto:** {pp.get('contexto','')}", f"- **Más sólida:** {pp.get('mas_solida','')} · **más débil:** {pp.get('mas_debil','')}", f"- **Lo que lo rompe:** {pp.get('rompe','')}", f"- **Predicción comprobable:** {pp.get('prediccion','')}"]
            if f.get('za'):
                M.append(f"- **Alternativa:** " + ' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['za']['patas']) + f" → precio estimado {pr(f['za']['producto'])}, conjunto {cj(f['za'])}. {(ag.get('alternativa') or {}).get('por_que','')}")
            if ag.get('limites'):
                M.append(f"- **Límites:** {ag['limites']}")
            M.append('')
        if f['md']:
            M += ['<details><summary>Análisis completo del partido</summary>', '', f['md'], '', '</details>', '']
    if a.avisos:
        M += ['## Avisos de datos', '', a.avisos, '']
    LIM = ('**Límites:** una sola lectura de cuotas (12-dic 01:03); precio = producto de cuotas, NO el precio real del cupón (`mc-leg` no se releyó); alineaciones probables, no oficiales; los criterios (cumple, X de 10, colchón) son de tipsters y medios sin resultados verificados; '
           'tarjetas: la ficha solo trae amarillas y Betano cuenta puntos; la p del modelo es del súper modelo y puede estar inflada o corta; el «X de 10 conjunto» mide facilidad, no probabilidad.')
    M += ['---', '', LIM]
    base = f'entregas/{dia}/{a.hhmm}_mini_bb_{a.grupo}'
    os.makedirs(os.path.dirname(base), exist_ok=True)
    open(base + '.md', 'w', encoding='utf8').write('\n'.join(M))
    # ---------- HTML ----------
    import markdown
    H = [f'<title>Mini BB {e(a.grupo)}</title><style>' + CSS + '</style><main>', f'<h1>{e(a.titulo)}</h1><p class="sub">{e(a.fecha)} · hora Bogotá</p>',
         f'<div class="box">{e(intro.replace("**",""))}<br><br>{e(como.replace("**","").replace("`",""))}</div>',
         '<h3>Resumen</h3><div class="box tw"><table><tr><th>Hora</th><th>Partido</th><th>Combo</th><th>Precio estimado</th><th>Conjunto (X de 10)</th><th>Calidad</th></tr>']
    cls = lambda q: 'media' if q == 'media' else ('floja' if q == 'floja' else '')
    for f in filas:
        ag = f['ag'] or {}
        anc = f"<a href='#{f['clave']}'>{e(f['loc'])} – {e(f['vis'])}</a>"
        if ok(f):
            q = ag.get('calidad', '—')
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>" + '<br>'.join(e(nom(p, f['loc'], f['vis'])) + f' @{pr(p["precio"])}' for p in f['z']['patas']) + f"</td><td><b>{pr(f['z']['producto'])}</b></td><td>{e(cj(f['z']))}</td><td><span class='q {cls(q)}'>{e(q)}</span></td></tr>")
        else:
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>{e(ag.get('no_arma') or 'sin análisis')}</td><td>—</td><td>—</td><td><span class='q no'>no se arma</span></td></tr>")
    H.append('</table></div>')
    for f in filas:
        ag = f['ag'] or {}
        H.append(f"<section class='box match' id='{f['clave']}'><div class='head'><h2>{e(f['loc'])} – {e(f['vis'])}</h2><span class='sub'>{f['hora']} Bogotá</span></div>")
        if ag.get('no_arma'):
            H.append(f"<p><b>No se arma:</b> {e(ag['no_arma'])}</p>")
        if ok(f):
            pp = ag['principal']; z = f['z']; q = ag.get('calidad', '—')
            H.append(f"<div class='kv'><span>Precio estimado <b>{pr(z['producto'])}</b></span><span>X de 10 conjunto <b>{e(cj(z))}</b></span><span>p modelo del trío <b>{pct(z.get('p_modelo')) if z.get('p_modelo') is not None else SIN}</b></span><span>Calidad <b class='q {cls(q)}'>{e(q)}</b></span></div>")
            H.append('<div class="tw"><table><tr><th>Pata</th><th>Cuota</th><th>X de 10 (local · visitante)</th><th>Directos</th><th>Esperado</th><th>Colchón</th><th>p modelo</th><th>EV</th><th>Respaldo</th></tr>')
            for i, p in enumerate(z['patas']):
                qq = (pp.get('patas') or [])[i] if i < len(pp.get('patas') or []) else {}
                H.append(f"<tr><td><b>{e(nom(p, f['loc'], f['vis']))}</b></td><td>{pr(p['precio'])}</td><td>{xx(p)}</td><td>{dd(p)}</td><td>{num(p.get('esperado'))}</td><td>{num(p.get('colchon'))}</td><td>{pct(p.get('p_modelo')) if p.get('p_modelo') is not None else SIN}</td><td>{evs(p.get('ev'))}</td><td>{e(qq.get('respaldo','—'))}</td></tr>")
            H.append('</table></div>')
            H.append('<ul class="rel">' + ''.join(f"<li><b>{e(nom(p, f['loc'], f['vis']))}:</b> {e(((pp.get('patas') or [{}]*3)[i] if i < len(pp.get('patas') or []) else {}).get('por_que',''))} <i>Débil:</i> {e(((pp.get('patas') or [{}]*3)[i] if i < len(pp.get('patas') or []) else {}).get('debil',''))}</li>" for i, p in enumerate(z['patas'])) + '</ul>')
            H.append(f"<ul class='rel'><li><b>Contexto:</b> {e(pp.get('contexto',''))}</li><li><b>Más sólida:</b> {e(pp.get('mas_solida',''))} · <b>más débil:</b> {e(pp.get('mas_debil',''))}</li><li><b>Lo que lo rompe:</b> {e(pp.get('rompe',''))}</li><li><b>Predicción comprobable:</b> {e(pp.get('prediccion',''))}</li>")
            if f.get('za'):
                H.append(f"<li><b>Alternativa:</b> " + e(' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['za']['patas']) + f" → precio estimado {pr(f['za']['producto'])}, conjunto {cj(f['za'])}. {(ag.get('alternativa') or {}).get('por_que','')}") + '</li>')
            if ag.get('limites'):
                H.append(f"<li><b>Límites:</b> {e(ag['limites'])}</li>")
            H.append('</ul>')
        if f['md']:
            H.append('<details><summary>Análisis completo del partido</summary><div class="ag">' + markdown.markdown(f['md'], extensions=['tables', 'sane_lists']) + '</div></details>')
        H.append('</section>')
    if a.avisos:
        H.append(f"<h3>Avisos de datos</h3><div class='box'>{e(a.avisos)}</div>")
    H.append(f"<p class='note'>{e(LIM.replace('**',''))}</p></main>")
    open(base + '.html', 'w', encoding='utf8').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + '\n'.join(H))
    print(base + '.html', sum(1 for f in filas if ok(f)), 'combos de', len(filas))


if __name__ == '__main__':
    main()
