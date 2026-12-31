"""«A nube que tragou un trono»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

A nube é sempre a mesma función, `nube_n`: cambia a cor (`TONS`, de limpa a cargada), a cara e o que leva na barriga.
O pé dereito vai colorado desde a primeira páxina e o avión que llo pisou vese marchar: o texto non o di ata o final.
Orixe da nube: o centro do corpo. As cores van en variables (--nb, --ns) para que conto9.css as poida ir escurecendo.
"""
from libro import *
from conto2 import PELE_POLBO, polbo_mesa, tentaculo
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, g_gorro, letras  # despois de libro, que ten outra función `caras`
from conto5 import lonxe

_r = random.Random
_f = iter(range(1, 99999))
MALVA, MALVA_C, MALVA_E = '#9d8bb0', '#ab9bbd', '#7f6d94'
TONS = (('#fffaf0', '#e6dcea'), ('#e9dfec', '#cdbfd6'), ('#cdbfd6', '#ad9cbd'), ('#b09fc0', '#8f7da3'), ('#9583a9', '#76648c'))
MEL, RAIO = '#fbd36b', '#f5c04a'
BOCA_N, LINGUA = '#8e3b2a', '#e77556'
butt = ' style="stroke-linecap:butt"'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="k9_{i}">{forma}</clipPath><g clip-path="url(#k9_{i})"{extra}>{dentro}</g>'


# ====================== O trono ======================
def pico_d(n, r1, r2, xiro=0, ex=1, fase=0):
    """Unha estrela de picos desiguais. ex: canto se achata."""
    p = []
    for k in range(2 * n):
        r = r2 if k % 2 else r1 * (1 + .1 * math.sin(k * 2.4 + fase))
        a = math.pi * k / n + math.radians(xiro)
        p.append(f'{n1(r * math.sin(a))} {n1(-r * math.cos(a) * ex)}')
    return 'M' + 'L'.join(p) + 'Z'


def lostrego(x, y, e=1, rot=0, c=MEL, flip=False):
    return G(x, y, P('M6-30-16 4H-2L-8 30 16-8H2L12-30Z', c, f' stroke="{c}" stroke-width="4"'), e, rot=rot, flip=flip)


def trono(b='O', cellas=8, dx=0, dy=0):
    """Pequeno e enfurruñado. Orixe: o centro."""
    d = pico_d(11, 58, 40, 6)
    s = lostrego(-24, 58, .8, 14, MOST_E) + lostrego(24, 58, .8, -14, MOST_E, True)
    s += P(d, RAIO, f' stroke="{RAIO}" stroke-width="7"') + corta(P(d, '#000'), P('M22-70C40-20 30 30-20 62H80V-70Z', MOST, ' opacity=".8"'))
    s += C(-29, 10, 7, CORAL, ' opacity=".6"') + C(29, 10, 7, CORAL, ' opacity=".6"') + ollos(0, -6, 15, 11, 'abertos', dx, dy, RAIO) + boca(0, 14, b, 1.5)
    return s + ''.join(liña(f'M{q * 5} {-18 + cellas}L{q * 25} {-22 - cellas * .4}', T, 5) for q in (-1, 1))


# ====================== A nube ======================
CONTORNO = ((-128, 112), (-166, 20, 54), (-132, -70, 52), (-50, -122, 54), (56, -120, 60), (134, -66, 52), (166, 22, 51), (126, 114, 55), (44, 134, 56), (-44, 134, 70), (-128, 112, 56))
CORPO_N = f'M{CONTORNO[0][0]} {CONTORNO[0][1]}' + ''.join(f'A{r} {r} 0 0 1 {x} {y}' for x, y, r in CONTORNO[1:]) + 'Z'
PE = {'san': (-46, 180), 'mancado': (46, 184)}


def cor(d, cal, tons):
    """cal: nb (o corpo) ou ns (a sombra)."""
    return P(d, tons[cal == 'ns'], f' class="{cal}" style="fill:var(--{cal},{tons[cal == "ns"]})"')


def raia(d, tons, w):
    return f'<path d="{d}" fill="none" stroke-width="{w}" class="ns-l" style="stroke:var(--ns,{tons[1]})"/>'


def pes_n(tons, doe=False, tirita_=''):
    """Colgan. O dereito está inchado desde que llo pisaron."""
    s = raia('M-46 120V170M46 120V168', tons, 13)
    s += cor('M-70 184C-70 168-52 164-40 168-26 172-24 186-30 190H-62Q-70 190-70 184Z', 'ns', tons)
    s += P('M20 186C16 164 38 154 56 158 82 164 88 184 80 194 72 200 36 200 26 196Q20 192 20 186Z', CORAL) + P('M66 162C82 168 87 184 80 194 72 200 50 200 40 198 62 192 72 180 66 162Z', CORAL_E, ' opacity=".6"') + elipse(42, 172, 8, 5, '#f3a58c')
    if doe:
        s += g(liña('M98 160l16-10M102 180h19M98 200l15 8', CORAL_E, 5.5), 'doe')
    return s + tirita_


def man_n(x, y, tons, e=1):
    d = 'M-19 6A12 12 0 0 1-14-12 13 13 0 0 1 8-16 13 13 0 0 1 19 4 12 12 0 0 1 4 17 14 14 0 0 1-19 6Z'
    return G(x, y, f'<g transform="translate(1 3) scale(1.24)">{cor(d, "ns", tons)}</g>' + cor(d, 'nb', tons), e)


def brazos_n(como, tons):
    """caidos, barriga (termando dela), arriba, boca (unha man diante) ou nada."""
    d = {'caidos': ((-154, 42, -186, 66, -190, 96), (154, 42, 186, 66, 190, 96)), 'barriga': ((-150, 40, -152, 104, -78, 106), (150, 40, 152, 104, 78, 106)),
         'arriba': ((-156, 6, -200, -8, -206, -58), (156, 6, 200, -8, 206, -58)), 'boca': ((-150, 40, -176, 80, -186, 98), (150, 46, 124, 62, 44, 14))}.get(como, ())
    return ''.join(raia(f'M{a} {b}Q{c} {e} {x} {y}', tons, 15) + man_n(x, y, tons, 1.05) for a, b, c, e, x, y in d)


def lazo(y=50):
    """A nube é moi educada: leva lazo."""
    return G(0, y, g(P('M-4 0C-18-20-34-22-42-16-46-6-46 8-42 17-34 22-18 18-4 0ZM4 0C18-20 34-22 42-16 46-6 46 8 42 17 34 22 18 18 4 0Z', TEAL) + liña('M-34-6Q-22-4-14 0M34-6Q22-4 14 0', TEAL_E, 4) + R(-10, -10, 20, 20, TEAL_E, 7), 'lazo'))


def tirita(e=1):
    """Orixe: o centro."""
    s = R(-46, -17, 92, 34, '#f3c79c', 17) + R(-17, -17, 34, 34, '#fbe3c6') + ''.join(C(x, y, 2.6, '#cf9a68') for x in (-34, -26, 26, 34) for y in (-6, 6))
    return G(0, 0, s, e) if e != 1 else s


