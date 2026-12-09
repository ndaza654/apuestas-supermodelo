# -*- coding: utf-8 -*-
"""Une bloques «#Partido» de un .txt de jugadores en `jornadas/<j>/resultados/jugadores_resultado.txt`: reemplaza el bloque si ya existe (mismo nombre), si no lo agrega.
    python3 recoleccion/merge_jugadores_txt.py <jornada> <nuevo.txt>"""
import os, sys


def bloques(t):
    cab, B, cur = [], {}, None
    for ln in t.splitlines():
        if ln.startswith('#') and not ln.startswith('# '):
            cur = ln[1:].strip(); B[cur] = []
        elif cur is None:
            cab.append(ln)
        else:
            B[cur].append(ln)
    return cab, B


def main(jor, nuevo):
    f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'jornadas', jor, 'resultados', 'jugadores_resultado.txt')
    cab, B = bloques(open(f, encoding='utf8').read()) if os.path.exists(f) else ([], {})
    _, N = bloques(open(nuevo, encoding='utf8').read())
    for k, v in N.items():
        print(('reemplaza ' if k in B else 'agrega    ') + k, len([x for x in v if x.strip()]), 'filas')
        B[k] = v
    out = cab + [x for k, v in B.items() for x in ['#' + k] + v]
    open(f, 'w', encoding='utf8').write('\n'.join(out).rstrip('\n') + '\n')


if __name__ == '__main__':
    main(*sys.argv[1:3])
