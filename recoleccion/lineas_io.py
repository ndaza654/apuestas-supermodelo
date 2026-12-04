# -*- coding: utf-8 -*-
"""Lectura común de las líneas: `registro/lineas.csv` (jornadas activas) + `registro/lineas_archivo/*.csv` (jornadas cerradas, congeladas).
GitHub rechaza archivos de más de 100 MB y lineas.csv llegó a 98 MB el 4-dic-2026 (≈ 3–10 MB por jornada). Las jornadas viejas se pasan al archivo con
`python3 recoleccion/lineas_io.py archivar AAAA-MM-DD` (mueve las filas con jornada ≤ esa fecha; el archivo queda en texto plano, bajo 100 MB).
Los scripts que miran TODO el historial (dashboard, calibraciones, aprendizaje, balances de varios días) leen con `abrir()`; los que califican o escriben
una jornada activa siguen usando solo `registro/lineas.csv` (no tocan lo archivado). Regla: archivar cuando lineas.csv pase de ~85 MB.
    LI.abrir()      → iterable de líneas de texto (encabezado una vez + archivo + activas) para csv.DictReader(..., delimiter=';')
    LI.filas()      → lista de dicts con todas las líneas"""
import csv, glob, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTIVA = os.path.join(RAIZ, 'registro', 'lineas.csv')
DIR_ARCH = os.path.join(RAIZ, 'registro', 'lineas_archivo')


def archivos_archivo():
    return sorted(glob.glob(os.path.join(DIR_ARCH, '*.csv')))


def abrir():
    with open(ACTIVA, encoding='utf-8-sig') as f:
        enc = f.readline()
        yield enc
        pend = [a for a in archivos_archivo()]
        for a in pend:
            with open(a, encoding='utf-8-sig') as g:
                g.readline()
                for ln in g:
                    yield ln
        for ln in f:
            yield ln


def filas():
    return list(csv.DictReader(abrir(), delimiter=';'))


def archivar(hasta):
    """Mueve de lineas.csv al archivo las filas con jornada <= `hasta` (texto de la jornada, p. ej. 2026-11-25)."""
    with open(ACTIVA, encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f, delimiter=';')
        enc = next(r)
        viejas, activas = [], []
        for row in r:
            (viejas if row[0] <= hasta else activas).append(row)
    if not viejas:
        print('nada que archivar')
        return
    os.makedirs(DIR_ARCH, exist_ok=True)
    primera, ultima = min(x[0] for x in viejas), max(x[0] for x in viejas)
    dst = os.path.join(DIR_ARCH, f'lineas_{primera}_a_{ultima}.csv')
    for ruta, rows in ((dst, viejas), (ACTIVA, activas)):
        with open(ruta, 'w', encoding='utf-8-sig', newline='') as g:
            w = csv.writer(g, delimiter=';', lineterminator='\n')
            w.writerow(enc)
            w.writerows(rows)
    print(f'archivadas {len(viejas)} filas ({primera} … {ultima}) en {os.path.relpath(dst, RAIZ)} ({os.path.getsize(dst)/1e6:.1f} MB); lineas.csv queda con {len(activas)} filas ({os.path.getsize(ACTIVA)/1e6:.1f} MB)')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'archivar':
        archivar(sys.argv[2])
    else:
        print(__doc__)
