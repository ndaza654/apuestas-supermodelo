# -*- coding: utf-8 -*-
"""Decodifica el export COMPACTO de Sofascore (solo partido, sin jugadores) que se saca del navegador cuando las descargas no llegan al disco
y todo debe pasar por el chat (gzip + base64, verificado con hash). Lo escribe `sfExportarCompacto()` de sofascore_extraer.js (dos cadenas: B = filas
binarias, J = metadatos) y este script lo convierte en el JSON que lee `sofascore_decod.py` (misma forma que `sfExportar()`).

    python3 recoleccion/sofascore_compacto.py <B.b64> <J.b64> <salida.json> [AAAA-MM-DD]   (fecha de la jornada; por defecto la constante FECHA)
    python3 recoleccion/sofascore_decod.py jornadas/AAAA-MM-DD <salida.json>

Formato de cada fila (31 bytes; 255 = sin dato): g_local, g_visit, y luego [local, visitante] de c, sh, sot, f, off, ti, gk, y (puntos de tarjeta),
xg×40 (local, visitante), posesión local; y del 1T: c, sh, sot, f, y. Filas en el orden de los metadatos: forma local, forma visitante, directos.
Límite que se declara: solo estas estadísticas (las demás de Sofascore —duelos, pases, entradas…— no pasan por este canal) y sin once ni historial por jugador.
"""
import sys, json, gzip, base64

K = ['c', 'sh', 'sot', 'f', 'off', 'ti', 'gk', 'y']
K1 = ['c', 'sh', 'sot', 'f', 'y']
FECHA = '2026-12-05'


def _fila(r):
    v = lambda i, m=1.0: None if r[i] == 255 else r[i] / m
    g = [v(0), v(1)]
    st, st1 = {}, {}
    i = 2
    for k in K:
        a, b = v(i), v(i + 1)
        if a is not None and b is not None:
            st[k] = [int(a), int(b)]
        i += 2
    a, b = v(i, 40.0), v(i + 1, 40.0)
    if a is not None and b is not None:
        st['xg'] = [round(a, 2), round(b, 2)]
    i += 2
    p = v(i)
    if p is not None:
        st['pos'] = [int(p), 100 - int(p)]
    i += 1
    for k in K1:
        a, b = v(i), v(i + 1)
        if a is not None and b is not None:
            st1[k] = [int(a), int(b)]
        i += 2
    return ([int(g[0]), int(g[1])] if None not in g else None), st, st1


def decodificar(B, J):
    binario = gzip.decompress(base64.b64decode(B))
    meta = json.loads(gzip.decompress(base64.b64decode(J)).decode('utf8'))
    filas = [list(binario[i:i + 31]) for i in range(0, len(binario), 31)]
    Q, n = {}, 0
    for (k, sid, loc, vis, arb, arbp, arbs, est, avisos, fl, fv, h2, leido) in meta:
        d = {'clave': k, 'sofa_id': sid, 'mid': str(sid), 'local': loc, 'visitante': vis, 'fecha': FECHA, 'n': 10, 'avisos': list(avisos or []),
             'arbitro': arb, 'arbitro_pais': arbp, 'arbitro_sofa': ({'partidos': arbs[0], 'amarillas': arbs[1], 'rojas': arbs[2]} if arbs else None),
             'estadio': est, 'capacidad': None, 'fuente': 'Sofascore /api/v1 (export compacto)', 'leido': leido, 'alineacion': None,
             'jugadores': {'local': {}, 'visitante': {}}, 'forma': {'local': [], 'visitante': []}, 'h2h': []}
        for lado, lista in (('local', fl), ('visitante', fv)):
            for (fecha, rival, comp, v) in lista:
                g, st, st1 = _fila(filas[n]); n += 1
                d['forma'][lado].append({'fecha': fecha, 'rival': rival, 'comp': comp, 'v': v, 'mid': '', 'g': g, 'stats': st, 'stats_1t': st1})
        for (fecha, comp) in h2:
            g, st, st1 = _fila(filas[n]); n += 1
            d['h2h'].append({'fecha': fecha, 'comp': comp, 'mid': '', 'g': g, 'stats': st, 'stats_1t': st1})
        Q[k] = d
    if n != len(filas):
        raise SystemExit(f'filas {len(filas)} ≠ usadas {n}: metadatos y binario no casan')
    return Q


if __name__ == '__main__':
    if len(sys.argv) > 4:
        FECHA = sys.argv[4]
    B = open(sys.argv[1]).read().strip()
    J = open(sys.argv[2]).read().strip()
    Q = decodificar(B, J)
    json.dump({'generado': '', 'fuente': 'Sofascore /api/v1 (export compacto)', 'Q': Q}, open(sys.argv[3], 'w', encoding='utf8'), ensure_ascii=False)
    print(f'{len(Q)} partidos decodificados → {sys.argv[3]}')
