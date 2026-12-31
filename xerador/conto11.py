"""«A nota que escapou da canción»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

A canción ten cinco notas, ti-ro-ri-ro-RI, e a que marcha é a última. A silueta da nota está nun só sitio, `SIL`: dela saen
a nota, o oco que deixa no papel e o contorno da páxina final. Orixe da nota: o centro da cabeza.
"""
from libro import *
from conto2 import can, de_noite, farol
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import lonxe

_r = random.Random
_f = iter(range(1, 99999))
FRAMB, FRAMB_E, FRAMB_C = '#b84f69', '#963b54', '#d98197'
NOTA_C, NOTA_E = '#efb440', '#cb8d20'
OUTRA, OUTRA_E = '#33606b', '#234953'
LENA, LENA_E, LENA_C = '#7a4f31', '#5b3a2c', '#a9743f'
LIÑA_P = '#b9a98a'  # as raias do papel
RUIDO_C = '#a8432a'
noite = lambda d, k=.5: de_noite(d, k, (16, 36, 58))
fondo = lambda c: R(-1500, -900, 4200, 1800, c)


def corta(forma, dentro):
    i = next(_f)
    return f'<clipPath id="k11_{i}">{forma}</clipPath><g clip-path="url(#k11_{i})">{dentro}</g>'


def berro(x, y, texto, t, cor=RUIDO_C, rot=0, cls='', borde='#fffaec'):
    return ruido(x, y, texto, t, cor, rot, cls).replace('<text ', f'<text paint-order="stroke" stroke="{borde}" stroke-width="{n1(t * .17)}" stroke-linejoin="round" ')


# ====================== A nota ======================
SIL = 'M21-19V-104Q21-110 26-110 31-110 31-104C35-84 66-78 63-40 62-30 57-23 54-21 57-43 48-57 31-62V-6C31 14 12 25-8 25-24 25-33 15-32 3-30-13-10-26 10-25 15-25 19-22 21-19Z'
SIL_2 = 'M21-19V-104Q21-110 26-110 31-110 31-104V-6C31 14 12 25-8 25-24 25-33 15-32 3-30-13-10-26 10-25 15-25 19-22 21-19Z'


def cara_n(como='abertos', b='sorriso', dx=0, dy=0, cellas=None, pel=NOTA_E, k=.9):
    s = C(-21, 7, 4.6, CORAL, ' opacity=".6"') + C(20, 4, 4.6, CORAL, ' opacity=".6"')
    s += ollos(-1, -5, 10.5, 9, como, dx, dy, pel, T) + boca(-1 + dx * .4, 9, b, k, T)
    return s if cellas is None else s + ''.join(liña(f'M{n1(-1 + q * 5)} {n1(-18 - cellas)}L{n1(-1 + q * 17)} {n1(-18 + cellas * .6)}', T, 3) for q in (-1, 1))


PES = {'': '', 'quietos': liña('M-11 22V42h-7M8 21V42h-7', T, 4.6), 'corre': liña('M-13 22-30 34-42 26M10 20 24 36 38 34', T, 4.6), 'colga': liña('M-11 22-13 38h-6M8 21 8 38h-6', T, 4.6)}
MANS = {'': '', 'arriba': liña('M-30 0-46-16M32-4 46 8', T, 4.4), 'cadris': liña('M-31 5-44 12-31 18M31 0 44 8 27 14', T, 4.4), 'baixas': liña('M-31 6-40 20M31 2 40 16', T, 4.4)}


def nota(cara=None, pes='', mans='', extra=''):
    """A nota que escapa. O rizo de arriba é o seu pelo."""
    s = PES[pes] + MANS[mans] + P(SIL, NOTA_C) + P('M31-8C31 14 12 25-8 25-17 25-24 22-28 16-6 20 17 8 21-14Z', NOTA_E, ' opacity=".7"') + P('M31-62C48-57 57-43 54-21 60-26 63-34 63-44 58-62 46-70 31-76Z', NOTA_E, ' opacity=".7"')
    return s + (cara_n() if cara is None else cara) + extra


def outra(como='abertos', b='sorriso', dx=0, dy=0):
    """Unha das catro que quedan."""
    return P(SIL_2, OUTRA) + P('M31-8C31 14 12 25-8 25-17 25-24 22-28 16-6 20 17 8 21-14Z', OUTRA_E) + ollos(-1, -5, 10.5, 8.6, como, dx, dy, OUTRA_E, NATA) + boca(-1 + dx * .4, 9, b, .9, NATA)


def oco(cor, beira=FRAMB, w=4, dash='9 8'):
    return P(SIL, cor) + f'<path d="{SIL}" fill="none" stroke="{beira}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round"/>'


# ====================== A partitura ======================
CLAVE = 'M2 44C0 58-18 54-14 42M2 44-7-46C-10-74 14-80 12-60 10-38-24-32-24-4-24 18 8 22 15 4 18-12 0-22-9-9-13 0-6 8 1 7'
XS, ALTURAS, SILABAS = (404, 506, 608, 710, 812), (66, 88, 44, 66, 22), ('ti', 'ro', 'ri', 'ro', 'RI!')
Y0, E_N = 266, .8  # a primeira raia e o tamaño das notas


def partitura(parede, ultima='', con_silabas=5, como=('abertos', 'o')):
    """O papel da canción, colgado dunha corda con dúas pinzas. ultima: o que hai no sitio da última nota."""
    s = liña('M-1500 150Q-400 196 330 178 610 190 890 178 1600 196 2700 150', MAD_E, 4)
    s += P(f'M316 180Q610 192 904 180L908 {Y0 + 146}Q760 {Y0 + 154} 610 {Y0 + 148}T312 {Y0 + 148}Z', '#fffdf4') + P(f'M904 180L908 {Y0 + 146}Q890 {Y0 + 148} 872 {Y0 + 149}L880 181Z', '#e9dcbd')
    s += ''.join(R(x, 166, 13, 34, LENA_C, 4) + R(x, 176, 13, 4, LENA_E) for x in (352, 856))
    s += liña(''.join(f'M330 {Y0 + k * 22}H890' for k in range(5)), LIÑA_P, 3) + G(352, Y0 + 50, liña(CLAVE, FRAMB, 6))
    for k in range(4):
        s += G(XS[k], Y0 + ALTURAS[k], g(caras(f'n{k + 1}', outra(como[0], 'recta'), outra(como[0], como[1])), f'n n{k + 1}'), E_N)
    s += G(XS[4], Y0 + ALTURAS[4], ultima or oco(parede), E_N)
    return s + ''.join(ruido(x - 3, Y0 + 138, SILABAS[k], 25 if k < 4 else 28, OUTRA if k < 4 else FRAMB, 0, f'silaba s{k + 1}') for k, x in enumerate(XS[:con_silabas]))


# ====================== A banda ======================
def pao(d, w, c=LENA):
    return liña(d, LENA_E, w + 3) + liña(d, c, w)


