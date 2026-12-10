# -*- coding: utf-8 -*-
"""Califica con el resultado real los combos de BB Boost (bb/bb_boost_resumen.json) y las misiones (misiones/misiones.json) de una jornada.

    python3 recoleccion/calificar_bb.py jornadas/AAAA-MM-DD <resultados_por_partido.json> [mapa_partidos.json]

  resultados_por_partido.json  {"<partido como en lineas.csv>": {g,c,sh,sot,f,off,gk,y,ti ...}}  (salida de resultados_flashscore.py + mapa)
  mapa_partidos.json           {"<clave/slug>": "<partido>"}  (por defecto <jornada>/resultados/mapa_partidos.json)
Escribe en cada combo: `resultado` (cumplió / falló / pendiente), `patas_real` ([[ok, "valor real"], ...]) y `jugada` (False salvo que se indique).
Un combo cumple solo si TODAS sus patas se dieron; si alguna aún no tiene resultado queda «pendiente» (salvo que otra ya haya fallado: entonces falló).
"""
import json, os, re, sys, unicodedata

MERC = [('tiros al arco', 'sot'), ('remates', 'sh'), ('corners', 'c'), ('goles', 'g'), ('saques de meta', 'gk'), ('saques de banda', 'ti'),
        ('fueras', 'off'), ('faltas', 'f'), ('tarjetas', 'y')]
ETQ = {'sot': 'tiros al arco', 'sh': 'remates', 'c': 'córners', 'g': 'goles', 'gk': 'saques de meta', 'ti': 'saques de banda', 'off': 'fueras de juego', 'f': 'faltas', 'y': 'puntos de tarjetas'}


