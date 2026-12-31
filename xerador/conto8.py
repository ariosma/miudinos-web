"""«O caracol que gañou a carreira»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

O caracol é sempre a mesma función, `caracol`, e mira á dereita. Leva a casa coral ás costas: a fiestra é o medio da espiral.
A liña de saída (`lina`) é a mesma na primeira páxina e un ano despois, que é cando el chega: por iso é tamén a de meta.
Orixe dos personaxes: o chan, no medio dos pés.
"""
from libro import *
from conto2 import brais_lado, can, de_noite, gaivota_voa
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras, zapatilla_p, zz  # despois de libro, que ten outra función `caras`
from conto5 import lonxe

_r = random.Random
_f = iter(range(1, 99999))
LIMON, LIMON_C, LIMON_E = '#e8cf5a', '#f3e291', '#d9bb3c'
HERBA, HERBA_E, HERBA_C = '#9db55a', '#7f9845', '#b9cb7b'
PISTA, PISTA_E, PISTA_C = '#d2ab70', '#b98f55', '#e4c691'
PEL, PEL_E, PEL_C = '#f6dfae', '#dcb97c', '#fff1cf'  # o corpo do caracol
CORAL_C = '#f39a80'
LEB, LEB_E, LEB_C = '#b7a08a', '#937c68', '#d6c5b0'
NOITE_8 = (20, 40, 74)
noite = lambda d, k=.5: de_noite(d, k, NOITE_8)
butt = ' style="stroke-linecap:butt"'
ceo_o = lambda c: R(-1500, -900, 4200, 1700, c)


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k8_{i}">{forma}</clipPath><g clip-path="url(#k8_{i})"{extra}>{dentro}</g>'


def luz(x, y, r, c='#ffdf94', o=.5, cls=''):
    i = next(_f)
    s = f'<radialGradient id="k8_{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{round(o * .42, 3)}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    return s + C(n1(x), n1(y), n1(r), f'url(#k8_{i})', f' class="{cls}"' if cls else '')


def cadros(x, y, w, h, n, m, c=T, fondo=NATA):
    """A tea a cadros das carreiras."""
    a, b = w / n, h / m
    return R(x, y, w, h, fondo) + P(''.join(f'M{n1(x + i * a)} {n1(y + j * b)}h{n1(a)}v{n1(b)}h{n1(-a)}Z' for i in range(n) for j in range(m) if (i + j) % 2 == 0), c)


# ====================== O caracol ======================
def _espiral(cx, cy, r0, r1, a0, voltas, n=30):
    pt = lambda t: (cx + (r0 + (r1 - r0) * t) * math.cos(a0 + voltas * 2 * math.pi * t), cy + (r0 + (r1 - r0) * t) * .93 * math.sin(a0 + voltas * 2 * math.pi * t))
    return 'M' + 'L'.join('{} {}'.format(*map(n1, pt(k / n))) for k in range(n + 1))


def casa(acesa=False, enriba=''):
    """A casa coral: a espiral, a fiestra no medio, a cheminea e o 57 de dorsal. enriba: o que lle foi caendo no tellado."""
    s = G(-66, -170, R(-13, -34, 26, 46, CORAL_E, 3) + R(-18, -42, 36, 12, NATA, 5), rot=-24)
    s += P('M-116-92C-116-150-76-190-24-190S66-152 66-98C66-58 48-30 18-22H-62C-96-30-116-56-116-92Z', CORAL)
    s += P('M66-98C66-58 48-30 18-22H-40C14-44 44-92 28-172 52-156 66-130 66-98Z', CORAL_E, ' opacity=".42"')
    s += liña(_espiral(-26, -106, 36, 82, -.6, 1.34), CORAL_E, 8) + liña('M-98-112C-94-142-76-162-52-171M-40-175h4', CORAL_C, 8)
    s += C(-26, -108, 27, NATA) + C(-26, -108, 20, '#ffdf98' if acesa else '#c4e2de') + ('' if acesa else P('M-42-98-26-126H-14L-34-91Z', '#e1f1ee')) + liña('M-26-128v40M-46-108h40', NATA, 4)
    s += G(-80, -50, R(-21, -15, 42, 30, NATA, 5) + f'<text y="7.5" text-anchor="middle" {FREDOKA} font-size="21" fill="{TEAL_E}">57</text>', rot=13)
    return s + enriba


def cara_k(como='abertos', b='sorriso', dx=3, dy=0, cellas=0, k=1.3, estira=False):
    """estira: o ollo de diante vai á parte, porque se estira."""
    s = C(86, -66, 8, CORAL, ' opacity=".5"') + C(130, -66, 7, CORAL, ' opacity=".5"') + boca(110, -70, b, k, T)
    s += C(84, -168, 24, PEL) + ('' if estira else C(132, -168, 24, PEL))
    if estira:
        return s + C(84, -168, 20, NATA) + C(91, -168, 10, T) + C(87.5, -172, 3, NATA)
    s += ollos(108, -168, 24, 19.5, como, dx, dy, PEL_E, T)
    return s + (''.join(liña(f'M{n1(108 + q * 13)} {n1(-198 - cellas)}L{n1(108 + q * 36)} {n1(-198 + cellas * .6)}', T, 5) for q in (-1, 1)) if cellas is not None else '')


def corpo_k(cara, estira=False):
    s = liña('M94-108Q92-132 85-152' + ('' if estira else 'M116-108Q124-132 131-152'), PEL, 14)
    s += P('M-168 0C-150-4-136-16-112-26-60-44 0-40 36-40 58-44 62-62 66-84 70-108 88-120 106-120 132-120 146-102 144-78 141-44 124-26 132-8 134-3 134 0 130 0Z', PEL)
    s += P('M-168 0C-150-4-136-16-112-26-60-22 20-14 72-16 104-18 116-32 126-46 122-26 126-18 132-8 134-3 134 0 130 0Z', PEL_E, ' opacity=".62"')
    s += liña('M-118-13h24M-66-14h30M-8-11h32M52-9h26', PEL_C, 5, ' opacity=".8"')
    # a cinta de correr
    s += P('M70-100C84-110 126-112 142-96L144-84C126-97 86-97 67-86Z', TEAL) + liña('M70-93C88-104 124-104 143-90', '#7fb0ae', 3) + P('M71-98 46-112 54-96 40-86 68-86Z', TEAL_E)
    return s + g(cara, 'cara-k')


def caracol(cara=None, acesa=False, enriba='', cls='', estira=False):
    """Enteiro. cara: unha `cara_k` ou varias con `caras`."""
    return g(g(corpo_k(cara or cara_k(estira=estira), estira), 'corpo-k') + g(casa(acesa, enriba), 'casa-k'), ('k8 ' + cls).strip())


def flor(e=1, rot=0):
    """A planta que lle naceu no tellado. Orixe: a raíz."""
    s = liña('M0 0C-4-22 4-38 0-62M0-18Q-20-22-28-40M0-26Q18-30 26-46', HERBA_E, 5) + P('M-28-40C-36-28-20-14-2-18-8-32-16-40-28-40Z', HERBA) + P('M26-46C34-32 18-22 0-25 6-40 14-46 26-46Z', HERBA_C)
    s += ''.join(elipse(0, -13, 7.5, 13, NATA, f' transform="translate(0 -70) rotate({a})"') for a in range(0, 360, 45)) + C(0, -70, 9, MOST)
    return G(0, 0, s, e, rot=rot)


FLOR_K = G(-4, -188, flor(), rot=6)


def babas(x0, x1, y, cls=''):
    """O rastro que vai deixando."""
    return g(liña(f'M{x0} {y}H{x1}', '#fffdf0', 9, ' opacity=".75"') + liña(f'M{x0 + 24} {y + 9}H{x1 - 60}', '#fffdf0', 3, ' opacity=".6"'), cls)


# ====================== Os que corren ======================
def dorsal(x, y, n, rot=0):
    return G(x, y, R(-15, -13, 30, 26, NATA, 4) + f'<text y="7" text-anchor="middle" {FREDOKA} font-size="19" fill="{TEAL_E}">{n}</text>', rot=rot)


def lebre_testa(cara, ang=0):
    """Orixe: o centro da cabeza. ang: canto se deitan as orellas."""
    orella = lambda r, c: G(-10, -20, P('M-9 4C-22-24-22-66-6-92 12-72 16-28 9 4Z', c) + P('M-4-6C-12-28-12-56-5-74 5-58 6-28 4-6Z', '#eab39c'), rot=r)
    s = orella(-44 - ang, LEB_E) + orella(-14 - ang, LEB) + elipse(0, 0, 35, 31, LEB) + elipse(20, 11, 19, 14, LEB_C) + C(37, 3, 5.5, CORAL)
    s += P('M-34-9C-24-27 14-34 31-15L33-5C16-22-16-18-34 2Z', MOST) + C(-6, 12, 6.5, CORAL, ' opacity=".5"')
    return s + cara


cara_l = lambda como='abertos', b='sorriso', dx=3, dy=0: ollos(8, -4, 13, 10.5, como, dx, dy, LEB_E, T) + boca(23, 14, b, .85, T)


def lebre(pose='pronta', cara=None):
    cara = cara or cara_l()
    if pose == 'pronta':
        s = C(-70, -34, 14, NATA) + liña('M20-56 34-10H50', LEB_E, 14) + P('M-68-14C-86-54-56-94-14-94 22-96 48-82 52-62 50-40 34-28 8-22L-30-8Z', LEB) + P('M-10-22C20-28 42-42 50-62 54-40 36-22 6-16Z', LEB_C)
        s += elipse(-32, -38, 36, 31, LEB_E, ' opacity=".55"') + liña('M-48-8H2', LEB, 16) + liña('M34-58 50-9H68', LEB, 14)
        return s + dorsal(-2, -66, 1, -6) + G(54, -106, lebre_testa(cara))
    s = C(-84, -72, 14, NATA) + liña('M-48-58-96-30-124-40M44-66 88-44 110-54', LEB_E, 15) + G(-6, -76, elipse(0, 0, 76, 32, LEB) + P('M-60 14C-20 34 40 30 70 8 60 38-30 42-60 14Z', LEB_C), rot=-10)
    s += liña('M-54-54-86-14-116-20M56-74 104-66 124-78', LEB, 15) + dorsal(-10, -80, 1, -12)
    return s + G(74, -110, lebre_testa(cara, 48))


def can_c():
    """O can da mesa, listo para correr. Mira á dereita."""
    return G(0, 0, can(True, False), 1, flip=True) + dorsal(-6, -26, 2, 4)


brais = lambda b='aberta', **k: G(0, 0, brais_lado(boca=b, **k), 1, flip=True)
voa = lambda olla=0: gaivota_voa(False, olla) + dorsal(-26, -16, 3, 6)


def bandeira():
    """Orixe: por onde se colle."""
    return liña('M0 22V-120', MAD_E, 7) + g(corta(P('M0-120C24-132 48-108 88-120V-62C48-50 24-74 0-62Z', '#000'), cadros(0, -134, 88, 88, 6, 6)), 'tea') + C(0, -124, 6, MOST)


def xuiz(xiro=(8, -118), olla=-3):
    """O cangrexo dá a saída enriba da caixa. A bandeira nace baixada; conto8.js súbea."""
    s = caixa(118, 74) + G(0, -72, cangrexo(olla, 'aberta'), .92)
    return s + g(bandeira(), 'bandeira', f' data-xiro="{xiro[0]} {xiro[1]}" style="transform:translate(-55px,-128px) rotate({xiro[1]}deg)"')


def cartel():
    """O da nena: unha espiral. Vai co caracol."""
    return liña('M0 46V0', MAD_E, 7) + G(0, -26, R(-44, -34, 88, 66, NATA, 7) + C(-2, -2, 24, CORAL) + liña(_espiral(-2, -2, 3, 20, 0, 2, 26), NATA, 4), rot=-5)


def fan(e=1, boca_='aberta'):
    """A nena, coas mans arriba e o cartel."""
    mans = G(0, -196, cartel())
    return G(0, 0, G(0, 0, mans) + liña('M-10-40v30M10-40v30', CORAL_E, 15) + P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', T) + corpo(TEAL) + G(0, -116, cabeza(P1, 'mono', CAST, dx=4, boca=boca_)) + brazo(-17, -78, -46, -104, -7, -152, TEAL, P1) + brazo(17, -78, 48, -104, 7, -158, TEAL, P1), e)


volta = lambda d: d.replace('<text y="7"', '<text transform="scale(-1 1)" y="7"')  # os dorsais de quen mira para o outro lado


# ====================== O campo ======================
def herbas(semente, y0, y1, n=40, c=HERBA_E, x0=-420, x1=1620, w=4):
    r = _r(semente)
    pts = [(r.randint(x0, x1), r.randint(y0, y1)) for _ in range(n)]
    return liña(''.join(f'M{x} {y}l-5-13M{x + 4} {y}l1-17M{x + 8} {y}l7-11' for x, y in pts), c, w)


def outeiro(y, c=HERBA, l=HERBA_C):
    d = f'M-1500 {y + 8}C-900 {y - 26}-300 {y + 18} 200 {y}S900 {y - 14} 1250 {y + 6} 2100 {y - 18} 2700 {y}'
    return P(d + 'V900H-1500Z', c) + liña(d, l, 7)


def pista(y0, y1, c=PISTA, e=PISTA_E, l=PISTA_C):
    """O camiño polo que se corre."""
    r = _r(3)
    s = P(f'M-1500 {y0}C-700 {y0 - 8} 200 {y0 + 6} 700 {y0}S2000 {y0 + 6} 2700 {y0}V{y1}C2000 {y1 + 8} 900 {y1 - 6} 300 {y1}S-900 {y1 + 6}-1500 {y1}Z', c) + liña(f'M-1500 {y0}C-700 {y0 - 8} 200 {y0 + 6} 700 {y0}S2000 {y0 + 6} 2700 {y0}', l, 6)
    return s + liña(''.join(f'M{r.randint(-420, 1580)} {r.randint(y0 + 18, y1 - 12)}h{r.randint(12, 40)}' for _ in range(26)), e, 4, ' opacity=".7"')


def margarida(h=90, e=1, rot=0):
    s = liña(f'M0 0Q-6 {-h / 2} 0 {-h}', HERBA_E, 6) + P(f'M-3 {n1(-h * .3)}C-26 {n1(-h * .34)}-34 {n1(-h * .52)}-34 {n1(-h * .6)}-14 {n1(-h * .58)}-4 {n1(-h * .46)}-3 {n1(-h * .3)}Z', HERBA_C)
    return G(0, 0, s + ''.join(elipse(0, -19, 8.5, 16, NATA, f' transform="translate(0 {-h}) rotate({a})"') for a in range(0, 360, 40)) + C(0, -h, 13, MOST) + C(-3, -h - 3, 5, '#f7c65a'), e, rot=rot)


def lina(x0=796, y0=512, x1=622, y1=694, h=250):
    """A liña, pintada no chan, e os dous paus coa pancarta. Devolve o de atrás e o de diante."""
    n, w = 9, 34
    q = lambda k: (x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n)
    s = P(f'M{x0} {y0}h{w}L{x1 + w} {y1}h{-w}Z', NATA)
    for k in range(n):
        (a, b), (c, d) = q(k), q(k + 1)
        m = w / 2 if k % 2 else 0
        s += P(f'M{n1(a + m)} {n1(b)}h{w / 2}L{n1(c + m + w / 2)} {n1(d)}h{-w / 2}Z', T)
    return s + liña(f'M{x0 + 26} {y0 - 4}V{y0 - h}', CORAL_E, 11) + C(x0 + 26, y0 - h - 6, 9, MOST)


def po(puntos, c='#fff6da', o=.95):
    return ''.join(C(x, y, r, c, f' opacity="{o}"') for x, y, r in puntos)


def polvareda(x, y, e=1):
    return G(x, y, po(((0, 0, 24), (-30, 6, 17), (28, 8, 18), (8, -24, 18), (54, 14, 11), (-52, 14, 10), (34, -26, 9))), e)


def arboriña(anos=0):
    """Plantada o día da primeira carreira; un ano despois xa medrou."""
    if not anos:
        return liña('M14 0V-64', MAD, 5) + liña('M0 0V-56M0-30l-12-14M0-40l12-12', MAD_E, 5) + C(0, -64, 13, HERBA_C) + C(-14, -48, 8, HERBA) + liña('M-3-28H16', CORAL, 4)
    return liña('M0 0V-96M0-48l-20-24M0-60l20-22', MAD_E, 9) + C(0, -124, 34, HERBA_C) + C(-26, -96, 23, HERBA) + C(26, -98, 24, HERBA_E) + ''.join(C(x, y, 5, CORAL) for x, y in ((-8, -132), (14, -112), (-28, -98), (28, -100)))


def pedra_c(numero=False):
    """A pedra. Se se mira ben, leva os ollos pechados. Orixe: o centro da base."""
    s = P('M-66 2C-74-34-44-66-4-68 40-70 70-40 66 2Z', '#b3b6aa') + P('M66 2C70-40 40-70 14-67 40-46 44-20 30 2Z', '#8f958b') + liña('M-28-28q8 6 16 0M8-28q8 6 16 0', '#6e756d', 4) + liña('M-8-12h12', '#6e756d', 4)
    s += P('M-52-40C-44-58-24-68-4-68 8-68 12-60 2-57-12-58-16-50-28-52-36-50-42-42-52-40Z', HERBA) + C(-44, -14, 5, '#d2d4c8') + C(40, -40, 4, '#a7aca0')
    return s + (dorsal(-34, -2, 4, -4) if numero else '')


# ---------- 0. Portada ----------
def l0(alt):
    s = ceo_o(LIMON) + C(640, 372, 232, LIMON_C) + C(640, 372, 180, '#f8edb6')
    s += nube(262, 176, .9, LIMON_C) + nube(1086, 170, 1.1, LIMON_C)
    s += P('M-1500 560C-800 470-200 530 200 528S900 470 1250 516 2100 480 2700 520V800H-1500Z', '#c3c65f')
    # os demais xa van alá arriba
    s += G(884, 506, liña('M-104 4h34M-94-14h22', NATA, 5) + G(-24, 0, lebre('salta'), .3) + G(32, -3, can_c(), .3) + G(44, -66, voa(), .26) + polvareda(-70, 0, .32))
    s += outeiro(594) + pista(626, 720) + herbas(5, 606, 622, 40)
    s += G(226, 640, margarida(112, .9, -6)) + G(986, 664, margarida(150, 1, 5)) + G(1050, 676, margarida(96, .9, 10))
    s += babas(-1500, 420, 668)
    s += G(566, 672, g(caracol(cara_k('abertos', 'sorriso', dx=5, dy=-2, cellas=-1.5)), 'protagonista'), 1.62)
    return lamina(s, alt, (300, 236, 520, 464), (276, 190, 660, 510))


# ---------- 1. A saída ----------
def l1(alt, l):
    s = ceo_o('#f6e6a2') + C(420, 236, 50, '#fdf4cd') + nube(560, 176, .85) + nube(1090, 200, 1) + lonxe(424, '#a9d2c6', '#cfcf8c', '#bcc277', onda='#cfe7dc')
    s += outeiro(462) + pista(490, 712) + herbas(6, 474, 484, 44)
    s += G(1010, 486, arboriña(0)) + G(322, 496, fan(.86)) + lina()
    s += G(886, 560, xuiz())
    # os corredores: agardan na liña e, co xa, marchan
    fóra = 2900
    s += actor('brais', ((676, 552, 0, 1), (fóra, 552, 0, 1)), g(brais(), 'corredor'))
    s += actor('lebre', ((528, 562, 0, 1), (fóra, 562, 0, 1)), g(g(lebre('pronta', cara_l('forza', 'dentes')), 'pousa') + g(lebre('salta', cara_l('forza', 'dentes')), 'voando'), 'corredor'))
    s += actor('gaivota', ((672, 330, 0, .8), (fóra, 250, -4, .8)), g(voa(), 'corredor v'))
    s += actor('can', ((570, 688, 0, 1.02), (fóra, 688, 0, 1.02)), g(can_c(), 'corredor'))
    s += g(polvareda(716, 540, 1.05) + polvareda(812, 562, .8) + polvareda(650, 612, 1.1) + polvareda(884, 640, .9) + polvareda(768, 660, 1.2), 'despois nube-po')
    s += G(388, 690, caracol(caras('caracol', cara_k('abertos', 'sorriso', dx=5), cara_k('pratos', 'o', dx=6, cellas=6))), .98)
    s += g(ruido(560, 300, l('XA!', '¡YA!'), 118, '#d9543a', -5).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="18" stroke-linejoin="round" '), 'despois berro')
    return lamina(s, alt, (236, 176, 716, 524))


# ---------- 2. Con que pé ----------
def deportiva(longa=1):
    """Unha zapatilla de correr. longa: a do caracol, que ten un só pé."""
    k = 74 * (longa - 1)
    s = P(f'M-44-6C-50-26-46-50-38-54L-10-52C0-40 {n1(18 + k)}-34 {n1(38 + k)}-26 {n1(50 + k)}-20 {n1(52 + k)}-10 {n1(50 + k)}-4Z', CORAL) + P('M-44-6C-50-26-46-50-38-54L-26-53C-34-36-32-18-28-6Z', CORAL_E)
    s += liña(''.join(f'M{n1(-4 + j * 14)} -44l8 12' for j in range(3 if longa == 1 else 9)) if longa == 1 else ''.join(f'M{n1(2 + j * 13)} {n1(-42 + j)}l7 12' for j in range(9)), NATA, 4)
    return s + R(-50, -9, n1(104 + k), 12, NATA, 6) + liña(f'M-44 5H{n1(48 + k)}', T, 4)


def l2(alt):
    s = ceo_o('#eef0bd') + nube(210, 214, .9, '#fbfbe4') + nube(1120, 180, 1, '#fbfbe4') + lonxe(486, '#b9d8c4', '#cfd394', '#bcc67c', False, '#d6e9d8')
    s += outeiro(532) + pista(566, 720) + herbas(8, 546, 560, 44)
    s += g(polvareda(1010, 560, .8) + polvareda(1090, 548, .55) + polvareda(930, 578, .5), 'nube-po')
    # a pluma que perdeu a gaivota coa présa
    s += G(868, 668, P('M-34 6C-22-14 12-18 36-8 22 8-10 14-34 6Z', NATA) + P('M36-8C28-16 14-18 4-16L14-2Z', T) + liña('M-46 10Q-6-2 24-6', PLUMA, 3), rot=-8)
    s += G(262, 610, margarida(80, .9, -8))
    face = caras('caracol', cara_k('medio', 'recta', dx=4, dy=-3, cellas=4), cara_k('abertos', 'recta', dx=-7, dy=2, cellas=-4), cara_k('abertos', 'ondas', dx=8, dy=2, cellas=6), cara_k('felices', 'aberta', cellas=None, k=1.6))
    s += G(478, 676, caracol(face, cls='pensa'), 1.34)
    globo_ = C(700, 392, 9, NATA) + C(722, 366, 14, NATA) + P('M640 336C602 332 600 286 636 276 634 236 684 214 716 234 742 198 806 200 822 236 866 226 900 262 880 298 890 330 852 352 822 338 796 362 746 362 724 342 696 358 654 356 640 336Z', NATA)
    signo = lambda x, y, d, c, q: G(x, y, f'<text text-anchor="middle" {FREDOKA} font-size="56" fill="{c}">{d}</text>', rot=q)
    s += g(globo_, 'globo-p') + g(signo(746, 306, '…', '#2f7479', 0), 'b0') + g(G(742, 312, deportiva(), 1.12, flip=True) + signo(834, 314, '?', '#2f7479', 8), 'b1') + g(G(728, 312, deportiva(), 1.12) + signo(834, 314, '?', '#2f7479', 8), 'b2') + g(G(700, 316, deportiva(1.9), 1.1), 'b3')
    return lamina(s, alt, (282, 186, 620, 514))


# ---------- 3. A toda velocidade ----------
CAMIÑO_3 = (364, 660)


def galleta_h():
    return C(0, -11, 12, MAD) + C(-4, -14, 2, CART_F) + C(4, -9, 2, CART_F) + C(3, -17, 2, CART_F)


def formiga(flip=False, enriba='', saúda=False):
    """Mira á esquerda. Orixe: o chan."""
    s = liña('M-6-22-20-2M2-22 0 0M10-22 24-2' + ('M-18-30-34-46' if saúda else ''), '#6b3b2e', 4) + elipse(24, -28, 19, 13, '#8e4a37') + elipse(0, -26, 10, 8, '#7a4031') + C(-20, -36, 14, '#8e4a37') + liña('M-26-48q-3-12-14-14M-16-49q2-12-6-20', '#6b3b2e', 3)
    return G(0, 0, s + C(-26, -38, 5, NATA) + C(-15, -38, 5, NATA) + C(-27, -38, 2.7, T) + C(-16, -38, 2.7, T) + liña('M-25-29q4 3 8 0', NATA, 2) + enriba, flip=flip)


def l3(alt):
    s = ceo_o('#f7e08c') + g(ceo_o('#f6bf8a'), 'tardiña') + g(C(0, 0, 58, '#fff3bd') + C(0, 0, 44, '#fdfbe6'), 'sol-3', ' data-sol="330 270 838 372" style="transform:translate(838px,372px)"')
    s += nube(560, 214, .9, '#fdf3cf') + nube(1080, 180, 1, '#fdf3cf') + lonxe(468, '#a9d0c2', '#d0cc84', '#bcc070', onda='#cde4d6')
    s += outeiro(520) + pista(566, 722) + herbas(11, 538, 560, 44)
    s += G(596, 604, margarida(214, 1.12, 3)) + G(1010, 590, margarida(120, .9, -5)) + G(172, 590, margarida(104, .9, 6))
    x0, x1 = CAMIÑO_3
    s += g(babas(-1500, 0, 668), 'baba-3', f' style="transform:translateX({x1 - 118}px)"')
    s += g(liña('M-232-118h-58M-206-76h-84M-222-34h-44', NATA, 8), 'raias-3', f' style="transform:translate({x1}px,672px)"')
    s += f'<g class="vai-3" data-vai="{x0} {x1} 672" style="transform:translate({x1}px,672px)">' + G(0, 0, caracol(caras('caracol', cara_k('forza', 'dentes', cellas=-6), cara_k('felices', 'aberta', cellas=None, k=1.6))), 1.12) + '</g>'
    s += G(862, 692, g(formiga(enriba=G(4, -34, galleta_h(), 1.3)), 'formiga-3'), 1)
    return lamina(s, alt, (212, 200, 700, 500))


# ---------- 4. Bo día ----------
def l4(alt):
    s = ceo_o('#dfe9b6') + nube(330, 214, .8, '#f4f7dc') + nube(1000, 180, 1, '#f4f7dc')
    s += P('M-1500 470C-700 380-200 452 260 424S960 356 1300 408 2200 380 2700 420V900H-1500Z', '#c5d38c')
    # os outros, xa case fóra do mapa
    s += G(470, 404, polvareda(-34, -2, .34) + G(8, -1, lebre('salta'), .26) + G(56, -3, can_c(), .26) + G(98, -1, brais(), .26) + G(128, -44, voa(), .2))
    s += outeiro(520) + herbas(13, 536, 690, 70, HERBA_E) + P('M-1500 610C-600 596 200 640 620 622S1700 604 2700 622V690C1700 676 900 700 500 690S-800 676-1500 690Z', PISTA) + G(228, 590, margarida(90, .9, -6))
    s += babas(-1500, 270, 662)
    s += G(372, 668, caracol(caras('caracol', cara_k('abertos', 'sorriso', dx=6), cara_k('felices', 'aberta', cellas=None, k=1.6)), cls='saúda-k'), 1.08)
    maquina = lambda k, d: f'<g class="maquina q{k}" data-maquina="{k}">{d}</g>'
    # as formigas, nunha folla que lles fai de ponte
    folla_ = P('M560 366C640 318 780 316 884 368 790 398 650 404 560 366Z', HERBA_E) + liña('M582 366Q720 346 868 368', HERBA_C, 5) + liña('M884 368C930 420 936 520 926 600', HERBA_E, 9)
    s += maquina(1, folla_ + G(640, 362, g(g(formiga(), 'antes-1') + g(formiga(saúda=True), 'despois-1'), 'bota-1'), 1.35) + G(730, 356, g(formiga(enriba=G(4, -34, galleta_h(), 1.2)), 'bota-1 f2'), 1.1) + G(810, 362, g(formiga(), 'bota-1 f3'), 1.05))
    # a toupa
    t_ = P('M-46 20V-44C-46-84-26-100 0-100S46-84 46-44V20Z', '#555b60') + P('M46 20V-44C46-84 26-100 8-100 26-80 28-20 20 20Z', '#41474d') + elipse(-10, -52, 22, 16, '#f0a08a') + C(-14, -60, 7, '#c65a3f') + liña('M-17-38q8 6 16 0', '#8e3b2a', 3)
    t_ += ollos(-10, -78, 14, 8, 'abertos', -2, 0, '#555b60', T)
    man = lambda x, r: G(x, -12, elipse(0, 0, 11, 15, '#f0a08a') + liña('M-6-8v-8M0-10v-9M6-8v-8', '#f0a08a', 5), rot=r)
    monte_ = P('M-84 6C-74-22-46-36 0-36S74-22 84 6Q0 22-84 6Z', '#8a5c3b') + P('M10-36C48-34 76-20 84 6Q50 14 20 14 46-8 10-36Z', '#6f4629') + ''.join(C(x, y, q, '#a9744c') for x, y, q in ((-40, -14, 5), (-12, -22, 4), (22, -8, 5), (-56, 0, 4), (48, -4, 4)))
    s += maquina(2, G(668, 566, corta(P('M-90-160H90V-14Q0 8-90-14Z', '#000'), g(t_ + g(man(-58, -24), 'man-t') + man(56, 20), 'toupa-4')) + monte_, 1.05))
    s += maquina(3, G(806, 690, g(pedra_c(), 'pedra-4'), 1.2))
    return lamina(s, alt, (222, 236, 690, 464))


# ---------- 5. A casa ás costas ----------
def l5(alt):
    r = _r(8)
    s = ceo_o('#1b3560') + liña(''.join(f'M{r.randint(-420, 1600)} {r.randint(-60, 400)}h0' for _ in range(130)), '#dfe9f2', 2.8, ' opacity=".75"') + ''.join(astro(r.randint(-300, 1500), r.randint(20, 330), r.randint(5, 9)) for _ in range(15))
    s += luz(846, 262, 190, '#fdf0cf', .34) + C(846, 262, 44, '#fdf0cf') + C(832, 250, 8, '#efdcae') + C(858, 274, 11, '#efdcae')
    vila = noite(lonxe(478, onda='#8fb0c4'), .62)
    s += vila + liña(''.join(f'M{x} {y}h0' for x, y in ((-308, 462), (-232, 456), (-158, 464), (-80, 458), (-4, 460), (74, 464), (150, 458), (226, 462), (264, 456), (110, 470), (188, 472))), '#ffd98a', 8)
    s += noite(outeiro(530), .56)
    # o tobo da lebre, coa luz acesa
    s += P('M884 566a42 46 0 0 1 84 0Z', '#ffd98a') + P('M904 566C902 548 912 538 920 536L914 512 926 534H932L944 514 938 538C946 542 950 552 948 566Z', noite(LEB_E, .35)) + noite(liña('M878 567a48 52 0 0 1 96 0', HERBA_C, 7), .5)
    s += noite(pista(586, 724) + herbas(9, 562, 580, 44), .56) + noite(G(262, 604, margarida(120, 1, -7)) + G(1030, 620, margarida(150, 1, 6)), .5)
    x, y, e = 560, 668, 1.5
    s += luz(x - 26 * e, y - 108 * e, 220, '#ffcf86', .5, 'despois tarde fulgor')
    oscuro = noite(corpo_k(cara_k('medio', 'O', dx=4, dy=0, k=1.5)), .2)
    s += noite(babas(-1500, 330, 664), .4)
    s += G(x, y, g(g(oscuro, 'corpo-n'), 'antes tarde') + g(g(noite(casa(), .24), 'antes tarde') + g(noite(casa(), .2).replace(noite('#c4e2de', .2), '#ffdf98').replace(noite('#e1f1ee', .2), '#fff0c4').replace(noite(NATA, .2), '#f7edd2'), 'despois tarde'), 'casa-n'), e)
    # unha zapatilla soa, que ten un só pé
    s += g(noite(G(724, 676, zapatilla_p(), 1.9), .16), 'despois tarde')
    s += g(G(478, 336, po(((0, 0, 9), (10, -22, 13), (0, -50, 17)), '#c9d6e6', .5)), 'despois tarde fume-n') + g(zz(586, 330, .86, '#fff1c9'), 'despois tarde')
    return lamina(s, alt, (300, 176, 630, 524))


# ---------- 6. As estacións ----------
SOL_6 = (600, 470, 300, 262)
EST = ('#f6e48e', '#f4c79a', '#d3e3e8', '#d9ecc6')


def l6(alt):
    x, y, rx, ry = SOL_6
    est = lambda k, d, c='': g(d, f'est e{k}' + (f' {c}' if c else ''))
    s = ''.join(est(k, ceo_o(c)) for k, c in enumerate(EST))
    s += f'<g class="sol-6" data-arco="{x} {y} {rx} {ry}" style="transform:translate({n1(x + rx * math.cos(math.pi * .66))}px,{n1(y - ry * math.sin(math.pi * .66))}px)">' + P('M' + 'L'.join(f'{n1((74 if i % 2 else 60) * math.cos(i * math.pi / 14))} {n1((74 if i % 2 else 60) * math.sin(i * math.pi / 14))}' for i in range(28)) + 'Z', '#f7c65a') + C(0, 0, 53, '#fbd87c') + '</g>'
    s += lonxe(488, '#a5cdc9', '#c8ca86', '#b6bf74', onda='#c9e2dc')
    s += outeiro(530) + pista(588, 722) + herbas(12, 548, 584, 44)
    s += est(2, outeiro(530, '#eef4f3', '#ffffff') + P('M-1500 590C-700 582 200 596 700 590S2000 596 2700 590V900H-1500Z', '#dfeaec') + liña('M200 640h40M420 690h30M760 640h44M880 686h30M640 700h26', '#c3d5da', 4))
    # a árbore, coas catro roupas
    pao = liña('M0 0C-4-60 2-110 0-176M0-86Q-34-104-48-146M0-104Q34-120 50-160M0-140Q-14-170-22-196', '#8a5a3c', 17)
    copa = lambda a, b, c: C(-46, -168, 48, a) + C(48, -176, 50, b) + C(0, -214, 56, a) + C(-4, -160, 40, c)
    s += G(868, 566, pao + est(0, copa(HERBA, HERBA_E, HERBA_C)) + est(1, copa('#e0893f', '#c86a35', '#e9ae3a')) + est(2, liña('M-50-154Q-46-140-34-120M44-166Q42-146 24-126M-26-204-16-178', '#ffffff', 8)) + est(3, copa(HERBA_C, HERBA, '#c9d88f') + ''.join(C(a, b, 7, '#f7cdb8') for a, b in ((-64, -180), (-34, -150), (-20, -210), (14, -236), (30, -190), (62, -160), (70, -196), (-6, -178), (20, -152)))), 1.04)
    fo = lambda a, b, q, c: G(a, b, P('M-16 0C-8-12 8-12 16 0 8 12-8 12-16 0Z', c) + liña('M-20 0H8', '#a9562c', 2.5), rot=q)
    s += est(1, ''.join(fo(a, b, q, c) for a, b, q, c in ((790, 604, 20, '#e0893f'), (842, 634, -30, '#e9ae3a'), (912, 612, 40, '#c86a35'), (330, 622, -20, '#e0893f'), (744, 690, 10, '#c86a35'), (890, 690, -12, '#e0893f'))) + g(fo(560, 250, 30, '#e0893f') + fo(420, 312, -40, '#e9ae3a') + fo(676, 336, 60, '#c86a35') + fo(742, 236, 10, '#e9ae3a'), 'voan'))
    s += est(2, g(liña(''.join(f'M{_r(k).randint(-300, 1500)} {_r(k + 99).randint(-160, 520)}h0' for k in range(110)), '#ffffff', 11), 'neva'))
    s += babas(-1500, 400, 668)
    follas = fo(-60, -196, -28, '#e0893f') + fo(-20, -198, 12, '#e9ae3a') + fo(20, -188, 30, '#c86a35') + fo(-38, -210, 4, '#c86a35') + fo(46, -164, 58, '#e0893f')
    neve = P('M-110-128C-108-166-72-206-24-206 24-206 58-172 64-134 54-120 46-134 36-140 26-126 14-134 6-146-6-130-20-134-28-146-40-132-54-136-62-144-74-126-88-124-94-132-100-122-108-120-110-128Z', '#ffffff') + P('M64-134C58-172 24-206-8-205 24-190 40-166 36-140 46-134 54-120 64-134Z', '#d3e3e8') + G(-66, -170, P('M-20-42C-20-58 20-58 20-42Q0-34-20-42Z', '#ffffff'), rot=-24)
    bufanda = P('M68-60C84-46 118-44 138-56L136-38C116-28 84-30 66-42Z', MOST) + P('M76-46 60 2 80 6 94-40Z', MOST_E) + liña('M66-12 86-7', NATA, 4)
    face = caras('caracol', cara_k('abertos', 'sorriso', dx=4, dy=-3), cara_k('abertos', 'o', dx=-4, dy=-7, cellas=5), cara_k('forza', 'ondas', cellas=None), cara_k('felices', 'aberta', cellas=None, k=1.6))
    s += f'<g class="vai-6">' + G(520, 672, caracol(face, enriba=est(1, follas, 'cae-6') + est(2, neve, 'cae-6') + est(3, FLOR_K, 'nace-6')) + est(2, bufanda), 1.24) + '</g>'
    return lamina(s, alt, (290, 172, 660, 528))


# ---------- 7. Un ano despois ----------
CAR_7, OLLO_7 = (384, 690, .98), (132, -168, 416, -128)  # onde está; de onde a onde vai o ollo, visto desde el


def tallo_d(x, y):
    return f'M116-108Q{n1(116 + (x - 116) * .4)} {n1(-108 + (y + 108) * .5 - 26 - (x - 132) * .1)} {n1(x)} {n1(y)}'


def ollo_estira():
    x, y = OLLO_7[2:]
    s = f'<path class="tallo-7" data-ollo="{" ".join(map(str, OLLO_7))}" d="{tallo_d(x, y)}" fill="none" stroke="{PEL}" stroke-width="14"/>'
    return s + f'<g class="ollo-7" style="transform:translate({x}px,{y}px)">' + C(0, 0, 24, PEL) + C(0, 0, 20, NATA) + C(6, 0, 10, T) + C(2.6, -4, 3, NATA) + '</g>'


def l7(alt, l):
    s = ceo_o('#f6e6a2') + C(420, 236, 50, '#fdf4cd') + nube(520, 190, .85) + nube(1060, 180, 1) + lonxe(424, '#a9d2c6', '#cfcf8c', '#bcc277', onda='#cfe7dc')
    s += outeiro(462) + pista(490, 712) + herbas(6, 474, 484, 44)
    s += G(1010, 486, arboriña(1), 1.15) + G(312, 498, fan(.98)) + lina()
    s += G(886, 560, g(xuiz(), 'xuiz-7'))
    s += actor('brais', ((662, 552, 0, 1), (680, 550, -3, 1)), g(brais(), 'corredor'))
    s += actor('lebre', ((528, 562, 0, 1), (540, 554, -5, 1)), g(lebre('pronta', caras('lebre', cara_l('forza', 'dentes'), cara_l('pratos', 'O', dx=2, dy=3))), 'corredor'))
    s += actor('gaivota', ((640, 322, 0, .8), (668, 310, -4, .8)), g(voa(), 'corredor v'))
    s += actor('can', ((566, 690, 0, .96), (572, 686, -4, .96)), g(can_c(), 'corredor')) + babas(-1500, 230, 686)
    x, y, e = CAR_7
    face = caras('caracol', cara_k('abertos', 'ondas', estira=True), cara_k('abertos', 'aberta', estira=True, k=1.6))
    s += G(x, y, caracol(face, enriba=FLOR_K, estira=True), e)
    s += G(1096, 636, pedra_c(True), .8)
    s += f'<g data-estira="{x} {y} {e}">' + G(x, y, ollo_estira(), e) + '</g>'
    s += g(ruido(862, 336, l('XA!', '¡YA!'), 84, '#d9543a', -5).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="17" stroke-linejoin="round" '), 'despois berro')
    return lamina(s, alt, (236, 176, 716, 524))


# ---------- 8. A foto ----------
def l8(alt):
    s = ceo_o('#f3b99c') + ''.join(P(f'M600 420L{n1(600 + 1900 * math.cos(math.radians(a)))} {n1(420 + 1900 * math.sin(math.radians(a)))} {n1(600 + 1900 * math.cos(math.radians(a + 9)))} {n1(420 + 1900 * math.sin(math.radians(a + 9)))}Z', '#f7c9ae') for a in range(0, 360, 18))
    # a foto: 560 x 372, coa liña de meta no sitio
    w, h = 560, 366
    d = R(0, 0, w, h, '#f6e6a2') + R(0, 168, w, 60, '#a9d2c6') + P(f'M0 206C160 186 380 212 {w} 196V{h}H0Z', HERBA) + P(f'M0 236C160 230 380 242 {w} 236V{h}H0Z', PISTA)
    d += cadros(438, 0, 26, h, 2, 28) + G(120, 296, brais(), .92) + G(330, 312, lebre('salta', cara_l('forza', 'dentes')), .9) + G(300, 104, voa(), .66) + G(196, 336, can_c(), .92)
    # algo moi longo que vén de atrás
    ollo = C(0, 0, 27, PEL) + C(0, 0, 22, NATA) + C(7, 0, 11, T) + C(3, -4, 3.4, NATA)
    d += liña('M-20 304C80 376 200 334 300 350S420 334 492 296', '#a87d45', 17) + liña('M-20 300C80 372 200 330 300 346S420 330 492 292', PEL, 15) + G(494, 290, ollo) + liña('M480 256 512 254', T, 5)
    veo = lambda k, x, a: g(R(x, 0, a, h, '#3f6b72') + liña(f'M{x + 30} {h - 60}l60-90M{x + 60} {h - 40}l70-104', '#4f7d83', 8), f'veo v-{k}')
    d += veo(1, 0, 218) + veo(2, 217, 196) + veo(3, 412, 148)
    marco = R(-24, -24, w + 48, h + 92, NATA, 8) + R(w + 10, -20, 12, h + 84, '#ecdfc0', 5) + corta(R(0, 0, w, h, '#000'), d) + R(0, 0, w, h, 'none', 0, f' stroke="{T}" stroke-opacity=".18" stroke-width="3"')
    marco += g(liña(f'M70 {h + 34}q14-16 28 0t28 0 28 0 28 0', CORAL, 5), '') + G(430, h + 38, C(0, 0, 17, CORAL) + liña(_espiral(0, 0, 2, 14, 0, 2, 22), NATA, 3), cls='')
    s += G(330, 194, g(marco, 'foto-8'), 1, rot=-2)
    s += G(388, 716, cangrexo(4, 'aberta'), 1.05) + G(884, 662, lebre_testa(caras('lebre', cara_l('abertos', 'recta', dx=-4, dy=-5), cara_l('pratos', 'O', dx=-3, dy=-4))), 1.15, flip=True) + G(274, 736, G(0, 0, can(False, False), 1.2, flip=True))
    return lamina(s, alt, (284, 152, 640, 548))


# ---------- 9. O podio ----------
PAREDE_9, ALTO_9, TOPE_9 = 490, 212, 676


def copa_9():
    return liña('M-34-92C-66-92-64-50-26-50M34-92C66-92 64-50 26-50', MOST_E, 8) + P('M-38-104H38C38-62 26-40 8-34V-16H-8V-34C-26-40-38-62-38-104Z', MOST) + P('M38-104C38-62 26-40 8-34V-16H0V-36C16-46 20-72 20-104Z', MOST_E, ' opacity=".6"') + R(-26, -18, 52, 18, MAD_E, 4) + C(-4, -78, 15, NATA) + liña(_espiral(-4, -78, 2, 11, 0, 2, 20), CORAL, 3) + R(-42, -108, 84, 9, '#f7c65a', 4)


def l9(alt, l):
    s = ceo_o('#f8dc97') + g(ceo_o('#f2ae83'), 'cae-n n1') + g(ceo_o('#5d6590') + ''.join(astro(a, b, q) for a, b, q in ((330, 214, 7), (462, 262, 5), (760, 190, 8), (860, 260, 5), (210, 170, 6), (1010, 210, 7), (1120, 300, 5), (90, 280, 6))), 'cae-n n2')
    s += g(C(0, 0, 50, '#fff0c0'), 'sol-9') + lonxe(478, '#9dbfc4', '#b9bb80', '#a5ae70', onda='#c4dcda')
    s += outeiro(540) + herbas(14, 556, 690, 60) + g(R(-1500, 380, 4200, 420, '#2c3a78', 0, ' opacity=".34"'), 'cae-n n2') + grilanda(-120, 420, 184, 22, 11) + grilanda(420, 900, 184, 20, 10) + grilanda(900, 1440, 184, 22, 11)
    # o podio: unha torre de caixóns
    x, a, y = PAREDE_9, ALTO_9, TOPE_9
    w = 330
    s += R(x, y - a, w, a, MAD, 6) + P(f'M{x + w - 44} {y - a}H{x + w}V{y}H{x + w - 44}Z', MAD_E, ' opacity=".55"') + liña(''.join(f'M{x + 6} {y - a + 71 * k}H{x + w - 6}' for k in (1, 2)), MAD_E, 5) + R(x - 12, y - a - 14, w + 24, 22, NATA, 8)
    s += C(x + 160, y - 106, 58, NATA) + f'<text x="{x + 160}" y="{y - 76}" text-anchor="middle" {FREDOKA} font-size="86" fill="{CORAL}">1</text>'
    # quen anima
    s += G(908, 660, brais(xiro=-4), .98, flip=True) + G(872, 690, g(volta(lebre('pronta', caras('lebre', cara_l('abertos', 'aberta', dy=-6), cara_l('medio', 'O', dy=-3)))), 'troula-l'), .8, flip=True) + G(280, 556, g(fan(.92), 'troula-n'))
    s += G(1006, 640, pedra_c(True), .9) + G(404, 690, g(g(can_c(), 'can-9')), .86) + G(888, 340, g(volta(voa(-6)), 'voa-9'), .6, flip=True)
    s += G(x + 272, y - a - 14, copa_9(), 1)
    e = .86
    poses = ((322, 676, 0, e), (x - 12, 606, -90, e), (x - 14, 530, -90, e), (x + 96, y - a - 14, 0, e))
    face = caras('caracol', cara_k('abertos', 'sorriso', dy=-5), cara_k('forza', 'dentes', cellas=-6), cara_k('medio', 'recta', dx=4), cara_k('felices', 'aberta', cellas=None, k=1.6))
    s += actor('caracol', poses, caracol(face, enriba=FLOR_K))
    v = lambda k, a_, b, t_, w_, q, c='#d9543a': letras(k, a_, b, t_, w_, c, q, '#fffaec')
    s += v('1', 640, 330, l('VEÑA!', '¡VENGA!'), 66, -6) + v('2', 640, 330, l('VEÑA, VEÑA!', '¡VENGA, VENGA!'), 56, 5) + v('3', 790, 292, l('BRAVO!', '¡BRAVO!'), 72, -4)
    return lamina(s, alt, (236, 170, 700, 530))


# ---------- 10. A última carreira ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-dasharray="15 12" fill="none"'
    d = '<path d="M-176 0V-196M176 0V-196M-194-196V-262H194V-196Z' + ''.join(f'M{-194 + 48.5 * k} -262V-196' for k in range(1, 8)) + 'M-194-229H194"' + traz + '/>' + f'<path d="M-140 34H140M-110 58H170"{traz}/>'
    oco = f'<svg class="debuxo" data-accion="386 316 428 350" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 596, d, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, q: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{q}</g></svg>'
    ca = G(50, 262, caracol(cara_k('abertos', 'sorriso', dx=6, dy=0, cellas=4), enriba=FLOR_K), 1.12)
    le = G(112, 208, volta(lebre('pronta', cara_l('abertos', 'sorriso', dx=3, dy=-2))), 1.05, flip=True)
    br = G(134, 214, brais('sorriso'), 1.1, flip=True)
    ga = G(76, 60, testa().replace(NATA, '#d5e0dc'), 1.5, rot=28)  # algo máis escura, que o papel é case branco
    cn = G(100, 172, can(False, False), 1.22, flip=True)
    pe = G(74, 90, pedra_c(True), 1)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-caracol", 226, 270, ca)}{beira("b-brais", 190, 226, br)}{beira("b-gaivota", 180, 124, ga)}{beira("b-lebre", 190, 216, le)}{beira("b-can", 180, 150, cn)}{beira("b-pedra", 150, 92, pe)}</div>'


# ====================== Miniaturas ======================
def mini():
    """O caracol en pequeno, para acompañar a ligazón da portada."""
    s = liña('M90-104Q88-130 82-150M118-104Q126-130 134-150', PEL_E, 17) + P('M-168 0C-130-10-110-36-60-42H36C58-44 62-62 66-84 70-108 88-120 106-120 132-120 146-102 144-78 141-44 124-26 134 0Z', PEL_E)
    s += C(82, -162, 25, NATA) + C(136, -162, 25, NATA) + C(88, -162, 12, T) + C(142, -162, 12, T) + C(-26, -108, 88, CORAL) + liña(_espiral(-26, -108, 8, 66, -.6, 1.8, 26), NATA, 13)
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(24, 38, g(s, "curiosa"), .15), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: o caracol, que xa case chega."""
    s = R(0, 0, 200, 259, LIMON) + C(104, 116, 74, LIMON_C) + R(0, 206, 200, 53, HERBA) + R(0, 206, 200, 5, HERBA_C) + R(0, 222, 200, 37, PISTA)
    return s + G(98, 240, caracol(cara_k('abertos', 'sorriso', dx=5, cellas=-5)), .56)


def marcador():
    """O progreso: un caracoliño, que deixa rastro."""
    d = liña('M10-8Q10-13 9-15M13-8Q14-13 15.5-15', PEL_E, 2) + P('M-17 0C-12-1-10-4-5-4.5H4C7-5 7-10 11-10.500S16-8 15.500-5 14-2 15 0Z'.replace('.500', '.5'), PEL_E) + C(-2.5, -10.5, 8.5, CORAL) + liña(_espiral(-2.5, -10.5, .8, 5.6, -.6, 1.6, 16), NATA, 1.5) + C(9, -16.5, 2.2, T) + C(15.8, -16.5, 2.2, T)
    return f'<svg class="caracoliño" viewBox="-20 -21 40 22" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Un caracol cunha casa coral e unha cinta de correr avanza moi decidido por un camiño. Ao lonxe, unha lebre, un can e unha gaivota xa van subindo o monte', 'Un caracol con una casa coral y una cinta de correr avanza muy decidido por un camino. A lo lejos, una liebre, un perro y una gaviota ya van subiendo el monte'), (), (), ()),
    ('saida', 1, ('A liña de saída dunha carreira. Agardan unha lebre, un can, un neno en cadeira de rodas, unha gaivota que xa se adianta voando e un caracol. O cangrexo ten a bandeira, enriba dunha caixa', 'La línea de salida de una carrera. Esperan una liebre, un perro, un niño en silla de ruedas, una gaviota que ya se adelanta volando y un caracol. El cangrejo tiene la bandera, encima de una caja'),
     ('Na liña de saída estaban todos. O caracol tamén.', 'En la línea de salida estaban todos. El caracol también.'), ('Baixa a bandeira', 'Baja la bandera'),
     ('Xa! Quedou o po. E o caracol.', '¡Ya! Quedó el polvo. Y el caracol.')),
    ('pensa', 3, ('O caracol, só no camiño, pensa mirando para arriba. No seu pensamento aparecen unha zapatilla para un lado e outra para o outro', 'El caracol, solo en el camino, piensa mirando hacia arriba. En su pensamiento aparecen una zapatilla hacia un lado y otra hacia el otro'),
     ('O caracol aínda estaba a pensar con que pé empezar.', 'El caracol aún estaba pensando con qué pie empezar.'), ('Axúdalle a escoller', 'Ayúdale a elegir'),
     ('Só tiña un. Pero quería acertar.', 'Solo tenía uno. Pero quería acertar.')),
    ('arranca', 1, ('O caracol avanza cos ollos apertados e raias de velocidade detrás. Diante ten unha margarida e, máis alá, unha formiga cunha galleta', 'El caracol avanza con los ojos apretados y rayas de velocidad detrás. Delante tiene una margarita y, más allá, una hormiga con una galleta'),
     ('E arrancou. Ía a toda velocidade.', 'Y arrancó. Iba a toda velocidad.'), ('Vai con el', 'Ve con él'),
     ('Á hora da merenda xa pasara unha margarida.', 'A la hora de la merienda ya había pasado una margarita.')),
    ('sauda', 3, ('O caracol atopa tres formigas enriba dunha folla, un monte de terra que se move e unha pedra. Moi lonxe, os outros seguen correndo', 'El caracol encuentra tres hormigas encima de una hoja, un montón de tierra que se mueve y una piedra. Muy lejos, los otros siguen corriendo'),
     ('Polo camiño saudaba a todo o mundo.', 'Por el camino saludaba a todo el mundo.'), ('Saúda', 'Saluda'),
     ('Os que ían correndo non viran a ninguén.', 'Los que iban corriendo no habían visto a nadie.')),
    ('noite', 1, ('É de noite. O caracol bocexa no medio do camiño. Ao lonxe están acesas as luces da vila e a do tobo da lebre', 'Es de noche. El caracol bosteza en medio del camino. A lo lejos están encendidas las luces del pueblo y la de la madriguera de la liebre'),
     ('Ao facerse de noite, todos marcharon para a casa.', 'Al hacerse de noche, todos se fueron a casa.'), ('Dálle as boas noites', 'Dale las buenas noches'),
     ('O caracol xa estaba na súa.', 'El caracol ya estaba en la suya.')),
    ('estacions', 3, ('O caracol camiña ao lado dunha árbore. O sol cruza o ceo por riba da súa casa e, con cada volta, cambia a estación', 'El caracol camina junto a un árbol. El sol cruza el cielo por encima de su casa y, con cada vuelta, cambia la estación'),
     ('O sol pasou por riba. E volveu pasar.', 'El sol pasó por encima. Y volvió a pasar.'), ('Move o sol', 'Mueve el sol'),
     ('Caeron as follas, nevou e naceulle unha flor no tellado.', 'Cayeron las hojas, nevó y le nació una flor en el tejado.')),
    ('lina', 1, ('Outra vez a liña de saída, un ano despois. A lebre, o can, o neno da cadeira de rodas e a gaivota agardan. Por detrás, cunha flor na casa, vén chegando o caracol', 'Otra vez la línea de salida, un año después. La liebre, el perro, el niño de la silla de ruedas y la gaviota esperan. Por detrás, con una flor en la casa, viene llegando el caracol'),
     ('Un ano despois, todos volvían estar na liña de saída.', 'Un año después, todos volvían a estar en la línea de salida.'), ('Estira o ollo', 'Estira el ojo'),
     ('Xa! E nese mesmo instante chegou o caracol.', '¡Ya! Y en ese mismo instante llegó el caracol.')),
    ('foto', 3, ('Unha foto grande que aínda está sen revelar. O cangrexo, a lebre e o can agardan para vela', 'Una foto grande que todavía está sin revelar. El cangrejo, la liebre y el perro esperan para verla'),
     ('Quen cruzara primeiro? Houbo que mirar a foto.', '¿Quién había cruzado primero? Hubo que mirar la foto.'), ('Revela a foto', 'Revela la foto'),
     ('O caracol! Gañou por un ollo. E por un ano enteiro.', '¡El caracol! Ganó por un ojo. Y por un año entero.')),
    ('podio', 3, ('Un podio moi alto cun número un. Arriba agarda unha copa e abaixo está o caracol. A nena, a lebre, o can, a gaivota e o neno da cadeira de rodas anímano', 'Un podio muy alto con un número uno. Arriba espera una copa y abajo está el caracol. La niña, la liebre, el perro, la gaviota y el niño de la silla de ruedas lo animan'),
     ('Subiu ao podio esa mesma tarde. Case de noite.', 'Subió al podio esa misma tarde. Casi de noche.'), ('Anímao', 'Anímalo'),
     ('—A próxima —dixo— tómoa con calma.', '—La próxima —dijo— me la tomo con calma.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha meta, sen ninguén. Polos bordos asoman o caracol, a lebre, o neno da cadeira de rodas, o can, a gaivota e a pedra', 'Una página en blanco con el contorno de una meta, sin nadie. Por los bordes asoman el caracol, la liebre, el niño de la silla de ruedas, el perro, la gaviota y la piedra'),
     ('A última carreira non está aquí. Facédea vós. Quen chega máis tarde á mesa?', 'La última carrera no está aquí. Hacedla vosotros. ¿Quién llega más tarde a la mesa?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {
    'sauda': (('Bo día, formigas!', '¡Buenos días, hormigas!'), ('Bo día, toupa!', '¡Buenos días, topo!'), ('A pedra non contestou. Ía aínda máis amodo.', 'La piedra no contestó. Iba aún más despacio.')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    f = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k]
    s = f(alt, l) if k in (1, 7, 9) else f(alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O caracol que gañou a carreira', 'El caracol que ganó la carrera'),
    rotulo=('<span>O caracol</span> <span>que gañou</span> <span>a <b>carreira</b></span>', '<span>El caracol</span> <span>que ganó</span> <span>la <b>carrera</b></span>'),
    subtitulo=('Un conto para ler xuntos. Sen présa ningunha.', 'Un cuento para leer juntos. Sin ninguna prisa.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={}, ruidos_despois={'saida': ('Xa!', '¡Ya!'), 'lina': ('Xa!', '¡Ya!')},
    rematada={'sauda': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras,
    meta=(('O caracol que gañou a carreira | Un conto para ler xuntos', 'O caracol que gañou a carreira, un conto ilustrado para ler xuntos, en galego e en castelán. Dan a saída, todos botan a correr e el aínda está a pensar con que pé empezar.'),
          ('El caracol que ganó la carrera | Un cuento para leer juntos', 'El caracol que ganó la carrera, un cuento ilustrado para leer juntos, en gallego y en castellano. Dan la salida, todos echan a correr y él aún está pensando con qué pie empezar.')),
    compartir=('Portada do conto: un caracol de casa coral avanza moi decidido por un camiño, entre margaridas', 'Portada del cuento: un caracol de casa coral avanza muy decidido por un camino, entre margaritas'),
    cor=LIMON)