def bocaza(y=34, e=1):
    """A do arroto: vese ata a campaíña."""
    d = 'M-70-14C-40-44 40-44 70-14 84 30 50 74 0 74S-84 30-70-14Z'
    return G(0, y, P(d, BOCA_N) + corta(P(d, '#000'), P('M-60 92C-60 34-20 30 0 42 20 30 60 34 60 92Z', LINGUA) + liña('M0 50V80', CORAL_E, 5) + R(-52, -44, 104, 22, NATA, 8) + liña('M0-20V6', '#c65a3f', 8) + C(0, 10, 8, '#c65a3f')), e)


def cara_n(como='abertos', b='sorriso', dx=0, dy=0, cellas=0, mof=0, k=2.6, y=-42, tons=TONS[0], bagoa=False):
    """mof: canto incha os mofletes, de 0 a 1. cellas: positivo, preocupada; negativo, enfadada."""
    mx, mr = 98 + mof * 50, 17 + mof * 40
    bola = lambda cal, x, yy: cor(f'M{n1(x - mr)} {n1(yy)}a{n1(mr)} {n1(mr)} 0 1 1 {n1(2 * mr)} 0a{n1(mr)} {n1(mr)} 0 1 1 {n1(-2 * mr)} 0Z', cal, tons)
    s = ''.join((bola('ns', q * mx + 3, y + 50) + bola('nb', q * mx, y + 44) if mof else '') + C(n1(q * mx), y + 44, n1(17 + mof * 12), CORAL, f' opacity="{.5 + mof * .15:.2g}"') for q in (-1, 1))
    s += ollos(0, y, 44, 26, como, dx, dy, tons[1])
    yb = y + 46
    if b == 'apertada':
        s += liña(f'M-20 {yb}Q0 {yb - 7} 20 {yb}M-24 {yb - 7}Q-18 {yb} -24 {yb + 7}M24 {yb - 7}Q18 {yb} 24 {yb + 7}', T, 6)
    elif b == 'tremor':
        s += g(liña(f'M-34 {yb + 4}q8-14 17 0t17 0 17 0 17 0', T, 7), 'tremor')
    elif b == 'arroto':
        s += bocaza(y + 66)
    else:
        s += boca(dx * .5, yb - 4, b, k)
    if bagoa:
        s += g(P(f'M74 {y + 14}C84 {y + 28} 88 {y + 34} 88 {y + 41}A14 14 0 0 1 60 {y + 41}C60 {y + 34} 64 {y + 28} 74 {y + 14}Z', '#bfe0e4'), 'bagoa')
    return s + ''.join(liña(f'M{q * 24} {n1(y - 38 - cellas)}L{q * 62} {n1(y - 38 + cellas * .7)}', T, 7) for q in (-1, 1))


def nube_n(nivel=0, cara='', dentro=0, brazos='caidos', diante='', doe=False, pe='', cls='', lazo_=None):
    """dentro: o tamaño do trono que se adiviña na barriga. diante: o que leva pegado (a tirita)."""
    t = TONS[nivel]
    s = pes_n(t, doe, pe) + cor(CORPO_N, 'ns', t)
    s += corta(P(CORPO_N, '#000'), f'<g transform="translate(-13 -15)">{cor(CORPO_N, "nb", t)}</g>')
    if dentro:
        d = pico_d(11, 58, 40, 6)
        s += G(0, 92, g(P(d, MEL, f' stroke="{MEL}" stroke-width="7" opacity=".85"') + liña('M-18-10-7-4M18-10 7-4', '#b97f17', 5) + C(-10, 4, 3.6, '#b97f17') + C(10, 4, 3.6, '#b97f17') + liña('M-8 18Q0 11 8 18', '#b97f17', 4.5), 'dentro-n'), dentro)
    s += cara + (lazo() if lazo_ is None else lazo_) + diante
    if brazos != 'boca':
        s += brazos_n(brazos, t)
    return g(s, 'corpo-n' + (' ' + cls if cls else '')) if brazos != 'boca' else g(s + brazos_n(brazos, t), 'corpo-n' + (' ' + cls if cls else ''))


tirita_b = lambda: G(0, 98, tirita(), .92, rot=-12)
cn = lambda nivel, *a, **q: cara_n(*a, tons=TONS[nivel], **q)


# ====================== Os demais ======================
def faiscas(puntos, cls='faiscas', c=MEL):
    return g(''.join(lostrego(x, y, e, r, c) for x, y, e, r in puntos), cls)


def g_punta():
    """A do ventre pousado, cando lle dá o calambre: todas as plumas de punta. Orixe: onde pousa o ventre."""
    pua = lambda n, a0, a1, r, q, x, y: ''.join(P(f'M{n1(x + r * .7 * math.cos(a - .16))} {n1(y + r * .7 * math.sin(a - .16))}L{n1(x + (r + q * (1 + (k % 3) * .22)) * math.cos(a))} {n1(y + (r + q * (1 + (k % 3) * .22)) * math.sin(a))} {n1(x + r * .7 * math.cos(a + .16))} {n1(y + r * .7 * math.sin(a + .16))}Z', NATA, f' stroke="{NATA}" stroke-width="4"') for k in range(n) for a in (math.radians(a0 + (a1 - a0) * k / (n - 1)),))
    s = pua(9, 172, 292, 58, 24, -8, 4) + P('M-88-6-112-26-106-2-122 8-96 14-60 8Z', T)
    s += P('M-64 8C-70-26-30-44 6-42 44-40 66-20 62 6 30 18-34 20-64 8Z', NATA) + P('M-60-2-66-22-44-18-40-38-20-26-8-40 2-26 26-20C10 6-30 14-60-2Z', PLUMA)
    ollo = lambda x, r, m: C(x, -8, r, '#fff', f' stroke="{PLUMA}" stroke-width="2.5"') + C(x + 1, -7, m, T)
    testa_ = pua(12, 150, 338, 27, 30, 0, 0) + C(0, 0, 28, NATA) + P('M12 6 42 12Q42 21 32 21L14 17Z', MOST_E) + P('M10-6C28-8 48-4 52 4 53 10 50 13 47 11 44 7 32 8 9 9Z', MOST) + C(-12, 14, 6.5, CORAL, ' opacity=".5"')
    return s + G(60, -36, testa_ + ollo(-4, 14.5, 4) + ollo(21, 13, 4))


def ovella(lisa=False, como='abertos'):
    """Unha ovella de nube. Orixe: o chan. lisa: despois do calambre."""
    c, e, f = '#fffaf0', '#dccfe2', '#6f5d84'
    s = liña('M-24-22V-3M-8-22V-3M14-22V-3M28-22V-3', f, 7)
    if lisa:
        s += P('M-52-60C-50-84-20-92 6-90 36-88 52-78 52-58L56-8Q46-2 40-9L34-4Q26 0 22-8L12-3Q4 1 0-7L-10-3Q-18 0-22-8L-32-3Q-40 0-42-8L-54-5Q-60-10-52-60Z', c)
        s += liña('M-38-66-42-18M-24-74-26-18M-8-78-8-18M10-78 12-18M26-74 30-18M40-64 44-20', e, 4)
        t = C(0, 0, 21, f) + elipse(0, 6, 17, 19, f)
        t += ollos(0, -1, 9, 7.6, 'pratos', 0, 0, f) + elipse(0, 15, 3.6, 4.4, '#f0a08a') + P('M-3-24C-24-26-31-8-31 26L-22 30C-22 8-17-8-3-16 13-8 20 8 21 30L30 26C31-8 24-26-3-24Z', c)
        return s + G(48, -66, t)
    s += P('M-46-18A17 17 0 0 1-56-46 18 18 0 0 1-36-74 20 20 0 0 1-2-84 20 20 0 0 1 32-76 18 18 0 0 1 52-48 17 17 0 0 1 40-19 22 22 0 0 1 12-14 24 24 0 0 1-18-14 22 22 0 0 1-46-18Z', c) + liña('M-34-38q9 10 18 0M-8-56q9 10 18 0M6-30q9 10 18 0', e, 4.5)
    t = P('M-16-4-34 2-30 11-14 8ZM16-4 34 2 30 11 14 8Z', f) + elipse(0, 4, 18, 22, f) + ollos(0, 0, 8.5, 7, como, 1.5, 0, f, NATA if como in ('felices', 'pechados') else T) + liña('M-4 14q4 4 8 0', '#f0a08a', 3)
    return s + G(48, -56, t + C(-9, -19, 9, c) + C(3, -22, 10, c) + C(13, -17, 7, c))


