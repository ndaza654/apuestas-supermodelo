#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prueba de humo del dashboard: construye el HTML con TODOS los datos del repo, abre CADA página (y cada partido) en un
navegador sin cabeza y falla si alguna muestra «No se pudo mostrar esta página» o lanza un error de JavaScript.
Existe porque una previa con formato viejo rompió «Pronósticos Flashscore» el 29-nov (`localeCompare` de undefined) y nadie lo vio
hasta abrir el link. Se corre en cada push (GitHub Actions) antes de publicar: si falla, el link se queda con la versión anterior.
Uso: python3 pruebas/test_paginas.py [salida.html]   (necesita: pip install playwright && playwright install chromium)"""
import os, sys, subprocess, tempfile
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'mando_prueba.html')
subprocess.run([sys.executable, os.path.join(RAIZ, 'dashboard', 'construir_v2.py'), html], check=True, stdout=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright

fallos, vistas = [], 0
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 420, 'height': 900})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + os.path.abspath(html))
    pg.wait_for_selector('#main')
    paginas = pg.evaluate('Object.keys(PAGES)')
    partidos = pg.evaluate('(typeof P!=="undefined"&&P.map)?P.map(p=>p.i):[]')

    def abrir(ruta):
        global vistas
        errs.clear()
        pg.evaluate(f'location.hash="{ruta}"')
        pg.wait_for_timeout(60)
        txt = pg.inner_text('#main')
        vistas += 1
        if 'No se pudo mostrar' in txt or errs:
            fallos.append((ruta, (txt[:160] if 'No se pudo mostrar' in txt else '') + ' | ' + ' ; '.join(errs)[:300]))

    for k in paginas:
        if k != 'partido':
            abrir('#/' + k)
    for i in partidos:
        abrir(f'#/partido/{i}')
    b.close()
print(f'{vistas} vistas abiertas ({len(paginas)} páginas, {len(partidos)} partidos)')
if fallos:
    for r, m in fallos[:20]:
        print('FALLA', r, m)
    sys.exit(1)
print('Todas las páginas se muestran sin errores')
