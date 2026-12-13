#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoría de filtros (12-dic-2026, pedido del usuario): vuelve a medir el ranking de filtros de «Mi estrategia» con los datos nuevos.
Stake plano de 1 unidad por línea que pasa el filtro; ROI = ganancia / apuestas; IC95 por remuestreo de PARTIDOS (las líneas de un partido caen juntas).
Periodos: «muestra» (≤ 5-dic: con la que se diseñó el filtro v1), «6–7 dic» y «después» (desde el 8-dic: datos que el ranking original no vio).
Uso: python3 recoleccion/auditoria_filtros.py [AAAA-MM-DD último día calificado] [AAAA-MM-DD corte «antes»]
Escribe registro/auditoria_filtros.json. Es en la muestra: un filtro escogido entre cientos mirando el pasado no prueba ventaja futura (regresión a la media)."""
import csv, json, os, re, sys, math, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineas_io as LI
import lineas_jugables as LJ

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HASTA = sys.argv[1] if len(sys.argv) > 1 else '2026-12-12'
CORTE = sys.argv[2] if len(sys.argv) > 2 else '2026-12-07'     # «antes» = jornada ≤ CORTE; «después» = CORTE < jornada ≤ HASTA
V1_CONGELADO = '2026-12-05'
RES = {'cumplió', 'falló', 'media ganada', 'media perdida'}
rg = re.compile(r'\s*(\d+)\s*de\s*(\d+)')


def fl(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def cargar():
    rows = [r for r in csv.DictReader(LI.abrir(), delimiter=';')]
    rows = LJ.filtrar_filas(rows)
    rows = [r for r in rows if r['resultado'] in RES and r['jornada'] <= HASTA]
    n = len(rows)
    D = dict(jor=np.empty(n, 'U10'), part=np.empty(n, 'U120'), cu=np.full(n, np.nan), li=np.full(n, np.nan), co=np.full(n, np.nan),
             cl=np.full(n, -1), nl=np.full(n, -1), cv=np.full(n, -1), nv=np.full(n, -1), ju=np.zeros(n, bool), ti=np.full(n, np.nan),
             mk=np.empty(n, 'U24'), lado=np.empty(n, 'U8'), pl=np.zeros(n), ph=np.zeros(n, bool), pm=np.full(n, np.nan), amb=np.empty(n, 'U12'),
             jug=np.empty(n, 'U60'))
    for i, r in enumerate(rows):
        D['jor'][i] = r['jornada']; D['part'][i] = r['partido']; D['cu'][i] = fl(r['cuota']); D['li'][i] = fl(r['linea']); D['co'][i] = fl(r['colchon'])
        a = rg.match(r['reg_local'] or ''); b = rg.match(r['reg_visitante'] or '')
        if a: D['cl'][i], D['nl'][i] = int(a.group(1)), int(a.group(2))
        if b: D['cv'][i], D['nv'][i] = int(b.group(1)), int(b.group(2))
        D['ju'][i] = bool(r['jugador']); D['ti'][i] = fl(r['titular']); D['lado'][i] = r['lado']; D['amb'][i] = r['ambito']; D['jug'][i] = r['jugador']
        m = r['mercado']; D['mk'][i] = ('J:' + m.split(':')[-1]) if r['jugador'] else m
        c = D['cu'][i]; x = r['resultado']
        D['pl'][i] = {'cumplió': c - 1, 'falló': -1.0, 'media ganada': (c - 1) / 2, 'media perdida': -0.5}[x]
        D['ph'][i] = x in ('cumplió', 'media ganada')
        D['pm'][i] = fl(r['p_modelo'])
    D['pid'] = np.unique(np.char.add(np.char.add(D['jor'], '|'), D['part']), return_inverse=True)[1]
    return D


def need(K, n):
    return np.ceil(K * n / 10 - 1e-9)


def mascara(D, cmin=1.8, cmax=2.0, K=7, minN=7, col=10, who='ambos', tipo='todo', lado='', mks=None, tit=True):
    """col = None → no se aplica colchón. Equipo: ambos equipos ≥ K de 10 (n ≥ minN); jugador: él ≥ K de 10 y titular ≥ 0,7 (como el dashboard)."""
    cu = D['cu']; ok = (cu >= cmin - 1e-9) & (cu <= cmax + 1e-9)
    ju = D['ju']
    ln, nn = D['cl'], D['nl']
    jug_ok = (nn >= minN) & (ln >= need(K, nn))
    if tit: jug_ok &= (D['ti'] >= 0.7)
    a = (D['nl'] >= minN) & (D['cl'] >= need(K, D['nl'])); b = (D['nv'] >= minN) & (D['cv'] >= need(K, D['nv']))
    eq_ok = (a & b) if who == 'ambos' else (a | b)
    if col is not None:
        cp = D['co'] / np.maximum(D['li'], 1) * 100
        eq_ok &= np.nan_to_num(cp, nan=-1e9) >= col
    cum = np.where(ju, jug_ok, eq_ok)
    ok &= cum
    if tipo == 'equipo': ok &= ~ju
    elif tipo == 'jugador': ok &= ju
    if lado: ok &= (D['lado'] == lado)
    if mks: ok &= np.isin(D['mk'], list(mks))
    return ok


def stats(D, m, boot=0, rng=None):
    n = int(m.sum())
    if n == 0: return dict(n=0, hit=None, imp=None, roi=None, ic=None, p=0)
    pl = D['pl'][m]; hit = D['ph'][m].mean(); imp = (1 / D['cu'][m]).mean()
    out = dict(n=n, hit=float(hit), imp=float(imp), roi=float(pl.mean()), ic=None, p=int(len(np.unique(D['pid'][m]))))
    if boot:
        pid = D['pid'][m]; u, inv = np.unique(pid, return_inverse=True)
        s = np.bincount(inv, weights=pl); c = np.bincount(inv).astype(float); k = len(u)
        idx = rng.integers(0, k, size=(boot, k)); R = s[idx].sum(1) / c[idx].sum(1)
        out['ic'] = [float(np.percentile(R, 2.5)), float(np.percentile(R, 97.5))]
    return out


def pct(x, d=1, s=False):
    return '—' if x is None else (f'{100 * x:+.{d}f} %' if s else f'{100 * x:.{d}f} %')


def main():
    D = cargar(); rng = np.random.default_rng(11)
    jor = D['jor']
    A = jor <= CORTE; B = (jor > CORTE) & (jor <= HASTA)
    M = jor <= V1_CONGELADO; F = (jor > V1_CONGELADO) & (jor <= HASTA); M67 = (jor > V1_CONGELADO) & (jor <= CORTE)
    print('filas calificadas', len(jor), '| antes', A.sum(), '| después', B.sum())

    def ficha(nombre, **kw):
        m = mascara(D, **kw)
        return dict(nombre=nombre, params={k: v for k, v in kw.items() if k != 'mks' or v},
                    todo=stats(D, m & (jor <= HASTA), 1500, rng), antes=stats(D, m & A, 1500, rng), despues=stats(D, m & B, 1500, rng),
                    muestra=stats(D, m & M), s67=stats(D, m & M67), fwd=stats(D, m & F, 1500, rng))

    # 1) Filtros con nombre del dashboard
    nombrados = [
        ('Prueba v1 (1,80–2,00 · ≥7 de 10 · colchón ≥10 % · todo)', dict(cmin=1.8, cmax=2.0, K=7, col=10)),
        ('Prueba v1 solo equipo', dict(cmin=1.8, cmax=2.0, K=7, col=10, tipo='equipo')),
        ('Prueba v1 solo jugadores', dict(cmin=1.8, cmax=2.0, K=7, col=10, tipo='jugador')),
        ('Tu estrategia (1,40–2,20 · ≥7 · colchón>0)', dict(cmin=1.4, cmax=2.2, K=7, col=0)),
        ('Estricta (1,50–2,20 · ≥8 · colchón ≥10 %)', dict(cmin=1.5, cmax=2.2, K=8, col=10)),
        ('Solo regularidad (1,40–2,20 · ≥7)', dict(cmin=1.4, cmax=2.2, K=7, col=None)),
        ('Colchón sin regularidad (K=5, alguno)', dict(cmin=1.4, cmax=2.2, K=5, col=10, who='alguno')),
        ('Protección (1,20–1,50 · ≥8 · colchón>0)', dict(cmin=1.2, cmax=1.5, K=8, col=0)),
        ('Sin filtro 1,80–2,00 (base)', dict(cmin=1.8, cmax=2.0, K=0, col=None, minN=0, tit=False)),
    ]
    res_nom = [ficha(n, **kw) for n, kw in nombrados]

    # 2) Cuadrícula de filtros: ranking por ROI «antes» (n ≥ 120) y qué hicieron «después»
    bandas = [(1.2, 1.4), (1.4, 1.5), (1.5, 1.7), (1.7, 1.8), (1.8, 2.0), (2.0, 2.2), (1.4, 2.2), (1.5, 2.2), (1.8, 2.2), (1.7, 2.0)]
    grid = []
    for (c0, c1), K, col, tipo, lado, who in itertools.product(bandas, (7, 8, 9), (None, 0, 10, 20), ('todo', 'equipo', 'jugador'), ('', 'Más', 'Menos'), ('ambos',)):
        if tipo == 'jugador' and col is not None: continue          # el colchón no se aplica a jugadores
        m = mascara(D, cmin=c0, cmax=c1, K=K, col=col, tipo=tipo, lado=lado, who=who)
        sa = m & A
        if sa.sum() < 120: continue
        sb = m & B
        grid.append(dict(c=[c0, c1], K=K, col=col, tipo=tipo, lado=lado,
                         antes=stats(D, sa), despues=stats(D, sb, 1000, rng) if sb.sum() else stats(D, sb)))
    grid.sort(key=lambda g: -g['antes']['roi'])
    print('configuraciones con n_antes ≥ 120:', len(grid))
    top = grid[:25]
    # regresión a la media: de las 25 mejores «antes», cuántas siguen en positivo y ROI medio ponderado después
    def agg(lst, k):
        n = sum(g[k]['n'] for g in lst);
        return (n, sum(g[k]['roi'] * g[k]['n'] for g in lst if g[k]['n']) / n) if n else (0, None)

    # 3) Mercado × lado dentro de Prueba v1-ancha (1,40–2,20 · ≥7 · colchón>0) y dentro de v1 estricta
    def por_mercado(nombre, **kw):
        base = mascara(D, **kw); out = []
        for mk in sorted(set(D['mk'][base])):
            for lado in ('Más', 'Menos'):
                m = base & (D['mk'] == mk) & (D['lado'] == lado)
                if (m & A).sum() + (m & B).sum() < 30: continue
                out.append(dict(mk=mk, lado=lado, antes=stats(D, m & A), despues=stats(D, m & B, 800, rng), todo=stats(D, m & (jor <= HASTA))))
        return dict(nombre=nombre, filas=sorted(out, key=lambda z: -(z['despues']['n'] or 0)))
    pm_v1 = por_mercado('v1', cmin=1.8, cmax=2.0, K=7, col=10)
    pm_ancha = por_mercado('Tu estrategia', cmin=1.4, cmax=2.2, K=7, col=0)

    # 4) Filtros nuevos: rebanadas mercado × lado × banda de cuota × K (n_antes ≥ 40, n_después ≥ 40) con ROI > 0 en los dos periodos
    cand = []
    for mk in sorted(set(D['mk'])):
        for lado in ('Más', 'Menos'):
            for (c0, c1) in ((1.4, 1.6), (1.5, 1.8), (1.6, 1.8), (1.8, 2.0), (1.8, 2.2), (2.0, 2.5)):
                for K, col in ((7, None), (8, None), (7, 10)):
                    m = mascara(D, cmin=c0, cmax=c1, K=K, col=col, lado=lado, mks=[mk])
                    na, nb = (m & A).sum(), (m & B).sum()
                    if na < 30 or nb < 30: continue
                    sa, sb = stats(D, m & A), stats(D, m & B, 800, rng)
                    cand.append(dict(mk=mk, lado=lado, c=[c0, c1], K=K, col=col, antes=sa, despues=sb))
    cons = [c for c in cand if c['antes']['roi'] > 0 and c['despues']['roi'] > 0]
    cons.sort(key=lambda c: -c['despues']['roi'])
    subio = sorted([c for c in cand if c['despues']['roi'] - c['antes']['roi'] > 0.10], key=lambda c: -(c['despues']['roi'] - c['antes']['roi']))
    cayo = sorted([c for c in cand if c['antes']['roi'] > 0.0 and c['despues']['roi'] < -0.05], key=lambda c: c['despues']['roi'] - c['antes']['roi'])

    # 5) Prueba v1 por día después del 5-dic
    v1 = mascara(D, cmin=1.8, cmax=2.0, K=7, col=10)
    dias = []
    for j in sorted(set(jor[(jor > V1_CONGELADO)])):
        dj = stats(D, v1 & (jor == j)); dj['jornada'] = j; dias.append(dj)

    out = dict(hasta=HASTA, corte=CORTE, nombrados=res_nom, grid_n=len(grid), top=top, top_regresion=dict(
        n_antes=agg(top, 'antes'), n_despues=agg(top, 'despues'), positivos_despues=sum(1 for g in top if g['despues']['roi'] and g['despues']['roi'] > 0)),
        grid_global=dict(antes=agg(grid, 'antes'), despues=agg(grid, 'despues'), positivos_despues=sum(1 for g in grid if g['despues']['roi'] and g['despues']['roi'] > 0), n=len(grid)),
        por_mercado_v1=pm_v1, por_mercado_ancha=pm_ancha, consistentes=cons[:20], subieron=subio[:15], cayeron=cayo[:15], rebanadas=cand, dias_v1=dias)
    json.dump(out, open(os.path.join(RAIZ, 'registro', 'auditoria_filtros.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
    print('listo')


if __name__ == '__main__':
    main()