def avion(como='medio', b='recta', cellas=0, ramo=False):
    """Voa cara á dereita. As rodas son botas, e vese de que tamaño. Orixe: o centro."""
    s = liña('M-14 20-18 36M24 20 24 36', '#5f7d84', 6) + ''.join(P(f'M{x - 9} 34h15v8q13 0 14 12h-29Z', T) + liña(f'M{x - 9} 55h28', '#5f7d84', 4) for x in (-18, 24))
    s += P('M-72-4-98-42H-74L-46-10Z', CORAL_E) + P('M-84 2C-60-22-10-30 34-28 66-26 84-10 84 4 84 20 60 26 20 26-30 26-66 18-84 2Z', NATA) + P('M-80 5C-40 14 40 16 83 8 80 21 58 26 20 26-28 26-62 18-80 5Z', CORAL)
    s += P('M-16 4 8 4-26 44H-46Z', CORAL_E) + ''.join(C(x, -8, 5.5, AUGA) for x in (-40, -22, -4))
    s += ollos(46, -8, 13, 11, como, 2, 1, '#e6dcea') + boca(50, 9, b, 1.1, T) + g(elipse(90, 4, 5, 26, '#cdbfd6', ' opacity=".8"') + C(88, 4, 6, T), 'helice')
    s += ''.join(liña(f'M{n1(46 + q * 6)} {n1(-24 - cellas)}L{n1(46 + q * 20)} {n1(-24 + cellas * .6)}', T, 4) for q in (-1, 1))
    if ramo:
        s += G(14, 62, liña('M0 14-6-8M0 14 4-12M0 14 14-6', OLIVA, 4) + C(-7, -13, 8, MOST) + C(5, -18, 8, CORAL) + C(17, -10, 8, NATA) + C(-7, -13, 3, NATA) + C(5, -18, 3, NATA) + C(17, -10, 3, MOST), 1.1)
    return s


def vaso_g(alto=126, w=92):
    """Un vaso grande de auga. Orixe: a base."""
    return P(f'M{-w / 2} {-alto}H{w / 2}L{n1(w * .39)} 0H{n1(-w * .39)}Z', '#e8f3f1') + P(f'M{n1(-w * .47)} {n1(-alto * .74)}H{n1(w * .47)}L{n1(w * .39)} 0H{n1(-w * .39)}Z', '#8fc6c8') + P(f'M{n1(w * .2)} {-alto}H{w / 2}L{n1(w * .39)} 0H{n1(w * .14)}Z', '#6fb0b5', ' opacity=".5"') + liña(f'M{n1(-w * .33)} {n1(-alto * .6)}L{n1(-w * .29)} {n1(-alto * .2)}', NATA, 6)


def palla(d, c=CORAL):
    return liña(d, NATA, 13) + f'<path d="{d}" fill="none" stroke="{c}" stroke-width="13" stroke-dasharray="13 13"{butt}/>'


def pena(w, h, c='#8b7a86', e='#6f5f70'):
    """Unha rocha. Orixe: o centro da base."""
    d = f'M{n1(-w / 2)} 0C{n1(-w * .5)} {n1(-h * .6)} {n1(-w * .34)} {n1(-h * .98)} {n1(-w * .14)} {-h}H{n1(w * .18)}C{n1(w * .38)} {n1(-h * .96)} {n1(w * .5)} {n1(-h * .5)} {n1(w / 2)} 0Z'
    return P(d, c) + P(f'M{n1(w * .18)} {-h}C{n1(w * .38)} {n1(-h * .96)} {n1(w * .5)} {n1(-h * .5)} {n1(w / 2)} 0H{n1(w * .16)}C{n1(w * .3)} {n1(-h * .4)} {n1(w * .26)} {n1(-h * .8)} {n1(w * .18)} {-h}Z', e) + mexillons(((n1(-w * .3), n1(-h * .16), 10), (n1(-w * .24), n1(-h * .1), -20), (n1(-w * .2), n1(-h * .2), 30)))


def mar_n(y, c='#7fb0b8', c2='#a8cdd0'):
    d = f'M-1500 {y}' + ''.join(f'q35 {(-12, 12)[k % 2]} 70 0' for k in range(60)) + 'V900H-1500Z'
    return P(d, c) + ondas_trazo(y + 36, 170, c2, w=5, dy=30)


# ---------- A vila e a roupa ----------
def casa_v(w, h, c, k=0, tella=CORAL, tella_e=CORAL_E):
    """Orixe: o centro da base."""
    s = R(-w / 2, -h, w, h, c) + R(n1(w / 2 - 16), -h, 16, h, '#17323a', 0, ' opacity=".09"')
    s += R(n1(-w * .3), -h - 50, 18, 40, tella_e) + R(n1(-w * .3 - 3), -h - 54, 24, 8, NATA, 3) + P(f'M{n1(-w / 2 - 10)} {-h + 3}L{n1(-w / 2 + 12)} {-h - 34}H{n1(w / 2 - 12)}L{n1(w / 2 + 10)} {-h + 3}Z', tella) + liña(f'M{n1(-w / 2 - 6)} {-h + 3}H{n1(w / 2 + 6)}', tella_e, 7) + liña(''.join(f'M{n1(-w / 2 + 20 + j * 22)} {-h - 22}q6 7 12 0' for j in range(int((w - 30) / 22))), tella_e, 3.5)
    n = 2 if w < 110 else 3
    for j in range(n):
        x = -w / 2 + w * (j + .5) / n
        s += R(n1(x - 13), -h + 18, 26, 32, NATA, 4) + R(n1(x - 9), -h + 22, 18, 24, '#5f8a8f', 2) + liña(f'M{n1(x)} {-h + 22}v24', NATA, 3)
    return s


