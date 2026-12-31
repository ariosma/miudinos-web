"""«O robot que aprendeu a dicir non»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

O robot está feito con cousas da cociña: un coador de casco, dous funís de orellas, unha pota de corpo e dúas culleres de
cellas. Orixe: o chan, entre os pés. O que lle van dando ten o seu sitio en `PILA`; de alí saen todas as páxinas, para que
a morea sexa sempre a mesma. As letras dos botóns cambian coa lingua: `SI()` e `NON()`.
"""
from libro import *
from conto2 import cangrexo_mesa, cunca, gaivota_voa, galleta, prato, tentaculo
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`

_f = iter(range(1, 99999))
_lingua = [lambda gl, es: gl]
SI, NON = (lambda: _lingua[0]('SI', 'SÍ')), (lambda: _lingua[0]('NON', 'NO'))
si, non = (lambda: _lingua[0]('si', 'sí')), (lambda: _lingua[0]('non', 'no'))
ESM, ESM_E = '#f9eed3', '#e2cfa3'  # o esmalte da pota
LATA, LATA_E, LATA_C = '#cdd6cd', '#a3b1ab', '#e6e9df'
FERRO, FERRO_E = '#466470', '#29454f'
MENTA, MENTA_E, MENTA_C = '#69a696', '#4f8a7b', '#7fb8a8'
VERM = '#d9543a'  # os berros
butt = ' style="stroke-linecap:butt"'


def corta(forma, dentro):
    i = next(_f)
    return f'<clipPath id="k15_{i}">{forma}</clipPath><g clip-path="url(#k15_{i})">{dentro}</g>'


def berro(x, y, texto, t, cor=VERM, rot=0, cls='', borde='#fffaec'):
    return g(ruido(x, y, texto, t, cor, rot).replace('<text ', f'<text paint-order="stroke" stroke="{borde}" stroke-width="{n1(t * .16)}" stroke-linejoin="round" '), cls)


def fume(puntos, c='#fffdf6', o=.92):
    return ''.join(C(x, y, r, c, f' opacity="{o}"') for x, y, r in puntos)


# ====================== O robot ======================
def man_r(raias=CORAL, tea=NATA):
    """Unha manopla do forno. Orixe: o pulso; os dedos, cara arriba."""
    d = 'M-19-8C-27-30-25-60 0-60 24-60 26-36 19-8Z'
    p = 'M12-18C20-24 29-34 33-43 41-48 47-39 42-27 36-14 25-5 13-6Z'
    return P(p, tea) + liña('M31-27l9 6', raias, 5) + P(d, tea) + corta(P(d, '#000'), liña('M-30-22H30M-30-35H30M-30-48H30', raias, 5.5)) + R(-18, -12, 36, 15, raias, 6)


def mangueira(d, w=19, cls=''):
    """O brazo: un tubo dos que se estiran."""
    c = f' class="{cls}"' if cls else ''
    return liña(d, LATA_E, w, c) + f'<path d="{d}" fill="none" stroke="{LATA_C}" stroke-width="{w}" stroke-dasharray="6 5"{butt}{c}/>'


OMBRO = (86, -174)


def brazo_r(lado, x, y, rot, cx, cy, raias=CORAL):
    """lado: -1 ou 1. x, y: o pulso. rot: cara a onde van os dedos."""
    return mangueira(f'M{lado * OMBRO[0]} {OMBRO[1]}Q{cx} {cy} {x} {y}') + G(x, y, man_r(raias), flip=lado < 0, rot=rot)


SOSTEN = lambda lado: brazo_r(lado, lado * 150, -210, lado * 90, lado * 136, -122)  # coa man plana, por debaixo do que leva
XERRA = lambda lado: brazo_r(lado, lado * 116, -96, -lado * 104, lado * 158, -136)  # coa man na cadeira
CAIDO = lambda lado: brazo_r(lado, lado * 118, -92, lado * 172, lado * 124, -164)
ARRIBA = lambda lado: brazo_r(lado, lado * 158, -262, lado * 16, lado * 166, -168)


def boton_r(x, y, r, texto, c=MOST, e=MOST_E, cls='', fondo=True):
    """Un botón gordo. O texto afúndese con el."""
    s = C(x, y + 2, r + 8, FERRO_E) + C(x, y + 2, r + 3, FERRO) if fondo else ''
    t = r * (.98 if len(texto) < 3 else .74)
    return s + g(C(x, y + 5, r, e) + C(x, y - 1, r, c) + f'<text x="{x}" y="{n1(y - 1 + t * .35)}" text-anchor="middle" {FREDOKA} font-size="{n1(t)}" fill="{T if c == MOST else NATA}">{texto}</text>', cls)


BOTON = (0, -122)


def un_boton(cls='tapa'):
    return boton_r(*BOTON, 34, SI(), cls=cls)


def dous_botons():
    return boton_r(-37, -122, 28, SI(), cls='tapa b-si') + boton_r(37, -122, 28, NON(), CORAL, CORAL_E, cls='tapa b-non')


def cara_r(como='abertos', b='sorriso', dx=0, dy=0, cellas=0, k=2):
    """Os ollos, dúas tapas de bote. As cellas, dúas culleres. cellas: positiva se se preocupa, negativa se se empeña."""
    s = C(-62, -238, 9, CORAL, ' opacity=".5"') + C(62, -238, 9, CORAL, ' opacity=".5"') + C(-34, -272, 31, LATA_E) + C(34, -272, 31, LATA_E) + C(-34, -272, 28, LATA) + C(34, -272, 28, LATA)
    s += C(-34, -272, 24, ESM) + C(34, -272, 24, ESM) if como in ('pechados', 'felices', 'forza') else ''
    s += ollos(0, -272, 34, 23, como, dx, dy, LATA, T) + boca(dx * .5, -234, b, k, T)
    for q in (-1, 1):
        a, c = (q * 14, -310 - cellas), (q * 48, -312 + cellas * .7)
        s += liña(f'M{n1(a[0])} {n1(a[1])}L{n1(c[0])} {n1(c[1])}', FERRO_E, 6) + G(n1(c[0]), n1(c[1]), elipse(q * 6, 0, 11, 7.5, FERRO_E), rot=n1(q * math.degrees(math.atan2(cellas * 1.7 - 2, 34))))
    return s


def pernas():
    s = ''
    for x in (-38, 38):
        s += R(x - 17, -56, 34, 46, LATA, 4) + R(x + 5, -56, 12, 46, LATA_E, 3) + liña(f'M{x - 15}-40h30M{x - 15}-28h30', LATA_E, 3)
        s += P(f'M{x - 32} 0Q{x - 31}-22 {x}-22T{x + 32} 0Z', TEAL_E) + liña(f'M{x - 32}-2h64', FERRO_E, 5)
    return s


def pernas_sentado():
    """Coas pernas estiradas, unha para cada lado. Orixe: o chan."""
    s = ''
    for q in (-1, 1):
        s += liña(f'M{q * 40}-44L{q * 116}-26', LATA, 32, butt) + liña(f'M{q * 92}-49l{q * 8} 31M{q * 104}-46l{q * 8} 31', LATA_E, 3)
        s += G(q * 132, -28, P('M-31 0Q-30-24 0-24T31 0Z', TEAL_E) + liña('M-31-2h62', FERRO_E, 5), rot=q * 78)
    return s


def cabeza_r(cara):
    s = ''
    for q in (-1, 1):  # os funís
        s += P(f'M{q * 78}-262V-284L{q * 92}-287 {q * 122}-316V-230L{q * 92}-259Z', CORAL) + P(f'M{q * 78}-262V-268L{q * 122}-256V-230L{q * 92}-259Z', CORAL_E, ' opacity=".6"') + liña(f'M{q * 122}-316V-230', CORAL_E, 7)
    s += P('M-80-330H80V-252Q80-212 40-212H-40Q-80-212-80-252Z', ESM) + P('M80-330V-252Q80-212 40-212H14Q58-216 58-256V-330Z', ESM_E, ' opacity=".7"')
    s += P('M-90-322C-90-386-46-412 0-412S90-386 90-322Z', LATA) + P('M90-322C90-386 46-412 0-412 40-398 62-366 62-322Z', LATA_E, ' opacity=".75"')
    s += ''.join(C(x, y, 4.2, FERRO) for y, xs in ((-346, (-66, -40, -14, 14, 40, 66)), (-368, (-52, -26, 0, 26, 52)), (-389, (-26, 0, 26))) for x in xs)
    return s + R(-99, -331, 198, 15, LATA_E, 7.5) + R(-99, -331, 198, 6, LATA_C, 3) + C(0, -416, 11, CORAL) + cara


def corpo_r(botons):
    s = R(-24, -222, 48, 20, LATA_E, 4) + liña('M-22-212H22', FERRO, 3)
    s += P('M-86-198H86V-90Q86-44 42-44H-42Q-86-44-86-90Z', ESM) + P('M86-198V-90Q86-44 42-44H8Q60-48 60-94V-198Z', ESM_E, ' opacity=".75"')
    s += R(-95, -207, 190, 17, TEAL_E, 8.5) + ''.join(C(q * 86, -174, 13, FERRO) for q in (-1, 1))
    return s + liña('M-66-172v44', '#fffdf6', 7) + botons


def robot(cara, brazos='', botons=None, diante='', pes=None, atras='', cls='corpo-r'):
    """brazos: por detrás do corpo. diante: o que leva enriba. Os pés non se moven do chan."""
    return (pernas() if pes is None else pes) + g(atras + brazos + corpo_r(un_boton() if botons is None else botons) + g(cabeza_r(cara), 'testa-r') + diante, cls)


# ====================== O que lle van dando ======================
def caixa_g():
    return R(-39, -40, 78, 40, TEAL, 6) + R(20, -40, 19, 40, TEAL_E, 5) + R(-43, -50, 86, 14, TEAL_E, 6) + C(-4, -19, 14, NATA) + galleta(-4, -19, 9, False)


def frasco():
    s = R(-25, -50, 50, 50, '#d3e6e0', 9) + ''.join(galleta(x, y, 10, False) for x, y in ((-11, -12), (10, -12), (0, -27), (-12, -36), (12, -38)))
    return s + liña('M-18-42v26', '#fffdf6', 4, ' opacity=".8"') + R(-22, -62, 44, 14, CORAL, 5) + R(4, -62, 18, 14, CORAL_E, 5)


def prato_g():
    return P('M-46-9H46Q40 0 22 0H-22Q-40 0-46-9Z', NATA) + liña('M-46-9H46', '#e2cfa3', 4) + ''.join(galleta(x, y, 13, False) for x, y in ((-24, -21), (2, -21), (27, -21), (-11, -38), (15, -38)))


def libro_g():
    return R(-42, -17, 84, 17, CORAL, 4) + R(-36, -13, 80, 9, NATA, 2) + liña('M-28-8.500H40'.replace('.500', '.5'), '#e2cfa3', 2) + R(-42, -17, 13, 17, CORAL_E, 4)


def espertador():
    s = liña('M-13-6-18-1M13-6 18-1', FERRO_E, 5) + C(-14, -48, 8, MOST) + C(14, -48, 8, MOST) + C(0, -25, 24, MOST_E) + C(0, -25, 19, NATA)
    return s + liña('M0-25V-38M0-25 8-20', T, 3.4) + liña('M-5-54H5', FERRO_E, 5)


def tetera():
    s = liña('M26-34Q46-36 42-20 38-8 24-8', TEAL_E, 6) + P('M-24-14-46-40-36-42-20-30Z', AUGA) + P('M-28-18C-28-46 28-46 28-18 28-6 20 0 12 0H-12C-20 0-28-6-28-18Z', AUGA) + P('M28-18C28-6 20 0 12 0H0C16-4 18-24 10-38 22-36 28-28 28-18Z', '#76a8a6')
    return s + R(-15, -43, 30, 7, '#76a8a6', 3) + C(0, -46, 5, CORAL)


def balon():
    d = C(0, -27, 27, '#000')
    return C(0, -27, 27, NATA) + corta(d, P('M-30-60H-6Q-14-27-6 4H-30Z', CORAL) + P('M30-60H8Q18-27 8 4H30Z', MOST)) + C(-1, -48, 5, TEAL)


def maceta():
    s = ''.join(P('M0 0C-9-12-8-28 0-38 8-28 9-12 0 0Z', c, f' transform="translate({x} -36) rotate({r})"') for x, r, c in ((-7, -44, '#8b955a'), (7, 44, '#8b955a'), (0, 0, OLIVA)))
    return s + P('M-20-30H20L14 0H-14Z', '#c8703f') + P('M20-30 14 0H2L8-30Z', '#a9562f') + R(-24, -38, 48, 11, '#d9834f', 4)


def bufanda():
    """Orixe: o medio do pescozo."""
    s = P('M-76 2H-52L-54 40H-80Z', CORAL) + P('M-77 14H-52.8L-53.4 26H-78.4Z', NATA) + liña('M-77 42v7M-67 42v7M-57 42v7', CORAL, 4)
    return s + R(-76, -13, 150, 24, CORAL, 12) + liña('M-40-11v20M-12-12v22M16-12v22M46-11v20', NATA, 7, butt)


def taza_c():
    """Cólgase pola asa. Orixe: a asa."""
    return P('M-20 10H8Q22 12 22 29T8 48H-20Z', TEAL) + P('M22 29Q22 48 8 48H-20V38H6Q18 38 22 29Z', TEAL_E) + elipse(-20, 29, 6, 19, '#cfe3df') + elipse(-19, 29, 4, 15, TEAL_E) + liña('M-9 10Q-13-4 1-4T11 10', TEAL_E, 5.5)


def paraugas_c():
    """Pechado e pendurado do puño. Orixe: o puño."""
    return liña('M-10 4q-2-16 10-16t8 16V104', FERRO_E, 5) + P('M8 24C24 40 22 66 8 94-8 66-8 40 8 24Z', TEAL) + P('M8 24C24 40 22 66 8 94 14 66 14 44 8 24Z', TEAL_E)


def abrigo():
    """O chuvasqueiro da nena. Orixe: o colgadoiro."""
    s = P('M-14 6Q0-6 14 6L40 30 30 46 22 40 28 98H-28L-22 40-30 46-40 30Z', MOST) + P('M14 6 40 30 30 46 22 40 28 98H8L10 12Z', MOST_E, ' opacity=".7"')
    return s + liña('M0 6V96', MOST_E, 3) + ''.join(C(-5, y, 3, NATA) for y in (30, 52, 74)) + liña('M-9 4Q0 12 9 4', FERRO_E, 4)


def manta(aberta=False):
    """A tenda de campaña: unha manta de cadros por riba do brazo. Orixe: o brazo."""
    d = 'M-10-4Q4-14 18-4L118 168Q100 178 82 170 62 178 42 170 20 178-2 170-24 178-46 170-66 178-84 168Z'
    s = P(d, '#a3a86c') + corta(P(d, '#000'), liña('M-90 40H130M-90 86H130M-90 132H130M4-20-30 190M4-20 38 190M4-20-78 190M4-20 86 190', '#c2c78c', 7))
    return s + P('M4 34C14 90 34 136 50 172H-42C-26 136-6 90 4 34Z', '#35503f')


def manta_dobrada():
    return R(-44, -34, 88, 34, '#a3a86c', 9) + liña('M-26-32V-2M0-32V-2M26-32V-2', '#c2c78c', 6, butt) + liña('M-42-17H42', '#7f864c', 4)


PEZAS = dict(caixa=(caixa_g, 50), frasco=(frasco, 62), prato=(prato_g, 47), libro=(libro_g, 17), espertador=(espertador, 57), tetera=(tetera, 50), balon=(balon, 54), maceta=(maceta, 74), bufanda=(bufanda, 0), taza=(taza_c, 0), paraugas=(paraugas_c, 0))
OITO = ('libro', 'espertador', 'tetera', 'balon', 'maceta', 'taza', 'bufanda', 'paraugas')
TORTO = {'caixa': (0, -2), 'frasco': (-5, -5), 'prato': (-12, -9), 'maceta': (-24, -15), 'libro': (2, 3), 'espertador': (6, 6), 'tetera': (15, 10), 'balon': (27, 14), 'taza': (0, 0), 'bufanda': (0, 0), 'paraugas': (0, 0)}


def _pila():
    p = {'bufanda': (0, -210), 'taza': (-122, -224), 'paraugas': (126, -308)}
    for x, cousas in ((-182, ('caixa', 'frasco', 'prato', 'maceta')), (184, ('libro', 'espertador', 'tetera', 'balon'))):
        y = -231
        for q in cousas:
            p[q] = (x, y)
            y -= PEZAS[q][1] - (12 if q == 'prato' else 0)
    return p


PILA = _pila()


def morea(cousas, torto=0):
    s = ''
    for q in cousas:
        (x, y), (dx, r) = PILA[q], TORTO[q]
        s += G(n1(x + dx * torto), y, PEZAS[q][0](), rot=n1(r * torto))
    return s


GALLETAS = ('caixa', 'frasco', 'prato')
TODO = GALLETAS + OITO[:4] + ('maceta', 'bufanda', 'taza', 'paraugas')


# ====================== Os demais ======================
def pluma():
    """Orixe: o medio."""
    return P('M-34 6C-22-14 8-20 38-10 24 8-6 16-34 6Z', '#fffdf6') + P('M-34 6C-6 16 24 8 38-10 14 0-10 4-34 6Z', PLUMA) + liña('M-46 9C-20 6 8 2 30-6', '#7f9d9f', 2.6)


OLLO_G = C(9, -7, 5.2, T)


def gaivota_p(olla='aberto'):
    """A gaivota común, que tamén pode pechar os ollos ou mirar cara a algo."""
    n = {'aberto': OLLO_G, 'pechado': liña('M2-6q7 6 14 0', T, 3), 'arriba': C(8, -6, 9.5, '#fff') + C(10, -9, 5, T), 'prato': C(8, -6, 10.5, '#fff') + C(9, -5, 4, T)}[olla]
    return gaivota_c().replace(OLLO_G, n)


def cangrexo_p(estado='pechado', b='sorriso', costas=False):
    """O cangrexo cos ollos pechados ou felices. costas: visto por detrás, cos ollos virados cara a nós."""
    s = cangrexo(0, b)
    arcos = {'pechado': 'M-20-68q7 6 14 0M6-68q7 6 14 0', 'feliz': 'M-20-65q7-8 14 0M6-65q7-8 14 0'}
    s = re.sub(r'<g class="meniñas">.*?</g>', liña(arcos[estado], T, 3) if estado in arcos else r'\g<0>', s)
    if costas:
        s = s.replace(liña('M-10-26q10 9 20 0', T, 3), '').replace(liña('M-9-20q9-8 18 0', T, 3), '')
        s += liña('M-30-22Q0-8 30-22M-34-34Q0-22 34-34', CORAL_E, 3.4, ' opacity=".7"')
    return s


def polbo_p(estado='aberto', b='sorriso', brazos=()):
    """Orixe: a base do corpo."""
    e = 'durmido' if estado == 'pechado' else estado
    return ''.join(tentaculo(d, w=14) for d in brazos) + polbo_cabeza() + ollos_polbo(e) + boca(0, -44, b, 1.1)


REPOUSO = ('M-20-16C-50-14-66 0-86-8', 'M-26-24C-62-34-80-18-98-26', 'M20-16C50-14 66 0 86-8', 'M26-24C62-34 80-18 98-26', 'M-12-10C-22 2-38 2-48-2', 'M12-10C22 2 38 2 48-2')


def nena_p(ollos='abertos', b='sorriso', esq=(-34, -64, -36, -50), der=(34, -64, 36, -50), dx=0):
    return crianza(P1, 'mono', CAST, TEAL, CORAL_E, esq=esq, der=der, dx=dx, boca=b, ollos=ollos)


def rato(estado='mira'):
    """O veciño do rodapé: está en todas as páxinas. Mira á dereita. Orixe: o chan."""
    P_, P_E = '#a08d7c', '#86746a'
    if estado == 'dorme':
        return liña('M-22-4C-38-2-36-16-26-14', '#d9a08c', 3) + P('M-24 0C-28-26 24-30 28-4L26 0Z', P_) + C(14, -19, 8, P_E) + C(14, -19, 4.5, '#d9a08c') + liña('M17-9q4 3 7 0', T, 2.2) + C(29, -4, 2.6, T)
    s = liña('M-18-5C-40-2-42-20-32-26', '#d9a08c', 3) + P('M-22 0C-26-28 0-34 10-24L18 0Z', P_) + P('M0-34C10-42 30-32 36-22 30-14 10-14 0-20Z', P_) + C(2, -37, 8.5, P_E) + C(2, -37, 5, '#d9a08c') + C(19, -29, 2.6, T) + C(36, -22, 3, T)
    s += liña('M-10 0h10M8 0h9', '#d9a08c', 4)
    return s + (galleta(26, -8, 9, False) + liña('M12-14l9 4', P_E, 4) if estado == 'galleta' else '')


# ====================== O cuarto ======================
CHAN_Y = 600


def teito(x, cor):
    """O que só se ve nun móbil de pé: unha lámpada e unha barra con cousas penduradas, na cor da parede."""
    s = liña(f'M{x - 210} -900V-96M{x + 210} -900V-96M{x - 240} -96H{x + 240}', cor, 9) + liña(''.join(f'M{x + a} -96v{b}' for a, b in ((-190, 74), (-120, 30), (-40, 66), (130, 30), (200, 78))), cor, 7)
    s += C(x - 190, 6, 32, cor) + P(f'M{x - 162}-66H{x - 78}Q{x - 80}-18 {x - 120}-18T{x - 162}-66Z', cor) + elipse(x - 40, -14, 17, 24, cor) + R(x + 92, -68, 76, 52, cor, 12) + P(f'M{x + 200}-28L{x + 226} 22H{x + 174}Z', cor)
    return s + liña(f'M{x + 40} -900V48', FERRO_E, 4) + P(f'M{x - 18} 96C{x - 14} 60 {x + 14} 44 {x + 40} 44S{x + 94} 60 {x + 98} 96Z', CORAL) + P(f'M{x + 40} 44C{x + 66} 44 {x + 94} 60 {x + 98} 96H{x + 66}Q{x + 64} 60 {x + 40} 44Z', CORAL_E, ' opacity=".7"') + P(f'M{x + 22} 96a18 18 0 0 0 36 0Z', '#fdebc0')


def cociña(parede, papel, mad=MAD, zocalo=NATA, raia='#c08f4e', x=600):
    """A cociña de Miudiños: parede lisa, unha franxa de azulexos e o chan de táboas. x: o medio do que se ve."""
    s = R(-1500, -900, 4200, 1600, parede) + (teito(x, papel) if x else '') + R(-1500, 470, 4200, 130, papel) + R(-1500, 462, 4200, 9, zocalo, 0, ' opacity=".75"')
    s += liña(''.join(f'M{x} 474V584' for x in range(-460, 1700, 56)) + 'M-1500 528H2700', parede, 3, ' opacity=".8"')
    return s + chan(CHAN_Y, mad, zocalo).replace('#c08f4e', raia)


def burato(dentro=''):
    """A porta da casa do rato, no rodapé. Orixe: o chan."""
    return P('M-30 0V-22a30 30 0 0 1 60 0V0Z', '#4a3527') + dentro


def andel_r(x, y, w=190, c=MAD):
    return R(x - w / 2, y, w, 12, c, 5) + liña(f'M{x - w / 2 + 22} {y + 12}v14M{x + w / 2 - 22} {y + 12}v14', MAD_E, 7)


def ganchos(x, y):
    """O taboleiro onde colgaban as cousas de cociña. Quedou só o debuxo do que falta: diso está feito o robot."""
    t = f' fill="none" stroke="{MAD_E}" stroke-width="4" stroke-dasharray="9 8"'
    s = R(-128, 0, 256, 118, '#e6c48c', 8) + ''.join(C(a, 16, 4, MAD_E) for a in (-86, -18, 32, 88))
    s += f'<path d="M-118 46C-118 92-54 92-54 46Z"{t}/><path d="M-36 34H0L-14 62V84H-22V62Z"{t}/><ellipse cx="32" cy="38" rx="9" ry="13"{t}/><path d="M32 52V98"{t}/><path d="M66 40H112V88Q112 98 102 98H76Q66 98 66 88Z"{t}/>'
    return G(x, y, s)


# ---------- 0. Portada ----------
def l0(alt):
    s = cociña(MENTA, '#5f9c8c', '#497f72', '#86bcad', '#3f7165', x=0) + C(622, 392, 226, MENTA_C) + andel_r(300, 268, 210, MENTA_E).replace(MAD_E, '#437a6c') + andel_r(1010, 250, 230, MENTA_E).replace(MAD_E, '#437a6c')
    s += ''.join(P('M-26-44H26V-8Q26 0 18 0H-18Q-26 0-26-8Z', MENTA_E, f' transform="translate({x} {y}) scale({e})"') for x, y, e in ((250, 268, 1), (318, 268, 1.3), (950, 250, 1.2), (1024, 250, .9), (1078, 250, 1.3)))
    brazos = SOSTEN(-1) + brazo_r(1, 176, -222, 10, 186, -128)
    diante = morea(('caixa', 'frasco', 'prato', 'maceta'), .8) + morea(('taza',))
    s += G(906, 668, rato('galleta'), 1.15)
    s += elipse(620, 672, 130, 13, '#2f5f54', ' opacity=".45"') + G(620, 672, g(robot(cara_r('abertos', 'recta', dx=8, dy=1, cellas=-5), brazos, dous_botons(), diante), 'protagonista'), 1.1)
    return lamina(s, alt, (356, 196, 504, 500), (336, 178, 620, 522))


# ---------- 1. Un botón ----------
def l1(alt):
    s = cociña('#b5d6c8', '#a3cabb') + ganchos(352, 214) + andel_r(890, 356, 170) + G(850, 356, cunca(CORAL)) + G(904, 356, caixa_g(), .8) + G(946, 356, cunca(MOST), .9)
    s += G(900, 600, burato(G(4, 0, rato('mira'), .92)))
    s += g(''.join(liña(f'M{n1(600 + 236 * math.cos(math.radians(a)))} {n1(440 + 236 * math.sin(math.radians(a)))}L{n1(600 + 274 * math.cos(math.radians(a)))} {n1(440 + 274 * math.sin(math.radians(a)))}', NATA, 9) for a in (-160, -142, -124, -56, -38, -20)), 'despois tarde raios-1')
    brazos = caras('brazos', CAIDO(-1) + CAIDO(1), ARRIBA(-1) + ARRIBA(1))
    face = caras('robot', cara_r('pechados', 'recta', cellas=0), cara_r('felices', 'aberta', cellas=4, k=2.6))
    s += elipse(600, 674, 120, 12, '#8f5f31', ' opacity=".3"') + G(600, 674, robot(face, brazos), 1.06)
    s += berro(762, 290, SI() + '!' if SI() == 'SI' else '¡' + SI() + '!', 96, rot=7, cls='despois tarde grito')
    return lamina(s, alt, (330, 188, 560, 512))


# ---------- 2. As galletas ----------
BOT_2 = (712, 676, .98)


def na_man(q, sitio, de, bx, by, e):
    """Unha cousa que vai parar ao robot: de onde sae (en medidas da lámina) e onde queda (nas del)."""
    x, y = PILA[q]
    r = sitio[2] if len(sitio) > 2 else 0
    k = sitio[3] if len(sitio) > 3 else 1
    return actor(f'cousa-{q}', ((n1f((sitio[0] - bx) / e), n1f((sitio[1] - by) / e), r, round(k / e, 3)), (x, y)), PEZAS[q][0](), 'cousa')


n1f = lambda v: round(v, 1)


def l2(alt):
    x, y, e = BOT_2
    s = cociña('#f6c5a8', '#efb394', x=536) + andel_r(1010, 300, 200) + G(960, 300, tetera()) + G(1030, 300, cunca(TEAL)) + andel_r(150, 270, 200)
    s += G(560, 600, burato()) + G(560, 604, rato('mira'), .9)
    s += elipse(x, y, 112, 11, '#8f5f31', ' opacity=".3"') + elipse(352, 678, 74, 9, '#8f5f31', ' opacity=".25"')
    s += G(356, 676, g(g(gaivota_p('arriba'), 'antes') + g(gaivota_p('aberto'), 'despois'), 'gaiv'), 1.34)
    face = caras('robot', cara_r('abertos', 'sorriso', dx=-9, dy=5), cara_r('abertos', 'o', dx=-10, dy=-1, cellas=3), cara_r('felices', 'sorriso', cellas=3))
    cousas = ''.join(na_man(q, sitio, 0, x, y, e) for q, sitio in zip(GALLETAS, ((310, 688), (420, 690), (222, 690))))
    s += G(x, y, robot(face, SOSTEN(-1) + CAIDO(1), diante=g(cousas, 'cousas')), e)
    s += letras('si', 838, 300, si() + '!' if si() == 'si' else '¡' + si() + '!', 62, VERM, 8, '#fffaec')
    s = lamina(s, alt, (196, 232, 680, 468))
    return s.replace('<svg ', f'<svg data-robot="{x} {y} {e}" ', 1)


# ---------- 3. As costas do cangrexo ----------
BOT_3, CR_3, EIXE_M = (452, 676, .96), (806, 684, 1.62), (104, -96)


def camiño_brazo(x, y):
    return f'M{OMBRO[0]} {OMBRO[1]}Q{n1((OMBRO[0] + x) / 2 + 10)} {n1(min(y, OMBRO[1]) - 96)} {n1(x)} {n1(y)}'


def l3(alt):
    x, y, e = BOT_3
    s = cociña('#a9d0cf', '#97c2c2') + andel_r(1040, 300, 210) + G(1000, 300, maceta()) + G(1064, 300, frasco()) + G(170, 600, burato())
    s += elipse(x, y, 112, 11, '#8f5f31', ' opacity=".3"') + elipse(CR_3[0], CR_3[1], 116, 11, '#8f5f31', ' opacity=".3"')
    # o rato, que tamén ten comechón
    s += G(646, 690, g(rato('mira'), 'rasca-r'), 1)
    s += G(CR_3[0], CR_3[1], g(caras('cangrexo', cangrexo_p('', 'triste', True), cangrexo_p('feliz', 'sorriso', True)), 'cangrexo-3'), CR_3[2])
    # onde lle proe: preto, abaixo, arriba e xusto aí
    puntos = [((px - x) / e, (py - y) / e) for px, py in ((650, 560), (738, 636), (764, 584), (750, 612))]
    fx, fy = puntos[-1]
    brazo = g(mangueira(camiño_brazo(fx, fy), cls='tubo') + g(G(0, 0, man_r(), rot=118), 'man-3', f' style="transform:translate({n1(fx)}px,{n1(fy)}px)"'), 'brazo-3')
    face = caras('robot', cara_r('abertos', 'sorriso', dx=9, dy=4), cara_r('forza', 'recta', cellas=-3), cara_r('abertos', 'sorriso', dx=10, dy=5, cellas=3))
    mx, my = EIXE_M
    manivela = C(mx, my, 17, FERRO_E) + g(liña('M0 0H52', FERRO, 13) + C(0, 0, 9, LATA) + liña('M52-3V8', MOST_E, 24) + C(52, -2, 15, MOST) + C(47, -7, 4, '#f8cf77'), 'manivela', f' style="transform:translate({mx}px,{my}px) rotate(24deg)"')
    s += G(x, y, robot(face, SOSTEN(-1), diante=morea(GALLETAS) + manivela), e) + G(x, y, brazo, e)
    s += letras('1', 720, 430, '?', 70, '#2f7479', -8, '#fffaec') + letras('2', 900, 430, '?', 70, '#2f7479', 9, '#fffaec')
    s += g(liña('M716 520q-14-16-10-34M892 516q16-14 14-34M740 494q-8-14-2-28M868 488q10-12 6-28', NATA, 6), 'despois tarde gusto')
    s = lamina(s, alt, (252, 244, 690, 456))
    return s.replace('<svg ', f'<svg data-robot="{x} {y} {e}" data-eixe="{mx} {my}" data-trazado="{";".join(f"{n1(a)} {n1(b)}" for a, b in puntos)}" ', 1)


# ---------- 4. O polbo ----------
BOT_4, PO_4 = (424, 678, .86), (806, 678)
PUNTAS = {'libro': (-116, -46), 'espertador': (-128, -118), 'tetera': (-104, -200), 'balon': (-36, -240), 'maceta': (44, -240), 'taza': (100, -206), 'bufanda': (112, -110), 'paraugas': (118, -66)}


def l4(alt):
    x, y, e = BOT_4
    px, py = PO_4
    s = cociña('#f5d38f', '#eec373') + andel_r(1090, 280, 200) + andel_r(140, 300, 200) + G(120, 300, cunca(CORAL)) + G(1060, 600, burato())
    s += elipse(x, y, 100, 10, '#8f5f31', ' opacity=".3"') + elipse(px, py, 96, 10, '#8f5f31', ' opacity=".3"')
    brazos = [f'M{n1(a * .16)} -26C{n1(a * .62)} {n1(-4 + b * .1)} {n1(a * 1.12)} {n1(b * .45)} {a} {b}' for a, b in PUNTAS.values()]
    s += G(px, py, g(polbo_p('aberto', brazos=brazos).replace(boca(0, -44, 'sorriso', 1.1), g(boca(0, -44, 'o', 1.1), 'antes') + g(boca(0, -42, 'aberta', 1.1), 'despois')), 'polbo-4'), 1)
    face = caras('robot', cara_r('abertos', 'recta', dx=9, dy=0, cellas=3), cara_r('pratos', 'dentes', dx=4, cellas=7), cara_r('pratos', 'ondas', dx=0, cellas=8))
    cousas = ''
    for q in OITO:
        a, b = PUNTAS[q]
        k = .82
        base = {'bufanda': 10, 'taza': 4, 'paraugas': 0}.get(q, 6)
        cousas += na_man(q, (px + a + (30 if q == 'bufanda' else 0), py + b + base, 0, k), 0, x, y, e)
    s += G(x, y, robot(face, SOSTEN(-1) + SOSTEN(1), diante=morea(GALLETAS) + g(cousas, 'cousas')), e)
    # o rato aproveita para pasar cunha culleriña ao lombo
    s += G(620, 690, g(liña('M-6-30 34-46', LATA_E, 4) + elipse(40, -48, 9, 6, LATA_E) + rato('mira'), 'pasa-r'), .92)
    s += ''.join(letras(str(k), a, b, si(), t, VERM, q, '#fffaec') for k, a, b, t, q in ((1, 560, 300, 60, 8), (2, 300, 262, 60, -8), (3, 548, 262, 60, 10), (4, 424, 262, 70, 0)))
    return lamina(s, alt, (232, 200, 712, 500))


# ---------- 5. Colgadoiro, escaleira e tenda ----------
BOT_5 = (590, 682, .82)


def escala_nena():
    """A nena, de puntas enriba do coador, xa chega ao globo."""
    return G(0, -424, g(nena_p(b='aberta', esq=(-30, -100, -26, -150), der=(32, -70, 40, -96)), 'nena-5'), .92)


def l5(alt, feitos=True):
    x, y, e = BOT_5
    s = cociña('#f0a583', '#e8957a', x=0) + andel_r(1100, 270, 190) + andel_r(110, 290, 190) + G(1090, 270, cunca(MOST))
    s += G(206, 600, burato(G(0, 0, rato('dorme'), .8)))
    s += elipse(x, y, 112, 11, '#8f5f31', ' opacity=".35"')
    # quen llo pide
    s += G(306, 684, gaivota_p('aberto'), .96)
    s += g(G(394, 582, abrigo(), .96, rot=6), 'pide pide-1')
    s += g(G(806, 684, nena_p(b='o', esq=(-34, -64, -36, -50), der=(-26, -104, -34, -138), dx=-4), 1.02), 'pide pide-2')
    s += g(G(912, 686, cangrexo_p('', 'sorriso')) + G(912, 612, manta_dobrada(), .9), 'pide pide-3')
    s += G(566, 178, g(liña('M0 34Q-8 66 2 92', T, 2.4, ' opacity=".55"') + elipse(0, 0, 29, 35, CORAL) + P('M-5 34h10l-5-6Z', CORAL_E) + liña('M-14-15q3-9 11-12', '#f3a58c', 4), 'globo-5'))
    face = caras('robot', cara_r('abertos', 'ondas', cellas=6), cara_r('forza', 'dentes', cellas=-4), cara_r('forza', 'ondas', cellas=5), cara_r('mareados', 'triste', cellas=9))
    orella = lambda q: g(fume([(q * a, b, r) for a, b, r in ((126, -330, 10), (131, -356, 15), (124, -390, 20), (134, -434, 26))]), f'fume-o o{q}')
    diante = morea(TODO, 1) + g(G(-120, -164, abrigo(), .98), 'peza-1') + g(escala_nena(), 'peza-2') + g(G(134, -152, manta() + g(G(4, 164, cangrexo_p('', 'sorriso'), .62), 'dentro-t'), .94), 'peza-3')
    s += G(x, y, robot(face, SOSTEN(-1) + SOSTEN(1), diante=diante, atras=orella(-1) + orella(1)), e)
    s += ''.join(letras(str(k), a, b, texto, t, VERM, q, '#fffaec') for k, a, b, texto, t, q in ((1, 742, 372, si(), 84, 8), (2, 762, 356, si(), 58, 5), (3, 756, 350, si() + '…', 40, 2)))
    return lamina(s, alt, (252, 138, 716, 562))


# ---------- 6. O botón atascado ----------
BOT_6 = (596, 790, 1.34)


def resorte(dx, dy, n=9, ancho=10):
    """O que hai entre o botón e a súa tapa. conto15.js fai as mesmas contas mentres se tira."""
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    return f'M{BOTON[0]} {BOTON[1]}' + ''.join(f'L{n1(BOTON[0] + dx * k / n - uy * ancho * (-1) ** k)} {n1(BOTON[1] + dy * k / n + ux * ancho * (-1) ** k)}' for k in range(1, n))


def l6(alt):
    x, y, e = BOT_6
    s = R(-1500, -900, 4200, 1800, '#ec9a7a')
    s += g(''.join(P(f'M{x} 470L{n1(x + 1900 * math.cos(math.radians(a)))} {n1(470 + 1900 * math.sin(math.radians(a)))} {n1(x + 1900 * math.cos(math.radians(a + 9)))} {n1(470 + 1900 * math.sin(math.radians(a + 9)))}Z', '#f6bb96') for a in range(0, 360, 18)), 'despois tarde raios-6')
    face = caras('robot', cara_r('abertos', 'ondas', dx=0, dy=9, cellas=8), cara_r('forza', 'dentes', cellas=6), cara_r('pratos', 'O', cellas=10, k=2.3), cara_r('abertos', 'recta', dx=0, dy=0, cellas=-4))
    bx, by = BOTON
    # debaixo do «Si» había outro
    botons = C(bx, by + 2, 42, FERRO_E) + C(bx, by + 2, 37, FERRO)
    botons += f'<path class="resorte" d="{resorte(66, 12)}" fill="none" stroke="{LATA_E}" stroke-width="5"/>' + g(boton_r(bx, by, 34, NON(), CORAL, CORAL_E, fondo=False), 'despois tarde oculto-6')
    botons += g(boton_r(0, 0, 34, SI(), fondo=False), 'tapa-6', f' style="transform:translate({bx + 66}px,{by + 12}px) rotate(24deg)"')
    s += G(x, y, robot(face, SOSTEN(-1) + SOSTEN(1), botons, morea(TODO, 1) + escala_nena()), e)
    # a pluma que faltaba, e quen a trae
    s += G(992, 306, g(gaivota_voa(False, 0), 'voa-6'), .86, flip=True) + G(902, 280, g(pluma(), 'pluma-6'), 1.05, rot=16)
    s += G(1010, 690, rato('mira'), 1.1, flip=True)
    s += berro(x, 330, '¡NO!' if NON() == 'NO' else 'NON!', 168, rot=-4, cls='despois tarde grito')
    s += letras('clonc', 806, 640, 'clonc', 44, '#a8432a', 8, '#fffaec') + letras('ñic', 420, 660, 'ñic', 40, '#a8432a', -8, '#fffaec')
    s = lamina(s, alt, (316, 190, 640, 510))
    return s.replace('<svg ', f'<svg data-robot="{x} {y} {e}" data-boton="{bx} {by}" ', 1)


# ---------- 7. Todos cos ollos pechados ----------
BOT_7 = (596, 676, .8)


def l7(alt):
    x, y, e = BOT_7
    s = cociña('#b9ccb4', '#a9bfa3') + andel_r(1110, 290, 180) + andel_r(90, 280, 190) + G(100, 280, frasco())
    s += elipse(x, y, 112, 11, '#8f5f31', ' opacity=".3"') + G(1000, 600, burato())
    pola = lambda q, a, b: caras(q, a, b)
    s += G(338, 676, pola('gaivota', gaivota_p('pechado'), gaivota_p('prato')), 1.06)
    s += G(862, 676, pola('polbo', polbo_p('pechado', 'ondas', REPOUSO), polbo_p('asustado', 'o', REPOUSO)), 1.04)
    face = caras('robot', cara_r('forza', 'ondas', cellas=8), cara_r('abertos', 'recta', dx=-6, dy=4, cellas=6), cara_r('abertos', 'sorriso', dx=9, dy=11, cellas=2))
    tenta = pola('nena', nena_p('pechados', 'o', (-34, -86, -14, -114), (34, -86, 14, -114)), nena_p('abertos', 'sorriso', (-34, -64, -36, -50), (34, -64, 36, -50)))
    tenda = G(134, -152, manta() + G(4, 164, pola('cangrexo', cangrexo_p('pechado', 'triste'), cangrexo_p('', 'sorriso')), .62), .94)
    s += G(x, y, robot(face, SOSTEN(-1) + SOSTEN(1), dous_botons(), morea(TODO, 1) + G(-120, -164, abrigo(), .98) + G(0, -424, tenta, .92) + tenda), e)
    s += actor('pluma', ((760, 226, 14), (846, 340, -24), (462, 452, 26), (496, 674, -6)), g(pluma(), 'pluma-7'))
    s += G(424, 692, g(rato('dorme'), 'antes') + g(rato('mira'), 'despois'), .9)
    s += letras('plof', 512, 652, 'plif', 26, '#5d6a34', 8, '#fffaec')
    return lamina(s, alt, (240, 176, 712, 524))


# ---------- 8. Non, non e non ----------
BOT_8 = (448, 676, .98)


def pixama():
    """Pendurado dunha percha. Orixe: o gancho."""
    s = liña('M0 14V6q8-2 7-9T-3-6', FERRO_E, 4) + P('M-15 14H15L42 32 34 50 24 46V84H-24V46L-34 50-42 32Z', AUGA) + corta(P('M-15 14H15L42 32 34 50 24 46V84H-24V46L-34 50-42 32Z', '#000'), liña('M-28 10V90M-14 10V90M0 10V90M14 10V90M28 10V90', NATA, 4)) + P('M-23 84H23L26 144H5L0 104-5 144H-26Z', AUGA) + corta(P('M-23 84H23L26 144H5L0 104-5 144H-26Z', '#000'), liña('M-20 80V150M-8 80V150M8 80V150M20 80V150', NATA, 4))
    return s


def fiestra_lua():
    s = R(-78, -78, 156, 156, PAREDE, 12) + R(-66, -66, 132, 132, '#2d5068', 5) + C(8, -4, 32, '#fdf0cf') + C(0, -12, 5, '#efdcae') + C(18, 6, 7, '#efdcae')
    return s + astro(-44, -40, 8) + astro(46, 42, 7) + astro(-40, 36, 5) + R(-88, 70, 176, 13, NATA, 5)


def l8(alt):
    x, y, e = BOT_8
    s = cociña('#86a7b5', '#7898a8', '#b98f5c', '#e8e2cf', '#a57c48', x=604)
    s += G(792, 316, fiestra_lua(), .94) + G(642, 252, g(pixama(), 'colga-8'), .96) + G(1060, 600, burato())
    s += elipse(x, y, 112, 11, '#6b4c2c', ' opacity=".35"')
    s += G(784, 680, mesa(292, 104, CORAL))
    s += G(864, 568, P('M-52-34H52Q50 0 20 0H-20Q-50 0-52-34Z', NATA) + P('M52-34Q50 0 20 0H4Q34-6 34-34Z', '#e2cfa3') + elipse(0, -35, 52, 9, '#d98f3a') + G(4, -48, vapor(), .9)) + G(728, 570, prato(84, AUGA))
    bolla = lambda a, b, t, q: ruido(a, b, non(), t, NATA, q)
    s += g(bolla(576, 262, 34, -10) + bolla(902, 262, 34, 10) + bolla(800, 512, 34, -8), 'nons')
    brazos = caras('brazo', XERRA(1), brazo_r(1, 176, -204, 40, 172, -120), brazo_r(1, 112, -206, -62, 196, -136))
    face = caras('robot', cara_r('medio', 'recta', dx=8, dy=0, cellas=-3), cara_r('pechados', 'aberta', cellas=-6, k=2.4), cara_r('abertos', 'recta', dx=10, dy=5, cellas=5), cara_r('felices', 'aberta', cellas=6, k=2.4))
    s += G(x, y, robot(face, XERRA(-1), dous_botons()), e)
    s += G(x, y, brazos, e)
    mordida = galleta(0, 0, 25, False) + C(-24, -8, 9, ESM) + C(-20, 7, 8, ESM)
    s += actor('galleta', ((728, 548, 0, 1), (640, 470, 24, 1), (486, 452, -8, 1)), caras('galleta', galleta(0, 0, 25, False), mordida), 'galleta-8')
    s += g(''.join(C(a, b, r, '#dba765') for a, b, r in ((456, 486, 4), (486, 494, 3), (470, 510, 3.4), (500, 480, 3))), 'despois tarde migas')
    s += letras('non', 424, 306, '¡No!' if NON() == 'NO' else 'Non!', 100, '#fffaec', -6, VERM)
    s += berro(304, 350, si(), 40, NATA, -12, 'despois tarde sis s1', VERM) + berro(318, 298, si(), 50, NATA, -4, 'despois tarde sis s2', VERM) + berro(368, 252, si(), 60, NATA, 6, 'despois tarde sis s3', VERM)
    s += G(560, 690, g(rato('mira'), 'antes tarde') + g(rato('galleta'), 'despois tarde'), .95)
    s = lamina(s, alt, (264, 196, 680, 504))
    return s.replace('<svg ', f'<svg data-boca="{n1(x + 20)} {n1(y - 234 * e)}" ', 1)


# ---------- 9. Dous botóns ----------
BOT_9 = (600, 672, 1)


def l9(alt):
    x, y, e = BOT_9
    s = cociña('#a8c9a6', '#98bb98') + andel_r(1090, 270, 190) + andel_r(120, 280, 190) + C(600, 420, 214, '#b9d6b4')
    # agora cada quen leva o seu
    s += elipse(336, 622, 70, 8, '#8f5f31', ' opacity=".25"') + G(322, 620, gaivota_p('arriba'), 1) + G(372, 485, caixa_g(), .8, rot=3) + G(374, 446, frasco(), .8, rot=-5)
    brazos = [f'M{n1(a * .16)} -26C{n1(a * .62)} {n1(-4 + b * .1)} {n1(a * 1.12)} {n1(b * .45)} {a} {b}' for a, b in PUNTAS.values()]
    s += elipse(864, 624, 80, 8, '#8f5f31', ' opacity=".25"') + G(864, 622, g(polbo_p('medio', 'sorriso', brazos) + G(0, -22, bufanda(), .66) + ''.join(G(PUNTAS[q][0], PUNTAS[q][1] + 5, PEZAS[q][0](), .8) for q in OITO if q != 'bufanda'), 'polbo-9'), .76)
    s += G(388, 690, g(cangrexo_p('feliz', 'sorriso'), 'cr-9'), .92) + g(G(449, 624, liña('M10-12-22 14M-22 14-34 16M-22 14-32 23M-22 14-26 27', LATA_E, 4.5)), 'garfo-9')
    s += G(800, 694, rato('dorme'), 1.05)
    s += elipse(x, y, 118, 11, '#8f5f31', ' opacity=".3"')
    face = caras('robot', cara_r('abertos', 'sorriso', dx=0, dy=6), cara_r('medio', 'recta', dx=0, dy=3, cellas=-5), cara_r('pechados', 'sorriso', cellas=3))
    brazo_e = lambda d: caras('brazo', CAIDO(-1), brazo_r(-1, -76, -106, 84, -178, -96), d)
    cox = g(G(0, 6, coxin('#e9ae3a', 156), 1.7) + liña('M-92-12Q0-2 92-12', MOST_E, 4), 'coxin-9 despois')
    corpo = g(corpo_r(dous_botons()) + g(cabeza_r(face), 'testa-r'), 'corpo-r')
    baixa = f'<g class="baixa" style="transform:translateY(16px)">{brazo_r(1, 116, -96, -104, 158, -136)}{corpo}{brazo_e(brazo_r(-1, -84, -66, 98, -170, -70))}</g>'
    s += G(x, y, cox + g(pernas(), 'de-pe antes tarde') + g(G(0, -6, pernas_sentado()), 'solas despois tarde') + baixa, e)
    s += letras('non', 760, 316, '¡No!' if NON() == 'NO' else 'Non!', 78, VERM, 8, '#fffaec')
    return lamina(s, alt, (262, 228, 696, 472))


# ---------- 10. O último non ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    oco = f'<circle cx="0" cy="-104" r="104"{traz}/><path d="M-100-76C-94-20-46 24 0 24S94-20 100-76"{traz}/><circle cx="0" cy="-90" r="136"{traz} opacity=".55"/>'
    oco = f'<svg class="debuxo" data-accion="452 352 296 292" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 592, oco, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    ro = G(92, 436, g(brazo_r(1, 142, -196, 36, 170, -110).replace(NATA, '#f6cfb6') + corpo_r(dous_botons()) + cabeza_r(cara_r('abertos', 'recta', dx=9, dy=0, cellas=4))))
    # crema sobre papel: por debaixo vai a mesma silueta cunha beira
    traza = f' stroke="{PLUMA}" stroke-width="9" stroke-linejoin="round"'
    corpo_g = P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA, traza) + G(50, -106, C(0, 0, 26, NATA, traza) + G(0, 2, CRISTA.replace(NATA, PLUMA).replace('stroke-width="5"', 'stroke-width="14"'), .82))
    ga = G(166, 176, corpo_g + gaivota_p('arriba'), 1.25, flip=True)
    po = G(98, 150, polbo_p('aberto', 'sorriso', ('M-20-16C-50-14-66-30-70-56', 'M20-16C50-14 66-30 70-56')), 1.05)
    cr = G(76, 96, cangrexo(0), 1)
    ra = G(44, 52, rato('galleta'), 1.1)
    pr = G(56, 66, prato_g(), 1.1)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-robot", 240, 330, ro)}{beira("b-gaivota", 230, 180, ga)}{beira("b-polbo", 200, 130, po)}{beira("b-cangrexo", 152, 100, cr)}{beira("b-rato", 96, 60, ra)}{beira("b-prato", 112, 70, pr)}</div>'


# ====================== Miniaturas ======================
def mini():
    """A cabeza do robot, para acompañar a ligazón da portada."""
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(23, 77, cabeza_r(cara_r("abertos", "sorriso", dx=5, dy=3)), .178), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: o robot, cos seus dous botóns."""
    s = R(0, 0, 200, 259, MENTA) + C(100, 122, 84, MENTA_C) + R(0, 214, 200, 45, '#497f72') + R(0, 214, 200, 5, '#86bcad')
    return s + G(100, 240, robot(cara_r('abertos', 'recta', dx=8, dy=3, cellas=-4), XERRA(-1) + XERRA(1), dous_botons()), .46)


def marcador():
    """O progreso: o robot, que vai andando e deixa migas detrás."""
    d = R(-6, -5, 4, 5, LATA_E, 1) + R(2, -5, 4, 5, LATA_E, 1) + P('M-8-1H-1V0H-8ZM1-1H8V0H1Z', TEAL_E, f' stroke="{TEAL_E}" stroke-width="1.4"') + R(-7, -11, 14, 7, ESM, 2) + R(-7.5, -11.5, 15, 2, TEAL_E, 1) + C(-2.6, -7.2, 1.7, MOST) + C(2.6, -7.2, 1.7, CORAL)
    d += R(-7.5, -19, 15, 7.5, ESM_E, 2) + P('M-9-17.5C-9-22-4-23.5 0-23.5S9-22 9-17.5Z', LATA_E) + P('M-7.500-16-11-18V-12L-7.500-14ZM7.500-16 11-18V-12L7.500-14Z'.replace('.500', '.5'), CORAL) + C(-3, -15, 1.9, NATA) + C(3, -15, 1.9, NATA) + C(-2.4, -15, 1.1, T) + C(3.6, -15, 1.1, T)
    return f'<svg class="robotiño" viewBox="-20 -24 40 26" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Un robot feito con cousas da cociña, cun coador de casco e dous funís de orellas. Nunha man leva unha torre de galletas; coa outra di que pares. No corpo ten dous botóns', 'Un robot hecho con cosas de la cocina, con un colador de casco y dos embudos de orejas. En una mano lleva una torre de galletas; con la otra dice que pares. En el cuerpo tiene dos botones'), (), (), ()),
    ('boton', 1, ('Nunha cociña, un robot durmido cun só botón no medio do corpo. Na parede, un taboleiro co debuxo das cousas que faltan: un coador, un funil, unha culler e unha pota', 'En una cocina, un robot dormido con un solo botón en medio del cuerpo. En la pared, un tablero con el dibujo de las cosas que faltan: un colador, un embudo, una cuchara y una olla'),
     ('Había un robot feito para axudar. Só tiña un botón.', 'Había un robot hecho para ayudar. Solo tenía un botón.'), ('Preme o botón', 'Pulsa el botón'),
     ('O botón dicía «Si». O robot, tamén.', 'El botón decía «Sí». El robot, también.')),
    ('galletas', 3, ('Unha gaivota despeiteada mira para o robot. Ten diante unha caixa, un frasco e un prato, todos cheos de galletas', 'Una gaviota despeinada mira al robot. Tiene delante una caja, un frasco y un plato, todos llenos de galletas'),
     ('—Sostesme as galletas? —preguntou a gaivota.', '—¿Me sujetas las galletas? —preguntó la gaviota.'), ('Dálle as galletas', 'Dale las galletas'),
     ('—Si —dixo o robot. Á gaivota esqueceulle dicir ata cando.', '—Sí —dijo el robot. A la gaviota se le olvidó decir hasta cuándo.')),
    ('costas', 3, ('O robot leva as galletas nunha man. Diante ten o cangrexo, virado de costas. Ao lado do botón, o robot ten unha manivela', 'El robot lleva las galletas en una mano. Delante tiene al cangrejo, vuelto de espaldas. Al lado del botón, el robot tiene una manivela'),
     ('O cangrexo quería que lle rascase as costas.', 'El cangrejo quería que le rascase la espalda.'), ('Dálle á manivela', 'Dale a la manivela'),
     ('—Máis abaixo. Máis arriba. Aí. E o robot, que si.', '—Más abajo. Más arriba. Ahí. Y el robot, que sí.')),
    ('polbo', 4, ('Un polbo leva algo en cada brazo: un libro, un espertador, unha teteira, un balón, unha maceta, unha cunca, unha bufanda e un paraugas. O robot xa ten unha man ocupada', 'Un pulpo lleva algo en cada brazo: un libro, un despertador, una tetera, un balón, una maceta, una taza, una bufanda y un paraguas. El robot ya tiene una mano ocupada'),
     ('O polbo tiña oito brazos e os oito ocupados.', 'El pulpo tenía ocho brazos y los ocho ocupados.'), ('Bótalle unha man', 'Échale una mano'),
     ('Si, si, si, si, si, si, si e si.', 'Sí, sí, sí, sí, sí, sí, sí y sí.')),
    ('percha', 3, ('O robot, cargado ata arriba e torto. Arredor agardan a gaivota cun chuvasqueiro, a nena do moño, que sinala un globo moi alto, e o cangrexo cunha manta', 'El robot, cargado hasta arriba y torcido. Alrededor esperan la gaviota con un chubasquero, la niña del moño, que señala un globo muy alto, y el cangrejo con una manta'),
     ('Tamén facían falta un colgadoiro, unha escaleira e unha tenda de campaña.', 'También hacían falta un perchero, una escalera y una tienda de campaña.'), ('Preme outra vez', 'Pulsa otra vez'),
     ('—Si… —dixo. E botou fume polas orellas.', '—Sí… —dijo. Y echó humo por las orejas.')),
    ('atasco', 1, ('O robot, moi de preto e cargado de cousas, mira o seu botón, que quedou afundido. A gaivota achégase voando cunha pluma', 'El robot, muy de cerca y cargado de cosas, mira su botón, que se ha quedado hundido. La gaviota se acerca volando con una pluma'),
     ('Só faltaba unha pluma. Pero o botón quedou atascado.', 'Solo faltaba una pluma. Pero el botón se quedó atascado.'), ('Tira do botón', 'Tira del botón'),
     ('—Non —dixo o robot.', '—No —dijo el robot.')),
    ('ollos', 3, ('Todos teñen os ollos ben pechados: a gaivota, o polbo, a nena enriba do robot, o cangrexo na súa tenda e o propio robot, con todo aínda nas mans. No aire queda a pluma', 'Todos tienen los ojos bien cerrados: la gaviota, el pulpo, la niña encima del robot, el cangrejo en su tienda y el propio robot, con todo aún en las manos. En el aire queda la pluma'),
     ('Todos pecharon os ollos, por se acaso.', 'Todos cerraron los ojos, por si acaso.'), ('Abre un ollo', 'Abre un ojo'),
     ('Non pasou nada. Só caeu a pluma.', 'No pasó nada. Solo se cayó la pluma.')),
    ('galleta', 1, ('É de noite. O robot, coas mans na cadeira e dous botóns no corpo, dálles as costas a un prato de sopa, a un pixama e á lúa. Na mesa queda unha galleta', 'Es de noche. El robot, con las manos en la cadera y dos botones en el cuerpo, no quiere saber nada de un plato de sopa, de un pijama ni de la luna. En la mesa queda una galleta'),
     ('Encantoulle a palabra. Díxolles que non á sopa, ao pixama e á lúa. —Unha galleta?', 'Le encantó la palabra. Les dijo que no a la sopa, al pijama y a la luna. —¿Una galleta?'), ('Ofrécella', 'Ofrécesela'),
     ('—Non. …Si. Si, si, si.', '—No. …Sí. Sí, sí, sí.')),
    ('dous', 1, ('O robot, de pé, ensina os seus dous botóns. Detrás, a gaivota leva as súas galletas, o polbo leva as súas oito cousas e o cangrexo ráscase cun garfo', 'El robot, de pie, enseña sus dos botones. Detrás, la gaviota lleva sus galletas, el pulpo lleva sus ocho cosas y el cangrejo se rasca con un tenedor'),
     ('Agora tiña dous botóns.', 'Ahora tenía dos botones.'), ('Preme un', 'Pulsa uno'),
     ('Pero xa só os premía el. Puxo un coxín e sentou.', 'Pero ya solo los pulsaba él. Puso un cojín y se sentó.')),
    ('fin', 0, ('Unha páxina en branco co contorno dun botón. Polos bordos asoman o robot, a gaivota, o polbo, o cangrexo, un rato cunha galleta e un prato con máis', 'Una página en blanco con el contorno de un botón. Por los bordes asoman el robot, la gaviota, el pulpo, el cangrejo, un ratón con una galleta y un plato con más'),
     ('O último «non» non está aquí. Dicídeo vós. Quen lle di que non a unha galleta?', 'El último «no» no está aquí. Decidlo vosotros. ¿Quién le dice que no a una galleta?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    _lingua[0] = l
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O robot que aprendeu a dicir non', 'El robot que aprendió a decir no'),
    rotulo=('<span>O robot</span> <span>que aprendeu</span> <span>a dicir <b>non</b></span>', '<span>El robot</span> <span>que aprendió</span> <span>a decir <b>no</b></span>'),
    subtitulo=('Un conto para ler xuntos. Ou non.', 'Un cuento para leer juntos. O no.'),
    meta=(('O robot que aprendeu a dicir non | Un conto para ler xuntos', 'O robot que aprendeu a dicir non, un conto ilustrado para ler xuntos e premer botóns. Un robot feito para axudar só ten un botón, «Si», e todo o mundo ten algo que pedirlle.'),
          ('El robot que aprendió a decir no | Un cuento para leer juntos', 'El robot que aprendió a decir no, un cuento ilustrado para leer juntos y pulsar botones. Un robot hecho para ayudar solo tiene un botón, «Sí», y todo el mundo tiene algo que pedirle.')),
    compartir=('Portada do conto: un robot cun coador de casco leva unha torre de galletas nunha man e coa outra di que pares', 'Portada del cuento: un robot con un colador de casco lleva una torre de galletas en una mano y con la otra dice que pares'),
    cor='#5f9c8c',
    paxinas=PAXINAS, lamina=lamina_de, atopados={}, ruidos={}, ruidos_despois={'atasco': ('Non', 'No'), 'galleta': ('Non', 'No')},
    rematada={}, marcador=marcador, mini=mini, tras=tras)