def anel(x, y, w, ang, c=NATA):
    return G(x, y, R(-w / 2, -5, w, 10, c, 4), rot=ang)


def cara_ga(como='abertos', b='sorriso', dx=0, dy=0, cellas=0, k=1.5):
    s = C(-56, -44, 11, CORAL, ' opacity=".5"') + C(54, -44, 11, CORAL, ' opacity=".5"') + ollos(-2, -74, 24, 17, como, dx, dy, TEAL_E, T) + boca(-2 + dx * .5, -38, b, k, T)
    return s + ''.join(liña(f'M{n1(-2 + q * 12)} {n1(-100 - cellas)}L{n1(-2 + q * 38)} {n1(-100 + cellas * .6)}', T, 5) for q in (-1, 1))


def gaita(cara):
    """O fol é a barriga e a cara. Orixe: o centro da base. O soprete remata en (82, -126)."""
    s = pao('M-44-106-92-226', 15) + pao('M-88-216-98-242', 22) + anel(-60, -146, 25, -22) + anel(-80, -196, 25, -22) + liña('M-60-146Q-20-130-8-166', MOST, 4) + C(-8, -164, 6, MOST) + P('M-14-162H-2L2-144H-18Z', MOST)
    s += pao('M-6-116-14-166', 11) + anel(-14, -166, 20, -9) + pao('M56-100 82-126', 9) + anel(60, -104, 20, 45)
    s += liña('M-72-34-126-2', LENA_E, 17) + liña('M-72-34-126-2', LENA, 13) + ''.join(C(n1(-86 - k * 10), n1(-25.7 + k * 5.9), 2.4, NATA) for k in range(4)) + anel(-80, -29, 23, 60) + P('M-120-16-142 0-132 14-112 0Z', LENA)
    s += P('M-90-56C-94-104-46-128 4-126 58-124 94-100 92-54 90-14 46 0 0 0-46 0-86-14-90-56Z', TEAL) + P('M40-120C74-112 94-90 92-54 90-14 46 0 0 0-14 0-28-1-40-4 30-8 84-40 40-120Z', TEAL_E, ' opacity=".7"')
    s += liña('M-62-94C-46-108-28-112-12-112', '#67a0a2', 6) + liña('M-74-14' + 'q6 14 12 1' + 'q6 13 12 1' * 3 + 'q6 12 12 0' * 5 + 'q6 11 12-1' * 3, MOST, 5)
    return s + cara


def pandeireta(r=44):
    s = C(0, 0, r, LENA_C) + C(0, 0, r - 8, '#fdf3dd') + P(f'M{n1(r * .5)} {n1(-r * .64)}A{r - 8} {r - 8} 0 0 1 {n1(-r * .3)} {n1(r * .76)}Q{n1(r * .6)} {n1(r * .5)} {n1(r * .5)} {n1(-r * .64)}Z', '#eadcb8')
    return s + ''.join(G(n1((r - 3) * math.cos(a * 1.0472 + .5)), n1((r - 3) * math.sin(a * 1.0472 + .5)), C(0, 0, 8, MOST_E) + C(-1, -1, 6.4, '#f8cf77') + C(-1, -1, 1.8, MOST_E)) for a in range(6))


POLBO_C, POLBO_E = '#e58f6f', '#cf7655'


def polbo(estado='aberto', b='sorriso', olla=0, dy=0, esq='M-34-42C-66-46-82-68-74-96', der='M34-42C62-44 80-62 70-92', man=''):
    """Orixe: o chan. man: o que leva na punta do brazo esquerdo."""
    t = lambda d, c=POLBO_C: liña(d, c, 15)
    s = t('M-14-24C-18-2-34 0-50-6', POLBO_E) + t('M14-24C18-2 34 0 50-6', POLBO_E) + t('M-32-30C-42-4-62-4-78-7-92-12-88-28-78-25') + t('M32-30C42-4 62-4 78-7 92-12 88-28 78-25')
    s += t(der) + P(CORPO_P, POLBO_C) + P('M26-124C48-108 50-72 40-36 34-16 0-12-18-18 22-26 38-70 26-124Z', POLBO_E, ' opacity=".6"') + ''.join(C(x, y, r, NATA, ' opacity=".55"') for x, y, r in ((-22, -112, 5), (-8, -120, 3.5)))
    s += C(-31, -48, 6.5, CORAL, ' opacity=".7"') + C(31, -48, 6.5, CORAL, ' opacity=".7"')
    s += ollos(0, -66, 16.5, 13, estado, olla, dy, POLBO_E, T) + boca(olla * .5, -44, b, 1.25, T)
    return s + man + t(esq)


def cuncha(c='#f3cfc0', e=FRAMB_C):
    return P('M0 20-8 16C-26 4-26-14-15-19-10-26-4-24 0-22 4-24 10-26 15-19 26-14 26 4 8 16Z', c) + liña('M0 14V-14M-4 13-14-9M4 13 14-9', e, 3)


def cangrexo_m(olla=0, b='sorriso'):
    """O cangrexo das cunchas, con lazo."""
    return cangrexo(olla, b) + G(-64, -86, cuncha(), .95, rot=-24, cls='cu') + G(64, -86, cuncha(), .95, rot=24, cls='cu') + G(0, -13, P('M0 0-15-8V8ZM0 0 15-8V8Z', FRAMB) + C(0, 0, 4, FRAMB_E))


def gaivota_s(folgos=0):
    """A gaivota que sopra: mira á esquerda. folgos: canto aire leva nas meixelas."""
    return G(0, 0, gaivota_c() + (G(50, -106, C(4, 13, 9 + folgos * 5, NATA) + C(4, 14, 5 + folgos * 3, CORAL, ' opacity=".55"')) if folgos else ''), 1.1, flip=True)


def tallo_b():
    return R(-52, -50, 104, 14, MAD_E, 7) + liña('M-34-38-42-4M34-38 42-4M-36-20H36', LENA_E, 9)


GA_X, GA_Y, PO_X, CR_X, GV_X = 652, 646, 384, 508, 842


def banda(po, ga, cr, folgos, cls_ga='fol'):
    """polbo, gaita, cangrexo e gaivota, sempre nos mesmos sitios."""
    s = G(GV_X + 6, 692, caixa(120, 58, impresa=False)) + G(GV_X, 634, folgos, cls='gv') + G(GA_X, 692, tallo_b()) + G(GA_X, GA_Y, g(ga, cls_ga))
    return s + po + G(CR_X, 694, g(cr, 'cr'), .86)


# ====================== Cuarto da música ======================
def cuarto_m(parede, raia, solo=MAD, friso=NATA):
    return fondo(parede) + ''.join(R(x, -900, 26, 1500, raia) for x in range(-1500, 2700, 84)) + chan(598, solo, friso)