def prenda(cal, c=CORAL, e=CORAL_E):
    """Colga da corda pola orixe."""
    pinzas = lambda *xs: ''.join(R(x - 2.5, -6, 5, 12, MAD_E, 2) for x in xs)
    if cal == 'calcetin':
        return P('M-9 0H9V30Q10 38 20 40 26 46 18 52H0Q-9 50-9 40Z', c) + R(-9, 0, 18, 8, NATA) + P('M20 40Q26 46 18 52H8Q12 44 20 40Z', e) + pinzas(0)
    if cal == 'camisa':
        return P('M-16 0Q0 10 16 0L40 14 32 32 22 27V62H-22V27L-32 32-40 14Z', c) + P('M12 3 16 0 40 14 32 32 22 27V62H10Z', e, ' opacity=".6"') + liña('M-20 40H20M-20 52H20', NATA, 4) + pinzas(-18, 18)
    if cal == 'calzon':
        return P('M-40 0H40L44 44Q28 50 14 46 8 34 0 32-8 34-14 46-28 50-44 44Z', c) + liña('M-38 4H38', e, 6) + ''.join(C(x, y, 4, e) for x, y in ((-24, 20), (0, 18), (24, 20), (-32, 36), (32, 36), (-12, 30), (13, 30))) + pinzas(-32, 32)
    if cal == 'pantalon':
        return P('M-20 0H20L24 66H5L0 26-5 66H-24Z', c) + P('M8 0H20L24 66H12Z', e, ' opacity=".7"') + pinzas(-15, 15)
    return P('M-44 0H44V48H-44Z', c) + liña('M-44 12H44M-44 36H44', e, 6) + pinzas(-36, 36)


def tendal(x0, x1, y, cae, pezas, e=1, paus=46):
    """A corda e a roupa, que abanea. pezas: (parte da corda, prenda, cor, sombra)."""
    s = ''.join(liña(f'M{x} {y - 8}V{y + paus}', MAD_E, 8) for x in (x0, x1)) if paus else ''
    s += liña(f'M{x0} {y}Q{(x0 + x1) / 2} {y + 2 * cae} {x1} {y}', NATA, 3.5)
    return s + ''.join(G(n1(x0 + (x1 - x0) * t), n1(y + 4 * cae * t * (1 - t)), g(prenda(p, c, c2), f'roupa a{k % 3}'), e) for k, (t, p, c, c2) in enumerate(pezas))


ceo_n = lambda c: R(-1500, -900, 4200, 1700, c)
berro = lambda x, y, d, w, q, c='#d9543a', cls='despois berro': g(ruido(x, y, d, w, c, q).replace('<text ', f'<text paint-order="stroke" stroke="#fffaec" stroke-width="{n1(w * .16)}" stroke-linejoin="round" '), cls)


def raios(x, y, c, cls, n=20):
    return g(''.join(P(f'M{x} {y}L{n1(x + 2300 * math.cos(math.radians(a)))} {n1(y + 2300 * math.sin(math.radians(a)))} {n1(x + 2300 * math.cos(math.radians(a + 180 / n)))} {n1(y + 2300 * math.sin(math.radians(a + 180 / n)))}Z', c) for a in (k * 360 / n for k in range(n))), cls)


def rastro(d, c=NATA):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="3 17"/>'


# ---------- 0. Portada ----------
def l0(alt):
    s = ceo_n(MALVA_C) + C(880, 236, 116, '#c4b2cc') + C(880, 236, 82, '#f6dfb4')
    s += nube(240, 190, .9, '#b9aac9') + nube(1130, 330, 1.2, '#b9aac9') + nube(-80, 330, 1.3, '#b9aac9')
    s += lonxe(608, '#9f8eb2', '#a392b6', '#a090b4', False, '#b9aac9')
    s += P('M-1500 668C-600 650 100 676 640 662S1700 652 2700 670V900H-1500Z', '#8976a0')
    s += ''.join(G(x, 706, casa_v(w, h, c), .62) for x, w, h, c in ((392, 120, 84, '#efe2c4'), (484, 100, 112, '#f3d3c2'), (806, 124, 92, '#efe2c4'), (896, 104, 122, '#dfe3d6'), (990, 120, 88, '#f3d3c2'), (300, 104, 96, '#dfe3d6')))
    s += tendal(530, 762, 652, 9, ((.13, 'calcetin', CORAL, CORAL_E), (.34, 'camisa', TEAL, TEAL_E), (.62, 'calzon', NATA, CORAL), (.87, 'calcetin', MOST, MOST_E)), .62)
    s += rastro('M724 566Q850 560 960 500 1010 474 1040 440', '#d8cbe0') + G(1080, 404, avion('medio', 'recta'), .62, rot=-34)
    s += G(642, 408, g(nube_n(1, cn(1, 'abertos', 'apertada', dx=7, dy=-5, cellas=9, mof=.9), .62, 'barriga', doe=True), 'protagonista'), 1.12)
    s += G(640, 262, g(g_gorro(), 'ronca'), 1.02)
    s += faiscas(((404, 288, .9, -28), (884, 460, 1, 24), (396, 520, .7, 20)))
    return lamina(s, alt, (400, 196, 500, 494), (330, 176, 640, 520))


# ---------- 1. O trono na boca ----------
def l1(alt):
    s = ceo_n('#d3e5e2') + nube(330, 230, .7, '#e6f0ea') + nube(1110, 300, 1.1, '#e6f0ea') + nube(60, 300, 1, '#e6f0ea') + lonxe(610, '#8fc1c4')
    s += rastro('M622 580Q740 600 820 480 856 420 876 336') + G(900, 262, g(avion('medio', 'recta'), 'marcha'), .72, rot=-50)
    face = caras('nube', cn(0, 'pratos', 'O', dx=8, dy=6, cellas=8, k=3.6, y=-56), cn(0, 'pratos', 'O', dx=0, dy=8, cellas=10, k=4.4, y=-60), cn(0, 'abertos', 'apertada', dx=-8, dy=-4, cellas=8, mof=.7))
    s += G(560, 380, g(nube_n(0, face, 0, 'caidos', G(0, 92, g(P(pico_d(11, 58, 40, 6), MEL, f' stroke="{MEL}" stroke-width="7" opacity=".85"'), 'dentro-n'), .42, cls='despois tarde')), 'flota'), 1.02)
    s += actor('trono', ((744, 486, 10, .98), (560, 384, 0, .3)), g(trono(dx=-3, dy=-2), 'rabia'), 'solta')
    s += letras('gulp', 700, 250, 'glup!', 62, '#7f6d94', 8, '#fffaec')
    return lamina(s, alt, (330, 184, 640, 510))


# ---------- 2. Nada ----------
def l2(alt):
    s = ceo_n('#e7dcea') + nube(250, 240, .9, '#f3ecf2') + nube(1060, 420, 1.2, '#f3ecf2') + lonxe(626, '#9fbfc8', '#c2bfa6', '#b3b096', onda='#c3d8dc')
    ton = 2
    face = caras('nube', cn(1, 'abertos', 'sorriso', dx=6, cellas=6, mof=.35), cn(1, 'felices', 'dentes', cellas=8, mof=.55, k=3), cn(2, 'medio', 'dentes', dx=6, cellas=-6, mof=.8, k=3.2))
    s += G(600, 436, g(nube_n(ton, face, .5, 'caidos'), 'flota'), 1.06)
    s += G(596, 296, g(g(g_gorro(), 'antes tarde ronca') + g(g_punta(), 'despois tarde erizada'), 'gaivota-2'), 1.06)
    s += g(ruido(704, 236, 'z', 30, '#7f6d94', -8, 'zz z1') + ruido(734, 204, 'z', 40, '#7f6d94', 6, 'zz z2'), 'antes tarde')
    s += faiscas(((366, 356, 1, -30), (842, 470, 1.1, 30), (356, 520, .8, 16)), 'despois faiscas')
    s += ''.join(letras(k, x, y, d, w, c, r, '#fffaec') for k, x, y, d, w, c, r in ((1, 830, 372, 'nada', 50, '#7f6d94', 6), (2, 366, 330, 'nada!', 66, '#a8432a', -8), (3, 838, 330, 'NADA!', 88, '#d9543a', 7)))
    s += ''.join(g(faiscas(p, 'chispa'), f'zas zas-{k}') for k, p in ((1, ((800, 440, .8, 40),)), (2, ((390, 420, 1, -40), (420, 270, .8, -20))), (3, ((800, 440, 1.2, 40), (760, 262, 1, 24), (398, 440, 1.1, -40)))))
    return lamina(s, alt, (284, 172, 640, 520))


