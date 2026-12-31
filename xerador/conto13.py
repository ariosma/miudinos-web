"""«A sombra que non quixo erguerse»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

Unha sombra é a silueta de quen a fai, dunha soa cor e deitada no chan: `bota` tómbaa cunha matriz. O par (kx, ky) di canto
se vai cara a un lado e canto cara a nós por cada unidade de alto. O mar queda ao sur: o sol sae pola esquerda e ponse pola
dereita, así que as sombras van da dereita á esquerda ao longo do día, e encollen ata o mediodía. conto13.js move as mesmas matrices.
Orixe de cada personaxe e da súa sombra: os pés.
"""
from libro import *
from conto2 import can, de_noite
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import fiestra_c, lonxe, muros, po, porta_c

_f = iter(range(1, 99999))  # ids propios
SOM, SOM_N = '#2c4870', '#1d3359'  # as sombras de todos e a da nena, máis escura
MANTA, MANTA_E = '#b3b87f', '#989d65'
FERRO, FERRO_E = '#466470', '#29454f'
noite = lambda d, k=.5, fondo=(16, 36, 58): de_noite(d, k, fondo)
ceo = lambda c: R(-1500, -900, 4200, 1700, c)


def corta(forma, dentro):
    i = next(_f)
    return f'<clipPath id="k13_{i}">{forma}</clipPath><g clip-path="url(#k13_{i})">{dentro}</g>'


