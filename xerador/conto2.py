"""«A mesa que non paraba de medrar»: os textos e as nove láminas. O reparto e a maqueta están en libro.py.

A protagonista é a mesa. Cada anaco é unha función, sempre coas mesmas medidas, e as láminas póñenos sempre na mesma
orde: mesa de mantel, caixa, táboa, porta, recuncho da manta, táboa de pasar, escaleira... Orixe de cada anaco: o canto
esquerdo da súa beira de diante, no chan. `h` é a altura da beira e `d` canto se ve do taboleiro, que se mira un pouco
desde arriba; por iso todo o redondo que vai enriba é unha elipse coa mesma inclinación.
"""
from libro import *

_r = random.Random
CORAL_C, MAD_T, MAD_C, FERRO = '#f0957d', '#94673a', '#dcae6c', '#8d978f'
ACEIRO, ACEIRO_E, PELE_POLBO, PELE_E = '#b9c9c8', '#8fa5a6', '#e58f6f', '#d97f60'
LUZ_V = '#fbd36b'
tarde = lambda inner, cls, t=1: g(inner, f'{cls} tarde', f' style="--t:{t}s"')  # cambia un pouco despois do xesto
elipse = lambda x, y, rx, ry, c, extra='': f'<ellipse cx="{n1(x)}" cy="{n1(y)}" rx="{n1(rx)}" ry="{n1(ry)}" fill="{c}"{extra}/>'
n3 = lambda v: f'{v:.3f}'.rstrip('0').rstrip('.') or '0'
INC = .31  # inclinación do taboleiro: canto se achata un círculo pousado nel


# ====================== O que vai enriba da mesa ======================
def prato(w=62, c=NATA, dentro=''):
    b = {NATA: '#e9dfc6', AUGA: '#76a8a6', MOST: MOST_E, CORAL: CORAL_E, TEAL: TEAL_E}.get(c, '#00000022')
    return elipse(0, 1.5, w / 2, w / 2 * INC, b) + elipse(0, -1, w / 2, w / 2 * INC, c) + elipse(0, 0, w * .33, w * .33 * INC, b, ' opacity=".45"') + dentro


def galleta(x=0, y=0, r=13, deitada=True):
    """A galleta das pebidas. Deitada no prato ou de fronte, no peteiro da gaivota."""
    k = INC * 1.15 if deitada else 1
    peb = ((-.45, -.25), (.2, -.5), (.5, .15), (-.1, .3), (-.55, .4))
    s = (elipse(x, y + 2.6, r, r * k, '#a9743f') if deitada else C(x, y, r + 1, '#b07b45')) + elipse(x, y, r, r * k, '#dba765')
    return s + ''.join(elipse(x + a * r, y + b * r * k, r * .15, r * .15 * (.6 if deitada else 1), CART_D) for a, b in peb)


def galletas(n, c=AUGA, w=70):
    """Un prato con n galletas amoreadas."""
    onde = ((-15, -4), (14, -3), (0, 2), (-8, -11), (9, -11), (0, -18), (-3, -25))[:n]
    return prato(w, c) + ''.join(galleta(x, y, 13.5) for x, y in onde)


def cunca(c=NATA, fume=False, w=30):
    b = {NATA: '#e9dfc6', AUGA: '#76a8a6', MOST: MOST_E, CORAL: CORAL_E, TEAL: TEAL_E}.get(c, '#17323a33')
    s = liña(f'M{w * .42} -17q12-2 11 7t-13 7', b, 4.5) + P(f'M{-w / 2} -22H{w / 2}Q{w / 2} 1 0 1T{-w / 2} -22Z', c)
    s += elipse(0, -22, w / 2, w / 2 * INC, b) + elipse(0, -21, w * .4, w * .4 * INC, '#8a5636' if c != NATA else '#a86c43')
    return (G(0, -30, liña('M-6 0q-5-6 0-12t0-12M6-3q-5-6 0-12t0-12', '#fffaec', 3, ' opacity=".7"'), cls='vapor') if fume else '') + s


def vaso(cor=NATA, w=24, h=38, cheo=.6):
    return P(f'M{-w / 2} {-h}H{w / 2}L{w * .38} 0H{-w * .38}Z', '#eef5f3', ' opacity=".8"') + P(f'M{n1(-w * .44)} {n1(-h * cheo)}H{n1(w * .44)}L{w * .38} 0H{-w * .38}Z', cor) + elipse(0, -h * cheo, w * .44, w * .44 * INC, '#ffffff', ' opacity=".5"')


def xerra(c=TEAL):
    return liña('M20-50q22-2 20 18t-22 18', c, 7) + P('M-20-60Q-24-30-26-14-26 0-14 1H16Q28 0 26-14 24-30 20-60L26-68H-22Z', c) + P('M-22-68H26L20-60H-20Z', NATA) + C(-2, -26, 8, NATA, ' opacity=".9"') + C(-2, -26, 3.5, MOST)


def tarteira(c=CORAL, w=92):
    """Pota baixa coa tapa posta."""
    e = CORAL_E if c == CORAL else TEAL_E
    s = liña(f'M{-w / 2 - 6} -26h12M{w / 2 - 6} -26h12', e, 8) + P(f'M{-w / 2} -36H{w / 2}V-12Q{w / 2} 2 {w / 2 - 16} 2H{-w / 2 + 16}Q{-w / 2} 2 {-w / 2} -12Z', c)
    return s + P(f'M{-w / 2 - 3} -36Q{-w / 2} -56 0 -57T{w / 2 + 3} -36Z', e) + R(-w / 2 - 5, -39, w + 10, 7, e, 3.5) + C(0, -61, 6, NATA)


def froiteiro():
    s = C(-24, -34, 13, '#e08a2e') + C(22, -34, 14, CORAL) + C(-2, -40, 14, SALVIA) + C(9, -52, 11, MOST) + liña('M-2-54q1-7 6-9M22-48v-6', CART_E, 3) + P('M4-62q8-9 16-3-6 8-16 3Z', ALGA)
    return s + P('M-46-30H46Q42 0 14 0H-14Q-42 0-46-30Z', TEAL) + elipse(0, -30, 46, 7, TEAL_E) + s.replace('cy="-34"', 'cy="-37"', 0) + P('M-46-30Q0-18 46-30 42 0 14 0H-14Q-42 0-46-30Z', TEAL)


def empanada(w=104):
    """Empanada galega, redonda, coas súas tiras."""
    s = elipse(0, 2, w / 2 + 8, (w / 2 + 8) * INC, AUGA) + P(f'M{-w / 2} -12V-3A{w / 2} {n1(w / 2 * INC)} 0 0 0 {w / 2} -3V-12Z', '#b97a3b') + elipse(0, -12, w / 2, w / 2 * INC, '#dfa85c')
    s += liña(f'M{-w * .34} -20Q0-6 {w * .36} -5M{-w * .42} -11Q-8 1 {w * .16} 1.500M{w * .34} -20Q0-6 {-w * .36} -5M{w * .42} -11Q8 1 {-w * .16} 1.500'.replace('.500', '.5'), '#c98a3f', 4) + C(0, -13, 3.4, '#8f5f31')
    return s


def queixo():
    """Queixo de tetilla."""
    return elipse(0, 2, 42, 13, MAD_E) + P('M-32-4C-34-26-12-34-5-48-3-54 3-54 5-48 12-34 34-26 32-4Q0 8-32-4Z', '#fbe3a0') + liña('M-20-8Q-18-24-6-34', '#fff3cb', 4)


def culler(rot=0, s=1, c=ACEIRO):
    """Culler co mango cara abaixo. Orixe: por onde se colle."""
    e = ACEIRO_E if c == ACEIRO else c
    return G(0, 0, liña('M0 14V-22', c, 5.5) + elipse(0, -36, 10, 14, c) + elipse(1, -36, 6, 9.5, e, ' opacity=".55"'), s, rot=rot)


def servilleta(c=CORAL):
    return P('M-15 3 0-9 17 1 3 10Z', c) + liña('M-9 2 2 9', NATA, 2)


def farol(aceso=True, c=CORAL):
    """Farol de papel. Orixe: por onde colga."""
    return liña('M0 0V8', T, 2.5) + elipse(0, 27, 17, 20, c if not aceso else {CORAL: '#f3906f', MOST: '#f7c65a', AUGA: '#a9d2cd', NATA: '#fff3cb'}.get(c, c)) + liña('M-9 12q-6 15 0 30M9 12q6 15 0 30M0 8v38', '#17323a', 1.6, ' opacity=".22"') + R(-8, 5, 16, 5, T, 2) + R(-8, 44, 16, 5, T, 2)


# ====================== Os anacos da mesa ======================
def mesa_coral(w=236, h=136, d=36):
    """1. A mesiña do mantel coral, a da última páxina da caixa."""
    s = R(32, -h - d + 14, 13, h - 14, MAD_T) + R(w - 45, -h - d + 14, 13, h - 14, MAD_T) + R(12, -h + 4, 16, h - 4, MAD_E, 2) + R(w - 28, -h + 4, 16, h - 4, MAD_E, 2)
    n = max(6, round(w / 41))
    p = (w + 12) / n
    s += P(f'M-6 {-h - 4}H{w + 6}V{-h + 22}' + f'q{n1(-p / 2)} 18 {n1(-p)} 0' * n + 'Z', CORAL)
    s += R(-6, -h - d, w + 12, d + 3, CORAL_C, 8) + liña(f'M4 {-h - 2}H{w - 4}', '#f8b9a6', 2.5)
    return s


def calcetin(x, y, c, rot=0, s=1):
    return G(x, y, P('M-4 0H5V11Q5 14 9 15T9 21H0Q-4 20-4 14Z', c) + P('M-4 0H5V4H-4Z', NATA) + R(-1.5, -5, 4, 8, MAD_E, 1), s, rot=rot)


def caixa_mesa(w=176, h=88, d=40):
    """2. A caixa do primeiro conto, boca abaixo: a casa do cangrexo. Os buracos son fiestras e o tendal vai por diante."""
    m = w / 2
    s = R(0, -h - d, w, d + 6, CART_C, 4) + R(m - 12, -h - d, 24, d + 4, CINTA) + liña(f'M6 {-h - d + 5}H{w - 6}', '#e9c394', 2.5)
    s += R(0, -h, w, h, CART, 4) + P(f'M0 {-h}H{w}V{-h + 20}q-14 10-29 2t-34 1-36-3-37 4-40-2Z', CART_E, ' opacity=".5"') + R(m - 12, -h, 24, 26, CINTA)
    s += f'<g transform="translate({m} {-h}) scale(1 -1)" opacity=".85">{frechas(w, h)}</g>'
    ventas = ((25, -31, 15, 10), (62, -22, 13, -8), (96, -34, 15, 12), (124, -17, 11, -6))
    s += ''.join(P(estrela(x, y, q, a), LUZ_V) for x, y, q, a in ventas)
    cort = lambda x, y, q: P(f'M{x - q} {n1(y - q * .7)}h{n1(q * .95)}q-2 {n1(q * .7)}-{n1(q * .95)} {n1(q * 1.1)}ZM{x + q} {n1(y - q * .7)}h-{n1(q * .95)}q2 {n1(q * .7)} {n1(q * .95)} {n1(q * 1.1)}Z', CORAL) + liña(f'M{x - q - 3} {n1(y - q * .7)}h{2 * q + 6}', MAD_E, 3)
    s += cort(25, -31, 15) + cort(96, -34, 15)
    s += R(50, -11, 24, 4, MAD_E, 2) + P('M56-20h12l-2 9h-8Z', CORAL_E) + liña('M62-20v-6', ALGA, 2.5) + C(62, -29, 4, MOST)
    s += liña(f'M-3 {-h + 6}Q{m} {-h + 30} {w + 3} {-h + 6}', MAD_T, 2.6)
    for k, (t, c) in enumerate(((.12, TEAL), (.26, CORAL), (.42, MOST), (.6, TEAL), (.76, CORAL), (.9, MOST))):
        s += calcetin(n1(-3 + (w + 6) * t), n1(-h + 6 + 48 * t * (1 - t) + 1), c, (4, -4, 3, -3, 5, -4)[k], .82)
    return s


def cabalete(x, h, d):
    s = liña(f'M{x - 3} {-h - d + 12}L{x - 22} {-d}M{x + 3} {-h - d + 12}L{x + 22} {-d}', '#27565b', 8)
    return s + liña(f'M{x - 4} {-h + 6}L{x - 27} -4M{x + 4} {-h + 6}L{x + 27} -4M{x - 17} {n1(-h * .4)}H{x + 17}', TEAL, 10)


def taboa(w=404, h=122, d=30):
    """3. A táboa longa sobre dous cabaletes, sen cadeiras."""
    s = cabalete(56, h, d) + cabalete(w - 56, h, d)
    s += R(-6, -h - d, w + 12, d + 4, MAD_C, 3) + R(-6, -h, w + 12, 13, '#b98245', 3)
    s += liña(f'M10 {-h - d + 8}q60 4 130 0t150 2 104-2M2 {-h - 9}q80-3 150 0t236-1M150 {-h - d + 17}q40-3 84 0', '#c79552', 2.4)
    s += elipse(98, -h - 15, 9, 3.4, '#c79552') + elipse(98, -h - 15, 4, 1.6, '#a9743f') + elipse(318, -h - 18, 7, 2.6, '#c79552')
    return s + ''.join(C(x, y, 2, '#8f5f31') for x in (8, w - 8) for y in (-h - d + 9, -h - 6))


def barril(h, w=88):
    a, b, m = w / 2 - 8, w / 2 + 3, -h / 2
    s = P(f'M{-a} -4Q{-b} {m} {-a} {-h}H{a}Q{b} {m} {a} -4A{a} 10 0 0 1 {-a} -4Z', '#a9743f')
    s += liña(f'M{n1(-a * .5)} 2Q{n1(-b * .55)} {m} {n1(-a * .5)} {-h}M0 5V{-h}M{n1(a * .5)} 2Q{n1(b * .55)} {m} {n1(a * .5)} {-h}', '#94673a', 3)
    faixa = lambda y, k: liña(f'M{n1(-a - k)} {n1(y)}Q0 {n1(y + 13)} {n1(a + k)} {n1(y)}', TEAL_E, 9, ' style="stroke-linecap:butt"')
    return s + faixa(-h * .2, 4.5) + faixa(-h * .78, 4.5)


PORTA = dict(w=372, h=126, d=64)


def porta_mesa(barriles=True, folla=True):
    """4. A porta amarela, deitada sobre dous barrís: o arco á dereita, o pomo cara arriba e a fiestra redonda aberta."""
    w, h, d = PORTA['w'], PORTA['h'], PORTA['d']
    s = G(80, -14, barril(h - 14)) + G(276, -14, barril(h - 14)) if barriles else ''
    if not folla:
        return s
    e = w - 118
    s += P(f'M0 {-h}H{e}A118 {d / 2} 0 0 0 {w} {-h - d / 2}v13A118 {d / 2} 0 0 1 {e} {-h + 13}H0Z', MOST_E)
    s += P(f'M0 {-h}H{e}A118 {d / 2} 0 0 0 {e} {-h - d}H0Z', MOST)
    fy = lambda u: n1(-h - d * (1 - u / 236))
    for a, b in ((34, 106), (130, 202)):
        s += P(f'M32 {fy(a)}H144V{fy(b)}H32Z', MOST_E, ' opacity=".38"')
    s += elipse(248, -h - d / 2, 60, 16.4, PAREDE) + elipse(248, -h - d / 2, 48, 12.6, '#5d3b22') + P(f'M201 {-h - d / 2 - 2}a48 12.6 0 0 1 94 0a48 10 0 0 0-94 0Z', '#3f2817')
    s += ''.join(R(x, -h - d - 5, 26, 8, TEAL_E, 2) + C(x + 7, -h - d - 1, 1.6, NATA) + C(x + 19, -h - d - 1, 1.6, NATA) for x in (22, 112, 202))
    return s + elipse(160, -h - 7, 9, 3, MOST_E) + R(157, -h - 18, 6, 11, '#e9dfc6') + C(160, -h - 20, 8, NATA) + C(158, -h - 22, 2.6, '#ffffff')