# ---------- 3. Do revés ----------
def l3(alt):
    s = ceo_n('#cbdfe0') + nube(1000, 250, 1.1, '#dfeceb') + nube(180, 220, 1, '#dfeceb') + lonxe(560, '#8fb9c0', onda='#b8d6d9')
    s += mar_n(612, '#6fa3ad', '#97c2c8')
    s += G(570, 716, pena(330, 84)) + G(846, 716, pena(250, 112))
    s += G(560, 634, vaso_g(118, 96))
    face = caras('nube', cn(2, 'abertos', 'recta', dx=4, dy=8, cellas=9, mof=.4), cn(2, 'pratos', 'O', cellas=10, mof=.3, k=3), cn(2, 'mareados', 'o', cellas=8, mof=1, k=3))
    s += '<g class="xira" style="transform:translate(560px,350px) rotate(180deg)">' + G(0, 0, g(nube_n(2, face, .58, 'arriba'), 'hipo'), .96) + '</g>'
    s += g(palla('M560 370V546L548 622'), 'despois tarde') + g(palla('M560 536 548 622', CORAL), 'antes tarde')
    s += G(842, 606, g(cangrexo(-3, 'aberta'), 'bota-c'), 1.04)
    # o peixe do vaso, que non contaba con visita
    s += G(576, 586, g(peixe(MOST), 'nada-p'), .5)
    s += letras('hip', 774, 300, 'hip!', 76, '#a8432a', 9, '#fffaec') + berro(778, 300, 'hip!', 76, 9, '#a8432a', 'despois tarde hip-l')
    s = lamina(s, alt, (300, 160, 620, 530))
    return s.replace('<svg ', '<svg data-centro="560 350" ', 1)


# ---------- 4. As ovellas ----------
def l4(alt):
    s = ceo_n('#d9cbe2') + nube(330, 250, .8, '#e8deee') + nube(1130, 260, 1, '#e8deee') + nube(20, 200, 1.1, '#e8deee')
    s += lonxe(560, '#a3b3cc', '#a99fb8', '#9d92ae', False, '#c0cbdd')
    # un prado de nubes
    prado = lambda y, c, k: P(f'M-1500 {y}' + ''.join(f'a{r} {r * .62:.0f} 0 0 1 {2 * r - 14} 0' for r in [(74, 92, 60, 84)[(j + k) % 4] for j in range(30)]) + 'V900H-1500Z', c)
    s += prado(632, '#e4d9ea', 1)
    face = caras('nube', cn(3, 'medio', 'recta', dx=-10, cellas=6, mof=.7), cn(3, 'medio', 'recta', dx=0, dy=-6, cellas=6, mof=.8), cn(3, 'medio', 'recta', dx=10, cellas=6, mof=.8), cn(3, 'pratos', 'apertada', dx=10, dy=0, cellas=10, mof=1))
    s += G(600, 498, g(nube_n(3, face, .66, 'barriga'), 'flota'), .84)
    s += G(596, 386, g(g_punta(), 'erizada'), .78)
    s += ''.join(actor(f'ovella-{k}', ((x0, y0, 0, .84), (x1, y1, 0, .84)), g(d, 'bota-o')) for k, (x0, y0, x1, y1, d) in enumerate((
        (384, 606, 812, 606, caras('ovella-0', ovella(), ovella(como='pechados'))), (330, 646, 896, 630, caras('ovella-1', ovella(), ovella(como='pechados'))),
        (402, 690, 826, 692, g(ovella(), 'antes tarde') + g(ovella(True), 'despois tarde')))))
    s += prado(706, '#f2eaf3', 0)
    s += ''.join(letras(k, x, y, d, 92, '#7f6d94', r, '#fffaec') for k, x, y, d, r in ((1, 410, 330, '1', -6), (2, 430, 322, '2', 5), (3, 418, 330, '3', -4)))
    s += g(faiscas(((520, 300, 1.2, -24), (690, 292, 1.2, 28), (606, 262, 1.1, 4)), 'chispa'), 'zas zas-3') + letras('bzz', 740, 340, 'bzzz!', 66, '#a8432a', 8, '#fffaec')
    return lamina(s, alt, (292, 196, 656, 500))


# ---------- 5. A tirita ----------
def botiquin():
    return liña('M-14-46v-9q0-4 4-4h20q4 0 4 4v9', CORAL_E, 6) + R(-36, -48, 72, 48, NATA, 8) + R(-36, -14, 72, 14, '#e6dcea', 7) + P('M-6-40H6V-30H16V-18H6V-8H-6V-18H-16V-30H-6Z', CORAL)


def l5(alt):
    s = ceo_n('#c9bcd3') + nube(260, 240, 1, '#d8cddf') + nube(1090, 250, 1.1, '#d8cddf') + lonxe(590, '#8fa9b8', '#a7a09c', '#9a938f', onda='#b2c5cf')
    face = caras('nube', cn(3, 'abertos', 'ondas', dx=-9, dy=9, cellas=9, mof=.8), cn(3, 'abertos', 'apertada', dx=7, dy=12, cellas=10, mof=1))
    s += G(620, 350, g(nube_n(3, face, .8, 'nada', G(0, 98, tirita(), .92, rot=-12, cls='despois tarde posta'), True), 'flota') + g(brazos_n('caidos', TONS[3]), 'flota'), 1.1)
    s += mar_n(642, '#6d94a3', '#94b5c0')
    braz = [liña(d, PELE_POLBO, 17) for d in ('M-22-22C-60-20-78-50-66-86', 'M28-20C70-10 96-20 112-44', 'M20-14C50 10 80 8 100 2', 'M-24-14C-50 6-80 6-104 0')]
    s += G(430, 668, g(polbo_mesa('aberto', 'aberta', 5, braz), 'polbo-5'), 1.12) + G(560, 622, g(botiquin(), 'polbo-5'), .9)
    s += mar_n(676, '#5f8797', '#86a9b6')
    s += G(852, 716, pena(210, 92)) + G(852, 628, g(cangrexo(-4, 'aberta'), 'bota-c'), .8)
    s += actor('tirita', ((352, 552, -34, 1.12), (620, 457.8, -12, 1.012)), tirita(), 'solta')
    return lamina(s, alt, (292, 176, 650, 516))


