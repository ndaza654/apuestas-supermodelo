# -*- coding: utf-8 -*-
"""Convierte el resultado COMPACTO de la recolección Sofascore del navegador (equipo, sin jugadores; pasado por el chat con hash) en el export
`{Q:{clave:{...}}}` que lee `sofascore_decod.py`, y lo decodifica a `jornadas/AAAA-MM-DD/sofascore/` + `alineaciones_sofascore/`.

    python3 recoleccion/sofascore_compacto_a_q.py jornadas/AAAA-MM-DD <compacto.json>
Formato compacto por partido (clave = slug de Betano):
  i id Sofascore · L/V nombres · f fecha · a árbitro · ap país · as [partidos, amarillas, rojas, doble amarilla] · es estadio · av avisos
  fl/fv forma local/visitante: [fecha, rival, comp, L|V, mid, g_equipo, g_rival, flat18 total, flat18 1T]
  h directos: [fecha, comp, mid, g_local, g_visit, flat18, flat18 1T]  (orientados a [local actual, visitante actual])
  al alineación: {cf: confirmada, L/V: [formación, [once...nombres], [ausentes: [nombre, pid, tipo, razón]]]} o null
  flat18 = 9 estadísticas × [equipo, rival] en este orden: xg, c, sh, sot, f, off, ti, gk, y.
  jug (opcional, desde el 11-dic-2026) {local:{nombre:{lado,pos,pid,p:[filas de 17]}}, visitante:{...}} = historial por jugador ya filtrado en la pestaña (once probable + dudosos).
Límite: sin `jug`, sin historial por jugador (se declara); solo 9 estadísticas de equipo (las que usa la ficha)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import sofascore_decod as D

CLAVES = ['xg', 'c', 'sh', 'sot', 'f', 'off', 'ti', 'gk', 'y']


def stats(flat):
    if not flat:
        return {}
    return {k: [flat[2 * i], flat[2 * i + 1]] for i, k in enumerate(CLAVES)}


def forma(rows):
    out = []
    for r in rows:
        out.append({'fecha': r[0], 'rival': r[1], 'comp': r[2], 'v': r[3], 'mid': r[4], 'g': [r[5], r[6]],
                    'stats': stats(r[7]), 'stats_1t': stats(r[8])})
    return out


def lado(a):
    if not a:
        return {'formacion': None, 'xi': [], 'ausentes': []}
    form, xi, aus = a
    # xi: nombres (formato viejo) o [nombre, pid, pos] (desde el 11-dic, para poder filtrar el historial por pid)
    return {'formacion': form, 'xi': [((x[0], x[1], x[2]) if isinstance(x, (list, tuple)) else (x, '', 'G' if i == 0 else 'F')) for i, x in enumerate(xi)],
            'ausentes': [(n, pid, ('doubtful' if tipo == 'doubtful' else 'missing'), raz) for n, pid, tipo, raz in aus]}


def main(jor, compacto):
    C = json.load(open(compacto, encoding='utf8'))
    Q = {}
    for clave, v in C.items():
        al = v.get('al')
        a = v.get('as') or [None] * 4
        Q[clave] = {'clave': clave, 'sofa_id': v['i'], 'mid': str(v['i']), 'local': v['L'], 'visitante': v['V'], 'fecha': v['f'], 'n': 10,
                    'forma': {'local': forma(v['fl']), 'visitante': forma(v['fv'])},
                    'h2h': [{'fecha': h[0], 'comp': h[1], 'mid': h[2], 'g': [h[3], h[4]], 'stats': stats(h[5]), 'stats_1t': stats(h[6])} for h in v['h']],
                    'avisos': list(v.get('av') or []) + ([] if v.get('jug') else ['sin historial por jugador (no recolectado en esta pasada)']),
                    'arbitro': v.get('a'), 'arbitro_pais': v.get('ap'),
                    'arbitro_sofa': ({'id': None, 'partidos': a[0], 'amarillas': a[1], 'rojas': a[2], 'doble_amarilla': a[3]} if v.get('a') and a[0] is not None else None),
                    'estadio': v.get('es'), 'capacidad': None, 'fuente': 'Sofascore /api/v1 (compacto por el chat, verificado con hash)', 'leido': '', 'seg': None,
                    'alineacion': ({'confirmada': bool(al['cf']), 'leida': '', 'local': lado(al['L']), 'visitante': lado(al['V'])} if al else None),
                    'jugadores': v.get('jug') or {'local': {}, 'visitante': {}}}
    exp = '/tmp/sofa_export_q.json'
    json.dump({'Q': Q, 'generado': ''}, open(exp, 'w', encoding='utf8'), ensure_ascii=False)
    D.main(jor, exp)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
