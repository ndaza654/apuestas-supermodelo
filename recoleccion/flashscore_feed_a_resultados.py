# -*- coding: utf-8 -*-
"""Completa `jornadas/<j>/resultados/resultados_por_partido.json` con estadísticas e incidentes de Flashscore (feeds df_st / df_su) cuando Sofascore no las trae.

    python3 recoleccion/flashscore_feed_a_resultados.py <crudo.json> [mapa.json]

crudo.json = {"<mid>": {"meta": [offset_dia, mid, local, visitante, liga], "df_st_1_": "200|SE÷Match…", "df_su_1_": "200|AC÷1st Half…"}}
  (lo baja el navegador desde una pestaña de flashscore.com; offset 0 = 8-dic en la prueba del 8-dic: fecha = hoy + offset).
mapa.json  = {"<mid>": ["AAAA-MM-DD", "partido como en lineas.csv"]}; si no se da, se deduce del nombre de los equipos y la fecha (se imprime para revisar).
Solo agrega lo que falta (un partido nuevo o claves que Sofascore no trajo) y deja `fuente_completada`; si el marcador o las tarjetas difieren de la fuente
que ya estaba, imprime DIFIERE y NO sobrescribe. Tarjetas en puntos de Betano (amarilla 1 + roja 2); la 1T de tarjetas (y1) sale de los incidentes con periodo."""
import csv, datetime, json, os, re, sys, tempfile, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import resultados_flashscore as RF
import lineas_io as LI

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def toks(s):
    return {t[:4] for t in re.split(r'\W+', norm(s)) if len(t) >= 4 and t not in ('real', 'club', 'sport', 'dep')}


def deducir(crudo, hoy):
    por = {}
    for r in LI.filas():
        por.setdefault(r['jornada'], set()).add(r['partido'])
    mapa = {}
    for mid, v in crudo.items():
        meta = v['meta']; fecha = (hoy + datetime.timedelta(days=int(meta[0]))).isoformat()
        h, a = toks(meta[2]), toks(meta[3])
        mejor = None
        for p in por.get(fecha, []):
            L, V = (toks(x) for x in p.split(' - ', 1)) if ' - ' in p else (set(), set())
            if ('u19' in norm(meta[2])) != ('sub-19' in norm(p)):
                continue
            if h & L and a & V:
                mejor = p
        if mejor:
            mapa[mid] = [fecha, mejor]
        else:
            print('SIN PARTIDO en lineas.csv:', mid, meta[2], '-', meta[3], fecha)
    return mapa


def y1_incidentes(ev):
    y = [0, 0]
    for e in ev:
        if (e.get('periodo') or '').lower().startswith('1st'):
            if e['tipo'] in ('Yellow Card', 'Yellow card'):
                y[e['equipo'] - 1] += 1
            elif e['tipo'] in ('Red Card', 'Red card', 'Straight red card', 'Second yellow card'):
                y[e['equipo'] - 1] += 2
    return y


def main(crudo_f, mapa_f=None, hoy='2026-12-08'):
    crudo = json.load(open(crudo_f, encoding='utf8'))
    hoy = datetime.date.fromisoformat(hoy)
    mapa = deducir(crudo, hoy)
    if mapa_f:
        mapa.update(json.load(open(mapa_f, encoding='utf8')))      # el mapa explícito completa o corrige lo deducido
    ent = {m: {'mid': m, 'df_st_1_': v['df_st_1_'], 'df_su_1_': v['df_su_1_']} for m, v in crudo.items() if m in mapa and v.get('df_st_1_') and v.get('df_su_1_')}
    tmp = tempfile.mkdtemp(); jf, jinc = os.path.join(tmp, 'e.json'), os.path.join(tmp, 'r.json')
    json.dump(ent, open(jf, 'w', encoding='utf8'))
    res, inc = RF.main(jf, jinc, os.path.join(tmp, 'i.json'))
    for mid, r in res.items():
        j, partido = mapa[mid]
        f = os.path.join(RAIZ, 'jornadas', j, 'resultados', 'resultados_por_partido.json')
        R = json.load(open(f, encoding='utf8')) if os.path.exists(f) else {}
        r = dict(r); r.pop('fuente', None)
        if 'y' in r:
            r['y1'] = y1_incidentes(inc[mid]['eventos'])
            if 'y1' in r and r['y1'] == [0, 0] and 'y1' not in {k for k in r}: pass
        cur = R.get(partido)
        if cur is None:
            r['fuente'] = 'Flashscore feeds df_st/df_su'
            R[partido] = r; print(j, partido, '+ nuevo', sorted(k for k in r if k not in ('fuente',)))
        else:
            add = [k for k in r if k not in cur]
            for k in ('g',):
                if k in cur and k in r and cur[k] != r[k]:
                    print('DIFIERE', j, partido, k, 'Sofascore', cur[k], 'Flashscore', r[k])
            if 'y' in cur and 'y' in r and cur['y'] != r['y']:
                print('DIFIERE', j, partido, 'y', 'antes', cur['y'], 'Flashscore', r['y'], '(no se sobrescribe)')
            for k in add:
                cur[k] = r[k]
            if add:
                cur['fuente_completada'] = 'Flashscore feeds df_st/df_su (' + ', '.join(add) + ')'
                print(j, partido, '+', add)
        json.dump(R, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:3])