def cadeira(c=TEAL, ce=TEAL_E, s=1, flip=False):
    """Cadeira de madeira en tres cuartos: a mesma na mesa, no recuncho e no conto enteiro. Orixe: pata de atrás, no chan."""
    dx, dy = 26, -19
    p = liña(f'M{dx} {dy}L{dx - 7} {dy - 178}M{66 + dx} {dy}V{dy - 80}', ce, 9)
    p += liña(f'M-6-168L{dx - 6} {dy - 168}M-4-138L{dx - 4} {dy - 138}M-3-110L{dx - 3} {dy - 110}', c, 10)
    p += liña('M0-4L-7-180M66-4V-80', c, 10)
    p += P(f'M-6-92 {dx - 5} {-92 + dy}H{76 + dx}L76-92Z', c) + P(f'M-6-92H76V-81H-6Z', ce) + P(f'M76-92 {76 + dx} {-92 + dy}V{-81 + dy}L76-81Z', ce)
    return f'<g transform="scale({-s if flip else s} {s})">{p}</g>'


MANTA, MANTA_E, MANTA_D = '#5f9599', '#4a7c81', '#35626a'


def recuncho(dentro='', w=250, h=96, d=34):
    """5. O recuncho tranquilo: dúas cadeiras cara a cara, unha táboa nos asentos e, por riba, unha manta sobre unha vasoira."""
    m = w / 2
    fondo = f'M2-204Q{m * .6} -236 {m}-288 {w - m * .6} -236 {w - 2}-204L{w - 8} -34H8Z'
    s = P(fondo, MANTA_D) + recorta(P(fondo, '#000'), elipse(m, -h - 60, 112, 108, LUZ, ' opacity=".2"') + elipse(m, -h - 52, 80, 78, LUZ, ' opacity=".34"') + elipse(m, -h - 44, 50, 50, LUZ, ' opacity=".5"'))
    s += G(18, 0, cadeira(CORAL, CORAL_E)) + G(w - 18, 0, cadeira(MOST, MOST_E, flip=True))
    s += R(26, -h - d, w - 52, d + 4, '#d6a462', 4) + R(26, -h, w - 52, 11, MAD_E, 3) + dentro
    s += liña(f'M{m} -282V-318', MAD_E, 7)
    pano = f'M-4-206Q{m * .55} -238 {m}-294 {w - m * .55} -238 {w + 4}-206 {w + 14}-150 {w + 15}-52Q{w + 5} -44 {w - 5}-54 {w - 12}-130 {w - 30}-184 {w - m * .62} -214 {m}-262 {m * .62} -214 30-184 12-130 5-54-5-44-15-52-14-150-4-206Z'
    s += P(pano, MANTA) + liña(f'M28-180Q{m * .62} -209 {m}-256 {w - m * .62} -209 {w - 28}-180', MANTA_E, 4)
    s += ''.join(C(x, y, 5, NATA) for x, y in ((14, -192), (44, -210), (76, -229), (105, -256), (145, -256), (174, -229), (206, -210), (236, -192), (0, -156), (w, -156), (5, -118), (w - 5, -118), (-3, -82), (w + 3, -82)))
    return s + R(-10, -214, 10, 22, MOST, 3) + R(w, -214, 10, 22, CORAL, 3)


def taboa_pasar(w=290, h=118, d=28):
    """6. A táboa de pasar o ferro."""
    s = liña(f'M70 {-h + 4}L196 {-d}M196 {-h + 4}L70 {-d}', '#6f7b77', 6) + liña(f'M62 {-h + 6}L206-3M206 {-h + 6}L62-3', FERRO, 8) + liña('M50-3H76M194-3H220', T, 8)
    forma = lambda y, c: P(f'M6 {y}Q0 {y} 0 {y - 6}V{y - d + 6}Q0 {y - d} 6 {y - d}H{w - 92}Q{w} {y - d + 2} {w} {y - d / 2}Q{w} {y - 2} {w - 92} {y}Z', c)
    s += forma(-h + 9, '#8fbdba') + forma(-h, NATA)
    s += recorta(forma(-h, '#000'), ''.join(P(f'M{x} {-h + 2}l14 {-d - 4}h13l-14 {d + 4}Z', CORAL) for x in range(8, w, 44)))
    return s


def escaleira(w=336, h=112, d=30):
    """7. A escaleira, deitada sobre unha caldeira e un tallo. Os pratos van entre chanzo e chanzo."""
    s = G(56, -12, P('M-30-' + str(h - 16) + 'H30L23 0H-23Z', TEAL) + elipse(0, 0, 23, 6, TEAL_E) + liña(f'M-29 {-h + 30}H29', AUGA, 6, ' style="stroke-linecap:butt"')) + G(w - 60, -10, liña(f'M-18 0-13 {-h + 20}M18 0 13 {-h + 20}M-16-34H16', MAD_E, 8) + R(-28, -h + 12, 56, 12, CORAL, 5))
    s += liña(''.join(f'M{x} {-h - 1}V{-h - d + 3}' for x in range(26, w - 10, 47)), '#a9743f', 9)
    return s + liña(f'M4 {-h - d + 2}H{w - 4}', '#b98245', 10) + liña(f'M4 {-h}H{w - 4}', MAD_C, 12) + liña(f'M8 {-h - 2}H{w - 8}', '#ecc78d', 2.5) + ''.join(C(x, -h, 2.4, '#8f5f31') for x in range(26, w - 10, 47))


# ====================== O reparto ======================
CARAPUCHA = '#d99a24'


def roda(r=45, aro=CORAL, cls='roda'):
    """Roda grande de lado. Os raios xiran cos anacos de cor, para que se note a velocidade."""
    raios = ''.join(f'M0 0L{n1((r - 7) * math.sin(math.radians(a)))} {n1(-(r - 7) * math.cos(math.radians(a)))}' for a in range(0, 360, 30))
    s = C(0, 0, r - 7, NATA, ' opacity=".35"') + liña(raios, '#dfe6dc', 2.2)
    s += ''.join(P(f'M{n1(20 * math.sin(math.radians(a)))} {n1(-20 * math.cos(math.radians(a)))}L{n1(31 * math.sin(math.radians(a - 13)))} {n1(-31 * math.cos(math.radians(a - 13)))}L{n1(31 * math.sin(math.radians(a + 13)))} {n1(-31 * math.cos(math.radians(a + 13)))}Z', c) for a, c in ((15, MOST), (105, TEAL), (195, MOST), (285, TEAL)))
    return g(s, cls) + f'<circle r="{r - 3}" fill="none" stroke="{T}" stroke-width="6"/><circle r="{r - 8.5}" fill="none" stroke="{aro}" stroke-width="5"/>' + C(0, 0, 8, aro) + C(0, 0, 3.4, NATA)


def carapucha():
    return P('M-39-80a39 43 0 0 1 78 0q0 32-22 42h-34q-22-10-22-42Z', CARAPUCHA)


def brais_lado(colo='', brazo_e=(-42, -40, -44, -14), brazo_d=(30, -22, 6, -8), xiro=0, boca='aberta', enriba=''):
    """Brais na súa cadeira lixeira, de lado e mirando á esquerda. Orixe: onde a roda grande toca o chan."""
    s = g(liña('M26-58 34-100', TEAL_E, 7) + P('M22-104q14-6 18 2l-7 36q-10 4-16-1Z', T), 'respaldo')
    s += G(8, -46, roda(cls='roda'), .96)
    s += liña('M30-60H-30L-50-52-60-14', TEAL, 7) + liña('M-66-11h-16', TEAL, 7) + liña('M-42-54-44-22', TEAL, 5.5) + C(-44, -11, 11, T) + C(-44, -11, 5, MOST)
    s += liña('M12-68H-32Q-46-67-49-52L-58-24', TEAL_E, 16) + P('M-50-12v-13h-16q-12 2-13 13Z', CORAL)
    corpo_b = G(0, 0, P('M-39-80a39 43 0 0 1 78 0q0 32-22 42h-34q-22-10-22-42Z', CARAPUCHA), cls='carapucha')
    corpo_b += P('M-21 0V-42a21 17 0 0 1 42 0V0Z', MOST) + liña('M-6-40V-4', '#d99a24', 2.5)
    corpo_b += G(-4, -80, cabeza(P4, 'curto', NEGRO, dx=-7, boca=boca))
    s += G(12, -62, corpo_b + colo + brazo(-15, -44, *brazo_e, MOST, P4) + enriba, rot=xiro)
    s += G(8, -46, roda(cls='roda'), 1.02) + G(12, -62, brazo(15, -42, *brazo_d, MOST, P4), rot=xiro)
    return s


def brais_mesa(esq, der, cara_a, cara_d, por_diante=''):
    """Brais detrás da mesa, de fronte: as rodas inclinadas vense por debaixo do taboleiro. Orixe: a cintura."""
    lado = lambda k: G(k * 46, 10, f'<ellipse rx="9" ry="45" fill="{T}"/><ellipse rx="5" ry="37" fill="{CORAL}"/><ellipse cx="{-k * 2}" rx="2.6" ry="30" fill="#dfe6dc"/>', rot=-k * 7)
    s = lado(-1) + lado(1) + liña('M-34 4H34', TEAL, 8) + liña('M-11 0V40M11 0V40', TEAL_E, 14) + liña('M-22 50H22', TEAL, 7) + P('M-22 48v-7q0-6 7-6h9v13ZM22 48v-7q0-6-7-6H6v13Z', CORAL)
    s += carapucha() + P('M-22 0V-42a22 17 0 0 1 44 0V0Z', MOST) + liña('M0-46V0', '#d99a24', 2.5) + ''.join(C(0, y, 2.6, NATA) for y in (-36, -22, -8))
    s += G(0, -80, cabeza(P4, 'curto', NEGRO, **cara_a), cls='antes') + G(0, -80, cabeza(P4, 'curto', NEGRO, **cara_d), cls='despois')
    return s + por_diante + brazo(-18, -44, *esq, MOST, P4) + brazo(18, -44, *der, MOST, P4)


def tentaculo(d, mao=None, cor=PELE_POLBO, w=15, c=ACEIRO):
    """Un brazo do polbo; mao: (x, y, rotación) da culler que leva."""
    s = liña(d, cor, w)
    if mao:
        x, y, r = mao
        s = G(x, y, culler(r)) + s + C(x, y, w * .62, cor)
    return s


def polbo_mesa(estado='aberto', boca='sorriso', olla=0, brazos=()):
    """O polbo sentado á mesa. Orixe: a base do corpo. Os brazos de atrás van primeiro."""
    s = ''.join(brazos)
    s += P(CORPO_P, PELE_POLBO) + ''.join(C(x, y, r, NATA, ' opacity=".55"') for x, y, r in ((-22, -112, 5), (-8, -120, 3.5), (25, -107, 4)))
    s += C(-31, -48, 6.5, CORAL, ' opacity=".6"') + C(31, -48, 6.5, CORAL, ' opacity=".6"')
    if estado in ('aberto', 'grande'):
        r, m = (12, 5.6) if estado == 'aberto' else (15.5, 5)
        s += C(-16, -66, r, NATA) + C(16, -66, r, NATA) + C(-16 + olla, -65, m, T) + C(16 + olla, -65, m, T)
    else:
        s += ollos_polbo(estado)
    bocas = {'sorriso': liña('M-9-43q9 8 18 0', T, 3.4), 'aberta': P('M-10-45h20a10 10 0 0 1-20 0Z', '#8e3b2a'), 'o': '<ellipse cy="-39" rx="5" ry="6" fill="#8e3b2a"/>', 'chist': '<ellipse cy="-41" rx="3.4" ry="4" fill="#8e3b2a"/>'}
    return s + bocas[boca]


def gaivota_mesa(galleta_no_peteiro=True, olla=0, bico=0):
    """A gaivota, coa galleta collida no peteiro ou sen ela. Orixe: os pés."""
    s = patas(44, -14, 12) + P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA)
    s += P('M-134-88-98-84-104-68Z', T) + P('M-112-82C-66-96-10-94 24-70-4-50-58-50-112-82Z', PLUMA) + liña('M-70-74Q-36-66-8-70M-50-64q18 4 34 2', '#7f9d9f', 3)
    return s + G(50, -106, testa_g(galleta_no_peteiro, olla), rot=bico)


def gaivota_voa(leva=True, olla=-9):
    """A gaivota no aire, coas ás abertas. Orixe: a barriga. Mira á dereita."""
    s = g(P('M-20-20C-44-60-44-112-14-160 2-120 24-70 22-22Z', '#c3d2d0') + P('M-14-160C-26-140-32-122-32-106L-8-118Z', T), 'a-atras')
    s += P('M-128-22-78-34C-42-58 14-62 44-38 66-16 54 8 24 14-16 20-62 8-92-10Z', NATA) + P('M-134-38-98-34-104-18Z', T) + liña('M-58 14-84 20M-44 16-70 24', MOST, 5)
    s += G(50, -56, testa_g(leva, olla))
    return s + g(P('M-46-34C-104-66-136-118-138-176-84-158-22-104 18-34 0-20-30-22-46-34Z', PLUMA) + P('M-138-176C-138-150-132-128-122-108L-96-132C-110-150-124-166-138-176Z', T) + liña('M-64-54Q-96-84-108-112M-38-48Q-66-84-84-112', '#7f9d9f', 3.5), 'a-diante')


def testa_g(leva=True, olla=0):
    """A cabeza da gaivota: ollo cara a nós para disimular e, se cadra, unha galleta no peteiro."""
    s = G(0, 2, CRISTA, .82) + C(0, 0, 26, NATA) + C(-3, 11, 6.5, CORAL, ' opacity=".5"')
    if leva:
        s += P('M13 3 46 4Q47 13 37 14L17 15Z', MOST_E) + G(50, 7, galleta(deitada=False, r=14)) + P('M14-11C32-13 50-9 54 1 55 7 52 11 49 9 46 5 34 6 13 6Z', MOST) + C(38, 9, 2.8, CORAL)
    else:
        s += PICO
    return s + C(9 + olla, -7, 5.2, T)


def cangrexo_mesa(olla=0, boca='sorriso', garfo=True):
    """O cangrexo co garfo na pinza, listo para merendar."""
    s = cangrexo(olla, boca)
    return (G(-60, -74, liña('M0 22V-16M-7-30v10q0 6 7 6t7-6v-10M0-30v14', ACEIRO, 4), rot=-10) if garfo else '') + s


COR_V, COR_VE, COR_VI = '#e8836a', '#c65a3f', '#fbe6d6'