# ---------- 0. Portada ----------
def l0(alt):
    s = fondo(FRAMB) + C(676, 380, 262, '#c4617a') + C(676, 380, 204, '#d0748b')
    lin = ''.join(f'M2700 {n1(180 + k * 25)}C1300 {n1(200 + k * 25)} 1080 {n1(300 + k * 27)} 900 {n1(338 + k * 25)}S{660 + k * 4} {n1(330 + k * 25)} {620 + (k * 17) % 30} {n1(316 + k * 25)}q-14-6-22 4t-16 8' for k in range(5))
    s += liña(lin, '#f6d5cf', 5)
    s += G(1052, 330, outra('pratos', 'O', dx=-3), 1.02, rot=-8) + G(950, 400, outra('pratos', 'o', dx=-3), 1.02, rot=-4) + G(850, 392, outra('pratos', 'O', dx=-3), 1.02, rot=3) + G(1160, 336, outra('pratos', 'o', dx=-3), 1.02, rot=-8)
    s += G(738, 412, oco('#d0748b', NATA, 4.6), 1.02, rot=6)
    # a banda, vendo como marcha
    s += P('M-1500 640C-400 606 300 640 700 628S1700 620 2700 640V900H-1500Z', FRAMB_E)
    s += G(1040, 690, gaivota_c(), 1.1, flip=True) + G(842, 694, gaita(cara_ga('pratos', 'O', dx=-7, dy=-6, cellas=6)), .92)
    s += G(506, 700, polbo('pratos', 'O', 4, -5, esq='M-34-42C-70-54-84-92-66-128', der='M34-42C62-54 70-96 48-136', man=G(-66, -134, pandeireta(34))), 1.12)
    s += G(668, 700, cangrexo_m(0, 'aberta'), .8)
    s += G(566, 340, g(nota(cara_n('abertos', 'aberta', dx=-3, dy=-1, cellas=2, k=1.1), 'corre', 'arriba', G(46, 34, maleta(), .62, rot=-8)), 'protagonista'), 1.72, rot=-13)
    s += liña('M668 400q18 14 40 14M652 432q20 18 46 20', '#f6d5cf', 5)
    return lamina(s, alt, (420, 120, 480, 580), (400, 110, 660, 590))


# ---------- 1. A canción ----------
def l1(alt):
    s = cuarto_m('#f7cdb8', '#f4c3ac')
    aburrida = nota(cara_n('medio', 'recta', dy=2)), nota(cara_n('medio', 'O', dy=2, k=1), '', 'cadris')
    s += partitura('#f7cdb8', g(g(caras('nota', *aburrida), 'n5'), 'n'))
    s += G(868, Y0 + 65, maleta(), .56)
    po = G(PO_X, 694, g(polbo('abertos', 'sorriso', 4, man=G(-74, -100, pandeireta())), 'po'), 1.12)
    ga = caras('gaita', gaita(cara_ga('medio', 'recta')), gaita(cara_ga('forza', 'ondas', cellas=-5)), gaita(cara_ga('felices', 'aberta', cellas=5, k=1.9)))
    s += banda(po, ga, cangrexo_m(0, 'aberta'), caras('gaivota', gaivota_s(0), gaivota_s(1), gaivota_s(2), gaivota_s(0), fin=-1))
    s += letras('1', 772, 474, 'fff…', 42, '#2a6a6f', -6, '#fffaec') + letras('2', 772, 466, 'fffFFF!', 54, '#2a6a6f', -6, '#fffaec')
    return lamina(s, alt, (296, 164, 624, 536))


# ---------- 2. Tira dela ----------
NOTA_2, FORA_2, E_2 = (508, 428), (826, 352), 1.72


def l2(alt):
    par = '#f3bdb0'
    s = cuarto_m(par, '#efb1a4')
    # a fiestra, aberta
    fora = corta(R(708, 214, 216, 300, '#000'), G(300, 60, R(0, 0, 900, 700, '#cfe6e0') + nube(480, 230, .62), 1) + lonxe(430).replace('width="4200" height="400" fill="#8fc1c4"', 'width="4200" height="400" fill="#8fc1c4"'))
    s += R(694, 200, 244, 330, PAREDE, 8) + fora + liña('M708 364H716M916 364H924', PAREDE, 8)
    s += P('M694 200 640 178V558L694 530Z', PAREDE) + P('M684 216 650 202V360L684 354ZM684 370 650 376V532L684 516Z', '#c4e2de') + P('M938 200 992 178V558L938 530Z', PAREDE) + P('M948 216 982 202V360L948 354ZM948 370 982 376V532L948 516Z', '#c4e2de')
    s += R(676, 524, 280, 18, NATA, 6) + G(888, 526, cangrexo(-1, 'sorriso'), .42)
    # o papel, de preto
    s += P('M150 196Q400 210 646 196L642 566Q500 578 380 568T150 572Z', '#fffdf4') + P('M646 196 642 566Q620 568 600 569L612 198Z', '#e9dcbd') + R(566, 176, 20, 48, LENA_C, 6) + R(566, 192, 20, 6, LENA_E)
    x, y = NOTA_2
    s += liña(''.join(f'M150 {y - 76 + k * 38}H624' for k in range(5)), LIÑA_P, 5) + G(344, y + 38, outra('abertos', 'O', dx=5), 1.5)
    s += G(x, y, oco(par, FRAMB, 3, '7 6'), E_2)
    s += g(''.join(f'<path class="goma" d="M{x - 80} {y - 76 + k * 38}H{x + 80}" fill="none" stroke="{LIÑA_P}" stroke-width="5"/>' for k in range(5)), 'gomas')
    s += G(330, 706, polbo('pechados', 'sorriso'), 1.05) + G(560, 706, gaita(cara_ga('pechados', 'o')), .8) + ruido(424, 610, 'z', 30, NATA, -8, 'zz z1') + ruido(448, 582, 'z', 40, NATA, 8, 'zz z2')
    s += berro(414, 268, 'PLOP!', 74, RUIDO_C, -7, 'despois tarde plop')
    s += actor('nota', ((x, y, 0, E_2), (*FORA_2, 10, .92)), caras('nota', nota(cara_n('medio', 'recta', dx=3)), nota(cara_n('forza', 'dentes', cellas=-3)), nota(cara_n('felices', 'aberta', k=1.1), 'corre', 'arriba')))
    s = lamina(s, alt, (296, 172, 644, 528))
    return s.replace('<svg ', f'<svg data-nota="{x} {y}" ', 1)


