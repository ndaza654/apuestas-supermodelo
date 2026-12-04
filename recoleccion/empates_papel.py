#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Empates «en papel» (seguimiento sin plata; pedido del usuario 4-dic-2026): ¿cómo iría apostar al empate con una progresión?
Solo registra y mide; NO se usa para apostar hasta que haya muestra (ver estrategias/empates.md).

    python3 recoleccion/empates_papel.py candidatos jornadas/AAAA-MM-DD   # agrega los candidatos del día a registro/empates_papel.csv (reemplaza los de esa jornada)
    python3 recoleccion/empates_papel.py calificar                        # llena `resultado` con lo ya calificado en registro/lineas.csv (línea resultado «X»)
    python3 recoleccion/empates_papel.py resumen                          # plano + progresión en papel (objetivo 1 u por ciclo, tope 8 pasos)

Candidato = el filtro que mejor salió en el backtest (pruebas/empates): partido PAREJO (|cuota 1 − cuota 2| ≤ 0,6) y partido de pocos goles (Menos 2,5 ≤ 1,85).
Se guardan además las cuotas de Betano y el «X de 10 empates» de cada equipo (informativo, sin validar). El orden de la progresión es jornada → partido (aproximado)."""
import csv, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIN = os.path.join(RAIZ, 'registro', 'lineas.csv')
PAP = os.path.join(RAIZ, 'registro', 'empates_papel.csv')
COLS = ['jornada', 'partido', 'liga', 'cuota_1', 'cuota_X', 'cuota_2', 'menos_2_5', 'x10_local', 'x10_visitante', 'nivel', 'resultado']
TOPE, OBJ, UNIDAD = 8, 1.0, 3700


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def leer(jornada=None):
    M = {}
    with open(LIN, encoding='utf-8-sig', newline='') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            if r['jugador'] or r['ambito'] != 'total' or (jornada and r['jornada'] != jornada):
                continue
            k = (r['jornada'], r['partido'])
            m = M.setdefault(k, {'liga': r['liga']})
            if r['mercado'] == 'resultado' and r['lado'] in ('1', 'X', '2'):
                m['c' + r['lado']] = f(r['cuota'])
                if r['lado'] == 'X':
                    m['xl'], m['xv'], m['res'] = r['reg_local'], r['reg_visitante'], r['resultado']
            elif r['mercado'] == 'goles' and r['linea'] == '2.5' and r['lado'] == 'Menos':
                m['u'] = f(r['cuota'])
    return M


def cargar():
    if not os.path.exists(PAP):
        return []
    return list(csv.DictReader(open(PAP, encoding='utf-8-sig'), delimiter=';'))


def guardar(rows):
    rows.sort(key=lambda r: (r['jornada'], r['partido']))
    with open(PAP, 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, delimiter=';', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def candidatos(base):
    j = os.path.basename(base.rstrip('/'))
    M = leer(j)
    nuevos = []
    for (jj, p), m in M.items():
        if not (m.get('cX') and m.get('c1') and m.get('c2')):
            continue
        parejo = abs(m['c1'] - m['c2']) <= 0.6
        bajo = bool(m.get('u')) and m['u'] <= 1.85
        if parejo and bajo:
            nuevos.append({'jornada': jj, 'partido': p, 'liga': m['liga'], 'cuota_1': m['c1'], 'cuota_X': m['cX'], 'cuota_2': m['c2'], 'menos_2_5': m['u'],
                           'x10_local': m.get('xl', ''), 'x10_visitante': m.get('xv', ''), 'nivel': 'parejo+pocos goles', 'resultado': m.get('res', '') if m.get('res') in ('cumplió', 'falló') else ''})
    rows = [r for r in cargar() if r['jornada'] != j] + nuevos
    guardar(rows)
    print(f'{j}: {len(M)} partidos con cuotas · {len(nuevos)} candidatos de empate (parejo + Menos 2,5 ≤ 1,85)')
    for r in sorted(nuevos, key=lambda r: f(r['cuota_X']) or 0):
        print(f"  {r['partido'][:44]:44s} 1 {r['cuota_1']:.2f}  X {r['cuota_X']:.2f}  2 {r['cuota_2']:.2f}  Menos2,5 {r['menos_2_5']:.2f}  empates de 10: {r['x10_local'] or '?'}·{r['x10_visitante'] or '?'}")


def calificar():
    rows = cargar()
    M = leer()
    n = 0
    for r in rows:
        m = M.get((r['jornada'], r['partido']))
        if m and m.get('res') in ('cumplió', 'falló') and r['resultado'] != m['res']:
            r['resultado'] = m['res']
            n += 1
    guardar(rows)
    print(f'{n} resultados nuevos; {sum(1 for r in rows if not r["resultado"])} pendientes de {len(rows)}')


def resumen():
    rows = [r for r in cargar()]
    ya = [r for r in rows if r['resultado'] in ('cumplió', 'falló')]
    n = len(ya)
    if not n:
        print('Sin partidos calificados todavía.')
        return
    g = sum(r['resultado'] == 'cumplió' for r in ya)
    ret = sum(f(r['cuota_X']) for r in ya if r['resultado'] == 'cumplió')
    print(f'PLANO (1 u por partido): {n} partidos, {g} empates ({g/n:.0%}), cuota media {sum(f(r["cuota_X"]) for r in ya)/n:.2f}, probabilidad del precio {sum(1/f(r["cuota_X"]) for r in ya)/n:.0%}, ROI {ret/n-1:+.1%}')
    per, paso, ap, rt, ciclos, gan, tope = 0.0, 0, 0.0, 0.0, 0, 0, 0
    for r in ya:
        c = f(r['cuota_X'])
        st = (per + OBJ) / (c - 1)
        ap += st
        paso += 1
        if r['resultado'] == 'cumplió':
            rt += st * c
            per, paso, gan, ciclos = 0.0, 0, gan + 1, ciclos + 1
        else:
            per += st
            if paso >= TOPE:
                per, paso, ciclos, tope = 0.0, 0, ciclos + 1, tope + 1
    nxt = (per + OBJ) / (f(ya[-1]['cuota_X']) - 1) if per else OBJ / (f(ya[-1]['cuota_X']) - 1)
    print(f'PROGRESIÓN en papel (recuperar lo perdido + {OBJ:g} u, tope {TOPE} pasos): ciclos cerrados {ciclos} (ganados {gan}, perdidos por tope {tope}); neto {rt-ap:+.1f} u (≈ {(rt-ap)*UNIDAD:,.0f} COP); '
          f'ciclo abierto: paso {paso}, pérdida abierta {per:.1f} u; próximo stake ≈ {nxt:.1f} u (con cuota ~3,3)')
    print(f'Pendientes: {len(rows)-n}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'candidatos':
        candidatos(a[1])
    elif a and a[0] == 'calificar':
        calificar()
    else:
        resumen()
