# -*- coding: utf-8 -*-
"""Cuotas de OTRAS casas para las líneas sin cuota de una jornada (cuando Betano no se pudo leer).

    python3 recoleccion/cuotas_otras_casas.py jornadas/2026-12-14

Lee lo que se copió a mano desde el navegador en  <jornada>/cuotas_otras_casas/:
  oddschecker/oc_<mid>.json   comparador del Reino Unido (24 casas; sin exchanges): goles, córners, tarjetas, remates al arco, remates
  flashscore/fs_<mid>.json    pestaña Odds de Flashscore, Over/Under de goles del partido (casas de EE. UU.: bet365.us, BetMGM.us,
                              DraftKings, Fanatics)
Cruza con <jornada>/lineas_sin_cuota.csv (mismo partido, mercado, ámbito, línea y lado) y calcula, por línea:
  cuota        la MEJOR cuota entre las casas leídas, con la casa que la da
  cuota_med    la mediana entre casas (más realista: la mejor suele estar en una sola casa)
  p_mercado    probabilidad sin margen: promedio, entre casas que dan los dos lados, de (1/c_lado) / (1/c_más + 1/c_menos)
  ev           p_ficha × cuota − 1   (p_ficha = frecuencia de la ficha, 10+10 partidos; NO es el modelo SM-1.2)
Oddschecker manda sobre Flashscore cuando los dos tienen la línea. Solo líneas .5.
Escribe <jornada>/cuotas_otras_casas.csv y .md, y actualiza en registro/lineas.csv las filas de la jornada que tienen cuota
(cuota, cuotas_leidas, p_mercado, nota). Las que no tienen cuota quedan como estaban.
"""
import csv, glob, json, os, statistics, sys

MERC_OC = {'goles': 'goles', 'corners': 'corners', 'tarjetas': 'tarjetas', 'al_arco': 'al_arco', 'remates': 'remates',
           'faltas': 'faltas', 'fueras': 'fueras', 'saques_meta': 'saques_meta', 'saques_banda': 'saques_banda'}


def num(x):
    try:
        v = float(str(x).replace(',', '.'))
        return v if v > 1 else None
    except (TypeError, ValueError):
        return None


def cargar(base):
    """(mid, mercado, ambito, linea) -> {'fuente', 'leido', 'mas': {casa: c}, 'menos': {casa: c}}"""
    out = {}
    for f in glob.glob(os.path.join(base, 'cuotas_otras_casas', 'flashscore', 'fs_*.json')):
        d = json.load(open(f, encoding='utf8'))
        for l in d.get('ou', []):
            if abs(l['linea'] * 2 % 2 - 1) > 1e-9:
                continue
            k = (d['mid'], 'goles', 'total', float(l['linea']))
            out[k] = {'fuente': 'Flashscore (casas EE. UU.)', 'leido': d.get('leido_utc'),
                      'mas': {c['casa']: num(c.get('over')) for c in l['casas'] if num(c.get('over'))},
                      'menos': {c['casa']: num(c.get('under')) for c in l['casas'] if num(c.get('under'))}}
    for f in glob.glob(os.path.join(base, 'cuotas_otras_casas', 'oddschecker', 'oc_*.json')):
        d = json.load(open(f, encoding='utf8'))
        for m in d.get('mercados', []):
            mer = MERC_OC.get(m.get('tipo'))
            if not mer:
                continue
            for l in m['lineas']:
                if abs(float(l['linea']) * 2 % 2 - 1) > 1e-9:
                    continue
                lado = {}
                for s, n in (('over', 'mas'), ('under', 'menos')):
                    x = l.get(s) or {}
                    cs = {c: num(v) for c, v in (x.get('casas') or {}).items() if num(v)}
                    if not cs and num(x.get('mejor')):
                        for c in x.get('casas_mejor') or ['?']:
                            cs[c] = num(x['mejor'])
                    lado[n] = cs
                if lado['mas'] or lado['menos']:
                    out[(d['mid'], mer, m['ambito'], float(l['linea']))] = {'fuente': 'Oddschecker (casas Reino Unido)',
                                                                          'leido': d.get('leido_utc'), **lado}
    return out


