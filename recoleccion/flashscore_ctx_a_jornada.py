# -*- coding: utf-8 -*-
"""Guarda en `jornadas/<j>/flashscore/<clave>.json` el contexto de Flashscore (flashscore_extraer.js) de los partidos de una jornada.

    python3 recoleccion/flashscore_ctx_a_jornada.py <crudo.json> jornadas/AAAA-MM-DD

crudo.json = {"<mid>": {"meta": [mid, local, visitante, liga], "ctx": {…salida de extraerFlashscore…}}}
La clave del partido sale de cruzar los nombres de Flashscore con los archivos de `betano/` de la jornada (primeras 4 letras de cada palabra, misma categoría Sub-19).
Con esto `armar_entrada.fusionar_sofascore` rellena los partidos sin estadísticas de Sofascore (misma fecha y marcador) y contrasta el resto: Sofascore sigue siendo la principal."""
import glob, json, os, re, sys, unicodedata


def toks(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return {t[:4] for t in re.split(r'\W+', s) if len(t) >= 3 and t not in ('u19', 'sub', 'club', 'real', 'fc', 'sc', 'sk', 'fk', 'cf', 'ac', 'as', 'rcd', 'the')}


def main(crudo, base):
    D = json.load(open(crudo, encoding='utf8'))
    claves = [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(base, 'betano', '*.json')))]
    os.makedirs(os.path.join(base, 'flashscore'), exist_ok=True)
    usados = {}
    for mid, v in D.items():
        _, loc, vis, liga = v['meta']
        sub = 'u19' in loc.lower()
        L, V = toks(loc), toks(vis)
        mejor, sc = None, 0
        for k in claves:
            if ('sub-19' in k) != sub:
                continue
            kt = toks(k.replace('-', ' '))
            s = len(L & kt) + len(V & kt)
            if L & kt and V & kt and s > sc:
                mejor, sc = k, s
        if not mejor:
            print('SIN CLAVE:', mid, loc, '-', vis, liga); continue
        usados[mid] = mejor
        c = v['ctx']
        json.dump(c, open(os.path.join(base, 'flashscore', mejor + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        n = lambda l: sum(1 for p in c['forma'][l] if len(p.get('stats') or {}) > 3)
        print(f"{mejor}: {loc} - {vis} · forma {len(c['forma']['local'])}/{len(c['forma']['visitante'])} con estadísticas {n('local')}/{n('visitante')} · directos {len(c['h2h'])} · árbitro {c.get('arbitro')}")


if __name__ == '__main__':
    main(*sys.argv[1:3])