# ---------- 6. A sombra ----------
def l6(alt):
    s = ceo_n('#fbe3b8') + C(736, 250, 92, '#fdf0d0') + C(736, 250, 66, '#f8cf6e') + nube(250, 230, .8, '#fdf0d8') + nube(1120, 330, 1, '#fdf0d8') + lonxe(560, '#8fbdc0')
    s += P('M-1500 640C-600 622 100 650 640 634S1700 622 2700 640V900H-1500Z', '#b3b87f')
    s += ''.join(G(x, 660, casa_v(w, h, c)) for x, w, h, c in ((-150, 130, 96, '#efe2c4'), (20, 110, 130, '#f3d3c2'), (160, 124, 100, '#dfe3d6'), (300, 116, 84, '#f3d3c2'), (900, 112, 82, '#efe2c4'), (1030, 116, 126, '#f3d3c2'), (1170, 130, 98, '#dfe3d6'), (1320, 120, 120, '#efe2c4')))
    s += tendal(372, 836, 590, 11, ((.08, 'calcetin', CORAL, CORAL_E), (.24, 'camisa', '#f3a58c', CORAL), (.45, 'calzon', NATA, CORAL), (.64, 'pantalon', TEAL, TEAL_E), (.79, 'calcetin', MOST, MOST_E), (.91, 'calcetin', AUGA, TEAL)), 1, 84)
    s += G(330, 690, g(cangrexo(3, 'triste'), 'bota-c'), .62)
    s += R(-1500, -900, 4200, 1700, '#6a5a84', 0, ' class="sombra-v" style="opacity:.52"')
    face = caras('nube', cn(3, 'abertos', 'apertada', dx=6, dy=4, cellas=6, mof=.7), cn(3, 'forza', 'apertada', cellas=-4, mof=1), cn(4, 'medio', 'apertada', dx=0, dy=8, cellas=-5, mof=1))
    s += actor('nube', ((500, 366, 0, .6), (606, 300, 0, 1.34)), g(nube_n(4, face, .95, 'caidos', tirita_b()), 'flota'))
    return lamina(s, alt, (262, 154, 690, 540))


# ---------- 7. A pregunta ----------
def tellado_v(y, c='#b86a5a', e='#96524a'):
    """Un tellado que ocupa todo o ancho. y: o cume."""
    s = P(f'M-1500 {y}H2700V900H-1500Z', c) + liña(''.join(f'M{-460 + (j % 2) * 26} {y + 34 + j * 30}' + 'q26 24 52 0' * 42 for j in range(6)), e, 6)
    return s + ''.join(R(x, y - 13, 66, 24, ('#c97b68', '#c07262')[k % 2], 12) for k, x in enumerate(range(-460, 1660, 62)))


def caracol():
    return P('M-26 0C-14-8 10-6 24-6 26-18 30-24 36-24 44-22 42-8 36-2 30 1-10 1-26 0Z', '#e6c79c') + liña('M35-22 32-33M40-21 43-32', '#e6c79c', 3) + C(4, -16, 16, '#c8925a') + liña('M4-16a4 4 0 0 1 8 1 8 8 0 0 1-15 2 12 12 0 0 1 11-14', '#8f5f31', 3) + C(38, -15, 1.8, T)


def l7(alt):
    s = ceo_n('#8a789e') + nube(170, 210, 1.3, '#9786aa') + nube(1130, 280, 1.4, '#9786aa')
    s += lonxe(560, '#6f7f9a', '#7a6f88', '#72677f', True, '#8797b0')
    face = caras('nube', cn(4, 'medio', 'apertada', dx=-9, dy=3, cellas=-4, mof=1), cn(4, 'abertos', 'apertada', dx=11, dy=6, cellas=5, mof=1), cn(4, 'abertos', 'tremor', dx=11, dy=9, cellas=12, mof=.8, bagoa=True))
    s += G(514, 366, g(nube_n(4, face, 1, 'barriga', tirita_b()), 'treme-n'), 1.24)
    s += tellado_v(618)
    de_pe = nena(1.42, (-38, -66, -44, -84), (36, -62, 34, -44), dict(dx=-5, boca='o'), dict(dx=-5, boca='o'))
    senta = G(0, 0, nena_sentada((-36, -34, -30, -22), (36, -34, 30, -22), dict(dx=-5, boca='sorriso', rot=-7), dict(dx=-5, boca='sorriso', rot=-7)), 1.5)
    s += G(862, 612, g(re.sub(r'class="(antes|despois)"', r'class="n-\1"', de_pe), 'antes') + g(re.sub(r'class="(antes|despois)"', r'class="n-\1"', senta), 'despois senta-n'))
    s += actor('caracol', ((640, 606, 0, 1), (738, 606, 0, 1)), caracol())
    return lamina(s, alt, (268, 176, 670, 516))


# ---------- 8. O trono ----------
def l8(alt):
    s = ceo_n('#8a789e') + raios(600, 420, '#9382a7', 'raios') + g(ceo_n('#f2b24a') + raios(600, 420, '#f8cd74', 'raios'), 'despois tarde estoupa')
    voa = lambda x, y, d, e, r, k: G(x, y, g(d, f'voa v-{k}'), e, rot=r, cls='despois tarde')
    s += voa(330, 330, prenda('calcetin'), 1.2, -40, 1) + voa(958, 316, prenda('calzon', NATA, CORAL), 1.1, 28, 2) + voa(296, 540, prenda('camisa', TEAL, TEAL_E), 1, -26, 3) + voa(930, 520, prenda('calcetin', MOST, MOST_E), 1.2, 50, 2)
    s += voa(804, 336, lazo(0), 1.3, 34, 3) + voa(1040, 430, g_punta(), .9, 24, 1) + voa(190, 420, ovella(True), 1, -18, 2)
    face = caras('nube', cn(4, 'abertos', 'tremor', cellas=12, mof=.9, bagoa=True), cn(4, 'pratos', 'apertada', cellas=10, mof=1.15), cn(4, 'forza', 'apertada', cellas=-5, mof=1.35), cn(2, 'forza', 'arroto', cellas=-14, y=-58))
    s += G(600, 462, g(nube_n(4, face, 0, 'barriga', G(0, 92, g(P(pico_d(11, 58, 40, 6), MEL, f' stroke="{MEL}" stroke-width="7" opacity=".85"'), 'dentro-n'), 1.05, cls='antes tarde') + g(lazo(), 'antes tarde') + tirita_b(), lazo_=''), 'preme'), 1.32)
    s += ''.join(letras(k, x, y, d, w, '#fffaec', r, '#5f4f74') for k, x, y, d, w, r in ((1, 420, 236, 'brr…', 60, -8), (2, 780, 236, 'brrrr…', 76, 7)))
    s += berro(604, 262, 'BRRROAAAP!', 108, -4, cls='despois tarde berro')
    return lamina(s, alt, (270, 158, 660, 536))


# ---------- 9. O pé ----------
def pingas_c(x0, x1, y0, y1, n, semente=3):
    r = _r(semente)
    return ''.join(G(r.randint(x0, x1), r.randint(y0, y1), P('M0-13C6-4 9 0 9 5A9 9 0 0 1-9 5C-9 0-6-4 0-13Z', '#79b3bb'), round(r.uniform(.7, 1.1), 2), cls=f'chove d{k % 4}') for k in range(n))