# ---------- 3. O oco ----------
def l3(alt):
    par = '#d3d9c4'
    s = cuarto_m(par, '#cad1b9', '#c9a673', '#f3ecd6') + partitura(par, '', 4)
    ga = caras('gaita', gaita(cara_ga('abertos', 'o', dx=-4, dy=-4, cellas=3)), gaita(cara_ga('pratos', 'O', dx=-9, dy=3, cellas=7)))
    s += banda('', ga, caras('cangrexo', cangrexo_m(0, 'aberta'), cangrexo_m(-2, 'triste')), gaivota_s(1))
    s += actor('polbo', ((PO_X, 694, 0, 1.12), (446, 664, -80, 1)), caras('polbo', polbo('abertos', 'aberta', 4), polbo('pratos', 'O', 5), polbo('mareados', 'ondas', esq='M-34-42C-60-40-76-52-88-40', der='M34-42C60-44 76-30 92-44')))
    s += actor('pandeireta', ((PO_X - 83, 582, 0, 1.12), (CR_X, 628, 8, 1)), pandeireta())
    s += berro(432, 530, 'PATAPUM!', 52, RUIDO_C, -7, 'despois tarde plop')
    s += letras('1', 414, 500, 'pum', 44, RUIDO_C, -6, '#fffaec') + letras('2', 420, 500, 'PUM!', 62, RUIDO_C, 5, '#fffaec')
    s += G(XS[4] - 4, Y0 + 132, ''.join(C(x, 0, 3.6, FRAMB) for x in (-14, 0, 14)), cls='silaba s5')
    return lamina(s, alt, (280, 164, 640, 536))


# ---------- 4. A billa ----------
def can_n(estado):
    cans = can(True, False)
    vello = C(-14, -6, 3.4, T) + C(8, -6, 3.4, T)
    assert vello in cans
    return cans.replace(vello, {'dorme': liña('M-20-6q5 5 10 0M3-6q5 5 10 0', T, 2.8), 'farto': C(-15, -8, 9, NATA) + C(9, -8, 9, NATA) + C(-17, -10, 3, T) + C(7, -10, 3, T) + liña('M-25-22-8-17M20-22 3-17', T, 3.4) + liña('M-23 1q7 4 14 0M3 1q7 4 14 0', '#a9743f', 2.4)}[estado])


NOTA_4, COLGA_4 = (366, 492), (512, 484)


def l4(alt):
    pa, k = '#7fa9a8', .46
    s = fondo(pa) + liña(''.join(f'M-1500 {y}H2700' for y in range(-684, 560, 54)) + ''.join(f'M{x} {y}v54' for q, y in enumerate(range(-684, 540, 54)) for x in range((-1000 if y > 0 else 160) + (q % 2) * 40, 2200 if y > 0 else 1060, 80)), '#739c9c', 3)
    s = noite(s, k)
    # a fiestra: alguén anda buscando cun farol
    s += noite(R(716, 196, 176, 206, PAREDE, 8), .35) + R(728, 208, 152, 182, '#1b3a5a') + C(846, 244, 17, '#fdf0cf') + liña('M750 232h0M782 256h0M808 222h0M760 284h0', '#dfe9f2', 4)
    s += corta(R(728, 208, 152, 182, '#000'), C(772, 344, 62, '#f9cf74', ' opacity=".28"') + noite(G(838, 412, gaivota_c(), .68, flip=True), .3) + C(766, 344, 8, '#ffe9ae') + G(766, 366, farol(True), .5)) + noite(liña('M804 208V390M728 300H880', PAREDE, 7) + R(706, 396, 196, 14, NATA, 5), .35)
    # o vertedoiro
    m = R(-1500, 560, 4200, 340, '#c98f58') + ''.join(R(x, 586, 190, 200, '#d6a462', 8) + C(x + 168, 640, 7, NATA) for x in range(-1420, 2600, 214)) + R(-1500, 546, 4200, 22, NATA, 4)
    m += P('M408 548H724V612Q724 646 690 646H442Q408 646 408 612Z', '#fffdf6') + P('M690 548H724V612Q724 646 690 646H640Q690 640 690 600Z', '#d8dfd6') + R(396, 540, 340, 20, '#fffdf6', 9)
    s += noite(m, k)
    billa = liña('M668 536V372Q668 286 600 286 542 286 542 336', '#8fa5a6', 42) + liña('M662 536V372Q662 292 600 292 548 292 548 336', '#c9d6d4', 26) + R(514, 332, 56, 26, '#a9bcbc', 8) + R(624, 516, 88, 32, '#a9bcbc', 11) + liña('M668 440H724M724 424V456', '#8fa5a6', 15) + C(724, 440, 15, CORAL)
    a = nota(cara_n('abertos', 'sorriso', dx=3, dy=-3), 'quietos', 'cadris'), nota(cara_n('felices', 'aberta'), 'colga')
    s += actor('nota', ((*NOTA_4, 0, 1.3), (*COLGA_4, 0, 1.3)), g(caras('nota', *a), 'pendura')) + noite(billa, .22)
    s += G(505, 530, ''.join(f'<path class="pinga d{q}" d="M0-12C5-4 8 0 8 5A8 8 0 0 1-8 5C-8 0-5-4 0-12Z" fill="#cfe9ea"/>' for q in (1, 2)))
    s += noite(elipse(800, 690, 150, 20, FRAMB_C), .3) + G(800, 690, g(caras('can', noite(can_n('dorme'), .25), noite(can_n('farto'), .12)), 'can'), 1.42)
    s += g(ruido(704, 560, 'z', 26, '#dfe9f2', -8, 'zz z1') + ruido(722, 534, 'z', 34, '#dfe9f2', 8, 'zz z2'), 'antes tarde')
    l = lambda x, y, d, t, q, n: berro(x, y, d, t, '#cfe9ea', q, f'despois tarde plin l{n}', '#17324d')
    s += l(408, 440, 'plin', 46, -10, 1) + l(400, 366, 'plin!', 58, 6, 2) + l(420, 286, 'PLIN!', 72, -5, 3)
    s = lamina(s, alt, (300, 192, 604, 508))
    return s.replace('<svg ', f'<svg data-onde="{COLGA_4[0]} {COLGA_4[1]} 120" ', 1)


# ---------- 5. O timbre ----------
def casco():
    return P('M-31-6C-33-34-16-46 0-46S33-34 31-6Q0-18-31-6Z', MOST) + P('M8-45C24-42 33-30 31-6Q24-9 16-11 20-30 8-45Z', MOST_E, ' opacity=".7"') + liña('M-12-40Q-18-28-18-14M2-42Q2-28 1-15', MOST_E, 4)


