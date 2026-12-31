"""«A semente que medrou ao revés»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

Cada lámina ten dúas metades: enriba da terra, o que ven a nena, a gaivota e o cangrexo; debaixo, o que só ve quen le.
Orixe da cenoria: a coroa, á altura do chan; medra cara abaixo. Orixe da toupa: o chan, entre os pés.
"""
from libro import *
from conto2 import gaivota_mesa, gaivota_voa
from conto3 import boca, elipse, ollos
from conto4 import actor, antifaz, caras, g_panza, gorro, letras  # despois de libro, que ten outra función `caras`
from conto5 import lonxe, porta_c, toupa

_r = random.Random
_f = iter(range(1, 99999))
LAR, LAR_E, LAR_C = '#e8853a', '#c9662a', '#f4a761'
T1, T2, T3, T4 = '#a86b43', '#8f5636', '#74432b', '#5c3423'  # a terra, canto máis abaixo máis escura
FOLLA, FOLLA_E, FOLLA_C = '#8fa56b', '#6f8750', '#a9b97c'
PELO, PELO_E, PELO_C = '#4a4f55', '#393e44', '#6b7177'
ROSA, ROSA_E = '#f0a08a', '#d98672'
SEM, SEM_E = '#c98f52', '#a66f3a'
OCO = '#4c2a1c'
butt = ' style="stroke-linecap:butt"'
ceo = lambda c: R(-1500, -1700, 4200, 2600, c)
CH = 430  # a altura do chan en case todas