def l9(alt):
    s = ceo_n('#c5e3dd') + C(866, 250, 92, '#fdf0d0') + C(866, 250, 62, '#f8cf6e') + nube(1140, 300, .8, '#dff0ea') + nube(130, 250, 1, '#dff0ea') + lonxe(560, '#7fbcc2')
    s += P('M-1500 640C-600 622 100 650 640 634S1700 622 2700 640V900H-1500Z', '#a9b274')
    s += ''.join(G(x, 660, casa_v(w, h, c)) for x, w, h, c in ((-150, 130, 96, '#efe2c4'), (20, 110, 130, '#f3d3c2'), (160, 124, 100, '#dfe3d6'), (1050, 116, 126, '#f3d3c2'), (1190, 130, 98, '#dfe3d6')))
    s += G(872, 740, casa_v(196, 150, '#efe2c4'))
    s += tendal(300, 760, 590, 9, ((.09, 'calcetin', CORAL, CORAL_E), (.26, 'camisa', '#f3a58c', CORAL), (.84, 'pantalon', TEAL, TEAL_E)), 1, 84)
    s += g(pingas_c(392, 736, 520, 690, 40), 'despois tarde')
    face = caras('nube', cn(0, 'medio', 'ondas', dx=8, dy=8, cellas=9), cn(0, 'felices', 'aberta', cellas=5, k=4.4, y=-56))
    pe = G(52, 178, tirita(), .74, rot=8, cls='despois tarde posta')
    s += G(560, 368, g(nube_n(0, face, 0, 'caidos', '', False, pe), 'ri-n'), .98)
    s += G(554, 234, g(g_punta(), 'erizada'), .86)
    s += actor('tirita', ((560, 464, -12, .9), (611, 542.4, 8, .725)), tirita(), 'solta')
    ri = lambda b, o: dict(dx=-4, boca=b, ollos=o)
    tarde = lambda d: d.replace('class="antes"', 'class="antes tarde"').replace('class="despois"', 'class="despois tarde"')
    s += G(862, 556, g(tarde(nena(1.12, (-40, -64, -30, -50), (40, -66, 30, -50), ri('o', 'abertos'), ri('aberta', 'pechados'))), 'ri-a'))
    s += G(326, 262, g(caras('avion', avion('abertos', 'triste', 7, True), avion('felices', 'sorriso', 4, True)), 'chega'), .84)
    s += G(556, 694, g(tarde(cangrexo(1, 'muda').replace('class="boca-t"', 'class="antes"').replace('class="boca-s"', 'class="despois"')) + g(liña('M58-60V-104', MAD_E, 5) + P('M-6-98C2-146 114-146 122-98 108-108 94-108 82-98 68-108 48-108 34-98 22-108 8-108-6-98Z', CORAL) + P('M34-98C36-120 46-134 58-134S80-120 82-98C68-108 48-108 34-98Z', CORAL_E, ' opacity=".6"'), 'despois tarde'), 'ri-a a2'), .74)
    return lamina(s, alt, (262, 150, 680, 544))


# ---------- 10. O último trono ----------
def l10(alt):
    traz = f' stroke="{MALVA}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="16 13" fill="none"'
    oco = f'<svg class="debuxo" data-accion="392 382 416 250" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 508, f"<path d={chr(34)}{pico_d(12, 196, 138, 8, .62, 1)}{chr(34)}{traz}/>", cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    nu = G(96, 178, nube_n(1, cn(1, 'abertos', 'sorriso', dx=10, dy=2, cellas=6), 0, 'nada', '', False, G(52, 178, tirita(), .74, rot=8)), .86) + G(104, 56, g_punta().replace(NATA, '#dacfe1'), .7)
    ne = G(118, 214, nena(1.5, (-40, -66, -50, -84), (34, -62, 36, -46), dict(dx=-6), dict(dx=-6)))
    ne = ne.replace('class="antes"', 'class="n-antes" style="display:none"').replace('class="despois"', '')
    ov = G(74, 104, ovella(True).replace('#dccfe2', '#bbabc9').replace('#fffaf0', '#dacfe1'), 1.02)  # sobre o papel, a la branca non se vería
    av = G(110, 56, avion('abertos', 'sorriso', 4), .92, flip=True)
    cr = G(66, 100, cangrexo(2, 'sorriso'), .84)
    po = G(74, 150, polbo_mesa('aberto', 'sorriso', 3), 1.05)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-nube", 250, 350, nu)}{beira("b-nena", 170, 214, ne)}{beira("b-avion", 210, 120, av)}{beira("b-ovella", 150, 110, ov)}{beira("b-cangrexo", 132, 104, cr)}{beira("b-polbo", 150, 150, po)}</div>'