def l5(alt):
    s = fondo('#cfe6e0') + C(330, 246, 48, '#fdebc0') + nube(480, 200, .8) + nube(1010, 230, 1) + lonxe(430)
    s += P('M-1500 486C-600 466 200 492 600 480S1700 470 2700 490V900H-1500Z', '#b3b87f') + P('M560 480H640L880 720H320Z', '#e3d5b4') + liña('M600 494V510M600 532V556M600 582V620', '#fffaec', 9)
    s += ''.join(liña(f'M{x} {y}l-4-14M{x + 8} {y}l2-18M{x + 15} {y}l6-13', '#8b955a', 4) for x, y in ((250, 560), (980, 590), (1080, 530), (140, 640), (852, 520)))
    # ao lonxe, o polbo mira dentro do buzón
    s += G(400, 556, buzon(), .7) + G(346, 556, polbo('abertos', 'o', 6, -2, der='M34-42C62-40 72-70 78-98'), .56)
    m = lambda q: (q * 62, -30, q * 66, -14)
    corpo_ = nena_busto(m(-1), m(1), dict(boca='sorriso', dx=1), dict(boca='aberta', dx=2))
    b = R(580, 600, 40, 160, T, 20) + liña('M600 616V740', '#466470', 6) + G(600, 566, corpo_ + G(0, -80, casco()), 2.3)
    b += liña('M600 660V566', '#466470', 18) + liña('M428 548C470 520 520 572 600 572S730 520 772 548', '#466470', 17) + liña('M424 550 448 538M752 538 776 550', CORAL_E, 25) + C(451, 536, 17, P1) + C(749, 536, 17, P1)
    cesta = P('M524 590H676L660 668H540Z', CART) + liña('M534 612H666M538 634H662M550 594 558 664M584 594 588 666M616 594 612 666M650 594 642 664', CART_E, 5) + R(516, 580, 168, 16, CART_C, 8)
    b += G(580, 596, froita_m(), 1) + cesta
    base = R(676, 530, 42, 13, '#9fb3b4', 6)
    toda = caras('nota', nota(cara_n('abertos', 'sorriso', dx=-2)), nota(cara_n('felices', 'aberta', k=1.1), '', 'arriba'), nota(cara_n('mareados', 'ondas')))
    b += base + G(696, 502, g(toda, 'timbre'), 1.34)
    mareo = g(''.join(P(estrela(x, y, 10, q), '#fdebc0') for x, y, q in ((676, 330, 0), (752, 318, 20), (788, 372, 40))), 'despois tarde mareo')
    s += g(b + mareo, 'bici')
    s += letras('1', 812, 400, 'rin!', 56, RUIDO_C, 8, '#fffaec') + letras('2', 818, 372, 'RIN!', 74, RUIDO_C, -6, '#fffaec')
    s += berro(824, 338, 'RIN!', 62, RUIDO_C, 8, 'despois tarde plop') + berro(812, 270, 'RIN!', 84, RUIDO_C, -7, 'despois tarde plop')
    s += g(liña('M320 640Q360 664 420 672M300 676Q336 694 384 698', '#fffaec', 7), 'despois tarde')
    return lamina(s, alt, (290, 186, 616, 514))


def froita_m():
    return C(-26, -4, 20, CORAL) + C(16, -8, 23, '#a3a86c') + C(48, -3, 18, MOST) + liña('M16-30q2-8 9-10', LENA_E, 4)


# ---------- 6. A bisagra ----------
ABERTA = 74


def l6(alt):
    x0, x1, y0, y1 = VAN
    par = '#b9cdb9'
    r = _r(6)
    s = fondo(par) + liña(''.join(f'M{r.randint(-420, 1580)} {r.randint(150, 570)}h{r.randint(18, 50)}' for _ in range(60)), '#a9bfaa', 5)
    s += R(-1500, 600, 4200, 300, '#d5c7a2') + R(-1500, 596, 4200, 10, '#bfae84') + liña(''.join(f'M{r.randint(-420, 1580)} {r.randint(626, 696)}h{r.randint(20, 60)}' for _ in range(30)), '#bfae84', 4)
    s += P(arco(x0 - 24, x1 + 24, y0 - 24, y1), PAREDE)
    # dentro, os músicos
    den = P(arco(x0, x1, y0, y1), '#5a2f3c') + R(x0, 560, x1 - x0, 40, '#7a4f31') + luz_m(640, 430, 190)
    den += g(G(612, 474, gaivota_c(), .74) + G(612, 600, polbo('abertos', 'o', 7, -1, der='M34-42C58-44 72-60 74-86', esq='M-34-42C-56-40-66-26-60-14'), 1.02) + G(686, 506, liña('M0-14V0', MAD_E, 4) + farol(True), .84), 'pasan')
    s += corta(P(arco(x0, x1, y0, y1), '#000'), den)
    s += R(x0 - 34, 600, x1 - x0 + 68, 16, '#a99f86', 4)
    s += folla(ABERTA).replace(MOST_E, FRAMB_E).replace(MOST, '#c9617a')
    bis = lambda y: R(x0 - 16, y - 24, 30, 48, '#8fa5a6', 6) + C(x0 - 8, y - 14, 3, T) + C(x0 - 8, y + 14, 3, T) + R(x0 - 5, y - 26, 10, 52, '#c9d6d4', 5)
    s += bis(552)
    a = nota(cara_n('abertos', 'sorriso', dx=4), '', 'arriba'), nota(cara_n('forza', 'dentes', cellas=-3), '', 'arriba'), nota(cara_n('abertos', 'recta', dx=5, dy=2, cellas=3), '', 'arriba')
    s += G(x0 - 16, 392, g(caras('nota', *a), 'bis'), 1.5)
    s += G(826, 676, g(cangrexo(2, 'triste') + G(66, -74, liña('M0-14V0', MAD_E, 4) + farol(True), .7), 'pasa-c'), .9, cls='despois tarde sae-c')
    l = lambda x, y, d, t, q, n: berro(x, y, d, t, RUIDO_C, q, f'despois tarde plop l{n}')
    s += l(392, 262, 'ÑIIIIC!', 66, -9, 1)
    s += letras('range', 392, 262, 'ñiiic', 50, RUIDO_C, -9, '#fffaec')
    s = lamina(s, alt, (296, 192, 620, 508))
    return s.replace('<svg ', f'<svg data-aberta="{ABERTA}" ', 1)


def luz_m(x, y, r, c='#ffcf86', o=.6):
    i = next(_f)
    return f'<radialGradient id="k11_{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset=".5" stop-color="{c}" stop-opacity="{round(o * .4, 2)}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' + C(x, y, r, f'url(#k11_{i})')


# ---------- 7. A fila de paxaros ----------
def paxaro(como='mira', bico=False, dx=-3):
    """Coma unha nota: o corpo é a cabeza dela e o rabo, o pau."""
    s = liña('M-10 22V34M4 22V34', MOST_E, 4) + P('M14-18 20-108Q26-114 34-108L32-4C32 16 12 26-8 26-25 26-34 15-33 2-31-14-10-28 14-24Z', OUTRA) + P('M32-4C32 16 12 26-8 26-14 26-19 25-23 22 4 24 20 6 20-22L31-40Z', OUTRA_E)
    s += elipse(-16, 12, 13, 10, '#f3cfc0')
    s += (P('M-30-10-52-14-34 0ZM-31 2-48 8-30 9Z', MOST) if bico else P('M-31-8-52 1-31 9Z', MOST))
    return s + C(-14, -6, 9, NATA) + C(-14 + dx, -6, 4.8, T) + C(-15.6 + dx, -7.8, 1.5, NATA) + (liña('M-24-19-6-16', T, 3) if como == 'serio' else '')


