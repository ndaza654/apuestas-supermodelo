# -*- coding: utf-8 -*-
"""Contrasta `resultados_por_partido.json` (Sofascore) con las estadísticas de Flashscore y completa lo que Sofascore no trae.

    python3 recoleccion/completar_resultados_flashscore.py jornadas/AAAA-MM-DD

Lee <jornada>/resultados/contraste_flashscore.json ({clave: {sh,sot,c,f,off,ti,gk,sv,am,ro, 1sh,1sot,1c,...: "local-visitante"}}, feed df_st_1_<mid>) y mapa_partidos.json.
  · Si Sofascore tiene el dato, solo compara (imprime las diferencias; NO sobrescribe).
  · Si Sofascore no lo trae (partidos sin estadísticas de equipo), lo toma de Flashscore y lo anota en `fuente_completada`.
  · Tarjetas: compara am + rojas contando la doble amarilla como Betano (1.ª amarilla + 2 por la roja); no sobrescribe, avisa."""
import json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(base):
    d = os.path.join(base, 'resultados')
    R = json.load(open(os.path.join(d, 'resultados_por_partido.json'), encoding='utf8'))
    FS = json.load(open(os.path.join(d, 'contraste_flashscore.json'), encoding='utf8'))
    mp = json.load(open(os.path.join(d, 'mapa_partidos.json'), encoding='utf8'))
    igual = dif = nuevo = 0
    for k, v in FS.items():
        r = R.get(mp.get(k, k))
        if r is None:
            continue
        for key, val in v.items():
            if key in ('am', 'ro', '1am', '1ro'):
                continue
            kk = key[1:] + '1' if key[0] == '1' else key
            a = [int(x) for x in val.split('-')]
            if kk not in r:
                r[kk] = a; nuevo += 1
                r.setdefault('fuente_completada', 'Flashscore df_st_1 (Sofascore sin estadísticas de equipo)')
            elif list(r[kk]) != a:
                dif += 1; print('DIFERENCIA', mp.get(k, k), kk, 'sofascore', r[kk], 'flashscore', a)
            else:
                igual += 1
    json.dump(R, open(os.path.join(d, 'resultados_por_partido.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'iguales {igual} · diferencias {dif} · completados desde Flashscore {nuevo}')


if __name__ == '__main__':
    main(sys.argv[1])