def n(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def partido_de(texto, equipos):
    """equipos: {partido: (palabras_local, palabras_visit)}"""
    t = n(texto)
    for p, (L, V) in equipos.items():
        if any(w in t for w in L + V):
            return p
    return None


def evaluar(pata, partido, R, kw, prefijo=False):
    """→ (ok|None, 'valor real')"""
    t = n(re.sub(r'@[\d,\.]+', '', pata)).strip()
    t = re.sub(r'^(.*?)\s+([\d.]+)\s+(mas|menos)\s*$', r'\1 \3 \2', t)   # «Equipo córners 7.5 Menos» (formato de los mini BB del 5-dic) → «… menos 7.5»
    # formato de registro «<ámbito> <mercado> <línea> <lado>» (mini BB cuota27 del 6-dic: «local corners 5.5 Menos», «total al_arco 7.5 Más»)
    # 10-dic: los mini BB de 12:45 escribieron «visitante al arco 2.5 Más» / «total saques meta 11.5 Más» (con espacio) y quedaban «sin dato»
    t_ms = t.replace('al arco', 'al_arco').replace('saques meta', 'saques_meta').replace('saques banda', 'saques_banda')
    ms = re.match(r'(total|local|visitante)\s+(goles|corners|tarjetas|remates|al_arco|faltas|fueras|saques_meta|saques_banda)\s+(mas|menos)\s+([\d.]+)\s*$', t_ms)
    if ms and partido in R:
        amb, mer, lado, linea = ms.group(1), ms.group(2), ms.group(3), float(ms.group(4))
        kk = {'goles': 'g', 'corners': 'c', 'tarjetas': 'y', 'remates': 'sh', 'al_arco': 'sot', 'faltas': 'f', 'fueras': 'off', 'saques_meta': 'gk', 'saques_banda': 'ti'}[mer]
        if kk not in R[partido]:
            return None, 'sin dato'
        v = R[partido][kk]
        val = (v[0] + v[1]) if amb == 'total' else v[0] if amb == 'local' else v[1]
        return (val > linea if lado == 'mas' else val < linea), f"{val:g} {ETQ[kk]}" + ('' if amb == 'total' else f" ({amb})")
    if prefijo:
        i = min([t.find(nom) for nom, _ in MERC if nom in t] or [0])
        t = t[i:]
    # ambos marcan / resultado del partido / doble oportunidad (desde el 21-nov: antes quedaban «sin resultado»)
    if partido in R and 'g' in R[partido]:
        gh, ga = R[partido]['g']
        L0, V0 = kw[partido]
        mm = re.match(r'(?:total\s+)?ambos(?:\s+equipos)?(?:\s+marcan)?:?\s*(si|no)\s*$', t)
        if mm:
            amb = gh > 0 and ga > 0
            return (amb if mm.group(1) == 'si' else not amb), f'{gh}-{ga}'
        if not re.search(r'(mas|menos)\s+[\d.]+\s*$', t):
            gana, pier = ('1' if gh > ga else 'X' if gh == ga else '2'), None
            mg = re.match(r'gana\s+(.+)$', t)
            if mg:
                eq = mg.group(1)
                sel = '1' if any(w in eq for w in L0) else '2' if any(w in eq for w in V0) else None
                if sel:
                    return gana == sel, f'{gh}-{ga}'
            mo = re.match(r'(.+?)\s+o\s+empate$', t)
            if mo:
                eq = mo.group(1)
                sel = '1' if any(w in eq for w in L0) else '2' if any(w in eq for w in V0) else None
                if sel:
                    return gana in (sel, 'X'), f'{gh}-{ga}'
            if t in ('empate', 'x'):
                return gana == 'X', f'{gh}-{ga}'
    if partido in R and 'g' in R[partido]:
        # rango de goles «total de goles 2-4» y «X o empate al descanso y al final» (28-nov)
        mr = re.match(r'(?:total de )?goles:?\s*(\d+)\s*-\s*(\d+)\s*$', t)
        if mr:
            tot = sum(R[partido]['g'])
            return int(mr.group(1)) <= tot <= int(mr.group(2)), f'{tot} goles'
        md = re.match(r'(.+?)\s+o\s+empate\s+al\s+descanso\s+y\s+al\s+final\s*$', t)
        if md and 'g1' in R[partido]:
            eq = md.group(1)
            L0, V0 = kw[partido]
            sel = '1' if any(w in eq for w in L0) else '2' if any(w in eq for w in V0) else None
            if sel:
                def res(a, b):
                    return '1' if a > b else 'X' if a == b else '2'
                h1, h2 = R[partido]['g1'], R[partido]['g']
                ok = res(*h1) in (sel, 'X') and res(*h2) in (sel, 'X')
                return ok, f'descanso {h1[0]}-{h1[1]}, final {h2[0]}-{h2[1]}'
    # hándicap de tarjetas / córners «Hándicap tarjetas|córners <equipo> ±h» (1-dic): cifra del equipo + h > cifra del rival
    mh = re.match(r'handicap (tarjetas|corners) (.+?)\s*([+-]\s*[\d.]+)\s*$', t)
    if mh and partido in R and {'tarjetas': 'y', 'corners': 'c'}[mh.group(1)] in R[partido]:
        L0, V0 = kw[partido]
        kk = {'tarjetas': 'y', 'corners': 'c'}[mh.group(1)]
        eq, h = mh.group(2), float(mh.group(3).replace(' ', ''))
        ie = 0 if any(w in eq for w in L0) else 1 if any(w in eq for w in V0) else None
        if ie is not None:
            yv = R[partido][kk]
            return yv[ie] + h > yv[1 - ie], f"{yv[0]:g}-{yv[1]:g} {'puntos de tarjetas' if kk == 'y' else 'córners'}"
    m = re.search(r'(mas|menos)\s+([\d.]+)\s*$', t)
    if not m or partido not in R:
        return None, 'sin resultado'
    lado, linea = m.group(1), float(m.group(2))
    k = next((c for nom, c in MERC if nom in t), None)
    if not k or k not in R[partido]:
        return None, 'sin dato'
    L, V = kw[partido]
    ie = 0 if any(w in t for w in L) else 1 if any(w in t for w in V) else None
    if k == 'off' and 'fueras' in t and ie is None:
        ie = None
    # primer tiempo: «goles 1T», «córners 1T»… usa la serie del 1T si existe (antes se calificaba con el total del partido)
    k0 = k
    if re.search(r'\b1t\b', t) and k + '1' in R[partido]:
        k = k + '1'
    v = R[partido][k]
    seg = ' 1T' if k != k0 else ''
    # segundo tiempo (desde el 8-dic): 2T = total − 1T; sin la serie del 1T no se califica (antes se usaba el total del partido en silencio)
    if re.search(r'\b2t\b', t):
        if k0 + '1' not in R[partido]:
            return None, 'sin dato 2T'
        v1 = R[partido][k0 + '1']
        v = [v[0] - v1[0], v[1] - v1[1]]
        seg = ' 2T'
    val = (v[0] + v[1]) if ie is None else v[ie]
    ok = val > linea if lado == 'mas' else val < linea
    return ok, f"{val:g} {ETQ[k0]}" + seg + ('' if ie is None else f" ({'local' if ie == 0 else 'visitante'})")


def combo(pat, partidos, R, kw, equipos, fijo=None, prefijo=False):
    out, oks = [], []
    for p in pat:
        pa = fijo or partido_de(p, equipos)
        ok, real = evaluar(p, pa, R, kw, prefijo)
        out.append([ok, real]); oks.append(ok)
    if any(o is False for o in oks):
        return 'falló', out
    return ('cumplió' if all(o is True for o in oks) else 'pendiente'), out


def main(jor, resf, mapaf=None):
    R = json.load(open(resf, encoding='utf-8'))
    M = json.load(open(mapaf or os.path.join(jor, 'resultados', 'mapa_partidos.json'), encoding='utf-8'))
    # palabras de cada equipo a partir del nombre «Local - Visitante» (+ alias usados en las misiones)
    def pal(nom):
        return [x for x in re.split(r'\W+', n(nom)) if len(x) > 2 and x not in ('fc', 'sc', 'rj', 'sp', 'rs', 'ba', 'de', 'da', 'los', 'city', 'real')]
    kw = {}
    for part in set(M.values()):
        a_, b_ = part.split(' - ')
        La, Vb = pal(a_), pal(b_)
        comun = set(La) & set(Vb)   # 9-dic: «Independiente Santa Fe» y «Independiente Medellín» comparten «independiente»: la pata de Medellín se calificaba contra Santa Fe
        if comun:
            La = [w for w in La if w not in comun] or La
            Vb = [w for w in Vb if w not in comun] or Vb
        if 'salt' in Vb: Vb.append('rsl')
        kw[part] = (La, Vb)
    equipos = kw
    pend = 0
    p = os.path.join(jor, 'bb', 'bb_boost_resumen.json')
    if os.path.exists(p):
        B = json.load(open(p, encoding='utf-8'))
        for slug, v in B.items():
            if isinstance(v, dict) and 'combos' in v:
                part = M.get(slug) or M.get(slug.split('__')[0])   # «<slug>__bbboost»: segundo registro del mismo partido (mini BB + BB Boost)
                for c in v['combos']:
                    if not part or part not in R:
                        # partido sin resultado todavía: NO buscar el partido por palabras sueltas de la pata
                        # («Atletico», «Independiente»… casaban con otro partido y daban «falló»; error del 25-nov-2026)
                        c['resultado'], c['patas_real'] = 'pendiente', [[None, 'sin resultado'] for _ in c['patas']]
                    else:
                        c['resultado'], c['patas_real'] = combo(c['patas'], part, R, kw, equipos, fijo=part)
                    c['jugada'] = c.get('jugada', False)
                    pend += c['resultado'] == 'pendiente'
        json.dump(B, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    p = os.path.join(jor, 'misiones', 'misiones.json')
    if os.path.exists(p):
        Mi = json.load(open(p, encoding='utf-8'))
        for mm in ('m1', 'm2'):
            for c in Mi.get(mm, {}).get('combos', []):
                fijo = partido_de(c['partido'], equipos) if mm == 'm1' else None
                c['resultado'], c['patas_real'] = combo(c['patas'], None, R, kw, equipos, fijo=fijo, prefijo=(mm == 'm2'))
                c['jugada'] = c.get('jugada', False)
        json.dump(Mi, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('combos pendientes:', pend)


if __name__ == '__main__':
    main(*sys.argv[1:4])