def vieira(p=1, bote=True):
    """A vieira. p: canto está aberta (0 a 1); conto2.js move as mesmas partes. Orixe: centro da base."""
    punto = lambda r, a: (r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)))
    raios = lambda r, r0=16, n=9, m=62: ''.join('M{} {}L{} {}'.format(*map(n1, (*punto(r0, -m + 2 * m * k / (n - 1)), *punto(r, -m + 2 * m * k / (n - 1))))) for k in range(n))

    def abano(r, n=8, m=70):
        """Contorno en abano, coa beira ondulada."""
        pts = [punto(r, -m + 2 * m * k / n) for k in range(n + 1)]
        d = f'M-14 0L{n1(pts[0][0])} {n1(pts[0][1])}'
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            k = 1 + 12 / math.hypot((x1 + x2) / 2, (y1 + y2) / 2)
            d += f'Q{n1((x1 + x2) / 2 * k)} {n1((y1 + y2) / 2 * k)} {n1(x2)} {n1(y2)}'
        return d + 'L14 0Z'
    v = vieira_en(p)
    # valva de arriba, por dentro: vai detrás do bicho e ponse de pé
    s = G(0, -16, g(P(abano(82), COR_V) + P(abano(73), COR_VI) + liña(raios(63), '#f3c9b2', 4), 'v-abano', f' style="transform:{v["abano"]}"'))
    s += elipse(0, -18, 64, 15, '#a5503c')
    # o bicho: dous ollos tímidos, un sorriso e o bote de marmelada
    c = P('M-58-10C-56-44-30-52 0-52S56-44 58-10V6H-58Z', '#f7c3ab') + ''.join(C(n1(-50 + k * 12.5), n1(-30 - 17 * math.cos((k - 4) / 4 * 1.25)), 3, TEAL) for k in range(9))
    c += C(-15, -34, 11.5, NATA) + C(15, -34, 11.5, NATA) + g(C(-14, -33, 5.6, T) + C(16, -33, 5.6, T) + C(-12, -36, 1.9, NATA) + C(18, -36, 1.9, NATA), 'v-meniñas') + liña('M-7-19q7 6 14 0', T, 3.2) + C(-31, -24, 5.5, CORAL, ' opacity=".6"') + C(31, -24, 5.5, CORAL, ' opacity=".6"')
    c = g(c, 'v-corpo', f' style="transform:{v["corpo"]}"')
    if bote:
        c += g(G(44, -12, marmelada(), .92, rot=7), 'v-bote', f' style="transform:{v["bote"]}"')
    s += recorta(P('M-130-240H130V-20H72C72 6 38 18 0 18S-72 6-72-20H-130Z', '#000'), c)
    # valva de abaixo
    s += P('M-72-20Q-62-14-52-14T-34-10-15-8 0-7 15-8 34-10 52-14 72-20C72 6 38 18 0 18S-72 6-72-20Z', COR_V) + liña('M-46-10-30 11M-24-6-15 15M0-4V16M24-6 15 15M46-10 30 11', COR_VE, 3.2) + P('M-20 13H20L15 20H-15Z', COR_VE)
    # valva de arriba, por fóra: o tellado que se levanta
    fora = P('M-74 0C-74-40-42-64 0-64S74-40 74 0Q63 8 52 2T34 5 15 4 0 6-15 4-34 5-52 2-74 0Z', COR_V) + liña('M-52-1C-50-30-32-48-12-58M-26 2C-25-28-16-48-5-60M0 3V-62M26 2C25-28 16-48 5-60M52-1C50-30 32-48 12-58', COR_VE, 3.4) + liña('M-62-14C-57-35-41-50-22-57', '#f3a690', 5)
    return s + g(fora, 'v-cuncha', f' style="transform:{v["cuncha"]};opacity:{v["ve"]}"')


def vieira_en(p):
    """As partes da vieira segundo canto está aberta. A mesma conta vai en conto2.js."""
    q = max(0, min(1, p / .5))
    return dict(abano=f'scaleY({n3(max(.02, p * 1.14))})', corpo=f'translateY({n3(46 * (1 - min(1, p / .4)))}px)', bote=f'translateY({n3(64 * (1 - max(0, min(1, (p - .35) / .5))))}px)',
                cuncha=f'translateY({n3(-14 - 92 * p)}px) scaleY({n3(1 - .9 * q)})', ve=0 if p >= .5 else 1)


def marmelada():
    s = P('M-15-34H15V-6Q15 0 9 0H-9Q-15 0-15-6Z', '#b63a34') + P('M-15-34H15V-30H-15Z', '#8e2a28') + R(-10, -24, 20, 15, NATA, 2) + C(-3, -16, 3.2, CORAL) + C(3.5, -17, 2.6, CORAL) + liña('M-3-19 1-22 3-19', ALGA, 1.8)
    return s + P('M-18-40Q0-50 18-40L20-31Q0-36-20-31Z', MOST) + liña('M-12-42-14-33M-3-45-4-35M6-45 7-35', NATA, 2.6) + liña('M-15-6V-24', '#d9726b', 2.5)


# Veciñanza
def avoa(sentada_=True):
    """A avoa que trouxo a súa cadeira. De pé lévaa ao lombo."""
    pelo = '#e9e4d6'
    cara_ = cabeza(P1, 'mono', pelo, dx=-4, boca='sorriso' if sentada_ else 'aberta') + ''.join(f'<circle cx="{x}" cy="0" r="8.500" fill="#fffaec" fill-opacity=".35" stroke="{T}" stroke-width="2.4"/>'.replace('.500', '.5') for x in (-13, 5)) + liña('M-4.5-1h1M13.5-1 25-4', T, 2.4)
    vestido = P('M-22 0V-42a22 17 0 0 1 44 0V0Z', OLIVA) + ''.join(C(x, y, 2.6, NATA) for x, y in ((-12, -44), (2, -48), (13, -40), (-15, -28), (14, -24), (-14, -10), (12, -8))) + P('M-12-34H12L17 0H-17Z', NATA)
    if sentada_:
        return vestido + G(0, -80, cara_)
    s = liña('M-9-34v26M9-34v26', '#8a5a3c', 11) + P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', MOST) + P('M-21-76a21 15 0 0 1 42 0L30-24H-30Z', OLIVA)
    s += ''.join(C(x, y, 2.6, NATA) for x, y in ((-14, -72), (0, -80), (13, -70), (-20, -50), (20, -48), (-23, -32), (23, -32))) + P('M-12-66H12L20-26H-20Z', NATA)
    return s + G(0, -114, cara_)


def can(sentado=True, servilleta_=True):
    """O can sen convite. Mira á esquerda."""
    c, m = '#e8d3a8', '#a9743f'
    s = liña('M30-14Q56-18 54-44', m, 10, ' class="rabo"') + P('M-20 0C-26-40-16-62 6-64S40-40 36 0Z', c) + P('M12-50C30-46 36-24 34 0H16Z', m) + R(-20, -10, 18, 10, c, 5) + R(10, -10, 22, 10, c, 5)
    t = P('M-28 6C-32-20-14-32 4-32S34-16 30 8C28 24 12 28 0 28S-26 22-28 6Z', c) + P('M4-32C22-32 34-18 31 6 22 8 12 2 8-10Z', m) + P('M22-26C40-24 46-2 38 18 26 16 20 0 18-14Z', '#8f5f31') + P('M-20-26C-36-22-42-2-34 14-24 10-18-4-14-16Z', '#8f5f31')
    t += elipse(-8, 12, 16, 12, NATA) + elipse(-10, 5, 7, 5, T) + C(-14, -6, 3.4, T) + C(8, -6, 3.4, T) + liña('M-10 10v6q-6 6-12 2M-10 16q6 6 12 2', T, 2.4)
    s += (P('M-22-52Q0-38 26-52L8-24Q2-20-4-26Z', CORAL) if servilleta_ else '') + G(-2, -78, t, cls='testa-can')
    return s


def mariñeira(durme=True):
    """A mariñeira con sono: gorro de la, xersei de raias e unha trenza."""
    raias = P('M-24 0V-42a24 18 0 0 1 48 0V0Z', NATA) + P('M-24-38h48v7h-48zM-24-24h48v7h-48zM-24-10h48v7h-48z', TEAL)
    t = liña('M20 12q16 14 10 40', CAST, 13) + C(30, 56, 5, CORAL) + C(-27, 2, 5, P2) + C(27, 2, 5, P2) + C(0, 0, 27, P2)
    t += (liña('M-15 1q5 5 10 0M5 1q5 5 10 0', T, 2.8) if durme else elipse(-9, 1, 3, 3, T) + elipse(9, 1, 3, 3, T) + liña('M-14-3h10M4-3h10', T, 2.6)) + C(-16, 9, 4.6, CORAL, ' opacity=".5"') + C(16, 9, 4.6, CORAL, ' opacity=".5"')
    t += elipse(0, 14, 3.4, 4, '#8e3b2a') if not durme else liña('M-5 12q5 4 10 0', T, 2.6)
    t += P('M-28-2C-24-12-12-14 0-12S24-12 28-2C26-8 28-16 26-20H-26C-28-14-26-8-28-2Z', CAST) + P('M-29-10C-32-40-16-50 0-50S32-40 29-10Q0-20-29-10Z', TEAL_E) + P('M-31-6Q0-18 31-6L30-17Q0-29-30-17Z', '#7fb0ae') + C(0, -52, 7, NATA)
    return raias, t


def balea_boca():
    """A balea pequena, coa boca aberta e a servilleta ao pescozo. Mira á esquerda; orixe: na liña da auga, debaixo do labio."""
    c, e, v = AUGA, '#76a8a6', '#f4efe0'
    s = G(206, 12, P('M-8 0C-10-26-2-40 0-54-28-52-46-66-48-88-28-90-10-82-1-68 8-86 28-94 48-90 44-70 26-56 13-54 11-38 12-22 18 0Z', c), 1.15, rot=10, cls='cola-b')
    s += P('M196 18C200-62 152-140 66-140 12-140-24-120-38-86-44-68-34-57-16-60L58-42 60 18Z', c)
    s += P('M-16-61L60-42C52-18 6 2-44-12-28-30-24-50-16-61Z', '#8e3b2a') + P('M-22-10C-8-32 26-36 44-24 32-8 2 0-22-10Z', CORAL)
    s += liña('M-10-57v12M3-54v15M17-51v16M31-47v14', '#fffaec', 4)
    s += P('M-46-16C-52 4-30 18-2 18H176C150-10 106-34 60-44 44-14-6 0-46-16Z', v) + liña('M10 6Q60-4 118 8M50-8Q92-14 146 8', c, 3.4)
    s += C(64, -82, 18, NATA) + g(C(59, -82, 10, T) + C(62, -86, 3.4, NATA), 'meniñas-b') + liña('M46-106q15-10 30-1', e, 5) + C(84, -54, 10, CORAL, ' opacity=".5"')
    # a servilleta, anoada detrás
    s += P('M56-26Q96-14 138-32L112 14Q92 22 78 12Z', NATA) + ''.join(C(x, y, 3.6, CORAL) for x, y in ((78, -10), (97, -9), (115, -14), (88, 4), (105, 1))) + P('M134-36l18-12 2 18-14 2Z', NATA)
    return s


# ====================== As láminas ======================
Y = 656  # onde pousan as patas de diante da mesa


def cuarto(parede, grila=112, taboas=True):
    s = R(-1500, -900, 4200, 1600, parede)
    if grila:
        s += grilanda(-60, 420, grila, 26, 9) + grilanda(420, 900, grila, 26, 9) + grilanda(900, 1380, grila, 26, 9)
    return s + chan()


def sombra(x, w, y=Y + 2, o=.45):
    return elipse(x + w / 2, y, w / 2 + 14, 9, '#c08f4e', f' opacity="{o}"')


def lateral(x0, cor, dentro_fora, trim=PAREDE, ex=250, ey=420, k0=1.045, k1=1.45, kc=1.62):
    """Parede do lado, coa porta en arco sen folla: unha casa cortada, coma as dos xoguetes. A mesa sae por aquí.
    k é canto se achega cada punto a quen mira; dentro_fora é o que se ve polo oco."""
    q = lambda k, y: (x0 + ex * (k - 1), ey + (y - ey) * k)
    f = lambda k, y: '{} {}'.format(*map(n1, q(k, y)))

    def oco(marxe=0):
        a, b = k0 - marxe * .0036, k1 + marxe * .0052
        pts = [f(a, 600)] + [f(a + (b - a) * (1 - math.cos(math.pi * j / 24)) / 2, 346 - marxe - (118 + marxe * .4) * math.sin(math.pi * j / 24)) for j in range(25)] + [f(b, 600)]
        return 'M' + 'L'.join(pts) + 'Z'
    xc, yc = q(kc, 600)
    s = recorta(P(oco(), '#000'), dentro_fora) if dentro_fora else ''
    s += P(f'M{x0} -900V600L{n1(xc)} {n1(yc)}V-900Z' + oco(), cor, ' fill-rule="evenodd"')
    ka, kb = k0 - .07, k1 + .1
    s += P(f'M{x0} 584V600L{f(ka, 600)}L{f(ka, 584)}ZM{f(kb, 600)}L{n1(xc)} {n1(yc)}V{n1(yc - 26)}L{f(kb, 584)}Z', NATA) + P(oco(20) + oco(), trim, ' fill-rule="evenodd"')
    # o grosor do muro, visto polo lado de alá do oco, e o corte
    gx, gy = q(k0, 600)
    s += P(f'M{f(k0, 600)}L{f(k0, 346)}l9 4V{n1(gy + 5)}Z', '#e4d3a8')
    return s + R(n1(xc), -900, 26, 1700, trim) + R(n1(xc + 26), -900, 7, 1700, '#d9cba6')


def rua_dia(x0, x1, y=600):
    """O que se ve fóra: ceo claro, casas de Cee ao lonxe e a beirarrúa."""
    s = R(x0, -900, x1 - x0, 1600, '#cfe3df') + nube(x0 + 210, 250, .8) + nube(x0 + 560, 190, 1) + nube(x0 + 900, 280, .8)
    cs = ('#e9d8b4', '#d9c3a0', '#efe2c4', '#cfd6c8', '#e3c9a6')
    x, k = x0 + 30, 0
    while x < x1 - 40:
        w, h = (78, 92, 70, 86, 96)[k % 5], (168, 226, 134, 196, 152)[k % 5]
        s += G(x + w / 2, y - 14, E.edificio(w, h, cs[k % 5], (4, 5, 3, 4, 3)[k % 5], 2 + (k % 2), k % 3 == 1, (), 'punta' if h < 150 else 'plano', escuro='#5f8a8f'))
        x += w + 5
        k += 1
    return s + R(x0, y - 16, x1 - x0, 400, '#d5d3c0') + liña(f'M{x0} {y - 12}H{x1}', '#bdbda9', 8, ' style="stroke-linecap:butt"') + liña(''.join(f'M{x} {y + 26 + (j % 3) * 22}h{40 + (j % 2) * 26}' for j, x in enumerate(range(int(x0) + 20, int(x1), 74))), '#bdbda9', 4)


def nena_mesa(x, y, esq, der, antes, despois, por_diante='', s=1.5):
    return G(x, y, nena_busto(esq, der, antes, despois) + por_diante, s)


def torrada():
    return P('M-19-9H19V7Q0 13-19 7Z', '#c98f4f') + P('M-15-13H15V-7H-15Z', '#5d3b22')


