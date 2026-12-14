# -*- coding: utf-8 -*-
"""Une lo recolectado de un partido en la ENTRADA que leen el modelo y las fichas.

Entradas:  betano/<clave>.json   (recoleccion/betano.py: {meta, betano})
           sofascore/<clave>.json (recoleccion/sofascore_extraer.js + sofascore_decod.py: FUENTE PRINCIPAL de equipo desde el 25-nov-2026; misma forma que flashscore)  [opcional]
           flashscore/<clave>.json (recoleccion/flashscore_extraer.js: contexto del partido; respaldo y contraste de Sofascore)  [opcional]
           jugadores_sofascore/<clave>.json y alineaciones_sofascore/<clave>.json (Sofascore; si faltan se usan jugadores/ y alineaciones/ de Flashscore)  [opcional]
           jugadores/<clave>.json (historial por jugador de la alineación probable, de Flashscore)  [opcional]
           alineaciones/<clave>.json (Flashscore: XI probable y bajas; formato compacto de alineaciones/LEEME.md)  [opcional]
           clima/clima.json y clasificacion/clasificacion.json (Open-Meteo y tablas de Flashscore, por clave)  [opcional]
           notas/<clave>.json    (lectura de la situación hecha por Claude: importancia, motivación, rotación… ver NOTAS_EJEMPLO)  [opcional]
Salida:    entradas/<clave>.json
Lo que falta se deja VACÍO y se declara en ficha.dudas / ficha.faltan; nunca se rellena con supuestos.

Uso:  python3 recoleccion/armar_entrada.py jornadas/2026-11-13 [clave ...]
"""
import json, os, sys, glob, re, unicodedata, datetime as dt

H2H_ANOS = 5          # los directos más viejos que esto no cuentan (cambiar aquí si se quiere otra ventana)

NOTAS_EJEMPLO = {'importancia': 'alta|normal|baja', 'derbi': False, 'eliminatoria': None,
                 'local': {'motivacion': 'normal|alta|baja', 'rotacion': False, 'necesita_ganar': False, 'estilo': []},
                 'visitante': {'motivacion': 'normal|alta|baja', 'rotacion': False, 'necesita_ganar': False, 'estilo': []},
                 'bajas': [], 'dudas': [], 'fuentes': []}


def _json(base, rel):
    p = os.path.join(base, rel)
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}


def _equipo(n=None):
    base = {'estilo': [], 'estilo_nuevo': False, 'marcador': 'normal', 'rotacion': False, 'motivacion': 'normal',
            'necesita_ganar': False, 'perfil_corners': {}, 'propositivo': None, 'dias_descanso': None, 'viaje_largo': False}
    base.update(n or {})
    return base


def forma_de(partidos):
    """[fecha, rival, v, [gf,gc], stats] (o dict) → lista de partidos en el formato de ficha.forma (más reciente primero)."""
    out = []
    for p in partidos:
        if isinstance(p, dict):
            fecha, rival, v, g, st, comp = p['fecha'], p['rival'], p['v'], p['g'], p.get('stats', {}), p.get('comp', '')
        else:
            fecha, rival, v, g, st = p[:5]
            comp = ''
        stats = {k: list(x) for k, x in st.items()}
        stats['g'] = list(g)
        out.append({'v': v, 'fecha': fecha, 'rival': rival, 'comp': comp, 'stats': stats})
    return out


def h2h_de(directos, hoy=None, anos=H2H_ANOS):
    """Directos con estadística; si se da `hoy` (AAAA-MM-DD) se descartan los de más de `anos` años."""
    out = []
    corte = None
    if hoy and anos:
        y, m, d = map(int, hoy[:10].split('-'))
        corte = f'{y - anos:04d}-{m:02d}-{d:02d}'
    for d in directos:
        fecha, g, st = (d['fecha'], d['g'], d.get('stats', {})) if isinstance(d, dict) else d[:3]
        if corte and fecha < corte:
            continue
        if st:                                                    # solo los directos con alguna estadística sirven a la ficha
            out.append({'fecha': fecha, 'stats': {k: list(x) for k, x in st.items()} | {'g': list(g)}})
    return out


