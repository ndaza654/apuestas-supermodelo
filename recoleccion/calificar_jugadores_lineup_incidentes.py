# -*- coding: utf-8 -*-
"""Califica líneas de JUGADOR de partidos sin tabla de estadísticas por jugador, con la alineación + los incidentes del partido (Sofascore o Flashscore).

    python3 recoleccion/calificar_jugadores_lineup_incidentes.py <crudo.json> ["AAAA-MM-DD|partido"] ...

crudo.json = {"AAAA-MM-DD|<partido como en lineas.csv>": {"lu": {"h": [[nombre, es_suplente, minutos]], "a": [...]},
              "inc": [[tipo, clase, minuto, local, jugador, asistente, entra, sale]]}}
Qué califica: jugador:anota, asiste, anota_o_asiste y tarjeta. Remates, tiros al arco, faltas, entradas y atajadas NO se pueden (no hay estadística): quedan en blanco.
  · cumplió: figura en un gol (autor o asistente) o tarjeta según el mercado.
  · falló: jugó (figura en la alineación con minutos > 0 o en un incidente: gol, tarjeta, cambio) y no hizo lo que pide la línea.
  · nula: figura en la alineación con 0 minutos (banca que no entró): Betano anula la apuesta.
  · en blanco: nombre que no casa con nadie, o partido sin alineación y jugador sin incidentes (no se sabe si jugó). Se declara; no se inventa.
Los autogoles no cuentan como gol del jugador. Sin asistente en la fuente, las líneas «asiste / anota_o_asiste» que dependen de ello pueden salir «falló» sin serlo: por eso si
el crudo no trae NINGÚN asistente en el partido (alineación y goles sin campo asistente), esas dos líneas quedan en blanco salvo que el jugador haya marcado."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calificar_anota_incidentes import casar_estricto
from calificar_jugadores import norm


def laxo(nombre, dic):
    """Casa por APELLIDO (último trozo del nombre de Betano) con la alineación: igual, o parecido ≥ 0,85 en trozos de ≥ 5 letras (Zhelizko/Zhelyzko). Si Betano trae nombre de pila
    de ≥ 3 letras y el candidato no comparte sus 3 primeras letras (Elohim/Moise Kaboré) no se acepta. Devuelve (candidato, dudoso): dudoso = casó el apellido pero no el nombre."""
    from difflib import SequenceMatcher
    tk = [x for x in norm(nombre) if len(x) >= 2]
    if not tk:
        return None, False
    ap, pila = tk[-1], (tk[0] if len(tk) > 1 and len(tk[0]) >= 3 else None)
    mejor, sc = None, 0
    for c in dic:
        ct = norm(c)
        for y in ct:
            v = 2 if y == ap else 1 if (len(ap) >= 5 and len(y) >= 5 and SequenceMatcher(None, ap, y).ratio() >= 0.85) else 0
            if v > sc:
                mejor, sc = c, v
    if not mejor:
        return None, False
    if pila and not any(y[:3] == pila[:3] for y in norm(mejor)) and not any(x == pila for x in norm(mejor)):
        return mejor, True
    return mejor, False


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(crudo, *claves):
    D = json.load(open(crudo, encoding='utf8'))
    rc = os.path.join(RAIZ, 'registro', 'lineas.csv')
    f = open(rc, encoding='utf-8-sig', newline=''); rd = csv.DictReader(f, delimiter=';')
    campos, filas = rd.fieldnames, list(rd); f.close()
    for k, v in D.items():
        if claves and k not in claves:
            continue
        jornada, partido = k.split('|', 1)
        gol, asi, tar, jug, cero = {}, {}, {}, {}, {}
        hay_as = False
        for t, c, mn, loc, p, a, ent, sal in v.get('inc', []):
            if t == 'goal' and p and c != 'ownGoal':
                gol[p] = 1; jug[p] = 1
                if a:
                    asi[a] = 1; jug[a] = 1; hay_as = True
            elif t == 'card' and p:
                tar[p] = 1; jug[p] = 1
            elif t == 'substitution':
                for x in (ent, sal):
                    if x:
                        jug[x] = 1
        lu = v.get('lu') or {}
        hay_lu = bool(lu.get('h')) and bool(lu.get('a'))
        for lado in ('h', 'a'):
            for nom, sup, mins in lu.get(lado, []):
                if mins and mins > 0:
                    jug[nom] = 1
                else:
                    cero[nom] = 1
        n = {'cumplió': 0, 'falló': 0, 'nula': 0, 'sin': 0}; fuera, dudosos = set(), set()
        todos = {**cero, **jug}
        for r in filas:
            if r['jornada'] != jornada or r['partido'] != partido or not r['mercado'].startswith('jugador:'):
                continue
            m = r['mercado'].split(':')[1]
            if m not in ('anota', 'asiste', 'anota_o_asiste', 'tarjeta'):
                continue                                  # sin estadística: se deja como esté (en blanco)
            nom = r['jugador']
            g, a, t = casar_estricto(nom, gol), casar_estricto(nom, asi), casar_estricto(nom, tar)
            j = casar_estricto(nom, jug)
            ok = {'anota': g, 'asiste': a, 'anota_o_asiste': g or a, 'tarjeta': t}[m]
            if ok:
                res = 'cumplió'
            elif m in ('asiste', 'anota_o_asiste') and not hay_as:
                res = ''                                  # la fuente no trae asistentes: no se sabe
            elif j:
                res = 'falló'
            elif hay_lu and casar_estricto(nom, cero):
                res = 'nula'
            elif hay_lu and laxo(nom, todos)[0]:
                c, dud = laxo(nom, todos)
                res = '' if dud else ('falló' if c in jug else 'nula')   # casa por apellido con alguien de la convocatoria (si el nombre de pila no cuadra, queda en blanco)
                dudosos.add(nom + ' ~ ' + c + (' (nombre de pila distinto: en blanco)' if dud else ''))
            elif hay_lu:
                res = 'nula'                              # ni en la alineación ni en los incidentes: no estuvo en la convocatoria (o jugó con otro nombre)
                fuera.add(nom)
            else:
                res = ''
            r['resultado'] = res
            if res:
                r['nota'] = (r['nota'] + ' · ' if r['nota'] else '') + 'por alineación e incidentes (sin estadística por jugador)'
            n[res or 'sin'] += 1
        print('  fuera de la convocatoria (nula):', sorted(fuera)); print('  sin casar (en blanco):', sorted(dudosos))
        print(k, n, '(alineación)' if hay_lu else '(sin alineación)', '(con asistentes)' if hay_as else '(sin asistentes)')
    f = open(rc, 'w', encoding='utf-8-sig', newline='')
    w = csv.DictWriter(f, fieldnames=campos, delimiter=';'); w.writeheader(); w.writerows(filas); f.close()


if __name__ == '__main__':
    main(*sys.argv[1:])
