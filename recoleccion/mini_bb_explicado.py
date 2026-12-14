#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Explicación larga de cada mini BB (pedido del usuario 14-dic 11:39): por pata, la regularidad con los números
partido a partido de los últimos 10 de cada equipo, el contexto, y la combinada en conjunto (en qué partidos se dieron
todas las patas juntas) con la p del modelo frente a la que pide la cuota de Betano.
Uso: python3 recoleccion/mini_bb_explicado.py jornadas/AAAA-MM-DD salida.md [--solo clave1,clave2] [--chat]
Lee bb/bb_boost_resumen.json (registrar_mini_bb_betano.py), entradas/<clave>.json (forma) y bb/mini_bb_*.json (breve, contexto)."""
import sys, os, json, glob

KEY = {'corners': 'c', 'faltas': 'f', 'al arco': 'sot', 'remates': 'sh', 'goles': 'g', 'tarjetas': 'y', 'fueras': 'off', 'saques meta': 'gk'}
NOM = {'goles': 'goles', 'al arco': 'tiros al arco', 'remates': 'remates', 'corners': 'córners', 'tarjetas': 'tarjetas (amarillas)',
       'fueras': 'fueras de juego', 'saques meta': 'saques de meta', 'faltas': 'faltas'}
c = lambda x: f'{x:g}'.replace('.', ',')


def parse(s):
    amb, rest = s.split(' ', 1)
    ln, lado = rest.rsplit(' ', 1)
    mer, num = ln.rsplit(' ', 1)
    return amb, mer, float(num), lado


def serie(F, team, amb, mer):
    out = []
    for m in (F.get(team) or [])[:10]:
        p = (m.get('stats') or {}).get(KEY[mer])
        if not p or p[0] is None or p[1] is None:
            out.append((m, None)); continue
        v = p[0] + p[1] if amb == 'total' else (p[0] if amb == team else p[1])
        out.append((m, v))
    return out


def ok(v, ln, lado):
    return v is not None and ((v > ln) if lado == 'Más' else (v < ln))


def que_cuenta(amb, team, cortos, mer):
    if amb == 'total':
        return f'{NOM[mer]} del partido en los últimos 10 de {cortos[0 if team == "local" else 1]}'
    dueño = cortos[0 if amb == 'local' else 1]
    serie_de = cortos[0 if team == 'local' else 1]
    if amb == team:
        return f'{NOM[mer]} de {dueño} en sus últimos 10'
    return f'{NOM[mer]} que le hicieron los rivales a {serie_de} en sus últimos 10 (lo que concede)'


def explicar(v, e, combo, txt):
    F = e['ficha']['forma']
    cortos = v['cortos']
    L = []
    if combo['tipo'] == 'principal':
        L.append(f"### {v['partido']} · {v['hora_bogota']} (Bogotá)")
        L.append('')
    pre = combo['precio_bb']
    L.append(f"**{'Combinada principal' if combo['tipo'] == 'principal' else 'Alternativa'}: cuota real de Betano {c(pre)}** "
             f"(si se pagaran por separado darían {c(combo['precio_producto'])}).")
    L.append(f"- Modelo: se da el {combo['p_modelo'] * 100:.0f} % de las veces. La cuota {c(pre)} pide {100 / pre:.0f} %. "
             + ('Paga más de lo que dice el modelo.' if combo['p_modelo'] * pre >= 1.0 else f'Paga {100 - combo["p_modelo"] * pre * 100:.0f} % menos de lo justo según el modelo.'))
    L.append('')
    patas = [parse(s) for s in combo['patas']]
    for j, (amb, mer, ln, lado) in enumerate(patas):
        quien = 'del partido' if amb == 'total' else f'de {cortos[0 if amb == "local" else 1]}'
        L.append(f"**Pata {j + 1}: {NOM[mer][0].upper() + NOM[mer][1:]} {quien} {lado} de {c(ln)} @{c(combo['cuotas_cupon'][j])}**")
        L.append(f"- Modelo: espera {c(round(combo['esperado'][j], 1))}, margen de {c(round(abs(combo['colchon'][j]), 1))} hasta la línea; "
                 f"se da el {combo['p_patas'][j] * 100:.0f} % (la cuota pide {100 / combo['cuotas_cupon'][j]:.0f} %).")
        for team in ('local', 'visitante'):
            s = serie(F, team, amb, mer)
            vals = [x for x in s if x[1] is not None]
            n_ok = sum(ok(x[1], ln, lado) for x in vals)
            det = ', '.join(f"{x[1]:g}{'✓' if ok(x[1], ln, lado) else '✗'} {x[0].get('rival', '?')[:14].strip()}" for x in vals)
            L.append(f"- {(lambda t: t[0].upper() + t[1:])(que_cuenta(amb, team, cortos, mer))}: **{n_ok} de {len(vals)}**. {det}.")
        br = (txt.get('breve') or [''] * 3)[j] if txt else ''
        if br:
            L.append(f'- Por qué: {br}')
        L.append('')
    # conjunto partido a partido
    L.append('**Las patas juntas (últimos 10 de cada equipo)**')
    for team in ('local', 'visitante'):
        ss = [serie(F, team, a, m) for a, m, _, _ in patas]
        marks = []
        hit = tot = 0
        for i in range(len(ss[0])):
            vs = [s[i][1] for s in ss]
            if any(x is None for x in vs):
                continue
            tot += 1
            oks = [ok(vs[k], patas[k][2], patas[k][3]) for k in range(len(patas))]
            hit += all(oks)
            falla = [str(k + 1) for k in range(len(oks)) if not oks[k]]
            marks.append(f"{ss[0][i][0].get('rival', '?')[:14].strip()} " + ('✓' if all(oks) else f"✗ (pata {', '.join(falla)})"))
        L.append(f"- {cortos[0 if team == 'local' else 1]}: **{hit} de {tot}** juntas. " + '; '.join(marks) + '.')
    L.append('')
    return L


def main():
    J, out = sys.argv[1], sys.argv[2]
    solo = None
    if '--solo' in sys.argv:
        solo = sys.argv[sys.argv.index('--solo') + 1].split(',')
    d = json.load(open(os.path.join(J, 'bb', 'bb_boost_resumen.json'), encoding='utf8'))
    spec = {}
    for f in sorted(glob.glob(os.path.join(J, 'bb', 'mini_bb_*.json'))):
        spec.update(json.load(open(f, encoding='utf8')).get('partidos', {}))
    L = []
    d = {k: v for k, v in d.items() if isinstance(v, dict) and v.get('combos')}
    for k in sorted(d, key=lambda k: (d[k]['hora_bogota'], k)):
        if solo and k not in solo:
            continue
        v = d[k]
        e = json.load(open(os.path.join(J, 'entradas', k + '.json'), encoding='utf8'))
        sp = spec.get(k, {})
        arb = e['ficha'].get('arbitro') or {}
        for combo in v['combos']:
            L += explicar(v, e, combo, sp if combo['tipo'] == 'principal' else None)
            if combo['tipo'] != 'principal':
                por = (sp.get('alternativa') or {}).get('por_que')
                if por:
                    L.append(f'Por qué la alternativa: {por}'); L.append('')
        ctx = [sp.get('contexto') or v.get('nota', '')]
        if arb.get('nombre') and arb['nombre'].split()[0].lower() not in ' '.join(ctx).lower():
            am = arb.get('amarillas_pp_historial') or arb.get('amarillas_pp')
            ctx.append(f"Árbitro {arb['nombre']}" + (f", {c(am)} amarillas por partido" if am else ', sin historial leído'))
        L.append('**Contexto:** ' + ' '.join(x.rstrip('.') + '.' for x in ctx if x))
        if sp.get('rompe'):
            L.append(f"**Qué la rompe:** {sp['rompe']}")
        L.append('')
        L.append('---')
        L.append('')
    open(out, 'w', encoding='utf8').write('\n'.join(L) + '\n')
    print(out, len(L), 'líneas')


if __name__ == '__main__':
    main()
