# -*- coding: utf-8 -*-
"""Fusiona los resultados nuevos (salida de sofascore_resultados_a_repo.py en otra carpeta) con los ya guardados de una jornada SIN pisar lo que ya había:
    python3 recoleccion/fusionar_resultados.py jornadas/AAAA-MM-DD /tmp/sf/AAAA-MM-DD
· resultados_por_partido.json: partido nuevo → se agrega; partido existente → solo se completan claves que faltan (avisa DIFIERE si el marcador no coincide).
  Normaliza claves «A vs B» → «A - B» (el nombre debe ser idéntico al de lineas.csv).
· jugadores_resultado.txt: bloque `#partido` nuevo → se agrega; si ya existe con filas, se deja el existente."""
import json, os, re, sys


def bloques(txt):
    b, cur, head = {}, None, []
    for ln in txt.splitlines():
        if ln.startswith('#') and not ln.startswith('# '):
            cur = ln[1:].strip(); b.setdefault(cur, [])
        elif cur is None:
            head.append(ln)
        elif ln.strip():
            b[cur].append(ln)
    return head, b


def main(base, nuevo):
    d = os.path.join(base, 'resultados'); os.makedirs(d, exist_ok=True)
    fj = os.path.join(d, 'resultados_por_partido.json')
    ex = json.load(open(fj, encoding='utf8')) if os.path.exists(fj) else {}
    for k in list(ex):
        if ' vs ' in k and ' - ' not in k:
            ex[k.replace(' vs ', ' - ')] = ex.pop(k)
    nu = json.load(open(os.path.join(nuevo, 'resultados', 'resultados_por_partido.json'), encoding='utf8'))
    add, fill, dif = [], [], []
    for k, v in nu.items():
        if k not in ex:
            ex[k] = v; add.append(k); continue
        e = ex[k]
        if e.get('g') and v.get('g') and list(e['g']) != list(v['g']):
            dif.append(f"{k}: marcador guardado {e['g']} vs nuevo {v['g']}")
        n = 0
        for kk, vv in v.items():
            if kk not in e:
                e[kk] = vv; n += 1
        if n: fill.append(f'{k} (+{n})')
    json.dump(ex, open(fj, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    tj = os.path.join(d, 'jugadores_resultado.txt')
    head, b = bloques(open(tj, encoding='utf8').read()) if os.path.exists(tj) else (['# fusionado'], {})
    h2, nb = bloques(open(os.path.join(nuevo, 'resultados', 'jugadores_resultado.txt'), encoding='utf8').read())
    jadd = []
    for k, rows in nb.items():
        k2 = k.replace(' vs ', ' - ')
        if rows and not b.get(k2):
            b[k2] = rows; jadd.append(k2)
        b.pop(k, None) if k != k2 and k in b else None
    out = '\n'.join(head) + '\n' + '\n'.join(f'#{k}\n' + '\n'.join(r) for k, r in b.items() if True) + '\n'
    open(tj, 'w', encoding='utf8').write(out)
    print(f'{os.path.basename(base)}: +{len(add)} partidos nuevos, completados {len(fill)}, jugadores +{len(jadd)} bloques; DIFIEREN {len(dif)}')
    for x in dif: print('  DIFIERE', x)
    return add


if __name__ == '__main__':
    main(*sys.argv[1:3])
