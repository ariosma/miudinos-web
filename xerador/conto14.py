"""«O tesouro que quería que o atopasen»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

O cofre leva os ollos na tapa e a boca na pechadura: ao abrilo, a cara estírase coma un bocexo. As asas de corda fanlle de brazos.
A capitá leva as lentes no sombreiro ata que lle caen dentro do cofre, na páxina da merenda; por iso non ve nada.
Orixe do cofre e da capitá: o centro da base, no chan.
"""
from libro import *
from conto3 import boca, calcetin, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import ceo_o, lonxe, zapatilla_r

_r = random.Random
_f = iter(range(1, 99999))
NOG, NOG_E, NOG_C, NOG_D = '#a5623a', '#7f4526', '#bf7f50', '#4a2a1c'  # a madeira do cofre
OURO, OURO_E, OURO_C = MOST, MOST_E, '#f8d583'
AR, AR_E, AR_C = '#ecd09a', '#d2ae74', '#f6e2b8'  # a area
CORDA, CORDA_E = '#c08a4c', '#8f5f31'
CASACA, CASACA_E, SOMB, SOMB_E = '#2f666c', '#244f56', '#21434e', '#17323a'
CANA, CANA_E = '#f1efe4', '#c9cdc2'  # o pelo branco da capitá
FOLLA, FOLLA_E = '#8fa56b', '#6f8551'
TELLA, TELLA_E, TELLA_C = '#a8483a', '#8a372c', '#c2604a'
butt = ' style="stroke-linecap:butt"'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k14_{i}">{forma}</clipPath><g clip-path="url(#k14_{i})"{extra}>{dentro}</g>'


def berro(x, y, texto, t, rot=0, cor='#d9543a', cls='despois tarde berro'):
    """Un ruído que queda escrito."""
    return g(ruido(x, y, texto, t, cor, rot).replace('<text ', f'<text paint-order="stroke" stroke="{NATA}" stroke-width="{n1(t * .17)}" stroke-linejoin="round" '), cls)


# ====================== O cofre ======================
def asa(lado, man=None, cls=''):
    """Un brazo de corda. man: (cx, cy, x, y), por onde pasa e onde remata; sen ela, colga."""
    x = 110 * lado
    d = f'M{x} -84C{x + 34 * lado} -90 {x + 34 * lado} -36 {x + 4 * lado} -42' if man is None else 'M{} -80Q{} {} {} {}'.format(x, *man)
    s = liña(d, CORDA, 11) + liña(d, CORDA_E, 3, ' stroke-dasharray="1 9"')
    if man:
        s += C(man[2], man[3], 11, 'none', f' stroke="{CORDA}" stroke-width="8"')
    return g(s + C(x, -80, 9, OURO_E) + C(x, -80, 5, OURO_C), cls)


def cara_t(como='abertos', b='chave', dx=0, dy=0, cellas=0, k=1.5):
    """As dúas partes da cara: a da tapa e a da pechadura."""
    arriba = ollos(0, -150, 32, 23, como, dx, dy, NOG, T) + ''.join(liña(f'M{n1(q * 14)} {n1(-182 - cellas)}L{n1(q * 52)} {n1(-182 + cellas * .7)}', NOG_D, 7) for q in (-1, 1))
    abaixo = C(0, -92, 7.5, NOG_D) + P('M-4-90H4L7-72H-7Z', NOG_D) if b == 'chave' else boca(0, -88, b, k, NOG_D)
    return arriba, abaixo


def cofre(*lista, nome='cofre', abre=0, dentro='', esq=None, der=None, cls_e='', cls_d='', diante=''):
    """lista: as caras, cada unha feita con `cara_t`. abre: canto está levantada a tapa. dentro: o que asoma cando está aberta."""
    unha = lambda i, q: lista[0][i] if len(lista) == 1 else caras(q, *(c[i] for c in lista))
    d = 'M-116-106V-142C-116-182-74-198 0-198S116-182 116-142V-106Z'
    tapa = P('M-112-118H112L106 0H-106Z', NOG_D) + P('M-112-112H112L111-96H-111Z', NOG_E)
    tapa += corta(P(d, '#000'), R(-120, -200, 240, 96, NOG) + liña('M-120-172H120M-120-140H120', NOG_E, 4, ' opacity=".55"') + P('M66-200H120V-104H84V-146C84-176 78-190 66-200Z', NOG_E, ' opacity=".55"') + R(-92, -200, 24, 96, OURO) + R(68, -200, 24, 96, OURO) + R(86, -200, 6, 96, OURO_E) + R(-74, -200, 6, 96, OURO_E))
    tapa += unha(0, nome) + R(-122, -122, 244, 18, OURO, 7) + R(-118, -111, 236, 6, OURO_E, 3) + ''.join(C(x, -114, 3, OURO_C) for x in (-106, -80, -48, 48, 80, 106))
    s = ''.join(P(f'M{x - 17}-16H{x + 17}L{x + 13} 0H{x - 13}Z', NOG_E) for x in (-84, 84))
    s += g(tapa, 'tapa-e', f' style="transform:translateY({-abre}px)"') + (g(dentro, 'dentro-e') if dentro else '')
    corpo_ = 'M-114-106H114L106-10H-106Z'
    s += P(corpo_, NOG) + corta(P(corpo_, '#000'), liña('M-120-74H120M-120-42H120', NOG_E, 4, ' opacity=".55"') + P('M94-110H120V0H84Z', NOG_E, ' opacity=".55"') + P('M-92-110H-68L-65 0H-87Z', OURO) + P('M68-110H92L87 0H65Z', OURO) + P('M86-110H92L87 0H82ZM-74-110H-68L-65 0H-70Z', OURO_E) + R(-120, -20, 240, 12, OURO_E))
    s += liña('M-54-58h20M30-26h26M-40-26h10', NOG_C, 4)
    s += C(-46, -86, 9, CORAL, ' opacity=".6"') + C(46, -86, 9, CORAL, ' opacity=".6"')
    s += R(-29, -114, 58, 60, OURO_E, 13) + R(-29, -116, 58, 56, OURO, 13) + ''.join(C(x, y, 2.6, OURO_E) for x in (-21, 21) for y in (-108, -68)) + unha(1, nome)
    return g(s + asa(-1, esq, cls_e) + asa(1, der, cls_d) + diante, 'corpo-c')


# ====================== A capitá ======================
def lentes(vidro=True, c=CORAL_E):
    """Orixe: a ponte."""
    return (C(-12, 0, 10.5, '#dff0ec', ' opacity=".75"') + C(12, 0, 10.5, '#dff0ec', ' opacity=".75"') if vidro else '') + ''.join(f'<circle cx="{x}" cy="0" r="10.5" fill="none" stroke="{c}" stroke-width="3.6"/>' for x in (-12, 12)) + liña('M-3-2Q0-5 3-2M-22-2l-5-2M22-2l5-2', c, 3.4)


def sombreiro(con_lentes=False):
    """Un sombreiro de tres picos cunha vieira. Orixe: o centro da testa."""
    s = P('M20-46C34-86 66-92 76-72 66-58 48-60 26-36Z', CORAL) + liña('M24-42C38-66 54-74 68-74', '#f3a58c', 3)
    s += P('M-54-10C-50-32-36-38-27-32-28-64-14-70 0-70S28-64 27-32C36-38 50-32 54-10 32-24-32-24-54-10Z', SOMB) + P('M13-66C22-60 26-48 25-31 36-37 49-31 53-11 46-16 34-19 20-20 24-36 22-54 13-66Z', SOMB_E, ' opacity=".6"')
    s += liña('M-54-10C-32-24 32-24 54-10', OURO, 5)
    s += G(0, -44, P('M-4 11-14 1C-16-10-7-16 0-16S16-10 14 1L4 11Z', NATA) + liña('M0 8V-11M-3 7-8-7M3 7 8-7', CORAL, 1.8), 1)
    return s + (G(0, -25, lentes()) if con_lentes else '')


def testa_c(dx=0, b='sorriso', como='abertos', leva='', cellas=0):
    """leva: 'sombreiro' se ten as lentes enriba do sombreiro; 'postas' se por fin as leva."""
    s = ''.join(C(q * x, y, r, c) for q in (-1, 1) for x, y, r, c in ((30, 21, 11, CANA_E), (25, 33, 9, CANA_E), (27, 5, 13, CANA), (31, 19, 9, CANA), (26, 30, 7, CANA)))
    c = cabeza(P2, '', CANA, dx=dx, boca=b, ollos='pechados' if como == 'pechados' else 'abertos')
    if como == 'engurra':  # cos ollos apertados, coma quen non ve
        c = c.replace(C(-9 + dx, 0, 2.8, T), liña(f'M{dx - 13} 1h8', T, 3.2)).replace(C(9 + dx, 0, 2.8, T), liña(f'M{dx + 5} 1h8', T, 3.2))
    s += c
    if leva == 'postas':
        s += C(-12, 0, 10.5, '#eef6f2') + C(12, 0, 10.5, '#eef6f2') + ''.join(C(x + dx * .45, 0, 6, T) + C(x + dx * .45 - 2, -2.4, 1.9, NATA) for x in (-12, 12)) + lentes(False)
    s += elipse(dx * 1.3, 7, 5, 4, '#a3683f')
    s += '' if leva == 'postas' else ''.join(liña(f'M{n1(dx * .8 + q * 5)} {n1(-11 - cellas)}Q{n1(dx * .8 + q * 11)} {n1(-15 - cellas * .4)} {n1(dx * .8 + q * 16)} {n1(-10 + cellas * .5)}', CANA, 4) for q in (-1, 1))
    return s + sombreiro(leva == 'sombreiro')


def capita(esq, der, *testas, pernas=True, diante='', nome='capita'):
    """esq e der: control e man de cada brazo. testas: unha ou varias `testa_c`."""
    s = ''
    if pernas:
        s += liña('M-12-36V-16M12-36V-16', NATA, 14) + liña('M-19-27h14M5-27h14', CORAL, 4, butt)
        s += ''.join(f'<g transform="scale({q} 1)">' + P('M4-22H22V-14C32-12 37-7 37 0H4Z', T) + R(2, -25, 22, 7, '#35525a', 3) + '</g>' for q in (-1, 1))
    s += P('M-22-82a22 17 0 0 1 44 0L36-24Q0-14-36-24Z', CASACA) + P('M12-96a22 17 0 0 1 10 14L36-24Q26-20 14-19Z', CASACA_E, ' opacity=".7"')
    s += P('M-9-94H9L7-20H-7Z', NATA) + liña('M-9-92-8-20M9-92 8-20', OURO, 3) + ''.join(C(q * 15, y, 2.6, OURO) for q in (-1, 1) for y in (-72, -42)) + P('M-28-62H28L30-50H-30Z', CORAL) + R(-7, -63, 14, 14, OURO, 3) + R(-3, -59, 6, 6, CORAL_E, 1)
    s += P('M-18-94Q0-82 18-94L12-80 0-74-12-80Z', CORAL_E)
    s += brazo(-19, -82, *esq, CASACA, P2, 14) + brazo(19, -82, *der, CASACA, P2, 14)
    return s + G(0, -119, testas[0] if len(testas) == 1 else caras(nome, *testas)) + diante


def tubo():
    """O tubo de ver lonxe. Orixe: o extremo fino, que é por onde se mira. Medra cara á dereita."""
    s = R(-2, -7, 38, 14, OURO_E, 3) + R(32, -10, 38, 20, NOG, 3) + R(66, -14, 40, 28, NOG, 4) + R(66, 4, 40, 10, NOG_E, 4) + R(32, 3, 34, 7, NOG_E)
    return s + R(28, -12, 8, 24, OURO, 3) + R(62, -16, 9, 32, OURO, 3) + R(100, -18, 10, 36, OURO, 4) + R(-6, -9, 8, 18, OURO, 3)


# ====================== A praia ======================
def praia(ceo, y=430, mar='#8fc6c8', onda='#c3e2e0', m1='#c9c79a', m2='#b0b486', sol=None, vila=True, ar=AR, ar_e=AR_E, ar_c=AR_C, semente=5, beira=72):
    """Ceo, ría e area. y: o horizonte; a area empeza `beira` máis abaixo."""
    r = _r(semente)
    s = ceo_o(ceo) + (C(sol[0], sol[1], sol[2], sol[3]) if sol else '') + lonxe(y, mar, m1, m2, vila, onda)
    a = y + beira
    d = f'C-900 {a - 14}-300 {a + 12} 200 {a}S900 {a - 12} 1300 {a + 4} 2100 {a + 8} 2700 {a - 6}'
    s += liña(f'M-1500 {a - 5}{d}', '#f3f7ee', 12, f' transform="translate(0 -6)"') + P(f'M-1500 {a}{d}V1000H-1500Z', ar)
    s += liña(''.join(f'M{r.randint(-420, 1600)} {r.randint(a + 26, 698)}q{q} -7 {2 * q} 0' for q in (r.randint(10, 24) for _ in range(20))), ar_e, 4, ' opacity=".6"')
    return s + ''.join(C(r.randint(-420, 1600), r.randint(a + 20, 698), r.randint(2, 4), (ar_e, ar_c)[k % 2]) for k in range(34))


def barco(x, y, e=1, flip=False):
    """O da capitá, fondeado. Orixe: a liña da auga."""
    s = liña('M4-20V-124', MAD_E, 6) + P('M10-116Q64-84 58-34L10-30Z', NATA) + P('M-2-108Q-40-76-44-34L-2-30Z', '#f3e4c2') + R(24, -70, 16, 15, CORAL, 2) + liña('M22-62h20', NATA, 2)
    return G(x, y, s + P('M4-126 34-134 4-142Z', CORAL) + P('M-66-26H70L52 0H-48Z', TELLA) + liña('M-66-25H70', OURO, 6) + ''.join(C(q, -13, 4, NATA) for q in (-24, 2, 28)), e, flip=flip)


def palmeira(h=360, c=40):
    """Tan delgada que non serve para agocharse detrás. Orixe: o pé."""
    eixe = lambda t: (c * 1.5 * t * t, -h * t)
    pts = [eixe(k / 12) for k in range(13)]
    d = 'M' + 'L'.join(f'{n1(a)} {n1(b)}' for a, b in pts)
    s = liña(d, '#b98a5a', 22) + ''.join(liña(f'M{n1(a - 9)} {n1(b)}q9 7 18 0', '#93683d', 4) for a, b in pts[1:-1])
    x, y = pts[-1]
    folla_ = lambda r, e, cor: f'<path d="M0 0C24-52 92-70 150-30 138-34 128-30 122-24 112-32 102-28 96-20 86-30 74-26 68-16 58-24 44-18 40-6 28-12 12-8 0 0Z" fill="{cor}" transform="rotate({r}) scale({e} {abs(e)})"/>'
    f = folla_(14, 1, FOLLA_E) + folla_(-14, -1, FOLLA_E) + folla_(-28, .95, FOLLA) + folla_(28, -.95, FOLLA) + folla_(-66, .8, FOLLA_E) + folla_(38, .82, FOLLA) + folla_(-40, -.82, FOLLA)
    return s + G(n1(x), n1(y), g(f, 'folla-p') + C(-10, 10, 11, NOG_E) + C(11, 12, 12, NOG) + C(0, 22, 11, NOG_E))


def rochas(marcas=False):
    s = P('M-92 4C-100-40-74-84-28-92 20-98 58-74 78-38 88-18 92-4 90 4Z', '#8f9a92') + P('M12-94C44-88 66-66 78-38 88-18 92-4 90 4H40C54-30 44-70 12-94Z', '#717d77')
    if marcas:  # os anos que leva contados
        s += liña(''.join(f'M{x + k * 6} {y}v15' for x, y in ((-66, -40), (-28, -72), (-32, -46), (6, -58), (4, -30), (-68, -18), (-30, -18)) for k in range(4)) + ''.join(f'M{x - 4} {y + 13}l26-11' for x, y in ((-66, -40), (-28, -72), (-32, -46), (6, -58), (4, -30), (-68, -18))), '#f1efe4', 2.6)
    return s


def burato(w=190, h=46):
    """Un burato na area. Orixe: o centro."""
    return elipse(0, 2, w / 2 + 16, h / 2 + 9, AR_E) + elipse(0, 0, w / 2, h / 2, '#8a6535') + P(f'M{-w / 2} 0A{w / 2} {h / 2} 0 0 1 {w / 2} 0A{w / 2} {n1(h / 2 - 12)} 0 0 0 {-w / 2} 0Z', '#6d4d27')


def no_burato(dentro, w=190, h=46):
    """O que está metido no burato: non se ve por debaixo do seu bordo."""
    return corta(P(f'M-600-900H600V0H{w / 2}A{w / 2} {h / 2} 0 0 1 {-w / 2} 0H-600Z', '#000'), dentro)


def morea(w, h, c=AR_C, e=AR_E):
    return P(f'M{-w / 2} 8C{n1(-w * .38)} 0 {n1(-w * .33)} {-h} 0 {-h}S{n1(w * .38)} 0 {w / 2} 8Z', c) + P(f'M{n1(w * .06)} {-h}C{n1(w * .3)} {n1(-h * .92)} {n1(w * .38)} 0 {w / 2} 8H{n1(w * .2)}C{n1(w * .28)} {n1(-h * .3)} {n1(w * .2)} {n1(-h * .8)} {n1(w * .06)} {-h}Z', e, ' opacity=".5"')


FRECHA_B = 'M-15-34H15V4H36L0 42-36 4H-15Z'


def bandeira(w=196, h=122):
    """Cunha frecha ben grande que apunta a quen está debaixo. Orixe: onde vai atada, arriba á dereita."""
    d = f'M0 0C{-w * .3} 16 {-w * .6} -14 {-w} 4L{-w + 12} {h / 2} {-w} {h + 4}C{-w * .6} {h - 14} {-w * .3} {h + 16} 0 {h}Z'
    return P(d, CORAL) + corta(P(d, '#000'), P(f'M{-w * .36} -20C{-w * .2} 30 {-w * .3} 80 {-w * .22} {h + 20}H0V-20Z', CORAL_E, ' opacity=".45"')) + G(-w / 2 - 2, h / 2 - 2, P(FRECHA_B, NATA), 1.05)


def pancarta_pau(y0, y1):
    return liña(f'M0 {y0}V{y1}', MAD_E, 11) + C(0, y1, 9, OURO)


# ---------- 0. Portada ----------
def l0(l, alt):
    s = ceo_o(TELLA) + C(676, 404, 250, TELLA_C) + C(676, 404, 196, '#d98150') + C(676, 404, 144, '#efb35a')
    s += nube(330, 176, .8, TELLA_C) + nube(1080, 210, 1.1, TELLA_C)
    s += lonxe(498, '#7c3a35', TELLA_E, '#94402f', False, '#b85a48') + liña('M596 520h160M620 540h112M640 560h60', '#efb35a', 6, ' opacity=".75"')
    r = _r(3)
    s += P('M-1500 590C-600 560 100 600 560 580S1500 566 2700 590V1000H-1500Z', '#dcae6c') + P('M-1500 636C-500 610 220 650 640 626S1700 612 2700 640V1000H-1500Z', '#ecc684')
    s += liña(''.join(f'M{r.randint(-300, 1500)} {r.randint(650, 696)}q14-7 28 0' for _ in range(18)), '#cf9d58', 4)
    s += G(1120, 610, palmeira(320, 34), .94)
    cap = capita((-40, -66, -34, -44), (50, -88, 50, -112), testa_c(7, 'o', cellas=2), diante=G(122, -120, tubo(), 1, flip=True))
    s += G(866, 632, g(cap, 'busca-c'), 1.36)
    ch = cofre(cara_t('abertos', 'o', dx=9, dy=-4, cellas=7, k=1.6), esq=(-168, -118, -152, -190), der=(172, -116, 158, -196), cls_e='sauda', cls_d='sauda s2', abre=8)
    s += G(636, 682, g(ch, 'protagonista'), 1.12) + P('M420 700C470 650 560 660 640 654S810 648 868 700V760H420Z', '#f0cf92') + liña('M510 684q16-8 32 0M716 686q16-8 32 0', '#cf9d58', 4)
    s += G(1040, 690, cangrexo(-2, 'aberta'), .6)
    return lamina(s, alt, (452, 292, 584, 398), (432, 214, 640, 480))


# ---------- 1. Desenterralo ----------
def l1(l, alt):
    s = praia('#fbe0b4', 384, sol=(470, 262, 58, '#fff3d2'), beira=60) + nube(760, 190, .9) + nube(300, 150, .7)
    s += G(1010, 560, palmeira(330, -36), 1.05) + G(332, 604, rochas(True), 1.06)
    s += G(610, 650, elipse(0, 2, 190, 22, AR_E))
    s += G(610, 650, g(cofre(cara_t('pechados', 'recta', cellas=3), cara_t('medio', 'chave', dy=-2, cellas=2), cara_t('abertos', 'chave', dy=-3, cellas=6), cara_t('felices', 'sorriso', cellas=5, k=1.9)), 'sae'), 1.22)
    area = morea(600, 262) + liña('M-120-120q12-7 24 0M20-190q12-7 24 0M60-90q12-7 24 0M-40-60q12-7 24 0M-170-40q12-7 24 0M150-36q12-7 24 0M-60-168q12-7 24 0', AR_E, 4)
    s += G(610, 664, g(area, 'morea-1', ' style="transform:scale(1.2,.1)"')) + G(400, 680, g(morea(190, 78), 'lado-1')) + G(834, 684, g(morea(210, 88), 'lado-1'))
    s += G(842, 612, g(cangrexo(-3, 'sorriso'), 'mira-c'), .5)
    return lamina(s, alt, (298, 200, 640, 500))


# ---------- 2. O mapa ----------
def mapa():
    """Orixe: o centro."""
    d = 'M-116-78-60-84 0-77 58-84 117-76 112-20 118 30 113 80 54 74-4 82-62 75-118 81-112 22-119-30Z'
    s = P(d, '#f6e4ba') + corta(P(d, '#000'), P('M-130-90H-40C-70-50-96-40-88 0-82 36-40 50-30 90H-130Z', AUGA) + P('M130 96H40C50 70 86 66 130 40Z', AUGA) + liña('M-60-90V90M0-90V90M60-90V90', '#e0c98e', 3))
    s += P('M-34 14 0-44 18-18 30-32 58 14Z', SALVIA) + P('M-10-28 0-44 9-31 3-26-2-31Z', NATA)
    s += liña('M-54 52C-20 66 6 34 34 42', '#a8432a', 5, ' stroke-dasharray="9 11"') + liña('M62 30 86 54M86 30 62 54', '#d9543a', 9)
    s += liña('M88 14Q84-8 92-26', MAD_E, 6) + P('M92-28C70-46 62-30 60-22 72-30 84-28 92-26 100-32 110-28 116-18 116-34 104-44 92-28ZM92-28C88-44 76-54 68-50 80-46 88-36 92-28 98-44 108-50 114-46 104-42 96-36 92-28Z', FOLLA_E)
    s += G(-88, -34, P('M-16 0H16L10 9H-10Z', CORAL_E) + P('M0-24V-3H-13Z', NATA) + P('M3-20V-3H12Z', NATA)) + C(-28, -58, 9, OURO)
    return s + G(-80, 48, C(0, 0, 14, NATA) + P('M0-12 4 0H-4Z', '#d9543a') + P('M0 12 4 0H-4Z', T))


def l2(l, alt):
    s = praia('#cfe6df', 392, sol=(860, 210, 48, '#fdf3d0'), beira=64) + nube(420, 168, .8) + barco(330, 448, .9)
    s += G(1080, 570, palmeira(320, 30))
    s += G(806, 668, g(cofre(cara_t('abertos', 'o', dx=-10, dy=-4, cellas=6, k=1.7), cara_t('pratos', 'o', dx=-10, dy=-5, cellas=9, k=1.7), nome='cofre'), 'asubia'), .84)
    s += g(ruido(708, 470, 'fiuuu', 40, '#a8432a', -14, 'fiu') + ruido(646, 420, 'fiuuu', 28, '#a8432a', -6, 'fiu f2'), 'fius')
    cap = capita((-52, -86, -66, -66), (52, -86, 66, -66), testa_c(0, 'o', leva='sombreiro', cellas=2), testa_c(0, 'sorriso', leva='sombreiro'))
    e, x, y = 1.7, 486, 672
    s += actor('capita', ((x, y, 0, e), (x, y - 188 * e, 180, e)), cap)
    s += actor('mapa', ((x, y - 66 * e, 180, 1), (x, y - 122 * e, 0, 1)), mapa())
    # quen non perde detalle
    s += G(486, y - 188 * e - 4, g(gaivota_c(), 'despois tarde pousa'), .44)
    return lamina(s, alt, (330, 196, 584, 490))


# ---------- 3. A bandeira ----------
def l3(l, alt):
    s = praia('#f8d0b2', 420, '#93c3c2', '#c6e0da', sol=(852, 236, 62, '#fff0cc'), beira=70) + nube(330, 220, .8, '#fdeee0') + barco(1010, 470, .7)
    s += G(238, 600, palmeira(330, -30))
    x, y, e = 604, 674, .94
    s += g(P('M452 690C470 664 560 656 640 660S760 676 764 690 640 704 590 704 440 704 452 690Z', AR_E), 'despois sombra')
    pau = x + 138 * e
    s += G(pau, y, pancarta_pau(0, -508)) + G(pau, 176, g(bandeira(), 'bandeira-3'))
    s += G(x, y, g(cofre(cara_t('abertos', 'sorriso', dx=8, dy=-8, cellas=6, k=1.7), cara_t('medio', 'recta', dx=-10, dy=-6, cellas=-3, k=1.6), der=(150, -96, 138, -120), diante=g(G(52, -108, lentes(), .95, rot=64), 'despois tarde')), 'esmaga'), e)
    # antes: mira para o outro lado; despois: senta enriba
    s += G(404, 676, g(capita((-52, -92, -30, -124), (40, -60, 34, -44), testa_c(-6, 'o', leva='sombreiro', cellas=2)), 'antes tarde busca-c'), 1.3)
    bocata = G(38, -88, P('M-22 0C-24-12 20-14 22 0Z', '#e0a95c') + R(-23, -1, 46, 5, FOLLA, 2) + R(-22, 3, 44, 4, CORAL, 2) + P('M-22 7H22Q20 16 0 16T-22 7Z', '#c98d44'))
    s += G(x - 60 * e, n1(y - 198 * e + 36), g(capita((-46, -64, -44, -34), (42, -66, 26, -86), testa_c(2, 'sorriso', 'pechados'), diante=bocata), 'despois tarde senta'), 1.12)
    return lamina(s, alt, (330, 158, 586, 532))


# ---------- 4. A cruz ----------
CRUCES = ((410, 420, 124, 56), (512, 512, 190, 84), (610, 626, 390, 116))


def cruz(x, y, w, h, t):
    a = f'M{n1(x - w / 2)} {n1(y - h / 2)}Q{x} {n1(y + 4)} {n1(x + w / 2)} {n1(y + h / 2)}'
    b = f'M{n1(x + w / 2)} {n1(y - h / 2)}Q{x} {n1(y + 4)} {n1(x - w / 2)} {n1(y + h / 2)}'
    trazo = lambda d, c, w: f'<path class="trazo" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="{n1(w)}"/>'
    return ''.join(trazo(d, AR_C, t * 1.5) for d in (a, b)) + ''.join(trazo(d, '#bb8a4a', t * .9) for d in (a, b))


def vasoira():
    """Orixe: onde toca o chan."""
    return liña('M0-44 10-214', MAD_E, 9) + P('M-10-56H14L34-2Q2 8-30-2Z', OURO) + P('M-10-56H14L18-44H-15Z', CORAL_E) + liña('M-6-38-14-4M4-38 4 0M12-38 22-4', OURO_E, 3)


def l4(l, alt):
    s = praia('#bfe2dd', 262, '#7fbcc2', sol=(420, 190, 40, '#fdf3d0'), beira=58, semente=8) + nube(860, 150, .8) + barco(640, 306, .62)
    s += G(1080, 440, palmeira(290, 30)) + G(212, 420, rochas(), .8)
    s += ''.join(g(cruz(*q, t), f'risco x{k} antes tarde') for k, (q, t) in enumerate(zip(CRUCES, (11, 18, 28)), 1))
    # antes, a capitá mira para o mar
    s += G(840, 378, g(capita((-34, -60, -32, -44), (50, -92, 28, -124), testa_c(6, 'o', cellas=2)), 'antes tarde busca-c'), .72)
    pao = G(150, -30, liña('M-6-52 4 28', MAD_E, 9))
    varrido = ''.join(liña(f'M{x} {y}q{w * .5} {-h} {w} 0', c, 7) for x, y, w, h, c in ((372, 610, 150, 26, AR_C), (392, 640, 170, 28, AR_E), (384, 668, 190, 28, AR_C), (420, 582, 120, 22, AR_E), (566, 684, 190, 26, AR_E), (572, 656, 210, 28, AR_C), (566, 628, 220, 28, AR_E), (584, 600, 190, 24, AR_C), (780, 672, 110, 18, AR_C), (786, 640, 100, 16, AR_E), (396, 548, 110, 18, AR_C), (392, 424, 70, 12, AR_E), (400, 444, 60, 10, AR_C)))
    s += g(varrido, 'despois tarde')
    s += actor('cofre', ((560, 470, 0, .64), (704, 506, 0, .74), (800, 556, 0, .84)), g(cofre(cara_t('abertos', 'sorriso', dx=-6, dy=9, cellas=-4, k=1.7), cara_t('pratos', 'O', dx=-10, dy=5, cellas=10, k=1.6), der=(158, -76, 150, -66), cls_d='risca', diante=''), 'chouta-c') + g(pao, 'risca'))
    s += G(466, 672, g(capita((-14, -52, 28, -62), (38, -66, 44, -92), testa_c(-3, 'recta', cellas=-3), diante=G(52, 0, vasoira(), .82, rot=-14)), 'despois tarde varre'), 1.5)
    s += G(338, 520, cangrexo(3, 'sorriso'), .46)
    return lamina(s, alt, (300, 206, 612, 494))


# ---------- 5. O tubo ----------
LENTE_5 = (664, 312, 124)


def l5(l, alt):
    s = praia('#e3e6bd', 440, '#a9cdbd', '#cfe4d6', '#c3c88f', '#b0b780', beira=64) + nube(330, 170, .8, '#f4f2d8') + G(1090, 600, palmeira(330, 26))
    x, y, e = 404, 678, 1.62
    cx, cy, r = LENTE_5
    # o que ve: todo pequeniño e lonxe
    vista = R(-900, -200, 1800, 220, '#cfe9ea') + R(-900, 4, 1800, 40, '#7fbcc2') + R(-900, 28, 1800, 260, AR_C) + nube(-6, -66, .34) + nube(150, -76, .3)
    vista += barco(236, 24, .34) + G(330, 66, G(0, 0, nena(1, (-40, -90, -44, -118), (34, -66, 36, -50), dict(boca='aberta'), dict(boca='aberta'))), .3) + G(-190, 70, cangrexo(0), .3)
    vista += G(0, 62, cofre(cara_t('abertos', 'O', cellas=9, k=1.6), esq=(-160, -110, -146, -180), der=(160, -110, 146, -180)), .15)
    s += P(f'M530 480L{cx - 100} {cy + 72}L{cx + 40} {cy + 122}Z', NATA, ' opacity=".55"')
    s += C(cx, cy, r + 13, NOG) + C(cx, cy, r + 7, OURO) + corta(C(cx, cy, r, '#000'), G(cx, cy, g(vista, 'vista')))
    s += P(f'M{cx - 92} {cy - 46}Q{cx - 74} {cy - 82} {cx - 42} {cy - 98}', 'none', f' stroke="{NATA}" stroke-width="9" opacity=".8"')
    s += G(x, y, capita((-36, -62, -28, -44), (54, -72, 58, -106), testa_c(7, 'o', cellas=3), testa_c(7, 'aberta', cellas=2), diante=g(G(122, -120, tubo(), 1, flip=True), 'tubo-5')), e)
    s += G(792, 684, g(cofre(cara_t('pratos', 'O', dx=-9, dy=-5, cellas=10, k=1.6), cara_t('medio', 'recta', dx=0, dy=3, cellas=-2, k=1.7), esq=(-164, -112, -146, -186), der=(164, -112, 146, -186), cls_e='sauda', cls_d='sauda s2'), 'brinca'), .8)
    return lamina(s, alt, (310, 174, 606, 516))


# ---------- 6. Apártate ----------
BUR = (520, 646)


def l6(l, alt):
    s = praia('#fbe8bb', 410, '#a8d0cc', '#cfe6e0', sol=(300, 230, 50, '#fff7de'), beira=68, semente=11) + nube(700, 176, .9) + barco(900, 452, .7) + G(1090, 590, palmeira(320, 30))
    x, y = BUR
    s += g(liña(f'M{x - 104} {y - 30}L{x + 104} {y + 34}M{x + 104} {y - 30}L{x - 104} {y + 34}', '#d9543a', 22), 'marca')
    # xa cava, xusto alí
    voa = ''.join(C(x + a, y + b, q, c) for a, b, q, c in ((-70, -250, 8, AR_E), (-94, -214, 11, AR), (-118, -262, 7, AR), (-134, -206, 13, AR_E), (-160, -238, 8, AR_E), (-168, -180, 11, AR), (-112, -166, 8, AR_E), (-190, -206, 6, AR_E), (-60, -200, 7, AR_E)))
    pa_ = G(-46, -118, liña('M0 0 34 76', MAD_E, 8) + P('M-4-4-22-16C-30-34-20-48-8-50 6-44 12-30 8-10Z', '#9aa7a6'))
    cap2 = capita((-46, -74, -32, -92), (16, -58, -12, -50), testa_c(-3, 'sorriso', cellas=-4), pernas=False, diante=pa_)
    s += g(G(x, y, burato(230, 54)) + g(G(x, y, no_burato(G(4, 56, g(cap2, 'cava-c'), 1.5), 230, 54)), '') + G(x - 170, y + 18, morea(150, 62)) + g(voa, 'voa'), 'despois tarde')
    s += actor('cofre', ((566, 662, 0, .9), (802, 662, 0, .9)), g(cofre(cara_t('abertos', 'recta', dx=-10, dy=-5, cellas=5, k=1.6), cara_t('forza', 'ondas', cellas=-4, k=1.5), cara_t('medio', 'recta', dx=-10, dy=2, cellas=-3, k=1.7)), 'chouta-c'))
    pala = G(-44, 0, liña('M0-28V-118', MAD_E, 8) + liña('M-10-120H10', MAD_E, 8) + P('M-14-34H14V-8Q8 4 0 6-8 4-14-8Z', '#9aa7a6'))
    s += G(372, 676, g(capita((-46, -78, -44, -98), (48, -84, 58, -70), testa_c(5, 'recta', cellas=-3), diante=pala), 'antes tarde aparta-c'), 1.5)
    return lamina(s, alt, (274, 190, 652, 506))


# ---------- 7. Pilleite ----------
def l7(l, alt):
    s = praia('#f6c19c', 420, '#d79f8c', '#f0c5ae', '#cf9a74', '#c08a68', sol=(610, 372, 84, '#fde2ae'), beira=68, semente=13) + nube(330, 200, .9, '#fbdcc4') + nube(980, 170, 1, '#fbdcc4')
    s += G(214, 600, palmeira(330, -28)) + G(1010, 600, rochas(), .9)
    x, y = 420, 652
    s += G(x - 128, y + 22, morea(150, 64)) + G(x, y, burato(210, 50))
    cap = capita((-50, -96, -52, -124), (50, -96, 52, -124), testa_c(0, 'recta'), testa_c(5, 'o', cellas=7), pernas=False)
    s += G(x, y, no_burato(actor('capita', ((0, 226, 0, 1.44), (0, 76, 0, 1.44)), cap), 210, 50))
    s += G(1010, 536, g(cangrexo(-3, 'aberta'), 'mira-c'), .6)
    s += actor('cofre', ((806, 672, 0, .92), (694, 672, 0, .92)), g(cofre(cara_t('abertos', 'recta', dx=-10, dy=2, cellas=-7, k=1.7), cara_t('felices', 'aberta', cellas=6, k=2), abre=34, esq=(-160, -96, -166, -64), der=(164, -112, 146, -190), cls_e='sinala', cls_d='sauda s2'), 'chouta-c'))
    s += ''.join(letras(k, a, 416, k, 76, '#a8432a', q, NATA) for k, a, q in (('1', 806, -8), ('2', 764, 5), ('3', 716, -5)))
    s += berro(604, 288, l('PILLEITE!', '¡TE PILLÉ!'), 92, -5)
    return lamina(s, alt, (300, 194, 624, 502))


# ---------- 8. A tapa ----------
def espada():
    return P('M-7 0-9-96 0-116 9-96 7 0Z', '#dfe6e0') + P('M0-116 9-96 7 0H0Z', '#b4c0bc') + liña('M-20 0H20', OURO, 9) + liña('M0 4V24', NOG_E, 10) + C(0, 29, 7, OURO)


def botella():
    return P('M-15 0V-46C-15-56-7-58-7-68V-84H7V-68C7-58 15-56 15-46V0Z', '#8fbdba') + R(-6, -96, 12, 14, MAD_E, 3) + R(-9, -42, 16, 30, '#f6e4ba', 3) + liña('M-11-46Q-10-54-6-58', NATA, 3)


def l8(l, alt):
    raios = ''.join(P(f'M640 520L{n1(640 + 1900 * math.cos(math.radians(a)))} {n1(520 + 1900 * math.sin(math.radians(a)))} {n1(640 + 1900 * math.cos(math.radians(a + 9)))} {n1(520 + 1900 * math.sin(math.radians(a + 9)))}Z', '#f6bd8c') for a in range(-178, 0, 18))
    s = praia('#efa878', 440, '#c98873', '#e6b39b', '#c4835f', '#b57555', sol=(250, 330, 60, '#fde0a8'), beira=62, vila=False, semente=17)
    s += corta(R(-1500, -900, 4200, 1310, '#000'), g(raios, 'despois raios-8'))
    e, x, y = 1.42, 670, 684
    trastes = G(-74, -108, paraugas(), 1.12, rot=-5) + G(80, -90, espada(), .86, rot=20) + G(-24, -114, calcetin(172, .6)) + G(36, -96, botella(), .95, rot=6)
    trastes += G(82, -108, zapatilla_r(), 1.3, rot=-14) + G(-82, -112, P('M-20 8C-24-14 20-14 20 8Z', TEAL) + R(-24, 4, 50, 8, TEAL_E, 4) + C(0, -10, 5, NATA), 1.05, rot=-8)
    trastes += R(-104, -112, 208, 30, NOG_D) + G(4, -136, g(lentes(), 'brilla-l'), 1.9, rot=-5)
    ch = cofre(cara_t('abertos', 'recta', dx=-6, dy=3, cellas=5, k=1.7), cara_t('felices', 'ondas', cellas=6, k=1.6), cara_t('abertos', 'sorriso', dx=-9, dy=6, cellas=7, k=1.8), abre=104, dentro=trastes)
    s += G(x, y, ch, e)
    s += G(380, 684, g(capita((-42, -60, -34, -46), (54, -84, 62, -74), testa_c(6, 'recta', 'engurra', cellas=1), testa_c(6, 'o', cellas=6)), 'espreita-c'), 1.56)
    return lamina(s, alt, (296, 226, 566, 470))


# ---------- 9. As lentes ----------
def l9(l, alt):
    raios = ''.join(P(f'M560 470L{n1(560 + 2100 * math.cos(math.radians(a)))} {n1(470 + 2100 * math.sin(math.radians(a)))} {n1(560 + 2100 * math.cos(math.radians(a + 9)))} {n1(470 + 2100 * math.sin(math.radians(a + 9)))}Z', '#fbe6c0') for a in range(0, 360, 18))
    s = praia('#f3bf8a', 470, '#d9a184', '#efc6a8', '#cf9a74', '#c08a68', beira=60, vila=False, semente=19) + g(ceo_o('#f6cd8f') + raios, 'despois tarde raios-9')
    s += P('M-1500 640C-500 610 200 650 700 630S1900 616 2700 640V1000H-1500Z', AR) + liña('M300 676q16-8 32 0M560 688q16-8 32 0M980 680q16-8 32 0', AR_E, 5)
    ex, x, y = 3, 424, 790
    s += G(x, y, g(capita((-50, -60, -46, -30), (48, -62, 50, -40), testa_c(5, 'recta', 'engurra', cellas=0), testa_c(5, 'aberta', leva='postas', cellas=6)), 'pasmo'), ex)
    s += G(792, 684, g(cofre(cara_t('abertos', 'ondas', dx=-10, dy=-6, cellas=7, k=1.6), cara_t('felices', 'aberta', cellas=6, k=2), esq=(-150, -128, -134, -120), cls_e='ofrece'), 'brinca'), 1.3)
    s += actor('lentes', ((602, 512, -8, 2.7), (x, y - 119 * ex, 0, ex)), g(lentes(), 'antes tarde brilla-l') + g(lentes(False), 'despois tarde'))
    s += berro(l(748, 744), 326, l('ATOPEITE!', '¡TE ENCONTRÉ!'), l(62, 46), -5)
    return lamina(s, alt, (264, 198, 672, 498))


# ---------- 10. O último tesouro ----------
def l10(l, alt):
    traz = f' stroke="{CART}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    oco = f'<path d="M-112-150-78-172 0-94 78-172 112-150 34-60 112 26 78 48 0-28-78 48-112 26-34-60Z"{traz} stroke-width="5.5" stroke-dasharray="16 12"/><path d="M-330 34C-290 74-230-4-176 6S-140 40-122 34"{traz} stroke-width="5" stroke-dasharray="3 17" opacity=".7"/>'
    oco = f'<svg class="debuxo" data-accion="452 380 296 246" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 566, oco, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    # conta cos ollos pechados. Case
    un = ollos(-32, -150, 0, 23, 'pechados', 0, 0, NOG, T) + ollos(32, -150, 0, 23, 'medio', 5, 5, NOG, T) + liña('M-52-178-14-182M14-190 52-184', NOG_D, 7)
    conta = (un, boca(0, -88, 'o', 1.6, NOG_D))
    ch = G(112, 226, cofre(conta, der=(150, -110, 134, -150)), .92) + ''.join(ruido(a, b, k, t, '#a8432a', q, 'numero') for k, a, b, t, q in (('1', 208, 60, 34, -10), ('2', 238, 38, 30, 4), ('3…', 270, 24, 26, 10)))
    cap = G(118, 306, capita((-40, -62, -20, -60), (40, -62, 20, -60), testa_c(-5, 'sorriso', leva='postas')), 1.5) + G(116, 312, liña('M0 0V-330', '#b98a5a', 30) + liña(''.join(f'M-13 {-k * 30 - 14}q13 9 26 0' for k in range(11)), '#93683d', 5))
    ga = G(92, 116, gaivota_c(), .8)
    cr = G(66, 96, cangrexo(0), 1)
    ne = G(74, 190, nena(1.3, (-44, -86, -28, -112), (44, -86, 28, -112), dict(boca='aberta'), dict(boca='aberta')))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-cofre", 290, 236, ch)}{beira("b-capita", 210, 300, cap)}{beira("b-gaivota", 170, 118, ga)}{beira("b-cangrexo", 132, 100, cr)}{beira("b-nena", 150, 136, ne)}</div>'


# ====================== Miniaturas ======================
def mini():
    """O cofre en pequeno, para acompañar a ligazón da portada."""
    s = P('M-116-96V-142C-116-182-74-198 0-198S116-182 116-142V-96Z', NOG) + P('M-114-106H114L106 0H-106Z', NOG_E) + R(-94, -190, 26, 190, OURO) + R(68, -190, 26, 190, OURO) + R(-122, -120, 244, 20, OURO, 8) + C(-32, -150, 27, NATA) + C(32, -150, 27, NATA) + C(-28, -148, 14, T) + C(36, -148, 14, T) + R(-30, -114, 60, 60, OURO, 14) + C(0, -84, 11, NOG_D)
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(23, 38, g(s, "curiosa"), .18), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: o cofre, facendo sinais."""
    s = R(0, 0, 200, 259, TELLA) + C(100, 118, 76, '#d98150') + C(100, 118, 54, '#efb35a') + P('M0 196C50 184 120 202 200 190V259H0Z', AR)
    return s + G(100, 236, cofre(cara_t('abertos', 'o', dy=-3, cellas=7, k=1.6), esq=(-160, -112, -146, -184), der=(160, -112, 146, -184), abre=6), .56)


def marcador():
    """O progreso: o cofre anda polo camiño de puntos do mapa ata a cruz."""
    d = P('M-10-10V-14Q-10-19 0-19T10-14V-10Z', NOG) + P('M-10-10H10L9-1H-9Z', NOG_E) + R(-8, -18, 2.6, 17, OURO) + R(5.4, -18, 2.6, 17, OURO) + R(-10.6, -11.6, 21.2, 2.4, OURO, 1) + C(-3, -14, 2.2, NATA) + C(3, -14, 2.2, NATA) + C(-2.5, -13.8, 1.2, T) + C(3.5, -13.8, 1.2, T) + R(-2.4, -11, 4.8, 5, OURO, 1.2)
    return f'<svg class="cofriño" viewBox="-14 -21 28 22" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha praia ao solpor. Un cofre con ollos, medio enterrado na area, fai sinais coas súas asas de corda. Unha capitá pirata mira para o outro lado cun tubo de ver lonxe collido do revés', 'Una playa al atardecer. Un cofre con ojos, medio enterrado en la arena, hace señas con sus asas de cuerda. Una capitana pirata mira hacia otro lado con un catalejo cogido del revés'), (), (), ()),
    ('area', 3, ('Unha praia baleira cunha morea grande de area. Na rocha do lado hai moitísimas raias, das de contar os anos', 'Una playa vacía con un gran montón de arena. En la roca de al lado hay muchísimas rayas, de las de contar los años'),
     ('Había cen anos que o tesouro estaba escondido na praia.', 'Hacía cien años que el tesoro estaba escondido en la playa.'), ('Desentérrao', 'Desentiérralo'),
     ('Escondérase demasiado ben.', 'Se había escondido demasiado bien.')),
    ('mapa', 1, ('Unha capitá pirata de pelo branco, coas lentes enriba do sombreiro, mira un mapa posto do revés. Detrás dela, o cofre asubía', 'Una capitana pirata de pelo blanco, con las gafas encima del sombrero, mira un mapa puesto del revés. Detrás de ella, el cofre silba'),
     ('Por fin chegou unha capitá. Traía un mapa, pero do revés.', 'Por fin llegó una capitana. Traía un mapa, pero del revés.'), ('Dálle a volta ao mapa', 'Dale la vuelta al mapa'),
     ('Do dereito tampouco o entendía. Así que se puxo ela do revés.', 'Del derecho tampoco lo entendía. Así que se puso ella del revés.')),
    ('bandeira', 1, ('O cofre suxeita un pau cunha bandeira a medio izar. A bandeira ten unha frecha que apunta cara a el. A capitá mira para o outro lado', 'El cofre sujeta un palo con una bandera a medio izar. La bandera tiene una flecha que lo señala. La capitana mira hacia el otro lado'),
     ('O tesouro puxo unha bandeira. Unha bandeira sempre se ve.', 'El tesoro se puso una bandera. Una bandera siempre se ve.'), ('Iza a bandeira', 'Iza la bandera'),
     ('—Que boa sombra! —dixo a capitá, e sentou enriba del a merendar.', '—¡Qué buena sombra! —dijo la capitana, y se le sentó encima a merendar.')),
    ('cruz', 3, ('O cofre leva un pau na asa para debuxar na area. A capitá, ao fondo, mira para o mar', 'El cofre lleva un palo en el asa para dibujar en la arena. La capitana, al fondo, mira hacia el mar'),
     ('Debuxou unha cruz na area. Despois, outra máis grande. E outra.', 'Dibujó una equis en la arena. Después, otra más grande. Y otra.'), ('Debuxa a cruz', 'Dibuja la equis'),
     ('—Quen riscou a praia? —dixo a capitá, e varreuna toda.', '—¿Quién ha pintado la playa? —dijo la capitana, y la barrió entera.')),
    ('tubo', 1, ('A capitá mira por un tubo de ver lonxe collido do revés. Diante dela, o cofre brinca e fai sinais. Nun círculo vese o que ve ela: todo moi pequeno', 'La capitana mira por un catalejo cogido del revés. Delante de ella, el cofre brinca y hace señas. En un círculo se ve lo que ve ella: todo muy pequeño'),
     ('A capitá tiña un tubo de ver lonxe. Tamén o collía do revés.', 'La capitana tenía un catalejo. También lo cogía del revés.'), ('Move o tubo', 'Mueve el catalejo'),
     ('—Vexo un tesouro! —berrou—. Pero está lonxísimo.', '—¡Veo un tesoro! —gritó—. Pero está lejísimos.')),
    ('aparta', 1, ('A capitá, cunha pa na man, faille ao cofre xestos para que se aparte. Debaixo do cofre asoma unha cruz vermella', 'La capitana, con una pala en la mano, le hace gestos al cofre para que se aparte. Debajo del cofre asoma una equis roja'),
     ('—Podes apartarte? —pediulle a capitá—. Busco un tesouro.', '—¿Puedes apartarte? —le pidió la capitana—. Busco un tesoro.'), ('Empuxa o cofre', 'Empuja el cofre'),
     ('E púxose a cavar onde estaba el.', 'Y se puso a cavar donde estaba él.')),
    ('busca', 1, ('O cofre, moi serio, mira para o burato que fixo a capitá. Do burato só asoma o seu sombreiro', 'El cofre, muy serio, mira el agujero que ha hecho la capitana. Del agujero solo asoma su sombrero'),
     ('O tesouro fartouse de esperar e púxose a buscala a ela.', 'El tesoro se hartó de esperar y se puso a buscarla a ella.'), ('Búscaa', 'Búscala'),
     ('—Pilleite! —berrou. Tardara tres segundos.', '—¡Te pillé! —gritó. Había tardado tres segundos.')),
    ('tapa', 1, ('A capitá, ao lado do cofre pechado, mírao con curiosidade', 'La capitana, al lado del cofre cerrado, lo mira con curiosidad'),
     ('—E ti que levas dentro? —preguntou a capitá.', '—¿Y tú qué llevas dentro? —preguntó la capitana.'), ('Tira da tapa', 'Tira de la tapa'),
     ('De ouro, nada. Había un paraugas, un calcetín… e as lentes da capitá.', 'De oro, nada. Había un paraguas, un calcetín… y las gafas de la capitana.')),
    ('lentes', 1, ('A capitá e o cofre, cara a cara. Ela engurra os ollos, que non ve nada; el ofrécelle unhas lentes coa asa', 'La capitana y el cofre, cara a cara. Ella entorna los ojos, que no ve nada; él le ofrece unas gafas con el asa'),
     ('A capitá tiña o tesouro diante do nariz e aínda non o vía.', 'La capitana tenía el tesoro delante de las narices y seguía sin verlo.'), ('Ponlle as lentes', 'Ponle las gafas'),
     ('—Atopeite! —berrou a capitá—. Agora escóndome eu.', '—¡Te encontré! —gritó la capitana—. Ahora me escondo yo.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha cruz. O cofre conta cun ollo medio aberto. Polos bordos asoman, mal escondidos, a capitá detrás dunha palmeira, a gaivota, o cangrexo e unha nena', 'Una página en blanco con el contorno de una equis. El cofre cuenta con un ojo medio abierto. Por los bordes asoman, mal escondidos, la capitana detrás de una palmera, la gaviota, el cangrejo y una niña'),
     ('O último tesouro non está aquí. Escondédevos vós. Quen conta ata dez?', 'El último tesoro no está aquí. Escondeos vosotros. ¿Quién cuenta hasta diez?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)


# «Te» vai pegado á palabra que segue: libro.js pon aí un espazo duro antes de buscar o ruído
def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](l, alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O tesouro que quería que o atopasen', 'El tesoro que quería que lo encontraran'),
    rotulo=('<span>O <b>tesouro</b></span> <span>que quería</span> <span>que o atopasen</span>', '<span>El <b>tesoro</b></span> <span>que quería que</span> <span>lo encontraran</span>'),
    subtitulo=('Un conto para ler xuntos. Se\u00a0o\u00a0vedes antes ca ela, berrade.', 'Un cuento para leer juntos. Si\u00a0lo\u00a0veis antes que ella, gritad.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados={}, ruidos={}, ruidos_despois={'busca': ('Pilleite!', '¡Te\u00a0pillé!'), 'lentes': ('Atopeite!', '¡Te\u00a0encontré!')}, rematada={}, marcador=marcador, mini=mini, tras=tras,
    meta=(('O tesouro que quería que o atopasen | Un conto para ler xuntos', 'O tesouro que quería que o atopasen, un conto ilustrado para ler xuntos e berrar que está detrás. Un cofre leva cen anos escondido nunha praia e fai de todo para que o vexa unha capitá moi despistada.'),
          ('El tesoro que quería que lo encontraran | Un cuento para leer juntos', 'El tesoro que quería que lo encontraran, un cuento ilustrado para leer juntos y gritar que está detrás. Un cofre lleva cien años escondido en una playa y hace de todo para que lo vea una capitana muy despistada.')),
    compartir=('Portada do conto: un cofre con ollos fai sinais desde a area mentres unha capitá pirata mira para o outro lado', 'Portada del cuento: un cofre con ojos hace señas desde la arena mientras una capitana pirata mira hacia otro lado'),
    cor=TELLA)
