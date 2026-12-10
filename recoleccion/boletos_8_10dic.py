# -*- coding: utf-8 -*-
"""Boletos del usuario leídos de Betano «Mis apuestas» el 10-dic-2026 14:5x (sesión del usuario, solo lectura).
Califica pata por pata con `resultados_por_partido.json` de cada jornada y escribe, en cada `jornadas/<día>/balance/`:
boletos_betano.json (se AGREGA a lo que ya hubiera; n288 se reemplaza por el boleto real de Betano), patas_calificadas.json, apostadas_lineas.json.
Uso: python3 recoleccion/boletos_8_10dic.py
Betano no muestra fecha ni número: la fecha sale del partido (8, 9 o 10-dic) y el número `n` es correlativo (291 en adelante).
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda d: os.path.join(RAIZ, 'jornadas', d)
RES = {d: json.load(open(os.path.join(J(d), 'resultados', 'resultados_por_partido.json'), encoding='utf-8')) for d in ('2026-12-08', '2026-12-09', '2026-12-10')}
JUG = {}
for d in ('2026-12-10',):
    blq, cur = {}, None
    for ln in open(os.path.join(J(d), 'resultados', 'jugadores_resultado.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#'):
            cur = ln[1:]; blq[cur] = []
        elif ln and not ln.startswith('@') and cur:
            blq[cur].append(ln.split('|'))
    JUG[d] = blq

NM = {'c': 'córners', 'y': 'tarjetas', 'g': 'goles', 'sot': 'tiros al arco', 'sh': 'remates', 'gk': 'saques de meta', 'off': 'fueras de juego', 'f': 'faltas'}
MER = {'c': 'corners', 'y': 'tarjetas', 'g': 'goles', 'sot': 'al_arco', 'sh': 'remates', 'gk': 'saques_meta', 'off': 'fueras', 'f': 'faltas'}


def fmt(x):
    return str(x).replace('.', ',')


def leg(d, partido, corto, key, amb, lado, linea, equipo=''):
    """amb: t (total), h (local), a (visitante). lado: M (Más) / m (Menos)."""
    r = RES[d][partido]
    v = sum(r[key]) if amb == 't' else r[key][0 if amb == 'h' else 1]
    ok = v > linea if lado == 'M' else v < linea
    pts = ' puntos' if key == 'y' else ''
    txt = f"{corto} {(equipo + ' ') if equipo else ''}{NM[key]} {'Más' if lado == 'M' else 'Menos'} {fmt(linea)}"
    ap = dict(jornada=d, partido=partido, mercado=MER[key], ambito={'t': 'total', 'h': 'local', 'a': 'visitante'}[amb], jugador='', linea=str(linea), lado='Más' if lado == 'M' else 'Menos')
    return (txt, '✓' if ok else '✗', f'{v}{pts}'), ap


def especial(d, partido, txt, ok, val, ap=None):
    return (txt, '✓' if ok else '✗', str(val)), ap


def jug(d, partido, corto, nombre, col, minimo):
    idx = {'remates': 3, 'al_arco': 4, 'goles': 5, 'asist': 6}[col]
    fila = [f for f in JUG[d].get(partido, []) if f[1] == nombre]
    v = int(fila[0][idx]) if fila else 0
    ap = dict(jornada=d, partido=partido, mercado='jugador:' + col, ambito='local', jugador=nombre, linea=str(minimo), lado='Más')
    return (f'{corto} {nombre} {col.replace("al_arco", "tiros al arco")} {minimo}+', '✓' if v >= minimo else '✗', str(v)), ap


def ambos(d, partido, corto):
    g = RES[d][partido]['g']
    return especial(d, partido, f'{corto} ambos anotan Sí', g[0] > 0 and g[1] > 0, f'{g[0]}-{g[1]}',
                    dict(jornada=d, partido=partido, mercado='ambos', ambito='total', jugador='', linea='', lado='Sí'))


def gana(d, partido, corto, lado_idx):
    g = RES[d][partido]['g']
    ok = g[0] > g[1] if lado_idx == '1' else g[1] > g[0]
    return especial(d, partido, f'{corto} gana' if lado_idx == '1' else f'{corto} visitante gana', ok, f'{g[0]}-{g[1]}',
                    dict(jornada=d, partido=partido, mercado='resultado', ambito='total', jugador='', linea='', lado=lado_idx))


P = {  # claves de resultados
    'villa': 'Aston Villa - Paris Saint-Germain', 'barca': 'FC Barcelona - Manchester City', 'bayern': 'FC Bayern Munchen - SK Slavia Praha',
    'sabah': 'Villarreal CF - FC Sabah', 'viking': 'Viking FK - Feyenoord Rotterdam', 'mill': 'Millonarios FC - Deportivo Cali',
    'amer': 'América de Cali - Atlético Bucaramanga', 'cart': 'Real Cartagena - Envigado FC', 'univ': 'Universitario de Deportes - Alianza Lima',
    'livy': 'Liverpool FC Sub-19 - FC Porto Sub-19', 'psvy': 'PSV Eindhoven Sub-19 - Atlético Madrid Sub-19',
    'stut': 'VfB Stuttgart - Lille OSC', 'liv': 'Liverpool FC - FC Porto', 'lens': 'RC Lens - FK Bodo/Glimt', 'linz': 'Linzer ASK - Fenerbahce SK',
    'dort': 'Borussia Dortmund - Inter de Milán', 'psv': 'PSV Eindhoven - Atlético Madrid', 'ars': 'Arsenal FC - Real Madrid',
    'betis': 'Real Betis Balompié - Como 1907', 'slov': 'SK Slovan Bratislava - FC Shakhtar Donetsk', 'palm': 'Palmeiras SP - Deportivo Toluca FC',
    'sfe': 'Independiente Santa Fe - Independiente Medellín',
    'kairat': 'FC Kairat - Universitatea Craiova', 'kuop': 'Kuopio PS - PFC CSKA Sofia', 'riga': 'Riga FC - Atalanta', 'jag': 'Jagiellonia Bialystok - Crystal Palace FC',
    'mars': 'Olympique Marseille - RC Celta de Vigo', 'trab': 'Trabzonspor - FK Jablonec', 'get': 'Getafe CF - Inter Club de Escaldes', 'az': 'AZ Alkmaar - SK Sturm Graz',
    'arar': 'FC Ararat-Armenia - NEC Nijmegen', 'celje': 'NK Celje - Olympiacos Piraeus', 'renn': 'Stade Rennais FC - GNK Dinamo Zagreb',
    'frib': 'SC Friburgo - Panathinaikos', 'iber': 'FC Iberia 1999 Tbilisi - Red Star de Belgrado', 'omo': 'AC Omonia Nicosia - Celtic FC',
    'hap': 'Hapoel Beer Sheva - Juventus FC', 'ander': 'RSC Anderlecht - TSG 1899 Hoffenheim',
    'mil': 'AC Milan - Sunderland', 'lev': 'Bayer 04 Leverkusen - Besiktas JK', 'rsoc': 'Real Sociedad - SC Uniao Torreense', 'stv': 'Sint-Truidense VV - AFC Ajax',
    'mjal': 'Mjallby AIF - Pafos FC', 'egn': 'KF Egnatia - FK Kauno Zalgiris', 'bri': 'Brighton & Hove Albion - AS Mónaco', 'hea': 'Heart of Midlothian FC - Borac Banja Luka',
    'lyon': 'Olympique Lyonnais - Union Saint-Gilloise', 'lech': 'Lech Poznan - Ferencvarosi TC', 'salz': 'FC Red Bull Salzburg - AC Sparta Praha', 'aar': 'Aarhus GF - FC Twente Enschede',
    'haj': 'HNK Hajduk Split - Nordsjælland', 'ben': 'SL Benfica - OFI Creta', 'thun': 'FC Thun - KAA Gent',
}


def L(d, k, corto, key, amb, lado, linea, eq=''):
    return leg(d, P[k], corto, key, amb, lado, linea, eq)


D8, D9, D10 = '2026-12-08', '2026-12-09', '2026-12-10'


def tickets():
    T = []
    # ---------------- 8-dic ----------------
    T.append(dict(d=D8, n=288, tipo='Simple Bet Builder Aston Villa–PSG @5,50: córners Más 9,5 + tarjetas Más 2,5 + PSG fueras Menos 2,5', stake=34000, cuota=5.5, cobrado=0, partidos='Aston Villa–PSG (1-1)',
                  legs=[L(D8, 'villa', 'Villa–PSG', 'c', 't', 'M', 9.5), L(D8, 'villa', 'Villa–PSG', 'y', 't', 'M', 2.5), L(D8, 'villa', 'Villa–PSG', 'off', 'a', 'm', 2.5, 'PSG')],
                  nota='Leído de Betano «Mis apuestas» (10-dic). Reemplaza el n288 del 8-dic, que venía de un cupón pasado por el chat con goles 3-5 como tercera pata y sin stake: lo realmente apostado fue fueras de PSG Menos 2,5 con $34.000.'))
    T.append(dict(d=D8, n=291, tipo='Doble $32.500: Villarreal–Sabah BB @1,98 (córners de Sabah Más 2,5 + tarjetas Más 2,5) · Viking–Feyenoord BB @1,78 (córners de Feyenoord Más 3,5 + tiros al arco Más 8,5)', stake=32500, cuota=3.52, cobrado=114543, partidos='Villarreal–Sabah (4-2), Viking–Feyenoord (3-2)',
                  legs=[L(D8, 'sabah', 'Villarreal–Sabah', 'c', 'a', 'M', 2.5, 'Sabah'), L(D8, 'sabah', 'Villarreal–Sabah', 'y', 't', 'M', 2.5),
                        L(D8, 'viking', 'Viking–Feyenoord', 'c', 'a', 'M', 3.5, 'Feyenoord'), L(D8, 'viking', 'Viking–Feyenoord', 'sot', 't', 'M', 8.5)], nota='GANADA: cobró $114.543 (neto +$82.043).'))
    T.append(dict(d=D8, n=292, tipo='Combinada de 3 $10.000 @13,5: Villa–PSG BB @3,60 (córners Más 8,5 + tarjetas Más 1,5 + goles Más 2,5) · Barça–City BB @2,35 (tarjetas Más 3,5 + fueras Más 5,5) · Bayern tarjetas Más 0,5 @1,60', stake=10000, cuota=13.54, cobrado=0, partidos='Villa–PSG (1-1), Barça–City (2-1), Bayern–Slavia (3-5)',
                  legs=[L(D8, 'villa', 'Villa–PSG', 'c', 't', 'M', 8.5), L(D8, 'villa', 'Villa–PSG', 'y', 't', 'M', 1.5), L(D8, 'villa', 'Villa–PSG', 'g', 't', 'M', 2.5),
                        L(D8, 'barca', 'Barça–City', 'y', 't', 'M', 3.5), L(D8, 'barca', 'Barça–City', 'off', 't', 'M', 5.5), L(D8, 'bayern', 'Bayern–Slavia', 'y', 'h', 'M', 0.5, 'Bayern')], nota=''))
    T.append(dict(d=D8, n=293, tipo='Simple Bet Builder Millonarios–Cali @4,00: Millonarios gana + goles Más 1,5 + Millonarios hándicap de córners −1,5', stake=50000, cuota=4.0, cobrado=0, partidos='Millonarios–Cali (2-2)',
                  legs=[gana(D8, P['mill'], 'Millonarios', '1'), L(D8, 'mill', 'Millonarios–Cali', 'g', 't', 'M', 1.5),
                        especial(D8, P['mill'], 'Millonarios hándicap de córners −1,5', RES[D8][P['mill']]['c'][0] - RES[D8][P['mill']]['c'][1] > 1.5, f"{RES[D8][P['mill']]['c'][0]}-{RES[D8][P['mill']]['c'][1]}")], nota=''))
    T.append(dict(d=D8, n=294, tipo='Simple Bet Builder América–Bucaramanga @5,20: ambos anotan Sí + córners Más 9,5 + tarjetas Menos 7,5', stake=22543, cuota=5.2, cobrado=0, partidos='América–Bucaramanga (1-2)',
                  legs=[ambos(D8, P['amer'], 'América–Bucaramanga'), L(D8, 'amer', 'América–Bucaramanga', 'c', 't', 'M', 9.5), L(D8, 'amer', 'América–Bucaramanga', 'y', 't', 'm', 7.5)], nota=''))
    r = RES[D8][P['univ']]
    T.append(dict(d=D8, n=295, tipo='Doble $27.500: Cartagena–Envigado córners Más 8,5 @1,42 · Universitario–Alianza BB @1,90 (córners Más 7,5 + goles del 2T Más 0,5)', stake=27500, cuota=2.70, cobrado=0, partidos='Cartagena–Envigado (2-0), Universitario–Alianza (0-1)',
                  legs=[L(D8, 'cart', 'Cartagena–Envigado', 'c', 't', 'M', 8.5), L(D8, 'univ', 'Universitario–Alianza', 'c', 't', 'M', 7.5),
                        especial(D8, P['univ'], 'Universitario–Alianza goles del 2T Más 0,5', sum(r['g']) - sum(r['g1']) > 0.5, sum(r['g']) - sum(r['g1']))], nota=''))
    # ---------------- 9-dic ----------------
    T.append(dict(d=D9, n=296, tipo='Doble $12.500: Liverpool–Porto goles Más 2,5 @1,36 · PSV–Atlético goles Más 3,5 @1,55 (Youth League Sub-19: Betano los nombra sin «Sub-19»)', stake=12500, cuota=2.11, cobrado=26350, partidos='Liverpool Sub-19–Porto Sub-19 (2-3), PSV Sub-19–Atlético Sub-19 (2-4)',
                  legs=[L(D9, 'livy', 'Liverpool Sub-19–Porto Sub-19', 'g', 't', 'M', 2.5), L(D9, 'psvy', 'PSV Sub-19–Atlético Sub-19', 'g', 't', 'M', 3.5)], nota='GANADA: cobró $26.350 (neto +$13.850). Los marcadores 2-3 y 2-4 que muestra Betano son los de los partidos Sub-19.'))
    T.append(dict(d=D9, n=297, tipo='Combinada de 6 con APUESTA GRATIS $10.000: Stuttgart–Lille BB 1,62 · Liverpool–Porto BB 1,75 · Lens–Bodo BB 1,67 · Linz–Fenerbahçe BB 1,53 · Dortmund–Inter BB 1,95 · PSV–Atlético BB 1,55', stake=10000, cuota=21.5, cobrado=0, gratis=True,
                  partidos='Stuttgart–Lille (0-1), Liverpool–Porto (1-2), Lens–Bodo (4-0), Linz–Fenerbahçe (2-2), Dortmund–Inter (2-1), PSV–Atlético (1-1)',
                  legs=[L(D9, 'stut', 'Stuttgart–Lille', 'sot', 't', 'm', 11.5), L(D9, 'stut', 'Stuttgart–Lille', 'g', 'h', 'm', 2.5, 'Stuttgart'),
                        L(D9, 'liv', 'Liverpool–Porto', 'y', 'h', 'M', 0.5, 'Liverpool'), L(D9, 'liv', 'Liverpool–Porto', 'sot', 'h', 'm', 8.5, 'Liverpool'),
                        L(D9, 'lens', 'Lens–Bodo', 'y', 'a', 'm', 2.5, 'Bodo'), L(D9, 'lens', 'Lens–Bodo', 'gk', 'a', 'm', 10.5, 'Bodo'),
                        L(D9, 'linz', 'Linz–Fenerbahçe', 'off', 'h', 'M', 0.5, 'Linz'), L(D9, 'linz', 'Linz–Fenerbahçe', 'sh', 't', 'M', 25.5),
                        L(D9, 'dort', 'Dortmund–Inter', 'c', 'a', 'M', 3.5, 'Inter'), L(D9, 'dort', 'Dortmund–Inter', 'sot', 'h', 'm', 6.5, 'Dortmund'),
                        L(D9, 'psv', 'PSV–Atlético', 'gk', 'a', 'M', 5.5, 'Atlético'), L(D9, 'psv', 'PSV–Atlético', 'sh', 'h', 'M', 10.5, 'PSV')],
                  nota='Apuesta gratis: no se pierde plata propia. Cayó por UNA pata (PSV remates Más 10,5: 9).'))
    T.append(dict(d=D9, n=298, tipo='Simple Bet Builder Arsenal–Real Madrid @5,20: tarjetas Más 3,5 + fueras Más 3,5 + saques de meta Más 13,5', stake=45000, cuota=5.2, cobrado=0, partidos='Arsenal–Real Madrid (2-4)',
                  legs=[L(D9, 'ars', 'Arsenal–Real Madrid', 'y', 't', 'M', 3.5), L(D9, 'ars', 'Arsenal–Real Madrid', 'off', 't', 'M', 3.5), L(D9, 'ars', 'Arsenal–Real Madrid', 'gk', 't', 'M', 13.5)], nota=''))
    T.append(dict(d=D9, n=299, tipo='Doble $12.550: Betis–Como BB @1,78 (Como tiros al arco Menos 6,5 + saques de meta Más 12,5) · Slovan–Shakhtar BB @1,83 (Shakhtar goles Menos 2,5 + saques de meta Más 12,5)', stake=12550, cuota=3.26, cobrado=0, partidos='Betis–Como (0-0), Slovan–Shakhtar (0-3)',
                  legs=[L(D9, 'betis', 'Betis–Como', 'sot', 'a', 'm', 6.5, 'Como'), L(D9, 'betis', 'Betis–Como', 'gk', 't', 'M', 12.5),
                        L(D9, 'slov', 'Slovan–Shakhtar', 'g', 'a', 'm', 2.5, 'Shakhtar'), L(D9, 'slov', 'Slovan–Shakhtar', 'gk', 't', 'M', 12.5)], nota='Cayó por UNA pata (Shakhtar 3 goles).'))
    T.append(dict(d=D9, n=300, tipo='Simple Bet Builder Palmeiras–Toluca @5,20: Palmeiras tarjetas Más 1,5 + Palmeiras remates Menos 16,5 + córners Más 8,5 + tarjetas Más 4,5', stake=26300, cuota=5.2, cobrado=0, partidos='Palmeiras–Toluca (2-1)',
                  legs=[L(D9, 'palm', 'Palmeiras–Toluca', 'y', 'h', 'M', 1.5, 'Palmeiras'), L(D9, 'palm', 'Palmeiras–Toluca', 'sh', 'h', 'm', 16.5, 'Palmeiras'),
                        L(D9, 'palm', 'Palmeiras–Toluca', 'c', 't', 'M', 8.5), L(D9, 'palm', 'Palmeiras–Toluca', 'y', 't', 'M', 4.5)], nota='Tarjetas de Palmeiras: Flashscore cuenta una amarilla más a Toluca (banca); no cambia el resultado.'))
    T.append(dict(d=D9, n=301, tipo='Simple Bet Builder Santa Fe–Medellín @5,90: córners Más 9,5 + ambos anotan Sí + tarjetas Menos 7,5 + goles Más 2,5', stake=30000, cuota=5.9, cobrado=0, partidos='Santa Fe–Medellín (2-0)',
                  legs=[L(D9, 'sfe', 'Santa Fe–Medellín', 'c', 't', 'M', 9.5), ambos(D9, P['sfe'], 'Santa Fe–Medellín'), L(D9, 'sfe', 'Santa Fe–Medellín', 'y', 't', 'm', 7.5), L(D9, 'sfe', 'Santa Fe–Medellín', 'g', 't', 'M', 2.5)],
                  nota='Cayó por DOS patas: ambos anotan (Medellín no marcó) y goles Más 2,5 (2).'))
    # ---------------- 10-dic ----------------
    T.append(dict(d=D10, n=302, tipo='Simple Bet Builder Kairat–Craiova @3,05: goles Más 1,5 + Kairat goles Menos 1,5 + tarjetas Más 3,5', stake=12500, cuota=3.05, cobrado=0, partidos='Kairat–Craiova (0-3)',
                  legs=[L(D10, 'kairat', 'Kairat–Craiova', 'g', 't', 'M', 1.5), L(D10, 'kairat', 'Kairat–Craiova', 'g', 'h', 'm', 1.5, 'Kairat'), L(D10, 'kairat', 'Kairat–Craiova', 'y', 't', 'M', 3.5)], nota='Cayó por UNA pata (tarjetas: 1 punto).'))
    sal = jug(D10, P['trab'], 'Trabzonspor–Jablonec', 'Mohamed Salah', 'al_arco', 1)
    c6 = [L(D10, 'kuop', 'Kuopio–CSKA', 'y', 'a', 'M', 1.5, 'CSKA'), L(D10, 'riga', 'Riga–Atalanta', 'c', 'h', 'M', 3.5, 'Riga'),
          L(D10, 'jag', 'Jagiellonia–Palace', 'c', 't', 'M', 7.5), L(D10, 'jag', 'Jagiellonia–Palace', 'sot', 'h', 'M', 2.5, 'Jagiellonia'),
          L(D10, 'mars', 'Marseille–Celta', 'c', 'h', 'm', 5.5, 'Marseille'), L(D10, 'mars', 'Marseille–Celta', 'sh', 'a', 'M', 9.5, 'Celta'),
          L(D10, 'trab', 'Trabzonspor–Jablonec', 'y', 'a', 'm', 3.5, 'Jablonec'), sal,
          L(D10, 'get', 'Getafe–Escaldes', 'g', 't', 'm', 3.5), L(D10, 'get', 'Getafe–Escaldes', 'y', 't', 'M', 3.5)]
    T.append(dict(d=D10, n=303, tipo='Combinada de 6 $12.500 @~50: CSKA tarjetas Más 1,5 @1,42 · Riga córners Más 3,5 @1,52 · BB Jagiellonia–Palace @1,75 · BB Marseille–Celta @1,90 · BB Trabzonspor–Jablonec @1,62 (Salah 1+ tiros al arco) · BB Getafe–Escaldes @2,45',
                  stake=12500, cuota=50.4, cobrado=0, partidos='Kuopio–CSKA (0-1), Riga–Atalanta (1-6), Jagiellonia–Palace (2-2), Marseille–Celta (1-1), Trabzonspor–Jablonec (2-0), Getafe–Escaldes (4-1)', legs=c6, nota='Cayó por varias patas (Riga, Jagiellonia, Celta, Salah, Getafe).'))
    ax = [L(D10, 'az', 'AZ–Sturm', 'g', 't', 'M', -1)]  # placeholder, se reemplaza abajo
    az = RES[D10][P['az']]['g']
    c15 = [especial(D10, P['az'], 'AZ Alkmaar gana', az[0] > az[1], f'{az[0]}-{az[1]}', dict(jornada=D10, partido=P['az'], mercado='resultado', ambito='total', jugador='', linea='', lado='1')),
           gana(D10, P['arar'], 'Ararat–NEC', '2'), L(D10, 'arar', 'Ararat–NEC', 'y', 't', 'M', 2.5),
           L(D10, 'celje', 'Celje–Olympiacos', 'gk', 't', 'M', 11.5), L(D10, 'celje', 'Celje–Olympiacos', 'off', 'a', 'M', 0.5, 'Olympiacos'),
           L(D10, 'renn', 'Rennes–Dinamo', 'sot', 'a', 'M', 2.5, 'Dinamo Zagreb'), L(D10, 'frib', 'Friburgo–Panathinaikos', 'y', 'a', 'm', 3.5, 'Panathinaikos'),
           L(D10, 'kuop', 'Kuopio–CSKA', 'y', 'a', 'M', 1.5, 'CSKA'),
           L(D10, 'iber', 'Iberia–Estrella Roja', 'c', 'h', 'm', 4.5, 'Iberia'), L(D10, 'iber', 'Iberia–Estrella Roja', 'sh', 'h', 'm', 12.5, 'Iberia'),
           L(D10, 'omo', 'Omonia–Celtic', 'sh', 'h', 'm', 15.5, 'Omonia'), L(D10, 'omo', 'Omonia–Celtic', 'c', 'h', 'm', 5.5, 'Omonia'),
           L(D10, 'hap', 'Hapoel–Juventus', 'g', 'a', 'M', 1.5, 'Juventus'), L(D10, 'hap', 'Hapoel–Juventus', 'y', 't', 'M', 2.5),
           L(D10, 'jag', 'Jagiellonia–Palace', 'c', 't', 'M', 7.5), L(D10, 'jag', 'Jagiellonia–Palace', 'sot', 'h', 'M', 2.5, 'Jagiellonia'),
           L(D10, 'mars', 'Marseille–Celta', 'c', 'h', 'm', 5.5, 'Marseille'), L(D10, 'mars', 'Marseille–Celta', 'sh', 'a', 'M', 9.5, 'Celta'),
           L(D10, 'ander', 'Anderlecht–Hoffenheim', 'y', 't', 'M', 3.5), L(D10, 'ander', 'Anderlecht–Hoffenheim', 'y', 'h', 'M', 1.5, 'Anderlecht'),
           L(D10, 'trab', 'Trabzonspor–Jablonec', 'y', 'a', 'm', 3.5, 'Jablonec'), sal,
           L(D10, 'riga', 'Riga–Atalanta', 'c', 'h', 'M', 3.5, 'Riga'),
           L(D10, 'get', 'Getafe–Escaldes', 'g', 't', 'm', 3.5), L(D10, 'get', 'Getafe–Escaldes', 'y', 't', 'M', 3.5)]
    T.append(dict(d=D10, n=304, tipo='Combinada de 15 $5.000: AZ gana @1,53 · BB Ararat–NEC @2,05 · BB Celje–Olympiacos @1,72 · Dinamo tiros al arco Más 2,5 @1,47 · Panathinaikos tarjetas Menos 3,5 @1,35 · CSKA tarjetas Más 1,5 @1,42 · BB Iberia–Estrella Roja @1,88 · BB Omonia–Celtic @1,75 · BB Hapoel–Juventus @1,88 · BB Jagiellonia–Palace @1,75 · BB Marseille–Celta @1,90 · BB Anderlecht–Hoffenheim @1,47 · BB Trabzonspor–Jablonec @1,62 · Riga córners Más 3,5 @1,52 · BB Getafe–Escaldes @2,45',
                  stake=5000, cuota=None, cobrado=0, partidos='12:45 (15 partidos)', legs=c15, nota='Cayó por muchas patas (Omonia, Hapoel, Jagiellonia, Celta, Anderlecht, Salah, Riga, Getafe).'))
    # ---------------- 10-dic, partidos de las 15:00 (leídos de Betano «Mis apuestas» a las 17:25; estaban «Abiertas» a las 14:55) ----------------
    T.append(dict(d=D10, n=305, tipo='Simple Bet Builder Leverkusen–Besiktas @5,80: tiros al arco Más 9,5 + Besiktas remates Más 10,5 + Besiktas faltas Más 10,5 + córners Más 9,5', stake=30000, cuota=5.8, cobrado=0, partidos='Leverkusen–Besiktas (4-0)',
                  legs=[L(D10, 'lev', 'Leverkusen–Besiktas', 'sot', 't', 'M', 9.5), L(D10, 'lev', 'Leverkusen–Besiktas', 'sh', 'a', 'M', 10.5, 'Besiktas'),
                        L(D10, 'lev', 'Leverkusen–Besiktas', 'f', 'a', 'M', 10.5, 'Besiktas'), L(D10, 'lev', 'Leverkusen–Besiktas', 'c', 't', 'M', 9.5)], nota='Cayó por UNA pata (Besiktas faltas: 10 contra Más 10,5).'))
    T.append(dict(d=D10, n=306, tipo='Simple Bet Builder Milan–Sunderland @6,20: Milan córners Menos 5,5 + Milan tiros al arco Menos 5,5 + Sunderland saques de meta Menos 9,5 + tarjetas Más 3,5', stake=32500, cuota=6.2, cobrado=0, partidos='Milan–Sunderland (3-0)',
                  legs=[L(D10, 'mil', 'Milan–Sunderland', 'c', 'h', 'm', 5.5, 'Milan'), L(D10, 'mil', 'Milan–Sunderland', 'sot', 'h', 'm', 5.5, 'Milan'),
                        L(D10, 'mil', 'Milan–Sunderland', 'gk', 'a', 'm', 9.5, 'Sunderland'), L(D10, 'mil', 'Milan–Sunderland', 'y', 't', 'M', 3.5)], nota='Cayó por DOS patas: Milan tiros al arco (8 con el 3-0) y tarjetas (1 punto).'))
    T.append(dict(d=D10, n=307, tipo='Combinada de 13 $7.500: córners Más 7,5 en 7 partidos + goles Más 1,5 (Egnatia, Aarhus) + Brighton goles Menos 2,5 + Ferencváros córners Más 3,5 + BB Real Sociedad @1,55 + Salzburg tiros al arco Más 7,5 + Benfica tarjetas Más 2,5',
                  stake=7500, cuota=51.25, cobrado=0, partidos='13 partidos de las 15:00',
                  legs=[L(D10, 'mjal', 'Mjällby–Pafos', 'c', 't', 'M', 7.5), L(D10, 'egn', 'Egnatia–Kauno', 'g', 't', 'M', 1.5), L(D10, 'bri', 'Brighton–Mónaco', 'g', 'h', 'm', 2.5, 'Brighton'),
                        L(D10, 'hea', 'Hearts–Borac', 'c', 't', 'M', 7.5), L(D10, 'lyon', 'Lyon–Union', 'c', 't', 'M', 7.5), L(D10, 'lech', 'Lech–Ferencváros', 'c', 'a', 'M', 3.5, 'Ferencváros'),
                        L(D10, 'rsoc', 'Real Sociedad–Torreense', 'c', 't', 'M', 7.5), L(D10, 'rsoc', 'Real Sociedad–Torreense', 'y', 't', 'M', 2.5),
                        L(D10, 'salz', 'Salzburg–Sparta', 'sot', 't', 'M', 7.5), L(D10, 'aar', 'Aarhus–Twente', 'g', 't', 'M', 1.5), L(D10, 'stv', 'Sint-Truidense–Ajax', 'c', 't', 'M', 7.5),
                        L(D10, 'haj', 'Hajduk–Nordsjælland', 'c', 't', 'M', 7.5), L(D10, 'ben', 'Benfica–OFI', 'y', 't', 'M', 2.5), L(D10, 'thun', 'Thun–Gent', 'c', 't', 'M', 7.5)],
                  nota='Los 13 partidos eran de las 15:00; en Betano estaba «Abierta» a las 14:55 (cuota leída 51,25).'))
    T.append(dict(d=D10, n=308, tipo='Combinada de 4 $17.500 @≈7,7: Leverkusen–Besiktas tarjetas Más 2,5 @1,57 · BB Real Sociedad @1,98 (córners Más 9,5 + goles Más 2,5) · Milan–Sunderland tarjetas Más 1,5 @1,32 · BB Sint-Truidense–Ajax @1,88 (córners Más 4,5 + Ajax goles Más 0,5)',
                  stake=17500, cuota=7.71, cobrado=0, partidos='Leverkusen–Besiktas (4-0), Real Sociedad–Torreense (3-2), Milan–Sunderland (3-0), Sint-Truidense–Ajax (2-0)',
                  legs=[L(D10, 'lev', 'Leverkusen–Besiktas', 'y', 't', 'M', 2.5), L(D10, 'rsoc', 'Real Sociedad–Torreense', 'c', 'h', 'M', 9.5, 'Real Sociedad'), L(D10, 'rsoc', 'Real Sociedad–Torreense', 'g', 't', 'M', 2.5),
                        L(D10, 'mil', 'Milan–Sunderland', 'y', 't', 'M', 1.5), L(D10, 'stv', 'Sint-Truidense–Ajax', 'c', 't', 'M', 4.5), L(D10, 'stv', 'Sint-Truidense–Ajax', 'g', 'a', 'M', 0.5, 'Ajax')],
                  nota='Cuota total estimada por el producto de las 4 cuotas (Betano no la mostró en la tarjeta). Boleto nuevo: no estaba a las 14:55.'))
    return T


def main():
    T = tickets()
    por_dia = {}
    for t in T:
        patas = [l[0] for l in t['legs']]
        aps = [l[1] for l in t['legs'] if l[1]]
        mal = [p for p in patas if p[1] == '✗']
        ganada = not mal
        t['_patas'] = patas; t['_aps'] = aps
        t['resultado'] = 'Ganada' if ganada else 'Perdida'
        por_dia.setdefault(t['d'], []).append(t)
        # control contra lo que dice Betano
        esperado = 'Ganada' if t['cobrado'] > 0 else 'Perdida'
        print(('OK  ' if esperado == t['resultado'] else 'DIFIERE '), t['n'], t['resultado'], f'{len(mal)} patas ✗ de {len(patas)}', [m[0][:45] + '=' + m[2] for m in mal][:6])
    for d, L_ in por_dia.items():
        base = os.path.join(J(d), 'balance'); os.makedirs(base, exist_ok=True)
        ruta = os.path.join(base, 'boletos_betano.json')
        ex = json.load(open(ruta, encoding='utf-8')) if os.path.exists(ruta) else {'boletos': []}
        nuevos = {t['n'] for t in L_}
        B = [b for b in ex['boletos'] if b['n'] not in nuevos]
        for t in L_:
            mal = [p for p in t['_patas'] if p[1] == '✗']
            falla = '; '.join(f'{m[0]} ({m[2]})' for m in mal) or 'ninguna'
            B.append(dict(n=t['n'], tipo=t['tipo'], stake=t['stake'], cuota=t['cuota'], resultado=t['resultado'], cobrado=t['cobrado'], partidos=t['partidos'],
                          patas=(f'Cayó por {len(mal)} pata(s): {falla}. ' if mal else 'Se dieron todas las patas. ') + t.get('nota', '') + ' LEÍDO de Betano «Mis apuestas» (sesión del usuario, 10-dic ≈14:55); calificado con Sofascore.',
                          fecha=d, gratis=bool(t.get('gratis'))))
        B.sort(key=lambda b: b['n'])
        json.dump({'boletos': B}, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        rp = os.path.join(base, 'patas_calificadas.json')
        pc = json.load(open(rp, encoding='utf-8')) if os.path.exists(rp) and open(rp).read().strip() not in ('', '[]', '{}') else {}
        if isinstance(pc, list):
            pc = {}
        for t in L_:
            mal = [p for p in t['_patas'] if p[1] == '✗']
            pc[str(t['n'])] = {'falla': '; '.join(f'{m[0]} ({m[2]})' for m in mal) or '—', 'patas': [list(p) for p in t['_patas']]}
        json.dump(pc, open(rp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        ra = os.path.join(base, 'apostadas_lineas.json')
        ap = json.load(open(ra, encoding='utf-8')) if os.path.exists(ra) and open(ra).read().strip() not in ('', '[]') else []
        ap = [a for a in ap if a.get('boleto') not in nuevos]
        for t in L_:
            for a in t['_aps']:
                ap.append(dict(boleto=t['n'], **a))
        json.dump(ap, open(ra, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(d, 'boletos', len(B), 'apostadas', len(ap))


if __name__ == '__main__':
    main()
