#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escribe `notas/<clave>.json` (contexto del partido: qué se juega, tabla, ánimo, árbitro, bajas, previa) SOLO con hechos leídos:
tabla de Sofascore (`tablas/sofascore_tablas.json`), árbitro de ValueStats (`arbitros/<clave>.json`) o el de Sofascore, ausentes del once probable
(`sofascore/<clave>.json` → alineacion.*.ausentes) y la previa humana de Flashscore (`previas_flashscore/<clave>.json`). Lo que no se leyó no se escribe.

    python3 recoleccion/notas_sofascore.py jornadas/AAAA-MM-DD [clave ...]

«necesita_ganar» NO es un dato de la fuente: es lectura de la posición (zona de descenso o a ≤ 3 puntos del corte) y así se declara en `flags`.
Si ya existe una nota escrita a mano (sin la marca `generada: notas_sofascore`), no se pisa. Criterios de tipsters sin resultados verificados."""
import sys, os, json, glob

# partidos que son eliminatorias / playoffs / finales (decisivos) por nombre de torneo de Sofascore
DECISIVO = ('playoff', 'play-off', 'intercontinental', 'final', 'knockout', 'cup final', 'semi')


def _j(p):
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else None


def zona_baja(n):
    return 3 if n >= 18 else 2 if n >= 14 else 1


def ordinal(p):
    return f'{p}º'


def tabla_txt(nombre, r):
    return f'{nombre} {ordinal(r[0])} ({r[1]} pts, {r[3]}-{r[4]})'


def lado(nombre, r, ronda_pj):
    if not r:
        return {'necesita_ganar': False, 'le_sirve_empate': False, 'rotacion': False, 'animo': 'sin tabla leída'}
    pos, pts, pj, gf, gc, n, g = r
    z = zona_baja(n)
    corte = n - z + 1                      # primera posición de la zona baja
    necesita = pos >= corte - 1            # en la zona o pegado a ella (lectura mía)
    return {'necesita_ganar': bool(necesita), 'le_sirve_empate': False, 'rotacion': False,
            'animo': f'{ordinal(pos)} con {pts} pts en {pj} partidos ({gf}-{gc})'}


OPC = {}


def _hora(iso, manual=None):
    """Hora de Bogotá de una lectura: la pasada con --betano=/--sofascore= o la del ISO UTC del archivo (nunca una fecha fija)."""
    if manual:
        return manual
    if iso:
        import datetime
        d = datetime.datetime.fromisoformat(iso.replace('Z', '+00:00')) - datetime.timedelta(hours=5)
        return d.strftime('%d-%m-%Y ≈ %H:%M Bogotá')
    return 'hora sin registrar'


def main(base, claves=None):
    T = _j(os.path.join(base, 'tablas', 'sofascore_tablas.json')) or {}
    os.makedirs(os.path.join(base, 'notas'), exist_ok=True)
    cl = claves or sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(base, 'betano', '*.json')))
    n = 0
    for k in cl:
        out = os.path.join(base, 'notas', k + '.json')
        ya = _j(out)
        if ya and ya.get('generada') != 'notas_sofascore':
            print(f'{k}: nota escrita a mano, no se pisa')
            continue
        t = T.get(k) or {}
        S = _j(os.path.join(base, 'sofascore', k + '.json')) or {}
        A = _j(os.path.join(base, 'arbitros', k + '.json')) or {}
        PV = _j(os.path.join(base, 'previas_flashscore', k + '.json')) or {}
        loc, vis = t.get('hn') or S.get('local') or '', t.get('an') or S.get('visitante') or ''
        liga, ronda = t.get('liga') or '', t.get('ronda')
        h, a = t.get('h'), t.get('a')
        nm = t.get('liga', '').lower()
        decisivo = any(x in nm for x in DECISIVO)
        derbi = bool(PV.get('derbi'))
        partes = []
        if h and a:
            nequipos = h[5]
            partes.append(f'{liga}, jornada {ronda}: {loc} {ordinal(h[0])} ({h[1]} pts, {h[3]}-{h[4]}) contra {vis} {ordinal(a[0])} ({a[1]} pts, {a[3]}-{a[4]}) de {nequipos} equipos.')
            tabla = f'{loc} {ordinal(h[0])} ({h[1]} pts, {h[3]}-{h[4]}) · {vis} {ordinal(a[0])} ({a[1]} pts, {a[3]}-{a[4]})'
        else:
            partes.append(f'{liga}{(", ronda " + str(ronda)) if ronda else ""}: {loc} contra {vis}. Sin tabla leída (copa o fase sin clasificación en Sofascore).')
            tabla = 'sin tabla leída'
        if decisivo:
            partes.append('Fase de eliminación/playoffs: partido decisivo.')
        L, V = lado(loc, h, ronda), lado(vis, a, ronda)
        flags = ['necesita_ganar sale de mi lectura de la posición (zona de descenso o a una posición de ella); no es un dato de la fuente. Tablas de Sofascore.']
        arb = None
        if A.get('arbitro') and A.get('muestra_n'):
            arb = f"{A.get('arbitro')} (ValueStats: {A.get('partidos_registrados')} partidos; {A.get('amarillas_pp_total')} amarillas y {A.get('rojas_pp_total')} rojas por partido en su historial)"
        elif S.get('arbitro'):
            s = S.get('arbitro_sofa') or {}
            arb = f"{S['arbitro']} (Sofascore{': %s partidos' % s.get('partidos') if s.get('partidos') else ''}; ValueStats sin leer)"
        al = S.get('alineacion') or {}
        bajas = []
        for lbl, lad in (('local', loc), ('visitante', vis)):
            aus = ((al.get(lbl) or {}).get('ausentes')) or []
            nombres = [x[0] + (' (duda)' if x[2] == 'doubtful' else '') for x in aus[:6]]
            if nombres:
                bajas.append(f'{lad}: ' + ', '.join(nombres))
        nota = {'generada': 'notas_sofascore', 'se_juega': ' '.join(partes), 'tabla': tabla, 'importancia': 'alta' if decisivo else 'normal',
                'decisivo': bool(decisivo), 'derbi': derbi, 'nada_en_juego': False, 'local': L, 'visitante': V,
                'arbitro': arb or 'árbitro no anunciado', 'onces': 'once probable de Sofascore' + ('' if al else ' (sin publicar)') + '; sin oficial',
                'flags': ' '.join(flags),
                'fuentes': [f'Betano (lectura {_hora(None, OPC.get("betano"))})', f'Sofascore standings/total y once probable, {_hora(S.get("leido"), OPC.get("sofascore"))}'] + (['ValueStats (árbitro)'] if A.get('muestra_n') else []) + ([f'Flashscore previa humana, {PV.get("leido") or "sin hora"}'] if PV else []),
                'bajas_clave': '; '.join(bajas) if bajas else 'sin ausentes leídos'}
        if PV.get('apuesta'):
            nota['previa'] = f"Previa de Flashscore ({PV.get('autor')}): {PV['apuesta'].get('texto')}"
        json.dump(nota, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        n += 1
    print(f'{n} notas escritas en {base}/notas')


if __name__ == '__main__':
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    OPC.update({a[2:].split('=', 1)[0]: a.split('=', 1)[1] for a in sys.argv[2:] if a.startswith('--') and '=' in a})
    main(sys.argv[1], args or None)