XS_7, CAB = (372, 482, 592, 702, 812), (66, 99, 33, 66, 33)
Y_7, E_7 = 306, .98
NOTA_7 = (420, 578)


def l7(alt):
    s = fondo('#f6b79c') + C(640, 470, 150, '#fbd3a6') + C(640, 470, 108, '#fde3bb') + nube(260, 210, .9, '#fbd0ba') + nube(980, 170, 1.1, '#fbd0ba')
    s += lonxe(512, '#d98d80', '#b98a6c', '#a87a60', True, '#f0b09c')
    # tellados de preto
    s += R(-1500, 640, 4200, 260, '#7f3a4c') + ''.join(P(f'M{x} 720V{h + 34}L{x + w / 2} {h} {x + w} {h + 34}V720Z', c) for x, w, h, c in ((-120, 250, 606, CORAL_E), (150, 190, 634, FRAMB_E), (330, 240, 614, CORAL_E), (590, 200, 640, FRAMB_E), (770, 260, 612, CORAL_E), (1050, 230, 632, FRAMB_E)))
    s += G(866, 622, cangrexo(-1, 'triste') + liña('M-16-66h32', T, 4) + C(-13, -66, 13, '#29454f') + C(13, -66, 13, '#29454f') + C(-13, -66, 8, '#c4e2de') + C(13, -66, 8, '#c4e2de'), .52)
    poste = lambda x: R(x - 10, 236, 20, 500, LENA, 5) + ''.join(R(x - 34, Y_7 - 5 + k * 33, 68, 9, LENA_E, 4) + R(x - 30, Y_7 - 13 + k * 33, 9, 12, NATA, 3) + R(x + 21, Y_7 - 13 + k * 33, 9, 12, NATA, 3) for k in range(5))
    s += liña(''.join(f'M-900 {Y_7 - 30 + k * 33}Q-300 {Y_7 + 20 + k * 33} 268 {Y_7 + k * 33 - 12}Q600 {Y_7 + 12 + k * 33} 944 {Y_7 + k * 33 - 12}Q1500 {Y_7 + 20 + k * 33} 2100 {Y_7 - 30 + k * 33}' for k in range(5)), '#5b3a4c', 4) + poste(268) + poste(944)
    ps = lambda k: Y_7 + CAB[k] - 34 * E_7 + (4 if 0 < k < 4 else 0)
    for k in range(4):
        s += G(XS_7[k], n1(ps(k)), g(caras(f'p{k + 1}', paxaro('mira', False), paxaro('mira', True), paxaro('serio', False, 4)), f'n n{k + 1}'), E_7)
        s += berro(XS_7[k] - 24, n1(ps(k) - 44 if k != 2 else ps(k) - 40), 'pío', 32, RUIDO_C, -8, f'silaba s{k + 1}')
    y5 = round(ps(4) + 6, 1)
    s += g(G(XS_7[4], y5, oco('#fbd9c4', FRAMB_E, 4), E_7), 'antes tarde')
    a = nota(cara_n('abertos', 'sorriso', dx=3, dy=-4), 'quietos', 'baixas'), nota(cara_n('felices', 'sorriso'), 'colga', 'baixas'), nota(cara_n('medio', 'recta', dx=-3), 'colga', 'cadris')
    s += actor('nota', ((*NOTA_7, 0, 1.2), (XS_7[4], y5, 0, E_7)), caras('nota', *a))
    s = lamina(s, alt, (290, 190, 640, 510))
    return s.replace('<svg ', f'<svg data-onde="{XS_7[4]} {y5} 120" ', 1)


# ---------- 8. O telón ----------
def telon():
    s = R(236, 120, 748, 560, '#c9617a')
    s += ''.join(P(f'M{x} 120H{x + 34}Q{x + 26} 400 {x + 40} 680H{x + 4}Q{x + 12} 400 {x} 120Z', '#ad4c65') for x in range(246, 980, 74)) + ''.join(liña(f'M{x} 130Q{x + 8} 400 {x} 664', FRAMB_C, 6) for x in range(300, 980, 74))
    s += R(236, 652, 748, 14, MOST) + liña('M242 668' + 'q9 18 18 0' * 41, MOST_E, 6)
    return s + G(610, 420, oco('#ad4c65', '#f3cfc0', 3.4), 1.9)


def l8(alt):
    par = '#e8b7a5'
    s = fondo('#7f3a4c') + ''.join(R(x, -900, 30, 1800, '#77344a') for x in range(-1500, 2700, 96))
    den = R(236, 60, 748, 640, par) + luz_m(610, 420, 380, '#fff1c9', .9) + R(236, 604, 748, 100, MAD) + liña('M300 632h110M480 650h90M700 628h130M860 656h70', '#c08f4e', 4)
    po = G(PO_X, 694, g(polbo('abertos', 'o', 3, -3, man=G(-74, -100, pandeireta())), 'po'), 1.12)
    den += partitura(par, '', 4, ('abertos', 'O'))
    ga = caras('gaita', gaita(cara_ga('pratos', 'dentes', cellas=6)), gaita(cara_ga('pratos', 'O', cellas=9)))
    den += banda(po, G(0, 0, ga), cangrexo_m(0, 'aberta'), gaivota_s(2))
    s += corta(R(236, 60, 748, 640, '#000'), den + g(telon(), 'telon'))
    # o marco do escenario
    s += R(140, -900, 940, 980, '#7f3a4c') + ''.join(R(x, -900, 30, 980, '#77344a') for x in range(228, 1000, 96)) + P('M160 80H236V700H160ZM984 80H1060V700H984Z', '#d99a24') + P('M222 80H236V700H222ZM984 80H998V700H984Z', '#b97f17') + R(144, 74, 932, 46, '#d99a24', 8) + P('M236 120V196Q250 146 300 146 340 146 360 120Z M984 120V196Q970 146 920 146 880 146 860 120Z', '#d99a24') + liña('M236 122H984', '#b97f17', 8)
    s += G(610, 116, P('M0 40-14 32C-52 8-50-28-30-38-20-52-8-48 0-44 8-48 20-52 30-38 50-28 52 8 14 32Z', NATA) + liña('M0 28V-28M-8 26-28-18M8 26 28-18', FRAMB_C, 5), .9)
    s += R(-1500, 690, 4200, 210, '#5b2838') + R(130, 680, 960, 20, '#b07b45', 5)
    # pegadas cara a quen le
    s += g(''.join(elipse(x, y, 5, 3.2, NOTA_C) for x, y in ((726, 686), (740, 689), (732, 694), (748, 698))), 'pegadas')
    return lamina(s, alt, (290, 142, 640, 558))


# ---------- 9. O oco en branco ----------
NOTA_9, E_9 = (566, 424), 2.3


