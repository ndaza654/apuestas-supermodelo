#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UN SOLO documento con los mini BB (cuota27) de varios partidos (pedido del usuario, 10-dic-2026).
Uso: python3 recoleccion/mini_bb_documento.py jornadas/AAAA-MM-DD HHMM "<título>" [--leido "11:13"] [--onces "texto"]
Lee bb/cand3_<clave>.json (patas con cifras y precio_real) y agentes/<clave>_mini_bb.json/.md (elección y análisis).
Escribe entregas/<jornada>/<HHMM>_mini_bb_documento.html y .md (autónomos, sin red)."""
import sys, os, re, json, glob, html, argparse, datetime
import markdown

NOM = {'goles': 'Goles', 'al_arco': 'Tiros al arco', 'remates': 'Remates', 'corners': 'Córners', 'tarjetas': 'Tarjetas',
       'fueras': 'Fueras de juego', 'saques_meta': 'Saques de meta', 'faltas': 'Faltas'}


def js(p):
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else None


def c(x):
    return f'{float(x):g}'.replace('.', ',')


def pr(x):
    return f'{float(x):.2f}'.replace('.', ',')


def pct(x):
    try:
        return f'{float(x) * 100:.0f} %'
    except Exception:
        return '—'


def hora_bogota(ms):
    return (datetime.datetime.utcfromtimestamp(ms / 1000) - datetime.timedelta(hours=5)).strftime('%H:%M')


def nombre_pata(p, loc, vis):
    quien = {'local': loc, 'visitante': vis}.get(p['ambito'], 'Total')
    return f"{quien} · {NOM.get(p['mercado'], p['mercado'])} {p['lado']} {c(p['linea'])}"


def cadena_conj(cj):
    return f"{cj['local'][0]} de {cj['local'][1]} · {cj['visitante'][0]} de {cj['visitante'][1]}"


def buscar_trio(cand, ids):
    s = set(map(str, ids))
    for t in cand['trios']:
        if {p['id'] for p in t['patas']} == s:
            return t
    return None


def patas_por_ids(cand, ids):
    pool = {p['id']: p for p in cand['pool']}
    for t in cand['trios']:
        for p in t['patas']:
            pool.setdefault(p['id'], p)
    return [pool.get(str(i)) for i in ids]


def md_html(txt):
    return markdown.markdown(txt or '', extensions=['tables', 'sane_lists'])


CSS = """
:root{--bg:#f6f5f1;--fg:#1b1d1f;--mut:#5d6368;--card:#fff;--line:#d9d6cc;--acc:#0b6b4f;--bad:#a4342a;--mid:#9a6a00;--chip:#e9f3ee}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14171a;--fg:#e9e8e3;--mut:#9aa1a6;--card:#1c2024;--line:#32383d;--acc:#5fcf9f;--bad:#ff8d80;--mid:#e5b84b;--chip:#1f2e27;color-scheme:dark}}
:root[data-theme=dark]{--bg:#14171a;--fg:#e9e8e3;--mut:#9aa1a6;--card:#1c2024;--line:#32383d;--acc:#5fcf9f;--bad:#ff8d80;--mid:#e5b84b;--chip:#1f2e27;color-scheme:dark}
*{box-sizing:border-box}body{background:var(--bg);color:var(--fg);font:15px/1.5 Inter,system-ui,sans-serif;margin:0;padding-block:20px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
main{max-width:980px;margin:auto}h1{font:700 26px 'Space Grotesk',Inter,sans-serif;margin:0 0 4px;text-wrap:balance}h2{font:700 20px 'Space Grotesk',Inter,sans-serif;margin:0;text-wrap:balance}h3{font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin:18px 0 6px}
.sub{color:var(--mut);margin:0 0 14px}.box{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13.5px}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{color:var(--mut);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
.q{display:inline-block;border-radius:99px;padding:1px 9px;font-size:12px;font-weight:600;background:var(--chip);color:var(--acc)}.q.media{color:var(--mid)}.q.floja,.q.no{color:var(--bad)}
.match{scroll-margin-top:12px}.head{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:baseline;justify-content:space-between}.kv{display:flex;flex-wrap:wrap;gap:6px 18px;color:var(--mut);font-size:13.5px}.kv b{color:var(--fg)}
details{margin-top:10px}summary{cursor:pointer;color:var(--acc);font-weight:600}.ag{border-left:3px solid var(--line);padding-left:12px;margin-top:8px;font-size:14px}.ag table{font-size:12.5px}
.rel{font-size:13.5px}.rel li{margin:3px 0}a{color:var(--acc)}.note{font-size:13px;color:var(--mut)}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('jornada'); ap.add_argument('hhmm'); ap.add_argument('titulo')
    ap.add_argument('--leido', default='11:13'); ap.add_argument('--onces', default='probables de Sofascore (leídos el 9-dic ≈22:00)')
    ap.add_argument('--fecha', default='jueves 10-dic-2026'); ap.add_argument('--avisos', default='')
    a = ap.parse_args()
    J = a.jornada.rstrip('/')
    dia = os.path.basename(J)
    cands = sorted(glob.glob(f'{J}/bb/cand3_*.json'))
    filas = []
    for pth in cands:
        cand = json.load(open(pth, encoding='utf8'))
        clave = os.path.basename(pth)[len('cand3_'):-5]
        ag = js(f'{J}/agentes/{clave}_mini_bb.json')
        mdag = open(f'{J}/agentes/{clave}_mini_bb.md', encoding='utf8').read() if os.path.exists(f'{J}/agentes/{clave}_mini_bb.md') else ''
        loc, vis = [x.strip() for x in cand['partido'].split(' - ', 1)]
        f = dict(clave=clave, cand=cand, ag=ag, md=mdag, loc=loc, vis=vis, hora=hora_bogota(cand['hora']))
        if ag and ag.get('principal') and ag['principal'].get('ids'):
            ids = ag['principal']['ids']
            f['trio'] = buscar_trio(cand, ids)
            f['patas'] = patas_por_ids(cand, ids)
            if ag.get('alternativa') and ag['alternativa'].get('ids'):
                f['trio_alt'] = buscar_trio(cand, ag['alternativa']['ids'])
                f['patas_alt'] = patas_por_ids(cand, ag['alternativa']['ids'])
        filas.append(f)
    filas.sort(key=lambda x: (x['hora'] < '12:00', x['hora'], x['loc']))   # 23:00 (noche) antes que la madrugada

    # ---------- Markdown ----------
    M = [f'# {a.titulo}', '', f'**{a.fecha}** · partidos del turno indicado (horas Bogotá). Precios REALES del cupón (`mc-leg` de Betano) leídos a las {a.leido} (Bogotá). Onces: {a.onces}.', '',
         'Formato `cuota27`: Bet Builder de un partido, 3 patas de familias distintas, cuota por pata ≈ 1,30–1,55, sin boost. El usuario decide y apuesta.', '',
         '## Resumen', '', '| Partido | Combo | Precio real | X de 10 conjunto | p modelo | 1/precio | Calidad |', '|---|---|---|---|---|---|---|']
    for f in filas:
        t = f.get('trio'); ag = f['ag'] or {}
        if t and f.get('patas') and all(f['patas']):
            comb = ' + '.join(nombre_pata(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['patas'])
            M.append(f"| {f['loc']} – {f['vis']} | {comb} | {pr(t.get('precio_real') or 0)} | {cadena_conj(t['conjunto'])} | {pct(t.get('p_modelo'))} | {pct(1/t['precio_real']) if t.get('precio_real') else '—'} | {ag['principal'].get('calidad','—')} |")
        else:
            M.append(f"| {f['loc']} – {f['vis']} | {(ag.get('no_arma') or 'sin análisis aún')} | — | — | — | — | no se arma |")
    M.append('')
    for f in filas:
        ag = f['ag'] or {}
        M += [f"## {f['hora']} · {f['loc']} – {f['vis']}", '']
        t = f.get('trio')
        if ag.get('no_arma'):
            M += [f"**No se arma:** {ag['no_arma']}", '']
        if not t and ag.get('no_arma') and f.get('patas') and all(f['patas']):
            pp = ag['principal']
            M += ['Mejor trío posible (SIN precio real leído, no es un combo para jugar):', '', '| Pata | Cuota | X de 10 (local · visitante) | Esperado | Colchón | p modelo |', '|---|---|---|---|---|---|']
            for p_ in f['patas']:
                M.append(f"| {nombre_pata(p_, f['loc'], f['vis'])} | {pr(p_['precio'])} | {p_['x_local'][0]}/{p_['x_local'][1]} · {p_['x_visit'][0]}/{p_['x_visit'][1]} | {str(p_.get('esperado')).replace('.', ',')} | {str(p_.get('colchon')).replace('.', ',')} | {pct(p_.get('p_modelo')) if p_.get('p_modelo') not in (None,'None','') else 'sin modelo'} |")
            M.append('')
        if t and f.get('patas') and all(f['patas']):
            pp = ag['principal']
            M += [f"**Precio real {pr(t['precio_real'])}** · X de 10 conjunto: {cadena_conj(t['conjunto'])} · p modelo {pct(t.get('p_modelo'))} contra {pct(1/t['precio_real'])} que exige el precio · calidad **{pp.get('calidad')}**", '',
                  '| Pata | Cuota | X de 10 (local · visitante) | Directos | Esperado | Colchón | p modelo | Respaldo | Efecto del once |', '|---|---|---|---|---|---|---|---|---|']
            for i, p in enumerate(f['patas']):
                M.append(f"| {nombre_pata(p, f['loc'], f['vis'])} | {pr(p['precio'])} | {p['x_local'][0]}/{p['x_local'][1]} · {p['x_visit'][0]}/{p['x_visit'][1]} | {p['directos'][0]}/{p['directos'][1]} | {str(p.get('esperado')).replace('.', ',')} | {str(p.get('colchon')).replace('.', ',')} | {pct(p.get('p_modelo')) if p.get('p_modelo') not in (None,'None','') else 'sin modelo'} | {(pp.get('respaldo') or ['']*3)[i]} | {(pp.get('efecto_once') or ['']*3)[i]} |")
            M += ['', f"- **Por pata:** " + ' · '.join(f"({i+1}) {x}" for i, x in enumerate(pp.get('breve') or [])),
                  f"- **Contexto:** {pp.get('contexto_breve','')}", f"- **Lo que lo rompe:** {pp.get('rompe_breve','')}", f"- **Por qué este:** {pp.get('por_que','')}", f"- **Once oficial (≈11:48):** {ag.get('once_oficial') or 'no revisado'}"]
            alt = ag.get('alternativa') or {}
            if alt.get('ids'):
                tx = ''
                if f.get('trio_alt') and f.get('patas_alt') and all(f['patas_alt']):
                    tx = ' + '.join(nombre_pata(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['patas_alt']) + f" → precio real {pr(f['trio_alt'].get('precio_real') or 0)}, conjunto {cadena_conj(f['trio_alt']['conjunto'])}"
                M.append(f"- **Alternativa:** {tx}. {alt.get('texto','')}")
            M.append('')
        if f['md']:
            M += ['<details><summary>Análisis completo del partido</summary>', '', f['md'], '', '</details>', '']
    onc = open(f'{J}/onces_oficiales_1150.md', encoding='utf8').read() if os.path.exists(f'{J}/onces_oficiales_1150.md') else ''
    if onc:
        M += ['## Onces oficiales frente a los probables', '', onc, '']
    if a.avisos:
        M += ['## Avisos de datos', '', a.avisos, '']
    M += ['---', '', '**Límites:** una sola lectura de cuotas (' + a.leido + '); onces probables, no oficiales; los criterios (cumple, X de 10, colchón) son de tipsters y medios sin resultados verificados; la serie de tarjetas solo trae amarillas (Betano cuenta puntos); '
          'la p del modelo en patas de jugador/faltas puede faltar; solo se preciaron los 20 mejores tríos de cada partido; el «X de 10 conjunto» mide facilidad, no probabilidad.']
    base = f'entregas/{dia}/{a.hhmm}_mini_bb_documento'
    os.makedirs(os.path.dirname(base), exist_ok=True)
    open(base + '.md', 'w', encoding='utf8').write('\n'.join(M))

    # ---------- HTML ----------
    H = ['<title>Mini BB</title><style>' + CSS + '</style><main>',
         f'<h1>{html.escape(a.titulo)}</h1><p class="sub">{html.escape(a.fecha)} · precios reales del cupón (<code>mc-leg</code>) leídos a las {html.escape(a.leido)} (Bogotá) · onces: {html.escape(a.onces)} · el usuario decide y apuesta.</p>',
         '<div class="box"><b>Cómo leerlo.</b> Cada partido trae un combo de 3 patas (familias distintas, cuota por pata ≈ 1,30–1,55, sin boost). Por pata: cuota, X de 10 de cada equipo (en cuántos de sus últimos 10 partidos se dio), directos, esperado y colchón, probabilidad del modelo, qué la respalda (regularidad, contexto o ambos) y cómo la afecta el once probable. «X de 10 conjunto» = en cuántos de los últimos 10 de cada equipo se dieron las 3 patas a la vez (facilidad, no probabilidad). «p modelo» conjunta se compara con 1/precio: si es menor, el precio paga menos de lo justo.</div>',
         '<h3>Resumen de los partidos</h3><div class="box tw"><table><tr><th>Hora</th><th>Partido</th><th>Combo</th><th>Precio</th><th>Conjunto</th><th>p modelo</th><th>1/precio</th><th>Calidad</th></tr>']
    for f in filas:
        t = f.get('trio'); ag = f['ag'] or {}
        anc = f"<a href='#{f['clave']}'>{html.escape(f['loc'])} – {html.escape(f['vis'])}</a>"
        if t and f.get('patas') and all(f['patas']):
            comb = '<br>'.join(html.escape(nombre_pata(p, f['loc'], f['vis'])) + f' @{pr(p["precio"])}' for p in f['patas'])
            q = ag['principal'].get('calidad', '—')
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>{comb}</td><td><b>{pr(t['precio_real'])}</b></td><td>{html.escape(cadena_conj(t['conjunto']))}</td><td>{pct(t.get('p_modelo'))}</td><td>{pct(1/t['precio_real'])}</td><td><span class='q {q}'>{q}</span></td></tr>")
        else:
            H.append(f"<tr><td>{f['hora']}</td><td>{anc}</td><td>{html.escape(ag.get('no_arma') or 'pendiente')}</td><td>—</td><td>—</td><td>—</td><td>—</td><td><span class='q no'>no se arma</span></td></tr>")
    H.append('</table></div>')
    for f in filas:
        ag = f['ag'] or {}; t = f.get('trio')
        H.append(f"<section class='box match' id='{f['clave']}'><div class='head'><h2>{html.escape(f['loc'])} – {html.escape(f['vis'])}</h2><span class='sub'>{f['hora']} Bogotá</span></div>")
        if ag.get('no_arma'):
            H.append(f"<p><b>No se arma:</b> {html.escape(ag['no_arma'])}</p>")
        if not t and ag.get('no_arma') and f.get('patas') and all(f['patas']):
            H.append('<p class="note">Mejor trío posible (SIN precio real leído; no es un combo para jugar):</p><div class="tw"><table><tr><th>Pata</th><th>Cuota</th><th>X de 10</th><th>Esperado</th><th>Colchón</th><th>p modelo</th></tr>')
            for p_ in f['patas']:
                pm_ = pct(p_.get('p_modelo')) if p_.get('p_modelo') not in (None, 'None', '') else 'sin modelo'
                H.append(f"<tr><td>{html.escape(nombre_pata(p_, f['loc'], f['vis']))}</td><td>{pr(p_['precio'])}</td><td>{p_['x_local'][0]}/{p_['x_local'][1]} · {p_['x_visit'][0]}/{p_['x_visit'][1]}</td><td>{str(p_.get('esperado')).replace('.', ',')}</td><td>{str(p_.get('colchon')).replace('.', ',')}</td><td>{pm_}</td></tr>")
            H.append('</table></div>')
        if t and f.get('patas') and all(f['patas']):
            pp = ag['principal']; q = pp.get('calidad', '—')
            H.append(f"<div class='kv'><span>Precio real <b>{pr(t['precio_real'])}</b></span><span>X de 10 conjunto <b>{html.escape(cadena_conj(t['conjunto']))}</b></span><span>p modelo <b>{pct(t.get('p_modelo'))}</b> vs 1/precio <b>{pct(1/t['precio_real'])}</b></span><span class='q {q}'>{q}</span></div>")
            H.append('<div class="tw"><table><tr><th>Pata</th><th>Cuota</th><th>X de 10</th><th>Directos</th><th>Esperado</th><th>Colchón</th><th>p modelo</th><th>Respaldo</th><th>Efecto del once</th></tr>')
            for i, p in enumerate(f['patas']):
                pm = pct(p.get('p_modelo')) if p.get('p_modelo') not in (None, 'None', '') else 'sin modelo'
                H.append(f"<tr><td><b>{html.escape(nombre_pata(p, f['loc'], f['vis']))}</b><br><span class='note'>{html.escape((pp.get('breve') or ['']*3)[i])}</span></td><td>{pr(p['precio'])}</td><td>{p['x_local'][0]}/{p['x_local'][1]} · {p['x_visit'][0]}/{p['x_visit'][1]}</td><td>{p['directos'][0]}/{p['directos'][1]}</td><td>{str(p.get('esperado')).replace('.', ',')}</td><td>{str(p.get('colchon')).replace('.', ',')}</td><td>{pm}</td><td>{html.escape((pp.get('respaldo') or ['']*3)[i])}</td><td>{html.escape((pp.get('efecto_once') or ['']*3)[i])}</td></tr>")
            H.append('</table></div>')
            H.append(f"<ul class='rel'><li><b>Contexto:</b> {html.escape(pp.get('contexto_breve',''))}</li><li><b>Lo que lo rompe:</b> {html.escape(pp.get('rompe_breve',''))}</li><li><b>Por qué este y no otro:</b> {html.escape(pp.get('por_que',''))}</li><li><b>Once oficial (≈11:48):</b> {html.escape(str(ag.get('once_oficial') or 'no revisado'))}</li>")
            alt = ag.get('alternativa') or {}
            if alt.get('ids'):
                tx = ''
                if f.get('trio_alt') and f.get('patas_alt') and all(f['patas_alt']):
                    tx = ' + '.join(nombre_pata(p, f['loc'], f['vis']) + f' @{pr(p["precio"])}' for p in f['patas_alt']) + f" → precio real {pr(f['trio_alt'].get('precio_real') or 0)}, conjunto {cadena_conj(f['trio_alt']['conjunto'])}. "
                H.append(f"<li><b>Alternativa:</b> {html.escape(tx + alt.get('texto',''))}</li>")
            H.append('</ul>')
        if f['md']:
            H.append(f"<details><summary>Análisis completo del partido</summary><div class='ag'>{md_html(f['md'])}</div></details>")
        H.append('</section>')
    if onc:
        H.append('<details class="box"><summary>Onces oficiales frente a los probables (todos los partidos)</summary><div class="ag">' + md_html(onc) + '</div></details>')
    if a.avisos:
        H.append('<div class="box"><b>Avisos de datos.</b> ' + html.escape(a.avisos) + '</div>')
    H.append(f"<p class='note'><b>Límites.</b> Una sola lectura de cuotas ({html.escape(a.leido)}); onces probables, no oficiales; criterios de tipsters y medios sin resultados verificados; la serie de tarjetas solo trae amarillas (Betano cuenta puntos); p del modelo ausente en algunas patas (faltas, jugador); solo se preciaron los 20 mejores tríos por partido; «X de 10 conjunto» mide facilidad, no probabilidad.</p></main>")
    open(base + '.html', 'w', encoding='utf8').write('<meta name="claude:viewport-fit-sides" content="cover">' + '\n'.join(H))
    print('listo', base, len(filas), 'partidos;', sum(1 for f in filas if f.get('trio')), 'con combo')


if __name__ == '__main__':
    main()
