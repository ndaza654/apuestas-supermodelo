# -*- coding: utf-8 -*-
"""Puntos de selección de partidos (criterio del 25-nov, `entregas/2026-11-25/1240_mantenimiento_estrategias.md`):
regularidad 0–4 (familias distintas con alguna línea que «cumple» ≥ 7 de 10 en ambos, colchón > 0 y cuota ≥ 1,40) + contexto 0–3 (lo pone Claude) + liga 0–2.

    python3 recoleccion/seleccion_puntos.py jornadas/AAAA-MM-DD

Lee `fichas/ficha_<clave>.md` (tabla «Resumen: líneas de equipo que cumplen…») y `betano/<clave>.json` (qué familias ofrece Betano).
Escribe `seleccion_base.json` {clave: {partido, liga, hora, familias_cumplen, n_cumplen, reg, ofrece, ...}}. El contexto y la liga se completan a mano en `seleccion.md`.
Familias: lo que Betano ofrece (goles, córners, tarjetas, tiros al arco, remates, faltas, fueras, saques de meta/banda) y jugadores de estadística (sí/no)."""
import os, re, sys, json, glob

FAM = {'Córners': 'corners', 'Goles': 'goles', 'Tarjetas': 'tarjetas', 'Tiros al arco': 'al_arco', 'Remates': 'remates', 'Faltas': 'faltas', 'Fueras de juego': 'fueras',
       'Saques de meta': 'saques_meta', 'Saques de banda': 'saques_banda'}


def reg_puntos(n):
    return 4 if n >= 6 else 3 if n == 5 else 2 if n == 4 else 1 if n == 3 else 0


def main(base):
    out = {}
    for f in sorted(glob.glob(os.path.join(base, 'fichas', 'ficha_*.md'))):
        clave = os.path.basename(f)[6:-3]
        t = open(f, encoding='utf8').read()
        tit = re.search(r'^# Ficha — (.*)$', t, re.M)
        liga = re.search(r'^(.*?) · (\d{4}-\d\d-\d\d) (\d\d:\d\d)', t, re.M)
        fams, n = set(), 0
        sec = t.split('## Resumen', 1)[1].split('\n## ', 1)[0] if '## Resumen' in t else ''
        for l in sec.split('\n'):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if len(c) >= 6 and c[0] not in ('Mercado', '---') and not c[0].startswith('-'):
                try:
                    cuota = float(c[3]); col = float(c[4].replace('+', ''))
                except ValueError:
                    continue
                n += 1
                if cuota >= 1.40 and col > 0:
                    fams.add(c[0])
        ofr = {}
        try:
            b = json.load(open(os.path.join(base, 'betano', clave + '.json'), encoding='utf8'))
            b = b.get('betano', b)
            for l in b.get('lineas', []):
                ofr[l['mercado']] = ofr.get(l['mercado'], 0) + 1
        except Exception:
            pass
        out[clave] = {'partido': tit.group(1) if tit else clave, 'liga': liga.group(1) if liga else '', 'hora': liga.group(3) if liga else '',
                      'familias_cumplen': sorted(fams), 'n_cumplen': n, 'reg': reg_puntos(len(fams)), 'ofrece': ofr}
    json.dump(out, open(os.path.join(base, 'seleccion_base.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for k, v in sorted(out.items(), key=lambda kv: -kv[1]['reg']):
        print(f"{v['reg']} | {v['hora']} | {v['liga'][:20]:20} | {v['partido'][:42]:42} | {len(v['familias_cumplen'])} fam {v['familias_cumplen']} | ofrece {sorted(v['ofrece'])}")


if __name__ == '__main__':
    main(sys.argv[1])
