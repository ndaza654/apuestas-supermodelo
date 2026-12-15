#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dashboard v2 («Mando», blanco y azul). Un solo HTML autónomo (sin red) con los datos del repo.
Uso: python3 dashboard/construir_v2.py [salida.html] [jornada ...]   (sin jornadas: todo el registro)
Fuentes: dashboard/datos.py (registro/*.csv, jornadas/*) + lo de abajo (análisis, alineaciones, estrategia). Nada se inventa."""
import re
import os, sys, json, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import datos

SRC = ['core.js', 'charts.js', 'ui.js', 'pag_inicio.js', 'pag_partido.js', 'pag_estrategia.js', 'pag_cupon.js', 'pag_bb.js', 'pag_bbbalance.js', 'pag_pronosticos.js', 'pag_filtrobb.js', 'pag_aprender.js', 'pag_historico.js', 'pag_datos.js', 'pag_backtest.js', 'app.js']



def normalizar_previa(x, fdir):
    """Las previas viejas (formato del 29-nov: `seleccion`, `mercado`, sin `partido`) se llevan al formato que lee la página
    (partido, liga, hora_bogota, tipo_previa, apuesta{mercado, lado, texto}). Idempotente: si ya trae `partido`, no toca nada.
    Nunca inventa: lo que no esté en el archivo ni en el Betano de esa jornada queda vacío (la página lo muestra como «–»)."""
    if isinstance(x, dict) and isinstance(x.get('bajas'), str):
        x = dict(x); x['bajas'] = [x['bajas']] if x['bajas'].strip() else []   # bajas escritas como texto → lista
    if not isinstance(x, dict) or x.get('partido'):
        return x
    import datetime
    y = dict(x)
    clave = x.get('clave', '')
    fb = os.path.join(fdir, 'betano', clave + '.json')
    meta = {}
    if os.path.exists(fb):
        try:
            meta = json.load(open(fb, encoding='utf8')).get('meta', {})
        except Exception:
            meta = {}
    y['partido'] = (meta.get('local', '') + ' - ' + meta.get('visitante', '')) if meta.get('local') else clave.replace('-', ' ')
    y.setdefault('liga', meta.get('liga', ''))
    y.setdefault('fecha', os.path.basename(fdir))
    try:
        t = datetime.datetime.fromisoformat(meta['inicio_utc'].replace('Z', '+00:00')) - datetime.timedelta(hours=5)
        y.setdefault('hora_bogota', t.strftime('%H:%M'))
    except Exception:
        y.setdefault('hora_bogota', '')
    sel, merc = x.get('seleccion'), x.get('mercado')
    humana = str(x.get('tipo', '')).startswith('Betting Analysis')
    y.setdefault('tipo_previa', 'humana' if humana else 'IA')
    if sel:
        m = re.search(r'\(([12X])\)', sel)
        ap = {'mercado': 'resultado', 'lado': m.group(1), 'texto': sel} if (merc == '1X2' and m) else {'mercado': 'otro', 'texto': sel}
        ap['cuota'] = None
        y['apuesta'] = ap
    else:
        y['apuesta'] = None
    y.setdefault('argumentos', [x['argumentos_resumidos']] if x.get('argumentos_resumidos') else [])
    y.setdefault('bajas', [])
    y.setdefault('insights', None)
    y.setdefault('leido', str(x.get('fuente', '')))
    y['fuente'] = x['fuente'] if str(x.get('fuente', '')).startswith('http') else ''
    return y

def extras(d):
    AN, XI, EST = {}, {}, {}
    for i, p in enumerate(d['P']):
        base = os.path.join(datos.RAIZ, 'jornadas', p['jor'])
        if p.get('slug'):
            fa = datos._ruta(base, ('alineaciones', 'alineaciones_sofascore'), p['slug'])
            if fa:
                a = json.load(open(fa, encoding='utf8'))
                pr = a.get('probables') or a.get('confirmadas') or {}
                XI[i] = {'tipo': a.get('tipo', ''), 'leida': a.get('lectura_utc', ''), 'L': [x[0] for x in pr.get('L', [])], 'V': [x[0] for x in pr.get('V', [])]}
    for j in d['jors']:
        base = os.path.join(datos.RAIZ, 'jornadas', j)
        fa = os.path.join(base, 'analisis.json')
        if os.path.exists(fa):
            A = json.load(open(fa, encoding='utf8'))
            for x in A.get('partidos', []):
                for i, p in enumerate(d['P']):
                    if p['jor'] == j and p['n'] == x['n']:
                        AN[i] = {k: x.get(k) for k in ('p1', 'px', 'p2', 'alertas', 'enfoque', 'bajas', 'dudas', 'xi', 'tabla', 'clima', 'estado', 'familias_alerta')}
        fe = os.path.join(base, 'estrategia.json')
        if os.path.exists(fe):
            EST[j] = json.load(open(fe, encoding='utf8'))
    BB = {}
    for j in d['jors']:
        fb = os.path.join(datos.RAIZ, 'jornadas', j, 'bb', 'bb_boost_resumen.json')
        if os.path.exists(fb):
            BB[j] = json.load(open(fb, encoding='utf8'))
    BBB = None
    fbb = os.path.join(datos.RAIZ, 'registro', 'balance_bb.json')
    if os.path.exists(fbb):
        BBB = json.load(open(fbb, encoding='utf8'))
    MIS = {}
    for j in d['jors']:
        fm = os.path.join(datos.RAIZ, 'jornadas', j, 'misiones', 'misiones.json')
        if os.path.exists(fm):
            MIS[j] = json.load(open(fm, encoding='utf8'))
    PRON = {}
    for fdir in sorted(glob.glob(os.path.join(datos.RAIZ, 'jornadas', '*'))):
        j = os.path.basename(fdir)
        ent = {'previas': [], 'noticias': [], 'lista': None}
        for f in sorted(glob.glob(os.path.join(fdir, 'previas_flashscore', '*.json'))):
            x = json.load(open(f, encoding='utf8'))
            if os.path.basename(f).startswith('_'):
                ent['lista'] = x
            else:
                ent['previas'].append(normalizar_previa(x, fdir))
        for f in sorted(glob.glob(os.path.join(fdir, 'noticias', '*.json'))):
            ent['noticias'].append(json.load(open(f, encoding='utf8')))
        if ent['previas'] or ent['noticias'] or ent['lista']:
            PRON[j] = ent
    d['PRON'] = PRON
    FBB = {'hoy': {}, 'backtest': None}
    for f in sorted(glob.glob(os.path.join(datos.RAIZ, 'jornadas', '*', 'filtro_bb.json'))):
        FBB['hoy'][f.split(os.sep)[-2]] = json.load(open(f, encoding='utf8'))
    fbt = os.path.join(datos.RAIZ, 'registro', 'filtro_bb_backtest.json')
    if os.path.exists(fbt):
        FBB['backtest'] = json.load(open(fbt, encoding='utf8'))
    d['FBB'] = FBB
    d.update({'AN': AN, 'XI': XI, 'EST': EST, 'BB': BB, 'BBB': BBB, 'MIS': MIS})
    fca = os.path.join(datos.RAIZ, 'registro', 'aprendizaje_combos.json')
    d['CA'] = json.load(open(fca, encoding='utf8')) if os.path.exists(fca) else None
    fhb = os.path.join(datos.RAIZ, 'registro', 'analisis_historial_boletos.json')
    d['HB'] = json.load(open(fhb, encoding='utf8')) if os.path.exists(fhb) else None
    d['BT'] = backtest(d)
    return d


def backtest(d):
    """Explorador del backtest (pruebas/backtest/): HTML autónomo con la pestaña «Hoy» de la última jornada con análisis. Sin los datos compactos no hay página."""
    import importlib.util
    B = os.path.join(datos.RAIZ, 'pruebas', 'backtest')
    if not os.path.exists(os.path.join(B, 'datos.json')):
        return None
    sp = importlib.util.spec_from_file_location('bt_construir', os.path.join(B, 'construir.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    hoy = None
    for j in sorted(d['jors'], reverse=True):
        fa = os.path.join(datos.RAIZ, 'jornadas', j, 'analisis.json')
        if os.path.exists(fa):
            A = json.load(open(fa, encoding='utf8'))
            if A.get('lineas_cumplen'):
                hoy = {'jornada': j, 'lineas': [{k: v for k, v in x.items() if k != 'real'} for x in A['lineas_cumplen']]}
                break
    pv = os.path.join(datos.RAIZ, 'registro', 'validacion_tasas.json')
    return m.construir(hoy, json.load(open(pv, encoding='utf8')) if os.path.exists(pv) else None)


def main(a):
    out = a[1] if len(a) > 1 else os.path.join(AQUI, 'v2', 'dashboard.html')
    jors = a[2:] or None
    d = extras(datos.construir(jors))
    js = '\n'.join(open(os.path.join(AQUI, 'v2', f), encoding='utf8').read() for f in SRC)
    css = open(os.path.join(AQUI, 'v2', 'estilo.css'), encoding='utf8').read()
    blob = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>Mando · apuestas</title><style>' + css + '</style></head><body><div id="app"></div>'
            '<script id="db" type="application/json">' + blob + '</script><script>' + js + '</script></body></html>')
    open(out, 'w', encoding='utf8').write(html)
    print(out, len(html) // 1024, 'KB', len(d['P']), 'partidos', len(d['L']), 'líneas de equipo', len(d['J']), 'de jugador')


if __name__ == '__main__':
    main(sys.argv)
