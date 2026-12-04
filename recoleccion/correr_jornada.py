# -*- coding: utf-8 -*-
"""Etapa de ANÁLISIS de una jornada (corre sin navegador, por ejemplo en la nube): usa solo lo ya recolectado y guardado en el repo.

    python3 recoleccion/correr_jornada.py jornadas/2026-11-13

Lee      jornadas/<día>/betano/*.json  (+ flashscore/*.json, notas/*.json si existen)
Escribe  entradas/ (armadas), fichas/ (por mercado), informes/ (modelo SM-1.2 de cada partido apto o en reserva), ranking.md y ranking.json,
         registro/lineas.csv, analisis.json + sugerencias.json + informe_final.md (recoleccion/analisis_jornada.py: sugerencias con las reglas
         de la auditoría) e informe.html (informe interactivo de la jornada; ver recoleccion/informe_html.py).
Si falta lo recolectado lo dice y termina; NO inventa datos.
"""
import os, sys, json, glob, shutil, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import armar_entrada as A, ficha as FI, puntuar as PU, registrar_jornada as RJ, informe_html as IH, analisis_jornada as AJ, goleadores as GO


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    base = argv[0]
    betanos = sorted(glob.glob(os.path.join(base, 'betano', '*.json')))
    if not betanos:
        print(f'Sin datos recolectados: no hay {base}/betano/*.json. La etapa 1 (recolección) no dejó nada; no hay nada que analizar.')
        return 2
    A.main([base])
    ent = os.path.join(base, 'entradas')
    n, mn, k = FI.fijar_muestra(FI.muestra_de(ent))                  # jornada recogida con 7 partidos -> «muestra de 7», cumple 5 de 7
    print(f'Muestra de la jornada: {n} partidos por equipo; cumple = {k} de {n} (n mínimo {mn})')
    PU.main([ent, base])                                              # ranking.json / ranking.md en la carpeta de la jornada
    R = json.load(open(os.path.join(base, 'ranking.json'), encoding='utf8'))
    orden = {r['partido']: r['estado'] for r in R}
    os.makedirs(os.path.join(base, 'fichas'), exist_ok=True)
    os.makedirs(os.path.join(base, 'informes'), exist_ok=True)
    for p in sorted(glob.glob(os.path.join(ent, '*.json'))):
        k = os.path.basename(p)[:-5]
        e = json.load(open(p, encoding='utf8'))
        nombre = f"{e['local']} - {e['visitante']}"
        FI.main(['ficha', p, os.path.join(base, 'fichas')])
        bet = e.get('betano') or {}
        # desde el 18-nov-2026 el modelo también corre en partidos «no aptos» para el ranking si Betano ofrece goles, resultado o ambos marcan
        # (p. ej. Copa del Rey: solo goles, 1X2 y BTTS): el usuario analiza esos mercados en todos los partidos
        marcador = any(l.get('mercado') == 'goles' for l in bet.get('lineas', [])) or any(u.get('mercado') in ('resultado', 'ambos') for u in bet.get('unicos', []))
        if orden.get(nombre) in ('apto', 'reserva') or marcador:
            r = subprocess.run([sys.executable, '-m', 'supermodelo', os.path.abspath(p)], cwd=RAIZ, capture_output=True, text=True)
            for suf in ('_informe.md', '_informe.html', '_resultado.json'):
                o = os.path.join(ent, k + suf)
                if os.path.exists(o):
                    shutil.move(o, os.path.join(base, 'informes', k + suf))
            print(f"{k:34s} modelo {'OK' if r.returncode == 0 else 'ERROR: ' + r.stderr[-200:]}")
        else:
            print(f"{k:34s} {orden.get(nombre)}: sin informe del modelo (ver ranking.md)")
    if os.path.exists(os.path.join(base, 'flashscore', 'goles_crudo.json')):
        GO.main(base)                                                 # historial de goleadores/goleadoras (incidentes de Flashscore) -> goleadores/<clave>.md|json
    n, prev = RJ.registrar(base)                                     # registro/lineas.csv: todas las líneas, ficha + modelo
    print(f'registro/lineas.csv: {n} líneas de esta jornada (+{prev} de otras)')
    try:                                                              # contexto por partido y por mercado + cuotas que se movieron (los lee el dashboard; va ANTES del análisis para que su tabla y árbitro entren en informe_final.md)
        import contexto_mercado as CM, cambios_cuotas as CC
        CM.main([base])
        if os.path.isdir(os.path.join(base, 'betano_previo')):
            CC.main([base])
    except Exception as e:
        print('contexto/cambios no generados:', e)
    try:                                                              # cuota de Betano de cada predicción del guion (banda: polvo de leche / justa / aceptable / vale revisar)
        import cuotas_guion as CG
        CG.hacer([base])
    except Exception as e:
        print('cuotas_guion no generado:', e)
    try:
        AJ.main([base])                                               # sugerencias con las reglas de la auditoría -> analisis.json, sugerencias.json, informe_final.md
    except Exception as e:                                            # el análisis no debe tumbar el registro ni el informe
        print('analisis.json no generado:', e)
    try:
        IH.main([base])                                               # informe.html interactivo (filtros, gráficos, cupón); se puede regenerar siempre
    except SystemExit as e:
        print('informe.html no generado:', e)
    try:                                                              # GitHub rechaza archivos de más de 100 MB: avisar antes de llegar
        mb = os.path.getsize(os.path.join(RAIZ, 'registro', 'lineas.csv')) / 1e6
        if mb > 85:
            print(f'⚠ registro/lineas.csv pesa {mb:.0f} MB (límite de GitHub: 100). Archivar jornadas cerradas: python3 recoleccion/lineas_io.py archivar AAAA-MM-DD (ver CLAUDE.md «Tamaño del repo»).')
    except Exception:
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
