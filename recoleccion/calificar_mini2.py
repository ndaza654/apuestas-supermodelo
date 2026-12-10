# -*- coding: utf-8 -*-
"""Califica los mini BB de 2 patas (formato mini2) de una jornada con resultados_por_partido.json.
Uso: python3 recoleccion/calificar_mini2.py jornadas/AAAA-MM-DD  → escribe bb/mini2_calificado.json (solo lectura de lo demás).
Patas: «<Total|Equipo> · <mercado> <Más|Menos> <línea> @cuota». Una pata que no se entiende queda «sin dato» (nunca se da por ganada o perdida)."""
import json, re, sys, os, glob, unicodedata

CL = {'goles': 'g', 'córners': 'c', 'corners': 'c', 'tarjetas': 'y', 'remates': 'sh', 'tiros al arco': 'sot', 'faltas': 'f', 'fueras de juego': 'off', 'fueras': 'off', 'saques de meta': 'gk'}


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def main(J):
    R = json.load(open(f'{J}/resultados/resultados_por_partido.json', encoding='utf-8'))
    reg = json.load(open(f'{J}/bb/mini2_resumen.json', encoding='utf-8'))
    out = {}
    for k, v in reg.items():
        nombre = v['partido']
        if nombre not in R:
            out[k] = dict(partido=nombre, resultado='pendiente', patas=[]); continue
        loc, vis = [norm(x) for x in nombre.split(' - ', 1)]
        a = json.load(open(f'{J}/agentes/{k}_mini2.json', encoding='utf-8'))
        patas = []
        for p in a['principal']['patas']:
            m = re.match(r'\s*(.+?)\s*·\s*(.+?)\s+(Más|Menos)\s+([\d,\.]+)', p['texto'])
            if not m:
                patas.append([p['texto'], None, 'sin dato']); continue
            amb, mer, lado, lin = m.groups(); lin = float(lin.replace(',', '.')); key = CL.get(norm(mer).replace('corners', 'córners') if False else mer.lower())
            if key is None:
                patas.append([p['texto'], None, 'sin dato']); continue
            s = R[nombre][key]
            if norm(amb) == 'total':
                val = sum(s)
            else:
                na = norm(amb)
                val = s[0] if (na[:5] in loc or loc[:5] in na) else s[1] if (na[:5] in vis or vis[:5] in na) else None
            if val is None:
                patas.append([p['texto'], None, 'sin dato']); continue
            ok = val > lin if lado == 'Más' else val < lin
            patas.append([p['texto'], ok, val])
        res = 'sin dato' if any(x[1] is None for x in patas) else ('cumplió' if all(x[1] for x in patas) else 'falló')
        out[k] = dict(partido=nombre, precio_bb=v['precio_bb'], resultado=res, patas=patas)
    json.dump(out, open(f'{J}/bb/mini2_calificado.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    c = {}
    for v in out.values():
        c[v['resultado']] = c.get(v['resultado'], 0) + 1
    print(c)
    return out


if __name__ == '__main__':
    o = main(sys.argv[1])
    for k, v in o.items():
        print(v['partido'][:42].ljust(42), v['resultado'].ljust(9), v.get('precio_bb'), [(p[1], p[2]) for p in v['patas']])