# ---------- 1. Mesa alta e mesa baixa ----------
def l1(alt):
    s = cuarto('#dfe3c1', 96)
    # a fiestra co faro, coma no final da caixa, e o reloxo da merenda
    vx, vy, vw, vh = 632, 226, 222, 166
    fora = R(vx, vy, vw, vh, '#79aaab') + R(vx, vy + 108, vw, 70, '#5f9599') + P(f'M{vx - 10} {vy + 112}q60-30 118-24t70 24Z', '#2c515a') + G(vx + 76, vy + 116, E.faro(82)) + liña(f'M{vx + 130} {vy + 132}q9-9 18 0t18 0M{vx + 20} {vy + 146}q9-9 18 0t18 0', '#8fbdba', 3)
    s += R(vx - 14, vy - 14, vw + 28, vh + 28, PAREDE, 14) + recorta(R(vx, vy, vw, vh, '#000', 6), fora) + liña(f'M{vx + vw - 62} {vy}V{vy + vh}', PAREDE, 9, ' style="stroke-linecap:butt"') + R(vx - 26, vy + vh + 10, vw + 52, 13, NATA, 6)
    s += G(560, 262, reloxo(17, 30), .86)
    s += G(150, 640, cesto(), 1.2) + G(1090, 624, tipi(), 1.1) + G(1240, 640, aneis(), 1.05) + G(82, 330, cadro(NATA, 'casa', -5), 1.3) + G(196, 316, cadro('#dcebe8', 'sol', 4), 1.3)
    ax, bx = 316, 562
    s += sombra(ax, 236)
    # patas por todas partes: as da nena, as do tallo e as da gaivota, que se agocha detrás
    s += G(ax + 144, 626, liña('M-22 0-18-60M22 0 18-60', MAD_E, 8) + R(-34, -68, 68, 12, TEAL, 5)) + G(ax + 144, 600, liña('M-10-40v26M10-40v26', CORAL_E, 15) + P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', T), 1.3)
    corpo_g = patas(44, -14, 12) + elipse(-4, -76, 62, 36, NATA)
    s += G(ax + 84, 616, corpo_g, 1.12) + g(P(f'M{ax + 6} 560V452a21 21 0 0 1 42 0V560Z', NATA) + G(ax + 26, 446, tarde(testa_g(False, 0), 'antes', .82) + tarde(testa_g(True, -13), 'despois', .82), 1.06), 'periscopio')
    s += nena_mesa(ax + 150, 502, (-42, -26, -22, -36), (42, -24, 34, -6), dict(boca='sorriso', dx=4), dict(boca='aberta', dx=6, rot=4))
    s += G(ax, Y, mesa_coral())
    s += g(G(ax + 132, Y - 4, cangrexo(-5, 'triste'), .86), 'baixo')
    s += g(G(ax + 52, Y - 140, tarde(galletas(7), 'antes', .82) + tarde(galletas(6), 'despois', .82)) + G(ax + 214, Y - 142, vaso()) + G(ax + 150, Y - 141, prato(58, AUGA)), 'brinca') + G(ax + 150 - 22 * 1.5, 502 - 38 * 1.5, torrada(), 1.05, rot=-8) + G(ax + 150, 502, C(-22, -36, 7.5, P1) + C(34, -6, 7.5, P1), 1.5)
    # a caixa, que se vai achegando
    casa = sombra(0, 176, 2)
    casa += g(G(88, -106, cangrexo_mesa(-3, 'aberta'), 1.06), 'arriba') + caixa_mesa()
    casa += G(52, -108, prato(44, NATA, galleta(0, -2, 11))) + G(134, -106, cunca(CORAL, w=22), .9) + G(206, 0, maleta(), .9)
    s += g(g(casa, 'casa-g'), 'casa-c', f' style="--x:{bx}px;--y:{Y}px"')
    return lamina(s, alt, (304, 214, 600, 486))


# ---------- 2. Brais ----------
def torta_c(anacos=True):
    """A torta de Brais: biscoito con nata e froitos vermellos."""
    s = elipse(0, 0, 76, 76 * INC * .9, AUGA) + P('M-62-50V-8A62 17 0 0 0 62-8V-50Z', '#e9b98f') + P('M-62-30A62 17 0 0 0 62-30V-22A62 17 0 0 1-62-22Z', CORAL)
    s += elipse(0, -50, 62, 17, NATA) + P('M-62-50A62 17 0 0 0 62-50V-42q-8 12-16 2t-16 6-16-1-15 5-16-5-16 3-15-8-14-2Z', NATA)
    return s + ''.join(C(n1(44 * math.cos(math.radians(a))), n1(-54 + 11 * math.sin(math.radians(a))), 6.5, CORAL) for a in range(200, 560, 45)) + C(0, -58, 7.5, CORAL) + liña('M0-64q1-6 6-8', ALGA, 2.5)


def anaco():
    return prato(56, NATA) + P('M-18-2-4-24 20-18V-1L-4 4Z', '#e9b98f') + P('M-18-14-4-26 20-20-2-12Z', NATA) + P('M-18-2V-14L-2-12V4Z', '#f3d2b4') + C(2, -24, 4.5, CORAL)


def l2(alt):
    s = cuarto('#fce6ad', 96)
    s += G(236, 268, xanela(170, 150, '#79aaab', chove=False, sol=True)) + G(530, 280, cadro('#dcebe8', 'barco', 3), 1.25) + G(646, 268, cadro(NATA, 'sol', -4), 1.25) + G(762, 281, cadro('#dcebe8', 'casa', 3), 1.25)
    s += G(1240, 616, libreria(), 1.1)
    s += G(996, 640, cesto(), 1.1)
    cx, x2 = 440, 256
    # as cadeiras: primeiro no medio; despois, contra a parede
    cad = lambda k, c, ce, f: g(sombra(-4, 96, 0, .35) + cadeira(c, ce, flip=f), f'cad cad{k}')
    s += g(cad(1, CORAL, CORAL_E, False), 'k1') + g(cad(2, MOST, MOST_E, False), 'k2')
    # a nena, coas mans na cara: vén lanzado
    s += g(G(520, 640, nena(1.5, (-36, -84, -15, -101), (36, -84, 15, -101), dict(boca='o', dx=6), dict(boca='o', dx=6))), 'antes nena-2')
    s += G(8, Y, mesa_coral()) + G(48, Y - 146, galletas(6)) + G(150, Y - 142, froiteiro(), .8)
    s += sombra(x2, 176) + G(x2 + 88, Y - 106, cangrexo_mesa(5, 'aberta'), 1.06) + G(x2, Y, caixa_mesa()) + G(x2 + 50, Y - 108, prato(44, NATA)) + G(x2 + 134, Y - 106, cunca(CORAL, w=22), .9)
    # antes: Brais, freando
    b = sombra(-70, 150, 2) + brais_lado(colo=G(-34, -6, torta_c(), .72, rot=-9), xiro=-6, boca='o')
    s += g(G(768, Y + 14, liña('M96-16H150M104-46H190M110-86H168M100-126H184M108-166H156', NATA, 7), cls='estela') + g(G(768, Y + 14, g(b, 'frea'), 1.42), 'pasa'), 'antes brais-l')
    # despois: a táboa, con Brais no medio
    d = g(sombra(cx, 404), 'cae-sombra') + g(G(cx + 82, 520, nena_busto((-42, -30, -34, -8), (42, -26, 26, -40), dict(boca='aberta', dx=6), dict(boca='aberta', dx=6)), 1.5), 'senta-2')
    d += g(g(G(0, 0, brais_mesa((-46, -30, -44, -10), (48, -34, 60, -30), dict(boca='aberta', dx=0), dict(boca='aberta', dx=0)), 1.5), 'xira'), 'xira-2', f' style="transform:translate({cx + 214}px,522px)"')
    d += g(G(cx, Y, taboa()), 'cae-taboa')
    d += g(G(cx + 300, Y - 128, torta_c(), .92) + G(cx + 214, 522, C(-44, -10, 7.5, P4) + G(60, -30, liña('M0 0 20 10', ACEIRO_E, 4) + P('M16 4 44 14 38 24 12 14Z', ACEIRO)) + C(60, -30, 7.5, P4), 1.5)
           + G(cx + 120, Y - 134, anaco()) + G(cx + 40, Y - 132, anaco()) + G(cx + 190, Y - 126, cunca(TEAL, w=26)), 'pousa-2')
    s += g(d, 'despois chega-t')
    s += g(G(862, 458, gaivota_mesa(True, -9), .9, flip=True), 'despois rouba')
    return lamina(s, alt, (300, 214, 600, 486))


# ---------- 3. A porta ----------
def porta_de_pe():
    """A folla amarela de pé, vista de fronte. Orixe: bisagra de abaixo; vai cara á esquerda."""
    w, h, r = 236, 372, 118
    s = P(f'M0 0V{-h + r}A{r} {r} 0 0 0 {-w} {-h + r}V0Z', MOST)
    s += ''.join(P(f'M{-b} -32H{-a}V-144H{-b}Z', MOST_E, ' opacity=".38"') for a, b in ((34, 106), (130, 202)))
    s += C(-118, -248, 60, PAREDE) + C(-118, -248, 47, '#79aaab') + liña('M-118-295v94M-165-248h94', PAREDE, 6, ' style="stroke-linecap:butt"')
    return s + C(-212, -160, 8, NATA)


def l3(alt):
    s = cuarto('#f7cdb8', 96)
    x0, cx, dx = 806, -14, 398
    s += G(120, 300, xanela(170, 150, '#79aaab', chove=False, sol=True)) + R(300, 262, 170, 13, MAD_E, 6) + ''.join(C(x, 268, 6.5, NATA) for x in (336, 386, 436)) + G(386, 340, mochila(TEAL, AUGA), .95)
    s += lateral(x0, '#eeb99f', rua_dia(x0 - 40, x0 + 240)) + rua_dia(x0 + 187, 2700)
    s += P(f'M{x0 + 14} 616L{x0 + 100} 676 {x0 - 60} 740 {x0 - 260} 660Z', LUZ, ' opacity=".55"')
    # a táboa, tan chea que xa non cabe nada
    s += G(cx + 100, 520, brais_mesa((-46, -30, -44, -10), (44, -34, 40, -12), dict(boca='sorriso', dx=6), dict(boca='aberta', dx=8)), 1.5) + G(cx + 236, 520, nena_busto((-42, -30, -34, -8), (42, -26, 34, -10), dict(boca='sorriso', dx=7), dict(boca='o', dx=8, rot=5)), 1.5)
    s += G(cx, Y, taboa())
    monte = G(0, 0, tarteira(TEAL, 86)) + G(0, -62, prato(66, MOST)) + G(-6, -66, cunca(CORAL)) + G(18, -64, cunca(NATA)) + G(4, -92, prato(46, AUGA)) + G(4, -97, tarde(galleta(r=14), 'antes', 1.25))
    s += g(G(cx + 60, Y - 136, froiteiro(), .9) + G(cx + 168, Y - 136, torta_c(), .8) + G(cx + 262, Y - 134, xerra(CORAL)) + G(cx + 306, Y - 128, anaco()) + G(cx + 356, Y - 128, monte), 'brinca')
    # a porta, na súa bisagra
    s += g(porta_de_pe(), 'folla-3', f' style="--px:{x0 + 12}px;--py:612px"')
    bis = lambda k, y: g(R(-15, -9, 22, 18, TEAL_E, 3), f'bis b{k}', f' transform="translate({x0 + 12} {y})"') + g(g(C(0, 0, 5.5, '#dfe6dc') + liña('M-3-3 3 3', T, 2), f'parafuso f{k}'), '', f' transform="translate({x0 + 8} {y})"')
    s += g(bis(1, 330) + bis(2, 442) + bis(3, 556), 'antes bisagras')
    # o polbo, coas súas oito culleres, e os barrís
    br = [tentaculo('M-16-40C-44-90-40-130-25-166', (-25, -168, -4)), tentaculo('M16-40C44-90 40-130 25-166', (25, -168, 5)), tentaculo('M-24-30C-60-40-78-90-66-132', (-66, -134, -10)), tentaculo('M24-30C60-40 78-90 66-132', (66, -134, 12)),
          tentaculo('M-26-22C-76-20-108-46-104-88', (-104, -90, -20)), tentaculo('M26-22C76-20 108-46 104-88', (104, -90, 20)), tentaculo('M-22-12C-64 0-116-8-134-42', (-135, -44, -34)), tentaculo('M22-12C64 0 116-8 134-42', (135, -44, 34))]
    s += g(G(480, 556, polbo_mesa('grande', 'o', -4, br), 1.2), 'antes polbo-a tarde', ' style="--t:.74s"')
    s += g(G(dx + 128, 494, polbo_mesa('aberto', 'aberta', 5, br[:-1]), 1.2), 'despois polbo-d')
    s += sombra(dx, 360, Y - 6) + G(dx, Y, porta_mesa(folla=False))
    s += g(G(dx, Y, porta_mesa(barriles=False)) + G(dx + 248, Y - 156, tentaculo('M0 6C-6-30 44-34 56-84', (56, -86, 22), w=17)) + G(dx + 66, Y - 146, prato(60, NATA)) + G(dx + 124, Y - 134, cunca(MOST, w=26)), 'despois taboleiro tarde', ' style="--t:.74s"')
    s += g(porta_de_pe(), 'voa') + g(''.join(elipse(x, y, a, b, NATA) for x, y, a, b in ((dx - 6, Y - 4, 22, 13), (dx + 22, Y + 8, 16, 10), (dx + 340, Y - 4, 24, 14), (dx + 316, Y + 8, 15, 9), (dx + 180, Y + 10, 18, 9))), 'po')
    s += g(g(G(716, 344, gaivota_voa(), .62), 'voa-g'), 'despois rouba')
    return lamina(s, alt, (304, 208, 600, 492))


# ---------- 4. Silencio ----------
RUIDOS_4 = ((418, 276, 'ñam', 48, -9, 0), (520, 256, 'ñam', 30, 6, 3), (350, 336, 'clin', 40, -8, 1), (548, 312, 'clin', 26, 9, 4), (806, 272, 'ja ja', 48, 8, 2), (731, 289, 'ja', 28, -7, 5), (838, 474, 'chof', 38, 7, 1), (842, 424, 'chof', 25, -8, 3), (868, 318, 'ja', 34, 10, 0), (410, 308, 'clin', 25, 6, 5))


def l4(alt):
    s = cuarto('#a9cdc8', 0)
    e = 1.24
    ex, yy = 484, 676
    s += G(96, 300, xanela(180, 160, '#79aaab', chove=False, sol=True)) + G(1130, 620, andel(), 1.5)
    # quen fai o ruído; despois, todos co dedo nos beizos
    p_antes = lambda a, b, c, pel: g(brazo(-18, -44, *a, c, pel) + brazo(18, -44, *b, c, pel), 'antes')
    p_desp = lambda a, b, c, pel: g(brazo(-18, -44, *a, c, pel) + brazo(18, -44, *b, c, pel), 'despois')
    nena_b = P('M-22 0V-42a22 17 0 0 1 44 0V0Z', TEAL) + caras(-80, dict(boca='aberta', dx=5, ollos='pechados'), dict(boca='o', dx=8, rot=4))
    nena_b += p_antes((-42, -40, -20, -58), (40, -40, 24, -58), TEAL, P1) + g(G(2, -62, torrada(), .8), 'antes') + p_desp((-42, -28, -38, -4), (44, -42, 13, -58), TEAL, P1) + g(elipse(8, -66, 7, 5.4, '#8e3b2a') + liña('M12-58 8-69', '#d0946a', 8) + liña('M12-57 8-69', P1, 5.6) + C(13, -57, 7.5, P1), 'despois')
    calar = lambda d: d.replace('class="antes"', 'class="fala"').replace('class="despois"', 'class="cala"')
    s += G(ex + 24, 474, calar(nena_b), 1.5)
    brais_b = carapucha() + P('M-22 0V-42a22 17 0 0 1 44 0V0Z', MOST) + G(0, -80, cabeza(P4, 'curto', NEGRO, boca='aberta', dx=-3, ollos='pechados'), cls='antes') + G(0, -80, cabeza(P4, 'curto', NEGRO, boca='o', dx=-8, rot=-4), cls='despois')
    brais_b += p_antes((-44, -56, -44, -92), (44, -56, 46, -92), MOST, P4) + p_desp((-44, -42, -13, -58), (42, -28, 38, -4), MOST, P4) + g(elipse(-8, -66, 7, 5.4, '#6e2c20') + liña('M-12-58-8-69', '#6a4229', 8) + liña('M-12-57-8-69', '#96664a', 5.6) + C(-13, -57, 7.5, P4), 'despois')
    s += G(ex + 290, 474, calar(brais_b), 1.5)
    s += sombra(ex - 200, 540, yy)
    br = [tentaculo('M-24-30C-54-40-62-90-50-126', (-50, -128, -8)), tentaculo('M24-30C54-40 66-84 56-122', (56, -124, 10)), tentaculo('M-26-22C-74-20-94-50-88-88', (-88, -90, -16)), tentaculo('M-22-12C-60 0-100-2-116-32', (-117, -34, -30))]
    s += G(366, yy - 200, g(polbo_mesa('aberto', 'aberta', 5, br), 'fala') + g(polbo_mesa('grande', 'chist', 6, br[:1] + br[2:] + [tentaculo('M24-24C60-30 66-60 34-54 20-52 12-46 6-40', None)]), 'cala'), 1.2)
    s += G(ex - 372 * e - 6, yy, porta_mesa(), e) + G(ex - 64, yy - 190, cunca(CORAL)) + G(ex - 122, yy - 178, galletas(5))
    s += G(ex, yy, recuncho(G(125, -112, elipse(0, 4, 76, 15, MOST_E) + elipse(0, 0, 76, 15, MOST) + G(0, -14, g(vieira(1), 'vieira'), .9))), e) + g(ruido(ex + 155, yy - 214, 'clac!', 58, NATA, -6), 'clac')
    s += G(ex + 155, yy - 294 * e + 2, g(gaivota_mesa(False, 2), 'antes g-baixa') + g(gaivota_mesa(True, -9), 'despois rouba'), .72)
    s += G(ex + 366, yy + 4, maleta(), 1.1) + G(ex + 364, yy - 36, g(cangrexo(-6, 'aberta'), 'fala') + g(cangrexo(-6, 'sorriso'), 'cala'), 1.02) + G(ex + 298, yy - 92, cunca(AUGA, w=26))
    s += g(''.join(ruido(x, y, r, q, ('#8e3b2a', '#17323a', '#2f666c')[k % 3], a, f'rui r{f}').replace('<text', '<g class="rui-i"><text').replace('</text>', '</text></g>') for k, (x, y, r, q, a, f) in enumerate(RUIDOS_4)), 'antes ruidos')
    return lamina(s, alt, (312, 206, 576, 494))


# ====================== Fóra: a rúa, a costa, o peirao e o mar ======================
# As láminas 5 e 6 comparten mundo e coordenadas: por iso a mesa que sae pola porta na 5 é a que segue na 6.
MURO, COSTA_A, COSTA_B, PEIRAO, CAE = 770, 1500, 2350, 2960, 320
PEZAS_F = dict(recuncho=250, pasar=506, escaleira=802, banco=1144, libros=1356)


def chan_fora(x):
    """Canto baixou o chan en cada punto da rúa."""
    return 0 if x <= COSTA_A else CAE if x >= COSTA_B else CAE * (x - COSTA_A) / (COSTA_B - COSTA_A)


def tellado_corte(x0):
    """O tellado de Miudiños, visto no corte da casa: sae unha ala por riba da porta."""
    e = x0 + 188
    s = P(f'M{e - 1500} 70H{e}V96H{e - 1500}Z', '#e4d3a8') + P(f'M{e - 1500} -900H{e - 1500}V70H{e}L{e - 420} -190Z', LUZ)
    return s + liña(f'M{e + 74} 142L{e - 900} -430', CORAL, 44) + liña(f'M{e + 74} 142L{e - 900} -430', CORAL_E, 6, ' transform="translate(6 26)"')


def casas_rua(x0=1484, x1=2400):
    """Unha fila de casas de Cee, con galerías. Na costa van baixando chanzo a chanzo."""
    c = ('#e9d8b4', '#efe2c4', '#cfd6c8', '#e3c9a6', '#d9c3a0', '#dfe3c1')
    dat = ((112, 236, 4, 3, True), (96, 176, 3, 2, False), (124, 286, 5, 3, False), (104, 206, 4, 3, True), (92, 150, 3, 2, False), (116, 256, 4, 3, True), (100, 190, 3, 3, False))
    s, x, k = '', x0, 0
    while x < x1:
        w, h, p, co, ga = dat[k % len(dat)]
        s += G(n1(x + w / 2), n1(590 + chan_fora(x + w * .8)), E.edificio(w, h + 30, c[k % len(c)], p, co, ga, (), 'punta' if h < 180 else 'plano', escuro='#7fa3a4'))
        x += w + (6 if k % 3 else 34)
        k += 1
    return s.replace('#e8ece2', '#f6f1e2')


def terra_fora(x0=950, x1=PEIRAO, fondo=1500):
    """A beirarrúa: baixa a costa e remata no canto do peirao."""
    b = lambda dy: f'M{x0} {584 + dy}H{COSTA_A}L{COSTA_B} {584 + CAE + dy}H{x1}'
    s = P(b(0) + f'V{fondo}H{x0}Z', '#d5d3c0') + liña(b(4), '#bdbda9', 8, ' style="stroke-linecap:butt"')
    r = _r(4)
    raia = ''
    for x in range(int(x0) + 40, x1 - 40, 74):
        y = 612 + chan_fora(x) + r.choice((0, 18, 34, 74, 92))
        m = CAE / (COSTA_B - COSTA_A) if COSTA_A < x < COSTA_B else 0
        l = r.randint(26, 58)
        raia += f'M{x} {n1(y)}l{l} {n1(l * m)}'
    s += liña(raia, '#bdbda9', 4)
    s += P(b(136) + f'V{fondo}H{x0}Z', '#aab4a8') + liña(b(136), '#eceadb', 9, ' style="stroke-linecap:butt"')
    return s


def banco(w=206, h=116, d=30):
    """8. O banco da rúa, cun taboleiro por riba."""
    pe = lambda x: liña(f'M{x} {-h + 10}C{x - 12} -70 {x + 10} -50 {x - 2} -3M{x - 12}-3H{x + 12}', T, 7)
    s = ''.join(G(0, -24, pe(x)) for x in (34, w - 34)).replace(T, '#0f252c') + ''.join(pe(x) for x in (28, w - 28))
    return s + ''.join(R(0, n1(-h - d + k * 11), w, 9, c, 3) for k, c in enumerate(('#7f9a5c', ALGA, '#a3b87c'))) + R(0, -h, w, 10, '#6d864e', 3)


def libros_mesa(w=214, h=112, d=52):
    """9. O andel dos contos, deitado: as cubertas quedan cara arriba."""
    s = ''.join(liña(f'M{x} {-h + 8}L{x - 8} -4M{x + 26} {-h + 8}L{x + 34} -4M{x - 4} -44H{x + 30}', MAD_T, 8) for x in (26, w - 52))
    s += R(0, -h - d, w, d + 4, MAD, 4) + R(6, -h - d + 5, w - 12, d - 6, '#e4bd80', 3) + R(0, -h, w, 15, MAD_E, 4)
    cs = ((CORAL, NATA), (TEAL, NATA), (MOST, NATA), (NATA, CORAL), (OLIVA, NATA), (CEO, NATA), (CORAL, NATA), (AUGA, NATA), (MOST, NATA))
    for i, (c, f) in enumerate(cs):
        x, y = 12 + (i // 3) * 66, -h - d + 8 + (i % 3) * 14
        s += R(x, y, 58, 12, c, 1.5) + [elipse(x + 29, y + 6, 8, 3, f), liña(f'M{x + 14} {y + 6}h30', f, 2.4), liña(f'M{x + 16} {y + 6}q7-4 13 0t13 0', f, 2.4)][i % 3]
    return s


def rampla(w=318, cae=120, h=112, d=40):
    """10. A rampla do pikler, costa abaixo: as laranxas chegan soas."""
    p = lambda x, y: f'{n1(x)} {n1(y)}'
    m = cae / w
    s = ''.join(liña(f'M{x} {n1(-h - d + 12 + x * m)}V{n1(x * m - d)}', MAD_T, 9) for x in (34, w - 40)) + ''.join(liña(f'M{x} {n1(-h + 8 + x * m)}V{n1(x * m - 4)}', MAD_E, 11) for x in (26, w - 30))
    s += P(f'M0 {-h - d}L{w} {-h - d + cae}V{-h + cae}L0 {-h}Z', '#c98f4f') + P(f'M10 {-h - d + 8}L{w - 6} {n1(-h - d + 8 + cae - 4)}V{n1(-h + cae - 10)}L10 {-h - 6}Z', MAD_C)
    s += liña(''.join(f'M{x} {n1(-h - d + 12 + x * m)}V{n1(-h - 9 + x * m)}' for x in range(30, w - 8, 40)), '#c98f4f', 5)
    return s + P(f'M0 {-h}L{w} {-h + cae}v13L0 {-h + 13}Z', MAD_E) + liña(f'M0 {-h - d}L{w} {-h - d + cae}', '#a9743f', 6)


def carretilla(w=214, h=118, d=40, baixa=80):
    """11. A carretilla, cunha bandexa grande. `baixa`: canto desce o chan de punta a punta."""
    s = liña(f'M20 {-h + 40}L-14 {-h + 26}', '#8a5a3c', 9) + liña(f'M44 {-h + 40}V-2M44-2h-14', FERRO, 8) + G(166, baixa * .78 - 26, C(0, 0, 27, T) + C(0, 0, 13, MOST) + C(0, 0, 4, T)) + liña(f'M40 {-h + 46}L166 {n1(baixa * .78 - 26)}', FERRO, 8)
    s += P(f'M4 {-h}H{w - 4}L{w - 34} {-h + 62}H40Z', CORAL) + P(f'M4 {-h}H{w - 4}L{w - 8} {-h + 12}H8Z', CORAL_E)
    return s + R(-6, -h - d, w + 12, d + 4, NATA, 10) + R(2, -h - d + 6, w - 4, d - 10, '#efe3c4', 7) + R(-6, -h, w + 12, 9, '#e4d3a8', 4)


def bombo(w=196, h=104, d=54):
    """12. O bombo da banda."""
    a = w / 2
    s = P(f'M0 {-h - d / 2}V-22A{a} 24 0 0 0 {w} -22V{-h - d / 2}Z', CORAL)
    n = 9
    xs = [a - a * math.cos(math.pi * k / n) for k in range(n + 1)]
    yb = lambda x, y0, r: y0 + r * math.sqrt(max(0, 1 - ((x - a) / a) ** 2))
    s += liña('M' + 'L'.join(f'{n1(x)} {n1(yb(x, -h - d / 2 + 14, d / 2) if k % 2 == 0 else yb(x, -34, 24))}' for k, x in enumerate(xs)), NATA, 4.5)
    s += P(f'M0 -34A{a} 24 0 0 0 {w} -34V-22A{a} 24 0 0 1 0 -22Z', TEAL_E) + P(f'M0 {-h - d / 2}A{a} {d / 2} 0 0 0 {w} {-h - d / 2}V{-h - d / 2 + 14}A{a} {d / 2} 0 0 1 0 {-h - d / 2 + 14}Z', TEAL_E)
    return s + elipse(a, -h - d / 2, a, d / 2, TEAL) + elipse(a, -h - d / 2, a - 7, d / 2 - 4, NATA) + elipse(a, -h - d / 2, a - 26, d / 2 - 12, '#f3ead0')


def dorna(w=360, h=108, d=46):
    """13. A dorna, coa quilla cara arriba."""
    s = ''.join(liña(f'M{x} -46L{x - 16} -3M{x + 14} -46L{x + 30} -3', MAD_T, 9) for x in (74, w - 90))
    s += P(f'M0-40C30 {-h - 6} 90 {-h - 6} {w / 2} {-h - 6}S{w - 34} {-h - 12} {w}-52C{w - 40} -26 40-22 0-40Z', TEAL) + P(f'M0-40C40-22 {w - 40}-26 {w}-52L{w - 6}-42C{w - 50}-12 46-8 4-28Z', NATA)
    s += liña(f'M22-60C70 {-h + 26} 130 {-h + 22} {w / 2} {-h + 21}S{w - 52} {-h + 14} {w - 20}-64M40-72', TEAL_E, 4) + liña(f'M50-88C100 {-h + 6} 260 {-h + 4} {w - 46}-88', TEAL_E, 3.5)
    # o pano que fai de mantel, para que os pratos teñan onde pousar
    return s + P(f'M44 {-h - d + 12}H{w - 56}Q{w - 40} {-h - d + 12} {w - 38} {-h - 16}L{w - 46} {-h + 18}Q{w - 80} {-h + 8} {w / 2} {-h + 10}T46 {-h + 20}L30 {-h - 16}Q30 {-h - d + 12} 44 {-h - d + 12}Z', NATA) + liña(f'M34 {-h - 8}Q{w / 2} {-h - 18} {w - 40} {-h - 9}', CORAL, 5) + liña(f'M38 {-h + 8}Q{w / 2} {-h - 2} {w - 44} {-h + 7}', CORAL, 5)


def nasa(h=90, w=74):
    """Nasa do polbo, das do porto."""
    s = P(f'M{-w / 2} 0V{-h + 24}Q{-w / 2} {-h} 0 {-h}T{w / 2} {-h + 24}V0Z', '#d9c79a', ' opacity=".55"')
    s += liña(''.join(f'M{x} -2V{-h + 10}' for x in range(-24, 30, 12)) + ''.join(f'M{-w / 2 + 3} {y}H{w / 2 - 3}' for y in range(-14, -h + 14, -15)), '#8f7a4a', 2.4)
    return s + liña(f'M{-w / 2} 0V{-h + 24}Q{-w / 2} {-h} 0 {-h}T{w / 2} {-h + 24}V0Z', '#a9743f', 7) + C(0, n1(-h * .45), 10, CORAL)


def taboa_surf(w=300, h=104, d=36):
    """14. A táboa de surf, sobre dúas nasas: xa asoma por riba da auga."""
    s = G(64, -10, nasa(h - 12)) + G(170, -10, nasa(h - 12))
    f = lambda y, c: P(f'M4 {y - d / 2}C6 {y - d - 2} 60 {y - d} 120 {y - d}C210 {y - d} 270 {y - d + 4} {w} {y - d / 2}C270 {y - 4} 210 {y} 120 {y}C60 {y} 6 {y + 2} 4 {y - d / 2}Z', c)
    return s + f(-h + 9, MOST_E) + f(-h, MOST) + liña(f'M8 {-h - d / 2}H{w - 14}', NATA, 5) + recorta(f(-h, '#000'), P(f'M196 {-h - d}h22l-10 {d}h-22ZM232 {-h - d}h12l-10 {d}h-12Z', CORAL))


def colchoneta(w=214, c=CORAL, d=46):
    """15. Colchoneta na auga. Orixe: na liña da auga."""
    n = 6
    p = w / n
    s = P('M8-8' + f'q{n1(p / 2)} 26 {n1(p)} 0' * n + f'V-24H8Z', CORAL_E if c == CORAL else '#76a8a6' if c == AUGA else MOST_E)
    s += ''.join(R(n1(8 + k * p), -14 - d, n1(p + .6), d + 8, c if k % 2 == 0 else NATA, 11) for k in range(n))
    return s + R(-22, -14 - d + 3, 34, d + 2, c, 14) + liña(f'M-14 {-d - 2}q18-7 20 0', '#ffffff', 4, ' opacity=".5"')


def interior_corte(cor='#f7cdb8', sombra_c='#eeb99f', x0=MURO):
    """A sala, cortada polo muro da rúa. Vai despois do que hai fóra, para tapalo."""
    xc, yc = x0 + 155, 711.6
    s = P(f'M-1500 -900H{x0}V600H-1500Z', cor) + R(-1500, 584, x0 + 1500, 16, NATA)
    s += P(f'M-1500 600H{x0}L{xc} {yc}V1500H-1500Z', MAD) + R(-1500, 600, x0 + 1500, 5, '#c08f4e')
    s += liña(''.join(f'M{x} {634 + (k % 3) * 24}h{70 + k % 2 * 40}' for k, x in enumerate(range(-600, x0 - 120, 210))), '#c08f4e', 3, ' opacity=".6"')
    return s + lateral(x0, sombra_c, '')


def balea_agarda():
    """A balea pequena, agardando no mar. Mira á esquerda, cara á casa."""
    s = G(112, 6, P('M8 0C10-26 2-40 0-54 28-52 46-66 48-88 28-90 10-82 1-68-8-86-28-94-48-90-44-70-26-56-13-54-11-38-12-22-18 0Z', AUGA), rot=10, cls='cola-b')
    s += P('M94 4C100-68 48-116-18-116-82-116-118-74-118-14L-116 4Z', AUGA) + P('M2 4C-24-18-70-26-117-17L-116 4Z', NATA) + C(-58, -60, 19, NATA) + C(-63, -58, 10.5, T) + C(-60, -63, 3.4, NATA)
    return s + liña('M-94-32q15 9 30-1', T, 5) + g(liña('M-4-122q-3-22-21-24M-4-122q3-22 21-24M-4-122v-28', '#eef5f3', 6), 'chafariz', ' style="transform-origin:-4px -122px"')


def dado_mesa(quen, x, chan_=0, h=120, d=32):
    """Pon a alguén detrás dun anaco de mesa que está na altura h."""
    return G(x, n1(Y + chan_ - h - d + 14), quen, 1.45)


# ---------- 5. Entón saíu a mesa ----------
def l5(alt):
    pz = PEZAS_F
    fora = R(700, -900, 3000, 1600, '#cfe3df') + nube(1010, 190, 1) + nube(1420, 260, .8) + nube(1760, 150, 1.1)
    fora += R(700, 432, 3000, 400, '#79aaab') + ondas_trazo(452, 150, '#cfe3df', x0=760, x1=2300, w=3, op=.8, dy=22)
    fora += g(P('M1500 436q150-52 330-44t420 44Z', '#5f9599') + G(1760, 398, faro_lonxe(96, True)), 'lonxe-5')
    fora += g(G(836, 474, balea_agarda(), .44), 'balea-5')
    fora += casas_rua(x1=2000) + terra_fora(700)
    # farois da rúa
    fora += ''.join(R(x - 4, 372, 8, 214, '#2c515a') + liña(f'M{x} 374q0-22 22-22', '#2c515a', 7) + P(f'M{x + 12} 352h22l6 24h-34Z', '#2c515a') + elipse(x + 23, 379, 11, 6, '#f9cf74') for x in (1080,))
    # o que sae
    g2 = sombra(pz['escaleira'], 336, Y, .35).replace('#c08f4e', '#aeae98') + G(pz['escaleira'], Y, escaleira()) + G(pz['escaleira'] + 166, Y - 126, tarteira(TEAL, 84)) + G(pz['escaleira'] + 262, Y - 124, galletas(4))
    # ao saír, a nena celébrao detrás do banco e o cangrexo, enriba
    festa = g(G(pz['banco'] + 116, Y - 116 - 30 + 16, nena_busto((-44, -58, -46, -92), (44, -58, 46, -92), dict(boca='aberta', dx=3), dict(boca='aberta', dx=3)), 1.5), 'despois celebra')
    g3 = sombra(pz['banco'], 206, Y, .35).replace('#c08f4e', '#aeae98') + G(pz['banco'], Y, banco()) + G(pz['banco'] + 44, Y - 128, froiteiro(), .84) + g(G(pz['banco'] + 160, Y - 124, cangrexo(4, 'aberta'), .8), 'despois celebra')
    m = fora + tellado_corte(MURO) + g(g(g2, 'peza'), 'pz2', f' style="--o:{pz["escaleira"]}px"') + festa + g(g(g3, 'peza'), 'pz3', f' style="--o:{pz["banco"]}px"')
    m += interior_corte() + grilanda(-60, 360, 112, 26, 9) + grilanda(360, 768, 112, 24, 9)
    m += G(150, 300, cadro(NATA, 'barco', -4), 1.4) + G(560, 296, reloxo(18, 50), .9)
    m += P(f'M{MURO + 14} 616L{MURO + 100} 676 {MURO - 60} 740 {MURO - 260} 660Z', LUZ, ' opacity=".6"')
    # dentro: o recuncho, coa vieira, e a táboa de pasar
    m += G(pz['recuncho'] - 372 - 6, Y, porta_mesa()) + G(pz['recuncho'] - 120, Y - 146, cunca(MOST))
    m += sombra(pz['recuncho'], 250) + G(pz['recuncho'], Y, recuncho(G(125, -112, elipse(0, 4, 76, 15, MOST_E) + elipse(0, 0, 76, 15, MOST) + G(0, -14, vieira(1), .9))))
    g1 = sombra(pz['pasar'], 290) + G(pz['pasar'], Y, taboa_pasar()) + G(pz['pasar'] + 60, Y - 126, prato(60, AUGA, galleta(-8, -3) + galleta(10, -4))) + G(pz['pasar'] + 138, Y - 124, cunca(CORAL)) + G(pz['pasar'] + 214, Y - 124, empanada(84))
    m += g(g(g1, 'peza'), 'pz1', f' style="--o:{pz["pasar"]}px"')
    m += g(recorta(R(-1500, -900, 1500 + MURO + 108, 2400, '#000'), g(g2, 'peza')), 'pz2', f' style="--o:{pz["escaleira"]}px"')
    # quen tira: a nena, e o cangrexo tira dela
    tira = G(94, Y + 6, G(0, 0, nena(1.5, (-40, -84, -58, -84), (-6, -66, -54, -76), dict(boca='o', dx=6, ollos='pechados'), dict(boca='o', dx=6, ollos='pechados'))), rot=9) + G(186, Y + 14, cangrexo(-5, 'triste'), .86)
    m += g(g(tira, 'tiron'), 'tira', f' style="--o:{pz["pasar"] - 6}px"')
    m += G(pz['banco'] - 20, Y - 330, g(g(G(0, 0, gaivota_voa(), .9), 'voa-g'), 'despois rouba'))
    return lamina(g(m, 'mundo-5'), alt, (300, 210, 600, 490))


# ---------- 6. A costa ----------
FIN_X = 3860


def l6(alt):
    pz = dict(PEZAS_F, rampla=1576, carretilla=1906, bombo=2132, dorna=2356, surf=2730, c1=3036, c2=3262)
    yc = lambda x: Y + chan_fora(x)
    ceo = '<linearGradient id="solpor"><stop offset="0" stop-color="#cfe3df"/><stop offset=".3" stop-color="#fce6ad"/><stop offset=".66" stop-color="#f7cdb8"/><stop offset="1" stop-color="#f0a98d"/></linearGradient>'
    s = g(ceo + R(560, -900, FIN_X - 560, 2300, 'url(#solpor)') + R(560, 560, FIN_X - 560, 900, '#79aaab'), 'ceo-fixo')
    s += casas_rua()
    s += ''.join(G(x, chan_fora(x), R(-4, 372, 8, 214, '#2c515a') + liña('M0 374q0-22 22-22', '#2c515a', 7) + P('M12 352h22l6 24H6Z', '#2c515a') + elipse(23, 379, 11, 6, '#f9cf74')) for x in (1080, 1690, 2110))
    s += terra_fora(930)
    corda = ((1004, 190), (1103, 352), (1713, 352 + chan_fora(1690)), (2133, 352 + chan_fora(2110)), (2620, 640), (2948, 660))
    s += R(2616, 640, 9, 262, '#2c515a', 3) + R(2944, 660, 9, 242, '#2c515a', 3)
    for k, ((xa, ya), (xb, yb)) in enumerate(zip(corda, corda[1:])):
        n, cae_ = max(2, round((xb - xa) / 92)), 26 + (xb - xa) * .07
        pt = lambda q: (xa + (xb - xa) * q, ya + (yb - ya) * q + 4 * cae_ * q * (1 - q))
        s += liña(f'M{xa} {ya}Q{n1((xa + xb) / 2)} {n1((ya + yb) / 2 + 2 * cae_)} {xb} {yb}', '#6d5a3c', 2.6)
        s += ''.join(G(n1(pt((q + .5) / n)[0]), n1(pt((q + .5) / n)[1] - 2), farol(False, (CORAL, MOST, NATA, AUGA)[(q + k) % 4]), 1.05) for q in range(n))
    # o mar de preto e o canto do peirao
    mar = P(onda_d(938, 7, 150, PEIRAO - 300, FIN_X + 900, 1500), '#5f9599') + ondas_trazo(962, 170, '#a9cdc8', x0=PEIRAO + 30, x1=FIN_X + 900, w=4, dy=14)
    s += recorta(R(PEIRAO, -900, 2400, 2600, '#000'), g(mar, 'corre c1')) + R(PEIRAO - 26, 904, 26, 600, '#8d978f') + R(PEIRAO - 30, 898, 34, 14, '#eceadb', 4)
    s += liña(''.join(f'M{x} {1062 + (k % 3) * 26}h{70 + k % 2 * 40}' for k, x in enumerate(range(COSTA_B + 40, PEIRAO - 120, 96))), '#93a096', 4) + ''.join(C(PEIRAO - 6, y, 17, T) + C(PEIRAO - 6, y, 7, '#8d978f') for y in (964, 1020))

    def anaco_(nome, x, detras_, peza, enriba, w):
        return detras_ + sombra(x, w, yc(x) + 2, .4).replace('#c08f4e', '#a5a58f') + G(x, n1(yc(x)), peza) + enriba
    m = {}
    # escaleira e banco
    x = pz['escaleira']
    kid = lambda pel, tipo, c, roupa, e, d, **k: busto(pel, tipo, c, roupa, e, d, **k)
    m['esc'] = dado_mesa(kid(P3, 'coletas', ROXO, CORAL, (-42, -28, -34, -6), (42, -40, 22, -56), pecas=True, dx=4, boca='aberta'), x + 214, h=112, d=30) + G(x, Y, escaleira()) + G(x + 166, Y - 126, tarteira(TEAL, 84)) + G(x + 262, Y - 124, galletas(4)) + G(x + 312, Y - 122, cunca(NATA, w=24))
    x = pz['banco']
    m['ban'] = anaco_('banco', x, dado_mesa(kid(P2, 'rizo', NEGRO, MOST, (-42, -40, -24, -56), (42, -28, 34, -6), raias=NATA, dx=-3, boca='aberta'), x + 62) + G(x + 160, Y - 92, pai((-54, -70, -30, -52), (52, -74, 34, -52), roupa=TEAL), .98), banco(), G(x + 60, Y - 130, prato(60, NATA)) + G(x + 112, Y - 126, froiteiro(), .8) + G(x + 180, Y - 128, cunca(AUGA)), 206)
    # 1. a avoa
    x = pz['libros']
    ay = Y - 112 - 52 + 16
    det = g(G(x + 96, Y - 30, G(-46, -78, cadeira(OLIVA, '#7a8050'), .74, rot=-16) + avoa(False), 1.45) + G(x + 96, Y - 30, brazo(-17, -72, -40, -78, -40, -104, OLIVA, P1) + brazo(17, -72, 34, -56, 34, -40, OLIVA, P1), 1.45), 's0')
    det += g(G(x + 64, Y - 20, cadeira(OLIVA, '#7a8050'), 1.06) + G(x + 108, ay, avoa() + brazo(-18, -44, -40, -28, -30, -6, OLIVA, P1) + brazo(18, -44, 44, -40, 40, -66, OLIVA, P1), 1.45), 'a0')
    m['lib'] = anaco_('libros', x, det, libros_mesa(), G(x + 40, Y - 142, cunca(NATA, w=26)) + G(x + 176, Y - 138, queixo(), .82), 214)
    # rampla
    x = pz['rampla']
    lar = lambda k, dx: g(C(0, 0, 13, '#e08a2e') + C(-4, -4, 3, '#f3b05f') + liña('M0-12v-4', CART_E, 3), f'laranxa la{k}', f' style="--lx:{x + dx}px;--ly:{n1(Y - 112 - 22 + dx * 120 / 318)}px"')
    m['ram'] = sombra(x, 300, Y + 66, .001) + G(x, Y, rampla()) + lar(1, 40) + lar(2, 150) + lar(3, 250)
    # 2. o can
    x = pz['carretilla']
    base = yc(x)
    m['car'] = g(G(x + 110, base - 96, can(servilleta_=False), 1.4), 's1') + g(G(x + 106, base - 140, can(), 1.45), 'a1') + sombra(x, 214, base + 30, .3).replace('#c08f4e', '#a5a58f') + G(x, n1(base), carretilla()) + G(x + 44, base - 136, galletas(3, CORAL))
    m['car'] += g(G(x + 128, base - 134, prato(74, AUGA)) + G(x + 128, base - 142, liña('M-26 0Q0 12 26-2', '#b0503c', 13)), 's1') + g(G(x + 156, base - 134, prato(74, AUGA)) + G(x + 104, base - 142, liña('M-22-2q6 8 14 2M-22-2q-8 8-4 18', '#b0503c', 9) + R(-34, -6, 24, 14, '#e8d3a8', 7) + R(10, -4, 26, 14, '#e8d3a8', 7)), 'a1')
    # bombo
    x = pz['bombo']
    base = yc(x + 100)
    m['bom'] = G(x + 100, n1(base - 104 - 54 + 26), kid(P1, 'media', NEGRO, AUGA, (-42, -30, -36, -8), (42, -30, 36, -8), dx=-4), 1.45) + sombra(x, 190, base + 2, .4).replace('#c08f4e', '#a5a58f') + G(x, n1(base), bombo()) + G(x + 60, base - 134, empanada(80)) + G(x + 146, base - 134, cunca(TEAL, w=26))
    # 3. a mariñeira
    x = pz['dorna']
    base = yc(x)
    ra, te = mariñeira(False)
    rb, td = mariñeira(True)
    m['dor'] = g(G(x + 170, base - 136, ra + G(0, -82, te) + brazo(-19, -46, -44, -30, -34, -6, NATA, P2) + brazo(19, -46, 46, -44, 24, -62, NATA, P2) + G(24, -58, cunca(MOST, w=20)), 1.5), 's2') + sombra(x + 20, 320, base + 2, .4).replace('#c08f4e', '#a5a58f') + G(x, base, dorna())
    m['dor'] += g(G(x + 170, base - 122, G(0, 6, ra) + liña('M-44-2Q0-26 44-2', NATA, 19) + liña('M-34-9q34-16 68 0', TEAL, 5) + G(2, -34, td, rot=13), 1.5) + ruido(x + 228, base - 232, 'z', 30, TEAL_E, 8, 'zz z1') + ruido(x + 252, base - 262, 'z', 40, TEAL_E, -6, 'zz z2'), 'a2')
    m['dor'] += G(x + 78, base - 134, galletas(5)) + G(x + 276, base - 132, xerra(CORAL), .9)
    # surf
    x = pz['surf']
    pb = [tentaculo('M-24-30C-54-40-62-90-50-126', (-50, -128, -8)), tentaculo('M-26-22C-74-20-94-50-88-88', (-88, -90, -16)), tentaculo('M26-22C74-20 94-50 88-88', (88, -90, 16)), tentaculo('M24-30C54-40 66-84 56-122', (56, -124, 10))]
    m['sur'] = G(x + 118, base - 126, polbo_mesa('aberto', 'aberta', 5, pb), 1.2) + G(x, base, taboa_surf()) + G(x + 66, base - 124, prato(60, NATA, galleta(-9, -3) + galleta(9, -4))) + G(x + 164, base - 122, cunca(CORAL))
    # colchonetas e nena
    ya = 1004
    m['co1'] = G(pz['c1'], ya, colchoneta()) + G(pz['c1'] + 60, ya - 40, torta_c(), .78) + G(pz['c1'] + 152, ya - 38, xerra(MOST), .86)
    m['co2'] = G(pz['c2'] + 74, ya - 34, nena_busto((-42, -30, -36, -6), (40, -56, 46, -88), dict(boca='aberta', dx=6), dict(boca='aberta', dx=6)), 1.45) + G(pz['c2'], ya, colchoneta(c=AUGA)) + G(pz['c2'] + 140, ya - 38, galletas(6, CORAL)) + G(pz['c2'] + 192, ya - 38, anaco(), .9)
    s += ''.join(m[k] for k in ('esc', 'ban', 'lib', 'ram', 'car', 'bom', 'dor', 'sur'))
    # 4. a balea
    bx, by = 3500, 1000
    ondas_b = g(P(onda_d(1016, 9, 190, PEIRAO - 100, FIN_X + 1140, 1500), TEAL) + ondas_trazo(1046, 190, '#5f9599', x0=PEIRAO, x1=FIN_X + 1000, w=4, dy=0), 'corre c2') + g(P(onda_d(1066, 11, 240, PEIRAO - 240, FIN_X + 1400, 1500), TEAL_E), 'corre c3')
    auga = m['co1'] + m['co2'] + g(G(bx + 160, by, balea_agarda(), 1.5), 's3') + g(G(bx, by, balea_boca(), 1.42) + G(bx + 104, by - 194, gaivota_mesa(True, -9), .86, flip=True), 'a3')
    s += recorta(R(PEIRAO, -900, 2400, 2600, '#000'), g(auga, 'flota') + ondas_b)
    # Brais, coa costa por diante e o cangrexo enriba
    b = brais_lado(xiro=-4, brazo_e=(-46, -52, -50, -84), brazo_d=(34, -56, 44, -88), enriba=G(-6, -108, cangrexo(-4, 'aberta'), .66))
    # dentro da casa
    s += tellado_corte(MURO) + interior_corte() + grilanda(360, 768, 112, 24, 9)
    s += G(PEZAS_F['pasar'], Y, taboa_pasar()) + G(PEZAS_F['pasar'] + 138, Y - 124, cunca(CORAL)) + G(PEZAS_F['pasar'] + 214, Y - 124, empanada(84)) + recorta(R(-1500, -900, 1500 + MURO + 108, 2400, '#000'), m['esc'])
    s += g(g(sombra(-78, 150, 3, .35).replace('#c08f4e', '#8f8f7c') + g(liña('M-196-34H-122M-226-84H-132M-206-136H-128M-184-186H-118', NATA, 7), 'estela-6') + g(f'<g transform="scale(-1.36 1.36)">{b}</g>', 'bota'), 'brais-6'), 'corre-6', f' style="transform:translate(1130px,{Y + 66}px)"')
    alvos = '1452 2016 2526 3560'
    lon = g(C(0, 0, 44, '#fbd36b') + C(0, 0, 62, '#fbd36b', ' opacity=".35"'), 'sol-6', ' transform="translate(1010 300)"') + R(0, 380, 2400, 700, '#79aaab') + ondas_trazo(404, 190, '#cfe3df', x0=0, x1=2300, w=3, op=.7, dy=26) + P('M980 384q150-60 330-52t480 52Z', '#5f9599') + G(1330, 336, faro_lonxe(120, True)) + nube(300, 150, 1.2) + nube(820, 90, 1) + nube(1420, 170, 1.3)
    lonxe = f'<svg class="lonxe" viewBox="0 0 2400 1080" aria-hidden="true">{lon}</svg>'
    return lonxe + lamina(s, alt, (560, 110, 700, 640)).replace('viewBox="0 0 1200 700"', f'viewBox="560 -60 {FIN_X - 560} 1180"').replace('<svg ', f'<svg data-alvos="{alvos}" data-costa="{COSTA_A} {COSTA_B} {CAE}" data-foco="890 3530" ', 1)


# ---------- 7. A noite ----------
TERRA_N, TERRA_N2, MURO_N = '#1b3a44', '#234953', '#2b4d56'


def de_noite(d, k=.52, fondo=(18, 48, 59)):
    """As mesmas cores, sen luz: cada unha mesturada co azul da noite."""
    def m(c):
        r = [int(c[1][i:i + 2], 16) for i in (0, 2, 4)] if len(c[1]) == 6 else [int(x * 2, 16) for x in c[1][:3]]
        return '#' + ''.join(f'{round(a * (1 - k) + b * k):02x}' for a, b in zip(r, fondo))
    return re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])', m, d)