def l9(alt):
    x, y = NOTA_9
    s = fondo('#f5dfd2')
    s += g(fondo('#f9d5c4') + ''.join(P(f'M600 760L{n1(600 + 2300 * math.cos(math.radians(a)))} {n1(760 + 2300 * math.sin(math.radians(a)))} {n1(600 + 2300 * math.cos(math.radians(a + 8)))} {n1(760 + 2300 * math.sin(math.radians(a + 8)))}Z', '#fce6d6') for a in range(-180, 0, 16)), 'despois raios')
    s += liña(''.join(f'M-1500 {y - 104 + k * 52}H2700' for k in range(5)), '#d9b9a4', 5)
    s += G(x, y, oco('#fffefa', FRAMB, 2.4, '6 5.5'), E_9)
    s += G(346, 706, g(caras('polbo', polbo('abertos', 'recta', 2, 2, man=G(-74, -100, pandeireta())), polbo('felices', 'aberta', man=G(-74, -100, pandeireta()))), 'troula q1'), 1.42)
    s += G(332, 526, g(gaivota_c(), 'troula q4'), .8) + G(818, 706, g(caras('gaita', gaita(cara_ga('abertos', 'recta', dy=3, cellas=3)), gaita(cara_ga('felices', 'aberta', cellas=5, k=1.9))), 'troula q2'), 1.08)
    s += G(560, 702, g(caras('cangrexo', cangrexo_m(0, 'triste'), cangrexo_m(0, 'aberta')), 'troula q3'), .9)
    s += berro(818, 340, 'RI!', 168, FRAMB, 6, 'despois ri')
    s += actor('nota', ((600, 900, -30, .5), (x, y, 0, E_9)), nota(cara_n('felices', 'aberta', k=1.2)), 'despois')
    return lamina(s, alt, (286, 160, 650, 540))


# ---------- 10. A última nota ----------
def l10(alt):
    traz = f' stroke="{CART}" stroke-width="{n1(5 / 2.5)}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4.8" fill="none"'
    oco_ = f'<svg class="debuxo" data-accion="430 180 330 400" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(572, 486, f"<path d={chr(34)}{SIL}{chr(34)}{traz}/>", 2.6, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    po = G(70, 190, polbo('abertos', 'sorriso', 4, -3, esq='M-34-42C-60-40-70-30-80-20', der='M34-42C66-46 82-66 74-94', man='') + G(74, -106, pandeireta(34)), 1.12)
    ga = G(150, 214, gaita(cara_ga('abertos', 'sorriso', dx=-6, dy=-3, cellas=3)), 1.02)
    cr = G(92, 104, cangrexo_m(0), .9)
    pa = G(50, 116, paxaro('mira', False), 1) + G(130, 116, paxaro('mira', False), 1) + liña('M-20 151H220', '#5b3a4c', 5)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco_}{beira("b-polbo", 190, 200, po)}{beira("b-gaita", 210, 214, ga)}{beira("b-cangrexo", 184, 104, cr)}{beira("b-paxaros", 180, 160, pa)}</div>'



