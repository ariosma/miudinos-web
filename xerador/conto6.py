"""«O dinosauro que non cabía no conto»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

O rabo e o pescozo son tubos: unha liña de puntos co seu grosor. `tubo` debúxaos e conto6.js fai as mesmas contas para
dobralos, así que en `data-estados` van todas as posturas; a páxina nace na última.
Orixe do dinosauro: o chan, no medio das patas. Orixe da cabeza: o centro. Mira á esquerda.
"""
from libro import *
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import ceo_o, chan_obra, lonxe

_r = random.Random
_f = iter(range(1, 99999))
D, D_E, D_C = '#56b0a7', '#3d8f8a', '#86cdc1'  # a pel
NAI, NAI_E, NAI_C = '#3a8088', '#2b666f', '#5c9da2'
PAN, PAN_E = '#e6ebc0', '#c8d198'  # a panza
PINTA = '#f0906d'
HERBA, HERBA_E, HERBA_C = '#a9b274', '#8b955a', '#c1c88b'
TOLDO = '#98a65f'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k6_{i}">{forma}</clipPath><g clip-path="url(#k6_{i})"{extra}>{dentro}</g>'


def berro(x, y, texto, t, cor='#d9543a', rot=0, borde='#fffaec'):
    return ruido(x, y, texto, t, cor, rot).replace('<text ', f'<text paint-order="stroke" stroke="{borde}" stroke-width="{n1(t * .17)}" stroke-linejoin="round" ')


# ====================== O tubo: rabo e pescozo ======================
def no_tubo(pts, t):
    """O centro, o grosor e a dirección a esa altura (0-1). A curva pasa por todos os puntos."""
    m = len(pts) - 1
    i = min(m - 1, int(t * m))
    u = t * m - i
    a, b, c, d = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(m, i + 2)]
    v = [.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(3)]
    w = [.5 * (c[j] - a[j] + 2 * (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u + 3 * (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u * u) for j in range(2)]
    l = math.hypot(*w) or 1
    return *v, w[0] / l, w[1] / l


def sobre(pts, t, k=1):
    """Un punto da pel: k=1 é o lombo e k=-1, por debaixo. Devolve x, y e a pendente en graos."""
    x, y, r, tx, ty = no_tubo(pts, t)
    return x + ty * r * k, y - tx * r * k, math.degrees(math.atan2(ty, tx))


def fio(p):
    q = lambda v: f'{n1(v[0])} {n1(v[1])}'
    return q(p[0]) + ''.join(f'Q{q(a)} {n1((a[0] + b[0]) / 2)} {n1((a[1] + b[1]) / 2)}' for a, b in zip(p[1:-1], p[2:])) + 'L' + q(p[-1])


def formas_tubo(pts, n=22):
    lado = lambda k: [sobre(pts, i / n, k) for i in range(n + 1)]
    r = n1(max(1, pts[-1][2]))
    return f'M{fio(lado(1))}A{r} {r} 0 0 1 {fio(lado(-1)[::-1])}Z', f'M{fio([sobre(pts, i / n, -1 + .65 * min(1, i / n / .35)) for i in range(n + 1)])}L{fio(lado(-1)[::-1])}Z'


def crista(pts, ts, t0=30, t1=12, c=MOST):
    """As puntas do lombo. Van por detrás do tubo."""
    s = ''
    for i, t in enumerate(ts):
        x, y, a = sobre(pts, t, .94)
        e = t0 + (t1 - t0) * i / max(1, len(ts) - 1)
        s += f'<path d="M{n1(-e * .75)} {n1(e * .3)}Q{n1(-e * .3)} {n1(-e * .5)} {n1(e * .1)} {n1(-e)}Q{n1(e * .6)} {n1(-e * .5)} {n1(e * .75)} {n1(e * .3)}Z" fill="{c}" stroke="{c}" stroke-width="{n1(e * .25)}" transform="translate({n1(x)} {n1(y)}) rotate({n1(a)})"/>'
    return s


def pintas(pts, lista, c=PINTA):
    s = ''
    for t, k, r in lista:
        x, y, a = sobre(pts, t, k)
        s += f'<ellipse rx="{r}" ry="{n1(r * .82)}" fill="{c}" transform="translate({n1(x)} {n1(y)}) rotate({n1(a)})"/>'
    return s


def tubo(nome, *estados, c=D, e=D_E):
    """estados: as posturas, cada unha cos seus puntos (x, y, medio grosor)."""
    f, s = formas_tubo(estados[-1])
    datos = '|'.join(';'.join(' '.join(map(n1, p)) for p in q) for q in estados)
    return f'<g data-tubo="{nome}" data-estados="{datos}">{P(f, c)}{P(s, e, " opacity=" + chr(34) + ".55" + chr(34))}</g>' if nome else P(f, c) + P(s, e, ' opacity=".55"')


# ====================== O dinosauro ======================
def perna(w, h, c=D, e=D_E, unlla=NATA, manchas=()):
    """Unha pata, desde o chan ata onde faga falta. Orixe: o centro da planta."""
    a, b = w / 2, w * .66
    s = P(f'M{n1(-a)} {-h}V{n1(-w * .42)}C{n1(-a)} {n1(-w * .28)} {n1(-b)} {n1(-w * .26)} {n1(-b)} {n1(-w * .1)}Q{n1(-b)} 0 {n1(-b + w * .1)} 0H{n1(b - w * .1)}Q{n1(b)} 0 {n1(b)} {n1(-w * .1)}C{n1(b)} {n1(-w * .26)} {n1(a)} {n1(-w * .28)} {n1(a)} {n1(-w * .42)}V{-h}Z', c)
    s += P(f'M{n1(a)} {-h}V{n1(-w * .42)}C{n1(a)} {n1(-w * .28)} {n1(b)} {n1(-w * .26)} {n1(b)} {n1(-w * .1)}Q{n1(b)} 0 {n1(b - w * .1)} 0H{n1(w * .3)}C{n1(w * .34)} {n1(-w * .2)} {n1(w * .22)} {n1(-w * .3)} {n1(w * .22)} {n1(-w * .5)}V{-h}Z', e, ' opacity=".55"')
    s += ''.join(P(f'M{n1(x * w - w * .15)} 0C{n1(x * w - w * .15)} {n1(-w * .24)} {n1(x * w + w * .15)} {n1(-w * .24)} {n1(x * w + w * .15)} 0Z', unlla) for x in (-.42, -.03, .36))
    return s + ''.join(elipse(x, y, r, r * .86, PINTA) for x, y, r in manchas)


def cara_d(como='abertos', b='sorriso', dx=-5, dy=2, cellas=0, k=2.3, mof=11, pel=D_E, outro=None):
    """outro: se o ollo de diante vai doutra maneira."""
    s = C(33, 12, mof, PINTA, ' opacity=".75"') + C(-62, 26, mof, PINTA, ' opacity=".75"')
    if outro:
        s += ollos(-52, -40, 0, 21, outro, dx, dy, pel, T) + ollos(4, -40, 0, 21, como, dx, dy, pel, T)
    else:
        s += ollos(-24, -40, 28, 21, como, dx, dy, pel, T)
    s += boca(-88, 34, b, k, T)
    return s + ''.join(liña(f'M{n1(-24 + q * 14)} {n1(-73 - cellas)}L{n1(-24 + q * 42)} {n1(-72 + cellas * .6)}', T, 5.4) for q in (-1, 1))


def testa_dino(cara, c=D, e=D_E, cl=D_C, pes=False):
    s = crista([(0, -66, 1), (34, -58, 1), (58, -30, 1), (66, 4, 1)], (.12, .5, .88), 20, 17)
    s += C(-52, -40, 28, c) + C(4, -40, 28, c)
    s += P('M62-2C64-44 36-68 0-68-36-68-58-52-72-26-106-28-138-10-138 22-138 52-108 66-74 66H4C42 64 60 34 62-2Z', c)
    s += P('M62-2C64-24 56-42 44-53 48-10 26 34-20 42-60 48-108 46-134 38-126 58-102 66-74 66H4C42 64 60 34 62-2Z', e, ' opacity=".5"')
    s += elipse(-118, 0, 5, 7, e) + elipse(-98, -8, 5, 7, e) + liña('M-60-60Q-54-66-46-67', cl, 5) + elipse(40, -22, 8, 7, PINTA) + elipse(48, -2, 5, 4.5, PINTA)
    return s + cara


PESCOZO_D = [(-88, -185, 74), (-160, -250, 58), (-196, -330, 48), (-212, -440, 44)]
RABO_D = [(110, -180, 84), (215, -140, 54), (310, -78, 32), (395, -52, 19), (462, -98, 9)]


def dino(cara, c=D, e=D_E, cl=D_C):
    """O dinosauro enteiro. Só se ve así cando estamos moi lonxe."""
    s = G(-60, -6, perna(72, 130, e, e, '#d9dfc0')) + G(116, -6, perna(72, 130, e, e, '#d9dfc0'))
    s += crista(RABO_D, (.1, .3, .5, .7), 26, 12) + crista(PESCOZO_D[::-1], (.3, .55, .8), 20, 26)
    s += crista([(-120, -262, 1), (-40, -290, 1), (50, -284, 1), (130, -246, 1)], (.15, .42, .69, .95), 30, 28)
    s += g(tubo('', RABO_D, c=c, e=e), 'rabo-d') + tubo('', PESCOZO_D, c=c, e=e)
    s += P('M-168-172C-170-250-100-292-10-292 100-292 176-240 176-168 176-100 110-66 6-66-100-66-166-100-168-172Z', c)
    s += P('M176-168C176-100 110-66 6-66 60-80 124-110 132-170 136-206 128-234 116-256 154-236 176-206 176-168Z', e, ' opacity=".45"') + P('M-150-120C-90-88 90-88 164-122 140-84 82-66 6-66-76-66-130-86-150-120Z', PAN)
    s += ''.join(elipse(x, y, r, r * .84, PINTA) for x, y, r in ((-40, -238, 17), (8, -212, 12), (60, -240, 19), (104, -204, 12), (-90, -206, 11), (28, -258, 8))) + pintas(PESCOZO_D, ((.62, .1, 10), (.8, -.3, 7)))
    s += G(-108, 0, perna(80, 130, c, e)) + G(74, 0, perna(80, 130, c, e))
    return s + g(G(-214, -462, testa_dino(cara, c, e, cl)), 'testa-d')


# ====================== O mundo ======================
def matos(x, y, e=1, c=OLIVA, c2=SALVIA):
    return G(x, y, C(-44, -26, 34, c) + C(40, -28, 36, c) + C(0, -48, 44, c2) + R(-76, -26, 152, 30, c, 15), e)


def flor(x, y, c=CORAL, e=1):
    return G(x, y, liña('M0 0V-18M0-6q8-2 9-9', OLIVA, 3.4) + ''.join(C(n1(6 * math.cos(k * 1.257)), n1(-22 + 6 * math.sin(k * 1.257)), 4.6, c) for k in range(5)) + C(0, -22, 3.6, MOST), e)


def flores_c(lista):
    return ''.join(flor(x, y, (CORAL, NATA, MOST)[k % 3] if k % 3 != 2 else '#f3c4a8', e) for k, (x, y, e) in enumerate(lista))


ABRE = dict(boca='o', ollos='abertos')
RI = dict(boca='aberta', ollos='pechados')


# ---------- 0. Portada ----------
def l0(alt):
    s = ceo_o(TOLDO) + C(618, 420, 262, '#b7c07f') + C(618, 420, 206, '#d3d8a2') + nube(214, 176, .8, '#aeb878') + nube(1060, 150, 1, '#aeb878')
    s += P('M-1500 560C-900 500-300 520 200 566S1500 520 2700 556V900H-1500Z', '#7f8d4c')
    pesc = [(1500, 760, 250), (1160, 560, 200), (960, 330, 130), (820, 236, 98), (690, 280, 88)]
    s += crista(pesc[::-1], (.3, .42, .54, .66), 50, 70) + tubo('', pesc[::-1]) + pintas(pesc[::-1], ((.4, .2, 22), (.5, -.3, 15), (.56, .35, 28), (.68, -.1, 24)))
    s += chan_obra(618, '#6d7b40', '#5a6735', '#94a158')
    s += g(G(706, 372, testa_dino(cara_d('abertos', 'sorriso', dx=-7, dy=7, cellas=4)), 1.78, rot=-6), 'protagonista')
    s += g(G(492, 346, cangrexo(1, 'aberta'), .7, rot=-14), 'vixia')
    s += G(466, 676, nena(1.12, (-38, -92, -44, -122), (36, -92, 46, -120), dict(boca='aberta', dx=3), dict(boca='aberta', dx=3)))
    s += flores_c(((366, 690, 1.2), (590, 684, 1), (640, 694, 1.3), (330, 668, .9)))
    return lamina(s, alt, (384, 214, 536, 486), (340, 190, 640, 510))


# ---------- 1. A árbore ----------
def l1(alt):
    s = ceo_o('#e6ebcb') + C(330, 330, 50, '#fbf3d2') + nube(470, 330, .7, '#f7f7e2') + nube(80, 260, 1, '#f7f7e2') + lonxe(520, '#9fccc6', onda='#c6e2dc')
    s += G(1050, 602, perna(170, 1500, D_E, D_E, '#d9dfc0')) + G(110, 598, perna(150, 1500, D_E, D_E, '#d9dfc0'))
    s += chan_obra(588, HERBA, HERBA_E, HERBA_C) + G(1050, 604, R(-116, -4, 232, 12, HERBA_E, 6)) + G(110, 600, R(-104, -4, 208, 12, HERBA_E, 6))
    # a pegada que deixa ao marchar
    s += g(G(588, 654, elipse(0, 0, 122, 20, HERBA_E) + elipse(4, 3, 98, 13, '#8fbdba') + liña('M-40 1h34M14 6h40', '#cfe3df', 3.4)), 'despois tarde')
    manchas = ((-52, -210, 17), (24, -250, 13), (-20, -330, 20), (44, -372, 14), (-58, -412, 12))
    cang = g(G(95, -156, caras('cangrexo', cangrexo(-2, 'sorriso'), cangrexo(0, 'aberta')), .82, rot=90), 'agarrado')
    s += actor('arbore', ((588, 654), (716, 654)), g(perna(190, 1500, D, D_E, manchas=manchas) + liña('M-60-126q40 16 84 2M-50-104q30 11 62 1', D_E, 5) + cang, 'treme'))
    # a copa
    s += P('M-1500-900H2700V-160C1500-140 1300 294 716 294 140 294 0-140-1500-160Z', D) + P('M2700-160C1500-140 1300 294 716 294 140 294 0-140-1500-160V-230C0-200 180 236 700 240 1240 240 1500-200 2700-230Z', D_E, ' opacity=".5"')
    s += ''.join(C(x, y, r, PINTA) for x, y, r in ((420, 176, 21), (524, 214, 15), (640, 164, 25), (772, 212, 18), (884, 176, 24), (980, 120, 17), (300, 120, 17), (560, 90, 19), (720, 60, 23), (850, 70, 15), (440, 30, 24), (640, -30, 18), (800, -70, 26), (520, -90, 22)))
    s += G(430, 660, nena(1.22, (14, -64, 50, -62), (36, -86, 54, -90), dict(boca='sorriso', dx=4), dict(boca='o', dx=4)), cls='empurra')
    s += G(334, 676, liña('M-22 0H14Q24 0 24-12', '#e2c193', 9) + C(-4, -14, 14, CART) + liña('M-4-14a4 4 0 0 1 6 4 8 8 0 0 1-14-4', CART_F, 2.6) + liña('M22-14 19-23M26-14 30-22', '#e2c193', 2.4) + C(25, -10, 1.6, T), .8)
    s += flores_c(((520, 690, 1), (820, 692, 1.2), (900, 640, .9), (270, 640, .9)))
    s += letras('pum', 560, 470, 'PUM!', 84, '#d9543a', -7, '#fffaec')
    return lamina(s, alt, (280, 170, 630, 530))


# ---------- 2. O tobogán ----------
RABO_A = [(-300, 60, 210), (80, 226, 148), (350, 352, 98), (520, 486, 64), (630, 588, 44), (730, 632, 30), (815, 636, 20), (890, 622, 11)]
RABO_B = [(-300, 60, 210), (80, 226, 148), (350, 352, 98), (520, 490, 64), (636, 590, 44), (748, 566, 32), (784, 452, 24), (866, 404, 14)]
T_CIMA, T_ABAIXO = .37, .93


def montado(pts, t, k=.9):
    x, y, a = sobre(pts, t, k)
    return x, y, a


def l2(alt):
    s = ceo_o('#f9ddbe') + C(820, 270, 56, '#fdf0d2') + nube(560, 220, .8, '#fdeee0') + nube(1110, 200, 1.1, '#fdeee0') + lonxe(540, '#a5cfca', onda='#cfe6e0')
    s += chan_obra(606, HERBA, HERBA_E, HERBA_C) + flores_c(((420, 676, 1.1), (560, 688, .9), (900, 690, 1.2)))
    s += crista(RABO_A[:4], (.42, .56, .9), 58, 40)
    s += tubo('rabo', RABO_A, RABO_B) + pintas(RABO_A[:5], ((.36, -.1, 34), (.47, .3, 22), (.58, -.3, 28), (.7, .2, 19), (.82, -.25, 15)))
    # un niño á sombra
    s += G(366, 662, liña('M-30 0Q0 22 30 0M-32-6Q0 14 32-6', CART_E, 8) + C(-9, -12, 11, NATA) + C(10, -12, 11, NATA) + C(-10, -13, 2, T) + C(9, -13, 2, T) + P('M-3-9h6l-3 5Z', MOST), .9)
    qx, qy, _ = montado(RABO_B, T_ABAIXO)
    s += f'<g data-monta="nena" style="transform:translate({n1(qx)}px,{n1(qy)}px)">' + g(nena_sentada((-34, -78, -40, -104), (34, -78, 40, -104), dict(boca='sorriso', dx=3), RI), 'nena', ' transform="scale(1.02)"') + '</g>'
    cx, cy, _ = montado(RABO_B, T_ABAIXO - .1)
    s += f'<g data-monta="cangrexo" style="transform:translate({n1(cx)}px,{n1(cy)}px)">{G(0, 0, caras("cangrexo", cangrexo(2, "sorriso"), cangrexo(2, "aberta")), .7)}</g>'
    s += letras('uuup', 660, 330, 'UUUP!', 72, '#d9543a', -10, '#fffaec')
    s = lamina(s, alt, (268, 166, 660, 534))
    return s.replace('<svg ', f'<svg data-t="{T_CIMA} {T_ABAIXO}" ', 1)


# ---------- 3. O monte ----------
def bocata():
    return P('M-34-4Q-36-24 0-26 36-24 34-4Z', MAD) + R(-36, -8, 72, 7, OLIVA, 3.5) + R(-33, -4, 66, 6, CORAL, 3) + R(-35, 0, 70, 11, MAD_E, 5) + liña('M-14-18h0M2-20h0M16-17h0', NATA, 3.4)


def mazan():
    return C(-6, -12, 12, CORAL) + C(6, -12, 12, CORAL) + P('M8-23C18-20 20-8 12-1 18-12 14-20 8-23Z', CORAL_E) + liña('M0-22Q0-30 5-33', CART_F, 3.4) + P('M4-28q10-7 14 0-8 5-14 0Z', OLIVA)


def galleta():
    return C(0, -15, 16, MAD) + ''.join(C(x, y, 2.6, CART_F) for x, y in ((-6, -20), (5, -22), (7, -11), (-4, -9), (0, -16)))


def l3(alt):
    s = ceo_o('#f7cdb8') + C(876, 268, 52, '#fdebc8') + nube(420, 230, .8, '#fbe2d2') + nube(120, 300, 1.1, '#fbe2d2') + nube(1090, 250, 1, '#fbe2d2') + lonxe(560, '#a9cdc8', onda='#d3e6df')
    s += chan_obra(640, HERBA, HERBA_E, HERBA_C)
    peu = lambda x, y, r, c, e: G(x, y, f'<g transform="scale(1 -1)">{perna(118, 420, c, e, manchas=((-24, -120, 11), (10, -160, 8)))}</g>', rot=r)
    s += peu(300, 330, -10, D, D_E) + peu(904, 330, 10, D, D_E)
    monte_ = P('M-160 1100C-140 700 210 428 600 428S1340 700 1360 1100Z', D) + P('M10 1100C30 740 280 448 600 448S1170 740 1190 1100Z', PAN) + P('M1190 1100C1170 740 920 448 600 448 860 500 1010 760 1010 1100Z', PAN_E, ' opacity=".6"')
    monte_ += liña('M250 640Q590 560 940 636M176 730Q590 640 1010 726M330 562Q600 506 866 558', PAN_E, 6) + liña('M588 604q12 14 24 0', '#a9b374', 6)
    comida = ''.join(g(G(x, y, d, e), f'racion r{k}') for k, (x, y, d, e) in enumerate(((548, 438, bocata(), .92), (612, 440, mazan(), 1), (664, 442, galleta(), 1)), 1))
    manta = P('M478 438C540 420 660 420 726 438L752 500C660 474 540 474 446 500Z', CORAL) + liña('M520 430 502 484M566 426 556 478M612 425V476M656 427 668 478M698 432 722 488', NATA, 8)
    fam = G(420, 468, nena_sentada((-34, -44, -20, -30), (38, -46, 44, -36), dict(boca='sorriso', dx=4), dict(boca='o', dx=2)), 1.12, cls='bota b1') + G(786, 468, caras('cangrexo', cangrexo(-2, 'sorriso'), cangrexo(0, 'aberta')), .86, cls='bota b2')
    faragullas = liña('M530 446h0M548 440h0M566 447h0M604 442h0M622 448h0M650 443h0M676 449h0', MAD_E, 6)
    formigas = ''.join(G(x, y, C(-5, -3, 3, T) + C(0, -3.6, 2.6, T) + C(5, -3, 3.2, T) + R(-6, -11, 11, 5, MAD, 2), 1.1, rot=r) for x, y, r in ((868, 548, 34), (894, 568, 36), (842, 530, 32)))
    s += g(monte_ + g(manta + faragullas + comida, 'bota b3') + fam + formigas, 'panza')
    s += letras('1', 610, 560, 'grr…', 44, '#a8432a', -6, '#fffaec') + letras('2', 600, 566, 'grrr…', 60, '#a8432a', 5, '#fffaec')
    s += g(berro(600, 604, 'GRRRUM!', 96, rot=-4), 'despois berro')
    return lamina(s, alt, (270, 180, 660, 520))


# ---------- 4. A ponte ----------
PONTE = [(-460, 660, 210), (-60, 548, 150), (210, 432, 104), (450, 374, 78), (690, 398, 66), (850, 500, 58), (960, 620, 56)]
PONTE_R = [(-460, 660, 210), (-60, 548, 150), (210, 420, 104), (450, 330, 76), (690, 366, 64), (850, 492, 58), (960, 620, 56)]
PASOS_P = (.49, .575, .66, .74)


def l4(alt):
    s = ceo_o('#d3e8e0') + C(340, 250, 50, '#fbf3d2') + nube(620, 210, .8) + nube(1060, 180, 1.1) + nube(60, 220, 1) + lonxe(500, '#8fc6c8', onda='#c3e2e0')
    s += R(-1500, 540, 4200, 400, '#6fb0b6') + liña(''.join(f'M{x} {y}q14 12 28 0t28 0 28 0' for x, y in ((372, 600), (520, 640), (664, 590), (720, 668), (420, 682), (590, 556), (240, 650), (930, 690))), '#a9d3d5', 5)
    s += P('M-1500 520C-600 500 60 508 240 552 300 572 292 640 262 900H-1500Z', HERBA) + liña('M-200 509C60 510 180 530 240 552 300 572 292 640 262 900', HERBA_C, 7)
    # un peixe que quere ver ben
    s += G(548, 632, peixe(MOST), .9, rot=-52) + P('M500 660Q548 640 596 660V690H500Z', '#6fb0b6') + liña('M508 656q10-8 20 0t20 0 20 0 20 0', '#a9d3d5', 5)
    s += crista(PONTE[2:6], (.1, .32, .54, .76), 32, 24)
    s += tubo('ponte', PONTE_R, PONTE) + g(pintas(PONTE, ((.24, .1, 30), (.33, -.25, 22), (.43, .2, 17), (.52, -.3, 20), (.63, .1, 14), (.72, -.25, 15))), 'pintas-p')
    for nome, k, dentro in (('nena', 0, nena(.94, (-38, -84, -52, -92), (38, -84, 52, -92), dict(boca='o', dx=3), RI)), ('cangrexo', -.085, G(0, 0, caras('cangrexo', cangrexo(2, 'sorriso'), cangrexo(2, 'aberta')), .66))):
        x, y, a = sobre(PONTE, PASOS_P[-1] + k, .92)
        s += f'<g data-monta="{nome}" style="transform:translate({n1(x)}px,{n1(y)}px)">{dentro}</g>'
    s += P('M2700 520C1500 500 1080 520 900 566 838 586 846 650 874 900H2700Z', HERBA) + liña('M1300 512C1080 520 980 540 900 566 838 586 846 650 874 900', HERBA_C, 7)
    s += g(matos(986, 640, 1.7) + matos(876, 672, .9, SALVIA, HERBA_C) + matos(1120, 660, 1.4, HERBA_E, OLIVA), 'matos-p')
    s += g(''.join(C(x, y, r, NATA, ' opacity=".85"') for x, y, r in ((846, 604, 9), (826, 594, 12), (800, 588, 8))), 'alento')
    s += letras('1', 520, 250, 'ji', 50, '#2a6a6f', -8, '#fffaec') + letras('2', 640, 262, 'ji, ji', 60, '#2a6a6f', 6, '#fffaec')
    s += g(berro(470, 292, 'JA, JA, JA!', 78, rot=-7), 'despois berro')
    return lamina(s, alt, (270, 146, 650, 554)).replace('<svg ', f'<svg data-t="{" ".join(map(str, PASOS_P))}" ', 1)


# ---------- 5. Os ollos ----------
def l5(alt):
    s = ceo_o('#f6e4b4') + C(360, 290, 62, '#fdf3d6') + nube(560, 210, .8, '#fdf3d6') + nube(60, 240, 1.1, '#fdf3d6') + lonxe(500, '#a9cdc0', onda='#d3e6d8')
    s += chan_obra(590, HERBA, HERBA_E, HERBA_C) + matos(1040, 600, 1.5, HERBA_E, OLIVA)
    pesc = [(760, 520, 150), (930, 470, 152), (1160, 330, 170), (1500, 60, 220), (1900, -300, 280)]
    s += crista(pesc, (.26, .37, .48, .6), 64, 90) + tubo('', pesc) + pintas(pesc, ((.3, .3, 26), (.4, -.1, 36), (.52, .3, 30)))
    durme = cara_d('pechados', 'recta', pel=D_E)
    face = caras('dino', durme, cara_d('pechados', 'recta', outro='abertos', dx=-7, dy=6), cara_d('abertos', 'aberta', dx=-7, dy=6, cellas=5, k=2.7))
    xoa = G(-100, -18, C(0, -5, 7, CORAL) + liña('M0-12V2', T, 1.6) + C(-7, -4, 3.6, T) + liña('M-2-5h0M4-3h0', T, 2.4), 1)
    s += g(G(780, 512, testa_dino(face) + xoa, 2.5), 'testa-5')
    s += G(780, 678, R(-300, -10, 420, 16, HERBA_E, 8, ' opacity=".6"')) + flores_c(((560, 694, 1.2), (690, 692, .9), (900, 694, 1.3)))
    s += G(326, 668, nena(1.06, (-36, -60, -34, -44), (38, -92, 54, -108), dict(boca='o', dx=5), dict(boca='aberta', dx=5)))
    s += G(416, 694, caras('cangrexo', cangrexo(3, 'sorriso'), cangrexo(3, 'aberta')), .8, cls='chouta-c')
    s += g(ruido(884, 296, 'z', 34, NATA, -8, 'zz z1') + ruido(912, 256, 'z', 46, NATA, 8, 'zz z2'), 'antes')
    return lamina(s, alt, (270, 190, 660, 510))


# ---------- 6. Estirar a páxina ----------
FOLLA_X, FOLLA_Y, FOLLA_H, FOLLA_W = 296, 214, 420, (352, 506)


def mesa_p(c, e):
    return ceo_o(c) + P('M-1500 612H2700V900H-1500Z', e)


def dentro_6():
    s = ceo_o('#f7dfc3') + C(360, 290, 40, '#fdf0d2') + R(-200, 566, 1800, 200, HERBA) + R(-200, 566, 1800, 7, HERBA_C)
    pesc = [(440, 380, 66), (520, 470, 74), (640, 520, 110), (800, 520, 170), (1000, 500, 240)]
    s += crista(pesc, (.2, .34, .48, .62, .76), 30, 60) + tubo('', pesc) + pintas(pesc, ((.3, .2, 13), (.44, -.1, 18), (.56, .35, 15), (.68, .1, 24)))
    s += G(834, 616, perna(150, 200, D, D_E))
    return s + G(462, 350, caras('dino', testa_dino(cara_d('abertos', 'ondas', dx=4, dy=3, cellas=4)), testa_dino(cara_d('forza', 'dentes', cellas=-4)), testa_dino(cara_d('abertos', 'sorriso', dx=9, dy=5, cellas=5))), 1.1, rot=6)


def l6(alt):
    x, y, h, w = FOLLA_X, FOLLA_Y, FOLLA_H, FOLLA_W[1]
    s = mesa_p('#d9dcb4', '#c3c896') + R(x + 8, y + 12, w, h, '#a5ac74', 8, ' class="folla-w"') + R(x, y, w, h, NATA, 8, ' class="folla-w"')
    i = next(_f)
    s += f'<clipPath id="k6_{i}"><rect class="folla-d" x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="4"/></clipPath><g clip-path="url(#k6_{i})">{dentro_6()}</g>'
    borde = P('M4 0H-34L4 38Z', '#d9dcb4') + P('M-34 0V30Q-34 38-26 38H4Z', '#e6d9b4')
    s += f'<g class="folla-b" style="transform:translate({x + w}px,{y}px)">{borde}</g>'
    s += g(liña(f'M{x + 344} {y}l-12 38 24 26-20 36 26 30-14 34', '#d9dcb4', 9) + liña(f'M{x + 344} {y}l-12 38 24 26-20 36 26 30-14 34', '#8b955a', 3), 'despois tarde')
    s += f'<g class="folla-b" style="transform:translate({x + w}px,{y}px)">' + G(72, 462, nena(1.12, (-40, -92, -64, -86), (-20, -66, -62, -66), dict(boca='sorriso', dx=-3), dict(boca='aberta', dx=-3)), rot=7) + '</g>'
    s += G(x - 2, y + h + 44, caras('cangrexo', cangrexo(3, 'sorriso'), cangrexo(0, 'aberta')), .8)
    s += g(berro(650, 208, 'crac!', 68, rot=5), 'despois tarde berro')
    s = lamina(s, alt, (252, 150, 672, 550))
    return s.replace('<svg ', f'<svg data-folla="{x} {FOLLA_W[0]} {w} {y}" ', 1)


# ---------- 7. Dobralo ----------
F7 = (356, 206, 488, 432)
RABO_7 = ([(690, 500, 74), (800, 470, 54), (930, 430, 36), (1060, 400, 24), (1190, 380, 14)], [(690, 500, 74), (776, 528, 50), (740, 604, 34), (610, 612, 24), (490, 592, 14)])
PESC_7 = ([(500, 450, 70), (452, 330, 56), (450, 190, 48), (456, 60, 44), (460, -70, 42)], [(500, 450, 70), (440, 370, 56), (470, 282, 48), (570, 266, 44), (650, 330, 42)])


def corpo_7():
    s = P('M404 480C404 380 500 330 606 330S800 390 800 486 716 610 604 610 404 576 404 480Z', D) + P('M430 540C500 580 700 580 776 540 750 590 690 610 604 610 520 610 456 588 430 540Z', PAN)
    return s + ''.join(elipse(x, y, r, r * .84, PINTA) for x, y, r in ((700, 400, 19), (742, 446, 13), (560, 470, 15), (660, 480, 12), (520, 520, 11), (720, 520, 10)))


def l7(alt):
    x, y, w, h = F7
    s = mesa_p('#f3d9c4', '#e2bfa4')
    folla_ = R(x + 8, y + 12, w, h, '#c89f82', 8) + R(x, y, w, h, NATA, 8)
    dentro = ceo_o('#dcebdc') + R(-200, 590, 1800, 200, HERBA) + G(470, 640, perna(84, 120)) + G(730, 640, perna(84, 120))
    dentro += corpo_7() + tubo('rabo', *RABO_7) + tubo('pescozo', *PESC_7)
    fx, fy = PESC_7[1][-1][:2]
    puffa = lambda **q: cara_d(q.pop('como', 'abertos'), q.pop('b', 'recta'), **q)
    dentro += f'<g class="testa-7" style="transform:translate({fx}px,{fy}px)">' + G(-6, 34, caras('dino', testa_dino(puffa(b='sorriso')), testa_dino(puffa(como='forza', b='ondas', cellas=-5)), testa_dino(puffa(como='pratos', b='o', mof=22, cellas=8, dx=0))), 1.02) + '</g>'
    corda = liña('M356 520C480 548 720 548 844 520M600 206V248M610 436C614 500 612 570 600 638', CORAL_E, 9) + G(604, 540, C(0, 0, 9, CORAL) + P('M0 0C-16-26-44-22-34-2-26 10-10 6 0 0ZM0 0C16-26 44-22 34-2 26 10 10 6 0 0Z', CORAL) + liña('M-3 4-16 30M3 4 16 30', CORAL, 7))
    s += g(folla_ + corta(R(x + 14, y + 14, w - 28, h - 28, '#000', 4), dentro) + g(corda, 'corda'), 'antes tarde')
    # e respirou
    pesc = [(500, 420, 96), (420, 330, 66), (410, 262, 56), (450, 220, 50)]
    rabo = [(720, 500, 110), (880, 440, 74), (1050, 470, 58), (1300, 380, 44), (1700, 420, 30)]
    r_ = P(f'M{x - 26} {y + 40}L{x + 150} {y - 6}l-18 40 34 26-40 44 30 40-44 50 32 46-40 52 26 60-120 34Z', NATA) + P(f'M{x + w + 24} {y + 26}L{x + w - 150} {y - 10}l16 44-34 30 38 42-28 44 44 46-32 50 38 50-24 60 120 20Z', NATA)
    r_ = P(f'M{x - 18} {y + 54}L{x + 158} {y + 8}V{y + h + 20}H{x + 10}Z', '#c89f82', ' opacity=".5"') + r_
    b_ = crista([(420, 300, 1), (520, 240, 1), (660, 236, 1), (780, 300, 1)], (.3, .52, .74, .95), 40, 40) + crista(rabo, (.12, .24, .36, .5), 40, 28) + tubo('', rabo)
    b_ += G(480, 652, perna(130, 150)) + G(742, 652, perna(130, 150)) + P('M352 440C352 310 470 236 604 236S866 320 866 446 760 606 606 606 352 570 352 440Z', D) + P('M866 446C866 566 760 606 606 606 720 590 806 520 806 420 806 370 796 330 770 296 830 330 866 380 866 446Z', D_E, ' opacity=".45"') + P('M382 520C470 574 750 574 838 520 806 580 720 606 606 606 500 606 420 580 382 520Z', PAN)
    b_ += ''.join(elipse(a, b, r, r * .84, PINTA) for a, b, r in ((640, 300, 26), (730, 350, 20), (700, 440, 17), (790, 440, 14), (620, 390, 13))) + liña('M560 420q10-20 0-40', D_E, 0)
    b_ += G(500, 336, testa_dino(cara_d('felices', 'aberta', cellas=6, k=3)), 1.3)
    cachos = ''.join(P('M-16-10 8-16 18 6-4 14Z', c, f' transform="translate({a} {b}) rotate({q})"') for a, b, q, c in ((330, 236, 20, NATA), (676, 196, -30, NATA), (880, 250, 60, '#fbf0d6'), (292, 330, -10, '#fbf0d6'), (760, 210, 10, NATA), (904, 340, 100, NATA))) + G(842, 246, liña('M-30 4C-10-20 12 18 34-8', CORAL_E, 8))
    s += g(r_ + g(b_, 'respira') + g(cachos, 'cachos') + berro(650, 226, 'PUFFF!', 74, '#2f7479', -4), 'despois tarde')
    s += G(306, 678, nena(1.0, (-36, -64, -40, -84), (40, -92, 54, -88), dict(boca='sorriso', dx=4), dict(boca='o', dx=4)), cls='salta-7') + G(884, 688, caras('cangrexo', cangrexo(-3, 'sorriso'), cangrexo(-2, 'aberta')), .74, cls='salta-7')
    return lamina(s, alt, (250, 150, 700, 550))


# ---------- 8. De lonxe ----------
D8 = (566, 574, .43)


def nai_pata(x, y, w, h=1700, manchas=((-30, -260, 15), (18, -320, 11), (-20, -400, 18))):
    return G(x, y, perna(w, h, NAI, NAI_E, '#e3dfc4', manchas))


def l8(alt):
    x, y, e = D8
    m = ceo_o('#cfe6df') + C(330, 246, 44, '#fbf3d2') + nube(520, 230, .7) + nube(110, 220, 1) + nube(1130, 260, .9) + lonxe(492, '#86c0c3')
    m += chan_obra(560, HERBA, HERBA_E, HERBA_C) + nai_pata(1046, 578, 118) + nai_pata(836, 590, 132)
    m += P('M500-900H2700V120C1900 140 1400 150 1000 128 760 116 600 40 500-900Z', NAI)
    m += G(566, 578, elipse(20, 0, 160, 8, HERBA_E)) + G(x, y, dino(cara_d('abertos', 'sorriso', dx=-3, dy=3, cellas=3)), e) + matos(270, 582, .5) + matos(700, 600, .34, SALVIA, HERBA_C) + flores_c(((430, 610, .7), (640, 622, .8), (760, 634, .7)))
    s = g(m, 'mundo')
    s += P('M-1500 672C-600 640 200 640 600 652S1800 640 2700 668V900H-1500Z', HERBA_E)
    s += G(356, 694, nena(.92, (-36, -60, -34, -44), (30, -96, 14, -114), dict(boca='o', dx=3), dict(boca='aberta', dx=3)), cls='anda-8') + G(456, 694, cangrexo(3, 'sorriso'), .62, cls='anda-8')
    s = lamina(s, alt, (270, 180, 660, 520))
    ox, oy = x - (214 + 24) * e, y - (462 + 30) * e
    return s.replace('<svg ', f'<svg data-lonxe="{n1(ox)} {n1(oy)} 600 400" ', 1)


# ---------- 9. A outra árbore ----------
def l9(alt):
    s = ceo_o('#f8dcc6') + C(320, 262, 54, '#fdf0d2') + nube(120, 220, 1, '#fdeee0') + nube(430, 210, .7, '#fdeee0') + lonxe(520, '#a5cfca', onda='#cfe6e0')
    s += G(1130, 610, perna(200, 1700, NAI_E, NAI_E, '#cfd0b4')) + chan_obra(588, HERBA, HERBA_E, HERBA_C) + G(1130, 612, R(-136, -4, 272, 12, HERBA_E, 6))
    s += g(nai_pata(806, 650, 186, 1700, ((-46, -180, 17), (24, -230, 12), (-14, -310, 21), (44, -372, 14))) + G(806, 650, liña('M-58-122q40 16 84 2M-48-100q30 11 62 1', NAI_E, 5)), 'treme')
    s += P('M600-900H2700V60C1900 150 1500 160 1100 130 900 116 700 40 600-900Z', NAI)
    s += G(476, 668, elipse(-10, 0, 190, 10, HERBA_E)) + g(G(464, 664, caras('dino', dino(cara_d('abertos', 'sorriso', dx=-5, dy=0)), dino(cara_d('felices', 'aberta', k=2.8, cellas=5))), .5, flip=True), 'cria')
    s += G(676, 680, nena(.62, (12, -64, 50, -62), (36, -86, 54, -90), dict(boca='sorriso', dx=4), dict(boca='o', dx=-3))) + G(720, 692, caras('cangrexo', cangrexo(3, 'sorriso'), cangrexo(-2, 'aberta')), .46)
    pesc = [(690, 262, 88), (770, 170, 104), (850, 10, 126), (900, -260, 160), (920, -900, 200)]
    nai = crista(pesc, (.12, .26, .4, .55), 34, 56) + tubo('', pesc, c=NAI, e=NAI_E) + pintas(pesc, ((.2, .2, 16), (.3, -.3, 21), (.42, .2, 26)))
    pestanas = liña('M-76-52l-13-7M-72-60l-9-11M28-52l13-7M24-60l9-11', T, 4.4)
    nai += G(660, 262, testa_dino(cara_d('abertos', 'sorriso', dx=-5, dy=7, cellas=5, pel=NAI_E) + pestanas, NAI, NAI_E, NAI_C), 1.62, rot=-6)
    nai += G(496, 250, gaivota_c(), .36)
    s += actor('nai', ((60, -900), (0, 0)), nai)
    s += flores_c(((330, 692, 1), (560, 694, 1.1), (900, 690, 1.2)))
    return lamina(s, alt, (232, 118, 690, 582))


# ---------- 10. A última pata ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    d = 'M-92-300V-86C-92-62-124-56-124-22Q-124 0-102 0H102Q124 0 124-22C124-56 92-62 92-86V-300M-100 0C-100-46-48-46-48 0M-26 0C-26-46 26-46 26 0M48 0C48-46 100-46 100 0'
    oco = f'<svg class="debuxo" data-accion="462 292 276 312" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 600, f"<path d={chr(34)}{d}{chr(34)}{traz}/>", cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, q: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{q}</g></svg>'
    cria = tubo('', [(-60, 300, 70), (10, 240, 62), (56, 160, 52)]) + G(76, 118, testa_dino(cara_d('abertos', 'sorriso', dx=-5, dy=2, cellas=4)), 1.02, flip=True)
    nai = tubo('', [(180, -60, 60), (180, 20, 60), (170, 60, 60)], c=NAI, e=NAI_E) + G(168, 78, testa_dino(cara_d('abertos', 'sorriso', dx=-5, dy=7, cellas=5, pel=NAI_E), NAI, NAI_E, NAI_C), 1.02)
    rabo = tubo('', [(240, 230, 62), (150, 200, 44), (84, 130, 28), (70, 66, 14)])
    ne = nena_busto((-34, -52, -30, -30), (34, -56, 40, -82), dict(boca='sorriso', dx=-3), dict(boca='sorriso', dx=-3))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-cria", 220, 300, cria)}{beira("b-nai", 240, 150, nai)}{beira("b-rabo", 200, 230, rabo)}{beira("b-nena", 110, 118, G(54, 120, ne, 1))}{beira("b-cangrexo", 132, 88, G(66, 90, cangrexo(-2), .96))}</div>'


# ====================== Miniaturas ======================
def mini():
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(28, 23, g(testa_dino(cara_d("abertos", "sorriso", k=3)), "curiosa"), .19), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: un anaco, que enteiro non cabe."""
    pesc = [(110, 120, 34), (150, 130, 44), (190, 190, 62), (230, 300, 80)]
    return R(0, 0, 200, 259, TOLDO) + C(96, 112, 76, '#d3d8a2') + R(0, 214, 200, 45, '#6d7b40') + crista(pesc, (.3, .5, .7), 18, 24) + tubo('', pesc) + pintas(pesc, ((.5, 0, 9), (.7, .3, 11))) + G(112, 124, testa_dino(cara_d('abertos', 'sorriso', dx=-6, dy=5, cellas=4)), .68) + G(52, 236, cangrexo(1), .42)


def marcador():
    """O progreso: un dinosauriño que vai paseando."""
    d = R(-7, -5, 4, 5, D_E, 1.5) + R(4, -5, 4, 5, D_E, 1.5) + liña('M7-8Q13-7 16-3', D, 3.6) + liña('M-7-8Q-10-12-10-16', D, 4.6) + elipse(0, -8, 9.5, 5.4, D) + C(-11, -17, 3.8, D) + C(-14, -15.6, 2.6, D) + C(-11.6, -17.8, 1.1, T) + C(-1, -10, 1.4, PINTA) + C(4, -9, 1.1, PINTA)
    return f'<svg class="dinosauriño" viewBox="-20 -22 40 23" aria-hidden="true">{G(0, 0, d, flip=True)}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Un dinosauro enorme de cor turquesa mete a cabeza no debuxo; o resto queda fóra. Unha nena saúdao desde o chan e un cangrexo viaxa enriba do seu fociño', 'Un dinosaurio enorme de color turquesa mete la cabeza en el dibujo; el resto queda fuera. Una niña lo saluda desde el suelo y un cangrejo viaja encima de su hocico'), (), (), ()),
    ('arbore', 3, ('A nena empurra o que parece un tronco moi groso, de cor turquesa, con tres unllas ao pé do chan. O cangrexo vai agarrado a el. Enriba hai unha copa redonda con pintas de cor coral', 'La niña empuja lo que parece un tronco muy grueso, de color turquesa, con tres uñas al pie del suelo. El cangrejo va agarrado a él. Encima hay una copa redonda con pintas de color coral'),
     ('A nena e o cangrexo atoparon unha árbore moi rara.', 'La niña y el cangrejo encontraron un árbol muy raro.'), ('Abanéaa', 'Sacúdelo'),
     ('Non caeu ningunha mazá. A árbore cambiou de sitio.', 'No cayó ni una manzana. El árbol se cambió de sitio.')),
    ('tobogan', 1, ('A nena e o cangrexo están no alto dunha rampla turquesa con pintas, que remata nunha punta moi fina', 'La niña y el cangrejo están en lo alto de una rampa turquesa con pintas, que termina en una punta muy fina'),
     ('Máis alá había un tobogán longuísimo, sen escaleiras.', 'Más allá había un tobogán larguísimo, sin escaleras.'), ('Baixa', 'Baja'),
     ('Non facían falta: el mesmo te subía outra vez.', 'No hacían falta: él mismo te subía otra vez.')),
    ('monte', 3, ('A nena e o cangrexo meren­dan sobre unha manta no alto dun monte claro e redondo. Aos lados asoman dúas patas co pé cara arriba', 'La niña y el cangrejo meriendan sobre una manta en lo alto de un monte claro y redondo. A los lados asoman dos patas con el pie hacia arriba'),
     ('Merendaron no alto dun monte redondo e brando.', 'Merendaron en lo alto de un monte redondo y blando.'), ('Merenda', 'Merienda'),
     ('GRRRUM! O monte tamén tiña fame.', '¡GRRRUM! El monte también tenía hambre.')),
    ('ponte', 3, ('Unha ponte turquesa con puntas no lombo cruza o río e pérdese detrás dunhas matogueiras, das que sae un pouco de bafo', 'Un puente turquesa con puntas en el lomo cruza el río y se pierde detrás de unos matorrales, de los que sale un poco de vaho'),
     ('Para cruzar o río había unha ponte. Moi alta, moi longa.', 'Para cruzar el río había un puente. Muy alto, muy largo.'), ('Cruza', 'Cruza'),
     ('A ponte botouse a rir. Tiña cóxegas.', 'El puente se echó a reír. Tenía cosquillas.')),
    ('ollos', 2, ('Unha cabeza enorme e turquesa dorme apoiada na herba. A nena e o cangrexo, moi pequenos, están diante do seu fociño', 'Una cabeza enorme y turquesa duerme apoyada en la hierba. La niña y el cangrejo, muy pequeños, están delante de su hocico'),
     ('E onde remataba a ponte había dous ollos pechados.', 'Y donde terminaba el puente había dos ojos cerrados.'), ('Espértaos', 'Despiértalos'),
     ('—A árbore era eu —dixo o dinosauro—. E o tobogán. E o monte.', '—El árbol era yo —dijo el dinosaurio—. Y el tobogán. Y el monte.')),
    ('estira', 1, ('Unha páxina de papel cun anaco do dinosauro dentro: a cabeza e o pescozo. A nena tira do bordo da páxina para facela máis ancha', 'Una página de papel con un trozo del dinosaurio dentro: la cabeza y el cuello. La niña tira del borde de la página para hacerla más ancha'),
     ('Quería saír enteiro no conto, pero na páxina non cabía.', 'Quería salir entero en el cuento, pero no cabía en la página.'), ('Estira a páxina', 'Estira la página'),
     ('Crac! Só lle coubo un dedo máis.', '¡Crac! Solo le cupo un dedo más.')),
    ('dobra', 3, ('O dinosauro na súa páxina: vese a panza, pero o rabo e o pescozo saen polos bordos', 'El dinosaurio en su página: se ve la panza, pero la cola y el cuello se salen por los bordes'),
     ('Probaron a dobralo. El aguantaba a respiración.', 'Probaron a doblarlo. Él aguantaba la respiración.'), ('Dóbrao', 'Dóblalo'),
     ('Case coubo. Pero tivo que respirar.', 'Casi cupo. Pero tuvo que respirar.')),
    ('lonxe', 3, ('Tan preto que só se ven os ollos do dinosauro. A nena e o cangrexo están diante', 'Tan cerca que solo se ven los ojos del dinosaurio. La niña y el cangrejo están delante'),
     ('Entón a nena tivo unha idea: miralo desde moi lonxe.', 'Entonces la niña tuvo una idea: mirarlo desde muy lejos.'), ('Afástate', 'Aléjate'),
     ('De lonxe cabía enteiro, do fociño ata o rabo.', 'De lejos cabía entero, del hocico a la cola.')),
    ('nai', 3, ('O dinosauro, enteiro por fin, ao lado dun tronco moito máis groso ca el. A nena e o cangrexo empúrrano', 'El dinosaurio, entero por fin, al lado de un tronco mucho más grueso que él. La niña y el cangrejo lo empujan'),
     ('E ao seu lado había outra árbore moi rara.', 'Y a su lado había otro árbol muy raro.'), ('Abanéaa', 'Sacúdelo'),
     ('Era a pata da súa nai. El era o pequeno da casa.', 'Era la pata de su madre. Él era el pequeño de la casa.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha pata enorme. Polos bordos asoman o dinosauro, a súa nai, un rabo, a nena e o cangrexo', 'Una página en blanco con el contorno de una pata enorme. Por los bordes asoman el dinosaurio, su madre, una cola, la niña y el cangrejo'),
     ('A última pata non está aquí: tampouco cabía. Buscádea vós. Quen atopa algo que non caiba na casa?', 'La última pata no está aquí: tampoco cabía. Buscadla vosotros. ¿Quién encuentra algo que no quepa en casa?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O dinosauro que non cabía no conto', 'El dinosaurio que no cabía en el cuento'),
    rotulo=('<span>O <b>dinosauro</b></span> <span>que non cabía</span> <span>no <i>conto</i></span>', '<span>El <b>dinosaurio</b></span> <span>que no cabía</span> <span>en el <i>cuento</i></span>'),
    subtitulo=('Un conto para ler xuntos. Mirade ben, que vai por anacos.', 'Un cuento para leer juntos. Mirad bien, que va por trozos.'),
    meta=(('O dinosauro que non cabía no conto | Un conto para ler xuntos', 'O dinosauro que non cabía no conto: un conto ilustrado para ler xuntos, con cousas que tocar en cada páxina. Unha nena e un cangrexo atopan unha árbore rarísima, un tobogán que sobe e un monte con fame.'),
          ('El dinosaurio que no cabía en el cuento | Un cuento para leer juntos', 'El dinosaurio que no cabía en el cuento: un cuento ilustrado para leer juntos, con cosas que tocar en cada página. Una niña y un cangrejo encuentran un árbol rarísimo, un tobogán que sube y un monte con hambre.')),
    compartir=('Un dinosauro turquesa mete a cabeza no debuxo e mira unha nena que o saúda; o resto do corpo queda fóra', 'Un dinosaurio turquesa mete la cabeza en el dibujo y mira a una niña que lo saluda; el resto del cuerpo queda fuera'),
    cor='#8f9d5a',
    paxinas=PAXINAS, lamina=lamina_de, atopados={}, rematada={}, ruidos={}, ruidos_despois={'monte': ('GRRRUM!', '¡GRRRUM!'), 'estira': ('Crac!', '¡Crac!')},
    marcador=marcador, mini=mini, tras=tras)