def luciña(x, y, r=5, c='#ffe9ae'):
    return C(n1(x), n1(y), r * 3.4, c, ' opacity=".13"') + C(n1(x), n1(y), r * 2, c, ' opacity=".22"') + C(n1(x), n1(y), r, c)


def fila_mesa(pezas, x, y, e, s_=1, luz_cada=1):
    """Unha ringleira de anacos en pequeno, na orde do conto. s_=-1: cara á esquerda."""
    d, luces = '', ''
    for f, w in pezas:
        if s_ < 0:
            x -= w * e
        d += G(n1(x), n1(y), f(), e)
        luces += luciña(x + w * e / 2, y - 205 * e, max(2.2, 13 * e))
        x += w * e + 6 * e if s_ > 0 else -6 * e
    return de_noite(d, .3) + luces, x


def l7(alt):
    r = _r(12)
    s = R(-1500, -900, 4200, 1600, NOITE)
    s += ''.join(astro(r.randint(-240, 1440), r.randint(-60, 330), 4.5 + k % 4) for k in range(54))
    # o mar, o faro aceso e as baleas, xa durmidas
    s += R(-1500, 402, 4200, 400, '#0f2a34') + ondas_trazo(424, 150, '#1d414c', x0=560, x1=1500, w=3, dy=20) + ondas_trazo(496, 170, '#1d414c', x0=640, x1=1500, w=3.5, dy=22)
    s += P('M850 404q90-34 180-30t220 30Z', '#0c2129') + P('M986 306 640 262V330L986 316Z', '#fce6ad', ' opacity=".2"') + G(990, 382, faro_c(66, 26, 17)) + G(990, 316, R(-13, -4, 26, 6, T, 2) + R(-7, -17, 14, 14, '#fce6ad') + P('M-10-16q10-14 20 0Z', CORAL))
    s += de_noite(G(1064, 470, balea(True, True), .34, flip=True) + G(968, 476, balea_cria(True, True), .22), .2) + liña('M920 480q8-6 16 0t16 0t16 0t16 0M1010 476q8-6 16 0t16 0t16 0t16 0t16 0', '#2f666c', 3)
    # o monte: tres voltas de rúa, coa mesa enteira
    s += P('M-1500 230C-200 214 120 204 330 226 520 246 640 300 720 352 780 392 850 420 900 470L960 800H-1500Z', TERRA_N)
    casas = ''.join(G(x, y, E.edificio(w, h, c, p, k, False, a, 'punta' if h < 70 else 'plano', escuro='#17323a')) for x, y, w, h, c, p, k, a in (
        (-120, 226, 58, 96, '#2b4d56', 4, 2, (1, 4)), (-50, 222, 64, 62, '#26454e', 2, 2, (2,)), (22, 220, 60, 112, '#2f5560', 4, 2, (0, 3, 6)), (96, 218, 66, 84, '#26454e', 3, 2, (3,)), (172, 220, 58, 64, '#2b4d56', 2, 2, (1,)), (242, 222, 62, 100, '#2f5560', 4, 2, (2, 5)),
        (520, 256, 52, 74, '#26454e', 3, 2, (1, 4)), (584, 284, 48, 58, '#2b4d56', 2, 2, (0,)), (642, 312, 50, 78, '#26454e', 3, 2, (3,)))).replace('#8d978f', '#3b6770').replace('#8c4a3a', '#5a4038')
    s += casas + C(382, 196, 92, LUZ, ' opacity=".08"') + C(382, 196, 60, LUZ, ' opacity=".12"') + G(382, 238, casa_mini(.74))
    rua = lambda d, w: liña(d, MURO_N, w + 9) + liña(d, TERRA_N2, w)
    s += rua('M330 262H690Q742 266 736 300T676 332H340', 17) + rua('M340 332Q286 336 288 372T350 414H820', 25)
    f1, _ = fila_mesa(((mesa_coral, 236), (caixa_mesa, 176), (taboa, 404), (porta_mesa, 372), (recuncho, 250), (taboa_pasar, 290)), 424, 266, .155)
    f2, _ = fila_mesa(((escaleira, 336), (banco, 206), (libros_mesa, 214), (lambda: G(318, 0, rampla(cae=0), flip=True), 318), (carretilla, 214), (bombo, 196)), 672, 338, .2, -1)
    s += f1 + f2
    # unha casa tapa a curva da dereita; dous piñeiros, a da esquerda
    s += G(738, 352, E.edificio(58, 92, '#2f5560', 4, 2, False, (2, 5), escuro='#17323a')).replace('#8d978f', '#3b6770')
    s += ''.join(P(f'M{x} {y}V{y - 26}', TERRA_N) + liña(f'M{x} {y}V{y - 34}', '#3a2f28', 6) + elipse(x, y - 50, 25, 21, '#2c5a4c') + elipse(x + 12, y - 38, 18, 13, '#254c42') for x, y in ((282, 378), (254, 392)))
    s += de_noite(G(356, 424, dorna(), .34), .28) + luciña(400, 366, 4.4) + luciña(446, 368, 4.4)
    # primeiro plano: o peirao, a táboa de surf e a cadeira que sobra
    s += P('M-1500 520H820L880 800H-1500Z', '#17323a') + liña('M-1500 524H818', '#30585f', 7) + liña('M-200 596h120M60 640h150M250 580h80M700 600h70M420 676h90M610 588h60M-60 690h130M770 660h50', '#234550', 4)
    s += de_noite(G(418, 588, polbo_mesa('aberto', 'o', 6, [tentaculo('M-26-22C-74-20-94-50-84-84', (-84, -86, -14)), tentaculo('M-24-30C-54-40-60-86-46-118', (-46, -120, -6)), tentaculo('M22-20C70-14 108-24 142-52')]), 1.2), .16)
    s += de_noite(G(196, 690, taboa_surf(), 1.12), .22) + G(286, 560, prato(66, '#a9d2cd')) + G(350, 566, cunca(CORAL), 1.05)
    # a corda dos farolillos pasa por riba
    s += liña('M-300 330Q120 470 470 356Q600 410 720 366Q960 300 1500 420', '#4b7781', 3)
    s += ''.join(luciña(x, y + 28, 15, '#ffdf94') + G(x, y, farol(True, c)) for x, y, c in ((-60, 408, CORAL), (70, 420, MOST), (196, 416, AUGA), (326, 396, CORAL), (846, 336, AUGA), (968, 334, CORAL), (1100, 342, MOST), (1240, 356, NATA)))
    # a nena
    botas = "M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z\" fill=\""
    s += de_noite(G(806, 694, nena(1.46, (-36, -58, -34, -40), (34, -60, 34, -42), dict(boca='sorriso', dx=-6), dict(boca='sorriso', dx=-7, rot=-4)).replace(botas + T, botas + MOST)), .1)
    # a cadeira baleira, primeiro na sombra e despois coa súa luz
    cx, cy, ce = 566, 690, 1.2
    s += g(P('M660 400 484 700H804L694 400Z', '#fce6ad', ' opacity=".16"') + elipse(640, 694, 156, 20, '#fce6ad', ' opacity=".34"') + luciña(676, 398, 26, '#ffe1a0'), 'despois luz-7')
    s += g(G(cx, cy, de_noite(cadeira(TEAL, TEAL_E), .5), ce), 'antes sen-luz') + g(G(cx, cy, cadeira(TEAL, TEAL_E), ce), 'despois con-luz')
    s += g(G(676, 366, de_noite(farol(False, NATA), .5), 1.3), 'antes sen-luz') + g(G(676, 366, farol(True, NATA), 1.3), 'despois con-luz')
    # e o que deixa a gaivota no asento
    monton = ''.join(f'<g class="volta" style="--k:{k}">{G(x, y, galleta(r=15), 1)}</g>' for k, (x, y) in enumerate(((598, 566), (632, 566), (614, 574), (604, 555), (627, 555), (612, 545), (618, 535)), 1))
    s += g(monton, 'despois monton') + g(G(570, 474, gaivota_mesa(False, 3), .62), 'despois devolve')
    return lamina(s, alt, (300, 122, 600, 578))


