#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cuota de Betano de cada predicción del «guion» (regla del usuario, 4-dic-2026).

Uso: python3 recoleccion/cuotas_guion.py jornadas/AAAA-MM-DD [jornadas/...]      → jornadas/AAAA-MM-DD/cuotas_guion.json
     python3 recoleccion/cuotas_guion.py --medir                                  → registro/guion_cuotas.json (acierto por banda de cuota)

Por qué: «más de 1,5 goles» paga 1,20 y no sirve de nada acertarlo. Cada predicción del guion se cruza con la línea de Betano de
`registro/lineas.csv` (la misma lectura de cuotas de esa jornada) y se etiqueta:
    polvo de leche  < 1,30  ·  justa 1,30–1,34  ·  aceptable 1,35–1,39  ·  vale revisar ≥ 1,40
Meta del guion: predicciones con mercado directo de cuota ≥ 1,35. Si una predicción queda por debajo, se calcula la ALTERNATIVA más cercana
del mismo mercado y lado con cuota ≥ 1,35 (con su «X de 10» de la ficha). Las predicciones «equipo con más remates/córners/…» y
«gana/no pierde» de ámbito sin línea propia se marcan «sin mercado directo» cuando Betano no ofrece esa apuesta (no se inventa cuota).
Mapa: goles_*/corners_*/tarjetas_*_que → total Más/Menos de la línea; gana → resultado 1/2; no_pierde → 1X/X2; ambos_si/no → Sí/No.
"""
import csv, glob, json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = 1.35
BANDAS = [('polvo', 'polvo de leche', 0, 1.30), ('justa', 'justa', 1.30, 1.35), ('aceptable', 'aceptable', 1.35, 1.40), ('revisar', 'vale revisar', 1.40, 99)]


def banda(c):
    if c is None:
        return None
    for k, _, a, b in BANDAS:
        if a <= c < b:
            return k
    return None


def etiqueta(k):
    return {b[0]: b[1] for b in BANDAS}.get(k, 'sin mercado directo')


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def clave_linea(p, local=None):
    """predicción → (mercado, ámbito, lado, línea) de lineas.csv, o None si no tiene mercado directo."""
    t, eq, L = p.get('tipo'), p.get('equipo'), p.get('linea')
    for pref, m in (('goles', 'goles'), ('corners', 'corners'), ('tarjetas', 'tarjetas')):
        if t and t.startswith(pref) and L is not None:
            return (m, 'total', 'Más' if '_mas' in t else 'Menos', float(L))
    if t == 'gana' and eq in ('local', 'visitante'):
        return ('resultado', 'total', '1' if eq == 'local' else '2', None)
    if t == 'no_pierde' and eq in ('local', 'visitante'):
        return ('resultado', 'total', '1X' if eq == 'local' else 'X2', None)
    if t in ('ambos_si', 'ambos_no'):
        return ('ambos', 'total', 'Sí' if t == 'ambos_si' else 'No', None)
    return None


def cargar_lineas(jornadas):
    """{jornada: {partido: [filas]}} solo con lo necesario (lineas.csv pesa ~100 MB)."""
    out = {j: {} for j in jornadas}
    with open(os.path.join(RAIZ, 'registro', 'lineas.csv'), encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f, delimiter=';'):
            j = r['jornada']
            if j in out and not r['jugador'] and r['mercado'] in ('goles', 'corners', 'tarjetas', 'resultado', 'ambos') and r['ambito'] == 'total':
                out[j].setdefault(r['partido'], []).append({k: r[k] for k in ('mercado', 'lado', 'linea', 'cuota', 'reg_local', 'reg_visitante', 'cumple_ficha', 'colchon')})
    return out


def buscar(filas, k):
    m, a, lado, L = k
    for r in filas:
        if r['mercado'] == m and r['lado'] == lado and ((L is None and not r['linea']) or (L is not None and num(r['linea']) == L)):
            return r
    return None


def alternativa(filas, k):
    """misma familia y lado, la línea de menor cuota que llegue a META."""
    m, a, lado, L = k
    if L is None:
        return None
    c = [r for r in filas if r['mercado'] == m and r['lado'] == lado and num(r['cuota']) is not None and num(r['cuota']) >= META and num(r['linea']) is not None]
    if not c:
        return None
    c.sort(key=lambda r: num(r['cuota']))
    r = c[0]
    return {'linea': num(r['linea']), 'cuota': num(r['cuota']), 'reg_local': r['reg_local'], 'reg_visitante': r['reg_visitante'], 'cumple': r['cumple_ficha'], 'colchon': num(r['colchon'])}


def mapa_claves(base):
    mapa = {}
    for fp in glob.glob(os.path.join(base, 'fichas', 'ficha_*.json')):
        try:
            F = json.load(open(fp, encoding='utf8'))
        except Exception:
            continue
        if F.get('encuentro'):
            mapa[fp.split('ficha_')[1][:-5]] = F['encuentro']
    return mapa


def hacer(bases):
    js = [os.path.basename(b.rstrip('/')) for b in bases]
    L = cargar_lineas(js)
    for base, j in zip(bases, js):
        mp = mapa_claves(base)
        sal = {}
        for np_ in sorted(glob.glob(os.path.join(base, 'notas', '*.json'))):
            clave = os.path.basename(np_)[:-5]
            g = (json.load(open(np_, encoding='utf8')) or {}).get('guion')
            if not g:
                continue
            filas = L[j].get(mp.get(clave, ''), [])
            lst = []
            for p in g.get('predicciones') or []:
                k = clave_linea(p)
                r = buscar(filas, k) if k else None
                c = num(r['cuota']) if r else None
                e = {'tipo': p.get('tipo'), 'equipo': p.get('equipo'), 'linea': p.get('linea'), 'cuota': c, 'banda': banda(c),
                     'mercado_directo': bool(k)}
                if r:
                    e['reg_local'], e['reg_visitante'], e['cumple'] = r['reg_local'], r['reg_visitante'], r['cumple_ficha']
                if c is not None and c < META:
                    e['alt'] = alternativa(filas, k)
                lst.append(e)
            sal[clave] = lst
        json.dump({'jornada': j, 'meta': META, 'partidos': sal}, open(os.path.join(base, 'cuotas_guion.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        n = sum(len(v) for v in sal.values())
        con = sum(1 for v in sal.values() for e in v if e['cuota'] is not None)
        bajo = sum(1 for v in sal.values() for e in v if e['cuota'] is not None and e['cuota'] < META)
        print(f'{j}: {len(sal)} guiones · {n} predicciones · {con} con cuota de Betano · {bajo} por debajo de {META}')


def medir():
    filas = []
    for gc in sorted(glob.glob(os.path.join(RAIZ, 'jornadas', '*', 'guion_calificado.json'))):
        base = os.path.dirname(gc)
        cq = os.path.join(base, 'cuotas_guion.json')
        if not os.path.exists(cq):
            continue
        G = json.load(open(gc, encoding='utf8'))['partidos']
        C = json.load(open(cq, encoding='utf8'))['partidos']
        for clave, gg in G.items():
            for i, p in enumerate(gg.get('predicciones', [])):
                if p['resultado'] not in ('cumplió', 'falló'):
                    continue
                c = (C.get(clave) or [])[i] if i < len(C.get(clave) or []) else {}
                filas.append({'tipo': p['tipo'], 'ok': p['resultado'] == 'cumplió', 'cuota': c.get('cuota'), 'banda': c.get('banda'), 'directo': c.get('mercado_directo', False)})
    res = {}
    def acum(k, f):
        s = [x for x in filas if f(x)]
        res[k] = {'n': len(s), 'ok': sum(x['ok'] for x in s), 'acierto': round(sum(x['ok'] for x in s) / len(s), 3) if s else None,
                  'cuota_media': round(sum(x['cuota'] for x in s) / len(s), 2) if s and all(x['cuota'] for x in s) else None}
    for k, nom, a, b in BANDAS:
        acum(k, lambda x, k=k: x['banda'] == k)
    acum('sin_mercado_directo', lambda x: not x['directo'])
    acum('directo_sin_cuota', lambda x: x['directo'] and x['cuota'] is None)
    acum('todas', lambda x: True)
    json.dump({'bandas': res, 'nota': 'Predicciones del guion ya calificadas, con la cuota de Betano de la misma jornada. Criterio de lectura propia, sin resultados verificados; muestra de pocos días.'},
              open(os.path.join(RAIZ, 'registro', 'guion_cuotas.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for k, v in res.items():
        print(f"{k}: {v['ok']}/{v['n']}" + (f" ({v['acierto']:.0%})" if v['acierto'] is not None else ''), f"cuota media {v['cuota_media']}" if v['cuota_media'] else '')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--medir':
        medir()
    else:
        hacer([a for a in sys.argv[1:]])