def luz(x, y, r, c='#ffdf94', o=.5, cls=''):
    i = next(_f)
    s = f'<radialGradient id="k13_{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset=".5" stop-color="{c}" stop-opacity="{round(o * .5, 2)}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    return s + C(x, y, r, f'url(#k13_{i})', f' class="{cls}"' if cls else '')


# ====================== As sombras ======================
def silueta(d, c=SOM):
    """O mesmo debuxo nunha soa cor, sen os detalles medio transparentes nin nada que se mova só."""
    d = re.sub(r'<(?:circle|ellipse|path|rect)[^>]* opacity="[^>]*/>', '', d)
    d = re.sub(r' class="(?!n-)[^"]*"| data-ollos="[^"]*"', '', d)
    return re.sub(r'(?<=")#[0-9a-fA-F]{3,6}(?=")', c, d)


def bota(x, y, d, k, cls='', o=.86, e=1, w=(1, 0)):
    """Unha sombra botada no chan. d: a silueta de pé; k: (kx, ky); e: o tamaño de quen a fai;
    w: cara a onde vai o ancho. Co sol de lado, a sombra é ancha cara a nós."""
    m = f'matrix({n3(w[0] * e)},{n3(w[1] * e)},{n3(-k[0] * e)},{n3(-k[1] * e)},0,0)'
    return f'<g transform="translate({n1(x)} {n1(y)})"><g class="som{" " + cls if cls else ""}" data-e="{e}" data-w="{w[0]} {w[1]}" style="transform:{m}"{f" opacity={chr(34)}{o}{chr(34)}" if o != 1 else ""}>{d}</g></g>'


n3 = lambda v: f'{v:.3f}'.rstrip('0').rstrip('.')


# ====================== A nena e a súa sombra ======================
CADRIS = dict(esq=(-46, -62, -22, -46), der=(46, -62, 22, -46))
SOLTOS = dict(esq=(-34, -64, -36, -50), der=(34, -64, 36, -50))
ARRIBA = dict(esq=(-42, -84, -56, -120), der=(42, -84, 56, -120))
ABERTOS = dict(esq=(-42, -78, -68, -88), der=(42, -78, 68, -88))


def nena_n(b='sorriso', olla='abertos', dx=0, rot=0, esq=SOLTOS['esq'], der=SOLTOS['der']):
    """A nena do moño, de pé."""
    propia = b in ('sorriso', 'aberta', 'o')
    s = crianza(P1, 'mono', CAST, TEAL, CORAL_E, T, esq, der, boca=b if propia else '', ollos=olla, dx=dx, rot=rot)
    mais = '' if propia else boca(dx, 11, b, .85)
    return s + (G(0, -116, mais, rot=rot) if mais else '')


def sombra_n(olla=None, b=None, dx=0, dy=0, c=SOM_N, esq=SOLTOS['esq'], der=SOLTOS['der'], rot=0):
    """A sombra da nena, de pé. olla: se leva ollos, como os ten."""
    s = silueta(crianza(P1, 'mono', CAST, TEAL, CORAL_E, T, esq, der, rot=rot), c)
    b = 'sorriso' if b == 'aberta' else b  # nunha sombra, a boca é sempre unha liña
    cara = (ollos(0, 0, 11.5, 8.5, olla, dx, dy, c, NATA) if olla else '') + (boca(0, 13, b, 1, NATA).replace('#8e3b2a', NATA) if b else '')
    return s + (G(0, -116, cara, rot=rot) if cara else '')


# ====================== Quen empresta ======================
def ala_g(lado):
    return f'<g class="n-ala" transform="scale({lado} 1)">' + P('M14-88C50-146 116-164 178-126 150-124 142-112 130-104 118-104 110-92 98-86 86-86 74-72 58-70 42-62 24-54 12-46Z', SOM) + '</g>'


def gaivota_as():
    """A sombra da gaivota coas ás abertas, de fronte."""
    return elipse(0, -66, 34, 42, SOM) + ala_g(-1) + ala_g(1) + G(0, -122, silueta(testa())) + silueta(patas(34, -12, 12))


def arbore():
    s = P('M-26 0C-14-30-14-90-20-150H20C14-90 14-30 28 0Z', MAD_E) + P('M4 0C8-50 6-100 6-150H20C14-90 14-30 28 0Z', '#94673a') + liña('M-4-130-46-190M6-120 50-184', MAD_E, 13)
    copa = ((-62, -204, 58), (64, -200, 56), (-34, -272, 60), (40, -274, 58), (0, -226, 74))
    s += ''.join(C(x, y, r, MANTA_E) for x, y, r in copa) + ''.join(C(x - 9, y - 10, r - 11, MANTA) for x, y, r in copa)
    return s + liña('M-70-214q10 9 20 0M-24-282q10 9 20 0M34-236q10 9 20 0M-18-206q10 9 20 0M28-296q9 8 18 0', MANTA_E, 5)


def farol_a(aceso=False):
    s = R(-24, -16, 48, 16, FERRO_E, 5) + P('M-14-14-8-60H8L14-14Z', FERRO) + R(-6, -280, 12, 226, FERRO) + R(1, -280, 5, 226, FERRO_E) + R(-12, -118, 24, 9, FERRO_E, 4) + liña('M-28-262H28', FERRO, 7) + C(-31, -262, 6, FERRO_E) + C(31, -262, 6, FERRO_E)
    s += P('M-19-282H19L30-334H-30Z', '#ffdf98' if aceso else '#e6efe6') + liña('M-19-282-30-334M19-282 30-334M0-282V-334', FERRO_E, 5) + P('M-40-332H40L16-358H-16Z', FERRO) + C(0, -364, 8, FERRO_E)
    return s


def paxaro(c, e, voa=False):
    """Un paxaro redondo. Mira á esquerda. voa: coas ás arriba e sen patas."""
    s = P('M12-20 38-30 34-14Z', e) + C(0, -20, 18, c) + P('M-14-10A18 18 0 0 0 17-14C8-6-4-4-14-10Z', NATA, ' opacity=".6"')
    s += P('M-16-26-29-20-16-16Z', MOST) + C(-7, -25, 3, T) + C(-3, -17, 3.4, CORAL, ' opacity=".5"')
    if voa:
        return g(P('M-2-24C-2-46 10-60 28-62 26-46 20-30 12-20Z', e), 'bate') + s + g(P('M0-22C-8-42 2-58 16-66 20-48 18-30 12-18Z', e, ' opacity=".8"'), 'bate')
    return liña('M-4-4V0M6-4V0', MOST, 3) + s + P('M-2-24C8-30 18-24 20-12 10-10 0-14-2-24Z', e)


PAXAROS = ((CORAL, CORAL_E), (MOST, MOST_E), (AUGA, '#6b9f9d'))


def can_p(perna=False):
    """O can de sempre, de pé. Mira á esquerda. perna: coa de atrás arriba."""
    c, m = '#e8d3a8', '#a9743f'
    testa_ = can(True, False)
    testa_ = testa_[testa_.index('<g transform="translate(-2 -78)"'):]
    s = g(liña('M88-54Q108-66 104-88', m, 10), 'rabo')
    s += (g(liña('M80-40 100-32 120-44', c, 15) + C(121, -45, 8, m), 'perna-c') if perna else liña('M82-36V-8', c, 15) + C(80, -6, 7.5, m)) + liña('M20-36V-8', m, 14) + C(18, -6, 7.5, m)
    s += P('M-4-62C20-74 66-72 88-62 102-54 100-28 84-24H14C-6-26-14-50-4-62Z', c) + P('M44-70C64-72 84-68 91-60 96-50 92-42 84-42 62-42 46-52 44-70Z', m)
    s += liña('M66-32V-8M4-34V-8', c, 15) + C(64, -6, 7.5, c) + C(2, -6, 7.5, c)
    return s + G(-6, -4, testa_)


# ====================== O lugar ======================
def sol(x, y, r=36, c='#f7c65b', halo='#fbe3ae'):
    return G(x, y, C(0, 0, round(r * 1.5), halo, ' opacity=".7"') + C(0, 0, r, c), cls='sol-g')


def praza(y, c, l, e):
    """O chan de lousas: moi claro, para que se lean as sombras."""
    r = random.Random(5)
    s = R(-1500, y, 4200, 700, c) + R(-1500, y, 4200, 12, l) + liña(f'M-1500 {y + 14}H2700', e, 3)
    ys = (y + 14, y + 44, y + 86, y + 140, y + 206, y + 290)
    s += liña(''.join(f'M-1500 {a}H2700' for a in ys[1:]), e, 2.5, ' opacity=".5"')
    d = ''
    for a, b in zip(ys, ys[1:]):
        x = -500 + r.randint(0, 90)
        while x < 1700:
            d += f'M{x} {a + 4}l{n1((x - 600) * .0004 * (b - a))} {b - a - 8}'
            x += int((b - a) * r.uniform(2.6, 4.2))
    return s + liña(d, e, 2.5, ' opacity=".5"')


def casa57(porta=True, arriba=''):
    """A casa da porta amarela. arriba: o que asoma polo ollo do tellado."""
    s = P('M-184-200 0-338 184-200Z', CORAL) + liña('M-184-200 0-338 184-200', CORAL_E, 15) + C(0, -254, 34, NATA) + C(0, -254, 27, '#c4e2de') + (corta(C(0, -254, 27, '#000'), arriba) if arriba else '') + R(-192, -208, 384, 17, NATA, 8)
    placa = G(-132, -84, R(-17, -13, 34, 26, NATA, 5) + f'<text y="6.4" text-anchor="middle" {FREDOKA} font-size="18" fill="{TEAL_E}">57</text>')
    return muros(porta_c() if porta else '', fiestra_c()) + placa + s


# ====================== O cuarto ======================
CHAN_C = 566  # onde empeza o chan


def cuarto_s(fora):
    """O cuarto da nena, coa cama de lado. fora: o que se ve pola fiestra."""
    s = R(-1500, -900, 4200, 1600, '#c3d8d0') + ''.join(R(x, -900, 58, 1500, '#ccdfd7') for x in range(-1480, 2700, 116))
    s += R(-1500, CHAN_C - 24, 4200, 24, NATA) + R(-1500, CHAN_C, 4200, 400, MAD) + R(-1500, CHAN_C, 4200, 5, '#c08f4e') + liña(''.join(f'M{x} {CHAN_C + 26 + (j % 4) * 34}h{90 + j % 3 * 40}' for j, x in enumerate(range(-520, 1700, 118))), '#c08f4e', 3, ' opacity=".55"')
    # a fiestra, ao leste
    s += R(46, 158, 176, 236, PAREDE, 10) + corta(R(58, 170, 152, 212, '#000', 4), fora) + liña('M134 170V382M58 276H210', PAREDE, 8) + R(32, 390, 204, 14, NATA, 7)
    s += G(960, 280, cadro(NATA, 'sol', 4), 1.2) + G(-110, 300, cadro('#dcebe8', 'barco', -4), 1.2)
    s += G(1070, 612, cesto(), 1.2)
    return s


def cama_atras():
    return R(318, 366, 24, 236, MAD_E, 10) + R(330, 384, 14, 150, MAD, 5) + R(334, 486, 336, 48, NATA, 16) + elipse(404, 478, 62, 26, NATA) + elipse(408, 486, 54, 16, '#e9dfc6')


def cama_diante():
    return R(334, 528, 336, 34, MAD, 6) + R(334, 550, 336, 12, MAD_E, 5) + R(656, 440, 24, 162, MAD_E, 10) + R(660, 452, 8, 140, MAD, 4) + R(318, 560, 24, 42, MAD_E, 5)


def manta(alta=False):
    """alta: tapa tamén a testa."""
    d = 'M356 546C350 470 364 408 408 404 462 402 480 456 520 458 570 440 610 444 654 480V546Z' if alta else 'M430 546C424 500 436 474 474 468 520 440 588 436 654 480V546Z'
    raia = 'M384 412C376 460 372 500 374 546M438 412C452 460 448 500 450 546' if alta else 'M462 474C452 500 450 520 452 546'
    return P(d, MANTA) + corta(P(d, '#000'), liña(raia + 'M520 440C516 480 522 520 520 560M590 430C588 480 594 520 592 560', NATA, 11) + liña('M340 520C450 512 560 526 670 516', MANTA_E, 7) + P('M340 534H670V560H340Z', MANTA_E, ' opacity=".6"'))


def lampada(acesa=False):
    """A lámpada da mesa de noite. Orixe: o centro da base."""
    return elipse(0, -4, 22, 7, MOST_E) + P('M-7-6-4-44H4L7-6Z', MOST) + (C(0, -50, 12, '#fff3cf') if acesa else '') + P('M-34-44-19-94H19L34-44Q0-36-34-44Z', '#f0906f' if acesa else CORAL) + liña('M-17-42-10-92M0-40V-92M17-42 10-92', CORAL_E, 3) + liña('M22-46V-26', NATA, 2.5) + C(22, -23, 4, NATA)


# ---------- 0. Portada ----------
def l0(alt):
    a = lambda d, k=.4: de_noite(d, k, (190, 100, 44))
    s = ceo('#d98a3d') + C(806, 318, 186, '#e39d4c') + C(806, 318, 122, '#f2bd63')
    s += nube(250, 170, .9, '#e2994d') + nube(1090, 160, 1.1, '#e2994d')
    s += a(lonxe(388, '#c98242', '#b0672f', '#b56b32', False, '#e6a758'), .34)
    s += praza(424, '#cf8038', '#e09a4e', '#ae6529')
    x, y, e, k = 730, 462, 1.62, (-1.02, .78)
    # a sombra, deitada de verdade: con almofada, manta e todo
    cama = R(-60, -168, 120, 78, '#f3dcae', 22) + sombra_n('felices', 'o', **SOLTOS)
    cama += P('M-48-80Q0-94 48-80L52 -8Q0-2-52-8Z', CORAL) + P('M-48-80Q0-94 48-80V-68Q0-82-48-68Z', NATA) + liña('M-49-50Q0-60 49-50M-50-29Q0-38 50-29', '#f3a58c', 6)
    s += bota(x, y, cama, k, 'dorme-s', 1, e, (.86, .36))
    s += g(ruido(384, 560, 'z', 34, NATA, -8, 'zz z1') + ruido(362, 512, 'z', 46, NATA, 8, 'zz z2') + ruido(384, 452, 'z', 60, NATA, -6, 'zz z3'))
    s += G(x, y, nena_n('recta', dx=-7, rot=-7, **CADRIS), e, cls='nena-0')
    s += bota(806, 640, silueta(cangrexo()), (-.7, .55), e=.8) + G(806, 640, cangrexo(-3), .8)
    return lamina(s, alt, (352, 190, 520, 494), (330, 170, 620, 520))


# ---------- 1. Cinco minutos máis ----------
def l1(alt):
    s = cuarto_s(R(40, 150, 190, 240, '#fbe3b8') + C(100, 330, 34, '#f7c65b') + P('M40 372Q130 350 230 366V390H40Z', '#8fbdba'))
    k = (.9, .3)
    s += P('M330 610 560 610 800 690 520 690Z', '#f3dda0', ' opacity=".75"') + bota(1070, 612, silueta(cesto()), k, e=1.2)
    s += G(486, 604, po(), .95) + P('M330 602H680L760 632H380Z', SOM, ' opacity=".8"')
    s += cama_atras()
    dorme = G(404, 446, silueta(cabeza(P1, 'mono', CAST), SOM_N) + ollos(0, 2, 11.5, 8.5, 'pechados', tinta=NATA) + boca(0, 14, 'o', .9).replace('#8e3b2a', NATA), 1.62, rot=-14)
    abre = G(404, 446, silueta(cabeza(P1, 'mono', CAST), SOM_N) + ollos(0, 2, 11.5, 8.5, 'medio', 3, 0, SOM_N, NATA) + boca(0, 13, 'ondas', .9, NATA), 1.62, rot=-8)
    s += g(caras('sombra', dorme, abre), 'antes tarde')
    # por riba da manta só queda o moño
    s += g(G(396, 432, silueta(cabeza(P1, 'mono', CAST), SOM_N), 1.62, rot=-14), 'despois tarde')
    # unha man con cinco dedos, por se quedaba dúbida
    man = liña('M0 40V0M0 0-22-16M0-4-13-32M0-6 1-38M0-4 14-31M2 2 21-10', SOM_N, 9) + C(0, 0, 13, SOM_N) + liña('M0 44V4', SOM_N, 17)
    s += G(508, 412, g(man, 'despois tarde man-s'), 1.35, rot=10)
    s += g(manta(), 'antes tarde') + g(manta(True), 'despois tarde')
    s += cama_diante()
    s += '<path class="perna-s" d="M648 484Q668 470 690 462" fill="none" stroke="' + SOM_N + '" stroke-width="25" stroke-linecap="round"/>'
    s += '<g class="pe-s" style="transform:translate(690px,462px) rotate(-8deg)">' + P('M-12-13C2-16 14-30 24-28 34-26 30-2 24 10 14 16-6 15-12 12Z', SOM_N) + '</g>'
    s += G(786, 654, g(g(nena_n('recta', dx=-6, **CADRIS), 'antes tarde') + g(nena_n('o', dx=-6, **SOLTOS), 'despois tarde'), 'nena-1'), 1.72)
    s += letras('1', 520, 372, 'nnn…', 50, SOM_N, -6, NATA) + letras('2', 540, 360, 'nnnnn!', 62, SOM_N, 5, NATA)
    s += g(ruido(346, 356, 'z', 26, SOM_N, -8, 'zz z1') + ruido(330, 324, 'z', 36, SOM_N, 8, 'zz z2') + ruido(350, 282, 'z', 46, SOM_N, -6, 'zz z3'), 'antes')
    return lamina(s, alt, (292, 236, 588, 450))


# ---------- 2. Algo lle falta ----------
def globo_p(x, y, dentro, lado=1, e=1):
    """Un globo de pensar, co que cada un cre que falta."""
    return G(x, y, C(-30 * lado, 58, 7, NATA) + C(-18 * lado, 44, 11, NATA) + elipse(0, 0, 52, 40, NATA) + dentro, e)


def l2(alt):
    k = (.95, .36)
    s = ceo('#f8d6bc') + sol(468, 236, 36, '#f7c65b', '#fbe6bb') + nube(640, 176, .8, '#fdebdc') + nube(1070, 190, 1, '#fdebdc') + lonxe(372, '#a9cbc6', onda='#c8dfd9')
    durme = G(4, -240, silueta(cabeza(P1, 'mono', CAST), SOM_N) + liña('M-14 0q4 4 8 0M6 0q4 4 8 0', NATA, 3), .62, rot=-24)
    s += G(168, 436, casa57(True, durme), .96) + G(176, 176, g(ruido(0, 0, 'z', 22, SOM_N, -8, 'zz z1') + ruido(16, -22, 'z', 30, SOM_N, 8, 'zz z2')))
    s += praza(430, '#efdfbb', '#f8edd2', '#d3bd8f') + P('M24 442H312L372 466H90Z', SOM, ' opacity=".8"')
    quen = lambda n, x, y, d, sil, e, xl, yl, dentro, lado: f'<g class="quen q{n}" data-quen="{n}">{bota(x, y, sil, k, e=e)}{G(x, y, g(d, "bota-" + str(n)), e)}<g class="pensa">{globo_p(xl, yl, dentro, lado, .92)}</g></g>'
    calc = P('M-8-26H12V4C12 10 22 14 26 16 34 20 30 30 20 30H2C-6 30-8 24-8 18Z', CORAL) + P('M-10-28H14V-18H-10Z', NATA, f' stroke="{CORAL_E}" stroke-width="2.5"') + liña('M-6-8H10M-6 4H10', '#f3a58c', 5)
    tes = C(-13, 17, 9, 'none', f' stroke="{CORAL_E}" stroke-width="5.5"') + C(13, 17, 9, 'none', f' stroke="{CORAL_E}" stroke-width="5.5"') + liña('M-8 8 13-26M8 8-13-26', FERRO, 6)
    boc = P('M-34 6C-34-18 34-18 34 6Z', CART_C) + liña('M-34 9q8 9 17 0t17 0 17 0 17 0', '#8fa56b', 7) + R(-33, 14, 66, 6, CORAL, 3) + R(-32, 19, 64, 9, CART, 4)
    s += quen(1, 408, 500, gaivota_c(), silueta(gaivota_c()), .86, 456, 292, calc, 1)
    s += quen(3, 796, 548, can_p(), silueta(can_p()), 1, 812, 366, boc, -1)
    s += G(616, 556, g(g(nena_n('ondas', dx=0, **SOLTOS), 'antes') + g(nena_n('o', dx=0, esq=(-46, -80, -24, -98), der=SOLTOS['der']), 'despois'), 'nena-2'), 1.6)
    s += quen(2, 436, 652, cangrexo(3), silueta(cangrexo()), .94, 338, 570, tes, -1)
    return lamina(s, alt, (286, 218, 626, 464))


# ---------- 3. A da gaivota ----------
PES_3, VOA = (672, 552), 84


def l3(alt):
    k = (.62, .4)
    s = ceo('#cfe7e2') + sol(500, 226) + nube(720, 186, .8) + nube(250, 170, 1) + nube(1090, 200, 1.1) + lonxe(376, '#86bdbe')
    # o peirao: norais e unha dorna
    s += G(980, 424, P('M-120-34C-70-18 60-18 128-46 112-4 88 16 66 16H-74C-100 16-116-10-120-34Z', CORAL) + P('M-120-34C-70-18 60-18 128-46L124-32C60-6-70-6-116-22Z', NATA) + liña('M-10-26V-170', MAD_E, 8) + P('M0-164C60-130 70-80 62-44H0Z', NATA))
    s += praza(436, '#ecdfc0', '#f8efd8', '#cdbd97')
    noray = R(-17, -44, 34, 44, FERRO, 6) + R(-25, -58, 50, 18, FERRO_E, 9)
    s += ''.join(bota(a, 486, silueta(noray), k) + G(a, 486, noray) for a in (236, 868))
    x, y = PES_3
    gx, gy = 396, 536
    s += actor('emprestada', ((gx, gy), (x + k[0] * VOA, y + k[1] * VOA)), bota(0, 0, g(silueta(gaivota_c()), 'antes tarde') + g(gaivota_as(), 'despois tarde'), k, e=.96), 'emprestada')
    s += G(gx, gy, g(gaivota_c(), 'bota-g'), .96)
    # onde ten que ir
    s += f'<ellipse class="antes diana" cx="{x}" cy="{y}" rx="62" ry="17" fill="none" stroke="{SOM}" stroke-width="5" stroke-dasharray="11 11"/>'
    s += actor('nena', ((x, y), (x, y - VOA)), g(G(0, 0, g(nena_n('ondas', dx=-6, **SOLTOS), 'antes tarde') + g(nena_n('aberta', dx=0, esq=(-46, -88, -74, -102), der=(46, -88, 74, -102)), 'despois tarde'), 1.5), 'aboia'))
    s += g(liña('M622 500v24M672 508v30M722 500v24', '#f8efd8', 6), 'despois tarde')
    s += G(300, 648, caixa(74, 48, impresa=False), .9)
    return lamina(s, alt, (264, 176, 630, 504))


# ---------- 4. A da árbore ----------
def nino():
    return P('M-34-20H34C32 2 18 8 0 8S-32 2-34-20Z', MAD_E) + liña('M-38-20H36M-32-10 20-14M-24 0 28-8M-12 5 24-2M-40-26-22-14M40-28 24-14', '#94673a', 4.5) + C(-10, -24, 9, '#efe3c4') + C(8, -25, 9, '#dcebe8')


def l4(alt):
    k = (.62, .46)
    s = ceo('#e2e8c3') + sol(532, 210) + nube(760, 180, .8, '#f4f3da') + nube(1080, 200, 1.1, '#f4f3da') + lonxe(366, '#a5cbbd', onda='#cbe3d3')
    s += praza(424, '#dfe0ae', '#eef0c9', '#c3c78a') + liña('M300 470q4-14 10 0M900 452q4-14 10 0M330 620q4-14 10 0M840 676q4-14 10 0M1010 560q4-14 10 0M170 560q4-14 10 0', '#aab077', 5)
    s += G(384, 498, arbore(), .92)
    x, y, e = 628, 542, 1.5
    # a sombra que leva posta: a copa ten os seus paxaros, e tamén alguén que só está na sombra
    sil = silueta(arbore()) + ''.join(g(G(a, b, silueta(paxaro('#000', '#000'))), f'ps-{n}') for n, a, b in ((1, -86, -258), (2, 84, -252), (3, 0, -332)))
    sil += G(6, -226, ollos(0, 0, 13, 10, 'abertos', 2, 2, SOM, NATA) + P('M-4 12H4L0 4Z', MOST), cls='moucho')
    s += bota(x, y, sil, k, e=.94)
    # o cangrexo aproveita a sombra
    s += G(872, 636, liña('M-34 0 -26-14H20L44-30M-20-14-28 4M18-14 26 4', MAD, 6) + G(-2, -16, cangrexo(-4, 'sorriso'), .56))
    s += G(x, y, g(g(nena_n('sorriso', **ARRIBA), 'antes') + g(nena_n('ondas', dx=0, **ARRIBA), 'despois'), 'nena-4'), e)
    s += G(x - 12, y - 236, g(nino(), 'ninho'))
    postos = ((x - 84, y - 192), (x + 84, y - 192), (x - 8, y - 258))
    for n, ((px, py), voa, c) in enumerate(zip(postos, ((452, 274), (806, 292), (690, 232)), PAXAROS), 1):
        s += actor(f'paxaro-{n}', ((*voa, 0, 1.15), (px, py, 0, 1.15)), f'<g class="voa-p" style="display:none">{paxaro(*c, True)}</g><g class="pousa-p">{paxaro(*c)}</g>', f'px px-{n}')
    return lamina(s, alt, (270, 176, 646, 506))


# ---------- 5. A do farol ----------
def l5(alt):
    k = (.56, .42)
    s = ceo('#f9e3b0') + sol(520, 214, 36, '#f5bd4c', '#fdf0cc') + nube(740, 180, .8, '#fdf3dc') + nube(1090, 190, 1.1, '#fdf3dc') + nube(230, 190, .9, '#fdf3dc') + lonxe(370, '#9cc8c4')
    s += praza(428, '#efe0bd', '#f9efd6', '#d2be93')
    s += G(384, 500, farol_a(), .95)
    x, y = 566, 536
    s += bota(x, y, silueta(farol_a()), k, 'temblon', e=.86)
    s += G(x, y, g(g(nena_n('sorriso', dx=0, esq=CADRIS['esq'], der=(44, -92, 20, -100)), 'antes tarde') + g(nena_n('O', dx=6, esq=(-46, -88, -60, -116), der=(34, -92, 22, -110)), 'despois tarde'), 'nena-5'), 1.56)
    dono = lambda pe: bota(0, 0, f'<g transform="scale(-1 1)">{silueta(can_p(pe))}</g>', k) + G(0, 0, can_p(pe), flip=True)
    s += actor('can', ((-160, 604, 0, 1.2), (766, 560, 0, 1.2)), g(dono(False), 'antes tarde trota') + g(dono(True), 'despois tarde'))
    # ao farol de verdade ninguén lle fai caso, agás un caracol
    s += G(430, 498, P('M-22 0H18Q26-2 24-12', '#cdb18a') + liña('M22-10 28-20M20-10 20-22', '#cdb18a', 3) + C(-4, -13, 13, CORAL_E) + liña('M-4-13a4 4 0 0 1 6 2 8 8 0 0 1-13 3', NATA, 2.6))
    return lamina(s, alt, (300, 164, 606, 518))


# ---------- 6. A do cangrexo ----------
def barra(e=1):
    return P('M-7-62C-12-40-12 20-6 46H8C14 20 13-40 6-62Q0-68-7-62Z', CART_C) + liña('M-6-38 6-46M-7-14 8-22M-7 10 8 2', CART_E, 5)


def panadaria():
    """Orixe: o centro da base."""
    s = R(-122, -236, 244, 236, PAREDE, 6) + R(92, -236, 30, 236, '#ecdcb6', 6) + R(-104, -132, 118, 132 - 34, '#25444e', 5)
    s += R(-98, -84, 106, 5, MAD) + ''.join(G(a, -86, P('M-18 0C-18-22 18-22 18 0Z', CART_C) + liña('M-7-9-3-3M3-11 7-4', CART_E, 3)) for a in (-76, -36)) + G(-2, -118, '') + ''.join(G(a, -40, barra(), .62, rot=12) for a in (-84, -66, -48)) + G(-12, -40, P('M-20 0C-20-24 20-24 20 0Z', MOST_E) + C(0, -10, 4, NATA))
    s += R(-108, -36, 126, 10, NATA, 4) + R(32, -138, 58, 138, CORAL_E, 5) + R(40, -128, 42, 60, '#c4e2de', 4) + C(40, -52, 4, NATA)
    s += ''.join(P(f'M{-132 + i * 33} -170H{-99 + i * 33}V-138a16.5 14 0 0 1-33 0Z', (CORAL, NATA)[i % 2]) for i in range(8)) + R(-134, -182, 268, 16, CORAL_E, 6)
    return s + R(-66, -240, 132, 48, MAD_E, 12) + G(0, -210, barra(), .86, rot=82)


CARREIRA = (430, 676)


def l6(alt):
    k = (.32, .46)
    s = ceo('#bfe3de') + sol(486, 208) + nube(690, 180, .7) + nube(230, 176, 1) + nube(1120, 170, 1.1) + lonxe(352, '#7fbcc2')
    s += P('M-1500 400C-600 386 100 412 600 398S1700 388 2700 402V500H-1500Z', '#f6e2b8')
    s += praza(452, '#ecdcb6', '#f7ecd0', '#cfbb8c')
    # a praia, tan preto
    s += P('M470 700 536 452H612L650 700Z', '#f6e2b8') + P('M536 452 548 414H594L612 452Z', '#f6e2b8')
    s += G(572, 430, liña('M0 0V-92', MAD_E, 6) + P('M-62-74C-56-118-22-128 0-128S56-118 62-74Q46-84 31-74 15-84 0-74-15-84-31-74-46-84-62-74Z', CORAL) + P('M-31-74C-28-112-12-128 0-128S28-112 31-74Q15-84 0-74-15-84-31-74Z', NATA) + R(-14, -4, 78, 9, AUGA, 4), .92)
    s += P('M700 508H944L1010 566H780Z', SOM, ' opacity=".8"') + G(824, 512, panadaria(), 1.06)
    y = 582
    dela = lambda: bota(0, 0, g(silueta(cangrexo()), 'corre-s'), (k[0], k[1]), e=1.72)
    s += actor('anda', ((CARREIRA[0], y), (CARREIRA[1], y)), dela() + g(G(0, 0, g(nena_n('sorriso', dx=7, **ABERTOS), 'antes') + g(G(58, -84, barra(), .8, rot=14) + nena_n('ondas', dx=0, esq=(-46, -80, -52, -112), der=(44, -78, 56, -84)), 'despois'), 1.5), 'pasiños'))
    s += g(liña('M530 512h-46M544 540h-78M534 568h-46', '#fffaec', 6), 'despois')
    s += G(326, 538, g(cangrexo(5, 'aberta'), 'bota-2'), .92)
    return lamina(s, alt, (260, 178, 680, 504))


# ---------- 7. O mediodía ----------
SOL_7 = ((342, 316), (600, 204))


def l7(alt):
    k = (0, .06)
    s = ceo('#fbe6a6') + nube(200, 190, 1, '#fff6da') + nube(1010, 210, 1, '#fff6da') + lonxe(384, '#93c6c4', onda='#c5e1da')
    s += f'<path class="antes camiño-s" d="M{SOL_7[0][0]} {SOL_7[0][1]}Q{SOL_7[0][0] + 80} {SOL_7[1][1]} {SOL_7[1][0]} {SOL_7[1][1]}" fill="none" stroke="#e9ae3a" stroke-width="5" stroke-dasharray="1 17"/>'
    s += praza(440, '#f3e6c4', '#fcf4de', '#d9c89d')
    x, y = SOL_7[1]
    s += f'<g class="sol-7" style="transform:translate({x}px,{y}px)">' + ''.join(liña(f'M{n1(58 * math.cos(a * .5236))} {n1(58 * math.sin(a * .5236))}L{n1(72 * math.cos(a * .5236))} {n1(72 * math.sin(a * .5236))}', MOST, 8) for a in range(12)) + C(0, 0, 44, '#f5bd4c', ' class="disco"') + ollos(0, -2, 14, 9, 'felices', tinta=T) + boca(0, 12, 'sorriso', 1.1) + C(-26, 10, 6, CORAL, ' opacity=".5"') + C(26, 10, 6, CORAL, ' opacity=".5"') + '</g>'
    for a, b, d, e in ((856, 490, arbore(), .74), (236, 480, farol_a(), .66), (474, 520, gaivota_c(), .84), (776, 590, can_p(), 1.06)):
        s += bota(a, b, silueta(d), k, e=e) + G(a, b, d, e)
    s += G(622, 560, g(g(nena_n('triste', dx=0, **SOLTOS), 'antes tarde') + g(nena_n('aberta', dx=0, **ARRIBA), 'despois tarde'), 'nena-7'), 1.5)
    s += bota(470, 654, silueta(cangrexo()), k, e=.96) + G(470, 654, cangrexo(3), .96)
    s = lamina(s, alt, (292, 146, 640, 534))
    return s.replace('<svg ', f'<svg data-sol="{SOL_7[0][0]} {SOL_7[0][1]} {x} {y}" ', 1)


# ---------- 8. Longuísima ----------
PES_8, DE_8, TESTA_8, SOL_8 = (770, 540), 470, 340, (852, 282, 446)  # onde remata, onde empeza, onde queda a testa; o sol: x, e y de antes e despois


def l8(alt):
    e = 1.5
    alto = 150 * e
    k, w = ((TESTA_8 - PES_8[0]) / alto, .36), (.12, .62)
    outras = (-2.3, .2)
    a = lambda d, q=.36: de_noite(d, q, (214, 122, 58))
    s = ceo('#eda456') + R(-1500, 250, 4200, 160, '#f3b968') + nube(560, 200, .8, '#f6c98a') + nube(1090, 170, 1, '#f6c98a')
    s += f'<g class="sol-8" style="transform:translate({SOL_8[0]}px,{SOL_8[2]}px)">{C(0, 0, 78, "#f8cf82", chr(32) + "opacity=" + chr(34) + ".7" + chr(34))}{C(0, 0, 50, "#f7dd96")}</g>'
    s += a(lonxe(386, '#cf8c55', '#b0703c', '#a96a39', True, '#f0be78')) + g(liña('M806 410h104M824 426h68M812 442h92', '#f8d58e', 6), 'antes tarde')
    s += a(G(190, 456, casa57(False), .98), .22) + praza(450, '#e6a660', '#f2bd78', '#c5843f')
    for x, y, d, q, ancho in ((590, 484, gaivota_c(), .74, (1, 0)), (846, 650, cangrexo(-4), .84, (.3, .5))):
        s += bota(x, y, silueta(d), outras, 'outra-s', e=q, w=ancho) + G(x, y, a(d, .16), q)
    corre = sombra_n('pratos', 'aberta', 0, 2, esq=(-42, -84, -54, -118), der=(42, -84, 54, -118))
    s += f'<g class="chega-s" style="transform:translate({PES_8[0]}px,{PES_8[1]}px)">{bota(0, 0, corre, k, "dela", 1, e, w)}</g>'
    s += G(PES_8[0], PES_8[1], g(g(nena_n('ondas', dx=-6, **SOLTOS), 'antes tarde') + g(nena_n('aberta', dx=-7, esq=(-46, -80, -70, -92), der=(42, -84, 52, -114)), 'despois tarde'), 'nena-8'), e)
    # e apagouse a luz: tapa todo, menos os ollos de quen chegou tarde
    r = random.Random(4)
    s += R(-1500, -900, 4200, 1900, '#10244c', 0, ' class="negro" opacity=".88"')
    estr = liña(''.join(f'M{r.randint(-420, 1600)} {r.randint(-60, 350)}h0' for _ in range(90)), '#dfe9f2', 3.4, ' opacity=".8"') + ''.join(astro(a_, b_, c_) for a_, b_, c_ in ((420, 236, 8), (700, 214, 10), (980, 250, 8), (250, 160, 9), (560, 300, 6), (860, 190, 6)))
    par = lambda x, y, d, q, b_=None: G(x, y, ollos(0, 0, d, q, 'pratos', 0, 0, T, NATA) + (boca(0, q * 2.2, b_, 1.2, NATA).replace('#8e3b2a', NATA) if b_ else ''), cls='abre-o')
    s += g(estr + par(PES_8[0] - 8, PES_8[1] - 176, 15, 9) + par(628, 412, 9, 7) + par(846, 594, 12, 8) + par(TESTA_8 + 100, 612, 25, 14), 'despois tarde negro-o')
    s = lamina(s, alt, (262, 186, 650, 496))
    return s.replace('<svg ', f'<svg data-chega="{DE_8} {PES_8[0]} {PES_8[1]} {TESTA_8} {n1(alto)} {k[1]} {" ".join(map(str, SOL_8))}" ', 1)


# ---------- 9. Quen non ten sono ----------
def l9(alt):
    r = random.Random(6)
    fora = R(40, 150, 190, 240, '#17324d') + liña(''.join(f'M{r.randint(60, 206)} {r.randint(174, 340)}h0' for _ in range(16)), '#dfe9f2', 3) + C(162, 226, 21, '#fdf0cf') + P('M40 366Q130 346 230 360V390H40Z', '#23475a')
    n = .26
    noite = lambda d, k: de_noite(d, k, (70, 54, 84))
    s = noite(cuarto_s('@F@'), n).replace('@F@', fora)
    s += luz(262, 420, 600, '#ffd98a', .7)
    # na parede, a sombra faise pasar por todos os que lle emprestaron a súa á nena
    leda = dict(olla='abertos', b='aberta')
    poses = (sombra_n(**leda, dx=-3, dy=1, **ARRIBA), ala_g(-1).replace(SOM, SOM_N) + ala_g(1).replace(SOM, SOM_N) + sombra_n(**leda, esq=(-30, -70, -26, -56), der=(30, -70, 26, -56)),
             G(0, -34, silueta(cangrexo(), SOM_N), 1.35) + sombra_n(**leda, esq=ABERTOS['esq'], der=ABERTOS['der']), G(0, 0, G(0, -150, P('M-19 18H19L34-34H-34ZM-46-32H46L18-60H-18Z', SOM_N) + C(0, -66, 9, SOM_N)) + sombra_n('felices', 'sorriso', esq=(-24, -62, -20, -48), der=(24, -62, 20, -48)), .7))
    poses = poses[1:] + poses[:1]
    s += g(G(566, 470, g(caras('xogo', *poses), 'brinca-s'), 1.86), 'despois')
    s += noite(P('M330 602H680L700 640H346Z', '#5b4a3c', ' opacity=".8"'), .4) + noite(cama_atras(), n)
    cab = G(404, 444, cabeza(P1, 'mono', CAST, ollos='pechados', boca='sorriso'), 1.62, rot=-14)
    s += g(noite(cab, .1)) + g(noite(manta(), n), 'bafo-n') + noite(cama_diante(), n) + noite(G(770, 628, po(), 1), n)
    s += noite(G(262, 602, R(-50, -118, 100, 14, MAD, 5) + R(-43, -104, 86, 104, MAD_E, 4) + R(-34, -94, 68, 30, MAD, 4) + C(0, -79, 5, NATA) + R(-34, -56, 68, 40, '#94673a', 4)), n * .7)
    s += G(262, 484, g(noite(lampada(), .3), 'antes') + g(lampada(True), 'despois'), 1.12)
    # ás escuras, só hai dous ollos
    s += R(-1500, -900, 4200, 1900, '#10243f', 0, ' class="antes" opacity=".74"') + g(G(566, 254, g(ollos(0, 0, 21.5, 16, 'abertos', -4, 3, T, NATA), 'pestanexa')), 'antes')
    s += G(262, 484, g(lampada(), 'antes brilla-l'), 1.12)
    return lamina(s, alt, (204, 158, 602, 486))


# ---------- 10. A última sombra ----------
RECORTE = ('M-22 0V-8Q-22-14-17-15V-40H-21V-68C-38-76-50-92-62-114A8.5 8.5 0 1 1-47-122C-40-106-30-94-17-88L-19-93A30.5 30.5 0 0 1-26-134A14 14 0 1 1-3-147.500A30.5 30.5 0 0 1 19-93L17-88C30-94 40-106 47-122'
           'A8.5 8.5 0 1 1 62-114C50-92 38-76 21-68V-40H17V-15Q22-14 22-8V0H3V-38H-3V0Z').replace('.500', '.5')


def l10(alt):
    traz = f' stroke="{SOM}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7.5 6" fill="none"'
    oco = f'<svg class="debuxo" data-accion="440 316 320 364" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 670, f"<path d={chr(34)}{RECORTE}{chr(34)}{traz}/>", 2.05, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    lant = G(58, -72, P('M12-13 330-128V112L12 13Z', '#fbe3a0', ' opacity=".6"') + R(-26, -9, 30, 18, CORAL, 5) + P('M2-10 16-15V15L2 10Z', CORAL_E), rot=-16)
    ne = G(86, 356, nena_n('sorriso', dx=7, esq=SOLTOS['esq'], der=(40, -62, 50, -70)) + lant + C(50, -71, 7.5, P1), 1.9)
    ga = G(96, 236, gaivota_c().replace(NATA, '#ebe0c4'), 1.5, flip=True)
    ca = G(66, 158, can_p(), 1.5)
    cr = G(78, 104, cangrexo(0), 1.1)
    pa = G(38, 62, paxaro(*PAXAROS[0]), 1.3) + G(104, 62, paxaro(*PAXAROS[1]), 1.3) + G(170, 62, paxaro(*PAXAROS[2]), 1.3)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-nena", 300, 300, ne)}{beira("b-gaivota", 220, 236, ga)}{beira("b-can", 190, 150, ca)}{beira("b-cangrexo", 156, 106, cr)}{beira("b-paxaros", 212, 64, pa)}</div>'


# ====================== Miniaturas ======================
def mini():
    """A sombra en pequeno, saudando."""
    d = sombra_n('abertos', 'sorriso', 1, 1, esq=SOLTOS['esq'], der=(42, -84, 54, -118))
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{R(3, 1, 40, 38, "#e9a75a", 10)}{corta(R(3, 1, 40, 38, "#000", 10), g(G(23, 52, g(d, "curiosa"), .33), "chouta"))}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto."""
    s = R(0, 0, 200, 259, '#d98a3d') + C(150, 92, 62, '#e39d4c') + C(150, 92, 40, '#f2bd63') + R(0, 150, 200, 109, '#cf8038') + R(0, 150, 200, 5, '#e09a4e')
    return s + bota(128, 172, R(-60, -168, 120, 78, '#f3dcae', 22) + sombra_n('felices', 'o'), (-.62, .5), o=1, e=.98) + G(128, 172, nena_n('recta', dx=-7, rot=-7, **CADRIS), .9)


def marcador():
    """O progreso: o sol, que vai pasando."""
    raios = liña(''.join(f'M{n1(7.8 * math.cos(a * .7854))} {n1(7.8 * math.sin(a * .7854))}L{n1(9.4 * math.cos(a * .7854))} {n1(9.4 * math.sin(a * .7854))}' for a in range(8)), MOST_E, 2.2)
    return f'<svg class="sol-m" viewBox="-11 -11 22 22" aria-hidden="true">{raios}{C(0, 0, 5.8, MOST)}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Ao solpor, unha nena cos brazos nos cadrís mira para a súa sombra, que segue deitada no chan, durmida, con almofada e manta', 'Al atardecer, una niña con los brazos en jarras mira a su sombra, que sigue tumbada en el suelo, dormida, con almohada y manta'), (), (), ()),
    ('cama', 2, ('Un cuarto pola mañá. A nena está de pé ao lado da cama. Dentro, coa testa na almofada, dorme a súa sombra, e un pé sáelle por debaixo da manta', 'Un cuarto por la mañana. La niña está de pie junto a la cama. Dentro, con la cabeza en la almohada, duerme su sombra, y un pie le asoma por debajo de la manta'),
     ('Aquela mañá a nena ergueuse. A súa sombra, non.', 'Aquella mañana la niña se levantó. Su sombra, no.'), ('Tira dela', 'Tira de ella'),
     ('—Cinco minutos máis —dixo. E tapouse ata o moño.', '—Cinco minutos más —dijo. Y se tapó hasta el moño.')),
    ('rua', 3, ('A nena na praza, sen sombra. Mírana a gaivota, o cangrexo e un can, que si a teñen, ben longa. Pola fiestra redonda da casa vese alguén durmido', 'La niña en la plaza, sin sombra. La miran la gaviota, el cangrejo y un perro, que sí la tienen, bien larga. Por la ventana redonda de la casa se ve a alguien dormido'),
     ('Saíu sen ela. Todos lle notaban algo raro, pero que?', 'Salió sin ella. Todos le notaban algo raro, pero ¿qué?'), ('Pregúntalles', 'Pregúntales'),
     ('Ninguén miraba para o chan.', 'Nadie miraba al suelo.')),
    ('gaivota', 1, ('No peirao, a gaivota ten unha sombra ben grande. A nena, ao lado, non ten ningunha: aos seus pés hai un oco agardando', 'En el muelle, la gaviota tiene una sombra bien grande. La niña, al lado, no tiene ninguna: a sus pies hay un hueco esperando'),
     ('A gaivota emprestoulle a súa.', 'La gaviota le prestó la suya.'), ('Pónlla nos pés', 'Pónsela en los pies'),
     ('Quedáballe ben, pero non había quen a baixase.', 'Le quedaba bien, pero no había quien la bajase.')),
    ('arbore', 3, ('A nena, cos brazos en alto, ten aos pés a sombra dunha árbore. A árbore quedou sen ela. Voan tres paxaros e na copa da sombra hai uns ollos', 'La niña, con los brazos en alto, tiene a los pies la sombra de un árbol. El árbol se ha quedado sin ella. Vuelan tres pájaros y en la copa de la sombra hay unos ojos'),
     ('A da árbore era fresca e tiña moito sitio.', 'La del árbol era fresca y tenía mucho sitio.'), ('Chama os paxaros', 'Llama a los pájaros'),
     ('Tanto, que os paxaros quedaron a vivir.', 'Tanto, que los pájaros se quedaron a vivir.')),
    ('farol', 1, ('A nena presume coa sombra longa e fina dun farol. Ao lado, o farol non ten ningunha', 'La niña presume con la sombra larga y fina de una farola. Al lado, la farola no tiene ninguna'),
     ('A do farol era alta e moi elegante.', 'La de la farola era alta y muy elegante.'), ('Agarda un pouco', 'Espera un poco'),
     ('Ata que pasou un can.', 'Hasta que pasó un perro.')),
    ('cangrexo', 1, ('A nena leva a sombra do cangrexo, coas pinzas abertas. Diante ten o camiño da praia e, a un lado, unha panadaría', 'La niña lleva la sombra del cangrejo, con las pinzas abiertas. Delante tiene el camino de la playa y, a un lado, una panadería'),
     ('Coa do cangrexo quixo ir á praia.', 'Con la del cangrejo quiso ir a la playa.'), ('Lévaa á praia', 'Llévala a la playa'),
     ('Andando de lado, chegou á panadaría.', 'Andando de lado, llegó a la panadería.')),
    ('mediodia', 1, ('Todos na praza, coa súa sombra longa, e a nena no medio, sen ela e moi triste. O sol está baixo, á esquerda', 'Todos en la plaza, con su sombra larga, y la niña en medio, sin ella y muy triste. El sol está bajo, a la izquierda'),
     ('O sol foi subindo e as sombras foron encollendo, encollendo.', 'El sol fue subiendo y las sombras fueron encogiendo, encogiendo.'), ('Sube o sol', 'Sube el sol'),
     ('Ao mediodía agocháronse debaixo dos pés. Xa ninguén lle notaba nada.', 'A mediodía se escondieron debajo de los pies. Ya nadie le notaba nada.')),
    ('solpor', 1, ('O sol está a piques de poñerse. Pola praza vén correndo a sombra da nena, cos brazos abertos e os ollos coma pratos', 'El sol está a punto de ponerse. Por la plaza viene corriendo la sombra de la niña, con los brazos abiertos y los ojos como platos'),
     ('Ao solpor apareceu a súa, correndo rúa abaixo.', 'Al atardecer apareció la suya, corriendo calle abajo.'), ('Axúdaa a chegar', 'Ayúdala a llegar'),
     ('Viña longuísima de tanto estirarse. Chegou xusto a tempo de que se apagase a luz.', 'Venía larguísima de tanto estirarse. Llegó justo a tiempo de que se apagara la luz.')),
    ('noite', 1, ('O cuarto ás escuras. A nena dorme na súa cama e, na parede, hai dous ollos moi abertos', 'El cuarto a oscuras. La niña duerme en su cama y, en la pared, hay dos ojos muy abiertos'),
     ('Xuntáronse todas as sombras e fíxose noite. A nena deitouse.', 'Se juntaron todas las sombras y se hizo de noche. La niña se acostó.'), ('Acende a lámpada', 'Enciende la lámpara'),
     ('A súa sombra, non. Durmira todo o día e quería xogar.', 'Su sombra, no. Había dormido todo el día y quería jugar.')),
    ('fin', 0, ('Unha páxina en branco co contorno da sombra da nena, baleiro. Polos bordos asoman a nena, cunha lanterna acesa, a gaivota, o can, o cangrexo e os tres paxaros', 'Una página en blanco con el contorno de la sombra de la niña, vacío. Por los bordes asoman la niña, con una linterna encendida, la gaviota, el perro, el cangrejo y los tres pájaros'),
     ('A última sombra non está aquí. Buscádea vós cunha lanterna. Quen a fai máis grande?', 'La última sombra no está aquí. Buscadla con una linterna. ¿Quién la hace más grande?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {
    'rua': (('—Perdiches un calcetín? —dixo a gaivota.', '—¿Has perdido un calcetín? —dijo la gaviota.'), ('—Cortaches o pelo? —dixo o cangrexo.', '—¿Te has cortado el pelo? —dijo el cangrejo.'), ('—E o bocadillo? —dixo o can.', '—¿Y el bocadillo? —dijo el perro.')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('A sombra que non quixo erguerse', 'La sombra que no quiso levantarse'),
    rotulo=('<span>A <b>sombra</b></span> <span>que non quixo</span> <span>erguerse</span>', '<span>La <b>sombra</b></span> <span>que no quiso</span> <span>levantarse</span>'),
    subtitulo=('Un conto para ler xuntos, de sol a sol.', 'Un cuento para leer juntos, de sol a sol.'),
    meta=(('A sombra que non quixo erguerse | Un conto para ler xuntos', 'A sombra que non quixo erguerse: un conto ilustrado para ler xuntos, de 0 a 8 anos. Unha nena sae da casa sen a súa sombra, que segue na cama, e vai probando as que lle emprestan.'),
          ('La sombra que no quiso levantarse | Un cuento para leer juntos', 'La sombra que no quiso levantarse: un cuento ilustrado para leer juntos, de 0 a 8 años. Una niña sale de casa sin su sombra, que sigue en la cama, y va probándose las que le prestan.')),
    compartir=('Ao solpor, unha nena mira para a súa sombra, que segue deitada no chan, durmida, con almofada e manta', 'Al atardecer, una niña mira a su sombra, que sigue tumbada en el suelo, dormida, con almohada y manta'),
    cor='#d98a3d',
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={}, ruidos_despois={},
    rematada={'rua': 'v1 v2 v3'}, marcador=marcador, mini=mini, tras=tras)