def main(argv):
    base = argv[1].rstrip('/')
    jornada = os.path.basename(base)
    mids = {}
    for f in glob.glob(os.path.join(base, 'flashscore', '*.json')):
        d = json.load(open(f, encoding='utf8'))
        mids[d['clave']] = d['mid']
    claves = {}
    for f in glob.glob(os.path.join(base, 'lineas_sin_cuota', '*.json')):
        d = json.load(open(f, encoding='utf8'))
        claves[d['partido']] = d['clave']
    cuotas = cargar(base)
    filas = list(csv.DictReader(open(os.path.join(base, 'lineas_sin_cuota.csv'), encoding='utf-8-sig'), delimiter=';'))
    res = []
    for r in filas:
        mid = mids.get(claves.get(r['partido']))
        k = (mid, r['mercado'], r['ambito'], float(r['linea']))
        q = cuotas.get(k)
        if not q:
            continue
        lado = 'mas' if r['lado'] == 'Más' else 'menos'
        cs = q[lado]
        if not cs:
            continue
        mejor = max(cs.values())
        casas_mejor = sorted(c for c, v in cs.items() if v == mejor)
        med = statistics.median(cs.values())
        otro = q['menos' if lado == 'mas' else 'mas']
        ps = [(1 / cs[c]) / (1 / cs[c] + 1 / otro[c]) for c in cs if c in otro]
        pm = sum(ps) / len(ps) if ps else None
        pf = float(r['p_ficha']) if r['p_ficha'] else 0.0
        res.append({**r, 'mid': mid, 'fuente': q['fuente'], 'leido_utc': q['leido'], 'cuota': round(mejor, 2),
                    'casas_mejor': ', '.join(casas_mejor), 'n_casas': len(cs), 'cuota_med': round(med, 2),
                    'p_mercado': round(pm, 4) if pm is not None else '', 'ev': round(pf * mejor - 1, 4),
                    'ev_med': round(pf * med - 1, 4)})
    cols = ['jornada', 'partido', 'hora_partido', 'mercado', 'ambito', 'linea', 'lado', 'esperado', 'reg_local', 'reg_visitante',
            'cumple_ficha', 'p_ficha', 'cuota_justa', 'cuota', 'casas_mejor', 'cuota_med', 'n_casas', 'p_mercado', 'ev', 'ev_med',
            'fuente', 'leido_utc']
    with open(os.path.join(base, 'cuotas_otras_casas.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(cols)
        for r in res:
            w.writerow([r[c] for c in cols])
    ok = [r for r in res if r['cumple_ficha'] == 'sí']
    n_ok = sum(1 for r in filas if r['cumple_ficha'] == 'sí')
    pos = sorted([r for r in ok if r['ev'] > 0], key=lambda r: -r['ev'])
    md = [f'# Cuotas de otras casas · {jornada}', '',
          '**Betano no se leyó.** Estas cuotas son de Oddschecker (24 casas del Reino Unido, sin exchanges) y de la pestaña Odds de '
          'Flashscore (casas de EE. UU.), leídas en el navegador el 14-dic entre 04:34 y 05:47 UTC (13-dic 23:34 a 14-dic 00:47 Bogotá). '
          'No son las líneas ni las cuotas de Betano.', '',
          f'- Líneas evaluadas con cuota: {len(res)} de {len(filas)}.',
          f'- Líneas que cumplen con cuota: {len(ok)} de {n_ok}; con EV positivo a la mejor cuota: {len(pos)}; '
          f'con EV positivo también a la cuota mediana: {sum(1 for r in pos if r["ev_med"] > 0)}.',
          '- EV = p_ficha × cuota − 1, con p_ficha = frecuencia de la ficha (no el modelo SM-1.2). «cuota» es la mejor entre casas; '
          '«med» la mediana; p_mercado sin margen.',
          '- Tarjetas: el comparador no dice cómo cuentan las rojas; la ficha cuenta amarillas.',
          '- Sin cuota en ningún sitio: faltas, fueras de juego, saques de meta y de banda; Al Sadd–Al Rayyan solo goles (Fanatics); '
          'U. Católica–Everton solo goles (bet365.us, BetMGM.us).', '',
          '## Líneas que cumplen con EV positivo (mejor cuota)', '',
          '| Partido | Mercado | Ámbito | Línea | Ficha L / V | p ficha | Cuota (casa) | Med | p mercado | EV | EV med |',
          '|---|---|---|---|---|---|---|---|---|---|---|']
    for r in pos:
        pm = f"{r['p_mercado']:.2f}" if r['p_mercado'] != '' else '—'
        md.append(f"| {r['partido']} | {r['mercado']} | {r['ambito']} | {r['lado']} {float(r['linea']):g} | {r['reg_local']} / {r['reg_visitante']} | "
                  f"{float(r['p_ficha']):.2f} | {r['cuota']:.2f} ({r['casas_mejor']}) | {r['cuota_med']:.2f} | {pm} | {r['ev']:+.1%} | {r['ev_med']:+.1%} |")
    md += ['', '## Cobertura por partido', '', '| Partido | Líneas con cuota | Cumplen con cuota | EV+ |', '|---|---|---|---|']
    for p in dict.fromkeys(r['partido'] for r in filas):
        a = [r for r in res if r['partido'] == p]
        b = [r for r in a if r['cumple_ficha'] == 'sí']
        md.append(f"| {p} | {len(a)} | {len(b)} | {sum(1 for r in b if r['ev'] > 0)} |")
    open(os.path.join(base, 'cuotas_otras_casas.md'), 'w', encoding='utf8').write('\n'.join(md) + '\n')
    # registro/lineas.csv
    reg = os.path.join(os.path.dirname(os.path.dirname(base)), 'registro', 'lineas.csv')
    idx = {(r['partido'], r['mercado'], r['ambito'], r['linea'], r['lado']): r for r in res}
    with open(reg, encoding='utf-8-sig', newline='') as fh:
        rd = csv.reader(fh, delimiter=';')
        head = next(rd)
        rows = list(rd)
    H = {h: i for i, h in enumerate(head)}
    n = 0
    for row in rows:
        if row[H['jornada']] != jornada:
            continue
        r = idx.get((row[H['partido']], row[H['mercado']], row[H['ambito']], row[H['linea']], row[H['lado']]))
        if not r:
            continue
        row[H['cuota']] = f"{r['cuota']:.2f}"
        row[H['cuotas_leidas']] = f"{r['fuente']}, {r['leido_utc']} UTC (no Betano)"
        row[H['p_mercado']] = f"{r['p_mercado']:.4f}" if r['p_mercado'] != '' else ''
        row[H['nota']] = (f"mejor cuota {r['cuota']:.2f} en {r['casas_mejor']} (mediana {r['cuota_med']:.2f}, {r['n_casas']} casas); "
                          f"p de la ficha {float(r['p_ficha']):.2f}; EV con la ficha {r['ev']:+.3f} (mediana {r['ev_med']:+.3f})")
        n += 1
    with open(reg, 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';', lineterminator='\r\n')
        w.writerow(head)
        w.writerows(rows)
    print(f'{len(res)} líneas con cuota; {len(ok)} de {n_ok} que cumplen; {len(pos)} con EV+; {n} filas de registro actualizadas')


if __name__ == '__main__':
    main(sys.argv)