# ---------- 8. A última cadeira ----------
def l8(alt):
    """O oco da cadeira xunto á punta da mesa e, polos bordos, quen xa ten a culler na man."""
    traz = f' stroke="{CART_E}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    # a silueta da cadeira, como se alguén a recortase da páxina e a levase
    cad = f'<path d="M-14-262Q-14-272-4-272T8-262L14-142H102Q112-142 112-132V-6Q112 0 106 0H98Q92 0 92-6V-116H16V-6Q16 0 10 0H2Q-4 0-4-6Z"{traz}/>' + f'<path d="M12-222H-8M14-184H-6"{traz}/>'.replace('stroke-dasharray="15 12" ', '')
    ancho = 1700
    mesa_p = G(470 - ancho, 636, mesa_coral(ancho, 150, 42)) + G(384, 636 - 166, prato(92, NATA)) + G(446, 636 - 164, culler(92), 1.05) + G(300, 636 - 164, cunca(TEAL), 1.35)
    oco = f'<svg class="debuxo" data-accion="330 336 330 300" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{mesa_p}{G(530, 636, cad, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, dentro: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{dentro}</g></svg>'
    # a gaivota, desde a esquerda, detrás da mesa e coa culler no peteiro
    silueta = lambda x='': P('M-80 60C-70-10-20-40 24-46L64-60 104-30C110 20 84 80 60 130H-80Z', NATA, x) + G(66, -78, P('M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z', NATA, x) + C(0, 0, 26, NATA, x), 1.3)
    gv = G(0, 128, silueta(f' stroke="{PLUMA}" stroke-width="9" stroke-linejoin="round"') + silueta() + P('M-80 40C-50 6-10-4 14 10 30 40 6 90-30 130H-80Z', PLUMA) + G(66, -78, G(46, 7, culler(80), 1) + PICO + C(-3, 11, 6.5, CORAL, ' opacity=".5"') + g(C(9, -7, 5.4, T), 'meniñas'), 1.3))
    # Brais, inclinado desde a dereita
    br = G(224, 190, carapucha() + P('M-22 90V-42a22 17 0 0 1 44 0V90Z', MOST) + liña('M0-46V80', CARAPUCHA, 2.5) + G(-2, -80, cabeza(P4, 'curto', NEGRO, dx=-7, boca='sorriso', rot=22)) + G(-58, -50, culler(20)) + brazo(-16, -40, -46, -18, -58, -44, MOST, P4), 1.5, rot=-46)
    # o cangrexo, desde a dereita, máis abaixo
    cg = G(120, 176, G(-60, -74, culler(-8), .9) + cangrexo(-5), 1.3)
    # o polbo, pendurado de arriba
    pb = G(120, -30, g(''.join(tentaculo(d, m, w=17) for d, m in (('M-40-20C-70-46-78-88-66-112', (-66, -114, -10)), ('M40-20C70-46 82-84 72-108', (72, -110, 12)), ('M-54-8C-92-22-108-50-104-74', (-104, -76, -20)), ('M54-8C92-26 108-46 104-66', (104, -68, 20))))
           + P('M-46-8C-58-84-36-128 0-128S58-84 46-8Z', PELE_POLBO) + C(-22, -108, 5, NATA, ' opacity=".55"') + C(-6, -116, 3.5, NATA, ' opacity=".55"') + C(26, -102, 4, NATA, ' opacity=".55"') + C(-31, -48, 6.5, CORAL, ' opacity=".6"') + C(31, -48, 6.5, CORAL, ' opacity=".6"')
           + C(-16, -66, 12, NATA) + C(16, -66, 12, NATA) + g(C(-16, -70, 5.4, T) + C(16, -70, 5.4, T), 'meniñas') + liña('M-7-42q7-6 14 0', T, 3.4)), rot=180)
    # a balea pequena, desde abaixo, coa servilleta posta
    bl = G(118, 128, g(P('M-94 40C-100-68-48-116 18-116C82-116 118-74 118-14L116 40Z', AUGA) + P('M4 40C16 0 66-22 117-16L116 40Z', NATA, f' stroke="{AUGA}" stroke-width="4"') + C(54, -62, 19, NATA) + g(C(59, -68, 10.5, T) + C(63, -73, 3.4, NATA), 'meniñas') + liña('M58-34q16 10 34 0', T, 4.5) + C(32, -40, 10, CORAL, ' opacity=".5"')
           + P('M14 6Q66 30 122 4L118 40H20Z', NATA) + ''.join(C(x, y, 4, CORAL) for x, y in ((40, 24), (62, 30), (86, 26), (106, 18))) + liña('M14 6Q66 30 122 4', CORAL, 4)) + g(liña('M6-120q-3-20-20-22M6-120q3-20 20-22M6-120v-26', '#79aaab', 5), 'chafariz') + liña('M-124 38q13-13 26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0', TEAL, 7))
    return f'<div class="bordos" role="img" aria-label="{alt}">{beira("b-gaivota", 190, 260, gv)}{oco}{beira("b-brais", 190, 220, br)}{beira("b-cangrexo", 170, 180, cg)}{beira("b-polbo", 240, 190, pb)}{beira("b-balea", 250, 170, bl)}</div>'