def corta(forma, dentro):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k10_{i}">{forma}</clipPath><g clip-path="url(#k10_{i})">{dentro}</g>'


def luz(x, y, r, c='#ffdf94', o=.6, cls=''):
    i = next(_f)
    return f'<radialGradient id="k10_{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{round(o * .42, 2)}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' + C(x, y, r, f'url(#k10_{i})', f' class="{cls}"' if cls else '')


def cellas(x, y, d, r, inclina, c, w):
    return ''.join(liña(f'M{n1(x + k * (d - r * .8))} {n1(y - inclina)}L{n1(x + k * (d + r * .7))} {n1(y + inclina * .6)}', c, w) for k in (-1, 1))


# ====================== A semente ======================
def semente(como='abertos', b='sorriso', dx=0, dy=0):
    """Orixe: o centro."""
    s = P('M0-22C10-16 17-4 15 7 12 21-12 21-15 7-17-4-10-16 0-22Z', SEM) + P('M0-22C10-16 17-4 15 7 13 17 3 19-5 17 8 12 9-8 0-22Z', SEM_E, ' opacity=".6"') + liña('M-5-13Q-9-7-10 0', '#e3b57e', 2.6)
    return s + C(-10, 9, 2.8, CORAL, ' opacity=".6"') + C(10, 9, 2.8, CORAL, ' opacity=".6"') + ollos(0, 2, 6.2, 5, como, dx, dy, SEM_E) + boca(dx * .4, 10, b, .55)


# ====================== A cenoria ======================
def medio_ancho(t):
    """A metade do ancho, de 0 a 1, a esa parte do longo."""
    if t < .1:
        return .5 * math.sqrt(max(0, 1 - ((.1 - t) / .118) ** 2))
    k = (t - .1) / .9
    return .5 * (1 - k ** 1.25 * .93) * (1 - .06 * math.sin(k * math.pi))


def cenoria(h=330, cara='', w=190, aneis=(.42, .5, .57, .65, .72, .8, .87), pelos=True):
    """cara: a que leva, na parte de arriba. A coroa vai na orixe e a punta en (0, h)."""
    ts = [0, .006, .015, .03, .05, .075, .1, .15, .2, .3, .4, .5, .6, .7, .8, .9, .96, .985]
    q = lambda k, t: f'{n1(k * w * medio_ancho(t))} {n1(h * t)}'
    d = 'M' + 'L'.join(q(-1, t) for t in ts) + f'Q0 {n1(h * 1.012)} {q(1, ts[-1])}L' + 'L'.join(q(1, t) for t in ts[-2::-1]) + 'Z'
    sombra = 'M' + 'L'.join(q(1, t) for t in ts) + 'L' + 'L'.join(q(.5 + .3 * t, t) for t in ts[::-1]) + 'Z'
    s = ''
    if pelos:
        s += liña(''.join(f'M{q(k * .9, t)}q{k * 16} {4 + j * 3} {k * (26 + j * 5)} {12 - j * 6}' for j, (k, t) in enumerate(((-1, .52), (1, .61), (-1, .75), (1, .84)))), LAR_E, 4)
    s += P(d, LAR, f' stroke="{LAR}" stroke-width="5"') + P(sombra, LAR_E, ' opacity=".55"')
    for j, t in enumerate(aneis):
        k, a = (-1, 1)[j % 2], w * medio_ancho(t)
        s += liña(f'M{n1(k * a * .96)} {n1(h * t)}Q{n1(k * a * .6)} {n1(h * t + 9)} {n1(k * a * (.1, .3, .2)[j % 3])} {n1(h * t + 5)}', LAR_E, 5)
    s += elipse(0, 1, w * .2, 7, LAR_E) + liña(f'M{n1(-w * .37)} 46V{n1(min(h * .3, 110))}', LAR_C, 8)
    return s + cara


def cara_z(como='abertos', b='sorriso', dx=0, dy=0, c=0, k=1.7):
    """A cara da cenoria: as cellas son dous dos seus aneis."""
    s = C(-60, 92, 11, CORAL, ' opacity=".75"') + C(56, 92, 11, CORAL, ' opacity=".75"') + ollos(-2, 66, 28, 19, como, dx, dy, LAR_E) + boca(-2 + dx * .4, 98, b, k)
    return s + cellas(-2, 36, 28, 19, c, '#a34d1c', 6)


def folla_z(l, b, cls=''):
    """Unha folla de cenoria: un talo que se tomba ata (b, -l), con dúas fileiras de puntas."""
    en = lambda t: (2 * t * (1 - t) * b * .1 + t * t * b, -(2 * t * (1 - t) * l * .62 + t * t * l))
    esq, der = '', ''
    for t in (.36, .48, .6, .71, .82, .92):
        x, y = en(t)
        x2, y2 = en(t + .04)
        a = math.atan2(y2 - y, x2 - x)
        m = l * .27 * math.sin(math.pi * (.2 + .68 * (t - .36) / .56)) + 4
        for k in (-1, 1):
            p = f'M{n1(x)} {n1(y)}L{n1(x + m * math.cos(a + k * .85))} {n1(y + m * math.sin(a + k * .85))}'
            esq, der = (esq + p, der) if k < 0 else (esq, der + p)
    fin = en(1)
    s = liña(der, FOLLA_E, n1(l * .1)) + liña(esq + f'M{n1(en(.9)[0])} {n1(en(.9)[1])}L{n1(fin[0])} {n1(fin[1])}', FOLLA, n1(l * .1)) + liña(f'M0 0Q{n1(b * .1)} {n1(-l * .62)} {n1(b)} {n1(-l)}', FOLLA_C, 5)
    return g(s, cls)


def mata():
    """As catro follas despeiteadas."""
    return folla_z(92, -92, 'folla f4') + folla_z(104, 86, 'folla f3') + folla_z(132, -30, 'folla f2') + folla_z(116, 30, 'folla f1')


# ====================== A toupa ======================
def toupo(cara, esq, der, con_gorro=True):
    """De pé. esq e der: o cóbado e a pata de cada brazo."""
    s = elipse(-26, -4, 21, 8, ROSA) + elipse(26, -4, 21, 8, ROSA_E)
    s += P('M-55-14C-66-74-46-134 0-134S66-74 55-14Q50-2 34-2H-34Q-50-2-55-14Z', PELO) + P('M22-129C58-112 63-66 55-14Q50-2 34-2H4C40-22 44-84 22-129Z', PELO_E) + elipse(-3, -30, 31, 25, PELO_C)
    s += cara + (gorro(e=.84, x=2, y=-116, rot=6) if con_gorro else '')
    return s + pata_t(-44, -64, *esq, PELO) + pata_t(44, -64, *der, PELO_E)


def pata_t(x, y, cx, cy, hx, hy, c):
    a = math.atan2(hy - cy, hx - cx)
    dedos = ''.join(f'M{hx} {hy}L{n1(hx + 17 * math.cos(a + k))} {n1(hy + 17 * math.sin(a + k))}' for k in (-.75, -.25, .25, .75))
    return liña(f'M{x} {y}Q{cx} {cy} {hx} {hy}', c, 20) + liña(dedos, ROSA, 7) + C(hx, hy, 11, ROSA)


def cara_t(como='abertos', b='recta', dx=0, dy=0, c=0, k=1.1):
    s = elipse(0, -72, 27, 18, PELO_C) + liña('M-24-76-42-81M-24-70-43-69M24-76 42-81M24-70 43-69', '#cfc3ae', 2)
    s += ollos(0, -98, 19, 11.5, como, dx, dy, PELO_E, NATA if como in ('pechados', 'felices', 'forza') else T) + elipse(dx * .5, -82, 11, 8, ROSA) + C(dx * .5 - 3, -84.5, 2.4, '#f9d3c5') + boca(0, -67, b, k)
    return s + cellas(0, -115, 19, 11.5, c, T, 4.6)


# ====================== Os do xardín ======================
def nena_z(esq, der, dy=0, senta=False, triste=False, **cara):
    """A nena do moño. dy: canto miran os ollos cara arriba (negativo) ou cara abaixo."""
    s = sentada(P1, 'mono', CAST, TEAL, CORAL_E, esq, der, **cara) if senta else crianza(P1, 'mono', CAST, TEAL, CORAL_E, T, esq, der, **cara)
    s = s.replace('cy="0" r="2.8"', f'cy="{dy}" r="3.1"')
    return s + (G(0, -116, boca(cara.get('dx', 0), 11, 'triste', .8), rot=cara.get('rot', 0)) if triste else '')


def gaiv(bico=0, espanto=False):
    """A gaivota. bico: canto levanta a cabeza (negativo) ou a baixa."""
    s = gaivota_mesa(False, 0, bico)
    return s.replace(C(9, -7, 5.2, T), C(10, -8, 10.5, '#fff') + C(12, -9, 4.6, T)) if espanto else s


def cang(olla=0, b='sorriso', dy=0):
    return cangrexo(olla, b).replace('cy="-67"', f'cy="{-67 + dy}"')


def miñoca(d, x, y, como='abertos', b='sorriso', dx=0, dy=0, enriba=''):
    """d: por onde vai o corpo; (x, y): a cabeza."""
    s = liña(d, '#e6a08d', 23) + f'<path d="{d}" fill="none" stroke="#d3826f" stroke-width="23" stroke-dasharray="2.5 17"{butt}/>' + C(x, y, 15, '#e6a08d')
    return s + C(x - 11, y + 5, 3.4, CORAL, ' opacity=".7"') + C(x + 11, y + 5, 3.4, CORAL, ' opacity=".7"') + ollos(x, y - 4, 7, 6, como, dx, dy, '#d3826f') + boca(x, y + 6, b, .7) + enriba


def formiga(leva=''):
    """Pasa por case todas as páxinas, ás súas cousas. Mira á dereita."""
    return liña('M-7-6-12 0M0-6-1 0M6-6 10 0', T, 1.8) + C(-9, -8, 5.5, T) + C(0, -7, 4, T) + C(8, -10, 5, T) + liña('M10-14 14-20M8-15 9-21', T, 1.4) + C(9.5, -11, 1.3, NATA) + leva


# ---------- A terra e o que hai debaixo ----------
def beira_t(y, amp=5, x0=-1500, paso=140, n=30):
    return f'M{x0} {y}' + ''.join(f'q{paso / 2:g} {(-amp, amp)[k % 2]} {paso} 0' for k in range(n))


def terra(y, grosor=130, semente_=5, fondo=1100, herba=True):
    """O corte da terra: catro capas, pedriñas e, no bordo, unha tira de herba."""
    r = _r(semente_)
    s = P(beira_t(y) + f'V{fondo}H-1500Z', T1)
    for k, c in enumerate((T2, T3, T4), 1):
        s += P(beira_t(y + grosor * k - 20, 14 + 4 * k, -1500 - 60 * k, 260, 18) + f'V{fondo}H-1500Z', c)
    s += liña(''.join(f'M{r.randint(-420, 1600)} {r.randint(y + 26, y + 300)}h{r.randint(8, 34)}' for _ in range(40)), '#5c3423', 4, ' opacity=".3"')
    s += ''.join(elipse(r.randint(-420, 1600), r.randint(y + 30, y + 300), r.randint(4, 10), r.randint(3, 6), ('#c98f63', '#7a4a30')[k % 2]) for k in range(26))
    if herba:
        s += liña(beira_t(y), FOLLA, 11) + liña(''.join(f'M{x} {y}l-5-13M{x} {y}l1-17M{x} {y}l7-11' for x in (r.randint(-420, 1600) for _ in range(30))), FOLLA, 4)
    return s


oso = lambda: liña('M-26 0H26', '#f6ead0', 9) + C(-30, -5, 7, '#f6ead0') + C(-30, 5, 7, '#f6ead0') + C(30, -5, 7, '#f6ead0') + C(30, 5, 7, '#f6ead0')
caracola = lambda: C(0, 0, 15, '#cdb18a') + liña('M0 0a4 4 0 0 1 8 1 8 8 0 0 1-15 2 12 12 0 0 1 11-14', '#95643b', 3)
culler_v = lambda: liña('M-24 0H6', '#b9c4bd', 6) + elipse(16, 0, 13, 9, '#b9c4bd')
chave = lambda: liña('M-4 0H28M20 0v9M28 0v11', MOST, 5) + C(-14, 0, 10, 'none', f' stroke="{MOST}" stroke-width="5"')


def bota_v():
    return P('M-14-30H8V-10Q26-6 26 8H-14Z', TEAL) + R(-15, 6, 42, 6, T, 3) + liña('M-14-26H8', AUGA, 5)


def valo(x0, x1, y):
    """O valado branco da horta."""
    s = liña(f'M{x0} {y - 44}H{x1}M{x0} {y - 20}H{x1}', '#eadfc2', 8)
    return s + ''.join(P(f'M{x - 9} {y + 6}V{y - 58}L{x} {y - 70} {x + 9} {y - 58}V{y + 6}Z', NATA) for x in range(x0 + 14, x1, 42))


def verza():
    """Unha verza. Orixe: o chan."""
    return elipse(-20, -14, 20, 15, FOLLA_E) + elipse(20, -14, 20, 15, FOLLA_E) + C(0, -20, 21, FOLLA) + elipse(-9, -15, 13, 15, FOLLA_C) + liña('M-9-2Q-8-14-13-24M5-4Q8-18 4-32', '#e2e6c2', 2.6)


def horta(cor, y=CH, mar='#8fc1c4', sol=None, nubes=((330, 190, .7), (1010, 170, .9)), c_nube=NATA, onda='#b5d8d8'):
    """O que hai detrás: o ceo, Cee ao lonxe e o valado."""
    s = ceo(cor) + (C(*sol) if sol else '') + ''.join(nube(x, y_, e, c_nube) for x, y_, e in (*nubes, (430, -70, 1), (820, -190, .8), (380, -400, .9))) + lonxe(y - 66, mar, onda=onda)
    s += P(beira_t(y - 30, 4) + f'V{y + 20}H-1500Z', '#c2cb93') + valo(-460, 250, y - 4) + valo(980, 1700, y - 4)
    return s + ''.join(G(x, y + 2, verza(), e) for x, e in ((160, 1), (84, .84), (12, 1.05), (1060, 1), (1136, .86), (1204, 1.05)))


def regadeira():
    """Orixe: o centro da base. O cano vai á dereita."""
    s = liña('M-30-50C-70-60-72-8-34-12', TEAL_E, 8) + liña('M-22-54C-20-84 22-84 26-54', TEAL_E, 8) + liña('M26-18 70-54', AUGA, 13) + P('M56-60 72-42 84-62 68-74Z', TEAL_E)
    return s + P('M-34-2-30-56H30L34-2Q34 2 28 2H-28Q-34 2-34-2Z', AUGA) + P('M12-56H30L34-2Q34 2 28 2H8Q18-20 12-56Z', '#74a5a3') + R(-33, -60, 66, 9, TEAL_E, 4.5)


BOCHA = 'M-78 34C-106 30-104-8-78-10-84-44-44-60-26-44-8-70 40-66 46-40 78-50 98-18 80 0 100 20 78 44 54 36 34 52-4 50-18 38-38 50-66 48-78 34Z'


def pensa(x, y, dentro, a=()):
    """Unha nube de pensar. a: as boliñas que levan á cabeza, vistas desde a nube."""
    return G(x, y, ''.join(C(u, v, r, NATA) for u, v, r in a) + P(BOCHA, NATA) + dentro)


def arbore_m():
    return R(-6, 4, 12, 30, MAD_E, 3) + C(0, -16, 23, FOLLA) + C(-18, -2, 15, FOLLA) + C(18, -2, 15, FOLLA_E) + ''.join(C(a, b, 3.6, CORAL) for a, b in ((-8, -20), (8, -8), (-18, 0), (14, -24)))


def sol_m(r=20):
    return liña(''.join(f'M{n1((r + 7) * math.cos(k * math.pi / 5))} {n1((r + 7) * math.sin(k * math.pi / 5))}L{n1((r + 15) * math.cos(k * math.pi / 5))} {n1((r + 15) * math.sin(k * math.pi / 5))}' for k in range(10)), MOST, 5) + C(0, 0, r, MOST) + ollos(0, -2, 7, 4.6) + boca(0, 7, 'sorriso', .7)


def parasol_m():
    return liña('M0-30V36', MAD_E, 5) + P('M-42 0C-40-46 40-46 42 0Z', CORAL) + P('M-22 0C-20-36-6-36 0-35 6-36 20-36 22 0H8C8-20 4-34 0-35-4-34-8-20-8 0Z', NATA) + C(0, -36, 4, CORAL_E)


# ---------- 0. Portada ----------
def l0(alt):
    """Un outeiro cortado: á esquerda, onde vai o título, queda o ceo."""
    s = ceo('#fbf0d3') + C(806, 268, 64, '#fbdf9c') + nube(420, 246, .62, '#fffdf4') + nube(1090, 200, 1, '#fffdf4')
    corte = lambda dy, c: P(f'M-1500 {636 + dy}C-300 {640 + dy} 120 {650 + dy} 262 {610 + dy} 352 {584 + dy * .9} 338 {404 + dy} 462 {392 + dy}C620 {382 + dy} 760 {388 + dy} 900 {392 + dy} 1200 {398 + dy} 1800 {380 + dy} 2700 {396 + dy}V1200H-1500Z', c)
    s += corte(0, T1) + corte(88, T2) + corte(176, T3) + liña('M-1500 636C-300 640 120 650 262 610 352 584 338 404 462 392 620 382 760 388 900 392 1200 398 1800 380 2700 396', FOLLA, 12)
    r = _r(4)
    s += ''.join(elipse(x, y, a, b, c) for x, y, a, b, c in ((430, 470, 8, 5, '#c98f63'), (478, 596, 7, 5, '#7a4a30'), (720, 446, 9, 6, '#c98f63'), (1010, 480, 10, 6, '#c98f63'), (1080, 600, 9, 6, '#5c3423'), (946, 450, 6, 4, '#7a4a30'), (330, 660, 8, 5, '#5c3423')))
    s += G(1010, 560, oso(), .9, rot=-14) + G(1130, 520, caracola())
    # a toupa, na cama, tapando as orellas
    s += P('M708 606C704 526 756 498 806 500 866 502 898 540 894 606 892 636 868 646 800 646S710 640 708 606Z', OCO) + R(716, 622, 172, 12, MAD_E, 6)
    s += G(800, 640, toupo(cara_t('medio', 'ondas', dx=-6, dy=-2, c=-4), (-72, -88, -46, -110), (72, -88, 48, -110)), .84)
    s += P('M728 634C724 596 760 588 800 590 846 588 876 598 872 634Z', CORAL) + liña('M756 598V630M786 594V630M816 594V630M846 598V630', '#f3a58c', 6)
    # a cenoria e os que miran para onde non é
    s += G(612, 396, g(mata(), 'pelo-c'), .74)
    s += G(612, 394, g(cenoria(300, cara_z('abertos', 'sorriso', dx=7, dy=3, c=2)), 'cenoria-c'), .96, cls='protagonista')
    s += miñoca('M392 556C420 590 440 540 466 556 484 566 488 548 492 536', 492, 532, 'pratos', 'o', dx=4)
    s += G(462, 392, nena_z((-34, -58, -38, -40), (30, -90, 22, -108), dy=-6, dx=6, boca='o', rot=-10), .92)
    s += G(800, 390, gaiv(-34), .72, flip=True) + G(718, 392, cang(-3, 'aberta', -4), .62)
    return lamina(s, alt, (400, 214, 500, 486), (356, 190, 580, 510))


# ---------- 1. Plantar ----------
def l1(alt):
    s = horta('#fbeed0', sol=(860, 214, 44, '#fbdc92'), nubes=((420, 196, .6), (1080, 170, .9)))
    s += terra(CH)
    burato = 'M548 424C560 500 566 566 600 566S640 500 652 424Z'
    s += P(burato, OCO) + g(P(burato, '#b87a4f') + P('M536 432C556 402 578 396 600 396S646 404 664 432Z', '#b87a4f') + liña('M580 414h14M610 408h12M590 446h12M612 480h10', T2, 4), 'despois tarde tapa')
    s += G(806, 566, oso(), .9, rot=-16) + G(396, 610, culler_v(), 1, rot=24)
    s += miñoca('M856 650C826 676 800 626 770 650 752 662 748 640 748 630', 748, 628, 'abertos', 'sorriso', dx=-3, dy=-2, enriba=C(740, 624, 9, 'none', f' stroke="{MOST}" stroke-width="2.6"') + C(756, 624, 9, 'none', f' stroke="{MOST}" stroke-width="2.6"'))
    s += G(424, CH, g(nena_z((-34, -58, -38, -40), (44, -78, 60, -92), dy=1, dx=6), 'antes tarde') + g(nena_z((-34, -58, -38, -40), (36, -60, 38, -42), dy=-6, dx=5, rot=-9, boca='o'), 'despois tarde'), 1.24)
    s += G(716, CH, g(cang(-3), 'antes tarde') + g(cang(-2, 'aberta', -4), 'despois tarde'), .84)
    s += G(832, CH, g(gaiv(8), 'antes tarde') + g(gaiv(-34), 'despois tarde'), .82, flip=True)
    s += actor('semente', ((512, 306, 8, 1.3), (600, 516, 0, 1.3)), g(caras('semente', semente('abertos', 'sorriso'), semente('pratos', 'O'), semente('medio', 'sorriso', dy=1)), 'latexa'))
    return lamina(s, alt, (300, 156, 610, 530))


# ---------- 2. As apostas ----------
def l2(alt, ri='hi, hi!'):
    s = horta('#cbe4de', nubes=((60, 150, 1), (1150, 160, 1))) + terra(CH, semente_=8)
    s += P('M556 432C570 416 584 412 600 412S632 416 646 432Z', '#b87a4f')
    aposta = lambda k, x, corpo_, nube_: f'<g class="maquina q{k}" data-maquina="{k}">{G(x, CH, corpo_)}{g(nube_, "nube-a")}</g>'
    ela = G(0, 0, nena_z((-40, -58, -34, -44), (34, -78, 20, -100), dy=-5, dx=4, rot=-6), 1.16)
    s += aposta(1, 386, ela, pensa(396, 196, arbore_m(), ((34, 58, 8), (30, 76, 5))))
    s += aposta(3, 836, G(0, 0, cang(-2, 'sorriso', -4), .98), pensa(826, 254, G(0, 4, parasol_m()), ((4, 58, 8), (2, 76, 5))))
    s += aposta(2, 636, G(0, 0, gaiv(-26), .78, flip=True), pensa(600, 192, sol_m(), ((-8, 60, 8), (-10, 80, 5))))
    s += P('M556 520C552 470 574 456 600 456S650 470 646 520 634 562 600 562 560 556 556 520Z', T4)
    s += G(600, 514, g(caras('semente', semente('abertos', 'recta', dy=-2), semente('pechados', 'ondas'), semente('felices', 'aberta')), 'ri'), 1.7)
    s += g(ruido(706, 498, ri, 34, '#fbdca0', 8), 'despois risa')
    s += G(806, 600, bota_v(), 1, rot=-10) + G(412, 548, caracola()) + liña('M330 640C400 632 460 646 520 640', T4, 12) + G(420, 634, formiga(R(-17, -28, 22, 13, CART, 2) + liña('M-10-28v-4h8v4', CART_F, 2)), 1.25)
    return lamina(s, alt, (296, 126, 614, 540))


# ---------- 3. Regar ----------
def raiz_l(h=170, w=34):
    """A primeira raíz, fina. Orixe: por onde sae da semente."""
    s = liña(f'M-6 {h * .3}q-22 6-34 26M8 {h * .45}q20 6 30 24M-3 {h * .62}q-16 6-24 20', LAR_C, 5)
    return s + P(f'M{-w / 2} 0C{-w * .42} {h * .4} -4 {h * .8} 0 {h} 4 {h * .8} {w * .42} {h * .4} {w / 2} 0Z', LAR) + P(f'M{w * .1} 0C{w * .16} {h * .4} 2 {h * .8} 0 {h} 4 {h * .8} {w * .42} {h * .4} {w / 2} 0Z', LAR_E, ' opacity=".6"')


def l3(alt):
    s = horta('#d8ebe6', sol=(330, 206, 40, '#fdebb8'), nubes=((900, 180, .8), (1180, 150, 1), (90, 170, .8))) + terra(CH, semente_=11)
    s += P('M548 432C566 412 584 408 600 408S634 412 652 432Z', '#b87a4f') + g(P('M548 432C566 412 584 408 600 408S634 412 652 432Z', '#7a4a30') + elipse(600, 446, 58, 20, '#7a4a30', ' opacity=".6"'), 'mollado')
    s += P('M562 500C560 462 578 450 600 450S640 462 638 500 624 530 600 530 564 526 562 500Z', T4)
    s += G(600, 510, g(raiz_l(), 'raiz')) + G(600, 492, g(caras('semente', semente('medio', 'recta'), semente('abertos', 'O', dy=2), semente('felices', 'sorriso')), 'ri'), 1.35)
    s += G(384, CH, nena_z((-34, -58, -38, -40), (36, -60, 38, -42), dy=-5, dx=5, rot=-8), 1.2)
    # a gaivota trouxo paraugas, por se acaso
    s += G(846, CH, gaiv(-22), .82, flip=True) + G(724, CH, cang(-3, 'sorriso', -4), .84)
    s += G(766, 388, liña('M0 0V-76', MAD_E, 4) + P('M-34-66C-30-104 30-104 34-66Q26-74 17-66 9-74 0-66-9-74-17-66-26-74-34-66Z', MOST) + C(0, -98, 3, MOST_E), .9, rot=6)
    s += G(818, 590, chave(), 1.1, rot=20) + G(392, 588, oso(), .8, rot=12) + G(700, 620, formiga(g(P('M-14-18C-12-36 12-36 14-18Z', FOLLA) + liña('M0-18v8', FOLLA_E, 2))), 1.2)
    auga = g(liña(''.join(f'M{x} {y}l-3 15' for x, y in ((590, 322), (606, 330), (620, 318), (584, 352), (602, 362), (618, 350), (592, 386), (610, 392))), '#5fa5b0', 5), 'auga')
    s += auga + actor('regadeira', ((484, 426, 0, 1.04), (520, 328, 34, 1.04), (484, 426, 0, 1.04)), regadeira())
    return lamina(s, alt, (300, 156, 610, 530))


# ---------- 4. Cantar ----------
def nota_m(c):
    return elipse(-8, 0, 8, 6, c) + liña('M-1-1V-30Q8-22 14-18', c, 4.5)


def l4(alt, sons=('La, la, laaa!', 'Iiiiic!', 'Clac, clac!')):
    s = horta('#fbdfae', mar='#a9cdc0', sol=(846, 268, 54, '#fbc873'), nubes=((150, 170, 1), (1090, 150, .9)), c_nube='#fff3d6', onda='#d3e4d2') + terra(CH, semente_=14)
    s += G(836, 628, toupa(), .92) + G(830, 560, liña('M-20 0H20', '#c98f63', 5), .8)
    s += P('M556 434C572 420 586 416 600 416S630 420 644 434Z', '#b87a4f')
    s += G(600, 430, g(mata(), 'mata-4'), .92)
    s += G(600, 432, g(G(0, 0, cenoria(390, caras('cenoria', cara_z('pechados', 'sorriso'), cara_z('felices', 'aberta', c=3))), .52), 'raiz4'))
    ela = lambda b, **q: nena_z((-46, -78, -52, -100) if b == 'aberta' else (-34, -58, -38, -40), (46, -78, 52, -100) if b == 'aberta' else (36, -60, 38, -42), boca=b, dx=5, **q)
    s += G(404, CH, g(caras('nena', ela('sorriso', dy=2), ela('aberta', ollos='pechados', rot=-6)), 'canta-1'), 1.2)
    s += G(820, CH, g(caras('gaivota', gaiv(6), gaiv(-34)), 'canta-2'), .84, flip=True) + G(716, CH, g(caras('cangrexo', cang(-3), cang(-3, 'aberta')), 'canta-3'), .82)
    n = lambda k, d: g(''.join(G(x, y, nota_m(c), e, rot=q) for x, y, e, q, c in d), f'notas n{k}')
    s += n(1, ((470, 236, 1, -8, CORAL_E), (520, 196, .8, 8, TEAL))) + n(2, ((742, 262, .9, 10, TEAL), (690, 214, 1, -6, '#8a5f12'))) + n(3, ((660, 300, .8, -10, CORAL_E), (640, 180, .9, 12, TEAL)))
    s += letras('1', 452, 208, sons[0], 40, '#a8432a', -7, '#fffaec') + letras('2', 762, 226, sons[1], 44, '#2f7479', 6, '#fffaec') + letras('3', 716, 316, sons[2], 38, '#a8432a', -5, '#fffaec')
    s += miñoca('M356 596C376 566 396 628 420 596 432 580 440 590 442 578', 442, 574, 'felices', 'aberta')
    return lamina(s, alt, (300, 156, 610, 530))


# ---------- 5. Baixar a vista ----------
CAE = 540  # canto baixa a vista


def l5(alt, pase='Pase, pase!'):
    y = CH - CAE
    s = G(0, -CAE, horta('#dfe3d2', nubes=((420, 200, 1), (800, 176, 1.1), (1130, 190, 1), (100, 180, 1.1)), c_nube='#f4f2e4', onda='#c4d8d6')) + terra(y, 210, 17)
    r = _r(6)
    s += ''.join(elipse(r.randint(-420, 1600), r.randint(180, 1000), r.randint(5, 13), r.randint(4, 8), ('#a86b43', '#4c2a1c')[k % 2]) for k in range(38))
    s += G(600, y + 2, g(mata(), 'mata-5'), .92) + G(600, y + 2, g(cenoria(760, cara_z('abertos', 'sorriso', dx=0, dy=8, c=0), aneis=[.2 + .046 * k for k in range(17)]), 'medra-5'), 1.25)
    # enriba: que decepción
    s += G(404, y, nena_z((-34, -56, -34, -40), (34, -56, 34, -40), dy=2, dx=6, boca='', triste=True, rot=5), 1.2) + G(718, y, cang(-4, 'triste', 2), .84) + G(836, y, gaiv(22), .84, flip=True)
    # abaixo: as miñocas
    s += miñoca('M300 214C340 190 372 250 420 224 438 214 444 226 452 238', 452, 240, 'abertos', 'sorriso', dx=3, enriba=G(452, 226, P('M-20 2Q0-5 20 2L16 5H-16Z', T) + R(-11, -20, 22, 20, T, 3) + R(-11, -7, 22, 5, CORAL)))
    s += miñoca('M284 372C330 420 370 340 416 378 432 390 446 372 456 380', 456, 380, 'pratos', 'O', dx=4)
    s += miñoca('M300 560C348 520 372 590 424 556 446 544 462 560 474 552', 474, 550, 'felices', 'sorriso')
    s += miñoca('M910 300C868 268 836 330 790 300 770 288 760 300 750 292', 750, 290, 'abertos', 'o', dx=-3, enriba=liña('M738 279Q750 264 762 279', CAST, 9) + C(750, 266, 7, CAST))
    s += miñoca('M916 470C880 510 836 440 784 476 768 486 752 474 742 468', 742, 466, 'abertos', 'sorriso', dx=-3, dy=-2)
    s += g(ruido(812, 414, pase, 30, '#fbdca0', -5), 'despois pase')
    s += G(388, 474, oso(), .9, rot=-12) + G(866, 226, caracola(), 1.1) + G(330, 640, bota_v(), 1.1, rot=14)
    s += G(826, 640, R(-4, -8, 8, 60, MAD_E, 3) + P('M-44-46H30L48-28 30-10H-44Z', MAD) + f'<text x="-4" y="-19" text-anchor="middle" {FREDOKA} font-size="25" fill="{T}">−57</text>', 1, rot=5) + G(700, 676, formiga(P('M-12-14Q0-34 12-14Z', MOST)), 1.2)
    s = lamina(s, alt, (296, 150, 614, 534))
    return s.replace('<svg ', f'<svg data-cae="{CAE}" ', 1)


# ---------- 6. O salón da toupa ----------
SALON = 'M292 640V452C292 300 420 226 600 226S908 300 908 452V640Q908 682 866 682H334Q292 682 292 640Z'
SAE_6, X_6 = 176, 632


def punta_l():
    """O que asoma polo teito. Orixe: o teito."""
    s = liña('M0 160C-3 182 9 190 2 206', LAR_C, 4) + P('M-66-60C-58 40-30 124-9 154Q0 164 9 154C30 124 58 40 66-60Z', LAR) + P('M20-60C22 40 14 124 2 160Q6 160 9 154C30 124 58 40 66-60Z', LAR_E, ' opacity=".55"')
    return s + liña('M-56 6Q-38 14-22 10M50 32Q32 40 14 36M-42 62Q-28 69-14 66M30 90Q18 96 6 93M-24 114Q-14 119-6 116', LAR_E, 5) + liña('M-40-30Q-36 30-26 50', LAR_C, 7)


def l6(alt):
    s = R(-1500, -900, 4200, 2100, T3) + P(beira_t(196, 18, -1500, 260, 18) + 'V-900H-1500Z', T2) + P(beira_t(560, 18, -1620, 260, 18) + 'V1300H-1500Z', T4)
    r = _r(21)
    s += ''.join(elipse(r.randint(-420, 1600), r.randint(-520, 760), r.randint(5, 12), r.randint(4, 7), ('#a86b43', '#4c2a1c')[k % 2]) for k in range(64)) + G(470, -30, oso(), 1, rot=-18) + G(770, -150, caracola(), 1.2) + G(440, -300, culler_v(), 1.2, rot=30)
    s += P(SALON, '#ecc894', f' stroke="{OCO}" stroke-width="16"')
    mob = liña('M330 330Q420 262 520 250M680 250Q800 266 872 336', '#dcb27a', 5) + P('M292 602H908V640Q908 682 866 682H334Q292 682 292 640Z', MAD) + liña('M320 628H470M540 650H700M760 626H880M420 668H520', MAD_E, 4)
    mob += elipse(640, 646, 118, 20, TEAL) + elipse(640, 646, 84, 13, AUGA) + elipse(640, 646, 46, 7, NATA)
    mob += G(834, 606, porta_c(), .96) + G(764, 506, R(-23, -14, 46, 28, NATA, 5) + f'<text y="7" text-anchor="middle" {FREDOKA} font-size="19" fill="{TEAL_E}">−57</text>')
    # o retrato: a toupa, un día que durmiu
    mob += G(386, 400, R(-38, -34, 76, 68, MAD_E, 6) + R(-30, -26, 60, 52, '#cfe3df', 3) + corta(R(-30, -26, 60, 52, '#000', 3), G(0, 62, toupo(cara_t('felices', 'sorriso', c=3), (-60, -40, -50, -20), (60, -40, 50, -20), False), .56)), 1, rot=-4)
    mob += G(752, 602, R(-22, -44, 44, 44, MAD_E, 5) + R(-26, -50, 52, 9, MAD, 4) + liña('M-10-24H10', MAD, 4)) + G(752, 552, reloxo(3, 0, r=17))
    # a cama
    mob += R(318, 506, 18, 110, MAD_E, 8) + R(560, 560, 14, 56, MAD_E, 6) + R(326, 574, 240, 26, MAD, 6) + P('M338 578C334 548 352 536 388 538S440 548 436 578Z', NATA)
    s += corta(P(SALON, '#000'), mob)
    durme = G(396, 566, cara_deitada(), .9) + P('M416 580C410 532 450 520 490 526 540 520 574 540 570 584Z', CORAL) + liña('M446 536V578M476 530V578M506 530V578M536 534V578', '#f3a58c', 7)
    s += g(durme + g(ruido(446, 494, 'z', 26, NATA, -8, 'zz z1') + ruido(464, 468, 'z', 34, NATA, 6, 'zz z2')), 'antes tarde')
    manta = P('M420 582C414 562 440 552 470 556 520 548 580 566 584 590 578 612 552 606 540 590Z', CORAL) + liña('M446 562V580M476 560V580M506 560V582M536 566V586', '#f3a58c', 6)
    s += P(SALON, '#17324d', ' class="antes tarde" opacity=".5"')
    s += g(luz(X_6, 380, 300, '#ffe2a0', .85), 'despois tarde acende')
    s += g(manta + G(546, 580, g(toupo(cara_t('medio', 'ondas', dx=5, dy=-4, c=-5), (-70, -46, -52, -26), (66, -106, 76, -152)), 'palpa'), 1.02), 'despois tarde')
    s += corta(P(SALON, '#000'), f'<g transform="translate({X_6} 226)"><g class="punta" style="transform:translateY(0px)">{g(punta_l(), "pendura")}</g></g>')
    s += g(liña(f'M{X_6 - 66} 226l-24 18 6 14M{X_6 + 66} 226l26 16-4 16M{X_6 - 26} 230l-8 22M{X_6 + 30} 230l10 20', OCO, 5), 'fendas')
    s += g(''.join(C(X_6 + a, b, q, T3) for a, b, q in ((-74, 262, 7), (-52, 290, 5), (70, 270, 6), (54, 304, 4), (84, 296, 5), (-88, 304, 4))), 'terróns')
    s += G(870, 196, miñoca('M76 6C40-20 30 20 0 0', 0, 0, 'abertos', 'o', dx=-4, dy=3), .9) + G(396, 196, formiga(liña('M-2-14V-22', T, 2) + C(-2, -27, 6, MOST)), 1.2)
    s += letras('1', 760, 320, 'crac!', 46, '#a8432a', 8, '#fffaec')
    s = lamina(s, alt, (284, 172, 632, 520))
    return s.replace('<svg ', f'<svg data-sae="{SAE_6}" ', 1)


def cara_deitada():
    """A toupa na cama, de lado, co gorro posto."""
    s = elipse(0, 0, 40, 34, PELO) + P('M10-32C40-26 46 14 16 32 34 10 32-14 10-32Z', PELO_E) + elipse(-8, 12, 20, 13, PELO_C) + elipse(-10, 3, 10, 7, ROSA) + C(-13, 1, 2.2, '#f9d3c5')
    return s + liña('M-30-9q7 6 14 0M2-9q7 6 14 0', NATA, 3) + liña('M-14 16q5 4 10 0', T, 3) + gorro(e=.72, x=4, y=-22, rot=8)


# ---------- 7. Tirar ----------
def de_cu():
    """A gaivota, panza arriba e sen antifaz."""
    return g_panza().replace(antifaz(), C(10, -8, 9, '#fff') + C(11, -7, 4, T))


def l7(alt, uf=('Uf!', 'Uuuf!')):
    s = horta('#f3e6b4', sol=(330, 200, 40, '#fbdc92'), nubes=((880, 170, .8), (1140, 180, 1), (80, 170, .9))) + terra(CH, semente_=24)
    s += G(600, CH + 6, g(cenoria(420, caras('cenoria', cara_z('abertos', 'recta', dy=-7, c=2), cara_z('forza', 'dentes', c=-5), cara_z('felices', 'aberta', c=4))), 'treme-z'), 1.24)
    s += P('M470 436C500 414 540 408 560 420M730 436C704 412 664 408 640 420', T1, ' opacity="0"')
    s += G(600, CH + 4, g(mata(), 'mata-7'), 1.12)
    s += g(''.join(P(f'M{x} {CH + 4}l{a} -{b} {a + 6} {b}Z', '#7a4a30') for x, a, b in ((486, 8, 12), (706, 7, 13), (510, 6, 9))), 'terra-7')
    antes = g(G(478, CH, nena_z((26, -76, 66, -66), (46, -96, 82, -84), dy=0, dx=7, boca='', rot=5) + G(0, -116, boca(7, 11, 'ondas', .7)), 1.2), 'tira-1')
    antes += g(G(708, 332, gaivota_voa(False, 0), .74, flip=True), 'tira-2') + g(G(704, CH, cang(-4, 'recta'), .9), 'tira-3')
    s += g(antes, 'antes tarde')
    depois = g(G(388, CH, nena_z((-46, -40, -50, -8), (46, -40, 50, -8), senta=True, dy=0, dx=2, boca='o'), 1.24), 'cae-1') + g(G(846, CH - 30, de_cu(), .74, flip=True), 'cae-2') + g(G(712, CH - 58, cang(0, 'triste'), .84, rot=172), 'cae-3')
    s += g(depois, 'despois tarde') + g(''.join(P(estrela(x, y, 11, q), MOST) for x, y, q in ((336, 236, 0), (388, 222, 20), (440, 238, -12), (846, 296, 8), (886, 318, -14), (690, 296, 10))), 'despois tarde estrelas')
    s += letras('1', 470, 210, uf[0], 48, '#a8432a', -7, '#fffaec') + letras('2', 490, 206, uf[1], 58, '#a8432a', 5, '#fffaec')
    s += G(876, 560, caracola()) + G(326, 566, formiga(liña('M6-14 26-24', FOLLA_E, 2.4) + elipse(32, -28, 9, 5, FOLLA)), 1.3) + G(362, 566, formiga(), 1.3, flip=True)
    return lamina(s, alt, (300, 156, 610, 530))


# ---------- 8. Empuxar ----------
X_8, E_8 = 600, .58


def l8(alt, uf=('Hop!', 'Hooop!'), plop='PLOP!'):
    s = horta('#bfe3e2', nubes=((90, 150, 1), (1130, 150, 1)))
    s += g(''.join(P(f'M{X_8} {CH}L{n1(X_8 + 1900 * math.cos(math.radians(a)))} {n1(CH + 1900 * math.sin(math.radians(a)))} {n1(X_8 + 1900 * math.cos(math.radians(a + 8)))} {n1(CH + 1900 * math.sin(math.radians(a + 8)))}Z', '#dff0e4') for a in range(-178, 0, 18)), 'despois tarde raios-8')
    s += terra(CH, 120, 27)
    # a casa da toupa, xusto debaixo, e o oco que deixa a cenoria
    s += P('M500 690C496 620 540 588 600 588S704 620 700 690Q700 706 680 706H520Q500 706 500 690Z', '#ecc894', f' stroke="{OCO}" stroke-width="12"') + R(508, 690, 184, 20, MAD, 5) + G(662, 690, R(-24, -8, 48, 8, MAD_E, 3) + P('M-22-8Q-22-20-4-19T22-8Z', NATA)) + G(534, 690, reloxo(3, 0, r=11), 1)
    s += G(X_8, CH, P(re.search(r' d="([^"]+)"', cenoria(330, pelos=False))[1], OCO), E_8 * 1.04)
    antes = g(G(478, CH, nena_z((26, -76, 60, -64), (46, -96, 78, -78), dy=0, dx=7, boca='', rot=5) + G(0, -116, boca(7, 11, 'ondas', .7)), 1), 'tira-1') + g(G(704, 312, gaivota_voa(False, 0), .66, flip=True), 'tira-2') + g(G(690, CH, cang(-4, 'recta'), .72), 'tira-3')
    s += g(antes, 'antes tarde')
    depois = G(394, CH, nena_z((-48, -56, -54, -76), (46, -56, 54, -76), senta=True, dy=-5, dx=3, boca='aberta', rot=-6), .98) + G(842, CH, gaiv(-24, True), .62, flip=True) + G(556, 224, cang(2, 'aberta'), .66, rot=12)
    # vista desde o chan, voando, a cenoria é aínda máis grande
    ang, e = -80, 1.02
    cx, cy = 404, 252
    px, py = cx - 330 * e * math.sin(math.radians(ang)), cy + 330 * e * math.cos(math.radians(ang))
    s += actor('cenoria', ((X_8, CH, 0, E_8), (X_8, CH - 14, 0, E_8), (X_8, CH - 32, 0, E_8), (cx, cy, ang, e)), G(0, 4, g(mata(), 'mata-8'), 1.1) + cenoria(330, caras('cenoria', cara_z('abertos', 'recta', dy=6, c=2), cara_z('pratos', 'o', dy=6, c=5), cara_z('felices', 'aberta', c=5, k=2.1))))
    s += actor('toupa', ((X_8, 700, 0, .62), (X_8, 694, 0, .62), (X_8, 684, 0, .62), (n1f(px + 6), n1f(py + 108), -7, .78)), g(caras('toupa', toupo(cara_t('medio', 'ondas', dy=-4, c=-5), (-46, -112, -22, -146), (46, -112, 22, -146), False), toupo(cara_t('forza', 'dentes', c=-6), (-46, -112, -22, -148), (46, -112, 22, -148), False), toupo(cara_t('pratos', 'O', dx=-3, dy=4, c=8), (-52, -112, -12, -142), (52, -112, 12, -142))), 'pendura-t'))
    s += g(depois, 'despois tarde')
    s += g(''.join(C(x, y, q, c) for x, y, q, c in ((560, 392, 9, T1), (640, 384, 7, T2), (584, 356, 6, T2), (628, 352, 5, T1), (540, 414, 7, T2), (664, 410, 9, T1), (606, 370, 8, T1))) + P('M530 436C546 414 562 412 572 436ZM628 436C640 410 660 412 674 436Z', T1), 'despois tarde terróns')
    s += letras('1', 746, 560, uf[0], 44, '#fbdca0', 6, OCO) + letras('2', 762, 556, uf[1], 54, '#fbdca0', -5, OCO)
    s += g(ruido(768, 560, plop, 78, '#d9543a', -4).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="16" stroke-linejoin="round" '), 'despois tarde berro')
    s += miñoca('M336 640C360 610 384 664 412 636', 412, 634, 'abertos', 'O', dx=3, dy=-3)
    return lamina(s, alt, (300, 140, 610, 560))


n1f = lambda v: round(v, 1)


# ---------- 9. Outra semente ----------
def xirasol():
    """É un sol, dá sombra coma un parasol e é alto coma unha árbore. Orixe: o chan."""
    s = liña('M0 6C-8-60 8-120 0-190', FOLLA_E, 15) + liña('M-3 0C-11-60 5-120-3-186', FOLLA, 6)
    s += g(P('M0-62C-40-104-88-96-108-70-78-44-34-40 0-62Z', FOLLA) + liña('M-6-64Q-50-78-88-72', FOLLA_E, 4), 'x-folla') + g(P('M2-98C36-140 82-134 102-110 74-82 34-78 2-98Z', FOLLA) + liña('M8-100Q50-114 82-110', FOLLA_E, 4), 'x-folla')
    petalo = lambda k, l, c, w: f'<path d="M0-34C{-w}-{l - 22} {-w * .5:g}-{l} 0-{l}S{w}-{l - 22} 0-34Z" fill="{c}" transform="rotate({k})"/>'
    flor = ''.join(petalo(n1(k * 22.5 + 11), 78, MOST_E, 22) for k in range(16)) + ''.join(petalo(n1(k * 22.5), 74, MOST, 22) for k in range(16))
    flor += C(0, 0, 42, '#7a4a30') + f'<circle r="35" fill="none" stroke="#95643b" stroke-width="6" stroke-dasharray="1 9.9"/>'
    flor += C(-23, 9, 6, CORAL, ' opacity=".7"') + C(23, 9, 6, CORAL, ' opacity=".7"') + ollos(0, -4, 14, 10, 'abertos', 0, 4, '#5c3423') + boca(0, 14, 'sorriso', 1.2, NATA)
    return s + G(0, -206, g(P('M-17 8C-22-16-8-32 0-38 8-32 22-16 17 8 8 16-8 16-17 8Z', FOLLA) + P('M-7-14Q-5-28 0-34 5-28 7-14Z', MOST), 'x-capullo') + g(flor, 'x-flor'))


def cabeza_abaixo(quen):
    """Media nena, ou media gaivota, metida na terra. Devolve o que se ve enriba e o que se ve debaixo; a orixe é o chan."""
    if quen == 'nena':  # de xeonllos, cara á dereita
        enriba = liña('M-24-32-46-6-86-5', CORAL_E, 19) + liña('M-20-30-34-5-74-3', '#d0654a', 17) + P('M-98-16q-10 2-9 15h22v-13ZM-86-14q-10 2-9 15h22v-13Z', T) + P('M-42-44C-40-66-8-70 2-52L34 6 0 22-32-20Q-44-30-42-44Z', TEAL) + C(-22, -40, 23, CORAL_E)
        baixo = liña('M8 6Q-10 40 6 62', TEAL, 13) + C(6, 62, 7.5, P1) + P('M-6-12 34-2 40 26 10 22Z', TEAL) + G(46, 46, cabeza(P1, 'mono', CAST, dx=5, boca='o').replace('cy="0" r="2.8"', 'cy="2" r="3.1"'), rot=24) + liña('M30 8Q66 4 74 76', TEAL, 13) + C(74, 76, 7.5, P1)
        return enriba, baixo


def l9(alt):
    s = horta('#cfe6ea', nubes=((100, 180, 1), (1120, 160, 1)))
    # a cenoria ficou de amiga: é a única que mira ben
    s += G(350, 236, g(caras('cenoria', cara_vella('abertos', 'sorriso', 8, 9), cara_vella('abertos', 'o', 9, -2), cara_vella('pratos', 'O', 9, -9)), 'amiga'))
    s += G(600, CH - 2, g(xirasol(), 'xira'))
    s += terra(CH, semente_=31)
    s += P('M416 424C406 504 430 560 492 558 544 556 562 500 562 424ZM650 424C638 500 656 544 700 542 744 540 756 492 750 424ZM792 424C784 488 806 516 840 514 876 512 892 484 884 424Z', OCO) + C(600, 522, 44, T4)
    enriba, baixo = cabeza_abaixo('nena')
    s += G(456, CH, g(enriba, 'cu-1') + baixo, 1.06)
    s += G(838, CH - 22, g(cang(4, 'sorriso'), 'cu-3'), .8, rot=180) + G(744, CH - 14, g(gaiv(12), 'cu-2'), .72, flip=True, rot=-112)
    s += G(600, 520, liña('M0 14C-2 30 4 36 0 48M0 26q-10 4-14 12M0 32q8 4 12 10', '#e2c193', 4) + g(caras('semente', semente('abertos', 'recta', dy=2), semente('abertos', 'sorriso', dy=-2), semente('felices', 'sorriso')), 'ri'), 1.5) + g(liña('M600 490V426', FOLLA_E, 9), 'talo-9')
    s += G(604, 652, toupa(False), .84) + g(ruido(566, 612, 'z', 20, '#fbdca0', -8, 'zz z1') + ruido(580, 594, 'z', 26, '#fbdca0', 6, 'zz z2')) + G(850, 634, oso(), .8, rot=14)
    s += G(376, 632, formiga(liña('M-2-12V-26', T, 2) + P('M-20-24C-18-42 14-42 16-24Z', CORAL)), 1.3)
    return lamina(s, alt, (290, 136, 620, 554))


def cara_vella(como, b, dx, dy):
    return G(0, 4, mata(), .6) + G(0, 0, cenoria(400, cara_z(como, b, dx=dx, dy=dy, c=3)), .56)


# ---------- 10. A última semente ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    k = lambda d: f'<path d="{d}"{traz}/>'
    sem = k('M0-104C46-76 80-18 70 34 58 100-58 100-70 34-80-18-46-76 0-104Z') + k('M-24-62Q-42-34-46 0').replace('15 12', '9 10') + k('M-190 6Q-150-4-112 4M112 4Q150-4 190 6')
    oco = f'<svg class="debuxo" data-accion="400 372 400 220" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 484, sem, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    ze = G(104, 128, mata(), .9) + G(104, 126, cenoria(400, cara_z('abertos', 'sorriso', dx=7, dy=-2, c=3)), 1)
    ne = G(100, 262, nena_z((-34, -58, -38, -40), (36, -60, 38, -42), dy=2, dx=-6), 1.5)
    ga = G(118, -10, gaiv(-8), .98, rot=184).replace(NATA, '#efe3c6')  # sobre o papel, a nata non se vería
    to = G(92, 176, toupo(cara_t('abertos', 'sorriso', dx=2, dy=-4, c=4), (-70, -40, -52, -28), (70, -40, 52, -28)), 1)
    cr = G(66, 96, cang(0, 'sorriso'), 1)
    mi = miñoca('M150 40C112 6 92 66 56 44', 54, 42, 'abertos', 'sorriso', dx=-3, dy=2)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-cenoria", 210, 300, ze)}{beira("b-nena", 170, 240, ne)}{beira("b-gaivota", 190, 150, ga)}{beira("b-toupa", 190, 150, to)}{beira("b-cangrexo", 132, 100, cr)}{beira("b-minoca", 130, 76, mi)}</div>'


# ====================== Miniaturas ======================
def mini():
    """A cenoria, en pequeno, para acompañar a ligazón da portada."""
    s = G(0, 4, mata(), 1.1) + cenoria(300, cara_z('abertos', 'sorriso', dx=5), aneis=(.5, .65, .8), pelos=False)
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(17, 12, g(s, "curiosa"), .092, rot=-24), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a horta por dentro."""
    s = R(0, 0, 200, 259, '#fbf0d3') + C(150, 46, 22, '#fbdf9c') + R(0, 96, 200, 163, T1) + P('M0 160Q50 148 100 160T200 160V259H0Z', T2) + P('M0 214Q50 204 100 214T200 214V259H0Z', T3) + R(0, 92, 200, 8, FOLLA)
    s += C(28, 128, 4, '#c98f63') + C(170, 190, 5, '#7a4a30') + C(36, 200, 4, '#5c3423')
    return s + G(104, 98, mata(), .5) + G(104, 97, cenoria(320, cara_z('abertos', 'sorriso', dx=-6, dy=3, c=2)), .46) + G(46, 94, cang(3, 'aberta', -4), .42)


def marcador():
    """O progreso: unha toupeira que avanza polo camiño, cunha morea de terra diante."""
    d = P('M-16 0C-12-9-7-12 0-12S12-9 16 0Z', T2) + P('M-8-6C-9-17-5-20 0-20S9-17 8-6C4-9-4-9-8-6Z', PELO) + C(-3, -14.5, 1.7, NATA) + C(3.4, -14.5, 1.7, NATA) + C(-2.6, -14.5, 1, T) + C(3.8, -14.5, 1, T) + elipse(.6, -11.4, 2.4, 1.7, ROSA) + C(-8, -6.5, 2.6, ROSA) + C(8, -6.5, 2.6, ROSA) + P('M-16 0C-13-5-8-7 0-7S13-5 16 0Z', T1)
    return f'<svg class="toupiña" viewBox="-20 -21 40 21" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha horta cortada pola metade. Enriba, unha nena, un cangrexo e unha gaivota miran para o ceo. Debaixo da terra hai unha cenoria enorme e unha toupa que non dá durmido', 'Una huerta cortada por la mitad. Arriba, una niña, un cangrejo y una gaviota miran al cielo. Debajo de la tierra hay una zanahoria enorme y un topo que no consigue dormir'), (), (), ()),
    ('planta', 1, ('Unha nena, un cangrexo e unha gaivota arredor dun burato na terra. A nena leva na man unha semente con cara de contenta', 'Una niña, un cangrejo y una gaviota alrededor de un agujero en la tierra. La niña lleva en la mano una semilla con cara de contenta'),
     ('A nena tiña unha semente e non sabía de que era.', 'La niña tenía una semilla y no sabía de qué era.'), ('Plántaa', 'Plántala'),
     ('Xa só quedaba mirar para arriba e agardar.', 'Ya solo quedaba mirar hacia arriba y esperar.')),
    ('apostas', 3, ('A nena, a gaivota e o cangrexo pensan, mirando para arriba. Debaixo da terra, a semente escóitaos', 'La niña, la gaviota y el cangrejo piensan, mirando hacia arriba. Debajo de la tierra, la semilla los escucha'),
     ('Que sería? Cada un fixo a súa aposta.', '¿Qué sería? Cada uno hizo su apuesta.'), ('Aposta', 'Apuesta'),
     ('A semente aguantou a risa.', 'La semilla se aguantó la risa.')),
    ('rega', 3, ('A nena ten unha regadeira ao lado. Todos miran para arriba. Debaixo da terra, á semente vaille saíndo unha raíz laranxa', 'La niña tiene una regadera al lado. Todos miran hacia arriba. Debajo de la tierra, a la semilla le va saliendo una raíz naranja'),
     ('Regárona todas as mañás, ata as de chuvia.', 'La regaron todas las mañanas, hasta las de lluvia.'), ('Rega', 'Riega'),
     ('Arriba non pasou nada.', 'Arriba no pasó nada.')),
    ('canta', 3, ('A nena, a gaivota e o cangrexo cántanlle á terra. Debaixo, a raíz xa é unha cenoria pequena, e a unha toupa non a deixan durmir', 'La niña, la gaviota y el cangrejo le cantan a la tierra. Debajo, la raíz ya es una zanahoria pequeña, y a un topo no lo dejan dormir'),
     ('Cantáronlle, por se era tímida.', 'Le cantaron, por si era tímida.'), ('Canta', 'Canta'),
     ('Saíron catro follas despeiteadas. E xa está.', 'Salieron cuatro hojas despeinadas. Y ya está.')),
    ('baixa', 1, ('Enriba, os tres miran catro follas con cara de decepción. Debaixo da terra, algo laranxa e moi grande baixa entre as miñocas', 'Arriba, los tres miran cuatro hojas con cara de decepción. Debajo de la tierra, algo naranja y muy grande baja entre las lombrices'),
     ('Que decepción! E ninguén mirou para abaixo.', '¡Qué decepción! Y nadie miró hacia abajo.'), ('Mira abaixo', 'Mira abajo'),
     ('Abaixo, as miñocas facíanlle sitio a alguén moi grande.', 'Abajo, las lombrices le hacían sitio a alguien muy grande.')),
    ('salon', 1, ('O salón dunha toupa, debaixo da terra, coa súa cama, a súa alfombra e unha porta amarela. Polo teito asoma unha punta laranxa', 'El salón de un topo, debajo de la tierra, con su cama, su alfombra y una puerta amarilla. Por el techo asoma una punta naranja'),
     ('A toupa acababa de prender no sono.', 'El topo acababa de coger el sueño.'), ('Asoma', 'Asómate'),
     ('Buscoulle o interruptor á lámpada. Non tiña.', 'Le buscó el interruptor a la lámpara. No tenía.')),
    ('tira', 3, ('A nena, a gaivota e o cangrexo tiran á vez das catro follas. Debaixo da terra, a cenoria non se move', 'La niña, la gaviota y el cangrejo tiran a la vez de las cuatro hojas. Debajo de la tierra, la zanahoria no se mueve'),
     ('Arriba quixeron arrincar aquelas follas.', 'Arriba quisieron arrancar aquellas hojas.'), ('Tira forte', 'Tira fuerte'),
     ('Esvararon e caeron os tres de cu.', 'Resbalaron y se cayeron los tres de culo.')),
    ('empuxa', 3, ('Os de arriba tiran das follas. Abaixo, a toupa empuxa a punta da cenoria coas dúas patas', 'Los de arriba tiran de las hojas. Abajo, el topo empuja la punta de la zanahoria con las dos patas'),
     ('Abaixo, a toupa xa estaba farta da lámpada.', 'Abajo, el topo ya estaba harto de la lámpara.'), ('Empuxa', 'Empuja'),
     ('Plop! Saíu unha cenoria xigante. Con toupa e todo.', '¡Plop! Salió una zanahoria gigante. Con topo y todo.')),
    ('outra', 3, ('A nena, a gaivota e o cangrexo teñen a cabeza metida na terra e miran unha semente nova. Ás súas costas, sen que o vexan, medra un xirasol', 'La niña, la gaviota y el cangrejo tienen la cabeza metida en la tierra y miran una semilla nueva. A sus espaldas, sin que lo vean, crece un girasol'),
     ('Plantaron outra semente. Esta vez miraron todos para abaixo.', 'Plantaron otra semilla. Esta vez miraron todos hacia abajo.'), ('Agarda', 'Espera'),
     ('Abaixo non pasou nada.', 'Abajo no pasó nada.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha semente. Polos bordos asoman a cenoria, a nena, a gaivota, a toupa, o cangrexo e unha miñoca', 'Una página en blanco con el contorno de una semilla. Por los bordes asoman la zanahoria, la niña, la gaviota, el topo, el cangrejo y una lombriz'),
     ('A última semente non está aquí. Plantádea vós. Quen mira para arriba e quen para abaixo?', 'La última semilla no está aquí. Plantadla vosotros. ¿Quién mira hacia arriba y quién hacia abajo?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {'apostas': (('A nena: unha árbore.', 'La niña: un árbol.'), ('A gaivota: un sol.', 'La gaviota: un sol.'), ('O cangrexo: un parasol.', 'El cangrejo: una sombrilla.'))}
# O que se di dentro dos debuxos
SONS = {
    2: (('hi, hi!', '¡ji, ji!'),),
    4: ((('La, la, laaa!', 'Iiiiic!', 'Clac, clac!'), ('¡La, la, laaa!', '¡Iiiiic!', '¡Clac, clac!')),),
    5: (('Pase, pase!', '¡Pase, pase!'),),
    7: ((('Uf!', 'Uuuf!'), ('¡Uf!', '¡Uuuf!')),),
    8: ((('Hop!', 'Hooop!'), ('¡Hop!', '¡Hooop!')), ('PLOP!', '¡PLOP!')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt, *(l(*q) for q in SONS.get(k, ())))
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('A semente que medrou ao revés', 'La semilla que creció al revés'),
    rotulo=('<span>A semente</span> <span>que medrou</span> <span>ao <b>revés</b></span>', '<span>La semilla</span> <span>que creció</span> <span>al <b>revés</b></span>'),
    subtitulo=('Un conto para ler xuntos. Mirade ben para abaixo.', 'Un cuento para leer juntos. Mirad bien hacia abajo.'),
    meta=(('A semente que medrou ao revés | Un conto para ler xuntos', 'A semente que medrou ao revés: un conto ilustrado para ler xuntos, con cousas para plantar, regar e tirar. Unha nena, un cangrexo e unha gaivota agardan mirando para arriba, e todo está a pasar debaixo da terra.'),
          ('La semilla que creció al revés | Un cuento para leer juntos', 'La semilla que creció al revés: un cuento ilustrado para leer juntos, con cosas para plantar, regar y tirar. Una niña, un cangrejo y una gaviota esperan mirando hacia arriba, y todo está pasando debajo de la tierra.')),
    compartir=('Portada do conto: unha nena, un cangrexo e unha gaivota miran para o ceo e, debaixo da terra, medra unha cenoria enorme', 'Portada del cuento: una niña, un cangrejo y una gaviota miran al cielo y, debajo de la tierra, crece una zanahoria enorme'),
    cor='#e8853a',
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={}, ruidos_despois={'empuxa': ('Plop!', '¡Plop!')},
    rematada={'apostas': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras)
