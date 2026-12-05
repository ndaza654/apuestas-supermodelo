#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Borrador de «guion» por partido, derivado SOLO de lo leído (analisis.json + notas + árbitro), para completar a mano lo que haga falta.

Uso: python3 recoleccion/guion_base.py jornadas/AAAA-MM-DD [HH:MM] [--sobrescribir]
  Escribe en notas/<clave>.json → "guion" (resumen, domina, ritmo, predicciones comprobables) ANTES del partido, con `escrito` y la fuente.
  No pisa un guion ya escrito a mano (sin --sobrescribir). Las predicciones salen de las líneas del partido con «cumple» (≥ 7 de 10 en ambos),
  cuota ≥ 1,35 (regla de cuotas del guion), sin alerta del modelo y sin segunda opinión histórica en contra; una por familia, máximo 3, de los tipos
  que `calificar_guion.py` sabe calificar (goles/córners/tarjetas del total, ambos marcan, no pierde).
  `domina` sale de las probabilidades 1X2 del modelo (diferencia ≥ 15 puntos) y `ritmo` de los goles esperados de la ficha (≥ 2,9 abierto; ≤ 2,5 cerrado; en medio no se declara).
Límite: es la lectura de los datos, no una opinión nueva; mide si la ficha acierta, no si hay ganancia.
"""
import os, sys, json, glob, unicodedata, re


def norm(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def clave_de(nombre, claves):
    h = norm(nombre).replace(' ', '')
    mejor = None
    for k in claves:
        kk = k.replace('-', '')
        if kk == h or h.startswith(kk[:12]) and kk.startswith(h[:12]):
            return k
    return mejor


def main(jor, hora, sobre):
    A = json.load(open(os.path.join(jor, 'analisis.json'), encoding='utf8'))
    notas = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(jor, 'notas', '*.json'))}
    cl = sorted(notas)
    por = {}
    for l in A['lineas_cumplen']:
        por.setdefault(l['partido'], []).append(l)
    n = 0
    for p in A['partidos']:
        nom = p['n']
        # la clave de notas sale de los jsons de betano (campo meta) cuando existe; si no, por nombre normalizado
        k = None
        for kk in cl:
            b = os.path.join(jor, 'betano', kk + '.json')
            if os.path.exists(b):
                m = json.load(open(b, encoding='utf8')).get('meta') or {}
                if f"{m.get('local')} - {m.get('visitante')}" == nom:
                    k = kk
                    break
        if not k:
            k = clave_de(nom, cl)
        if not k:
            print('sin clave para', nom)
            continue
        N = json.load(open(notas[k], encoding='utf8'))
        if N.get('guion') and not sobre:
            continue
        ls = [l for l in por.get(nom, []) if l['cuota'] >= 1.35 and not l.get('alerta') and '⚠' not in (l.get('real') or '') and l.get('hist_sem') != 'en contra' and l['p_rec'] >= 0.60]
        ls.sort(key=lambda l: -l['p_rec'])
        pred, fam = [], set()
        for l in ls:
            f, a, lado, ln = l['mercado'], l['ambito'], l['lado'], l.get('linea')
            t = None
            if f == 'goles' and a == 'total' and ln is not None:
                t = {'tipo': 'goles_mas' if lado == 'Más' else 'goles_menos', 'linea': float(ln), 'cuota': l['cuota']}
            elif f == 'corners' and a == 'total' and ln is not None:
                t = {'tipo': 'corners_mas' if lado == 'Más' else 'corners_menos', 'linea': float(ln), 'cuota': l['cuota']}
            elif f == 'tarjetas' and a == 'total' and ln is not None:
                t = {'tipo': 'tarjetas_mas_que' if lado == 'Más' else 'tarjetas_menos_que', 'linea': float(ln), 'cuota': l['cuota']}
            elif f == 'ambos':
                t = {'tipo': 'ambos_si' if lado == 'Sí' else 'ambos_no', 'cuota': l['cuota']}
            if t and f not in fam:
                fam.add(f)
                pred.append(t)
            if len(pred) == 3:
                break
        p1, p2 = p.get('p1') or 0, p.get('p2') or 0
        domina = 'local' if p1 - p2 >= 0.15 else ('visitante' if p2 - p1 >= 0.15 else 'parejo')
        gesp = [l['esperado'] for l in por.get(nom, []) if l['mercado'] == 'goles' and l['ambito'] == 'total' and l.get('esperado')]
        ritmo = None
        if gesp:
            g = sorted(gesp)[len(gesp) // 2]
            ritmo = 'abierto' if g >= 2.9 else ('cerrado' if g <= 2.5 else None)
        partes = [N.get('se_juega') or 'situación sin leer']
        if N.get('tabla'):
            partes.append(N['tabla'])
        partes.append(f"Modelo: local {p1:.0%} · empate {p.get('px', 0):.0%} · visitante {p2:.0%}" + (f"; goles esperados ≈ {sorted(gesp)[len(gesp)//2]:.1f}" if gesp else ''))
        if N.get('arbitro'):
            partes.append('Árbitro: ' + N['arbitro'])
        N['guion'] = {'resumen': ' · '.join(partes), 'domina': domina, **({'ritmo': ritmo} if ritmo else {}), 'predicciones': pred,
                      'escrito': f"{hora or ''} Bogotá, antes del partido; derivado de la ficha de 10 (Sofascore), cuotas Betano y notas del repo (guion_base.py); sin onces oficiales"}
        json.dump(N, open(notas[k], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        n += 1
    print(f'guion escrito en {n} partidos')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    main(a[0], a[1] if len(a) > 1 else '', '--sobrescribir' in sys.argv)
