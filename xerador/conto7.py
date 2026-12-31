"""«O tapón que sostiña o mar»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

O mar vese cortado, coma nun acuario: `corte` pon o perfil do fondo e a auga, que sobe e baixa enteira. Quen aboia leva en
`data-boia` onde está o fondo e canto se deita ao quedar en seco; conto7.js fai as mesmas contas ca `boia` en cada nivel.
O tapón é sempre o mesmo, `tapon`. Desde que se quita, lévao a gaivota de sombreiro: está á vista en todas as páxinas.
"""
from libro import *
from conto3 import boca, elipse, ollos
from conto4 import actor, caldeiro, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import ceo_o, lonxe

_r = random.Random
_f = iter(range(1, 9999))
MAR_V, MAR_F, MAR_L = '#4fa9a8', '#3b9094', '#86cbc5'
AR, AR_E, AR_C = '#f0dcae', '#d8bb83', '#faefcf'
MOLL, MOLL_E = '#dfc593', '#c6a873'  # a area do fondo, aínda mollada
PEDRA, PEDRA_E, PEDRA_C = '#6f8a8a', '#55706f', '#8ea6a3'
FERRO, FERRO_E, FERRO_C = '#466470', '#29454f', '#6f8f97'
PEL_P, PEL_PE = '#e58f6f', '#cf7758'
ALGA_E = '#6c834d'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k7_{i}">{forma}</clipPath><g clip-path="url(#k7_{i})"{extra}>{dentro}</g>'


# ====================== O tapón ======================
ARO = -74  # onde se engancha a cadea, visto desde a base do tapón


def tapon():
    """De perfil. Orixe: o centro da base. O rebordo, arriba, mide 124."""
    s = C(0, -62, 12, 'none', f' stroke="{FERRO_C}" stroke-width="6"')
    s += P('M-50-40H50L40-6Q38 0 30 0H-30Q-38 0-40-6Z', CORAL) + P('M20-40H50L40-6Q38 0 30 0H10Q22-14 20-40Z', CORAL_E)
    return s + R(-62, -52, 124, 20, CORAL, 10) + P('M24-52H52A10 10 0 0 1 52-32H20Q28-40 24-52Z', CORAL_E) + liña('M-48-43H-14', '#f3a58c', 5) + R(-14, -58, 28, 9, FERRO_E, 4)


def cadea_d(x0, y0, x1, y1, cae=0):
    return f'M{n1(x0)} {n1(y0)}Q{n1((x0 + x1) / 2)} {n1((y0 + y1) / 2 + cae)} {n1(x1)} {n1(y1)}'


def cadea(d, cls='', w=9):
    """De boliñas, coma as das bañeiras."""
    return g(liña(d, FERRO_E, 2.6) + liña(d, FERRO_C, w, f' stroke-dasharray="0 {n1(w * 1.5)}"'), f'cadea-t {cls}'.strip())


def burato(r=74, fondo='#2f5359'):
    return elipse(0, 0, r + 9, r * .3 + 6, MOLL_E) + elipse(0, 2, r, r * .3, fondo) + P(f'M{-r} 2A{r} {n1(r * .3)} 0 0 1 {r} 2A{r} {n1(r * .22)} 0 0 0 {-r} 2Z', T, ' opacity=".55"')


def beizo(r, c, fondo=70):
    """A area de diante do burato: tapa o que se mete nel."""
    return P(f'M{-r - 9} 4A{r + 9} {n1(r * .3 + 6)} 0 0 0 {r + 9} 4L{r + 24} {fondo}H{-r - 24}Z', c) + f'<path d="M{-r} 4A{r} {n1(r * .3)} 0 0 0 {r} 4" fill="none" stroke="{MOLL_E}" stroke-width="7"/>'


# ====================== O reparto ======================
def barca(c, ce, cara, dentro='', cabina=True):
    """Mira á dereita. Orixe: o medio da quilla. Os ollos son os ollos de boi."""
    s = ''
    if cabina:
        s += liña('M-28-104v-44', MAD_E, 6) + P('M-25-146 14-134-25-122Z', CORAL) + R(-66, -108, 70, 56, NATA, 7) + P('M-14-108H-3A7 7 0 0 1 4-101V-52H-14Z', '#e9dcb8') + R(-74, -116, 86, 13, ce, 6) + R(-54, -94, 30, 24, '#bfe0da', 5)
    s += dentro
    s += P('M-108-60C-98-20-74 0-44 0H48C82 0 106-30 122-76 74-58-46-54-108-60Z', c) + P('M122-76C106-30 82 0 48 0H-44C-54 0-64-3-72-8 20-4 82-20 108-71Z', ce) + liña('M-108-60C-46-54 74-58 122-76', NATA, 9)
    return s + cara


CARA_B = dict(d=20, r=12.5)


def cara_b(como='abertos', b='sorriso', dx=2, dy=0, ce=TEAL_E):
    return ''.join(C(34 + q * 20, -34, 16.5, ce) for q in (-1, 1)) + ollos(34, -34, 20, 12.5, como, dx, dy, ce, NATA if como in ('pechados', 'felices') else T) + boca(34, -14, b, .9, NATA)


def pelo_p(como):
    """A perruca de algas do polbo: na auga, un primor; en seco, un desastre."""
    if como == 'mollado':
        d = [f'M{x} -122C{n1(x * 1.3 - 8)} -146 {n1(x * 1.3 + 14)} -160 {n1(x * 1.7 + 2)} {y}' for x, y in ((-30, -170), (-20, -186), (-10, -196), (0, -204), (10, -198), (20, -186), (30, -170))]
    else:
        d = ['M-4-130C-34-148-62-132-58-88', 'M4-130C34-150 66-134 62-94', 'M-10-130C-40-140-48-112-44-74', 'M10-130C40-138 50-116 48-84', 'M-2-132C-22-128-26-100-18-58', 'M4-132q4-30 26-34', 'M-6-132q-8-22-30-20', 'M2-130C18-124 24-106 22-88']
    return ''.join(liña(q, (ALGA, ALGA_E)[k % 2], 10) for k, q in enumerate(d)) + elipse(0, -127, 33, 11, ALGA)


def polbo(xeito='mollado', como='abertos', b='sorriso', dx=0, dy=0, cellas=None):
    """xeito: mollado (nadando), seco (esparexido) ou pe (de puntas, coma quen ve un rato). Orixe: o chan."""
    brazos = {'mollado': ('M-26-22C-58-10-96-14-110-34-118-48-104-58-96-48', 'M26-22C58-10 96-14 110-34 118-48 104-58 96-48', 'M-18-14C-34 8-66 10-74 32-76 46-60 46-60 36', 'M18-14C34 8 66 10 74 32 76 46 60 46 60 36', 'M-6-12C-10 8-22 20-20 40', 'M6-12C10 8 22 20 20 40'),
              'seco': ('M-28-26C-62-26-84-6-124-8-138-12-132-26-122-22', 'M28-26C62-26 84-6 124-8 138-12 132-26 122-22', 'M-22-14C-44 0-66 2-96 4', 'M22-14C44 0 66 2 96 4', 'M-8-10C-20 6-36 8-52 8', 'M8-10C20 6 36 8 52 8'),
              'pe': ('M-30-24C-78-22-84 30-104 76', 'M30-24C78-22 84 30 104 76', 'M-26-14C-62-4-62 40-78 82-84 88-94 86-94 86', 'M26-14C62-4 62 40 78 82 84 88 94 86 94 86', 'M-36-44C-74-52-92-82-84-108-78-120-66-112-72-102', 'M36-44C74-52 92-82 84-108 78-120 66-112 72-102')}[xeito]
    s = ''.join(liña(d, PEL_PE if k < 2 else PEL_P, 17) for k, d in enumerate(brazos)) + polbo_cabeza()
    s += ollos(0, -68, 17, 12.5, como, dx, dy, PEL_P, T) + boca(dx * .4, -44, b, 1.15, T) + pelo_p('mollado' if xeito == 'mollado' else 'seco')
    if cellas is not None:
        s += ''.join(liña(f'M{n1(q * 7)} {n1(-87 - cellas)}L{q * 27} {n1(-87 + cellas * .5)}', T, 4) for q in (-1, 1))
    return g(s, 'polbo-7')


_FELIZ = liña('M42-58q15 13 30 0', T, 5)
BALEA = balea_cria(True, True).split(_FELIZ)[0]


def balea_7(como='digna'):
    """A balea pequena. digna, incha (colle aire), nada (queda sen el) ou feliz."""
    if como == 'feliz':
        return balea_cria(True, True)
    c = AUGA
    if como == 'incha':
        return BALEA + liña('M46-68l22 9-22 8', T, 5) + C(74, -34, 20, '#a4cfcb') + C(74, -34, 11, CORAL, ' opacity=".45"') + liña('M96-32q7-3 11 1', T, 4.5) + liña('M42-88q12-1 24 9', '#5f9599', 5)
    s = BALEA + C(58, -60, 19, NATA) + C(66 if como == 'digna' else 60, -58 if como == 'digna' else -68, 10, T) + C(63 if como == 'digna' else 57, -62 if como == 'digna' else -72, 3.2, NATA)
    if como == 'digna':
        s += P('M38-60a20 20 0 0 1 40 0Z', c) + liña('M39-60h38', T, 4.5) + liña('M40-90q14-8 28-3', '#5f9599', 5) + liña('M80-27q12-5 24-2', T, 4.5)
    else:
        s += liña('M36-92q14-14 30-8', '#5f9599', 5) + elipse(92, -26, 6, 7, '#8e3b2a')
    return s + C(40, -36, 9, CORAL, ' opacity=".5"')


def cangrexo_7(como='esperto', olla=0, b='sorriso', extra=''):
    """O cangrexo, co seu reloxo de pulseira. como: esperto, medio, dorme ou bocexa."""
    s = cangrexo(olla, b)
    if como in ('dorme', 'bocexa'):
        s = re.sub(r'<g class="meniñas">.*?</g>', '', s) + ''.join(C(x, -68, 10, CORAL) + liña(f'M{x - 7} -67q7 5 14 0', T, 3) for x in (-13, 13))
    if como == 'medio':
        s += ''.join(P(f'M{x - 10} -67a10 10 0 0 1 20 0Z', CORAL) + liña(f'M{x - 9} -67h18', T, 2.6) for x in (-13, 13))
    if como == 'bocexa':
        s = s.replace(liña('M-10-26q10 9 20 0', T, 3), '') + elipse(0, -27, 13, 16, '#8e3b2a') + elipse(0, -18, 8, 6, CORAL)
    # a pulseira, no brazo da pinza
    return s + extra + G(-57, -44, R(-8, -5, 16, 10, T, 3, ' transform="rotate(20)"') + C(0, 0, 8.5, MOST) + C(0, 0, 6, NATA) + liña('M0 0v-4M0 0h3', T, 1.8))


def cama_c(como='dorme'):
    """O cangrexo, a durmir nunha lata de sardiñas. Orixe: o centro da base."""
    s = P('M-78-36C-92-92-52-104-34-92-26-84-36-72-46-78L-56-34Z', FERRO_C) + C(-46, -86, 9, FERRO) + R(-76, -40, 152, 40, FERRO, 9)
    s += G(4, -14, cangrexo_7(como, 0, 'sorriso'), .96)
    s += P('M-66-36C-40-48-20-40 0-44 24-50 48-40 70-38V-14H-66Z', MOST) + liña('M-46-40V-14M-18-42V-14M10-44V-14M38-42V-14', NATA, 5)
    s += R(-80, -26, 160, 28, FERRO_C, 9) + P('M50-26H71A9 9 0 0 1 80-17V-7A9 9 0 0 1 71 2H40Q54-10 50-26Z', FERRO) + G(-22, -12, peixe(NATA), .42)
    return s


def gaivota_7(estado='resignada', sombreiro=False, cls=''):
    """A gaivota mira á dereita. Orixe: os pés. O tapón fai de sombreiro, coa cadea de borla."""
    s = gaivota_c().replace(G(50, -106, testa()), '') + G(50, -106, testa(estado))
    return s + (g(G(48, -122, tapon() + cadea('M0-62Q58-84 70-30', w=7), .62, rot=-7), cls) if sombreiro else '')


def estrela_7(como='abertos', b='sorriso'):
    s = P(estrela(0, -40, 42, 4, .52), MOST, f' stroke="{MOST}" stroke-width="16" stroke-linejoin="round"') + corta(P(estrela(0, -40, 48, 4, .56), '#000'), P('M16-90C34-60 30-20 6 14H70V-90Z', MOST_E, ' opacity=".6"'))
    s += ''.join(C(x, y, 3.2, '#f8d58b') for x, y in ((-2, -80), (-36, -48), (-22, -10), (36, -52), (-8, -66)))
    return s + ollos(-2, -44, 12, 9.5, como, 1, -1, MOST_E, T) + boca(-2, -28, b, 1, T)


def sandia():
    s = C(0, -46, 46, '#7f9a4f') + corta(C(0, -46, 46, '#000'), liña('M-34-100q-14 54 0 108M-10-100q-10 54 0 108M14-100q10 54 0 108M38-100q14 54 0 108', '#55713a', 9) + P('M20-90C52-70 50-20 14 2H60V-92Z', '#3f5a2c', ' opacity=".3"'))
    return s + liña('M0-92q2-14 14-16', '#55713a', 6)


def zapato():
    """Vello e do mar. Orixe: o centro da sola."""
    s = P('M-62-8V-74Q-62-84-52-84H-14Q-6-84-6-74C-4-54 20-46 46-42 68-38 74-24 72-8Z', '#8a5a3c') + P('M20-46C52-44 78-36 72-8H30C46-18 42-36 20-46Z', '#6b4330') + elipse(-34, -83, 27, 8, '#4a2d20')
    return s + R(-68, -13, 144, 14, T, 6) + liña('M-14-66 6-74M-6-54 14-62M8-46 26-56', NATA, 5) + C(-44, -30, 5, PEDRA_C) + C(-34, -22, 4, PEDRA_C)


def teteira(tapa=True):
    s = liña('M-50-64C-92-76-92-18-46-20', TEAL_E, 11) + P('M44-30C72-34 66-74 92-80L98-68C84-60 88-22 48-12Z', TEAL_E) + P('M-54-44C-54-80-28-88 0-88S54-80 54-44C54-14 34 0 0 0S-54-14-54-44Z', TEAL) + P('M28-82C46-76 54-64 54-44 54-14 34 0 0 0-8 0-14-1-20-3 26-4 42-40 28-82Z', TEAL_E, ' opacity=".7"')
    return s + ''.join(C(x, y, 6, NATA) for x, y in ((-28, -52), (-6, -36), (-16, -68), (-34, -30))) + elipse(0, -86, 30, 7, T)


def caracol():
    return P('M-22 0C-26-12-12-10 0-10H16C24-10 24-26 30-26 38-26 36 0 24 0Z', '#b98a63') + C(-2, -16, 15, CORAL_E) + liña('M-2-16a4 4 0 0 1 8 1 8 8 0 0 1-15 1 11 11 0 0 1 11-12', '#f3a58c', 2.6) + liña('M30-26v-9M35-25l4-8', '#9a6f4c', 2.6) + C(30, -36, 2.4, T) + C(39.5, -34, 2.4, T)


# ====================== O fondo do mar ======================
def chan_mar(y, c=MOLL, e=MOLL_E, l=AR, semente=7, pozas=()):
    """A area que queda ao baixar o mar: ondiñas, cunchas e algunha poza."""
    r = _r(semente)
    beira = f'M-1500 {y}' + ''.join(f'q75 {(-8, 6)[k % 2]} 150 0' for k in range(28))
    s = P(beira + 'V900H-1500Z', c) + liña(beira, l, 7)
    s += liña(''.join(f'M{r.randint(-420, 1580)} {r.randint(y + 22, 694)}q12-7 24 0t24 0' for _ in range(30)), e, 4, ' opacity=".6"')
    s += ''.join(elipse(r.randint(-420, 1580), r.randint(y + 20, 694), 5, 3.4, (NATA, e)[k % 2]) for k in range(18))
    return s + ''.join(elipse(a, b, w, h, MAR_V) + elipse(a - w * .12, b + h * .12, w * .82, h * .66, MAR_L) for a, b, w, h in pozas)


def alga(h=120, n=4, semente=1, c=ALGA, e=ALGA_E):
    """Unha mata en pé. Orixe: a raíz."""
    r = _r(semente)
    return ''.join(liña(f'M{(k - n / 2) * 11:.0f} 0q{r.randint(-26, 26)} {-h * .3:.0f} {r.randint(-10, 10)} {-h * .55:.0f}t{r.randint(-16, 16)} {-h * (.3 + r.random() * .2):.0f}', (c, e)[k % 2], 13) for k in range(n))


def penedo(w=150, h=90, topo=True):
    s = P(f'M{-w / 2} 6C{n1(-w * .52)} {n1(-h * .6)} {n1(-w * .3)} {-h} {n1(-w * .04)} {-h}S{n1(w * .5)} {n1(-h * .7)} {n1(w / 2)} 6Z', PEDRA) + P(f'M{n1(w * .1)} {n1(-h * .98)}C{n1(w * .36)} {n1(-h * .9)} {n1(w * .52)} {n1(-h * .5)} {n1(w / 2)} 6H{n1(w * .16)}C{n1(w * .3)} {n1(-h * .3)} {n1(w * .26)} {n1(-h * .7)} {n1(w * .1)} {n1(-h * .98)}Z', PEDRA_E)
    return s + mexillons(((n1(-w * .2), n1(-h * .1), -12), (n1(-w * .1), n1(-h * .06), 8), (n1(-w * .28), n1(-h * .02), 20))) + (P(f'M{n1(-w * .36)} {n1(-h * .74)}C{n1(-w * .2)} {n1(-h * 1.12)} {n1(w * .2)} {n1(-h * 1.1)} {n1(w * .32)} {n1(-h * .74)}Q{n1(w * .2)} {n1(-h * .62)} {n1(w * .1)} {n1(-h * .78)}T{n1(-w * .12)} {n1(-h * .72)}T{n1(-w * .36)} {n1(-h * .74)}Z', ALGA_E) if topo else '')


lonxe_seco = lambda y, **q: lonxe(y, '#e9d3a2', '#c9c79a', '#b0b486', onda='#d5ba84', **q)


def barca_lonxe(c=TEAL, ce=TEAL_E, rot=18):
    return g(barca(c, ce, ''), '', f' transform="scale(.34) rotate({rot})"')


def corte(perfil, detras, nivel):
    """O mar cortado. perfil: a liña do fondo, de esquerda a dereita; detras: o que se ve cando a auga marcha."""
    encher = lambda cls, d: g(d, cls, f' style="transform:translateY({nivel}px)"')
    onda = onda_d(0, 5, 150, fondo=900)
    fora = P(f'{perfil}V-900H-1500Z', '#000')
    return (corta(fora, detras + encher('auga', P(onda, MAR_V) + R(-1500, 96, 4200, 800, MAR_F, 0, ' opacity=".5"') + liña(''.join(f'M{x} {26 + k % 3 * 26}q14-9 28 0t28 0' for k, x in enumerate(range(-420, 1600, 128))), MAR_L, 5))),
            corta(fora, encher('auga', P(onda, MAR_V, ' opacity=".3"') + liña(onda.split('V')[0], '#d9f0ea', 7))),
            P(f'{perfil}V900H-1500Z', MOLL) + liña(perfil, AR, 8))


def boia(nome, x, fondo, xiro, cala, e, nivel, dentro):
    """Quen aboia: cala é canto afunde na auga. Se non lle chega, pousa no fondo e déitase."""
    y = min(nivel + cala, fondo)
    r = xiro * max(0, min(1, (nivel + cala - fondo + 40) / 40))
    return f'<g class="boia" data-boia="{x} {fondo} {xiro} {cala} {e}" data-nome="{nome}" style="transform:translate({n1(x)}px,{n1(y)}px) rotate({n1(r)}deg) scale({e})">{dentro}</g>'


def burbullas(puntos, c='#d9f0ea'):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="3.6"/>' for x, y, r in puntos)


con_borde = lambda d, t, b='#fffaec': d.replace('<text ', f'<text paint-order="stroke" stroke="{b}" stroke-width="{n1(t * .17)}" stroke-linejoin="round" ')


# ---------- 0. Portada ----------
def l0(alt):
    s = ceo_o('#d3ebe2') + nube(900, 140, .9) + nube(420, 90, 1.1)
    s += G(716, 262, g(barca(MOST, MOST_E, cara_b('pratos', 'o', -2, 4, MOST_E)), 'abana-b'), .84)
    s += P(onda_d(236, 7, 150, fondo=800), MAR_V) + liña(onda_d(236, 7, 150, fondo=800).split('V')[0], '#d9f0ea', 8)
    s += liña(''.join(f'M{x} {286 + (k * 67) % 230}q16-10 32 0t32 0' for k, x in enumerate(range(348, 1700, 118))), '#74bfba', 6)
    s += P('M-1500 520C-900 490-300 540 200 520S900 500 1300 526 2100 500 2700 520V800H-1500Z', '#439a9b')
    s += G(416, 640, alga(150, 4, 5, '#5f9a80', '#4c8670')) + G(888, 640, alga(190, 5, 3, '#5f9a80', '#4c8670')) + G(300, 640, alga(110, 3, 8, '#5f9a80', '#4c8670'))
    s += G(806, 376, g(peixe(CORAL), 'nada-p'), 1.1, flip=True) + G(868, 430, g(peixe(MOST), 'nada-p'), .8, flip=True)
    s += G(438, 492, g(polbo('mollado', 'abertos', 'o', dx=5, dy=1, cellas=5), 'aboia'), 1.02)
    # o tapón, de fronte
    x, y = 606, 486
    s += G(x, y, C(0, 0, 106, FERRO_E, ' opacity=".28"') + C(0, 0, 98, '#dfe6da') + C(0, 0, 98, 'none', f' stroke="{FERRO_C}" stroke-width="5"') + ''.join(C(n1(89 * math.cos(math.radians(a))), n1(89 * math.sin(math.radians(a))), 4.4, FERRO_C) for a in range(30, 390, 60))
           + g(C(0, 0, 80, CORAL_E) + C(-4, -4, 74, CORAL) + C(0, 0, 54, CORAL_E, ' opacity=".5"') + C(-3, -3, 52, CORAL) + f'<path d="M-58-32A66 66 0 0 1-24-62" fill="none" stroke="#f3a58c" stroke-width="8"/>' + C(0, 0, 13, FERRO_E) + C(0, 13, 17, 'none', f' stroke="{FERRO_C}" stroke-width="7"'), 'tapon-c'))
    s += ''.join(G(n1(x + 112 * math.cos(math.radians(a))), n1(y + 112 * math.sin(math.radians(a))), g(P('M0-15C6-5 10 0 10 5A10 10 0 0 1-10 5C-10 0-6-5 0-15Z', '#d9f0ea'), f'goteo d{k}'), e, rot=a + 90) for k, (a, e) in enumerate(((-58, 1), (-24, .7), (158, .8), (-128, .9))))
    s += P('M-1500 632C-900 604-300 640 200 624S800 606 1200 626 2000 610 2700 630V900H-1500Z', AR) + liña('M-1500 632C-900 604-300 640 200 624S800 606 1200 626 2000 610 2700 630', AR_C, 9)
    r = _r(6)
    s += liña(''.join(f'M{r.randint(-400, 1600)} {r.randint(650, 700)}h{r.randint(12, 34)}' for _ in range(30)), AR_E, 4)
    s += G(796, 676, g(nena(1.36, (-46, -62, -66, -78), (-20, -56, -56, -68), dict(boca='o', dx=-5), dict(boca='o', dx=-5, rot=-4)), 'tira-c'), rot=13)
    s += cadea(cadea_d(x, y + 30, 735, 560, 34), 'cadea-c', 10)
    s += G(690, 690, estrela_7('abertos', 'sorriso'), .5, rot=-14) + G(396, 690, cangrexo_7('dorme'), .62)
    return lamina(s, alt, (344, 206, 536, 494), (318, 180, 640, 520))


# ---------- 1. A cadea ----------
MANS_1, NENA_1, BUR_1 = (496, 546), (410, 652), (742, 640)


def l1(alt):
    s = ceo_o('#fbe4c4') + C(860, 236, 58, '#fff3d6') + nube(430, 190, .9) + nube(1080, 150, 1.1) + lonxe(372, MAR_V, onda='#8accc6')
    s += R(-1500, 392, 4200, 120, MAR_V) + liña(''.join(f'M{x} {412 + (k % 3) * 26}q14-9 28 0t28 0' for k, x in enumerate(range(-420, 1600, 122))), '#8accc6', 5)
    s += G(296, 446, g(barca(MOST, MOST_E, cara_b(ce=MOST_E)), 'abana-b'), .44)
    s += P('M-1500 506C-1100 486-700 520-300 502S400 488 700 504 1300 488 1700 504 2300 490 2700 504V900H-1500Z', '#d9f0ea') + P('M-1500 520C-1100 500-700 534-300 516S400 502 700 518 1300 502 1700 518 2300 504 2700 518V900H-1500Z', MOLL) + P('M-1500 566C-1100 546-700 580-300 560S400 548 700 566 1300 546 1700 562 2300 548 2700 562V900H-1500Z', AR)
    r = _r(5)
    s += liña(''.join(f'M{r.randint(-400, 1600)} {r.randint(590, 696)}h{r.randint(12, 40)}' for _ in range(34)), AR_E, 4, ' opacity=".7"')
    bx, by = BUR_1
    s += G(900, 640, cama_c(), .78)
    # o mar, que marcha polo burato
    s += g(P(f'M600 500H{bx + 150}C{bx + 70} 560 {bx + 86} 610 {bx + 82} {by}H{bx - 82}C{bx - 90} 600 {bx - 110} 540 600 500Z', MAR_L) + liña(f'M{bx - 78} 530Q{bx - 50} 580 {bx - 52} 622M{bx + 60} 524Q{bx + 36} 580 {bx + 46} 620M{bx - 6} 520Q{bx - 14} 570 {bx - 4} 614', '#d9f0ea', 6)
           + G(bx, by, burato(80, MAR_F) + g(liña('M-58 2C-52-14 48-16 52 2 50 14-34 16-36 4-34-6 26-6 28 3 24 9-12 9-14 4', '#d9f0ea', 5), 'xira-a')), 'despois')
    # o tapón, soterrado: primeiro o aro; despois, xa se ve o que é
    poses = ((bx, by + 58, 0, 1.24), (bx, by + 40, -4, 1.24), (bx, by + 20, 5, 1.24), (670, 470, -22, 1.24))
    s += actor('tapon', poses, tapon())
    s += g(G(bx, by, P('M-128 14C-90-8-60-14-30-10-10-18 26-16 44-8 76-14 104-2 130 14L150 70H-150Z', AR) + liña('M-96 8q22-10 40-9M40-1q26-4 50 8M-20 12h30M54 24h26M-70 28h22', AR_E, 4)), 'antes')
    a = math.radians(-22)
    s += cadea(cadea_d(*MANS_1, 670 - ARO * 1.24 * math.sin(a) * -1, 470 + ARO * 1.24 * math.cos(a), 60), 'cadea-1', 10)
    nx, ny = NENA_1
    s += g(G(nx, ny, nena(1.45, (8, -46, 54, -70), (34, -56, 62, -74), dict(boca='o', dx=6), dict(boca='o', dx=6))), 'antes tirar')
    s += g(G(nx - 6, ny + 2, nena_sentada((6, -34, 60, -66), (32, -44, 64, -74), dict(boca='o', dx=6), dict(boca='o', dx=6, rot=-6)), 1.45), 'despois')
    s += g(liña('M322 632l-20-14M318 654h-24M330 610l-12-20', AR_E, 6), 'despois')
    s += ''.join(g(con_borde(ruido(x, y, d, t, MAR_F if k < 3 else '#2a7378', q), t), f'despois glu g{k}') for k, x, y, d, t, q in ((1, 850, 532, 'glu', 40, -8), (2, 878, 476, 'glu', 54, 6), (3, 850, 402, 'GLU', 78, -5)))
    s += ''.join(letras(n, a_, b, d, t, '#a8432a', q, '#fffaec') for n, a_, b, d, t, q in (('1', 742, 548, 'cric', 46, -6), ('2', 742, 540, 'crac', 60, 6), ('3', 700, 330, 'POP!', 84, -6)))
    s = lamina(s, alt, (268, 178, 660, 522))
    return s.replace('<svg ', f'<svg data-mans="{MANS_1[0]} {MANS_1[1]} {nx} {ny} {ARO}" ', 1)


# ---------- 2. Baixa o mar ----------
PERFIL_2 = 'M-1500 384C-900 372-200 380 250 392 360 398 400 430 440 500 480 580 520 628 600 636S820 632 1000 640 1300 622 2700 636'
ALTO, BAIXO = 412, 690


def l2(alt):
    n = BAIXO
    detras = R(-1500, ALTO, 4200, 500, '#ecd8a8') + P('M-1500 456C-600 436 300 476 700 456S1500 436 2700 458V900H-1500Z', '#e3cb96') + P('M-1500 536C-600 516 300 556 700 532S1500 516 2700 538V900H-1500Z', '#d9be86')
    detras += G(800, 478, barca_lonxe(CORAL, CORAL_E, -20)) + G(560, 500, penedo(120, 64)) + G(1070, 570, penedo(210, 130))
    tras, diante, area = corte(PERFIL_2, detras, n)
    s = ceo_o('#cfeae2') + C(720, 230, 50, '#fdf3d3') + nube(560, 180, .8) + nube(1010, 200, 1)
    s += P('M-1500 400V260C-900 200-300 230-20 300 60 330 160 372 250 396Z', '#b0b486') + G(84, 316, faro_lonxe(96, True))
    s += tras
    s += area + P('M-1500 384C-900 372-200 380 250 392 360 398 400 430 440 500 400 470 340 450 250 446-300 440-900 430-1500 440Z', AR)
    r = _r(3)
    s += liña(''.join(f'M{r.randint(-400, 1600)} {r.randint(664, 698)}q12-7 24 0t24 0' for _ in range(20)) + 'M300 520h26M240 580h34M380 610h26M300 660h30', MOLL_E, 4, ' opacity=".7"')
    s += G(352, 560, C(0, 0, 17, '#cdb18a') + liña('M0 0a4 4 0 0 1 8 1 8 8 0 0 1-15 2 12 12 0 0 1 11-14', '#95643b', 3)) + G(456, 646, liña('M-22 0H22', '#f6ead0', 9) + ''.join(C(q * 26, w, 7, '#f6ead0') for q in (-1, 1) for w in (-5, 5)), .8, rot=14)
    s += G(676, 640, alga(86, 4, 2)) + G(952, 642, alga(110, 4, 4))
    # o remuíño: desde a superficie ata o burato, que está xusto onde vai sentar o polbo
    s += G(574, 0, f'<g class="funil" style="transform:translateY({n}px) scaleY(0)">' + P('M-84 0C-40 26-22 90-10 224H10C22 90 40 26 84 0Z', '#d9f0ea', ' opacity=".75"') + liña('M-56 16Q0 40 58 14M-34 50Q0 70 36 48M-22 90Q0 106 24 88M-14 134Q0 146 16 132', MAR_F, 5) + '</g>')
    face = lambda k, ce: caras(f'barca-{k}', cara_b('pratos', 'o', 2, 3, ce), cara_b('pechados', 'sorriso', ce=ce))
    s += boia('barca-1', 756, 642, -21, 20, .76, n, barca(TEAL, TEAL_E, face(1, TEAL_E))) + boia('barca-2', 892, 646, 17, 17, .56, n, barca(MOST, MOST_E, face(2, MOST_E)))
    s += actor('polbo', ((596, 566, 0, .8), (574, 634, 0, .84)), g(polbo('mollado', 'abertos', 'sorriso', dx=-3), 'antes tarde') + g(polbo('seco', 'medio', 'recta', dx=-3), 'despois tarde'))
    s += diante
    s += G(312, 398, nena(1.12, (-34, -60, -40, -40), (40, -66, 56, -96), dict(boca='o', dx=6), dict(boca='aberta', dx=6)))
    s += G(376, 338, tapon() + cadea('M0-62Q-44-96-60-30', w=8), .56, rot=16)
    s += letras('glu1', 602, 380, 'glu', 44, '#2a7378', -8, '#fffaec') + letras('glu2', 690, 340, 'GLU', 66, '#2a7378', 6, '#fffaec')
    s = lamina(s, alt, (248, 188, 706, 512))
    return s.replace('<svg ', f'<svg data-marea="{ALTO} {BAIXO}" ', 1)


# ---------- 3. Polo fondo ----------
def l3(alt):
    s = ceo_o('#fbe6b6') + C(330, 230, 54, '#fff5d8') + nube(620, 170, .9) + nube(1070, 210, 1) + lonxe_seco(398)
    s += P('M-1500 470C-700 448 100 486 600 466S1700 450 2700 472V900H-1500Z', '#e3cb96')
    s += G(420, 470, barca_lonxe(CORAL, CORAL_E, 16), 1.25) + G(660, 446, barca_lonxe(TEAL, TEAL_E, -20))
    s += G(874, 520, penedo(230, 130)) + G(862, 392, gaivota_7('resignada', True), .5, flip=True) + G(190, 540, penedo(190, 150))
    s += chan_mar(520, pozas=((520, 672, 74, 13), (1040, 640, 90, 14), (130, 670, 100, 15))) + G(276, 560, alga(120, 5, 2)) + G(968, 560, alga(104, 4, 9))
    maquina = lambda k, x, y, e, d: f'<g class="maquina q{k}" data-maquina="{k}">{G(x, y, g(d, f"brinca b{k}"), e)}</g>'
    s += actor('nena', ((560, 580, 0, 1), (452, 588, 0, 1), (650, 580, 0, 1), (744, 590, 0, 1)), g(nena(1.3, (-36, -66, -48, -88), (36, -66, 48, -88), dict(boca='aberta'), dict(boca='aberta')), 'pasea'))
    camaron = g(C(-46, -92, 11, NATA) + C(-24, -92, 11, NATA) + C(-44, -91, 5.5, T) + C(-22, -91, 5.5, T) + liña('M-50-104q-10-22-26-22M-20-104q8-24 24-22', CORAL_E, 3.4), 'sae s1')
    s += maquina(1, 356, 664, 1.12, camaron + zapato())
    peixe_t = g(G(-2, -92, G(0, -16, peixe(CORAL), 1, rot=-78)), 'sae s2')
    tapa_t = g(P('M-32-88Q-28-104 0-104T32-88Z', TEAL) + C(0, -108, 7, NATA), 'tapa-t')
    s += maquina(2, 606, 676, 1.04, corta(R(-200, -300, 400, 214, '#000'), peixe_t) + teteira() + tapa_t)
    s += maquina(3, 836, 666, 1.02, cama_c())
    s += G(862, 548, ''.join(ruido(a, b, 'z', t, '#2a7378', q, f'zz z{i}') for i, (a, b, t, q) in enumerate(((0, 0, 28, -8), (24, -30, 38, 8)), 1)))
    return lamina(s, alt, (262, 186, 690, 514))


# ---------- 4. A balea na poza ----------
def l4(alt):
    s = ceo_o('#dfe6c3') + nube(420, 180, .9, '#f4f2d8') + nube(1010, 150, 1.1, '#f4f2d8') + lonxe_seco(420)
    s += G(286, 560, penedo(210, 190)) + G(270, 384, gaivota_7('resignada', True), .5) + G(1010, 540, penedo(180, 100))
    s += chan_mar(536, semente=12) + G(930, 556, alga(120, 5, 6))
    s += elipse(548, 648, 262, 38, MOLL_E) + elipse(548, 646, 250, 34, MAR_V) + elipse(530, 652, 200, 20, MAR_L)
    s += G(550, 640, g(caras('balea', balea_7('digna'), balea_7('incha'), balea_7('nada')), 'corpo-b'), 2.02)
    s += liña('M326 654q20 12 44 4M720 658q20 6 38-6M430 674h60M600 676h42', '#d9f0ea', 5)
    s += G(844, 660, nena(1.28, (-44, -70, -60, -92), (34, -64, 38, -46), dict(boca='sorriso', dx=-6), dict(boca='o', dx=-6, rot=-5)))
    s += g(P('M0-22C10-8 15 0 15 8A15 15 0 0 1-15 8C-15 0-10-8 0-22Z', MAR_V) + P('M8-8C13 0 15 4 15 8A15 15 0 0 1 0 23Q12 10 8-8Z', MAR_F), 'despois tarde pinga', ' style="transform:translate(574px,356px)"')
    s += g(con_borde(ruido(638, 352, 'plic', 34, '#2a7378', 8), 34), 'despois tarde plic')
    s += ''.join(letras(k, x, y, d, t, '#a8432a', q, '#fffaec') for k, x, y, d, t, q in (('1', 600, 336, 'mmm…', 48, -6), ('2', 590, 324, 'MMMM…', 70, 5)))
    s += G(720, 688, caracol(), .9)
    return lamina(s, alt, (268, 184, 660, 516))


# ---------- 5. Onde está o burato? ----------
def l5(alt):
    s = ceo_o('#f9dcc4') + nube(380, 170, .9, '#fdeee0') + nube(900, 190, 1, '#fdeee0') + lonxe_seco(410)
    s += G(1010, 560, penedo(240, 170)) + G(960, 402, gaivota_7('resignada', True), .54, flip=True) + G(180, 560, penedo(180, 130))
    s += chan_mar(526, semente=21, pozas=((430, 690, 90, 9), (1080, 660, 90, 13)))
    s += f'<g class="maquina q1" data-maquina="1">' + G(748, 566, caracol(), .84, flip=True) + G(804, 592, g(barca(TEAL, TEAL_E, caras('barca', cara_b('pechados', ce=TEAL_E), cara_b('pratos', 'o', ce=TEAL_E))), 'ergue-b'), .92) + '</g>'
    s += G(338, 640, nena(1.3, (-34, -62, -24, -44), (44, -76, 58, -104), dict(boca='o', dx=7), dict(boca='aberta', dx=7)))
    s += G(566, 652, burato(84))
    s += f'<g class="maquina q3" data-maquina="3">' + G(566, 654, g(g(polbo('seco', 'medio', 'triste', dx=4, cellas=-4), 'antes tarde') + g(g(polbo('pe', 'pratos', 'O', dx=0, dy=5, cellas=8), '', ' transform="translate(0 -84)"'), 'despois tarde'), 'salta-p'), 1.24) + '</g>'
    calcetin_7 = G(818, 674, P('M-12-34H14V-14Q34-10 34 4H-12Z', NATA) + liña('M-12-28H14M-12-18H14', CORAL, 5), 1.1)
    s += f'<g class="maquina q2" data-maquina="2">' + calcetin_7 + G(884, 690, g(P('M0 0C-30-26-90-10-126-34-150-54-110-64-88-54-70-82-36-60-20-46-10-66 22-50 0 0Z', ALGA) + P('M0 0C-24-20-70-22-104-42-60-44-20-34 0 0Z', ALGA_E), 'ergue-a'), 1.12) + '</g>'
    s += g(ruido(566, 664, 'glu, glu', 32, MAR_L), 'despois tarde glu g1')
    s += ''.join(letras(k, x, y, 'non', 44, '#a8432a', q, '#fffaec') for k, x, y, q in (('1', 800, 440, 6), ('2', 800, 610, -6)))
    return lamina(s, alt, (262, 190, 680, 510))


# ---------- 6. Tapóns que non valen ----------
BUR_6 = (590, 588)


def l6(alt):
    bx, by = BUR_6
    s = ceo_o('#fbe0b4') + C(560, 260, 56, '#fdf0d2') + nube(400, 190, .8) + nube(1040, 160, 1) + lonxe_seco(404)
    s += G(110, 540, penedo(200, 140)) + G(1090, 560, penedo(220, 150))
    s += chan_mar(500, semente=31) + G(930, 520, alga(90, 4, 3))
    s += G(bx, by, burato(82))
    s += G(364, 578, g(caras('polbo', polbo('seco', 'medio', 'recta', dx=5), polbo('seco', 'pratos', 'O', dx=5), polbo('seco', 'medio', 'triste', dx=5)), 'treme-p'), 1.06)
    s += G(818, 590, g(gaivota_7('resignada', True), 'presume'), 1.36, flip=True)
    solta = lambda k, poses, d, cls='': actor(f'tapa-{k}', poses, g(d, 'corpo-t'), f'solta s{k} {cls}')
    # onde agarda, como queda no burato e onde remata
    s += solta(1, ((590, 694, 0, 1), (bx, by - 14, 0, 1.2), (366, 456, 172, 1.5)), G(0, 0, caldeiro(), 2))
    s += solta(0, ((408, 690, -8, 1), (bx, by - 2, 0, 1.2), (408, 690, 8, 1)), caras('estrela', estrela_7(), estrela_7('forza', 'dentes'), estrela_7('felices', 'aberta')))
    s += solta(2, ((770, 692, 6, 1), (bx, by + 18, 0, 1.15), (bx, by + 10, 0, .1)), sandia())
    s += G(bx, by, beizo(82, MOLL, 24), cls='beizo-6')
    s += letras('0', 600, 452, 'hi hi hi!', 48, '#a8432a', 7, '#fffaec') + letras('1', 560, 380, 'FIUUU!', 60, '#a8432a', -9, '#fffaec') + letras('2', 600, 470, 'GLUP!', 78, '#2a7378', -5, '#fffaec')
    s = lamina(s, alt, (262, 190, 680, 510))
    return s.replace('<svg ', f'<svg data-burato="{bx} {by}" ', 1)


# ---------- 7. O sombreiro ----------
def l7(alt):
    s = ceo_o('#d8ead9') + nube(380, 170, .9) + nube(1000, 140, 1.1) + lonxe_seco(398)
    s += G(1120, 560, penedo(240, 170)) + G(130, 540, penedo(180, 110))
    s += chan_mar(506, semente=41) + G(940, 540, alga(110, 5, 3))
    bx, by = 446, 634
    s += G(bx, by, burato(84))
    s += G(312, 560, nena(1.2, (-34, -62, -26, -44), (44, -78, 62, -104), dict(boca='o', dx=7), dict(boca='aberta', dx=7)))
    gx, gy, e = 790, 672, 2
    s += G(gx, gy, g(gaivota_7('resignada'), 'antes tarde') + g(gaivota_7('fofa'), 'despois tarde revolta'), e, flip=True)
    s += actor('sombreiro', ((gx - 48 * e, gy - 122 * e + 2, 7, 1.26), (bx, by + 44, 0, 1.36)), g(tapon() + cadea('M0-62Q-58-84-70-14', 'colga-t', 8), 'corpo-t'))
    s += G(bx, by, beizo(84, MOLL, 66))
    s += g(con_borde(ruido(474, 520, 'PLOP!', 76, '#d9543a', -6), 76), 'despois tarde berro')
    s += G(700, 690, caracol(), .84, flip=True)
    return lamina(s, alt, (254, 176, 680, 524))


# ---------- 8. Sobe o mar ----------
PERFIL_8 = 'M-1500 640C-900 616-200 640 200 630S700 640 900 634 1500 618 2700 636'
ALTO_8 = 452


def peite():
    return R(-24, -14, 48, 9, MOST, 4) + liña('M-19-6v14M-10-6v14M-1-6v14M8-6v14M17-6v14', MOST, 4)


def l8(alt):
    n = ALTO_8
    detras = R(-1500, ALTO_8, 4200, 500, '#ecd8a8') + P('M-1500 486C-600 466 300 500 700 484S1500 466 2700 488V900H-1500Z', '#e3cb96') + P('M-1500 550C-600 530 300 566 700 546S1500 530 2700 552V900H-1500Z', '#d9be86') + G(1050, 600, penedo(200, 120)) + G(140, 590, penedo(160, 90)) + G(620, 520, barca_lonxe(TEAL, TEAL_E, 18))
    tras, diante, area = corte(PERFIL_8, detras, n)
    s = ceo_o('#bfe5df') + C(420, 244, 52, '#fdf3d3') + nube(560, 190, .8) + nube(1080, 180, 1.1)
    s += P('M-1500 460V330C-1000 250-500 270-190 320 0 350 130 440 330 458Z', '#b0b486') + P('M2700 460V300C2000 240 1560 300 1290 350 1150 380 1090 440 930 458Z', '#c9c79a') + G(1150, 384, faro_lonxe(86, True))
    s += tras + area + G(300, 644, alga(100, 4, 2)) + G(930, 642, alga(84, 4, 4))
    r = _r(8)
    s += liña(''.join(f'M{r.randint(-400, 1600)} {r.randint(662, 698)}q12-7 24 0t24 0' for _ in range(20)), MOLL_E, 4, ' opacity=".7"')
    s += G(606, 662, tapon() + cadea('M0-62Q40-92 70-42 78-24 96-22', w=8), .92) + P('M530 638C570 632 640 632 684 638V680H530Z', MOLL) + G(300, 690, zapato(), .5)
    s += G(690, 688, cama_c(), .5)
    # a balea, co chorro que estaba gardando; e enriba, a gaivota
    chorro = P('M-9 0C-8-50-14-78-44-86-60-90-64-76-56-70-64-104-24-120 0-104 24-120 64-104 56-70 64-76 60-90 44-86 14-78 8-50 9 0Z', '#e4f5f1') + liña('M-2-14V-78M-22-92Q-40-94-44-80M22-92Q40-94 44-80', MAR_L, 5)
    balea_ = g(G(10, -112, g(chorro, 'chorro') + G(-4, -98, g(gaivota_7('fofa'), 'na-punta'), .5, flip=True), 1), 'despois tarde') + caras('balea', balea_7('digna'), balea_7('feliz'))
    s += boia('balea', 822, 636, 0, 12, .98, n, balea_)
    nena_b = G(-6, -46, nena_busto((-38, -52, -50, -84), (38, -52, 52, -86), dict(boca='o', dx=4), dict(boca='aberta', dx=4)), 1.12)
    s += boia('barca', 432, 642, -14, 24, .98, n, barca(MOST, MOST_E, caras('barca', cara_b('pechados', ce=MOST_E), cara_b('felices', 'aberta', ce=MOST_E)), nena_b, False))
    s += actor('polbo', ((612, 646, 0, .74), (612, 578, 0, .74)), g(polbo('seco', 'medio', 'recta'), 'antes tarde') + g(G(-92, -52, peite(), 1.1, rot=-30) + polbo('mollado', 'felices', 'sorriso'), 'despois tarde'))
    s += diante
    s = lamina(s, alt, (270, 154, 680, 546))
    return s.replace('<svg ', f'<svg data-marea="{BAIXO} {ALTO_8}" ', 1)


# ---------- 9. O traballo do cangrexo ----------
REL = (798, 420, 118)
PERFIL_9 = 'M-1500 560C-900 540-200 566 200 552S700 566 900 556 1500 540 2700 560'
ALTO_9, BAIXO_9 = 372, 600


def l9(alt):
    n = ALTO_9
    detras = R(-1500, ALTO_9, 4200, 500, '#ecd3a2') + P('M-1500 416C-600 396 300 436 700 416S1500 396 2700 420V900H-1500Z', '#e0c48e') + P('M-1500 480C-600 460 300 500 700 480S1500 460 2700 484V900H-1500Z', '#d6b981') + G(330, 520, penedo(130, 80)) + G(1060, 520, penedo(200, 130))
    tras, diante, area = corte(PERFIL_9, detras, n)
    s = ceo_o('#f9cfae') + C(470, 292, 70, '#fdebc8') + nube(980, 190, 1, '#fde3cc') + nube(330, 190, .8, '#fde3cc')
    s += P('M-1500 380V260C-1000 180-500 200-190 250 0 280 140 360 350 378Z', '#c4ad82') + G(120, 304, faro_lonxe(96, True)) + tras
    s += area + G(660, 566, alga(66, 4, 2))
    nena_b = G(-6, -46, nena_busto((-34, -40, -30, -20), (38, -50, 50, -80), dict(boca='o', dx=4), dict(boca='aberta', dx=4)), 1.1)
    s += boia('barca', 590, 566, -17, 22, .8, n, barca(MOST, MOST_E, caras('barca', cara_b('abertos', ce=MOST_E), cara_b('pechados', ce=MOST_E), cara_b('felices', 'aberta', ce=MOST_E)), nena_b, False)) + diante
    # diante: a area seca, o reloxo, o tapón e o cangrexo
    s += P('M-1500 616C-900 590-300 624 200 606S800 596 1200 610 2000 592 2700 612V900H-1500Z', AR) + liña('M-1500 616C-900 590-300 624 200 606S800 596 1200 610 2000 592 2700 612', AR_C, 8)
    r = _r(9)
    s += liña(''.join(f'M{r.randint(-400, 1600)} {r.randint(636, 696)}h{r.randint(12, 36)}' for _ in range(28)), AR_E, 4)
    cx, cy, q = REL
    s += liña(f'M{cx - 62} {cy + 90}L{cx - 92} 640M{cx + 62} {cy + 90}L{cx + 92} 640', FERRO_E, 16)
    s += liña(f'M{cx} {cy - q - 10}v-22', FERRO_E, 10) + ''.join(P(f'M{cx + k * 24} {cy - q - 4}C{cx + k * 30} {cy - q - 50} {cx + k * 92} {cy - q - 26} {cx + k * 88} {cy - q + 28}Z', MOST) for k in (-1, 1)) + R(cx - 13, cy - q - 44, 26, 14, CORAL, 6)
    s += C(cx, cy, q + 12, TEAL) + P(f'M{cx + 40} {cy - q - 5}A{q + 12} {q + 12} 0 0 1 {cx - 20} {cy + q + 10}A{q + 40} {q + 40} 0 0 0 {cx + 40} {cy - q - 5}Z', TEAL_E, ' opacity=".6"') + C(cx, cy, q - 4, NATA)
    # na esfera: arriba, mar cheo; abaixo, a praia
    s += corta(C(cx, cy, q - 4, '#000'), P(f'M{cx - 130} {cy - 2}q20-14 40 0t40 0 40 0 40 0 40 0 40 0V{cy - 140}H{cx - 130}Z', '#a5d8d2') + P(f'M{cx - 130} {cy + 26}Q{cx} {cy - 6} {cx + 130} {cy + 26}V{cy + 140}H{cx - 130}Z', AR))
    s += G(cx, cy - 62, barca(CORAL, CORAL_E, '', cabina=False), .3) + G(cx, cy + 84, barca(CORAL, CORAL_E, '', cabina=False), .3, rot=-20)
    s += ''.join(f'<path d="M{cx} {cy - q + 9}v{12 if k % 3 == 0 else 7}" stroke="{T}" stroke-width="5" transform="rotate({k * 30} {cx} {cy})"/>' for k in range(12))
    s += G(cx, cy, g(liña('M0 16V-74', CORAL_E, 11) + P('M-15-66 0-96 15-66Z', CORAL_E), 'agulla') + C(0, 0, 13, T) + C(0, 0, 5, MOST))
    tx, ty = 584, 660
    s += G(tx, ty, burato(62)) + actor('tapon', ((tx, ty + 34, 0, 1), (tx, ty - 26, -9, 1)), tapon()).replace(f'translate({tx}px,{ty - 26}px) rotate(-9deg)', f'translate({tx}px,{ty + 34}px) rotate(0deg)') + G(tx, ty, beizo(62, AR, 60))
    s += cadea(cadea_d(508, 562, tx, ty + 34 + ARO, 26), 'cadea-9', 9)
    s += G(402, 676, g(caras('cangrexo', cangrexo_7('bocexa'), cangrexo_7('medio', 5, 'sorriso'), cangrexo_7('esperto', 4, 'aberta')), 'corpo-c'), 1.72)
    s += G(462, 508, ruido(0, 0, 'uaaah', 40, '#a8432a', 8).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="8" stroke-linejoin="round" '), cls='antes uaah')
    s = lamina(s, alt, (270, 206, 670, 494))
    return s.replace('<svg ', f'<svg data-marea="{ALTO_9} {BAIXO_9}" data-reloxo="{cx} {cy}" data-cadea="508 562 {ARO}" ', 1)


# ---------- 10. O último tapón ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    tapon_ = f'<path d="M-128-84H128A20 20 0 0 1 128-44H108L88 40Q84 52 70 52H-70Q-84 52-88 40L-108-44H-128A20 20 0 0 1-128-84Z"{traz}/><circle cy="-116" r="25"{traz}/><path d="M22-132C70-190 140-170 150-120 156-88 176-84 196-92"{traz}/>'
    oco = f'<svg class="debuxo" data-accion="410 398 420 250" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 584, tapon_, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    po = G(96, 196, polbo('seco', 'abertos', 'sorriso', dx=5, dy=-2), 1.1)
    ba = G(140, 176, balea_7('feliz'), 1.1, flip=True)
    ga = G(110, 178, gaivota_7('fofa'), 1.1)
    ca = G(90, 116, cangrexo_7('medio', 4), 1.16)
    bc = G(110, 160, barca(MOST, MOST_E, cara_b('abertos', dx=-2, dy=-3, ce=MOST_E), G(-6, -46, nena_busto((-38, -52, -50, -84), (38, -52, 52, -86), dict(dx=6), dict(dx=6)), 1.12), False), .92)
    es = G(56, 92, estrela_7('abertos', 'sorriso'))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-polbo", 220, 200, po)}{beira("b-balea", 236, 180, ba)}{beira("b-gaivota", 214, 190, ga)}{beira("b-cangrexo", 180, 118, ca)}{beira("b-barca", 224, 170, bc)}{beira("b-estrela", 112, 96, es)}</div>'


# ====================== Miniaturas ======================
def mini():
    """O tapón, co mar por debaixo, para acompañar a ligazón da portada."""
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{P("M2 31q5-5 10 0t11 0 11 0 10 0V36Q44 40 39 40H7Q2 40 2 36Z", MAR_V)}{g(G(22, 35, tapon() + cadea("M0-62Q34-84 48-34", w=9), .36), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: o tapón, ben posto, e o polbo que o vixía."""
    s = R(0, 0, 200, 259, '#d3ebe2') + P('M0 70q17-11 33 0t33 0 34 0 33 0 33 0 34 0V259H0Z', MAR_V) + liña('M0 70q17-11 33 0t33 0 34 0 33 0 33 0 34 0M24 104q10-7 20 0t20 0M130 116q10-7 20 0t20 0', '#d9f0ea', 5)
    s += G(98, 186, polbo('mollado', 'abertos', 'o', dy=4), .62) + R(0, 226, 200, 33, AR) + R(0, 226, 200, 5, AR_C)
    return s + G(100, 256, tapon() + cadea('M0-62Q50-90 66-26', w=8), .74) + R(0, 250, 200, 9, AR)


def marcador():
    """O progreso: o tapón, que vai polas boliñas da súa cadea."""
    d = C(0, -15.5, 2.6, 'none', f' stroke="{FERRO_C}" stroke-width="1.7"') + P('M-9-9H9L7-1Q6.8 0 5.6 0H-5.6Q-6.8 0-7-1Z', CORAL) + P('M3-9H9L7-1Q6.8 0 5.6 0H2Q4-3 3-9Z', CORAL_E) + R(-12, -12.5, 24, 4.6, CORAL, 2.3) + P('M5-12.5H9.7A2.3 2.3 0 0 1 9.7-7.9H4.500Q6-10 5-12.5Z'.replace('.500', '.5'), CORAL_E)
    return f'<svg class="taponciño" viewBox="-18 -20 36 21" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Un mar turquesa, alto coma unha parede, sostido por un tapón coral de bañeira. Unha nena tira da cadea do tapón e, dentro da auga, un polbo con perruca de algas mírao preocupado', 'Un mar turquesa, alto como una pared, sujeto por un tapón coral de bañera. Una niña tira de la cadena del tapón y, dentro del agua, un pulpo con peluca de algas lo mira preocupado'), (), (), ()),
    ('cadea', 3, ('Unha nena na praia colle unha cadea de boliñas que sae da area. Ao lado, un cangrexo dorme nunha lata de sardiñas', 'Una niña en la playa agarra una cadena de bolitas que sale de la arena. Al lado, un cangrejo duerme en una lata de sardinas'),
     ('Na praia asomaba unha cadea. Non había que tirar dela.', 'En la playa asomaba una cadena. No había que tirar de ella.'), ('Tira', 'Tira'),
     ('Era un tapón. Glu, glu, glu…', 'Era un tapón. Glu, glu, glu…')),
    ('baixa', 1, ('O mar visto por dentro, con dúas barcas que aboian e un polbo moi ben peiteado. Na beira, a nena ten o tapón na man', 'El mar visto por dentro, con dos barcas que flotan y un pulpo muy bien peinado. En la orilla, la niña tiene el tapón en la mano'),
     ('E o mar empezou a baixar, coma a auga da bañeira.', 'Y el mar empezó a bajar, como el agua de la bañera.'), ('Baixa o mar', 'Baja el mar'),
     ('As barcas deitáronse. O polbo quedou todo despeiteado.', 'Las barcas se tumbaron. El pulpo se quedó todo despeinado.')),
    ('fondo', 3, ('A nena pasea polo fondo do mar, xa sen auga. Hai un zapato vello, unha teteira e un cangrexo que dorme nunha lata. Nun penedo, a gaivota leva o tapón de sombreiro', 'La niña pasea por el fondo del mar, ya sin agua. Hay un zapato viejo, una tetera y un cangrejo que duerme en una lata. En una roca, la gaviota lleva el tapón de sombrero'),
     ('Que ben se camiñaba polo fondo do mar!', '¡Qué bien se andaba por el fondo del mar!'), ('Mira que hai', 'Mira qué hay'),
     ('Había de todo. Só faltaba o mar.', 'Había de todo. Solo faltaba el mar.')),
    ('poza', 3, ('Unha balea pequena, que aquí parece enorme, está metida nunha poza na que non cabe. Mira para diante coma se nada', 'Una ballena pequeña, que aquí parece enorme, está metida en un charco en el que no cabe. Mira al frente como si nada'),
     ('A balea pequena quedara nunha poza. Moi digna.', 'La ballena pequeña se había quedado en un charco. Muy digna.'), ('Pídelle un chorro', 'Pídele un chorro'),
     ('Plic. Non había auga para máis.', 'Plic. No había agua para más.')),
    ('burato', 3, ('O polbo, despeiteado e serio, está sentado na area. A nena busca arredor: hai unha barca deitada e unha alga grande', 'El pulpo, despeinado y serio, está sentado en la arena. La niña busca alrededor: hay una barca tumbada y un alga grande'),
     ('—Que alguén poña o tapón —dixo o polbo—. Onde está o burato?', '—Que alguien ponga el tapón —dijo el pulpo—. ¿Dónde está el agujero?'), ('Búscao', 'Búscalo'),
     ('Debaixo del. Levaba todo o día sentado enriba.', 'Debajo de él. Llevaba todo el día sentado encima.')),
    ('proba', 3, ('Un burato na area e, diante, unha estrela de mar, un caldeiro e unha sandía. O polbo mira para o burato e a gaivota presume de sombreiro: é o tapón', 'Un agujero en la arena y, delante, una estrella de mar, un cubo y una sandía. El pulpo mira el agujero y la gaviota presume de sombrero: es el tapón'),
     ('E o tapón? Ninguén o atopaba. Probaron con outros.', '¿Y el tapón? Nadie lo encontraba. Probaron con otros.'), ('Proba tapóns', 'Prueba tapones'),
     ('A gaivota miraba, co seu sombreiro novo.', 'La gaviota miraba, con su sombrero nuevo.')),
    ('sombreiro', 1, ('A gaivota, moi de preto, co tapón na cabeza e a cadea colgando. A nena sinala para ela. Diante está o burato', 'La gaviota, muy de cerca, con el tapón en la cabeza y la cadena colgando. La niña la señala. Delante está el agujero'),
     ('Un sombreiro con cadea. Que raro.', 'Un sombrero con cadena. Qué raro.'), ('Pono no seu sitio', 'Ponlo en su sitio'),
     ('Plop! A gaivota volveu quedar despeiteada.', '¡Plop! La gaviota volvió a quedarse despeinada.')),
    ('sobe', 1, ('O tapón xa está posto. A nena agarda metida nunha barca, no fondo seco, co polbo e a balea pequena', 'El tapón ya está puesto. La niña espera metida en una barca, en el fondo seco, con el pulpo y la ballena pequeña'),
     ('E o mar volveu subir, onda a onda.', 'Y el mar volvió a subir, ola a ola.'), ('Sube o mar', 'Sube el mar'),
     ('A balea botou un chorro enorme. Estábao gardando.', 'La ballena soltó un chorro enorme. Se lo estaba guardando.')),
    ('marea', 2, ('O cangrexo bocexa ao lado dun reloxo grande, que ten debuxado o mar cheo arriba e a praia abaixo. Nunha pinza leva a cadea do tapón', 'El cangrejo bosteza al lado de un reloj grande, que tiene dibujado el mar lleno arriba y la playa abajo. En una pinza lleva la cadena del tapón'),
     ('Entón o cangrexo mirou o reloxo e bocexou.', 'Entonces el cangrejo miró el reloj y bostezó.'), ('Xira o reloxo', 'Gira el reloj'),
     ('Quita o tapón e pono, dúas veces ao día. É o seu traballo. Nós chamámoslle marea.', 'Quita el tapón y lo pone, dos veces al día. Es su trabajo. Nosotros lo llamamos marea.')),
    ('fin', 0, ('Unha páxina en branco co contorno dun tapón e a súa cadea. Polos bordos asoman o polbo, a balea pequena, a gaivota, o cangrexo, a estrela e a nena na súa barca', 'Una página en blanco con el contorno de un tapón y su cadena. Por los bordes asoman el pulpo, la ballena pequeña, la gaviota, el cangrejo, la estrella y la niña en su barca'),
     ('O último tapón non está aquí. Buscádeo vós na bañeira. Quen o quita?', 'El último tapón no está aquí. Buscadlo vosotros en la bañera. ¿Quién lo quita?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {
    'fondo': (('Un zapato. Do outro, nin rastro.', 'Un zapato. Del otro, ni rastro.'), ('Unha teteira, con veciño.', 'Una tetera, con vecino.'), ('Un cangrexo. Mellor non espertalo.', 'Un cangrejo. Mejor no despertarlo.')),
    'proba': (('A estrela tiña cóxegas.', 'La estrella tenía cosquillas.'), ('O caldeiro saíu voando.', 'El cubo salió volando.'), ('A sandía… glup.', 'La sandía… glup.')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O tapón que sostiña o mar', 'El tapón que sujetaba el mar'),
    rotulo=('<span>O <b>tapón</b></span> <span>que sostiña</span> <span>o mar</span>', '<span>El <b>tapón</b></span> <span>que sujetaba</span> <span>el mar</span>'),
    subtitulo=('Un conto para ler xuntos. Mellor non tirar da cadea.', 'Un cuento para leer juntos. Mejor no tirar de la cadena.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={}, ruidos_despois={'cadea': ('Glu, glu, glu…', 'Glu, glu, glu…'), 'poza': ('Plic.', 'Plic.'), 'sombreiro': ('Plop!', '¡Plop!')},
    rematada={'fondo': 'v0 v1 v2', 'proba': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras,
    meta=(('O tapón que sostiña o mar | Un conto para ler xuntos', 'O tapón que sostiña o mar, un conto ilustrado para ler xuntos e baixar ata o fondo. Unha nena atopa na praia un tapón de bañeira, tira da cadea e o mar empeza a marchar.'),
          ('El tapón que sujetaba el mar | Un cuento para leer juntos', 'El tapón que sujetaba el mar, un cuento ilustrado para leer juntos y bajar hasta el fondo. Una niña encuentra en la playa un tapón de bañera, tira de la cadena y el mar empieza a irse.')),
    compartir=('Portada do conto: unha nena tira da cadea dun tapón coral que sostén un mar turquesa, e un polbo mírao desde dentro', 'Portada del cuento: una niña tira de la cadena de un tapón coral que sujeta un mar turquesa, y un pulpo lo mira desde dentro'),
    cor='#4fa9a8')
