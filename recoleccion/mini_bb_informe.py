#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Entrega explicada de los mini BB (formato cuota27) con la plantilla fija de `estrategias/plantilla_mini_bb.md`.
Uso: python3 recoleccion/mini_bb_informe.py jornadas/AAAA-MM-DD HHMM [--enfoque "texto"] [--fecha "sáb 5-dic-2026 23:50"] [--pedido "texto"] [--no-arma "texto"]
Lee bb/bb_boost_resumen.json (combos con formato cuota27; campos `explicacion` [una por pata], `rompe`, `alternativa`), bb/cand3_<clave>.json (datos de cada pata),
contexto/<clave>.json, notas/, previas_flashscore/, arbitros/. Escribe entregas/<AAAA-MM-DD de la entrega>/<HHMM>_mini_bb_<jornada>.md."""
import sys, os, json, argparse

FAM = {'goles': 'goles', 'al_arco': 'al_arco', 'remates': 'remates', 'corners': 'corners', 'tarjetas': 'tarjetas', 'fueras': 'fueras', 'saques_meta': None, 'faltas': 'faltas'}
NOM = {'goles': 'Goles', 'al_arco': 'Tiros al arco', 'remates': 'Remates', 'corners': 'Córners', 'tarjetas': 'Tarjetas', 'fueras': 'Fueras de juego', 'saques_meta': 'Saques de meta', 'faltas': 'Faltas'}
SIG = {'+': '✅ a favor', '=': '➖ neutro', '-': '⚠️ en contra'}


def js(p):
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else None


def pata_txt(p, loc, vis):
    amb = p['ambito']
    quien = loc if amb == 'local' else vis if amb == 'visitante' else 'el partido'
    return f"{NOM[p['mercado']]} · {quien} · {p['lado']} {p['linea']:g}"


def series(p, loc, vis):
    a, b = p['x_local'], p['x_visit']
    if p['ambito'] == 'total':
        return f"{loc} {a[0]} de {a[1]} · {vis} {b[0]} de {b[1]} (total del partido en sus últimos 10)"
    if p['ambito'] == 'local':
        return f"propia ({loc}) {a[0]} de {a[1]} · lo que concede {vis} {b[0]} de {b[1]}"
    return f"propia ({vis}) {b[0]} de {b[1]} · lo que concede {loc} {a[0]} de {a[1]}"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('jornada'); ap.add_argument('hhmm')
    ap.add_argument('--enfoque', default=''); ap.add_argument('--fecha', default=''); ap.add_argument('--pedido', default=''); ap.add_argument('--no-arma', default='')
    ap.add_argument('--fuera', default='')
    a = ap.parse_args(); dia = a.jornada.rstrip('/'); jd = os.path.basename(dia)
    R = js(f'{dia}/bb/bb_boost_resumen.json') or {}
    o = [f'# Mini BB de un partido (≈ 3, sin boost) · jornada del {jd}\n',
         f'**Fecha y hora de la entrega:** {a.fecha} (Bogotá) · {a.pedido}',
         f"**Cuotas:** {R.get('leido', '')}.", '**Formato:** `cuota27` (3 patas de familias distintas, cuota por pata 1,30–1,55, **sin boost**). Monto sugerido 0,5 u por combo (1 u = 3.700 COP). Registrados antes de enviarse en `bb/bb_boost_resumen.json`.',
         '**Límites:** una sola lectura de cuotas (sin CLV); onces sin publicar (probables) salvo que se diga lo contrario; la serie de tarjetas cuenta solo amarillas; el «X de 10 conjunto» mide qué tan fácil fue la combinación en la forma reciente y **no es una probabilidad**; la «p modelo» es el producto de las p de las patas (sin medir correlación) y **no demuestra ventaja** sobre el precio; la cuota de cada pata en el cupón no se lee por separado (solo el total).\n']
    if a.enfoque:
        o += ['## Enfoque de mercados', a.enfoque + '\n']
    o += ['## Resumen', '| Partido (hora Bogotá) | Precio real | Conjunto | p modelo | Equilibrio (1/precio) |', '|---|---|---|---|---|']
    ks = [k for k in R if k != 'leido']
    for k in ks:
        v = R[k]; c = v['combos'][0]; h = (v.get('hora_bogota') or v.get('hora') or '')[-5:]
        o.append(f"| {v['partido']} ({h}) | **{c['precio_bb']}** | {c['conjunto']} | {round(c['p_modelo']*100)} % | {round(100/c['precio_bb'])} % |")
    o.append('\n## Por partido')
    for k in ks:
        v = R[k]; c = v['combos'][0]; loc, vis = v['partido'].split(' - ', 1)
        cd = js(f'{dia}/bb/cand3_{k}.json') or {}; pool = {p['id']: p for p in cd.get('pool', [])}
        ct = (js(f'{dia}/contexto/{k}.json') or {}).get('mercados', {}); n = js(f'{dia}/notas/{k}.json') or {}
        pv = js(f'{dia}/previas_flashscore/{k}.json'); ar = js(f'{dia}/arbitros/{k}.json')
        o.append(f"\n### {v['partido']} ({(v.get('hora_bogota') or '')}) · precio real **{c['precio_bb']}** (producto de cuotas {c['precio_producto']}) · {c['tipo']}")
        o.append('**Situación**')
        o.append(f"- Tabla y qué se juega: {n.get('se_juega', '—')}. {n.get('tabla', '')}")
        o.append(f"- Previa de Flashscore: {pv['apuesta']['texto'] + ' (' + pv['autor'] + ')' if pv else 'sin previa humana'}" + (f". Bajas leídas: {'; '.join(pv['bajas'])}" if pv and pv.get('bajas') else ''))
        o.append(f"- Árbitro: {ar['arbitro'] + ' — ' + str(ar['amarillas_pp_total']) + ' amarillas + ' + str(ar['rojas_pp_total']) + ' rojas por partido (ValueStats, últimos 20)' if ar else 'sin anunciar'} · Onces: {v.get('onces', 'sin publicar')}")
        g = (n.get('guion') or {}); o.append(f"- Guion base: domina «{g.get('domina', '—')}», ritmo «{g.get('ritmo') or 'sin declarar'}».")
        o.append('')
        for i, (pid, q) in enumerate(zip(c['ids'], c['cuotas_catalogo']), 1):
            p = pool.get(pid)
            if not p:
                o.append(f"**Pata {i}:** {c['patas'][i-1]} @{q} (sin datos en el pool)"); continue
            o.append(f"**Pata {i} · {pata_txt(p, loc, vis)} @{q}**")
            o.append(f"- Dato: «X de 10» → {series(p, loc, vis)}; directos {p['directos'][0]} de {p['directos'][1]}; esperado {p['esperado']} (colchón {p['colchon']}); p del modelo {round(float(p['p_modelo'])*100)} %.")
            exp = (c.get('explicacion') or [])
            if i - 1 < len(exp):
                o.append(f"- Qué la apoya y qué la contradice: {exp[i-1]}")
            f = FAM.get(p['mercado'])
            lc = ct.get(f, []) if f else []
            if lc:
                flip = {'+': '-', '-': '+', '=': '='}
                lc = [(flip[s] if p['lado'] == 'Menos' else s, t) for s, t in lc]
                o.append(f"- Contexto del mercado en este partido (leído; mirado desde «{p['lado']}»; el contexto es del partido, no solo de esta línea): " + ' '.join(f"{SIG.get(s, s)}: {t}" for s, t in lc))
        o.append(f"\n**Cómo se combinan:** precio real {c['precio_bb']} frente a producto {c['precio_producto']} ({'Betano lo baja porque las patas se parecen' if c['precio_bb'] < c['precio_producto'] else 'Betano lo sube porque las patas se contradicen en parte'}); conjunto: {c['conjunto']}; p modelo {round(c['p_modelo']*100)} % frente a un equilibrio de {round(100/c['precio_bb'])} %.")
        if c.get('rompe'):
            o.append(f"**Qué lo rompe:** {c['rompe']}")
        if c.get('alternativa'):
            o.append(f"**Alternativa:** {c['alternativa']}")
    if a.no_arma:
        o += ['\n## No se arma', a.no_arma]
    o += ['\n## Cómo se califica', 'El combo queda con `formato: cuota27`; en el balance `calificar_bb.py` lo marca pata por pata con el valor real y `balance_bb3.py` lo mide aparte (acierto contra lo que dice el precio).']
    fecha_ent = a.fecha.split(' ')[1] if a.fecha else ''
    d = os.path.join('entregas', a.fuera or jd); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f'{a.hhmm}_mini_bb_{jd}.md'); open(out, 'w', encoding='utf8').write('\n'.join(o) + '\n'); print(out)


if __name__ == '__main__':
    main()
