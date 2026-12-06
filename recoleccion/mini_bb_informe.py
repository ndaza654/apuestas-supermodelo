#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Entrega COMPACTA de los mini BB (formato cuota27), plantilla fija de `estrategias/plantilla_mini_bb.md` (formato pedido por el usuario el 5-dic-2026 23:56).
Uso: python3 recoleccion/mini_bb_informe.py jornadas/AAAA-MM-DD HHMM --fecha "sáb 5-dic-2026 23:59" [--pedido "..."] [--no-arma "..."] [--chat]
Lee bb/bb_boost_resumen.json (combos con `breve` [una frase por pata], `contexto_breve`, `rompe_breve`, `alternativa`) y bb/cand3_<clave>.json (datos de cada pata).
Escribe entregas/<jornada>/<HHMM>_mini_bb_<jornada>.md y con --chat imprime solo el cuerpo (para pegarlo en el chat)."""
import sys, os, json, argparse

NOM = {'goles': 'Goles', 'al_arco': 'Tiros al arco', 'remates': 'Remates', 'corners': 'Córners', 'tarjetas': 'Tarjetas', 'fueras': 'Fueras de juego', 'saques_meta': 'Saques de meta', 'faltas': 'Faltas'}


SOLO = None   # lista de claves a incluir (se fija con --solo)


def c(x):
    return f'{x:g}'.replace('.', ',')


def js(p):
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else None


def corto(n):
    return n.replace('Atletico', 'Atlético').split(' ')[0] if False else n


def pr(x):
    return f'{x:.2f}'.replace('.', ',')


def conj_txt(cb):
    import re
    pr_ = re.findall(r'(\d+) de (\d+)', cb['conjunto'])
    return ' y '.join(f'{a}/{b}' for a, b in pr_)


def pata_linea(p, loc, vis):
    amb = p['ambito']
    quien = {'local': loc, 'visitante': vis}.get(amb, '')
    base = f"{quien + ' ' if quien else ''}{NOM[p['mercado']].lower()}{' totales' if not quien else ''} {p['lado']} {c(p['linea'])}"
    base = base[0].upper() + base[1:]
    a, b = p['x_local'], p['x_visit']
    ser = f"{a[0]}/{a[1]} y {b[0]}/{b[1]}" if amb != 'visitante' else f"{b[0]}/{b[1]} y {a[0]}/{a[1]}"
    d = f", directos {p['directos'][0]}/{p['directos'][1]}" if p['directos'][1] else ''
    ec = f", esperado {str(p['esperado']).replace('.', ',')}, colchón {str(p['colchon']).replace('.', ',')}" if p.get('esperado') not in (None, 'None', '') else ''
    return f"{base} @{pr(p['precio'])} ({ser}{d}{ec})"


def calidad(cb):
    eq = 1 / cb['precio_bb']; m = min(int(x) for x in [cb['conjunto'].split(' de ')[1].split(' ')[0] if False else 0]) if False else None
    nums = []
    for tr in cb['conjunto'].replace('·', ' ').split(' juntos')[0].split():
        pass
    import re
    ns = [int(x) for x in re.findall(r'(\d+) de \d+', cb['conjunto'])]
    mn = min(ns) if ns else 0
    pm = cb.get('p_modelo')   # None = el modelo no calcula alguna pata (se declara en el combo: `sin_modelo`)
    if pm is None:
        q = 'media' if mn >= 5 else 'floja'
        return q + ', sin p del modelo'
    if mn >= 6 and cb['p_modelo'] >= eq:
        q = 'buena'
    elif mn >= 5 or cb['p_modelo'] >= eq:
        q = 'media'
    else:
        q = 'floja'
    if mn < 5 and q == 'media':
        q = 'floja'
    if cb['p_modelo'] < 0.8 * eq:
        q += ', precio bajo'
    return q


def cuerpo(dia, R):
    ks = [k for k in R if k != 'leido' and (not SOLO or k in SOLO)]; o = []
    for k in ks:
        v = R[k]; cb = v['combos'][0]; loc, vis = v.get('cortos') or v['partido'].split(' - ', 1)
        pool = {p['id']: p for p in (js(f'{dia}/bb/cand3_{k}.json') or {}).get('pool', [])}
        h = (v.get('hora_bogota') or '')
        ps = [pool.get(i) for i in cb['ids']]
        o.append(f"**{loc} – {vis} ({h}) · {pr(cb['precio_bb'])} · conjunto {conj_txt(cb)} · combo: {calidad(cb)}**")
        for i, p in enumerate(ps):
            if p:
                o.append(f"- {pata_linea(p, loc, vis)}. {(cb.get('breve') or [''] * 3)[i]}")
        pp_ = cb.get('p_patas')
        okp = [(float(pp_[i]), i) for i in range(len(ps))] if pp_ and len(pp_) == len(ps) else [(float(p['p_modelo']), i) for i, p in enumerate(ps) if p and p.get('p_modelo') not in (None, '')]
        if okp and len(okp) == len(ps):
            sol, deb = max(okp)[1] + 1, min(okp)[1] + 1
            o.append(f"- Por probabilidad del modelo: la más sólida es la pata {sol} ({round(max(okp)[0]*100)} %) y la más débil la pata {deb} ({round(min(okp)[0]*100)} %).")
        o.append(f"- Contexto: {cb.get('contexto_breve', '')}")
        ptxt = f"p del modelo {round(cb['p_modelo']*100)} %" if cb.get('p_modelo') is not None else f"p del modelo: no calculada ({cb.get('sin_modelo', 'sin modelo')})"
        o.append(f"- Combo: {ptxt} contra {round(100/cb['precio_bb'])} % que exige el precio (producto de cuotas {pr(cb['precio_producto'])}). Lo rompe: {cb.get('rompe_breve', '')}")
        if cb.get('alternativa'):
            o.append(f"- Alternativa: {cb['alternativa']}")
        o.append('')
    return o


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('jornada'); ap.add_argument('hhmm')
    ap.add_argument('--fecha', default=''); ap.add_argument('--pedido', default=''); ap.add_argument('--no-arma', default=''); ap.add_argument('--chat', action='store_true'); ap.add_argument('--solo', default='')
    a = ap.parse_args(); dia = a.jornada.rstrip('/'); jd = os.path.basename(dia)
    global SOLO
    SOLO = [x for x in a.solo.split(',') if x] or None
    R = js(f'{dia}/bb/bb_boost_resumen.json') or {}
    cu = cuerpo(dia, R)
    if a.chat:
        print('\n'.join(cu)); return
    o = [f'# Mini BB de un partido (≈ 3, sin boost) · jornada del {jd}\n', f'**Entrega:** {a.fecha} (Bogotá) · {a.pedido}', f"**Cuotas:** {R.get('leido', '')}.",
         '**Formato:** `cuota27` (3 patas de familias distintas, cuota por pata 1,30–1,55, sin boost); 0,5 u por combo (1 u = 3.700 COP). Registrados en `bb/bb_boost_resumen.json` antes de enviarse.',
         '**Cómo leer:** «X/10 y Y/10» = primero el equipo de la línea (o el local, si es total) y luego lo que concede el rival (o el visitante); «conjunto» = en cuántos de los últimos 10 de cada equipo se dieron las tres patas a la vez; **no es una probabilidad** ni demuestra ventaja. Sin onces salvo que se diga; serie de tarjetas solo amarillas; cuota por pata del cupón no leída por separado.\n'] + cu
    if a.no_arma:
        o += ['**No se arma:** ' + a.no_arma]
    d = os.path.join('entregas', jd); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f'{a.hhmm}_mini_bb_{jd}.md'); open(out, 'w', encoding='utf8').write('\n'.join(o) + '\n'); print(out)


if __name__ == '__main__':
    main()
