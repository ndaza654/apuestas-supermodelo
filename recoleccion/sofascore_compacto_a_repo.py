# -*- coding: utf-8 -*-
"""Convierte el resultado COMPACTO del navegador (equipo + jugadores ya reducidos en la pestaña de Sofascore; ver README «Resultados compactos»)
en `resultados/resultados_por_partido.json`, `jugadores_resultado.txt` y `control_jugadores.txt` de la jornada.

    python3 recoleccion/sofascore_compacto_a_repo.py jornadas/AAAA-MM-DD <compacto.json>
Cada partido: g,g1,sh,sot,c,f,off,ti,gk,sv (+ sufijo 1 = 1T), y/y1 (puntos Betano), am/am1 y, si hay tabla de jugadores, P = filas
[lado,jugador,min,remates,al_arco,goles,asist,faltas,faltas_rec,entradas,atajadas,amarillas,rojas]. `sinst`=1: Sofascore sin estadísticas de equipo."""
import json, os, sys

def main(base, crudo):
    R = json.load(open(crudo, encoding='utf8'))
    nombres = {}
    for p in os.listdir(os.path.join(base, 'betano')):
        m = json.load(open(os.path.join(base, 'betano', p), encoding='utf8'))['meta']
        nombres[p[:-5]] = f"{m['local']} - {m['visitante']}"
    out, txt, ctrl = {}, [], []
    for k, v in R.items():
        nom = nombres.get(k, k)
        r = {'fuente': 'Sofascore /event/<id> + /statistics + /lineups + /incidents (navegador integrado; reducido en la pestaña)'}
        P = v.pop('P', None)
        sinst = v.pop('sinst', None)
        r.update(v)
        if sinst:
            r['sin_estadisticas_equipo'] = 'Sofascore no publica estadísticas de equipo de este partido (solo marcador, tarjetas y jugadores de incidentes/alineaciones)'
        out[nom] = r
        if P is not None:
            txt.append(f'#{nom}')
            tot = {'h': [0, 0], 'a': [0, 0]}
            for row in P:
                txt.append('|'.join(str(x) for x in row))
                tot[row[0]][0] += row[3]; tot[row[0]][1] += row[4]
            for lado, j in (('h', 0), ('a', 1)):
                a, b = r.get('sh', ['?', '?'])[j], r.get('sot', ['?', '?'])[j]
                ctrl.append(f"{nom} [{lado}] remates jug {tot[lado][0]} vs equipo {a} {'OK' if tot[lado][0] == a else 'DIFIERE'} · al arco jug {tot[lado][1]} vs equipo {b} {'OK' if tot[lado][1] == b else 'DIFIERE'}")
    d = os.path.join(base, 'resultados'); os.makedirs(d, exist_ok=True)
    json.dump(out, open(os.path.join(d, 'resultados_por_partido.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    head = '# Sofascore /api/v1 lineups + incidents (solo quienes jugaron; solo partidos con líneas de jugador). entradas = tackles totales; atajadas = saves; faltas recibidas = wasFouled.\n'
    open(os.path.join(d, 'jugadores_resultado.txt'), 'w', encoding='utf8').write(head + '\n'.join(txt) + '\n')
    open(os.path.join(d, 'control_jugadores.txt'), 'w', encoding='utf8').write('\n'.join(ctrl) + '\n')
    print(len(out), 'partidos;', sum(1 for c in ctrl if 'DIFIERE' in c), 'controles que difieren de', len(ctrl))

if __name__ == '__main__':
    main(*sys.argv[1:3])