# ====================== Miniaturas ======================
def mini():
    """A nube en pequeno, cos mofletes cheos, para acompañar a ligazón da portada."""
    s = P(CORPO_N, TONS[2][1]) + f'<g transform="translate(-10 -12) scale(.95)">{P(CORPO_N, TONS[1][0])}</g>'
    s += ''.join(C(q * 118, 14, 40, '#f6eff6') + C(q * 118, 14, 27, CORAL, ' opacity=".6"') + C(q * 48, -40, 30, NATA) + C(q * 48 + 4, -38, 18, T) for q in (-1, 1)) + liña('M-20 20H20', T, 14) + P(pico_d(9, 50, 32, 6), RAIO, ' transform="translate(0 88)"')
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(23, 21, g(s, "curiosa"), .118), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a nube, cos mofletes cheos, enriba da vila."""
    s = R(0, 0, 200, 259, MALVA_C) + C(158, 52, 30, '#f6dfb4') + R(0, 226, 200, 33, '#76648c') + G(48, 240, casa_v(110, 84, '#efe2c4'), .5) + G(150, 240, casa_v(110, 96, '#f3d3c2'), .5)
    return s + G(98, 126, nube_n(1, cn(1, 'abertos', 'apertada', dx=7, dy=-5, cellas=9, mof=.9), .62, 'nada'), .46)


def marcador():
    """O progreso: a nube, que vai deixando pingas detrás."""
    d = P('M-13-4A6 6 0 0 1-12-14 7 7 0 0 1-1-19 7.500 7.500 0 0 1 11-14 6 6 0 0 1 13-4 9 9 0 0 1 4-3 9 9 0 0 1-5-3 9 9 0 0 1-13-4Z'.replace('.500', '.5'), MALVA) + ''.join(C(x, -11, 2.7, NATA) + C(x + .6, -10.8, 1.5, T) for x in (-4, 4)) + liña('M-2-6.5h4', T, 1.4) + C(-9, -7.5, 2.2, CORAL) + C(9, -7.5, 2.2, CORAL) + P('M1-3-3 2H0L-2 5 4 0H1L3-3Z', RAIO)
    return f'<svg class="nubiña" viewBox="-18 -21 36 27" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha nube de lazo cos mofletes inchados terma da barriga, onde se lle adiviña un trono. Enriba dela dorme unha gaivota e debaixo hai unha vila con roupa tendida', 'Una nube con pajarita y los mofletes hinchados se sujeta la barriga, donde se le adivina un trueno. Encima de ella duerme una gaviota y debajo hay un pueblo con ropa tendida'), (), (), ()),
    ('traga', 1, ('Unha nube branca de lazo abre moito a boca. Diante ten un trono pequeno, amarelo e enfadado. Un pé da nube está colorado e un avión con botas marcha voando', 'Una nube blanca con pajarita abre mucho la boca. Delante tiene un trueno pequeño, amarillo y enfadado. Un pie de la nube está colorado y un avión con botas se va volando'),
     ('Era unha nube moi educada. Un día veulle un trono á boca.', 'Era una nube muy educada. Un día le vino un trueno a la boca.'), ('Que o trague', 'Que se lo trague'),
     ('E tragouno enteiro, por non molestar.', 'Y se lo tragó entero, por no molestar.')),
    ('nada', 3, ('A nube sorrí á forza e bota faíscas. Enriba dela dorme unha gaivota con antifaz', 'La nube sonríe a la fuerza y echa chispas. Encima de ella duerme una gaviota con antifaz'),
     ('—Non me pasa nada —dicía. E saltábanlle faíscas ao falar.', '—No me pasa nada —decía. Y le saltaban chispas al hablar.'), ('Pregúntalle outra vez', 'Pregúntale otra vez'),
     ('A gaivota que durmía enriba espertou cun peiteado novo.', 'La gaviota que dormía encima se despertó con un peinado nuevo.')),
    ('reves', 1, ('Un cangrexo explícalle á nube como beber dun vaso cunha palla. Dentro do vaso hai un peixe', 'Un cangrejo le explica a la nube cómo beber de un vaso con una pajita. Dentro del vaso hay un pez'),
     ('O cangrexo sabía un remedio: beber auga do revés.', 'El cangrejo sabía un remedio: beber agua del revés.'), ('Dálle a volta', 'Dale la vuelta'),
     ('Agora tiña un trono e tamén impo.', 'Ahora tenía un trueno y también hipo.')),
    ('ovellas', 3, ('Tres ovellas feitas de nube agardan para saltar por riba da nube gris e da gaivota despeiteada', 'Tres ovejas hechas de nube esperan para saltar por encima de la nube gris y de la gaviota despeinada'),
     ('A gaivota sabía outro: contar ovellas de nube.', 'La gaviota sabía otro: contar ovejas de nube.'), ('Conta ovellas', 'Cuenta ovejas'),
     ('Unha, dúas… e a terceira saíu co pelo liso.', 'Una, dos… y la tercera salió con el pelo liso.')),
    ('tirita', 1, ('Un polbo asoma do mar cun botiquín e ofrécelle unha tirita á nube, que ten un pé moi colorado', 'Un pulpo asoma del mar con un botiquín y le ofrece una tirita a la nube, que tiene un pie muy colorado'),
     ('O polbo trouxo unha tirita. As tiritas valen para todo.', 'El pulpo trajo una tirita. Las tiritas valen para todo.'), ('Ponlla na barriga', 'Pónsela en la barriga'),
     ('Quedaba moi ben. Pero non era aí.', 'Quedaba muy bien. Pero no era ahí.')),
    ('sombra', 1, ('A nube, cada vez máis escura, está ao lado do sol. Debaixo, na vila, hai calcetíns, camisas e uns calzóns enormes tendidos', 'La nube, cada vez más oscura, está al lado del sol. Debajo, en el pueblo, hay calcetines, camisas y unos calzones enormes tendidos'),
     ('E a nube inchábase, inchábase, e non dicía nada.', 'Y la nube se hinchaba, se hinchaba, y no decía nada.'), ('Que se inche', 'Que se hinche'),
     ('Tapou o sol. Xusto o día de tender a roupa.', 'Tapó el sol. Justo el día de tender la ropa.')),
    ('pregunta', 1, ('Unha nena, de pé enriba dun tellado, mira a nube enorme e escura. Polo cume pasa un caracol', 'Una niña, de pie encima de un tejado, mira la nube enorme y oscura. Por la cumbre pasa un caracol'),
     ('Unha nena subiu ao tellado. —Que che pasa? —preguntou.', 'Una niña subió al tejado. —¿Qué te pasa? —preguntó.'), ('Agarda', 'Espera'),
     ('E sentou a esperar. Non tiña présa ningunha.', 'Y se sentó a esperar. No tenía ninguna prisa.')),
    ('trono', 3, ('A nube treme, moi de preto, cos mofletes a piques de rebentar e as mans na barriga', 'La nube tiembla, muy de cerca, con los mofletes a punto de reventar y las manos en la barriga'),
     ('A nube tremeu. Viña o trono máis grande do mundo.', 'La nube tembló. Venía el trueno más grande del mundo.'), ('Apértalle a barriga', 'Apriétale la barriga'),
     ('BRRROAAAP! Soou igualiño ca un arroto.', '¡BRRROAAAP! Sonó igualito que un eructo.')),
    ('pe', 1, ('A nube, outra vez branca, mira o seu pé colorado. A tirita está na barriga. Volve o avión das botas, cun ramo de flores', 'La nube, otra vez blanca, se mira el pie colorado. La tirita está en la barriga. Vuelve el avión de las botas, con un ramo de flores'),
     ('—É que un avión me pisou un pé —dixo a nube.', '—Es que un avión me pisó un pie —dijo la nube.'), ('Ponlle ben a tirita', 'Ponle bien la tirita'),
     ('Riron tanto que choveu un pouco. Houbo que tender outra vez.', 'Se rieron tanto que llovió un poco. Hubo que tender otra vez.')),
    ('fin', 0, ('Unha páxina en branco co contorno dun estoupido. Polos bordos asoman a nube coa tirita no pé, a gaivota despeiteada, a nena, o avión, a ovella de pelo liso, o cangrexo e o polbo', 'Una página en blanco con el contorno de un estallido. Por los bordes asoman la nube con la tirita en el pie, la gaviota despeinada, la niña, el avión, la oveja de pelo liso, el cangrejo y el pulpo'),
     ('O último trono non está aquí. Soltádeo vós. Quen fai tremer a casa?', 'El último trueno no está aquí. Soltadlo vosotros. ¿Quién hace temblar la casa?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('A nube que tragou un trono', 'La nube que se tragó un trueno'),
    rotulo=('<span>A nube</span> <span>que tragou</span> <span>un <b>trono</b></span>', '<span>La nube</span> <span>que se tragó</span> <span>un <b>trueno</b></span>'),
    subtitulo=('Un conto para ler xuntos. O ruído final ponédelo vós.', 'Un cuento para leer juntos. El ruido final lo ponéis vosotros.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados={}, ruidos={}, ruidos_despois={'trono': ('BRRROAAAP!', '¡BRRROAAAP!')}, rematada={},
    marcador=marcador, mini=mini, tras=tras,
    meta=(('A nube que tragou un trono | Un conto para ler xuntos', 'A nube que tragou un trono, un conto ilustrado para ler xuntos, en galego e en castelán. Unha nube moi educada garda un trono na barriga para non molestar, e cada vez incha máis.'),
          ('La nube que se tragó un trueno | Un cuento para leer juntos', 'La nube que se tragó un trueno, un cuento ilustrado para leer juntos, en gallego y en castellano. Una nube muy educada se guarda un trueno en la barriga para no molestar, y cada vez se hincha más.')),
    compartir=('Portada do conto: unha nube de lazo cos mofletes inchados terma da barriga, cunha gaivota durmida enriba', 'Portada del cuento: una nube con pajarita y los mofletes hinchados se sujeta la barriga, con una gaviota dormida encima'),
    cor=MALVA)
