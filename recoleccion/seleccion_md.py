#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tabla de selección por franjas (00–08, 08–16, 16–24 hora Bogotá) con niveles A/B/C a partir de lo ya leído en el repo.
Uso: python3 recoleccion/seleccion_md.py jornadas/AAAA-MM-DD ["texto de cabecera con fuentes y horas"]
Lee analisis.json (lineas_cumplen: cumple ≥ 7 de 10 en ambos), seleccion_base.json, notas/, arbitros/, previas_flashscore/. Escribe seleccion.md y seleccion_niveles.json.
Niveles (nada se descarta), desde el 6-dic-2026 por nº de líneas con el filtro del usuario (cuota ≥ 1,40, cumple 7 de 10 en ambos): A ≥ 8, B 4–7, C ≤ 3. «reg» = puntos 0–4 de seleccion_puntos.py. El colchón es informativo."""
import sys, os, json, glob
DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
FAMS = {'corners': 'Córners', 'goles': 'Goles', 'tarjetas': 'Tarjetas', 'al_arco': 'Tiros al arco', 'remates': 'Remates', 'faltas': 'Faltas', 'fueras': 'Fueras de juego',
        'saques_meta': 'Saques de meta', 'saques_banda': 'Saques de banda', 'ambos': 'Ambos marcan', 'resultado': 'Resultado'}


def main(dia, cab=''):
    A = json.load(open(f'{dia}/analisis.json', encoding='utf8'))
    base = json.load(open(f'{dia}/seleccion_base.json', encoding='utf8'))
    por = {}
    for l in A['lineas_cumplen']:
        if l.get('cuota', 0) >= 1.40 and not l.get('alerta') and l.get('hist_sem') != 'en contra':
            por.setdefault(l['partido'], []).append(l)
    fecha = os.path.basename(dia.rstrip('/'))
    filas = []
    for k, b in base.items():
        n = b['partido']
        ls = sorted(por.get(n, []), key=lambda x: -x['p_rec'])
        fam = {l['mercado'] for l in ls}
        nota = json.load(open(f'{dia}/notas/{k}.json', encoding='utf8')) if os.path.exists(f'{dia}/notas/{k}.json') else {}
        pv = json.load(open(f'{dia}/previas_flashscore/{k}.json', encoding='utf8')) if os.path.exists(f'{dia}/previas_flashscore/{k}.json') else None
        ar = json.load(open(f'{dia}/arbitros/{k}.json', encoding='utf8')) if os.path.exists(f'{dia}/arbitros/{k}.json') else None
        ctx = bool(nota.get('decisivo') or nota.get('derbi') or pv)
        fuerte = bool(nota.get('decisivo') or nota.get('derbi'))
        nivel = 'A' if len(ls) >= 8 else 'B' if len(ls) >= 4 else 'C'
        arb = f"{ar['arbitro']}: {ar.get('amarillas_pp_total', '?')} am. + {ar.get('rojas_pp_total', '?')} roj. por partido (ValueStats)" if ar else 'sin anunciar'
        prev = pv['apuesta']['texto'] if pv else '—'
        top = '<br>'.join(f"{l['texto']} @{l['cuota']} · p{round(l['p_rec']*100)}% · {l['L'].split()[0]}/{l['V'].split()[0]}" for l in ls[:3]) or '—'
        c = nota.get('se_juega', '') + (' · **decisivo**' if nota.get('decisivo') else '') + (' · **derbi**' if nota.get('derbi') else '')
        filas.append(dict(clave=k, hora=b['hora'], partido=n, liga=b['liga'], nivel=nivel, reg=b['reg'], nl=len(ls), nf=len(fam), arb=arb, prev=prev, top=top, ctx=c))
    filas.sort(key=lambda f: (f['hora'], f['partido']))  # dentro de cada franja se reordena por nº de líneas
    fr = [('Franja 1 · 00:00–08:00', lambda h: h < '08:00'), ('Franja 2 · 08:00–16:00', lambda h: '08:00' <= h < '16:00'), ('Franja 3 · 16:00–24:00', lambda h: h >= '16:00')]
    o = [f'# Selección del {DIAS[__import__('datetime').date.fromisoformat(fecha).weekday()]} {fecha[-2:].lstrip("0")}-dic-2026 (por franjas, hora Bogotá)\n', cab + '\n',
         'Niveles (nada se descarta en silencio): **Se cuentan las líneas que pasan TU filtro** (cuota ≥ 1,40 y «cumple» ≥ 7 de 10 en ambos equipos, sin alerta del modelo): **A · a fondo** = 8 o más líneas; **B · sólido** = 4–7; **C · seguimiento** = 3 o menos (no se juega salvo contexto claro). Dentro de cada franja van ordenados de más a menos líneas. «reg» = puntos de regularidad 0–4. Línea: `texto @cuota · p recortada · X de 10 local/visitante`. El colchón es informativo.\n']
    niv = {'A': [], 'B': [], 'C': []}
    for t, f in fr:
        g = sorted((x for x in filas if f(x['hora'])), key=lambda x: (-x['nl'], x['hora']))
        o.append(f'## {t} — {len(g)} partidos\n\n| Hora | Partido | Liga | Nivel | reg | Líneas con tu filtro (≥1,40 y cumple) | Árbitro | Previa Flashscore | Mejores líneas | Contexto |\n|---|---|---|---|---|---|---|---|---|---|')
        for x in g:
            o.append(f"| {x['hora']} | {x['partido']} | {x['liga']} | **{x['nivel']}** | {x['reg']} | {x['nl']} ({x['nf']} fam.) | {x['arb']} | {x['prev']} | {x['top']} | {x['ctx']} |")
            niv[x['nivel']].append(x['partido'])
        o.append('')
    open(f'{dia}/seleccion.md', 'w', encoding='utf8').write('\n'.join(o))
    json.dump({k: sorted(v) for k, v in niv.items()}, open(f'{dia}/seleccion_niveles.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in niv.items()}, [sum(1 for x in filas if f(x['hora'])) for _, f in fr])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '')
