# -*- coding: utf-8 -*-
"""Acorta la columna `nota` de registro/lineas.csv sin perder datos que use el pipeline.

GitHub rechaza archivos de más de 100 MB y lineas.csv llegó a 100,4 MB el 2-dic-2026. La nota de cada línea calificada traía
«valor real N (Sofascore /event/<id> + /statistics + /lineups + /incidents (leído 28-nov ~00:50 Bogotá, navegador integrado))»
repetida en decenas de miles de filas. Los lectores del repo solo usan `valor real <número>`; aquí la fuente se deja como
«Sofascore» / «Flashscore» con el día de lectura si lo traía. Idempotente.

    python3 recoleccion/compactar_lineas.py            # reescribe registro/lineas.csv (LF, con BOM como siempre)
"""
import csv, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, 'registro', 'lineas.csv')


def corta(fuente):
    f = fuente.strip()
    if re.fullmatch(r'(Sofascore|Flashscore)( \d+-\w+)?', f):      # ya compacta (idempotente)
        return f
    m = re.search(r'le[ií]do(?: el)? (\d+-\w+)', f)
    dia = (' ' + m.group(1)) if m else ''
    if f.startswith('Sofascore'):
        return 'Sofascore' + dia
    if f.startswith('Flashscore'):
        return 'Flashscore' + dia
    return f


def compacta(nota):
    out, i = '', 0
    for m in re.finditer(r'valor real \S+ \(', nota):
        if m.start() < i:
            continue
        j, prof = m.end(), 1
        while j < len(nota) and prof:
            prof += (nota[j] == '(') - (nota[j] == ')')
            j += 1
        if prof:                       # paréntesis sin cerrar: no se toca
            continue
        out += nota[i:m.end()] + corta(nota[m.end():j - 1]) + ')'
        i = j
    return out + nota[i:]


def main():
    with open(RUTA, encoding='utf-8-sig', newline='') as f:
        rd = csv.DictReader(f, delimiter=';')
        campos, filas = rd.fieldnames, list(rd)
    antes = os.path.getsize(RUTA)
    cambios = 0
    for r in filas:
        n = compacta(r['nota'])
        if n != r['nota']:
            r['nota'] = n
            cambios += 1
    with open(RUTA, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, campos, delimiter=';', lineterminator='\n')
        w.writeheader()
        w.writerows(filas)
    print(f'{cambios} notas acortadas; {antes / 1e6:.1f} MB -> {os.path.getsize(RUTA) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
