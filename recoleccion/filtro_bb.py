#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Filtro de patas «tipo mini BB» (pedido del usuario, 15-dic-2026 04:42): líneas de equipo/partido de cuota baja (≈ 1,30–1,60) con respaldo completo.

Condiciones POR PATA (todas):
  1. familia de equipo/partido (goles, córners, tarjetas, tiros al arco, remates, fueras, saques de meta, faltas), ámbito total/local/visitante, solo líneas jugables.
  2. cuota entre CUOTA_MIN y CUOTA_MAX (preferida desde CUOTA_PREF: 1,35).
  3. «cumple»: X de 10 ≥ 7 en ambos equipos (columna cumple_ficha) y colchón > 0.
  4. contexto del partido para ESE mercado y ESE lado (contexto/<clave>.json): al menos 1 factor a favor y ninguno en contra
     (en el JSON, «+» empuja a Más y «−» a Menos; «=» no cuenta). Sin contexto leído la pata NO pasa.
  5. sin alerta del modelo.
Condición por PARTIDO: al menos MIN_FAM familias distintas con alguna pata que pase → «partido candidato a mini BB».

Uso:
  python3 recoleccion/filtro_bb.py hoy jornadas/AAAA-MM-DD     → jornadas/AAAA-MM-DD/filtro_bb.json y filtro_bb.md (patas y partidos candidatos)
  python3 recoleccion/filtro_bb.py backtest                      → registro/filtro_bb_backtest.json y .md (todo lo calificado: acierto frente al precio)