def fusionar_sofascore(fs, sf):
    """Sofascore es la fuente principal de equipo (desde el 25-nov-2026): si trae ≥ 8 partidos por equipo, sustituye `forma` (y `h2h` si trae directos)
    del Flashscore y deja a Flashscore de respaldo y de contraste. Devuelve (fs_fusionado, resumen_del_contraste | None); sin Sofascore devuelve (fs, None)."""
    if not sf or sf.get('error') or min(len(sf.get('forma', {}).get('local', [])), len(sf.get('forma', {}).get('visitante', []))) < 8:
        return fs, None
    out = dict(fs or {})
    out.setdefault('mid', sf.get('mid'))
    out['forma'] = {l: [dict(e) for e in sf['forma'][l]] for l in ('local', 'visitante')}
    rell = 0
    for l in ('local', 'visitante'):                             # partido sin estadísticas en Sofascore y con ellas en Flashscore (misma fecha y marcador): se rellena y se declara
        idx = {(e['fecha'], tuple(e['g'])): e for e in ((fs or {}).get('forma') or {}).get(l, []) if e.get('stats')}
        for e in out['forma'][l]:
            o = None if e.get('stats') else idx.get((e['fecha'], tuple(e['g'])))
            if o:
                e['stats'], e['stats_1t'], e['fuente'] = o['stats'], o.get('stats_1t', {}), 'Flashscore'
                rell += 1
    if sf.get('h2h') or not out.get('h2h'):
        out['h2h'] = sf.get('h2h', [])
    if not out.get('arbitro') and sf.get('arbitro'):
        out['arbitro'], out['arbitro_pais'] = sf['arbitro'], sf.get('arbitro_pais')
    out['arbitro_sofa'] = sf.get('arbitro_sofa')
    out['estadio'] = out.get('estadio') or sf.get('estadio')
    out['avisos'] = [a for a in sf.get('avisos', []) if not (rell and a.startswith(('local: sin estadísticas', 'visitante: sin estadísticas')))]
    if rell:
        out['avisos'].append(f'{rell} partido(s) sin estadísticas en Sofascore se rellenaron con las de Flashscore (misma fecha y marcador)')
    out['fuente_forma'] = 'Sofascore'
    ctr = None
    if fs and fs.get('forma'):
        import sofascore_decod as SD
        ctr = SD.contraste(sf, fs)
        if ctr['celdas']:
            out['avisos'].append(f"Contraste con Flashscore ({ctr['partidos_comunes']} partidos comunes): {ctr['iguales']}/{ctr['celdas']} cifras iguales, {ctr['dif_mayor']} con diferencia > 1"
                                 + (' → ' + '; '.join(ctr['mayores'][:4]) if ctr['mayores'] else ''))
    return out, ctr


def combinar_xi(j1, j2, f1, f2):
    """Dos once probables (de dos fuentes) → uno: en los DOS → titular 0,9 (fuentes_xi 2/2); en uno solo → titular 0,5 (1/2) y se declara; una baja en cualquiera de las dos manda.
    Devuelve (jugadores, texto_de_la_divergencia | None)."""
    a = {j['nombre']: j for j in j1 if not j.get('fuera')}
    b = {j['nombre']: j for j in j2 if not j.get('fuera')}
    bajas = {j['nombre']: j for j in j1 + j2 if j.get('fuera')}
    out = []
    for n in list(a) + [n for n in b if n not in a]:
        if n in bajas:
            continue
        base = dict(a.get(n) or b[n])
        if n in a and n in b:
            base.update(titular=0.9, fuentes_xi='2/2', fuente=base['fuente'] + ' · coincide con ' + f2)
        else:
            base.update(titular=0.5, fuentes_xi='1/2', fuente=base['fuente'] + f' · solo figura en el once de {f1 if n in a else f2}')
        out.append(base)
    out += list(bajas.values())
    solo1, solo2 = sorted(n for n in a if n not in b and n not in bajas), sorted(n for n in b if n not in a and n not in bajas)
    texto = None
    if solo1 or solo2:
        texto = (f'Once probable distinto entre {f1} y {f2} (titular 0,5 a quien figura en uno solo; esperar el once oficial): '
                 f'solo {f1}: {", ".join(solo1) or "—"} · solo {f2}: {", ".join(solo2) or "—"}')
    return out, texto


