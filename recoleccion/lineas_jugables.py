# -*- coding: utf-8 -*-
"""Regla de líneas jugables (decisión del usuario, 8-dic-2026 10:59; vale para CUALQUIER chat, cuenta o sesión).

Solo salen líneas de EQUIPO/PARTIDO que el usuario juega de verdad:
  · «medias» (x,5: 2,5 · 8,5 · 10,5): siempre.
  · cuartos (x,25 / x,75: 5,75 · 2,75): NUNCA. Son hándicaps asiáticos (media ganada/perdida) casi iguales a la media vecina y confunden los balances.
  · enteras (x,0: 8 · 9 · 2): solo si Betano NO ofrece una media pegada (x−0,5 o x+0,5) en el mismo partido, mercado y ámbito; si la ofrece, la entera
    «se repite» con ella y se omite. Una entera sola puede quedar nula (devolución): se marca en la nota.
No toca las líneas de JUGADOR (1+, 2+, 3+ son escalones «al menos N», no líneas con devolución), ni ambos marcan / resultado (sin línea).
Constantes y reglas solo aquí; los lectores las llaman, no las copian.
"""


def _f(v):
    try:
        return float(str(v).replace(',', '.'))
    except (TypeError, ValueError):
        return None


def tipo(v):
    """'media' | 'entera' | 'cuarto' | None (sin línea)"""
    x = _f(v)
    if x is None:
        return None
    r = round(abs(x) % 1, 2)
    return 'media' if r == 0.5 else 'entera' if r == 0.0 else 'cuarto'


def _clave_vecinas(grupo):
    """grupo: iterable de líneas (valores) de un mismo partido+mercado+ámbito → conjunto de medias."""
    return {round(_f(v), 2) for v in grupo if tipo(v) == 'media'}


def jugable_en(v, medias):
    t = tipo(v)
    if t is None or t == 'media':
        return True
    if t == 'cuarto':
        return False
    x = round(_f(v), 2)
    return (round(x - 0.5, 2) not in medias) and (round(x + 0.5, 2) not in medias)


def filtrar_betano(lineas):
    """lineas: lista de dicts de betano.lineas ({mercado, ambito, linea, mas, menos}) de UN partido → solo las jugables."""
    grupos = {}
    for l in lineas:
        grupos.setdefault((l.get('mercado'), l.get('ambito')), []).append(l.get('linea'))
    med = {k: _clave_vecinas(v) for k, v in grupos.items()}
    return [l for l in lineas if jugable_en(l.get('linea'), med[(l.get('mercado'), l.get('ambito'))])]


def filtrar_filas(filas):
    """filas: dicts de registro/lineas.csv (todas las jornadas) → sin cuartos y sin enteras repetidas; jugadores y sin línea quedan igual."""
    grupos = {}
    for r in filas:
        if not (r.get('mercado') or '').startswith('jugador:') and tipo(r.get('linea')):
            grupos.setdefault((r['jornada'], r['partido'], r['mercado'], r['ambito']), []).append(r['linea'])
    med = {k: _clave_vecinas(v) for k, v in grupos.items()}
    out = []
    for r in filas:
        if (r.get('mercado') or '').startswith('jugador:') or not tipo(r.get('linea')):
            out.append(r)
        elif jugable_en(r['linea'], med[(r['jornada'], r['partido'], r['mercado'], r['ambito'])]):
            out.append(r)
    return out