# ====================== Miniaturas ======================
def mini():
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(liña("M2 14H44M2 21H44M2 28H44", FRAMB_C, 1.6) + G(20, 27, g(nota(cara_n("abertos", "sorriso", dx=2), "corre"), "curiosa"), .25), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a nota, marchando do pentagrama."""
    s = R(0, 0, 200, 259, FRAMB) + C(104, 116, 78, '#c96c84') + liña(''.join(f'M0 {96 + k * 17}Q100 {112 + k * 17} 200 {90 + k * 17}' for k in range(5)), '#f6d5cf', 3.4)
    s += P('M0 218Q100 206 200 218V259H0Z', FRAMB_E) + G(140, 146, oco('#c96c84', NATA, 5), .72)
    return s + G(74, 142, nota(cara_n('abertos', 'aberta', dx=-3), 'corre', 'arriba'), 1.12, rot=-12) + G(150, 236, cangrexo(-1), .5)


def marcador():
    """O progreso: a nota, camiñando polo pentagrama."""
    d = liña('M-12 20V36h-9M9 20V36h-9', T, 7) + P('M20-19V-50Q20-57 26-57 32-57 32-50C36-42 60-42 58-16 50-28 42-32 32-34V-6C31 14 12 25-8 25-24 25-33 15-32 3-30-13-10-26 10-25 15-25 19-22 20-19Z', '#e0a02c') + C(-12, -3, 8.5, NATA) + C(11, -5, 8.5, NATA) + C(-9, -2, 5, T) + C(14, -4, 5, T)
    return f'<svg class="notiña" viewBox="-14 -24 28 26" aria-hidden="true">{G(-2, -9, d, .25)}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha nota musical amarela, con pernas e unha maleta pequena, marcha dun pentagrama e deixa un oco coa súa forma. Un polbo cunha pandeireta, un cangrexo, unha gaita e unha gaivota mírana coa boca aberta', 'Una nota musical amarilla, con piernas y una maleta pequeña, se marcha de un pentagrama y deja un hueco con su forma. Un pulpo con una pandereta, un cangrejo, una gaita y una gaviota la miran con la boca abierta'), (), (), ()),
    ('cancion', 3, ('Un papel de música con cinco notas colga dunha corda. A última é amarela e está farta. Debaixo toca a banda: un polbo coa pandeireta, un cangrexo con cunchas e unha gaivota que sopra nunha gaita', 'Un papel de música con cinco notas cuelga de una cuerda. La última es amarilla y está harta. Debajo toca la banda: un pulpo con la pandereta, un cangrejo con conchas y una gaviota que sopla en una gaita'),
     ('A canción tiña cinco notas, e unha era sempre a última.', 'La canción tenía cinco notas, y una era siempre la última.'), ('Enche a gaita', 'Hincha la gaita'),
     ('Ti, ro, ri, ro… RI! Que aburrimento, sempre no mesmo sitio.', 'Ti, ro, ri, ro… ¡RI! Qué aburrimiento, siempre en el mismo sitio.')),
    ('despega', 1, ('A nota amarela, de preto, pegada ás raias do papel. Ao lado hai unha fiestra aberta e, debaixo, o polbo e a gaita dormen', 'La nota amarilla, de cerca, pegada a las rayas del papel. Al lado hay una ventana abierta y, debajo, el pulpo y la gaita duermen'),
     ('Un día quixo marchar, pero estaba ben pegada.', 'Un día quiso marcharse, pero estaba bien pegada.'), ('Tira dela', 'Tira de ella'),
     ('Plop! Saíu pola fiestra e deixou un oco coa súa forma.', '¡Plop! Salió por la ventana y dejó un hueco con su forma.')),
    ('oco', 3, ('A banda toca diante do papel. No sitio da última nota só queda un oco coa súa forma', 'La banda toca delante del papel. En el sitio de la última nota solo queda un hueco con su forma'),
     ('Desde entón, a canción quedaba sen rematar.', 'Desde entonces, la canción se quedaba sin terminar.'), ('Tócaa', 'Tócala'),
     ('Ti, ro, ri, ro… E o polbo caía sempre no mesmo sitio.', 'Ti, ro, ri, ro… Y el pulpo se caía siempre en el mismo sitio.')),
    ('billa', 1, ('De noite, nunha cociña, a nota está de pé ao lado dunha billa grande. No chan dorme un can. Pola fiestra vese a gaivota, que busca cun farol', 'De noche, en una cocina, la nota está de pie al lado de un grifo grande. En el suelo duerme un perro. Por la ventana se ve a la gaviota, que busca con un farol'),
     ('A nota buscou traballo. Primeiro, de pinga nunha billa.', 'La nota buscó trabajo. Primero, de gota en un grifo.'), ('Cólgaa da billa', 'Cuélgala del grifo'),
     ('Plin, plin, plin! O can non pegou ollo e botouna da casa.', '¡Plin, plin, plin! El perro no pegó ojo y la echó de casa.')),
    ('timbre', 3, ('A nena do moño vai en bicicleta, con casco. No guiador, no sitio do timbre, vai a nota. Ao lonxe, o polbo mira dentro dun buzón', 'La niña del moño va en bicicleta, con casco. En el manillar, en el sitio del timbre, va la nota. A lo lejos, el pulpo mira dentro de un buzón'),
     ('Despois colocouse de timbre nunha bicicleta.', 'Después se colocó de timbre en una bicicleta.'), ('Toca o timbre', 'Toca el timbre'),
     ('Rin, rin! Soaba ben, pero mareouse na primeira curva.', '¡Rin, rin! Sonaba bien, pero se mareó en la primera curva.')),
    ('bisagra', 1, ('Unha porta vella, de cor framboesa. No sitio dunha das bisagras está a nota, agarrada á folla', 'Una puerta vieja, de color frambuesa. En el sitio de una de las bisagras está la nota, agarrada a la hoja'),
     ('Tamén probou de bisagra, nunha porta vella.', 'También probó de bisagra, en una puerta vieja.'), ('Abre a porta', 'Abre la puerta'),
     ('Ñiiiic! Pasaron os músicos. Buscaban unha nota, non unha bisagra.', '¡Ñiiiic! Pasaron los músicos. Buscaban una nota, no una bisagra.')),
    ('paxaros', 1, ('Cinco cables da luz, coma un pentagrama, con catro paxaros pousados. Ao final da fila queda un oco coa forma da nota, que mira desde un tellado', 'Cinco cables de la luz, como un pentagrama, con cuatro pájaros posados. Al final de la fila queda un hueco con la forma de la nota, que mira desde un tejado'),
     ('Nunha fila de paxaros quedaba un sitio.', 'En una fila de pájaros quedaba un sitio.'), ('Ponna na fila', 'Ponla en la fila'),
     ('Pío, pío, pío, pío… E outra vez lle tocaba ser a última.', 'Pío, pío, pío, pío… Y otra vez le tocaba ser la última.')),
    ('telon', 1, ('Un escenario co pano baixado, de cor framboesa', 'Un escenario con el telón bajado, de color frambuesa'),
     ('Chegou a hora de tocar, e a nota non aparecía.', 'Llegó la hora de tocar, y la nota no aparecía.'), ('Sube o pano', 'Sube el telón'),
     ('Todos colleron aire: ti, ro, ri, ro…', 'Todos cogieron aire: ti, ro, ri, ro…')),
    ('canta', 1, ('Unha páxina case en branco: cinco raias e un oco grande coa forma da nota. A banda enteira, calada, mira para quen le', 'Una página casi en blanco: cinco rayas y un hueco grande con la forma de la nota. La banda entera, callada, mira a quien lee'),
     ('E ao chegar ao oco, miraron todos para ti.', 'Y al llegar al hueco, todos te miraron a ti.'), ('Cántaa ti', 'Cántala tú'),
     ('RI! Estaba agochada na túa boca.', '¡RI! Estaba escondida en tu boca.')),
    ('fin', 0, ('Unha páxina en branco co contorno da nota, a trazos. Polos bordos asoman o polbo, a gaita, o cangrexo e dous paxaros', 'Una página en blanco con el contorno de la nota, a trazos. Por los bordes asoman el pulpo, la gaita, el cangrejo y dos pájaros'),
     ('A última nota non está aquí. Levádela vós na boca. Quen a canta máis alto?', 'La última nota no está aquí. La lleváis vosotros en la boca. ¿Quién la canta más alto?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('A nota que escapou da canción', 'La nota que se escapó de la canción'),
    rotulo=('<span>A n<b>o</b>ta</span> <span>que escapou</span> <span>da canción</span>', '<span>La n<b>o</b>ta</span> <span>que se escapó</span> <span>de la canción</span>'),
    subtitulo=('Un conto para ler xuntos. A canción acabádela vós.', 'Un cuento para leer juntos. La canción la acabáis vosotros.'),
    meta=(('A nota que escapou da canción | Un conto para ler xuntos', 'A nota que escapou da canción, un conto ilustrado para ler xuntos en galego ou en castelán. Unha nota farta de ser sempre a última marcha buscar outro traballo, e a canción queda cun oco.'),
          ('La nota que se escapó de la canción | Un cuento para leer juntos', 'La nota que se escapó de la canción, un cuento ilustrado para leer juntos en gallego o en castellano. Una nota harta de ser siempre la última se va a buscar otro trabajo, y la canción se queda con un hueco.')),
    compartir=('Portada do conto: unha nota musical amarela marcha dun pentagrama cunha maleta, e unha banda cun polbo e unha gaita mira o oco que deixa', 'Portada del cuento: una nota musical amarilla se marcha de un pentagrama con una maleta, y una banda con un pulpo y una gaita mira el hueco que deja'),
    cor='#c9617a',
    paxinas=PAXINAS, lamina=lamina_de, atopados={}, ruidos={},
    ruidos_despois={'cancion': ('Ti, ro, ri, ro… RI!', 'Ti, ro, ri, ro… ¡RI!'), 'despega': ('Plop!', '¡Plop!'), 'oco': ('Ti, ro, ri, ro…', 'Ti, ro, ri, ro…'), 'billa': ('Plin, plin, plin!', '¡Plin, plin, plin!'), 'timbre': ('Rin, rin!', '¡Rin, rin!'),
                    'bisagra': ('Ñiiiic!', '¡Ñiiiic!'), 'paxaros': ('Pío, pío, pío, pío…', 'Pío, pío, pío, pío…'), 'telon': ('ti, ro, ri, ro…', 'ti, ro, ri, ro…'), 'canta': ('RI!', '¡RI!')},
    rematada={}, marcador=marcador, mini=mini, tras=tras)