def _norm(x):
    x = unicodedata.normalize('NFD', x or '')
    return re.sub(r'[^a-z0-9 ]+', ' ', ''.join(c for c in x if unicodedata.category(c) != 'Mn').lower().replace('đ', 'd').replace('ł', 'l').replace('ı', 'i').replace('ø', 'o').replace('ß', 'ss')).split()


def _alias():
    """id de Flashscore -> nombre de Betano (recoleccion/alias_jugadores.json; verificado en el perfil de Flashscore)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alias_jugadores.json')
    return {k: v for k, v in json.load(open(f, encoding='utf8')).items() if not k.startswith('_')} if os.path.exists(f) else {}


def candidatos(nombre_fs, pid, nombres_betano):
    """Nombres de Betano que corresponden a un jugador de Flashscore. Con id en el alias: ese nombre (si Betano lo ofrece).
    Si no, coincidencia por apellido+inicial; si hay más de uno NO se escoge (se devuelve la lista y el llamador lo declara)."""
    a = _alias().get(pid)
    if a:
        return [n for n in nombres_betano if n == a]
    return [n for n in nombres_betano if coincide(nombre_fs, n)]


def coincide(nombre_flashscore, nombre_betano):
    """«Verbruggen B.» ≈ «Bart Verbruggen»; «van Hecke J. P.» ≈ «Jan Paul van Hecke» (apellido al final y misma inicial)."""
    t = _norm(nombre_flashscore)
    iniciales = []
    while t and len(t[-1]) == 1:
        iniciales.insert(0, t.pop())
    b = _norm(nombre_betano)
    if not t or not b:
        return False
    if b[-len(t):] != t:
        return False
    resto = b[:-len(t)]
    return not iniciales or (bool(resto) and any(r[0] == iniciales[0] for r in resto))     # inicial de cualquier nombre de pila («Michael Amir Murillo» ≈ «Murillo A.»)


def jugadores_de(lu, betano, hora_lectura=''):
    """Alineación probable de Flashscore → `jugadores` del modelo (solo titulares anunciados y bajas; el resto no se inventa)."""
    out, sin_casar = [], []
    if not lu or not lu.get('probables'):
        return out, sin_casar
    nombres = {(j['jugador'], j.get('lado')) for j in betano.get('jugadores', [])}
    fuente = ('Sofascore' if 'Sofascore' in (lu.get('tipo') or '') else 'Flashscore') + f" «{lu.get('tipo') or 'alineaciones probables'}»" + (f' leída {hora_lectura}' if hora_lectura else '')
    for lado_fs, lado in (('L', 'local'), ('V', 'visitante')):
        for p in lu['probables'].get(lado_fs, []):
            cas = candidatos(p['n'], p.get('pid'), [n for n, ld in nombres if ld in (lado, lado[0].upper(), None)])
            if len(cas) == 1:
                out.append({'nombre': cas[0], 'lado': lado, 'titular': 0.9, 'minutos': 80, 'fuentes_xi': '1/1', 'fuente': fuente})
            else:
                sin_casar.append(p['n'] + (' (ambiguo: ' + ' / '.join(cas) + ')' if len(cas) > 1 else ''))
        for p in lu.get('bajas', {}).get(lado_fs, []):
            cas = [n for n, ld in nombres if coincide(p['n'], n)]
            for n in cas[:1]:
                choque = [j for j in out if j['nombre'] == n and not j.get('fuera')]
                out[:] = [j for j in out if j not in choque]          # la baja manda sobre el XI probable
                out.append({'nombre': n, 'lado': lado, 'titular': 0.0, 'minutos': 0, 'fuera': True, 'conflicto_xi': bool(choque),
                            'fuente': fuente + ' · baja: ' + (p.get('motivo') or '') + (' · figura también en el XI probable (Flashscore se contradice)' if choque else '')})
    return out, sin_casar


def hist_de(jug, betano):
    """Historial por jugador (Sofascore jugadores_sofascore/<clave>.json o, de respaldo, Flashscore jugadores/<clave>.json) → ficha.jugadores_hist con los nombres de Betano.
    Cada aparición: [mid, fecha, min, remates, al_arco, goles, asist, amarillas, rojas, faltas, entradas] (la más reciente primero).
    Solo cuenta lo jugado dentro de los últimos 10 partidos oficiales del equipo; el resto no se inventa."""
    out, sin = {}, []
    nombres = sorted({j['jugador'] for j in betano.get('jugadores', [])})
    for fs_n, d in (jug or {}).items():
        lado = {'L': 'local', 'V': 'visitante'}.get(d.get('lado'))
        propios = sorted({j['jugador'] for j in betano.get('jugadores', []) if (lado is None or j.get('lado') in (lado, lado[0].upper(), None))}) or nombres
        cas = candidatos(fs_n, d.get('pid'), propios)
        if len(cas) != 1:
            if d.get('p'):
                sin.append(fs_n)
            continue
        partidos = []
        for a in d['p']:
            mid, fecha, mn, sh, sot, g, asi, am, ro, fa, en = a[:11]
            ex = a[11:]                                   # opcional: atajadas, entradas totales (Flashscore, 15-nov en adelante)
            pj = {'fecha': fecha, 'mid': mid, 'min': mn, 'remates': sh, 'al_arco': sot, 'goles': g, 'asist': asi,
                  'tarjeta': (am or 0) + (ro or 0), 'faltas': fa, 'entradas': en}
            if len(ex) >= 1:
                pj['atajadas'] = ex[0]
            if len(ex) >= 6:                              # Sofascore (25-nov): faltas recibidas, centros, xA, rating
                pj['faltas_rec'], pj['centros'], pj['xa'], pj['rating'] = ex[2:6]
            if len(ex) >= 2:
                pj['entradas_tot'] = ex[1]
                # 22-nov-2026: Betano «Tackles totales» cuenta entradas INTENTADAS (denominador «g/e» de Flashscore), no las ganadas. Medido en 200+ jugadores:
                # con intentadas la frecuencia guarda con los precios la misma relación que remates (implícita/real 1,2–1,6); con ganadas era 1,6–3,7 (subestimaba).
                pj['entradas_gan'] = en
                pj['entradas'] = ex[1]
            partidos.append(pj)
        out[cas[0]] = {'pos': d.get('pos'), 'partidos': partidos}
    return out, sin


LECTURA_ALINEACIONES = 'vie 13-nov ~19:15-19:45 Bogotá'
FILA = re.compile(r'^(\d+)\.\s+(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+:\d+)\s+(-?\d+)\s+(\d+)\b')


def lineups_de(al):
    """alineaciones/<clave>.json (compacto) → la forma que lee jugadores_de(); None si Flashscore no tiene la pestaña."""
    if not al or al.get('sin_pestana') or not al.get('probables', {}).get('L'):
        return None
    # Formato compacto [nombre, número, pid, portero] o, desde el 14-dic, solo el nombre (lectura de flashscore.com sin pid).
    p = lambda a: [{'n': x, 'num': None, 'pid': None, 'gk': i == 0} if isinstance(x, str) else {'n': x[0], 'num': x[1], 'pid': x[2], 'gk': bool(x[3])} for i, x in enumerate(a)]
    b = lambda a: [{'n': x.get('jugador'), 'pid': None, 'motivo': x.get('motivo')} if isinstance(x, dict) else {'n': x[0], 'pid': x[1], 'motivo': x[2]} for x in a]
    return {'tipo': al.get('tipo'), 'probables': {k: p(v) for k, v in al['probables'].items()},
            'bajas': {k: b(v) for k, v in al.get('bajas', {}).items()}}


GENERICAS = {'real', 'club', 'fc', 'cf', 'cd', 'ud', 'sc', 'sp', 'de', 'del', 'la', 'el', 'atletico', 'atl', 'deportivo', 'dep', 'ii', 'b', 'sad', 'rcd'}


def fila_de(tabla, equipo):
    """Fila de la tabla (texto de Flashscore) que corresponde al equipo; None si no hay UNA sola que case.
    1.º nombres contenidos uno en el otro («Querétaro» ⊂ «Queretaro FC»); 2.º, si no, una palabra distintiva en común
    («Sporting de Gijón» ↔ «Real Sporting»). Si hay duda (0 o varias filas) no se adivina."""
    t = set(_norm(equipo))
    filas = [(m, set(_norm(m.group(2)))) for m in (FILA.match(f) for f in tabla.get('filas', [])) if m]
    hallados = [m for m, n in filas if n and t and (n <= t or t <= n)]
    if len(hallados) != 1:
        hallados = [m for m, n in filas if (n & t) - GENERICAS]
    if len(hallados) != 1:
        return None
    m = hallados[0]
    cab = (tabla.get('cab') or '').split(' | ')
    grupo = cab[1] if len(cab) > 1 and cab[1].upper().startswith('GRUPO') else ''
    return {'pos': int(m.group(1)), 'equipo': m.group(2), 'pj': int(m.group(3)), 'g': int(m.group(4)), 'e': int(m.group(5)), 'p': int(m.group(6)),
            'gf_gc': m.group(7), 'dg': int(m.group(8)), 'pts': int(m.group(9)), 'grupo': grupo}


def clima_de(c):
    """clima.json[clave] → dict de la ficha (lo que leen el modelo y el puntuador). Las tres horas son inicio, +1 h y +2 h (UTC).
    temperatura = la de la hora de inicio; lluvia «fuerte» solo si ≥ 7,6 mm/h (umbral OMM de lluvia intensa) y viento fuerte si ≥ 30 km/h:
    umbrales fijos y objetivos; lo demás se deja como dato en `texto` para que lo juzgue el análisis."""
    if not c or not c.get('horas_utc') or not c['horas_utc'][0]:
        return None
    hs = [h for h in c['horas_utc'] if h]
    t, hum, pp, mm, v, cod = hs[0][1:7]
    mm_max, v_max, pp_max = max(h[4] for h in hs), max(h[5] for h in hs), max(h[3] for h in hs)
    texto = (f"{t:g} °C al inicio, humedad {hum} %, prob. de lluvia máx. {pp_max} %, lluvia máx. {mm_max:g} mm/h, viento máx. {v_max:g} km/h "
             f"(código OMM al inicio {cod}) · Open-Meteo, pronóstico del 13-nov, ciudad del estadio")
    return {'temperatura': t, 'lluvia': 'fuerte' if mm_max >= 7.6 else None, 'viento_fuerte': v_max >= 30,
            'lluvia_mm_max': mm_max, 'prob_lluvia_max': pp_max, 'viento_kmh_max': v_max, 'texto': texto}


def arbitro_de(a, fs=None):
    """Ficha del árbitro desde jornadas/<día>/arbitros/<clave>.json (ValueStats, ver CLAUDE.md «Árbitro y goleador»).
    Devuelve el dict que va en ficha.arbitro: promedios de la muestra reciente (≤20 partidos), historial total, rojas y penales de la muestra y límites."""
    import re as _re
    f = a.get('faq_texto') or ''
    g = lambda pat: (_re.search(pat, f) or [None, None])[1]
    n = a.get('muestra_n')
    y = g(r'averages ([\d.]+) yellow cards'); r = g(r'and ([\d.]+) red cards per match across')
    tot = g(r'([\d.]+) cards per match in total')
    pen = g(r'has awarded (\d+) penalt')
    o = {'nombre': a.get('arbitro') or ((fs or {}).get('arbitro') or ''), 'pais': (fs or {}).get('arbitro_pais'),
         'partidos': a.get('partidos_registrados'), 'muestra_n': n,
         'amarillas_pp': float(y) if y else None, 'rojas_pp': float(r) if r else None, 'tarjetas_pp_muestra': float(tot) if tot else None,
         'puntos_pp_muestra': round(float(y) + 2 * float(r), 2) if y and r else None,       # puntos Betano: amarilla 1, roja 2
         'amarillas_pp_historial': a.get('amarillas_pp_total'), 'rojas_pp_historial': a.get('rojas_pp_total'),
         'penales_muestra': int(pen) if pen else None,
         'fuente': a.get('fuente'), 'leido': a.get('leido'),
         'tarjetas_por_partido': float(tot) if tot else a.get('amarillas_pp_total'),
         'nota': 'ValueStats: muestra de %s partidos recientes (amarillas, rojas y penales de la muestra) + historial total. Faltas por partido y penales por partido: solo con cuenta de ValueStats.' % (n or '?')}
    pp = a.get('por_partido')
    if pp:       # faltas/penales/fueras de juego por partido (sesión de ValueStats del usuario): últimos 20, [total, local, visitante] por partido
        o['faltas_pp_muestra'] = a.get('faltas_pp_muestra')
        o['penales_pp_muestra'] = a.get('penales_pp_muestra')
        o['fueras_juego_pp_muestra'] = a.get('fueras_juego_pp_muestra')
        o['faltas_por_partido'] = [x[0] for x in (pp.get('series') or {}).get('Fouls', [])]
        o['nota'] = o['nota'].replace('Faltas por partido y penales por partido: solo con cuenta de ValueStats.', 'Faltas, penales y fueras de juego por partido: leídos de los últimos %s partidos (ValueStats).' % pp.get('n'))
    m2 = _re.search(r'exceeded 3\.5 cards in ([\d.]+)% of matches, 4\.5 in ([\d.]+)% and 5\.5 in ([\d.]+)%', f)
    if m2:
        o['supera'] = {'3.5': float(m2.group(1)), '4.5': float(m2.group(2)), '5.5': float(m2.group(3))}
    return o


def armar(b, fs=None, notas=None, jug=None):
    meta, bet = b['meta'], b['betano']
    notas = notas or {}
    ini = dt.datetime.fromisoformat(meta['inicio_utc'].replace('Z', '+00:00')) - dt.timedelta(hours=5)     # hora de Bogotá
    faltan, dudas = [], list(notas.get('dudas', []))
    if bet.get('avisos'):                                                      # escaleras de jugador que betano.py descartó por no ser reales (error de tablas, 25-nov)
        dudas.append(f"Betano: {len(bet['avisos'])} escalera(s) de jugador descartada(s) por no ser reales (" + '; '.join(a.split(': escalera')[0] for a in bet['avisos'][:6]) + '): esas líneas no se analizan')
    ficha = {'derbi': notas.get('derbi', False), 'importancia': notas.get('importancia', 'normal'), 'eliminatoria': notas.get('eliminatoria'),
             'local': _equipo(notas.get('local')), 'visitante': _equipo(notas.get('visitante')),
             'bajas': notas.get('bajas', []), 'dudas': dudas, 'fuentes': notas.get('fuentes', []), 'jugadores_hist': notas.get('jugadores_hist', {})}
    if fs:
        ficha['forma'] = {'local': forma_de(fs['forma']['local']), 'visitante': forma_de(fs['forma']['visitante'])}
        ficha['h2h'] = h2h_de(fs.get('h2h', []), ini.strftime('%Y-%m-%d'))
        fte = fs.get('fuente_forma') or 'Flashscore'
        ficha['arbitro'] = {'nombre': fs.get('arbitro') or '', 'pais': fs.get('arbitro_pais'), 'tarjetas_por_partido': None, 'partidos': None,
                            'nota': f'Nombre anunciado por {fte}; las estadísticas del árbitro (ValueStats) no están recolectadas.'}
        asf = fs.get('arbitro_sofa')
        if asf and asf.get('partidos'):
            n = asf['partidos']
            ficha['arbitro'].update({'partidos': n, 'amarillas_pp_historial': round(asf['amarillas'] / n, 2), 'rojas_pp_historial': round((asf.get('rojas') or 0) / n, 3),
                                     'tarjetas_por_partido': round(asf['amarillas'] / n, 2), 'fuente': 'Sofascore (ficha del árbitro)',
                                     'nota': f"Sofascore: {n} partidos, {asf['amarillas']} amarillas, {asf.get('rojas') or 0} rojas y {asf.get('doble_amarilla') or 0} dobles amarillas en su carrera; sin faltas por partido (ValueStats con cuenta)."})
        ficha['fuentes'] = ficha['fuentes'] + [f'{fte} (últimos partidos, estadísticas y H2H)' + (' · Flashscore de respaldo y contraste' if fte == 'Sofascore' else '')]
        for av in fs.get('avisos', []):
            dudas.append(('Sofascore: ' if fte == 'Sofascore' and not av.startswith('Contraste') else ('' if av.startswith('Contraste') else 'Flashscore: ')) + av)
    else:
        ficha['forma'] = {'local': [], 'visitante': []}
        ficha['arbitro'] = {'nombre': '', 'tarjetas_por_partido': None, 'partidos': None}
        faltan.append('estadísticas de los últimos partidos (sin Flashscore)')
    if not notas:
        faltan.append('lectura de la situación (importancia, motivación, rotación, tabla)')
    if not ficha['jugadores_hist'] and jug:
        ficha['jugadores_hist'], sin_h = hist_de(jug, bet)
        ficha['fuentes'] = ficha['fuentes'] + [('Sofascore' if any(str(v.get('pid', '')).startswith('s') for v in jug.values()) else 'Flashscore') + ' (estadísticas de jugadores de los últimos 10 partidos de cada equipo; solo jugadores de la alineación probable)']
        if sin_h:
            dudas.append('Historial: sin casar con Betano → ' + ', '.join(sin_h))
    if not ficha['jugadores_hist']:
        faltan.append('historial por jugador (remates, tiros al arco): sin él los mercados de jugadores no se pueden filtrar')
    ficha['faltan'] = faltan
    jugadores = notas.get('jugadores', [])
    if not jugadores and fs and fs.get('lineups'):
        jugadores, sin = jugadores_de(fs['lineups'], bet, fs.get('lineups_leidas', ''))
        if fs.get('lineups2'):                                  # segundo once (Flashscore, de respaldo): se contrasta, no se escoge en silencio
            j2, sin2 = jugadores_de(fs['lineups2'], bet, fs.get('lineups2_leidas', ''))
            jugadores, nota_xi = combinar_xi(jugadores, j2, 'Sofascore' if 'Sofascore' in (fs['lineups'].get('tipo') or '') else 'Flashscore',
                                             'Flashscore' if 'Sofascore' in (fs['lineups'].get('tipo') or '') else 'Sofascore')
            if nota_xi:
                dudas.append(nota_xi)
            sin = sin + [x for x in sin2 if x not in sin]
        if sin:
            dudas.append('Alineación probable: sin casar con Betano → ' + ', '.join(sin))
        for j in jugadores:
            if j.get('conflicto_xi'):
                dudas.append(f"{j['nombre']}: Flashscore lo lista en el XI probable y también como baja; se toma como baja")
        if jugadores:
            ficha['fuentes'] = ficha['fuentes'] + [('Sofascore' if 'Sofascore' in (fs['lineups'].get('tipo') or '') else 'Flashscore') + ' (alineaciones probables y bajas)']
    if not jugadores and bet.get('jugadores'):
        faltan.append('alineación probable (titularidad de cada jugador)')
    return {'local': meta['local'], 'visitante': meta['visitante'], 'liga': f"{meta['region']} {meta['liga']}",
            'fecha': ini.strftime('%Y-%m-%d %H:%M'), 'betano': bet, 'jugadores': jugadores, 'ficha': ficha,
            'estadio': (fs or {}).get('estadio') or '', 'cuotas_leidas': f"Cuotas de Betano leídas {meta['cuotas_leidas']} · {meta['n_mercados']} mercados"}


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    base = argv[0]
    claves = argv[1:] or [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(base, 'betano', '*.json')))]
    os.makedirs(os.path.join(base, 'entradas'), exist_ok=True)
    cargar = lambda sub, k: json.load(open(os.path.join(base, sub, k + '.json'), encoding='utf8')) if os.path.exists(os.path.join(base, sub, k + '.json')) else None
    for k in claves:
        b = cargar('betano', k)
        if not b:
            print(f'{k}: sin betano/{k}.json'); continue
        fs = cargar('flashscore', k)
        sf = cargar('sofascore', k)
        fs, _ctr = fusionar_sofascore(fs, sf)                        # Sofascore principal; Flashscore respaldo y contraste
        al = cargar('alineaciones_sofascore', k) or cargar('alineaciones', k)
        if fs is not None and al is not None and not fs.get('lineups'):
            lu = lineups_de(al)
            al2 = cargar('alineaciones', k) if (al.get('tipo') or '').find('Sofascore') >= 0 else None
            lu2 = lineups_de(al2) if al2 else None
            if lu and lu2:
                fs['lineups2'] = lu2
                try:
                    from datetime import datetime as _dt, timedelta as _td
                    fs['lineups2_leidas'] = (_dt.strptime(al2['lectura_utc'], '%Y-%m-%dT%H:%MZ') - _td(hours=5)).strftime('%d-%m ~%H:%M') + ' Bogotá'
                except (KeyError, ValueError):
                    fs['lineups2_leidas'] = ''
            if lu:
                lectura = LECTURA_ALINEACIONES
                if al.get('lectura_utc'):                      # hora real de la lectura (antes salía siempre la del 13-nov)
                    from datetime import datetime, timedelta
                    try:
                        t = datetime.strptime(al['lectura_utc'], '%Y-%m-%dT%H:%MZ') - timedelta(hours=5)
                        lectura = t.strftime('%d-%m ~%H:%M') + ' Bogotá'
                    except ValueError:
                        pass
                fs['lineups'], fs['lineups_leidas'] = lu, f"{lectura} · XI oficial se publica ~1 h antes del inicio"
            else:
                fs['avisos'] = list(fs.get('avisos', [])) + ['Flashscore no muestra pestaña de alineaciones para este partido: sin XI ni bajas con fuente']
        jug_sf = cargar('jugadores_sofascore', k) if fs and fs.get('fuente_forma') == 'Sofascore' else None
        e = armar(b, fs, cargar('notas', k), jug_sf or cargar('jugadores', k))
        F = e['ficha']
        arb = cargar('arbitros', k)
        if arb:
            F['arbitro'] = arbitro_de(arb, fs)
            F['fuentes'] = F['fuentes'] + ['ValueStats (árbitro)']
        cl = _json(base, 'clima/clima.json').get(k)
        if clima_de(cl) and not F.get('clima'):
            F['clima'] = clima_de(cl)
            F['fuentes'] = F['fuentes'] + ['Open-Meteo (clima)']
        cs = _json(base, 'clasificacion/clasificacion.json')
        pc = (cs.get('partidos') or {}).get(k)
        if pc:
            F['fuentes'] = F['fuentes'] + ['Flashscore (clasificación)']
            tabla = {}
            for ref in pc.get('tablas', []):
                t = cs['tablas'][ref]
                for lado, nom in (('local', e['local']), ('visitante', e['visitante'])):
                    fl = fila_de(t, nom) or fila_de(t, (fs or {}).get(lado if lado == 'local' else 'visitante', ''))
                    if fl and lado not in tabla:
                        tabla[lado] = fl
            if tabla:
                F['tabla'] = tabla
            if not pc.get('tablas'):
                F['dudas'] = list(F.get('dudas') or []) + ['Sin tabla de clasificación en Flashscore (' + pc.get('nota', 'amistoso, copa o eliminatoria') + '): importancia por juzgar con el contexto de la competición']
            elif len(tabla) < 2:
                F['dudas'] = list(F.get('dudas') or []) + ['Clasificación: no se pudo casar el nombre de un equipo con la tabla de Flashscore']
        json.dump(e, open(os.path.join(base, 'entradas', k + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
        print(f"{k:34s} forma={len(e['ficha']['forma']['local'])}/{len(e['ficha']['forma']['visitante'])} h2h={len(e['ficha'].get('h2h', []))} faltan={len(e['ficha']['faltan'])}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