# ---------- 0. Portada ----------
def l0(alt):
    """O mantel coral baixa facendo curvas desde a porta de Miudiños ata quen le."""
    CH, CH2, CH3 = '#a3b56f', '#8fa56b', '#b9c383'
    s = R(-1500, -900, 4200, 1600, '#fce6ad') + C(560, 330, 92, '#fbd36b', ' opacity=".55"') + C(560, 330, 62, '#fbd36b')
    s += g(nube(250, 240, 1.1) + nube(1010, 196, 1.2) + nube(1330, 280, .9) + nube(-120, 170, 1.2), 'nubes')
    s += R(-1500, 352, 4200, 300, '#79aaab') + ondas_trazo(368, 130, '#cfe3df', x0=-600, x1=1800, w=3, op=.8, dy=10)
    s += P('M930 356q90-34 190-30t240 30Z', '#5f9599') + G(1080, 332, faro_lonxe(96, True))
    s += P('M-1500 396C-300 372 120 350 420 366 560 372 640 352 760 348 960 344 1300 392 2700 380V800H-1500Z', CH3)
    s += P('M-1500 470C-400 420 180 446 470 424 700 408 840 416 1010 440 1400 492 2000 452 2700 470V800H-1500Z', CH) + P('M-1500 566C-300 516 200 556 520 536 800 520 1000 524 1280 552 1700 590 2200 560 2700 572V1400H-1500Z', CH2)
    # o camiño da mesa: puntos (centro, altura na páxina, ancho), de lonxe a preto
    pts = [(716, 356, 13), (694, 366, 17), (640, 378, 26), (566, 394, 38), (520, 416, 54), (560, 444, 76), (664, 466, 100), (742, 494, 128), (724, 532, 166), (650, 572, 214), (610, 612, 262)]
    pasos = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for j in range(9):
            q = j / 9
            pasos.append(tuple(.5 * (2 * b + (c - a) * q + (2 * a - 5 * b + 4 * c - d) * q * q + (3 * b - a - 3 * c + d) * q ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    pasos.append(pts[-1])
    k = [w / 262 for _, _, w in pasos]
    esq, der = [(x - w / 2, y) for x, y, w in pasos], [(x + w / 2, y) for x, y, w in pasos]
    H, F = 118, 34
    xy = lambda p, dy=0: f'{n1(p[0])} {n1(p[1] + dy)}'
    s += P('M' + 'L'.join(xy(p, H * q) for p, q in zip(esq, k)) + 'L' + 'L'.join(xy(p, H * q) for p, q in reversed(list(zip(der, k)))) + 'Z', '#7d9459', ' opacity=".55"')
    patas_, caida, ac = '', '', 0
    marcas = [0]
    for i in range(1, len(pasos)):
        ac += math.hypot(esq[i][0] - esq[i - 1][0], esq[i][1] - esq[i - 1][1]) / max(.05, k[i])
        if ac > 46:
            marcas.append(i)
            ac = 0
    for i in marcas[1::2]:
        for p in (esq[i], der[i]):
            patas_ += liña(f'M{xy(p, 4)}V{n1(p[1] + H * k[i])}', MAD_E, n1(max(1.6, 13 * k[i])))
    for lado in (esq, der):
        d = 'M' + 'L'.join(xy(p) for p in lado)
        m_ = marcas + ([len(pasos) - 1] if marcas[-1] != len(pasos) - 1 else [])
        d += f'L{xy(lado[-1], F * k[-1])}'
        for a, b in zip(reversed(m_), list(reversed(m_))[1:]):
            c = (a + b) // 2
            d += f'Q{xy(lado[c], (F + 24) * k[c])} {xy(lado[b], F * k[b])}'
        caida += P(d + 'Z', CORAL_E)
    s += C(728, 326, 42, LUZ, ' opacity=".6"') + G(728, 362, casa_mini(.52)) + patas_ + caida
    s += P('M' + 'L'.join(xy(p) for p in esq) + 'L' + 'L'.join(xy(p) for p in reversed(der)) + 'Z', CORAL_C)
    # pratos e cuncas ao longo de toda a mesa
    for n, i in enumerate(range(6, len(pasos) - 9, 5)):
        x, y, w = pasos[i]
        c = ((NATA, AUGA), (MOST, NATA), (AUGA, NATA), (NATA, TEAL))[n % 4]
        s += G(n1(x - w * .24), n1(y), prato(60, c[0]), round(k[i], 3), cls='onda-m') + G(n1(x + w * .26), n1(y), prato(60, c[1]) if n % 2 else cunca(c[1]), round(k[i], 3), cls='onda-m')
    # a punta: a que queda máis preto de quen le
    x, y, w = pasos[-1]
    a, b = x - w / 2, x + w / 2
    n, pz = 7, (w + 8) / 7
    s += R(n1(a + 12), y, 17, H, MAD_E, 2) + R(n1(b - 29), y, 17, H, MAD_E, 2)
    s += P(f'M{n1(a - 4)} {n1(y - 3)}H{n1(b + 4)}V{y + F - 8}' + f'q{n1(-pz / 2)} 24 {n1(-pz)} 0' * n + 'Z', CORAL) + liña(f'M{n1(a + 4)} {y}H{n1(b - 4)}', '#f8b9a6', 3)
    s += G(n1(x - 62), y - 28, xerra(TEAL), .82, cls='onda-m') + G(n1(x + 16), y - 16, prato(92, NATA), cls='onda-m') + G(n1(x + 78), y - 14, culler(94), .95, cls='onda-m') + G(n1(x - 102), y - 14, galletas(6), .92, cls='onda-m')
    # a gaivota, á espreita; o cangrexo, que chega coa súa cadeira
    s += G(n1(a - 34), y + 96, gaivota_mesa(True, -9), .98, cls='rouba')
    s += G(n1(b + 74), y + 112, G(-6, -70, cadeira(TEAL, TEAL_E), .5, rot=-6) + cangrexo(-4, 'aberta'), .96, cls='trae')
    flores = _r(9)
    s += g(''.join(C(fx, fy, 4.5, c) + C(fx, fy, 1.8, MOST_E if c == NATA else NATA) for fx, fy, c in [(flores.randint(-300, 1500), flores.randint(580, 690), flores.choice((NATA, CORAL, MOST))) for _ in range(46)] if not (a - 150 < fx < b + 150)), 'flores')
    return lamina(s, alt, (306, 250, 640, 488), (306, 250, 640, 488))


# ---------- Miniaturas ----------
def mini():
    """A mesiña que acompaña a ligazón da portada."""
    m = R(5, 17, 4, 22, MAD_E) + R(37, 17, 4, 22, MAD_E) + P('M1 12H45V21q-3.7 6-7.3 0t-7.3 0-7.3 0-7.400 0-7.300 0-7.400 0Z'.replace('.400', '.4').replace('.300', '.3'), CORAL) + R(1, 8, 44, 7, CORAL_C, 3)
    m += elipse(16, 9.5, 8, 2.4, NATA) + g(C(16, 5.5, 4.4, '#dba765') + C(14.5, 5, .8, CART_D) + C(17.5, 6.6, .8, CART_D) + C(17, 3.6, .8, CART_D), 'curiosa') + P('M29 2h8l-1.200 8h-5.600Z'.replace('.200', '.2').replace('.600', '.6'), TEAL)
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(m, "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a mesa posta, e o cangrexo debaixo."""
    m = mesa_coral() + G(56, -146, galletas(6)) + G(140, -142, prato(64, NATA)) + G(204, -144, cunca(TEAL, w=26)) + G(118, -4, cangrexo(-4), .86)
    return R(0, 0, 200, 259, '#fce6ad') + grilanda(0, 200, 48, 14, 5) + G(12, 284, m, .74)


def marcador():
    """O progreso: a mesa vai medrando, un anaco por páxina. O último é a cadeira que falta."""
    u = 22.4
    pe = lambda x, w, c: liña(f'M{n1(x - w)} 19V29M{n1(x + w)} 19V29', c, 2.4)
    p = [P('M-9 15H9V21q-2.250 4-4.500 0t-4.500 0-4.500 0-4.500 0Z'.replace('.250', '.25').replace('.500', '.5'), CORAL) + R(-9.5, 13, 19, 4, CORAL_C, 1.6), R(-8, 20, 16, 10, CART, 1.2) + R(-8, 17.5, 16, 3, CART_C, 1) + P(estrela(0, 25, 3), LUZ_V), R(-11.6, 15.5, 23.2, 4, MAD_C, 1), R(-11.6, 15, 23.2, 5, MOST, 1.5) + elipse(2.5, 17.2, 4.5, 1.6, '#5d3b22'),
         P('M-10 29V13L0 4 10 13V29H6V16L0 11-6 16V29Z', MANTA) + R(-7, 21, 14, 3, MAD, 1), R(-11.6, 16, 23.2, 4, NATA, 2) + P('M-7 16h4l-2 4h-4ZM1 16h4l-2 4h-4Z', CORAL), P('M-11.6 16H11.6V20H-11.6Z', '#b9c383') + C(0, 13, 2.6, '#e08a2e'), R(-11.6, 16, 23.2, 4.5, '#4b7781', 2) + C(0, 9, 3.4, LUZ_V) + liña('M0 5V2', T, 1.2)]
    patas_ = [MAD_E, None, TEAL, '#a9743f', None, FERRO, MAD_T, '#2f666c']
    s = ''.join(g(G(n1(14.5 + u * k), 0, (pe(0, 7, patas_[k]) if patas_[k] else '') + d), f't t{k}') for k, d in enumerate(p))
    s += g(G(n1(14.5 + u * 8), 30, f'<path d="M-6-21V0M-6-10H6V0" fill="none" stroke="{CART_E}" stroke-width="2.2" stroke-dasharray="3.4 2.6" stroke-linecap="round" stroke-linejoin="round"/>'), 't t8')
    return f'<svg class="mesiña" viewBox="0 0 208 32" aria-hidden="true">{s}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha mesa de mantel coral baixa facendo curvas desde a casa de Miudiños ata quen le, con pratos postos de punta a punta. Unha gaivota colle unha galleta e un cangrexo trae unha cadeira', 'Una mesa de mantel coral baja haciendo curvas desde la casa de Miudiños hasta quien lee, con platos puestos de punta a punta. Una gaviota coge una galleta y un cangrejo trae una silla'), (), (), ()),
    ('altura', 3, ('A nena merenda na mesa do mantel coral. O cangrexo está debaixo, entre as patas. A un lado, a súa casa: unha caixa boca abaixo con buracos de estrela e calcetíns a secar', 'La niña merienda en la mesa del mantel coral. El cangrejo está debajo, entre las patas. A un lado, su casa: una caja boca abajo con agujeros de estrella y calcetines secándose'),
     ('Era unha mesa pequena, pero o cangrexo só lle vía as patas.', 'Era una mesa pequeña, pero el cangrejo solo le veía las patas.'), ('Arrima a caixa', 'Arrima la caja'),
     ('Puxeron a caixa ao lado. Xa había mesa alta e mesa baixa.', 'Pusieron la caja al lado. Ya había mesa alta y mesa baja.')),
    ('brais', 2, ('Brais frea a súa cadeira de rodas diante de dúas cadeiras de madeira, cunha torta no colo que vai tombando', 'Brais frena su silla de ruedas delante de dos sillas de madera, con una tarta en el regazo que se va ladeando'),
     ('Chegou Brais a toda velocidade, cunha torta no colo. Pero as cadeiras non lle deixaban sitio ás rodas.', 'Llegó Brais a toda velocidad, con una tarta en el regazo. Pero las sillas no dejaban sitio a las ruedas.'), ('Aparta as cadeiras', 'Aparta las sillas'),
     ('Quitaron dúas cadeiras e puxeron unha táboa longa. Brais quedou no medio, que é onde se reparte a torta.', 'Quitaron dos sillas y pusieron una tabla larga. Brais se quedó en el medio, que es donde se reparte la tarta.')),
    ('porta', 3, ('Un polbo con oito culleres mira unha mesa tan chea que xa non cabe nada. Ao seu lado, dous barrís e a porta amarela da casa', 'Un pulpo con ocho cucharas mira una mesa tan llena que ya no cabe nada. A su lado, dos barriles y la puerta amarilla de la casa'),
     ('O polbo trouxo oito culleres, unha para cada brazo. Xa non cabía nin unha galleta.', 'El pulpo trajo ocho cucharas, una para cada brazo. Ya no cabía ni una galleta.'), ('Quita a porta', 'Quita la puerta'),
     ('A porta fixo de mesa. E desde aquela ninguén ten que petar.', 'La puerta hizo de mesa. Y desde entonces nadie tiene que llamar.')),
    ('silencio', 1, ('Baixo unha manta que fai de tenda, unha vieira pechada. Arredor todos meten barullo: a nena, Brais, o polbo e o cangrexo', 'Bajo una manta que hace de tienda, una vieira cerrada. Alrededor todos arman jaleo: la niña, Brais, el pulpo y el cangrejo'),
     ('Na punta da mesa había unha vieira. Cando alguén falaba alto, pechábase.', 'En la punta de la mesa había una vieira. Cuando alguien hablaba alto, se cerraba.'), ('Gardar silencio', 'Guardar silencio'),
     ('Falaron todos baixiño, e a vieira abriuse. Traía a marmelada.', 'Hablaron todos bajito, y la vieira se abrió. Traía la mermelada.')),
    ('estira', 3, ('A nena tira da punta da mesa cara ao oco da porta. Fóra, no mar, agarda a balea pequena', 'La niña tira de la punta de la mesa hacia el hueco de la puerta. Fuera, en el mar, espera la ballena pequeña'),
     ('Faltaba a balea pequena. Pero as baleas non caben nas casas.', 'Faltaba la ballena pequeña. Pero las ballenas no caben en las casas.'), ('Estira a mesa', 'Estira la mesa'),
     ('Entón saíu a mesa.', 'Entonces salió la mesa.')),
    ('costa', 4, ('A mesa sae da casa, baixa a costa entre a veciñanza, cruza o peirao e segue sobre o mar en colchonetas. Brais baixa ao seu lado a toda velocidade, co cangrexo na cabeza', 'La mesa sale de la casa, baja la cuesta entre el vecindario, cruza el muelle y sigue sobre el mar en colchonetas. Brais baja a su lado a toda velocidad, con el cangrejo en la cabeza'),
     ('Baixou a costa, cruzou o peirao e meteuse no mar.', 'Bajó la cuesta, cruzó el muelle y se metió en el mar.'), ('Segue a mesa', 'Sigue la mesa'),
     ('E aínda quedaba sitio.', 'Y todavía quedaba sitio.')),
    ('noite', 1, ('Noite no peirao: a mesa enteira, con farolillos, baixa desde a casa. En primeiro plano, unha cadeira baleira entre o polbo e a nena', 'Noche en el muelle: la mesa entera, con farolillos, baja desde la casa. En primer plano, una silla vacía entre el pulpo y la niña'),
     ('Cando se fixo de noite, sobraba unha cadeira. —Gardámola? —preguntou o polbo.', 'Cuando se hizo de noche, sobraba una silla. —¿La guardamos? —preguntó el pulpo.'), ('Acende a luz', 'Enciende la luz'),
     ('—Non —dixo a nena—. É para quen chegue.', '—No —dijo la niña—. Es para quien llegue.')),
    ('fin', 0, ('Unha páxina en branco: a punta da mesa, posta, e ao seu lado o contorno dunha cadeira. A gaivota, Brais, o cangrexo, o polbo e a balea pequena asoman polos bordos coa culler lista', 'Una página en blanco: la punta de la mesa, puesta, y a su lado el contorno de una silla. La gaviota, Brais, el cangrejo, el pulpo y la ballena pequeña asoman por los bordes con la cuchara lista'),
     ('A última cadeira non está aquí. Poñede a mesa. A quen lle facedes sitio?', 'La última silla no está aquí. Poned la mesa. ¿A quién le hacéis sitio?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = (('Unha avoa que trouxo a súa cadeira.', 'Una abuela que se trajo su silla.'), ('Un can sen convite.', 'Un perro sin invitación.'),
            ('Unha mariñeira con sono.', 'Una marinera con sueño.'), ('E a balea, coa boca aberta.', 'Y la ballena, con la boca abierta.'))

CONTO = dict(
    titulo=('A mesa que non paraba de medrar', 'La mesa que no paraba de crecer'),
    rotulo=('<span>A mesa</span> <span>que non paraba</span> <span>de <b>medrar</b></span>', '<span>La mesa</span> <span>que no paraba</span> <span>de <b>crecer</b></span>'),
    subtitulo=('Un conto para ler xuntos. Mellor á hora da merenda.', 'Un cuento para leer juntos. Mejor a la hora de la merienda.'),
    paxinas=PAXINAS, lamina=lambda l, k, alt: (l0, l1, l2, l3, l4, l5, l6, l7, l8)[k](alt), atopados=ATOPADOS, ruidos={}, rematada={'costa': 'v0 v1 v2 v3'}, marcador=marcador, mini=mini, tras=tras)
