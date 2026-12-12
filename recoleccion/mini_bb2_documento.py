#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UN SOLO documento con los mini BB de 2 PATAS (pedido del usuario, 10-dic-2026 13:26).
Uso: python3 recoleccion/mini_bb2_documento.py jornadas/AAAA-MM-DD HHMM "<título>" [--leido "13:50"] [--fecha "…"] [--avisos "…"] [--once "texto"]
Lee bb/cand2_<clave>.json (cifras de cada pata: cuota, X de 10, directos, esperado, colchón, p modelo, EV) y agentes/<clave>_mini_bb2.json/.md.
Cada pata lleva SIEMPRE esperado, colchón, p modelo y EV; la calidad la decide regularidad + contexto, no el precio. Sin «efecto del once» por pata."""
import sys, os, json, html, argparse, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mini_bb_documento import NOM, CSS, c, pr, pct, hora_bogota, js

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('jornada'); ap.add_argument('hhmm'); ap.add_argument('titulo')
    ap.add_argument('--leido', default='13:50'); ap.add_argument('--fecha', default='jueves 10-dic-2026'); ap.add_argument('--avisos', default='')
    ap.add_argument('--once', default='probables de Sofascore (solo contexto general; las patas son de equipo/partido y no dependen del once)')
    a = ap.parse_args()
    J = a.jornada.rstrip('/'); dia = os.path.basename(J)
    precios = js(f'{J}/bb/precios_tarde_1350.json')
    filas = []
    for k in sorted(precios['pares']):
        cand = js(f'{J}/bb/cand2_{k}.json'); ag = js(f'{J}/agentes/{k}_mini_bb2.json')
        md = open(f'{J}/agentes/{k}_mini_bb2.md', encoding='utf8').read() if os.path.exists(f'{J}/agentes/{k}_mini_bb2.md') else ''
        loc, vis = [x.strip() for x in cand['partido'].split(' - ', 1)]
        pool = {p['id']: p for p in cand['pool']}
        f = dict(clave=k, cand=cand, ag=ag, md=md, loc=loc, vis=vis, hora=hora_bogota(cand['hora']), pool=pool)
        if ag and ag.get('principal') and ag['principal'].get('ids'):
            f['patas'] = [pool.get(str(i)) for i in ag['principal']['ids']]
        if ag and ag.get('alternativa') and ag['alternativa'].get('ids'):
            f['patas_alt'] = [pool.get(str(i)) for i in ag['alternativa']['ids']]
        filas.append(f)
    filas.sort(key=lambda x: (x['hora'], x['loc']))
    ok = lambda f: f.get('patas') and all(f['patas']) and not (f['ag'] or {}).get('no_arma')

    # ---------- Markdown ----------
    M = [f'# {a.titulo}', '', f'**{a.fecha}** · partidos de las 15:00 (Bogotá), Europa League y Conference League (sin Milan–Sunderland ni Leverkusen–Besiktas). Precios REALES del cupón (`mc-leg` de Betano) leídos a las {a.leido}. Alineaciones: {a.once}.', '',
         'Formato: Bet Builder de un partido, **2 patas** de familias distintas, precio real objetivo ≥ 1,80 (1,70 «por bajito», 1,65 mínimo), sin boost. El usuario decide y apuesta.', '',
         '**Cómo se juzga la calidad:** regularidad (X de 10 de cada equipo) + contexto del partido que la respalde. Una cuota baja NO prueba buena probabilidad. La «p del modelo» y el «valor esperado» (EV = p·cuota − 1, con la p de los datos, no la del precio) se dan en cada línea como cifra de apoyo.', '',
         '## Resumen', '', '| Hora | Partido | Combo (2 patas) | Precio real | X de 10 conjunto | Calidad |', '|---|---|---|---|---|---|']
    for f in filas:
        ag = f['ag'] or {}
        if ok(f):
            pp = ag['principal']
            M.append(f"| {f['hora']} | {f['loc']} – {f['vis']} | " + ' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['patas']) + f" | {pr(pp['precio_real'])} | {pp.get('conjunto','')} | {ag.get('calidad','—')} |")
        else:
            M.append(f"| {f['hora']} | {f['loc']} – {f['vis']} | {ag.get('no_arma') or 'sin análisis aún'} | — | — | no se arma |")
    M.append('')
    for f in filas:
        ag = f['ag'] or {}
        M += [f"## {f['hora']} · {f['loc']} – {f['vis']}", '']
        if ag.get('no_arma'):
            M += [f"**No se arma:** {ag['no_arma']}", '']
        if ag.get('principal') and ag['principal'].get('ids') and f.get('patas') and all(f['patas']):
            pp = ag['principal']
            M += [f"**Precio real {pr(pp['precio_real'])}** · calidad **{ag.get('calidad')}** · X de 10 conjunto: {pp.get('conjunto','')} · p del modelo del par {pct(pp.get('p_modelo_par'))} · EV del par {evs(pp.get('ev_par'))}", '',
                  '| Pata | Cuota | X de 10 (local · visitante) | Directos | Esperado | Colchón | p modelo | EV | Respaldo |', '|---|---|---|---|---|---|---|---|---|']
            for i, p in enumerate(f['patas']):
                ap_ = (pp.get('patas') or [{}] * 2)[i] if i < len(pp.get('patas') or []) else {}
                M.append(f"| {nom(p, f['loc'], f['vis'])} | {pr(p['precio'])} | {xx(p)} | {dd(p)} | {num(p.get('esperado'))} | {num(p.get('colchon'))} | {pct(p.get('p_modelo')) if p.get('p_modelo') is not None else SIN} | {evs(p.get('ev'))} | {ap_.get('respaldo','—')} |")
            M.append('')
            for i, p in enumerate(f['patas']):
                ap_ = (pp.get('patas') or [{}] * 2)[i] if i < len(pp.get('patas') or []) else {}
                M.append(f"- **{nom(p, f['loc'], f['vis'])}:** {ap_.get('por_que','')} _Débil:_ {ap_.get('debil','')}")
            M += ['', f"- **Contexto:** {pp.get('contexto','')}", f"- **Más sólida:** {pp.get('mas_solida','')} · **más débil:** {pp.get('mas_debil','')}", f"- **Lo que lo rompe:** {pp.get('rompe','')}", f"- **Predicción comprobable:** {pp.get('prediccion','')}"]
            alt = ag.get('alternativa') or {}
            if alt.get('ids'):
                tx = ' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in (f.get('patas_alt') or []) if p)
                M.append(f"- **Alternativa:** {tx} → precio real {pr(alt.get('precio_real') or 0)}. {alt.get('por_que','')}")
            if ag.get('limites'):
                M.append(f"- **Límites:** {ag['limites']}")
            M.append('')
        if f['md']:
            M += ['<details><summary>Análisis completo del partido</summary>', '', f['md'], '', '</details>', '']
    if a.avisos:
        M += ['## Avisos de datos', '', a.avisos, '']
    M += ['---', '', f'**Límites:** una sola lectura de cuotas del catálogo (13:35) y de precios del cupón ({a.leido}); alineaciones probables, no oficiales (solo contexto); los criterios (cumple, X de 10, colchón) son de tipsters y medios sin resultados verificados; tarjetas: la ficha solo trae amarillas y Betano cuenta puntos; la p del modelo es del súper modelo y puede estar inflada o corta según el mercado; el «X de 10 conjunto» mide facilidad, no probabilidad; solo se prefijaron con precio real los mejores pares de cada partido.']
    base = f'entregas/{dia}/{a.hhmm}_mini_bb2_documento'
    os.makedirs(os.path.dirname(base), exist_ok=True)
    open(base + '.md', 'w', encoding='utf8').write('\n'.join(M))

    # ---------- HTML ----------
    e = html.escape
    H = ['<title>Mini BB de 2 patas, tarde</title><style>' + CSS + '</style><main>',
         f'<h1>{e(a.titulo)}</h1><p class="sub">{e(a.fecha)} · partidos de las 15:00 Bogotá (sin Milan–Sunderland ni Leverkusen–Besiktas) · precios reales del cupón leídos a las {e(a.leido)}</p>',
         '<div class="box"><b>Cómo leerlo.</b> Cada partido trae un combo de <b>2 patas</b> (familias distintas, sin boost, solo equipo/partido). Cada pata muestra cuota, X de 10 de cada equipo, directos, <b>esperado, colchón, p del modelo y valor esperado (EV = p·cuota − 1)</b>. La calidad la deciden la <b>regularidad</b> y el <b>contexto</b> del partido; una cuota baja no prueba buena probabilidad. Las alineaciones son solo contexto ligero: ninguna pata depende de un jugador.</div>',
         '<h3>Resumen</h3><div class="box tw"><table><tr><th>Hora</th><th>Partido</th><th>Combo</th><th>Precio real</th><th>Conjunto (X de 10)</th><th>Calidad</th></tr>']
    for f in filas:
        ag = f['ag'] or {}
        anc = f"<a href='#{f['clave']}'>{e(f['loc'])} – {e(f['vis'])}</a>"
        if ok(f):
            pp = ag['principal']; q = ag.get('calidad', '—')
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>" + '<br>'.join(e(nom(p, f['loc'], f['vis'])) + f' @{pr(p["precio"])}' for p in f['patas']) + f"</td><td><b>{pr(pp['precio_real'])}</b></td><td>{e(pp.get('conjunto',''))}</td><td><span class='q {'media' if q=='media' else ('floja' if q=='floja' else '')}'>{e(q)}</span></td></tr>")
        else:
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>{e(ag.get('no_arma') or 'pendiente')}</td><td>—</td><td>—</td><td><span class='q no'>no se arma</span></td></tr>")
    H.append('</table></div>')
    for f in filas:
        ag = f['ag'] or {}
        H.append(f"<section class='box match' id='{f['clave']}'><div class='head'><h2>{e(f['loc'])} – {e(f['vis'])}</h2><span class='sub'>{f['hora']} Bogotá</span></div>")
        if ag.get('no_arma'):
            H.append(f"<p><b>No se arma:</b> {e(ag['no_arma'])}</p>")
        if ag.get('principal') and ag['principal'].get('ids') and f.get('patas') and all(f['patas']):
            pp = ag['principal']; q = ag.get('calidad', '—')
            H.append(f"<div class='kv'><span>Precio real <b>{pr(pp['precio_real'])}</b></span><span>X de 10 conjunto <b>{e(pp.get('conjunto',''))}</b></span><span>p modelo del par <b>{pct(pp.get('p_modelo_par'))}</b></span><span>EV del par <b>{evs(pp.get('ev_par'))}</b></span><span>Calidad <b class='q {'media' if q=='media' else ('floja' if q=='floja' else '')}'>{e(q)}</b></span></div>")
            H.append('<div class="tw"><table><tr><th>Pata</th><th>Cuota</th><th>X de 10 (local · visitante)</th><th>Directos</th><th>Esperado</th><th>Colchón</th><th>p modelo</th><th>EV</th><th>Respaldo</th></tr>')
            for i, p in enumerate(f['patas']):
                ap_ = (pp.get('patas') or [])[i] if i < len(pp.get('patas') or []) else {}
                H.append(f"<tr><td><b>{e(nom(p, f['loc'], f['vis']))}</b><br><span class='note'>{e(ap_.get('por_que',''))}<br><i>Débil:</i> {e(ap_.get('debil',''))}</span></td><td>{pr(p['precio'])}</td><td>{xx(p)}</td><td>{dd(p)}</td><td>{num(p.get('esperado'))}</td><td>{num(p.get('colchon'))}</td><td>{pct(p.get('p_modelo')) if p.get('p_modelo') is not None else SIN}</td><td>{evs(p.get('ev'))}</td><td>{e(ap_.get('respaldo','—'))}</td></tr>")
            H.append('</table></div>')
            H.append(f"<ul class='rel'><li><b>Contexto:</b> {e(pp.get('contexto',''))}</li><li><b>Más sólida:</b> {e(pp.get('mas_solida',''))} · <b>más débil:</b> {e(pp.get('mas_debil',''))}</li><li><b>Lo que lo rompe:</b> {e(pp.get('rompe',''))}</li><li><b>Predicción comprobable:</b> {e(pp.get('prediccion',''))}</li>")
            alt = ag.get('alternativa') or {}
            if alt.get('ids'):
                tx = ' + '.join(nom(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in (f.get('patas_alt') or []) if p)
                H.append(f"<li><b>Alternativa:</b> {e(tx)} → precio real {pr(alt.get('precio_real') or 0)}. {e(alt.get('por_que',''))}</li>")
            if ag.get('limites'):
                H.append(f"<li><b>Límites:</b> {e(ag['limites'])}</li>")
            H.append('</ul>')
        if f['md']:
            import markdown
            H.append('<details><summary>Análisis completo del partido</summary><div class="ag">' + markdown.markdown(f['md'], extensions=['tables', 'sane_lists']) + '</div></details>')
        H.append('</section>')
    if a.avisos:
        H.append(f"<h3>Avisos de datos</h3><div class='box'>{e(a.avisos)}</div>")
    H.append(f"<p class='note'><b>Límites:</b> una sola lectura de cuotas del catálogo (13:35) y de precios del cupón ({e(a.leido)}); alineaciones probables (solo contexto); los criterios (cumple, X de 10, colchón) son de tipsters y medios sin resultados verificados; tarjetas: la ficha solo trae amarillas y Betano cuenta puntos; la p del modelo puede estar inflada o corta; el «X de 10 conjunto» mide facilidad, no probabilidad.</p></main>")
    open(base + '.html', 'w', encoding='utf8').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + '\n'.join(H))
    print(base + '.html', len([f for f in filas if ok(f)]), 'combos de', len(filas))


if __name__ == '__main__':
    main()