Límites: los criterios son reglas de tipsters y medios sin resultados verificados; el contexto del histórico es el que se generó en su día (muchos días sin notas
leídas: solo factores de datos); el acierto se compara con el precio sin margen (p_mercado), no mide ganancia. Es un filtro de orden y de ahorro de trabajo."""
import csv, glob, json, math, os, sys, itertools, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, os.path.join(RAIZ, 'recoleccion'))
import lineas_io as LI, lineas_jugables as LJ

CUOTA_MIN, CUOTA_PREF, CUOTA_MAX = 1.30, 1.35, 1.60
MIN_FAM = 3
FAM = ['goles', 'corners', 'tarjetas', 'al_arco', 'remates', 'fueras', 'saques_meta', 'faltas']
NOMF = {'goles': 'goles', 'corners': 'córners', 'tarjetas': 'tarjetas', 'al_arco': 'tiros al arco', 'remates': 'remates', 'fueras': 'fueras de juego', 'saques_meta': 'saques de meta', 'faltas': 'faltas'}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def contextos(raiz=RAIZ):
    """{(jornada, 'Local - Visitante'): {mercado: [[dir, texto], ...]}} desde jornadas/*/contexto con el nombre del partido de betano/<clave>.json."""
    out = {}
    for f in glob.glob(os.path.join(raiz, 'jornadas', '*', 'contexto', '*.json')):
        j = f.split(os.sep)[-3]; clave = os.path.basename(f)[:-5]
        try:
            meta = json.load(open(os.path.join(raiz, 'jornadas', j, 'betano', clave + '.json'), encoding='utf8'))['meta']
            c = json.load(open(f, encoding='utf8'))
        except Exception:
            continue
        out[(j, f"{meta['local']} - {meta['visitante']}")] = c.get('mercados') or {}
    return out


def ctx_de(r, CTX):
    m = CTX.get((r['jornada'], r['partido']))
    if m is None or r['mercado'] not in m:
        return None
    mas = r['lado'] == 'Más'
    fav = sum(1 for d, _ in m[r['mercado']] if d == ('+' if mas else '-'))
    con = sum(1 for d, _ in m[r['mercado']] if d == ('-' if mas else '+'))
    return fav, con


def es_pata(r):
    return (not r['jugador'] and r['mercado'] in FAM and r['ambito'] in ('total', 'local', 'visitante') and r['lado'] in ('Más', 'Menos'))


def evalua(r, CTX):
    """None si no es una pata evaluable; si no, dict con cada criterio (True/False) y 'pasa'."""
    cu = num(r['cuota'])
    if cu is None or not es_pata(r):
        return None
    cx = ctx_de(r, CTX)
    col = num(r['colchon'])
    k = {'cuota': CUOTA_MIN <= cu <= CUOTA_MAX, 'cumple': r['cumple_ficha'] == 'sí', 'colchon': col is not None and col > 0,
         'contexto': cx is not None and cx[0] >= 1 and cx[1] == 0, 'sin_alerta': not r['alerta_modelo']}
    k['pasa'] = all(k.values())
    k['ctx'] = cx; k['cuota_v'] = cu
    return k


def p_precio(r):
    p = num(r['p_mercado'])
    return p if p else 1 / float(r['cuota'])


def wilson(k, n, z=1.96):
    if n == 0:
        return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - s) / d, 3), round((c + s) / d, 3))


def resumen(filas):
    """filas con resultado cumplió/falló → n, aciertos, tasa, IC, lo que dice el precio, cuota media, ROI plano."""
    f = [r for r in filas if r['resultado'] in ('cumplió', 'falló')]
    n = len(f)
    if not n:
        return {'n': 0}
    k = sum(1 for r in f if r['resultado'] == 'cumplió')
    pp = sum(p_precio(r) for r in f) / n
    roi = sum((float(r['cuota']) - 1) if r['resultado'] == 'cumplió' else -1 for r in f) / n
    lo, hi = wilson(k, n)
    return {'n': n, 'aciertos': k, 'tasa': round(k / n, 3), 'ic95': [lo, hi], 'precio_dice': round(pp, 3), 'dif_pts': round(100 * (k / n - pp), 1),
            'cuota_media': round(sum(float(r['cuota']) for r in f) / n, 2), 'roi_plano': round(roi, 3)}


def patas_de_partido(rs):
    """Mejor pata por familia (más X de 10 sumado, luego colchón relativo)."""
    mejor = {}
    for r in rs:
        k = r['_k']
        xl = int((r['reg_local'] or '0 de').split(' de ')[0]); xv = int((r['reg_visitante'] or '0 de').split(' de ')[0])
        col = num(r['colchon']) or 0; lin = num(r['linea']) or 1
        pt = (xl + xv, col / max(lin, 1))
        if r['mercado'] not in mejor or pt > mejor[r['mercado']][0]:
            mejor[r['mercado']] = (pt, r)
    return {m: v[1] for m, v in mejor.items()}


def cargar(todas=True):
    CTX = contextos()
    filas = list(csv.DictReader(LI.abrir() if todas else open(LI.ACTIVA, encoding='utf-8-sig'), delimiter=';'))
    filas = LJ.filtrar_filas(filas)
    for r in filas:
        r['_k'] = evalua(r, CTX)
    return filas


def hoy(jor):
    dia = os.path.basename(jor.rstrip('/'))
    filas = [r for r in cargar(False) if r['jornada'] == dia]
    por = collections.defaultdict(list)
    for r in filas:
        if r['_k'] and r['_k']['pasa']:
            por[r['partido']].append(r)
    out = {'jornada': dia, 'criterios': dict(cuota=[CUOTA_MIN, CUOTA_MAX], preferida=CUOTA_PREF, min_familias=MIN_FAM), 'partidos': []}
    todos = collections.defaultdict(list)
    for r in filas:
        todos[r['partido']].append(r)
    for p in sorted(todos):
        rs = por.get(p, [])
        fam = sorted({r['mercado'] for r in rs})
        mejor = patas_de_partido(rs) if rs else {}
        # por qué no pasan las demás (conteo de la condición que más las baja)
        base = [r for r in todos[p] if r['_k'] and r['_k']['cuota']]
        falla = collections.Counter()
        for r in base:
            for c in ('cumple', 'colchon', 'contexto', 'sin_alerta'):
                if not r['_k'][c]:
                    falla[c] += 1
        out['partidos'].append({'partido': p, 'candidato': len(fam) >= MIN_FAM, 'familias': fam, 'patas_en_cuota': len(base), 'patas_que_pasan': len(rs),
            'mejor_por_familia': [dict(mercado=NOMF[m], ambito=r['ambito'], lado=r['lado'], linea=r['linea'], cuota=r['cuota'], preferida=float(r['cuota']) >= CUOTA_PREF,
                x_local=r['reg_local'], x_visit=r['reg_visitante'], directos=r['directos'], esperado=r['esperado'], colchon=r['colchon'], p_modelo=r['p_modelo'], ev=r['ev_modelo'],
                contexto_a_favor=r['_k']['ctx'][0]) for m, r in sorted(mejor.items())],
            'por_que_caen': dict(falla)})
    json.dump(out, open(os.path.join(jor, 'filtro_bb.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    L = [f'# Filtro de patas tipo mini BB · {dia}', '', f'Cuota {CUOTA_MIN}–{CUOTA_MAX} (preferida ≥ {CUOTA_PREF}) · «cumple» 7 de 10 en ambos · colchón > 0 · contexto a favor y ninguno en contra · sin alerta del modelo. Candidato = al menos {MIN_FAM} familias distintas.', '']
    L.append('| Partido | Candidato | Patas en cuota | Pasan | Familias | Por qué caen las demás |'); L.append('|---|---|---|---|---|---|')
    for x in out['partidos']:
        L.append(f"| {x['partido']} | {'sí' if x['candidato'] else 'no'} | {x['patas_en_cuota']} | {x['patas_que_pasan']} | {', '.join(NOMF[m] for m in x['familias']) or '—'} | {', '.join(f'{k} ({v})' for k, v in sorted(x['por_que_caen'].items(), key=lambda t: -t[1])) or '—'} |")
    for x in out['partidos']:
        if not x['mejor_por_familia']:
            continue
        L += ['', f"## {x['partido']}" + (' · CANDIDATO' if x['candidato'] else ''), '', '| Familia | Línea | Cuota | X de 10 L · V | Directos | Esperado | Colchón | p modelo | EV | Ctx a favor |', '|---|---|---|---|---|---|---|---|---|---|']
        for p in x['mejor_por_familia']:
            L.append(f"| {p['mercado']} {p['ambito']} | {p['lado']} {p['linea']} | {p['cuota']}{'' if p['preferida'] else ' (1,30–1,34)'} | {p['x_local']} · {p['x_visit']} | {p['directos'] or '—'} | {p['esperado'] or '—'} | {p['colchon'] or '—'} | {p['p_modelo'] or '—'} | {p['ev'] or '—'} | {p['contexto_a_favor']} |")
    open(os.path.join(jor, 'filtro_bb.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')
    nc = sum(1 for x in out['partidos'] if x['candidato'])
    print(f'{dia}: {nc} partidos candidatos de {len(out["partidos"])}; {sum(x["patas_que_pasan"] for x in out["partidos"])} patas pasan')


def backtest():
    filas = cargar(True)
    ev = [r for r in filas if r['_k']]
    cal = [r for r in ev if r['resultado'] in ('cumplió', 'falló')]
    en_cuota = [r for r in cal if r['_k']['cuota']]
    out = {'generado': 'backtest sobre todo lo calificado en registro/lineas.csv + archivo', 'criterios': dict(cuota=[CUOTA_MIN, CUOTA_MAX], min_familias=MIN_FAM)}
    pasa = [r for r in en_cuota if r['_k']['pasa']]
    out['todas_en_cuota'] = resumen(en_cuota)
    out['pasan_filtro'] = resumen(pasa)
    # quitar una condición a la vez (qué aporta cada una)
    out['sin_una_condicion'] = {}
    for c in ('cumple', 'colchon', 'contexto', 'sin_alerta'):
        out['sin_una_condicion'][c] = resumen([r for r in en_cuota if all(r['_k'][x] for x in ('cumple', 'colchon', 'contexto', 'sin_alerta') if x != c)])
    out['solo_cumple_y_colchon'] = resumen([r for r in en_cuota if r['_k']['cumple'] and r['_k']['colchon']])
    out['no_pasan'] = resumen([r for r in en_cuota if not r['_k']['pasa']])
    out['preferida_135'] = resumen([r for r in pasa if r['_k']['cuota_v'] >= CUOTA_PREF])
    out['130_134'] = resumen([r for r in pasa if r['_k']['cuota_v'] < CUOTA_PREF])
    out['por_familia'] = {NOMF[m]: resumen([r for r in pasa if r['mercado'] == m]) for m in FAM}
    out['por_lado'] = {l: resumen([r for r in pasa if r['lado'] == l]) for l in ('Más', 'Menos')}
    out['por_banda'] = {f'{a:.2f}–{b:.2f}': resumen([r for r in pasa if a <= r['_k']['cuota_v'] < b]) for a, b in ((1.30, 1.40), (1.40, 1.50), (1.50, 1.601))}
    # por partido: mejor pata por familia, tres primeras familias; ¿cayeron todas juntas?
    por = collections.defaultdict(list)
    for r in pasa:
        por[(r['jornada'], r['partido'])].append(r)
    cand = 0; tri = []; jornadas = collections.Counter(); fam_cand = 0
    todos_ev = collections.defaultdict(set)
    for r in en_cuota:
        todos_ev[r['jornada']].add(r['partido'])
    for (j, p), rs in por.items():
        mj = patas_de_partido(rs)
        if len(mj) >= MIN_FAM:
            cand += 1; jornadas[j] += 1
            orden = sorted(mj.values(), key=lambda r: -(num(r['colchon']) or 0) / max(num(r['linea']) or 1, 1))[:3]
            if all(r['resultado'] in ('cumplió', 'falló') for r in orden):
                prod = math.prod(float(r['cuota']) for r in orden); pprec = math.prod(p_precio(r) for r in orden)
                tri.append(dict(j=j, p=p, ok=all(r['resultado'] == 'cumplió' for r in orden), prod=prod, pprec=pprec, nok=sum(1 for r in orden if r['resultado'] == 'cumplió')))
    out['partidos_candidatos'] = {'n': cand, 'jornadas_con_candidatos': len(jornadas), 'por_jornada_media': round(cand / max(len(jornadas), 1), 1),
                                  'jornadas_calificadas': len(todos_ev)}
    n = len(tri); k = sum(1 for t in tri if t['ok'])
    out['tres_mejores_patas_juntas'] = {'partidos': n, 'las_3_se_dieron': k, 'tasa': round(k / n, 3) if n else None, 'ic95': list(wilson(k, n)),
        'precio_dice_independiente': round(sum(t['pprec'] for t in tri) / n, 3) if n else None, 'cuota_media_producto': round(sum(t['prod'] for t in tri) / n, 2) if n else None,
        'roi_plano': round(sum((t['prod'] - 1) if t['ok'] else -1 for t in tri) / n, 3) if n else None,
        'se_cayeron_por_una_pata': sum(1 for t in tri if t['nok'] == 2), 'dos_o_mas_fallaron': sum(1 for t in tri if t['nok'] <= 1)}
    out['nota'] = ('El precio dice = producto de las probabilidades sin margen (supone patas independientes; las del mismo partido se correlacionan, por eso el acierto conjunto suele salir algo mayor). '
                   'ROI plano = apostar 1 unidad a cada pata/combo al precio mostrado, sin boost. Criterios de tipsters sin verificar; el contexto del histórico es el generado en su día.')
    json.dump(out, open(os.path.join(RAIZ, 'registro', 'filtro_bb_backtest.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

    def fila(t, r):
        if not r.get('n'):
            return f'| {t} | 0 | | | | | |'
        return f"| {t} | {r['n']} | {r['tasa']:.1%} ({r['ic95'][0]:.0%}–{r['ic95'][1]:.0%}) | {r['precio_dice']:.1%} | {r['dif_pts']:+.1f} | {r['cuota_media']} | {r['roi_plano']:+.1%} |"
    L = ['# Backtest del filtro de patas tipo mini BB', '', f'Cuota {CUOTA_MIN}–{CUOTA_MAX}, «cumple», colchón > 0, contexto a favor y ninguno en contra, sin alerta. Líneas de equipo/partido calificadas (cumplió/falló), sin nulas.', '',
         '| Grupo | n patas | Acierto (IC 95 %) | Precio dice | Dif. (pts) | Cuota media | ROI plano |', '|---|---|---|---|---|---|---|']
    L.append(fila('Todas las patas en cuota 1,30–1,60', out['todas_en_cuota']))
    L.append(fila('Solo «cumple» + colchón > 0', out['solo_cumple_y_colchon']))
    L.append(fila('**Pasan el filtro completo**', out['pasan_filtro']))
    L.append(fila('No pasan', out['no_pasan']))
    for c, t in (('cumple', 'sin exigir «cumple»'), ('colchon', 'sin exigir colchón'), ('contexto', 'sin exigir contexto'), ('sin_alerta', 'sin exigir «sin alerta»')):
        L.append(fila('Filtro ' + t, out['sin_una_condicion'][c]))
    L.append(fila('Pasan · cuota ≥ 1,35', out['preferida_135'])); L.append(fila('Pasan · cuota 1,30–1,34', out['130_134']))
    for k, v in out['por_banda'].items():
        L.append(fila('Pasan · banda ' + k, v))
    for k, v in out['por_familia'].items():
        L.append(fila('Pasan · ' + k, v))
    for k, v in out['por_lado'].items():
        L.append(fila('Pasan · ' + k, v))
    c = out['partidos_candidatos']; t = out['tres_mejores_patas_juntas']
    L += ['', f"Partidos con ≥ {MIN_FAM} familias que pasan: {c['n']} en {c['jornadas_con_candidatos']} de {c['jornadas_calificadas']} jornadas calificadas (≈ {c['por_jornada_media']} por jornada).", '',
          f"Las 3 mejores patas del partido (una por familia, mayor colchón relativo) cayeron TODAS en {t['las_3_se_dieron']} de {t['partidos']} partidos ({t['tasa']:.1%}; IC {t['ic95'][0]:.0%}–{t['ic95'][1]:.0%}); el precio (patas independientes) decía {t['precio_dice_independiente']:.1%}; cuota media del producto {t['cuota_media_producto']}; ROI plano sin boost {t['roi_plano']:+.1%}. Cayeron por una sola pata: {t['se_cayeron_por_una_pata']}; con dos o más fallos: {t['dos_o_mas_fallaron']}.",
          '', out['nota']]
    open(os.path.join(RAIZ, 'registro', 'filtro_bb_backtest.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'hoy':
        hoy(sys.argv[2])
    elif len(sys.argv) >= 2 and sys.argv[1] == 'backtest':
        backtest()
    else:
        print(__doc__)
