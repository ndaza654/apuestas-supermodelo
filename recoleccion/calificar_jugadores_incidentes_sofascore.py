# -*- coding: utf-8 -*-
"""Califica líneas de JUGADOR de partidos donde Sofascore no trae estadísticas por jugador (alineación sin minutos) usando solo los incidentes.

    python3 recoleccion/calificar_jugadores_incidentes_sofascore.py <jornada> <crudo_sofascore.json> "<partido lineas.csv>=<clave>" ...

Quien figura en un incidente (gol, asistencia, tarjeta, cambio) jugó: anota/asiste/anota_o_asiste/tarjeta se califican (cumplió o falló).
Quien no figura queda SIN resultado (no se sabe si jugó; Betano anula si no jugó): no se inventa. Deshace antes el «nula» que puso
calificar_jugadores.py por no tener minutos. No califica remates, tiros al arco, faltas ni atajadas (no hay datos)."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calificar_jugadores as CJ
from calificar_anota_incidentes import casar_estricto


def main(jornada, crudo, *pares):
    R = json.load(open(crudo, encoding='utf8'))
    rc = os.path.join(CJ.RAIZ, 'registro', 'lineas.csv')
    f = open(rc, encoding='utf-8-sig', newline=''); rd = csv.DictReader(f, delimiter=';')
    campos, filas = rd.fieldnames, list(rd); f.close()
    for par in pares:
        partido, clave = par.rsplit('=', 1)
        inc = R[clave]['inc']
        gol, asi, tar, jug = {}, {}, {}, {}
        for i in inc:
            if i['t'] == 'goal' and i.get('p') and i.get('c') != 'ownGoal':
                gol[i['p']] = 1; jug[i['p']] = 1
                if i.get('as'):
                    asi[i['as']] = 1; jug[i['as']] = 1
            elif i['t'] == 'card' and i.get('p'):
                tar[i['p']] = 1; jug[i['p']] = 1
            elif i['t'] == 'substitution':
                for k in ('p', 'in', 'out', 'pin', 'pout'):
                    if i.get(k):
                        jug[i[k]] = 1
        n = {'cumplió': 0, 'falló': 0, 'sin': 0}
        for r in filas:
            if r['jornada'] != jornada or r['partido'] != partido or not r['mercado'].startswith('jugador:'):
                continue
            m = r['mercado'].split(':')[1]
            if m not in ('anota', 'asiste', 'anota_o_asiste', 'tarjeta'):
                r['resultado'] = ''  # sin datos para calificar
                n['sin'] += 1
                continue
            r['resultado'] = ''
            nom = r['jugador']
            g, a, t = casar_estricto(nom, gol), casar_estricto(nom, asi), casar_estricto(nom, tar)
            j = casar_estricto(nom, jug)
            ok = {'anota': g, 'asiste': a, 'anota_o_asiste': g or a, 'tarjeta': t}[m]
            if ok:
                res = 'cumplió'
            elif j:
                res = 'falló'
            else:
                res = ''
            r['resultado'] = res
            n[res or 'sin'] = n.get(res or 'sin', 0) + 1
            if res:
                r['nota'] = (r['nota'] + ' · ' if r['nota'] else '') + 'por incidentes de Sofascore (sin estadística por jugador)'
        print(partido, n)
    f = open(rc, 'w', encoding='utf-8-sig', newline='')
    w = csv.DictWriter(f, fieldnames=campos, delimiter=';'); w.writeheader(); w.writerows(filas); f.close()


if __name__ == '__main__':
    main(*sys.argv[1:])
