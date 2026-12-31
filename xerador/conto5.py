"""«A escavadora que falaba baixiño»: os textos e as doce láminas. O reparto común e a maqueta están en libro.py.

O brazo da escavadora ten tres anacos, coma os de verdade: pluma, brazo e pa. `brazo_e` colócaos segundo tres ángulos e
`alcanza` di que ángulos fan falta para chegar a un punto; conto5.js fai as mesmas contas para que se poida cavar co dedo.
Orixe das máquinas: o centro da base, no chan. Orixe da pa: o eixe polo que colga do brazo.
"""
from libro import *
from conto2 import de_noite
from conto3 import boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`

_r = random.Random
_f = iter(range(1, 99999))  # ids propios; levan un «w» diante para que `noite` non os tome por cores
AMA, AMA_E, AMA_C = '#efb440', '#cb8d20', '#f8cf77'
FERRO, FERRO_E, FERRO_C = '#466470', '#29454f', '#6f8f97'
VIDRO, VIDRO_C = '#c4e2de', '#e1f1ee'
TERRA, TERRA_E, TERRA_C = '#b9814f', '#95643b', '#cf9c69'
AR, AR_E, AR_C = '#ecd09a', '#d2ae74', '#f6e2b8'  # a area
VERDE, VERDE_E, VERDE_C = '#a3a86c', '#7f864c', '#c2c78c'
GRIS, GRIS_E = '#c3c8bf', '#9aa39b'  # o formigón
FACHADA, FACHADA_E = '#41707b', '#356069'
butt = ' style="stroke-linecap:butt"'
noite = lambda d, k=.5, fondo=(16, 36, 58): de_noite(d, k, fondo)


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="w{i}">{forma}</clipPath><g clip-path="url(#w{i})"{extra}>{dentro}</g>'


def luz(x, y, r, c='#ffdf94', o=.5, cls='', medio=.45):
    """Un resplandor que se esvae cara a fóra."""
    i = next(_f)
    s = f'<radialGradient id="w{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="{medio}" stop-color="{c}" stop-opacity="{round(o * .42, 3)}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    return s + C(n1(x), n1(y), n1(r), f'url(#w{i})', f' class="{cls}"' if cls else '')


# ====================== A escavadora ======================
EIXE, L1, L2 = (112, -138), 262, 176  # onde nace a pluma e canto miden os dous anacos do brazo
SOSTEN = (-60, 78, 0)  # coa pa diante da cara, coma quen sostén algo


def alcanza(x, y):
    """Os ángulos da pluma e do brazo para que o eixe da pa quede en (x, y)."""
    dx, dy = x - EIXE[0], y - EIXE[1]
    d = min(L1 + L2 - 1, max(L1 - L2 + 20, math.hypot(dx, dy)))
    a1 = math.atan2(dy, dx) - math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))
    px, py = EIXE[0] + L1 * math.cos(a1), EIXE[1] + L1 * math.sin(a1)
    return round(math.degrees(a1), 1), round(math.degrees(math.atan2(y - py, x - px)), 1)


def xunta(p, ang, x, y=0):
    """Un punto dun anaco do brazo, visto desde a máquina."""
    a = math.radians(ang)
    return p[0] + x * math.cos(a) - y * math.sin(a), p[1] + x * math.sin(a) + y * math.cos(a)


def cilindro(a, b, cls=''):
    m = (a[0] + (b[0] - a[0]) * .6, a[1] + (b[1] - a[1]) * .6)
    q = lambda p: f'{n1(p[0])} {n1(p[1])}'
    return g(liña(f'M{q(a)}L{q(b)}', '#e6e9df', 6.5) + liña(f'M{q(a)}L{q(m)}', FERRO_E, 13), cls)


def ovo(crac=False):
    """Orixe: a base. Pintas coma as da area."""
    s = P('M0-46C13-46 19-27 19-16A19 17 0 0 1-19-16C-19-27-13-46 0-46Z', '#efe3c4') + P('M10-42C17-34 19-24 19-16A19 17 0 0 1-4 .6C10-2 15-14 14-26Z', '#dccba2')
    s += ''.join(elipse(x, y, a, b, '#7a6248') for x, y, a, b in ((-8, -30, 2.6, 1.9), (3, -37, 2, 1.5), (7, -24, 2.7, 2), (-4, -17, 2.2, 1.7), (-13, -15, 1.7, 1.4), (12, -13, 2, 1.5), (3, -8, 2.4, 1.6), (-3, -26, 1.2, 1), (-9, -6, 1.6, 1.2)))
    return s + (liña('M-18-24l7 5 5-7 6 7 6-7 6 6 6-5', '#4d3a2a', 2.6) if crac else '')


def pa(carga='', cheo=True):
    """A pa, coa boca cara arriba. carga: o que asoma por riba da area."""
    s = (g(P('M-106 16C-90-6-64-20-38-20-10-20 8-10 20 6Z', AR) + P('M-20-18C-2-16 10-8 20 6H-30C-16 0-14-8-20-18Z', AR_E, ' opacity=".7"') + carga, 'carga') if cheo or carga else '')
    s += ''.join(P(f'M{x} {y}l-21-7 9 15Z', '#dfe4da') for x, y in ((-106, 14), (-105, 33), (-98, 51)))
    s += P('M24 0C38 44 16 91-34 93-78 94-106 64-114 14Q-46 22 24 0Z', FERRO) + P('M24 0C38 44 16 91-34 93-52 93-66 88-78 79-20 84 8 48 4 6Z', FERRO_E, ' opacity=".55"') + liña('M-112 17Q-46 25 24 3', FERRO_C, 8)
    s += liña('M-84 42C-74 62-58 72-40 74', FERRO_C, 4, ' opacity=".7"')
    return s + P('M-15-13 15-16 27 8-20 18Z', FERRO) + C(0, 0, 8, FERRO_E) + C(0, 0, 3.4, '#dfe4da')


def pluma():
    s = P('M-15-15C38-80 92-104 142-88L268-20Q280 0 264 19L236 14C190-6 146-32 116-28 80-22 44 12 14 19Z', AMA)
    s += P('M14 19C44 12 80-22 116-28 146-32 190-6 236 14L264 19Q270 12 272 5C232-6 160-50 112-46 70-40 40-2 6 6Z', AMA_E, ' opacity=".75"') + liña('M40-50C76-80 106-88 138-76', AMA_C, 6)
    return s + C(0, 0, 13, FERRO) + C(0, 0, 5, '#dfe4da')


def brazo_l():
    s = cilindro((6, -42), (132, -32)) + P('M-56-12-42-31 34-36 184-13Q194 0 184 13L22 22-50 8Z', AMA) + P('M-52 0-50 8 22 22 184 13Q189 7 190 2L24 10Z', AMA_E, ' opacity=".75"')
    return s + liña('M134-32 172-8', FERRO, 9) + C(0, 0, 12, FERRO) + C(0, 0, 4.6, '#dfe4da') + C(-46, -10, 5, FERRO_E)


def brazo_e(a1, a2, a3, carga='', cheo=True):
    """Os tres anacos e os dous cilindros que os moven."""
    p1 = xunta(EIXE, a1, L1)
    p2 = xunta(p1, a2, L2)
    peza = lambda cls, p, a, d: f'<g class="{cls}" style="transform:translate({n1(p[0])}px,{n1(p[1])}px) rotate({n1(a)}deg)">{d}</g>'
    s = cilindro((EIXE[0] + 26, EIXE[1] + 54), xunta(EIXE, a1, 118, -30), 'cil-1') + peza('pa-e', p2, a3, pa(carga, cheo)) + peza('brazo-l', p1, a2, brazo_l())
    return g(cilindro(xunta(EIXE, a1, 112, -92), xunta(p1, a2, -46, -10), 'cil-2') + s + peza('pluma', EIXE, a1, pluma()), 'brazo-e')


def eiruga(w=262, h=64):
    d = lambda k: f'M{n1(-w / 2 + h / 2)} {n1(-h + k)}H{n1(w / 2 - h / 2)}A{n1(h / 2 - k)} {n1(h / 2 - k)} 0 0 1 {n1(w / 2 - h / 2)} {n1(-k)}H{n1(-w / 2 + h / 2)}A{n1(h / 2 - k)} {n1(h / 2 - k)} 0 0 1 {n1(-w / 2 + h / 2)} {n1(-h + k)}Z'
    s = P(d(0), T) + f'<path class="elos-e" d="{d(4)}" fill="none" stroke="{FERRO}" stroke-width="8" stroke-dasharray="13 7"{butt}/>' + P(d(13), FERRO_E)
    x = w / 2 - h / 2
    s += ''.join(C(k * x, -h / 2, 19, FERRO_C) + C(k * x, -h / 2, 8, NATA) for k in (-1, 1)) + ''.join(C(k, -h / 2 + 7, 11, FERRO_C) + C(k, -h / 2 + 7, 4, NATA) for k in (-58, -20, 20, 58))
    return s + R(-34, -h + 9, 68, 8, FERRO_C, 4)


def raias_perigo(x, y, w, h, paso=22, c=T, fondo=AMA):
    return corta(R(x, y, w, h, '#000', 5), R(x, y, w, h, fondo) + ''.join(P(f'M{n1(x + k * paso)} {y + h}l{h} {-h}h{paso / 2}l{-h} {h}Z', c) for k in range(-int(h / paso) - 1, int(w / paso) + 1)))


def cabina_e(cara):
    s = P('M-160-80V-146Q-160-182-124-182H-20V-80Z', AMA) + P('M-160-80V-146Q-160-182-124-182H-104V-80Z', AMA_E) + raias_perigo(-160, -112, 56, 22) + liña('M-86-158H-56M-86-142H-56M-86-126H-56', AMA_E, 6)
    s += R(-100, -238, 15, 62, FERRO, 5) + R(-104, -246, 23, 12, FERRO_E, 5)
    s += R(-52, -322, 172, 244, AMA, 26) + P('M120-104V-296A26 26 0 0 0 94-322H80V-78H94A26 26 0 0 0 120-104Z', AMA_E, ' opacity=".5"')
    s += R(-34, -302, 138, 100, FERRO_E, 20) + R(-28, -296, 126, 88, VIDRO, 15) + corta(R(-28, -296, 126, 88, '#000', 15), P('M-40-200 30-310H58L-12-200ZM14-200 84-310H94L24-200Z', VIDRO_C, ' opacity=".8"'))
    s += R(-62, -334, 192, 21, NATA, 10) + R(-62, -323, 192, 10, '#e6d6b0', 5)
    s += P('M-28-334v-12a18 18 0 0 1 36 0v12Z', CORAL) + P('M-20-342a11 11 0 0 1 10-11', '#f3a58c') + R(-34, -338, 48, 8, FERRO_E, 4)
    return s + cara


def cara_e(como='abertos', b='sorriso', dx=5, dy=0, cellas=0, k=2.1):
    """A cara: os ollos no parabrisas, os limpaparabrisas de cellas e os faros de meixelas."""
    s = ''.join(C(35 + s_ * 58, -170, 13, FERRO_E) + C(35 + s_ * 58, -170, 9.5, '#fbd9a0') + C(35 + s_ * 58, -170, 9.5, CORAL, ' opacity=".5"') for s_ in (-1, 1))
    s += ollos(35, -250, 28, 21, como, dx, dy, AMA_E, T) + boca(35 + dx * .5, -178, b, k, T)
    return s + ''.join(liña(f'M{n1(35 + s_ * 11)} {n1(-283 - cellas)}L{n1(35 + s_ * 50)} {n1(-283 + cellas * .6)}', T, 6) for s_ in (-1, 1))


def escavadora(cara, a1, a2, a3, carga='', cheo=True, enriba=''):
    return g(g(brazo_e(a1, a2, a3, carga, cheo) + R(-70, -84, 140, 22, FERRO_E, 6) + cabina_e(cara) + enriba, 'corpo-e'), 'escava') + g(eiruga(), 'eirugas')


def ninho(paxaro, dentro, x=-50, e=1.06):
    """O que vai enriba da area: a píllara e, diante dela, o ovo."""
    return paxaro + G(x, 2, dentro, e)


# ====================== O camión ======================
def roda(r=37):
    return C(0, 0, r, T) + f'<circle r="{r - 3.5}" fill="none" stroke="{FERRO}" stroke-width="6" stroke-dasharray="9 6.2"{butt}/>' + C(0, 0, n1(r * .56), FERRO_C) + C(0, 0, n1(r * .4), NATA) + ''.join(C(n1(r * .24 * math.cos(k * 1.2566)), n1(r * .24 * math.sin(k * 1.2566)), 2.6, FERRO) for k in range(5))


RODAS = (-112, -30, 112)
CARGAS = ('M-160-150C-130-172-90-178-60-164-40-156-24-150-6-150V-120H-160Z', 'M-176-168C-140-206-100-214-64-198-40-188-14-176 10-166V-120H-176Z', 'M-190-182C-150-236-104-250-60-230-30-216 0-198 26-182V-120H-190Z')


def cara_c(como='abertos', b='sorriso', dx=3, dy=0, cellas=0, k=1.5):
    s = ''.join(C(x, -96, 10, FERRO_E) + C(x, -96, 7, '#fbd9a0') + C(x, -96, 7, CORAL, ' opacity=".5"') for x in (62, 148))
    s += ollos(103, -160, 20, 15.5, como, dx, dy, TEAL_E, T) + boca(104 + dx * .5, -104, b, k, T)
    return s + ''.join(liña(f'M{n1(103 + s_ * 8)} {n1(-184 - cellas)}L{n1(103 + s_ * 35)} {n1(-184 + cellas * .6)}', T, 5) for s_ in (-1, 1))


def camion(cara, carga='', rodas=None):
    """Mira á dereita. carga: o que leva na caixa, debuxado por detrás do costado."""
    s = R(-172, -70, 330, 18, FERRO_E, 6) + R(37, -238, 11, 60, FERRO, 4) + R(34, -244, 17, 9, FERRO_E, 4)
    s += carga + P('M-184-74-204-186H40L30-74Z', '#f3e4c2') + P('M-184-74-188-96H32L30-74Z', TEAL) + liña('M-150-180-138-100M-98-180-92-100M-46-180-46-100M4-180 0-100', '#dcc79a', 6) + liña('M-204-187H42', TEAL_E, 11)
    s += P('M46-62V-184Q46-214 76-214H126Q148-214 154-192L168-128V-62Z', TEAL) + P('M154-192 168-128V-62H150V-128L138-196Q136-208 126-214 148-214 154-192Z', TEAL_E, ' opacity=".6"')
    s += P('M60-128V-184Q60-198 74-198H128Q138-198 141-187L151-128Z', TEAL_E) + P('M65-133V-182Q65-193 76-193H126Q134-193 137-184L145-133Z', VIDRO) + P('M72-133 104-193H118L86-133Z', VIDRO_C, ' opacity=".8"') + R(38, -78, 142, 17, NATA, 8.5)
    return s + cara + g(''.join(G(x, -37, g(roda(), 'roda')) for x in RODAS) if rodas is None else rodas, 'rodas')


# ====================== A grúa ======================
def celosia(x0, y0, x1, y1, ancho, paso, c=CORAL, c2=CORAL_E, w=7):
    """Un treito de ferro en zigzag entre dous puntos, na horizontal ou na vertical."""
    n = max(1, round(math.hypot(x1 - x0, y1 - y0) / paso))
    vert = x0 == x1
    pt = lambda k, l: (x0 + l * ancho / 2, y0 + (y1 - y0) * k / n) if vert else (x0 + (x1 - x0) * k / n, y0 + l * ancho / 2)
    zz_ = 'M' + 'L'.join('{} {}'.format(*map(n1, pt(k, 1 if k % 2 else -1))) for k in range(n + 1))
    beiras = ''.join('M{} {}L{} {}'.format(*map(n1, (*pt(0, l), *pt(n, l)))) for l in (-1, 1))
    return liña(zz_, c2, n1(w * .62)) + liña(beiras, c, w)


def cara_g(como='abertos', b='sorriso', dx=-3, dy=2, cellas=0, k=1.4):
    s = C(-104, -8, 8.5, CORAL_E) + C(-104, -8, 6, '#fbd9a0') + C(-34, -8, 8.5, CORAL_E) + C(-34, -8, 6, '#fbd9a0')
    s += ollos(-69, -52, 18, 14, como, dx, dy, CORAL_E, T) + boca(-69 + dx * .5, -13, b, k, T)
    return s + ''.join(liña(f'M{n1(-69 + s_ * 7)} {n1(-74 - cellas)}L{n1(-69 + s_ * 32)} {n1(-74 + cellas * .6)}', T, 4.6) for s_ in (-1, 1))


def cabina_g(cara):
    """Orixe: a xunta da pluma co mastro."""
    s = R(-122, -96, 106, 112, CORAL, 18) + P('M-16-10V-78A18 18 0 0 0-34-96H-44V16H-34A18 18 0 0 0-16-2Z', CORAL_E, ' opacity=".5"') + R(-114, -86, 90, 62, CORAL_E, 13) + R(-109, -81, 80, 52, VIDRO, 9) + P('M-98-29-70-81H-58L-86-29Z', VIDRO_C, ' opacity=".8"')
    return s + cara


def gancho():
    """Orixe: onde remata o cable."""
    return R(-15, 0, 30, 26, AMA, 6) + P('M-15 8 3 26H-9L-15 20ZM-3 0 15 18V7L8 0Z', T) + liña('M0 26v9a12 12 0 1 1-12 12', FERRO_E, 7)


def grua(cara, alto, pluma_=560, contra=170):
    """O mastro sobe desde o chan e a pluma vai cara á esquerda. O que colga vai á parte, en `carro`."""
    s = R(-46, -14, 92, 16, GRIS_E, 4) + celosia(0, -10, 0, -alto, 42, 42)
    y = -alto - 34
    s += liña(f'M0 {y - 96}L{n1(-pluma_ * .74)} {y - 22}M0 {y - 96}L{contra - 16} {y - 12}', FERRO, 4.5)
    s += celosia(-pluma_, y, contra, y, 30, 34, w=6.5) + P(f'M-20 {y - 14}L-6 {y - 102}H6L20 {y - 14}Z', CORAL) + C(0, y - 104, 8, AMA)
    s += ''.join(R(contra - 64 + k * 26, y + 4, 22, 46, (GRIS, GRIS_E)[k % 2], 4) for k in range(3)) + R(-26, -alto - 20, 52, 24, CORAL_E, 5)
    return s + G(0, -alto + 74, g(cabina_g(cara), 'cabina-g'))


def carro(cable, colga='', cls='carro'):
    """O que corre pola pluma, co seu cable. Orixe: o bordo de abaixo da pluma. colga: o que leva no gancho."""
    return g(R(-24, -10, 48, 14, FERRO_E, 5) + C(-14, 4, 5, FERRO_C) + C(14, 4, 5, FERRO_C) + f'<path class="cable" d="M0 4V{cable}" fill="none" stroke="{FERRO_E}" stroke-width="3.5"/>' + f'<g class="colga" style="transform:translateY({cable}px)">{gancho()}{colga}</g>', cls)


# ====================== A formigoneira ======================
def formigoneira(como='abertos', dx=0, dy=0, cellas=0, xira=True):
    """De fronte, coa boca sempre aberta. Orixe: o chan, no medio das rodas."""
    s = liña('M-40-16-18-62M40-16 18-62M-40-18H40', VERDE_E, 11) + ''.join(C(x, -17, 17, T) + C(x, -17, 6.5, NATA) for x in (-47, 47))
    s += R(50, -132, 34, 52, VERDE_E, 7) + liña('M58-120h18M58-108h18M58-96h18', VERDE, 4) + C(-76, -96, 17, 'none', f' stroke="{FERRO}" stroke-width="6"') + liña('M-76-112v32M-92-96h32', FERRO, 4) + liña('M-60-96h12', FERRO_E, 8)
    s += C(0, -106, 68, VERDE) + P('M40-161A68 68 0 0 1-22-42.500C40-46 66-104 40-161Z'.replace('.500', '.5'), VERDE_E, ' opacity=".55"') + f'<circle class="engrenaxe" cx="0" cy="-106" r="62" fill="none" stroke="{VERDE_E}" stroke-width="7" stroke-dasharray="9 7.23"{butt}/>'
    dentro = C(0, -92, 38, '#33413a') + g(''.join(f'<path d="M0 0L0-38" stroke="{FERRO_C}" stroke-width="8" transform="rotate({a})"/>' for a in (20, 140, 260)), 'aspas' if xira else '', ' style="transform:translate(0px,-92px)"') + P('M-42-84C-24-94-10-76 6-84 20-91 30-84 42-86V-50H-42Z', GRIS) + liña('M-34-84C-20-91-8-75 8-83 20-88 28-83 36-84', '#dfe3da', 4)
    s += C(0, -92, 45, NATA) + corta(C(0, -92, 38, '#000'), dentro)
    s += C(-22, -160, 19, VERDE) + C(22, -160, 19, VERDE) + ollos(0, -160, 22, 14.5, como, dx, dy, VERDE_E, T)
    return s + C(-50, -120, 8, CORAL, ' opacity=".5"') + C(50, -120, 8, CORAL, ' opacity=".5"') + ''.join(liña(f'M{n1(s_ * 12)} {n1(-184 - cellas)}L{n1(s_ * 36)} {n1(-184 + cellas * .6)}', T, 4.6) for s_ in (-1, 1))


# ====================== A píllara e a pequena ======================
PIL, PIL_E, PIL_C = '#c39a6b', '#9c7449', '#dcbd92'


def pillara(estado='quieta', b='pechado'):
    """Do tamaño dunha pataca. Mira á esquerda. Orixe: o chan, entre as patas. estado: quieta, alto (ás abertas) ou choca (sentada)."""
    pes = '' if estado == 'choca' else liña('M-4-22-6-2M8-22 8-2M-6-2h-9M-6-2l-6 4M8-2h-9M8-2l-6 4', T, 3.4)
    y = 16 if estado == 'choca' else 0
    s = P('M38-46 60-38 40-30Z', PIL_E) + P('M-26-42C-26-60-6-66 12-60 32-54 44-46 46-38 38-20 20-14 4-14-16-14-26-26-26-42Z', '#fffdf6')
    if estado == 'alto':
        s += ''.join(G(4, -46, P('M-4 4C4-20 24-44 52-54 48-44 52-42 46-36 50-34 44-28 40-28 42-22 34-18 30-20 28-10 12 2 4 8Z', PIL) + P('M52-54C48-44 52-42 46-36 50-34 44-28 40-28L34-32Z', T) + liña('M10-6Q22-18 34-30', '#fffdf6', 3), flip=q, rot=r) for q, r in ((True, -34), (False, 4)))
        s += P('M-14-58C-6-62 14-62 24-54 14-48-4-50-14-58Z', PIL)
    else:
        s += P('M-14-58C6-68 38-58 52-36 34-26 10-28-2-38-10-44-14-50-14-58Z', PIL) + P('M22-40 54-34 30-28Z', T) + liña('M4-46Q18-36 34-38', PIL_E, 3)
    # a cabeza: fronte branca, antefaces negro e colar
    s += P('M-28-50C-20-42 0-42 8-52L6-60H-28Z', '#fffdf6') + P('M-26-44C-30-50-26-54-22-54L-14-42C-18-38-24-40-26-44ZM10-60C16-56 14-48 6-44L0-54Z', T)
    s += C(-12, -74, 20, '#fffdf6') + P('M-22-90C-8-100 10-92 9-74 9-66 6-62 2-60-2-74-10-84-22-90Z', PIL) + P('M-28-86Q-18-96-6-93L-12-86Q-20-86-26-80Z', T) + P('M-31-74C-22-80-2-80 7-72 4-66-4-66-10-68-20-70-26-70-31-74Z', T)
    s += {'pechado': P('M-30-74-46-70-30-66Z', T), 'aberto': P('M-29-76-50-84-34-68ZM-32-68-46-56-26-62Z', T) + P('M-32-70-38-68-30-65Z', CORAL)}[b]
    olla = {'quieta': C(-16, -74, 5.6, '#fffdf6') + C(-17, -74, 3.6, T) + C(-18, -75.5, 1.2, '#fff')}.get('quieta')
    if estado == 'dorme' or b == 'dorme':
        olla = ''
    return pes + G(0, y, s + g(olla, 'ollo-p'))


def pillara_dorme():
    """Sentada, cos ollos pechados e a cabeza afundida."""
    s = P('M40-40 66-34 42-22Z', PIL_E) + P('M-32-30C-34-54-6-62 14-56 40-50 50-34 50-24 48-4 24 0 2 0-20 0-30-10-32-30Z', '#fffdf6') + P('M-12-52C10-64 44-52 56-28 36-14 8-18-4-30-10-38-14-46-12-52Z', PIL) + P('M22-32 60-26 32-18Z', T) + liña('M4-38Q20-26 38-28', PIL_E, 3)
    s += P('M-32-34C-26-24-6-24 4-36L2-46H-30Z', '#fffdf6') + P('M-32-28C-34-34-30-38-26-38L-18-26C-22-22-30-24-32-28Z', T)
    s += C(-16, -50, 20, '#fffdf6') + P('M-26-66C-12-76 6-68 5-50 5-42 2-38-2-36-6-50-14-60-26-66Z', PIL) + P('M-32-62Q-22-72-10-69L-16-62Q-24-62-30-56Z', T) + P('M-35-50C-26-56-6-56 3-48 0-42-8-42-14-44-24-46-30-46-35-50Z', T) + P('M-34-49-49-43-33-41Z', T)
    return s + liña('M-25-49q5 4 10 0', '#fffdf6', 2.6)


def pequena(estado='mira'):
    """A que sae do ovo: unha bóla de penuxe con patas longas. Orixe: o chan. estado: mira, incha ou berra."""
    pes = liña('M-8-18-10-2M9-18 10-2M-10-2h-8M-10-2l-4 4M10-2h-8M10-2l-4 4', '#5d4a3c', 3.6)
    e = {'mira': 1, 'incha': 1.13, 'berra': .98}[estado]
    r = _r(4)
    corpo_ = C(0, -40, 29, AR_C) + P('M-24-56C-14-72 20-72 28-46 29-34 26-26 20-20 22-40 6-56-24-56Z', PIL_C) + P('M-22-28C-14-12 14-12 22-28 12-20-12-20-22-28Z', '#fffdf6')
    corpo_ = ''.join(C(n1(26.5 * math.cos(k * .2856)), n1(-40 + 26.5 * math.sin(k * .2856)), n1(4.6 + k % 3), AR_C) for k in range(22)) + corpo_
    corpo_ += ''.join(elipse(x, y, 2.2, 1.6, PIL_E) for x, y in ((-2, -64), (9, -62), (17, -54), (22, -44), (6, -56), (14, -46), (24, -34)))
    if estado == 'berra':
        cara_ = liña('M-19-52l7 4-7 4M9-52l-7 4 7 4', T, 3.4) + P('M-22-34Q-5-50 12-34L-5-41Z', T) + P('M-22-35Q-5-4 12-35-5-45-22-35Z', '#8e3b2a') + P('M-13-24Q-5-12 3-24-5-30-13-24Z', CORAL) + liña('M-22-35Q-5-47 12-35M-22-35Q-5-2 12-35', T, 3.6)
    else:
        cara_ = C(-15, -46, 7.6, '#fff') + C(6, -46, 7.6, '#fff') + C(-16, -46, 4.6, T) + C(5, -46, 4.6, T) + C(-17.6, -47.8, 1.5, '#fff') + C(3.4, -47.8, 1.5, '#fff') + P('M-10-38-4-30 1-38Q-5-42-10-38Z', T)
        cara_ += C(-23, -37, 4.4, CORAL, ' opacity=".55"') + C(14, -37, 4.4, CORAL, ' opacity=".55"') if estado == 'mira' else C(-23, -37, 7, CORAL, ' opacity=".7"') + C(14, -37, 7, CORAL, ' opacity=".7"')
    casca = G(-2, -66, P('M-20 4C-20-12-10-22 0-22S20-12 20 4L13-2 7 5 0-2-7 5-13-2Z', '#efe3c4') + ''.join(elipse(x, y, 2, 1.5, '#7a6248') for x, y in ((-8, -8), (4, -13), (9, -4), (-2, -5))), rot=-8)
    return pes + f'<g transform="translate(0 -20) scale({e}) translate(0 20)">{corpo_}{cara_}{casca}</g>'


# ====================== A obra ======================
ceo_o = lambda c: R(-1500, -900, 4200, 1700, c)


def lonxe(y, mar='#8fc1c4', m1='#c9c79a', m2='#b0b486', vila=True, onda='#b5d8d8'):
    """Ao fondo, a ría: dous cabos, as casas de Cee e o faro. y: a liña do horizonte."""
    s = R(-1500, y, 4200, 400, mar) + ondas_trazo(y + 22, 210, onda, w=3.5, dy=20)
    s += P(f'M-1500 {y + 26}V{y - 74}C-1000 {y - 150}-560 {y - 128}-250 {y - 86}-40 {y - 58} 110 {y - 60} 250 {y - 14} 300 {y + 2} 350 {y + 6} 392 {y + 10} 300 {y + 26} 60 {y + 28}-1500 {y + 26}Z', m2)
    s += P(f'M2700 {y + 22}V{y - 90}C2000 {y - 160} 1560 {y - 104} 1290 {y - 62} 1160 {y - 40} 1090 {y - 12} 1010 {y + 6} 1090 {y + 20} 1500 {y + 24} 2700 {y + 22}Z', m1)
    if vila:
        r = _r(12)
        s += ''.join(R(x, n1(y + 14 - h), w, h, c, 1) + (P(f'M{x - 3} {n1(y + 15 - h)}l{n1(w / 2 + 3)}-13 {n1(w / 2 + 3)} 13Z', CORAL_E) if k % 3 else '') + R(x + 6, n1(y + 22 - h), 5, 7, FERRO, 1) + R(n1(x + w - 11), n1(y + 22 - h), 5, 7, FERRO, 1)
                     for k, (x, w, h, c) in enumerate((x, r.randint(26, 36), r.randint(26, 58), ('#fffaec', '#f3e4c2', '#fffaec', '#dfe9e2')[r.randint(0, 3)]) for x in range(-330, 300, 38)))
        s += G(1132, y - 18, faro_lonxe(74, True))
    return s


def chan_obra(y, c=TERRA, e=TERRA_E, l=TERRA_C, semente=7):
    r = _r(semente)
    beira = f'M-1500 {y}' + ''.join(f'q{70} {(-7, 5)[k % 2]} 140 0' for k in range(30))
    s = P(beira + 'V900H-1500Z', c) + liña(beira, l, 7)
    s += liña(''.join(f'M{r.randint(-420, 1580)} {r.randint(y + 20, 696)}h{r.randint(14, 46)}' for _ in range(34)), e, 4, ' opacity=".55"')
    return s + ''.join(elipse(r.randint(-420, 1580), r.randint(y + 22, 696), r.randint(4, 9), r.randint(3, 5), (l, e)[k % 2]) for k in range(26))


def monte(w, h, c=AR, e=AR_E):
    """Unha morea de area. Orixe: o centro da base."""
    return P(f'M{n1(-w / 2)} 6C{n1(-w * .34)} {n1(-h * .34)} {n1(-w * .2)} {-h} {n1(-w * .02)} {-h}S{n1(w * .33)} {n1(-h * .36)} {n1(w / 2)} 6Z', c) + P(f'M{n1(w * .06)} {n1(-h * .97)}C{n1(w * .2)} {n1(-h * .8)} {n1(w * .33)} {n1(-h * .3)} {n1(w / 2)} 6H{n1(w * .1)}C{n1(w * .2)} {n1(-h * .3)} {n1(w * .14)} {n1(-h * .7)} {n1(w * .06)} {n1(-h * .97)}Z', e, ' opacity=".6"') + liña(f'M{n1(-w * .2)} {n1(-h * .4)}h10M{n1(-w * .08)} {n1(-h * .66)}h8M{n1(-w * .28)} {n1(-h * .12)}h9M{n1(-w * .04)} {n1(-h * .24)}h10', e, 4)


def cono():
    return P('M-8-60Q0-66 8-60L25-8H-25Z', CORAL) + P('M-14-40H14L19-22H-19Z', NATA) + R(-34, -10, 68, 11, CORAL_E, 5)


def cangrexo_c(olla=0, boca_='sorriso'):
    """O cangrexo, cun cono de sombreiro."""
    return G(0, 0, cangrexo(olla, boca_), .62) + G(2, -46, cono(), .72, rot=-7)


def valla(w=130):
    return liña(f'M{-w / 2 + 16} 0V-62M{w / 2 - 16} 0V-62', FERRO, 7) + raias_perigo(-w / 2, -66, w, 24, 26, CORAL, NATA) + raias_perigo(-w / 2, -34, w, 16, 26, CORAL, NATA)


def ladrillos(n=3):
    return ''.join(R(-44 + (k % 2) * 6 + j * 28, -16 - k * 16, 26, 14, (CORAL, '#d9694d', CORAL_E)[(k + j) % 3], 2) for k in range(n) for j in range(3)) + R(-52, -2, 104, 6, MAD_E, 2)


def nube_c(como='abertos', corre=False, lado=1):
    """Unha nube tranquila; se escoita a escavadora, bótalle a correr."""
    pes = liña('M-22-6-44 16-60 6M20-6 34 22 54 24', FERRO_C, 7) if corre else ''
    s = P('M-86 0C-108-2-106-30-82-32-80-58-44-66-28-46-10-76 40-68 42-38 66-50 90-34 82-14 98-10 94 0 82 0Z', '#fffdf6') + P('M-86 0C-108-2-106-30-82-32-84-14-60-10-40-12-10-14 40-6 90-12 94-4 90 0 82 0Z', '#ecdfd0', ' opacity=".7"')
    return pes + f'<g transform="scale({lado} 1)">{s}</g>' + ollos(0, -28, 15, 9.5, como, 3 * lado if corre else 0, 0, '#ecdfd0') + boca(0, -12, 'O' if corre else 'sorriso', .9)


def fume(puntos, c='#fffdf6', o=.9):
    return ''.join(C(x, y, r, c, f' opacity="{o}"') for x, y, r in puntos)


def po():
    """Unha bóla de po, durmida."""
    s = ''.join(C(n1(17 * math.cos(k * .7)), n1(-16 + 13 * math.sin(k * .7)), 7.5, '#cfc3ae') for k in range(9)) + C(0, -16, 17, '#d9cebb')
    return s + liña('M-10-17q4 4 8 0M3-17q4 4 8 0M-3-9q3 2 6 0', T, 2.2)


def toupa(ruido_=True):
    """A veciña de abaixo. Con ruído non hai quen durma."""
    s = elipse(0, 0, 74, 40, '#6b4527') + P('M-62 20Q0 46 62 20L58 34Q0 56-58 34Z', '#573619')
    s += P('M-46 24C-50 2-26-6 0-6H34Q52-4 50 24Z', CORAL) + liña('M-30 2V24M-8-4V24M14-4V24M36 0V24', '#f3a58c', 5)
    s += P('M-44 14C-60 8-58-22-34-24-12-24-8 0-14 14Z', '#4a4f55') + elipse(-46, 0, 8, 6, '#f0a08a') + liña('M-54-3-64-6M-54 2-64 4', '#cfc3ae', 2)
    if ruido_:
        return s + C(-34, -8, 6, NATA) + C(-35, -8, 2.4, T) + P('M-52-30C-20-44 0-26-6-10L-24-22Z', NATA) + liña('M-14 6-20-14', '#4a4f55', 8) + C(-20, -16, 6, '#f0a08a')
    return s + liña('M-39-8q5 4 10 0', NATA, 2.6) + P('M-22 16C-30 0-10-8 0-6 14 0 6 18-4 18Z', NATA)


# ---------- A casa que se está a facer ----------
def pedras(alto):
    r = _r(5)
    return liña(''.join(f'M{r.randint(-146, 116)} {n1(-k * 22 - 12)}h{r.randint(16, 34)}' for k in range(int(alto / 22)) for _ in range(4)), FACHADA_E, 4)


def porta_c():
    """A porta amarela de «A caixa que petou na porta». Orixe: o centro da base."""
    return P(arco(-42, 42, -134, 0), MOST) + R(-28, -52, 22, 42, MOST_E, 3, ' opacity=".5"') + R(6, -52, 22, 42, MOST_E, 3, ' opacity=".5"') + C(0, -90, 23, PAREDE) + C(0, -90, 18, VIDRO) + liña('M0-108v36M-18-90h36', PAREDE, 4) + C(31, -58, 4, NATA)


def fiestra_c(acesa=False):
    return R(-48, -92, 96, 92, PAREDE, 7) + R(-40, -84, 80, 76, '#f9cf74' if acesa else VIDRO, 3) + (g(C(-14, -28, 15, CAST) + C(-14, -24, 12, P1) + C(16, -22, 14, LOURO) + C(16, -18, 11, P3) + liña('M-18-24h0M-10-24h0M12-18h0M20-18h0', T, 3.4) + liña('M-17-18q3 3 6 0M13-12q3 3 6 0', T, 2)) if acesa else P('M-40-20 4-84H20L-24-8H-40Z', VIDRO_C)) + liña('M0-88V-4M-44-46H44', PAREDE, 6, butt) + R(-54, -4, 108, 9, NATA, 4)


def flores():
    return R(-46, 4, 92, 18, MAD_E, 4) + ''.join(P(f'M{x} 6q-9-13-1-24 7 7 3 16 6-10 11-9 1 11-6 17Z', c) + C(x + 1, -20, 5, f) for x, c, f in ((-34, OLIVA, CORAL), (-12, SALVIA, NATA), (10, OLIVA, MOST), (30, SALVIA, CORAL)))


def tellado():
    """Orixe: o centro do beiril."""
    s = P('M-184 0 0-132 184 0Z', CORAL) + corta(P('M-184 0 0-132 184 0Z', '#000'), liña(''.join(f'M{-196 + (k % 2) * 14} {-20 - k * 26}' + 'q14 14 28 0' * 14 for k in range(5)), CORAL_E, 4, ' opacity=".8"'))
    return s + liña('M-184 0 0-132 184 0', CORAL_E, 15) + C(0, -52, 25, NATA) + C(0, -52, 18, VIDRO) + liña('M0-70v36M-18-52h36', NATA, 4) + R(-192, -7, 384, 17, NATA, 8)


def muros(porta='', fiestra=''):
    """As paredes, xa enteiras. porta e fiestra: o que hai nos ocos."""
    s = R(-150, -204, 300, 204, FACHADA) + pedras(204) + P('M118-204H150V0H118Z', FACHADA_E, ' opacity=".5"')
    s += P(arco(-112, -12, -146, 0), PAREDE) + P(arco(-104, -20, -138, 0), '#25444e') + G(-62, 0, porta)
    return s + R(26, -152, 96, 92, PAREDE, 7) + R(34, -144, 80, 76, '#25444e', 3) + G(74, -60, fiestra)


def tixolo_e_po():
    return R(-162, -6, 324, 12, GRIS_E, 4)


# ---------- 0. Portada ----------
def l0(alt):
    s = ceo_o('#f4b795') + C(650, 372, 236, '#fbdcae') + C(650, 372, 186, '#fdebc8')
    s += nube(250, 190, .9, '#f9cdb2') + nube(1050, 150, 1.1, '#f9cdb2')
    s += lonxe(566, '#e79c7f', '#d98a6a', '#cf7f60', False, '#f0b096')
    s += G(1024, 640, grua(cara_g('abertos', 'sorriso', dx=-4, dy=3), 380, 470, 150) + G(-250, -396, carro(74)), .82) + G(1000, 640 - .82 * 414 - 14, gaivota_c(), .34, flip=True)
    s += chan_obra(626, '#9a6242', '#7c4c33', '#b67a52') + G(884, 652, monte(210, 66, '#c98f5c', '#a8713f')) + G(1190, 668, valla(), .9)
    ovo_c = ninho(G(-90, 4, pillara_dorme(), .58), g(ovo(), 'ovo-c'), -48, 1.14)
    s += G(520, 668, g(escavadora(cara_e('abertos', 'o', dx=8, dy=3, k=2), *SOSTEN, carga=ovo_c), 'protagonista'), 1.17)
    s += g(ruido(676, 388, 'brrrum', 25, '#a8432a', -14) + ruido(745, 356, 'brrum', 19, '#a8432a', -4) + ruido(796, 366, 'brum', 14, '#a8432a', 8), 'baixiño-l')
    return lamina(s, alt, (344, 214, 536, 486), (318, 190, 640, 510))


# ---------- 1. Brrrum! ----------
def l1(alt):
    s = ceo_o('#f8d0b2') + C(884, 330, 66, '#fde6bb') + lonxe(520)
    s += G(1050, 610, grua(cara_g('pratos', 'O', dx=-4), 330, 420, 140) + G(-270, -348, carro(60)), .78)
    s += ''.join(actor(f'nube-{k}', poses, G(0, 0, g(nube_c('abertos'), 'antes') + g(nube_c('pratos', True, lado), 'despois correndo'))) for k, (poses, lado) in enumerate((((( 322, 268, 0, .82), (92, 196, -6, .9)), -1), (((560, 210, 0, 1), (1210, 168, 5, 1)), 1), (((788, 262, 0, .8), (926, 226, 6, .82)), 1))))
    s += chan_obra(604) + G(944, 640, monte(230, 92)) + G(176, 652, valla())
    s += G(840, 674, g(cangrexo_c(-1, 'aberta'), 'bota-c')) + G(1140, 676, ladrillos(4))
    face = caras('escavadora', cara_e('medio', 'recta', dx=0), cara_e('forza', 'ondas', cellas=-6), cara_e('felices', 'aberta', cellas=5, k=2.5))
    s += g(fume(((364, 372, 15), (346, 344, 22), (318, 312, 30), (278, 280, 40), (228, 236, 52))), 'despois fume')
    s += G(478, 662, escavadora(face, *alcanza(302, -168), -62, cheo=False), 1.04)
    s += ''.join(G(382, 396, g(fume(((0, -16, 12), (-12, -34, 17), (-6, -56, 13))[:k + 1]), f'tose tose-{k}')) for k in (1, 2))
    s += letras('1', 330, 330, 'brr…', 40, '#a8432a', -10, '#fffaec') + letras('2', 322, 290, 'brrrr…', 58, '#a8432a', -10, '#fffaec')
    s += g(ruido(446, 238, 'BRRRUM!', 88, '#d9543a', -6).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="15" stroke-linejoin="round" '), 'despois berro')
    return lamina(s, alt, (246, 150, 610, 550))


# ---------- 2. Cavar ----------
MONTE_X, CHAN_2, ESC_2 = 622, 566, (286, 566, .87)


def l2(alt):
    s = ceo_o('#fbe0b4') + C(300, 250, 60, '#fdf0d2') + nube(560, 200, .9) + nube(1080, 170, 1.1) + lonxe(496)
    # o que hai debaixo
    r = _r(9)
    s += chan_obra(CHAN_2) + P('M-1500 636C-600 610 100 652 600 634S1700 616 2700 640V900H-1500Z', TERRA_E) + P('M-1500 690C-600 672 100 704 600 688S1700 676 2700 694V900H-1500Z', '#7a5030')
    s += G(748, 654, toupa(), .92) + G(420, 664, liña('M-26 0H26', '#f6ead0', 9) + C(-30, -5, 7, '#f6ead0') + C(-30, 5, 7, '#f6ead0') + C(30, -5, 7, '#f6ead0') + C(30, 5, 7, '#f6ead0'), .8, rot=-16)
    s += G(560, 672, C(0, 0, 15, '#cdb18a') + liña('M0 0a4 4 0 0 1 8 1 8 8 0 0 1-15 2 12 12 0 0 1 11-14', '#95643b', 3), 1) + G(934, 668, liña('M-24 0H6', '#b9c4bd', 6) + elipse(16, 0, 13, 9, '#b9c4bd'), .8, rot=20) + G(300, 672, P('M-14-22H6V-6Q22-4 22 8H-14Z', '#5b3a2c'), 1, rot=18)
    s += G(838, CHAN_2, g(camion(caras('camion', cara_c('abertos', 'sorriso', dx=-3), cara_c('forza', 'ondas', cellas=-4), cara_c('pratos', 'O', dx=-5, cellas=7)), g(P(CARGAS[1], AR), 'carga-1') + g(P(CARGAS[2], AR), 'carga-2')), 'camion-2'), .8)
    s += G(MONTE_X - 26, CHAN_2, g(monte(232, 112), 'monte-2'))
    s += g(fume(((748, 372, 9), (768, 384, 12), (786, 370, 8), (760, 400, 10), (780, 404, 7), (742, 396, 6)), AR, 1), 'caida')
    x, y, e = ESC_2
    huevo = g(G(-52, -1, ovo(), 1.2), 'ovo-2')
    s += G(x, y, escavadora(caras('escavadora', cara_e('felices', 'aberta', k=2.5), cara_e('forza', 'dentes', cellas=-5), cara_e('pratos', 'O', dx=9, dy=2, cellas=9)), *alcanza(286, -196), 0, carga=huevo), e)
    s += ''.join(letras(k, a, b, d, w, '#d9543a', q, '#fffaec') for k, a, b, d, w, q in (('1', 812, 330, 'PUM!', 76, -7), ('2', 790, 316, 'CATAPUM!', 74, 5)))
    s = lamina(s, alt, (234, 190, 742, 510))
    return s.replace('<svg ', f'<svg data-cava="{x} {y} {e} {EIXE[0]} {EIXE[1]} {L1} {L2} {MONTE_X - 26} {CHAN_2}" ', 1)


# ---------- 3. Alto! ----------
def l3(alt):
    s = ceo_o('#f6c19c') + lonxe(540, '#e8a98a', '#d69a74', '#c98c66', False, '#f3c4a8')
    s += ''.join(P(f'M756 640L{n1(756 + 1700 * math.cos(math.radians(a)))} {n1(640 + 1700 * math.sin(math.radians(a)))} {n1(756 + 1700 * math.cos(math.radians(a + 8)))} {n1(640 + 1700 * math.sin(math.radians(a + 8)))}Z', '#fbd6b4') for a in range(-176, 0, 18)).replace('<path ', '<path class="despois raio" ')
    s += chan_obra(622)
    s += g(fume(((520, 652, 22), (548, 664, 16), (498, 672, 14), (570, 676, 9)), '#f3dcc0'), 'despois')
    face = caras('escavadora', cara_e('felices', 'aberta', k=2.5), cara_e('pratos', 'O', dx=9, dy=6, cellas=11, k=2.3))
    s += G(346, 674, g(escavadora(face, *alcanza(372, -336), 0, carga=G(-54, 0, ovo(), 1.15)), 'freada'), 1.22)
    s += g(liña('M250 684h180M300 694h90', TERRA_E, 6), 'despois')
    s += G(762, 676, g(g(pillara('quieta'), 'antes') + g(pillara('alto', 'aberto'), 'despois'), 'berra-p'), 1.16)
    s += g(ruido(700, 506, 'ALTO!', 124, '#d9543a', -4).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="18" stroke-linejoin="round" '), 'despois berro')
    return lamina(s, alt, (286, 176, 612, 524))


# ---------- 4. Apagalo todo ----------
def l4(alt):
    s = ceo_o('#d5e8df') + nube(420, 236, .8) + nube(690, 180, 1) + nube(-60, 210, 1.1) + lonxe(396, '#8fc6c8', onda='#c3e2e0')
    s += R(-1500, 414, 4200, 70, '#8fc6c8') + g(liña(''.join(f'M{x} {y}q14 12 28 0t28 0 28 0' for x, y in ((372, 428), (520, 452), (664, 430), (800, 456), (1020, 434), (1180, 456), (90, 440), (-120, 452))), '#e4f3f0', 5), 'ondas-4') + P('M-1500 474C-700 462-100 486 500 474S1600 462 2700 478V560H-1500Z', AR_C)
    s += chan_obra(506)
    maquina = lambda k, x, y, e, d, son: f'<g class="maquina q{k}" data-maquina="{k}">{G(x, y, d, e)}{son}</g>'
    # a escavadora, quieta, co ovo
    s += G(36, 636, escavadora(cara_e('abertos', 'recta', dx=7, dy=-1, cellas=3), *alcanza(300, -272), 0, carga=ninho(G(-90, 3, pillara('quieta'), .58), ovo())))
    r1 = g(ruido(792, 330, 'PIII!', 46, '#d9543a', -7, 'rr r1') + ruido(748, 266, 'piii!', 32, '#d9543a', 6, 'rr r2'), 'son-q')
    s += maquina(2, 962, 604, .9, grua(caras('grua', cara_g('felices', 'aberta', k=1.8), cara_g('medio', 'recta', dx=0)), 400, 500, 150) + G(-330, -418, carro(70)), r1)
    r2 = g(ruido(424, 476, 'brum', 40, '#d9543a', -8, 'rr r1') + ruido(520, 430, 'BRUM', 54, '#d9543a', 6, 'rr r2'), 'son-q')
    s += maquina(1, 436, 660, .86, g(camion(caras('camion', cara_c('felices', 'aberta', k=1.9), cara_c('medio', 'recta', dx=0)), P(CARGAS[1], AR)), 'treme'), r2)
    r3 = g(ruido(640, 560, 'ron', 38, '#d9543a', -9, 'rr r1') + ruido(872, 520, 'RON', 46, '#d9543a', 10, 'rr r2'), 'son-q')
    s += maquina(3, 748, 678, 1.12, g(caras('formigoneira', formigoneira('felices'), formigoneira('medio', xira=False)), 'treme hipo'), r3)
    s += letras('hip', 836, 462, 'hip!', 46, '#5d6a34', 10, '#fffaec')
    s += g(ruido(470, 444, 'shhh…', 44, '#2a6a6f', -4, 'onda-l o1') + ruido(660, 440, 'shhh…', 56, '#2a6a6f', 3, 'onda-l o2'), 'despois mar-l')
    return lamina(s, alt, (238, 168, 722, 532))


# ---------- 5. As zapatillas ----------
CAM_5 = (586, 632, 1.36)


def zapatilla_r():
    """As zapatillas de cadros da casa, na medida dunha roda. Orixe: o centro da sola."""
    d = 'M-28-3C-30-14-27-22-24-25-8-19 6-18 18-10 28-8 31-4 28 0H-26Q-28 0-28-3Z'
    return P(d, '#5f8f93') + corta(P(d, '#000'), liña('M-17-28V2M-4-28V2M9-28V2M22-28V2M-30-11H32', '#3f6c73', 4) + liña('M-10-28V2M3-28V2M16-28V2M-30-5H32', MOST, 1.4)) + liña('M-25-25Q-12-17 0-20', NATA, 7) + C(8, -16, 6, CORAL) + liña('M-27 1H28', T, 3.6)


def l5(alt):
    x, y, e = CAM_5
    s = ceo_o('#e3e6bd') + nube(330, 196, .9, '#f4f2d8') + nube(980, 170, 1.1, '#f4f2d8') + lonxe(494, '#a9cdbd', '#c3c88f', '#b0b780', onda='#cfe4d6')
    s += G(1080, 600, G(0, 0, muros()) + tixolo_e_po(), .84)
    s += chan_obra(600)
    s += G(1010, 652, cangrexo_c(-1)) + G(168, 640, monte(190, 70))
    carga = G(-126, -92, g(porta_c(), 'abana'), 1.3, rot=-5) + G(-22, -138, g(fiestra_c(), 'abana b2'), .92, rot=6)
    rodas = ''.join(G(rx, -37, g(roda(), 'roda')) for rx in RODAS)
    postas = ''.join(G(rx, 6, g(zapatilla_r(), f'posta z{k}'), 1.36) for k, rx in enumerate(RODAS))
    s += G(x, y, g(g(camion(caras('camion', cara_c('abertos', 'recta', dx=-2, dy=6), cara_c('pratos', 'dentes', dx=4, cellas=8)), carga, rodas + postas), 'anda'), 'puntas'), e)
    s += ''.join(actor(f'zapatilla-{k}', ((fx, 692, r_, 1.85), (n1f(x + rx * e), n1f(y + 6 * e), 0, 1.85)), zapatilla_r(), f'solta s{k}') for k, (rx, fx, r_) in enumerate(zip(RODAS, (372, 566, 806), (-7, 5, -4))))
    s += g(ruido(424, 682, 'tic', 26, '#5d6a34', -8, 'tic t1') + ruido(566, 688, 'tic', 26, '#5d6a34', 5, 'tic t2') + ruido(796, 684, 'tic', 26, '#5d6a34', -5, 'tic t3'), 'despois')
    return lamina(s, alt, (296, 236, 584, 464))


n1f = lambda v: round(v, 1)


# ---------- 6. O tellado ----------
CASA_6, CARRO_6 = (560, 668), 128


def l6(alt):
    x, y = CASA_6
    s = ceo_o('#fbe8bb') + C(300, 210, 54, '#fff5d8') + nube(420, 170, .8) + nube(1090, 210, 1.1) + lonxe(520, '#a8d0cc', onda='#cfe6e0')
    s += G(888, 640, grua(caras('grua', cara_g('abertos', 'ondas', dx=-6, dy=3, cellas=5, k=1.5), cara_g('felices', 'sorriso', k=1.7)), 474, 560, 150))
    s += chan_obra(622)
    s += G(60, 664, escavadora(cara_e('abertos', 'o', dx=8, dy=-3, cellas=3), *alcanza(312, -262), 0, carga=ninho(G(-90, 3, pillara('quieta'), .6), ovo())))
    s += G(x, y, muros() + tixolo_e_po()) + G(x + 74, y - 60, po(), .95)
    s += G(x + 74 + 16, y - 92, g(ruido(0, 0, 'z', 20, NATA, -8, 'zz z1') + ruido(14, -18, 'z', 26, NATA, 8, 'zz z2')))
    cinta = liña('M0 46-128 88M0 46 128 88', FERRO_E, 4)
    alto = y - 204 - CARRO_6 - 142
    s += G(x, CARRO_6, carro(alto, cinta + G(0, 180, tellado()) + cinta))
    s += G(1050, 684, ladrillos(4)) + G(770, 690, g(cangrexo_c(-1, 'sorriso')), .9)
    s = lamina(s, alt, (330, 92, 582, 608))
    return s.replace('<svg ', f'<svg data-baixa="{alto - 126} {alto}" ', 1)


# ---------- 7. A nana ----------
def l7(alt):
    r = _r(8)
    k = .5
    s = ceo_o('#17324d') + liña(''.join(f'M{r.randint(-420, 1600)} {r.randint(-60, 430)}h0' for _ in range(150)), '#dfe9f2', 2.6, ' opacity=".75"') + ''.join(astro(r.randint(-300, 1500), r.randint(20, 380), r.randint(5, 9)) for _ in range(16))
    s += luz(880, 236, 210, '#fdf0cf', .34) + C(880, 236, 46, '#fdf0cf') + C(866, 224, 8, '#efdcae') + C(894, 246, 11, '#efdcae')
    s += noite(lonxe(486, onda='#8fb0c4'), .66) + liña('M842 512h76M856 528h50M830 546h92', '#fdf0cf', 5, ' opacity=".45"')
    s += noite(G(1064, 610, muros() + tixolo_e_po() + G(0, -204, tellado()), .86), .62)
    s += noite(G(1290, 622, grua(cara_g('pechados', 'sorriso'), 430, 700, 150)), .5) + G(1160, 236, ruido(0, 0, 'z', 26, '#dfe9f2', -8, 'zz z1') + ruido(20, -26, 'z', 34, '#dfe9f2', 8, 'zz z2'))
    s += noite(chan_obra(618), .6)
    s += noite(G(858, 690, camion(cara_c('pechados', 'sorriso')), .62), k) + noite(G(752, 694, zapatilla_r(), .8, rot=-4) + G(796, 697, zapatilla_r(), .8), .4)
    s += noite(G(236, 690, cangrexo_c(0)), k)
    # a luz do parabrisas chega ata o ovo
    x, y, e = 392, 668, 1.18
    s += luz(628, 432, 230, '#ffcf86', .36)
    niño = noite(G(-90, 4, pillara_dorme(), .62), .1) + luz(-50, -22, 74, '#ffe2a0', .8, 'brillo') + G(-50, 2, g(ovo(), 'ovo-7'), 1.1)
    azul = (22, 44, 92)
    esc = noite(escavadora(caras('escavadora', cara_e('medio', 'sorriso', dx=9, dy=5), cara_e('medio', 'o', dx=9, dy=5, k=2.4)), *SOSTEN, carga='@N@'), .2, azul)
    esc = esc.replace(noite(VIDRO, .2, azul), '#ffdf98').replace(noite(VIDRO_C, .2, azul), '#fff3cf').replace(noite(NATA, .2, azul), NATA).replace('@N@', niño)
    s += G(x, y, esc, e) + P(f'M{n1(x + 100 * e)} {n1(y - 292 * e)}L{n1(x + 262 * e)} {n1(y - 250 * e)}L{n1(x + 262 * e)} {n1(y - 176 * e)}L{n1(x + 100 * e)} {n1(y - 212 * e)}Z', '#ffdf98', ' opacity=".16"')
    s += noite(liña(f'M{n1(x + 280 * e)} -900V{n1(y - 193 * e - 44)}', FERRO_C, 4) + G(n1(x + 280 * e), n1(y - 193 * e - 46), gancho()), .3)
    let = lambda k_, a, b, d, t_, q: g(ruido(a, b, d, t_, '#fff1c9', q).replace('<text ', f'<text paint-order="stroke" stroke="#17324d" stroke-width="{n1(t_ * .22)}" stroke-linejoin="round" '), f'nana n{k_}')
    s += let(1, 578, 424, 'brrrum…', 38, -16) + let(2, 596, 350, 'brrrum…', 29, -9) + let(3, 648, 308, 'brrrum…', 21, 4)
    s = lamina(s, alt, (330, 186, 580, 514))
    return s.replace('<svg ', f'<svg data-boca="{n1(x + 62 * e)} {n1(y - 176 * e)}" ', 1)


# ---------- 8. Crac ----------
def l8(alt):
    s = ceo_o('#f9d3c2') + C(560, 408, 120, '#fde8c4') + nube(820, 150, .9, '#fdeee0') + nube(250, 180, .8, '#fdeee0') + lonxe(470, '#e8b9a8', '#d9b48e', '#cda67e', True, '#f6d7ca')
    s += G(1130, 616, G(0, 0, muros() + tixolo_e_po()) + G(0, -204, tellado()), .9)
    s += chan_obra(592)
    maquina = lambda k, d: f'<g class="maquina q{k}" data-maquina="{k}">{d}</g>'
    mira = dict(cellas=4)
    niño = ninho(G(-92, 3, pillara('quieta'), .6), g(g(ovo(), 'antes tarde') + g(ovo(True), 'despois tarde'), 'ovo-8'), -48, 1.2)
    s += maquina(2, G(958, 622, grua(caras('grua', cara_g('abertos', 'recta', dx=-5, dy=4, **mira), cara_g('pratos', 'O', dx=-7, dy=2, cellas=7), cara_g('pratos', 'O', dx=-8, dy=5, cellas=7)), 372, 420, 150), .94))
    s += G(238, 622, escavadora(caras('escavadora', cara_e('abertos', 'recta', dx=-6, dy=2, cellas=5), cara_e('pratos', 'O', dx=10, dy=2, cellas=9)), *alcanza(322, -232), 0, carga=niño), 1.02)
    s += maquina(1, G(340, 690, camion(caras('camion', cara_c('abertos', 'recta', **mira), cara_c('pratos', 'O', cellas=7), cara_c('pratos', 'O', dx=3, dy=-6, cellas=7)), P(CARGAS[0], AR)), .84))
    s += maquina(3, G(742, 684, caras('formigoneira', formigoneira('abertos', dx=0, cellas=4, xira=False), formigoneira('pratos', dx=0, cellas=7, xira=False), formigoneira('pratos', dx=-5, dy=-5, cellas=7, xira=False)), 1.16))
    s += letras('crac', 640, 262, 'crac', 58, '#a8432a', -6, '#fffaec')
    s += ''.join(letras(f'non-{k}', a, b, '?', 58, '#2f7479', q, '#fffaec') for k, a, b, q in ((1, 478, 470, -8), (2, 800, 268, 8), (3, 846, 482, 10)))
    s += g(ruido(700, 330, 'crac!', 60, '#d9543a', 7).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="11" stroke-linejoin="round" '), 'despois tarde crac-l')
    return lamina(s, alt, (222, 188, 696, 512))


# ---------- 9. A pequena ----------
def l9(alt):
    raios = lambda c: ''.join(P(f'M600 520L{n1(600 + 2300 * math.cos(math.radians(a)))} {n1(520 + 2300 * math.sin(math.radians(a)))} {n1(600 + 2300 * math.cos(math.radians(a + 9)))} {n1(520 + 2300 * math.sin(math.radians(a + 9)))}Z', c) for a in range(0, 360, 18))
    s = ceo_o('#f9d9a6') + g(raios('#fbe6c0'), 'raios') + g(ceo_o('#f2a24a') + g(raios('#f7bb5c'), 'raios'), 'despois tarde estoupa')
    olla = lambda f, *a, **q: caras(a[0], f('abertos', 'recta', **q), f('pratos', 'O', cellas=9, **q))
    s += g(G(176, 748, g(cabina_e(olla(cara_e, 'escavadora', dx=9, dy=8))), 1.12, rot=5), 'sacode k1')
    s += g(G(1096, 356, cabina_g(olla(cara_g, 'grua', dx=-7, dy=6)) + celosia(0, -110, 0, -900, 42, 42), 1.62, rot=-5), 'sacode k2')
    s += g(G(964, 742, caras('formigoneira', formigoneira('abertos', dx=-6, dy=2, xira=False), formigoneira('pratos', dx=-6, dy=2, cellas=8, xira=False)), 1.36, rot=-4), 'sacode k3')
    # a area da pa, de preto
    s += P('M-1500 700V640C-700 620 60 640 300 604 420 584 500 574 600 574S800 584 920 606C1140 642 1900 622 2700 644V900H-1500Z', AR) + P('M-1500 700V676C-700 656 60 676 300 648 520 622 700 622 920 650 1140 682 1900 664 2700 684V900H-1500Z', AR_E, ' opacity=".6"')
    s += ''.join(C(x, y, q, AR_E) for x, y, q in ((330, 630, 4), (470, 612, 3), (720, 606, 4), (830, 630, 3), (246, 660, 4), (520, 664, 4), (690, 668, 3), (906, 672, 4)))
    s += G(414, 654, g(g(pillara('quieta'), 'antes tarde') + g(pillara('alto', 'aberto'), 'despois tarde'), 'sacode k4'), 1.86, flip=True)
    anaco = lambda x, y, q, e: G(x, y, P('M-20 4C-24-10-16-22 0-24L7-14 14-19 20-6 22 4Q0 14-20 4Z', '#efe3c4') + elipse(-5, -9, 2.4, 1.8, '#7a6248') + elipse(8, -4, 2, 1.6, '#7a6248'), e, rot=q)
    s += anaco(496, 634, -16, 1.7) + anaco(722, 640, 150, 1.5) + anaco(764, 612, 20, 1)
    s += G(606, 648, g(caras('pequena', *(pequena(q) for q in ('mira', 'incha', 'berra'))), 'pequena'), 3.25)
    s += g(ruido(604, 268, 'BRRRUM!', 128, '#d9543a', -4).replace('<text ', '<text paint-order="stroke" stroke="#fffaec" stroke-width="20" stroke-linejoin="round" '), 'despois tarde berro')
    return lamina(s, alt, (304, 148, 600, 552))


# ---------- 10. A obra enteira ----------
def l10(alt):
    s = ceo_o('#bfe2dd') + C(330, 226, 54, '#fdebc0') + nube(610, 176, .8) + nube(1090, 150, 1.1) + lonxe(486, '#7fbcc2')
    s += G(1012, 612, grua(caras('grua', cara_g('abertos', 'sorriso'), cara_g('felices', 'aberta', k=1.9)), 420, 470, 150) + G(-262, -438, carro(58)), .84)
    s += chan_obra(560, '#a9b274', '#8b955a', '#c1c88b')
    x, y, e = 646, 640, .98
    # a casa, e o que lle pon cada quen
    s += g(G(x + 292, y + 4, liña('M0 0V-66', MAD_E, 13) + C(0, -112, 48, OLIVA) + C(-32, -84, 30, OLIVA) + C(30, -86, 32, SALVIA) + ''.join(C(a, b, 6, CORAL) for a, b in ((-20, -108), (14, -128), (28, -84), (-34, -78))), .9), 'peza-4')
    s += P(f'M{x - 108} {y}H{x - 10}L{x + 34} 760H{x - 196}Z', AR_C) + g(liña(f'M{x - 118} {y + 14}h108M{x - 134} {y + 34}h142M{x - 152} {y + 56}h176', AR_E, 5), 'peza-3')
    s += g(R(x + 66, y - 318, 40, 92, CORAL_E) + R(x + 60, y - 326, 52, 14, NATA, 5) + g(fume(((x + 86, y - 346, 10), (x + 97, y - 367, 14), (x + 114, y - 392, 19))), 'fume-c'), 'peza-3')
    placa = G(-132, -84, R(-17, -13, 34, 26, NATA, 5) + f'<text y="6.4" text-anchor="middle" {FREDOKA} font-size="18" fill="{TEAL_E}">57</text>')
    s += G(x, y, muros() + G(0, -204, tellado()) + g(G(-62, 0, porta_c()) + placa, 'peza-1') + g(G(74, -60, fiestra_c(True)) + G(74, -58, flores()), 'peza-2') + tixolo_e_po(), e)
    s += g(grilanda(x - 184, x + 190, y - 218, 38, 9), 'peza-4')
    familia = G(-92, 3, pillara('quieta'), .62) + G(-36, 3, pequena('berra'), .64)
    s += G(206, 634, g(escavadora(caras('escavadora', cara_e('abertos', 'sorriso', dx=6), cara_e('felices', 'aberta', k=2.6, cellas=5)), *alcanza(272, -330), 0, carga=familia), 'troula m4'), .98)
    s += G(376, 700, g(camion(caras('camion', cara_c('abertos', 'sorriso'), cara_c('felices', 'aberta', k=2)), P(CARGAS[0], '#8fa56b')), 'troula m1'), .74)
    s += G(858, 698, g(caras('formigoneira', formigoneira('abertos'), formigoneira('felices')), 'troula m3'), 1.02)
    # e xa hai unha caixa diante da porta
    s += g(G(x - 22, y + 24, G(0, 0, caixa(56, 40), cls='chouta')), 'peza-4') + G(744, 694, g(cangrexo_c(0, 'aberta'), 'troula m2'), .84)
    tex = lambda k, a, b, d, w, q, c='#d9543a': g(ruido(a, b, d, w, c, q).replace('<text ', f'<text paint-order="stroke" stroke="#fffaec" stroke-width="{n1(w * .17)}" stroke-linejoin="round" '), f'peza-{k} berro')
    s += tex(1, 360, 500, 'PUM!', 60, -9) + tex(2, 842, 352, 'PIII!', 56, 8, '#2f7479') + tex(3, 880, 478, 'HIP!', 54, 9, '#5d6a34') + tex(4, 420, 206, 'BRRRUM!', 68, -5)
    return lamina(s, alt, (204, 146, 738, 554))


# ---------- 11. O último brrrum ----------
def l11(alt):
    traz = f' stroke="{CART}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    globo_ = f'<path d="M-124-176C-186-172-200-60-140-40-120-30-90-28-62-28L-22 26 2-28H92C176-30 196-60 192-108 188-168 150-178 92-180-20-184-60-180-124-176Z"{traz}/>'
    oco = f'<svg class="debuxo" data-accion="392 402 416 230" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 600, globo_, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    es = G(66, 394, cabina_e(cara_e('abertos', 'sorriso', dx=7, dy=-1, cellas=5)), 1.06)
    gr = G(112, 86, cabina_g(cara_g('abertos', 'sorriso', dx=-4, dy=5, cellas=4)) + celosia(0, -112, 0, -260, 42, 42), 1.02)
    ca = G(180, 228, camion(cara_c('abertos', 'sorriso', dx=4, dy=-3, cellas=4)), 1, flip=True)
    fo = G(96, 246, formigoneira('abertos', dx=1, dy=-4, cellas=3), 1.06)
    pi = G(62, 130, pillara('quieta'), 1.06) + G(136, 130, pequena('mira'), .98)
    cr = G(66, 96, cangrexo_c(0), 1)
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-escavadora", 210, 300, es)}{beira("b-grua", 150, 150, gr)}{beira("b-camion", 200, 224, ca)}{beira("b-formigoneira", 200, 176, fo)}{beira("b-pillaras", 190, 134, pi)}{beira("b-cangrexo", 132, 100, cr)}</div>'


# ====================== Miniaturas ======================
def mini():
    """A escavadora en pequeno, co seu ovo, para acompañar a ligazón da portada."""
    s = P('M-150-70V-150Q-150-180-120-180H-30V-70Z', AMA_E) + R(-46, -300, 160, 232, AMA, 26) + R(-24, -274, 118, 92, T, 16) + C(14, -228, 21, NATA) + C(62, -228, 21, NATA) + C(20, -226, 10, T) + C(68, -226, 10, T) + R(-58, -318, 184, 24, NATA, 10)
    s = liña('M112-140C120-260 150-330 236-352L276-190', AMA_E, 34) + s + P('M300-196C312-140 286-96 236-96S152-130 146-186Z', FERRO) + G(222, -180, ovo(), 1.5) + R(-150, -62, 270, 62, T, 31) + ''.join(C(x, -31, 13, NATA) for x in (-116, -50, 20, 86))
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(16, 38, g(s, "curiosa"), .1), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a escavadora, falándolle ao ovo."""
    s = R(0, 0, 200, 259, '#f4b795') + C(120, 104, 74, '#fdebc8') + R(0, 214, 200, 45, '#9a6242') + R(0, 214, 200, 5, '#b67a52')
    return s + G(62, 228, escavadora(cara_e('abertos', 'o', dx=8, dy=3, k=2), *SOSTEN, carga=G(-40, 0, ovo(), 1.1)), .4)


def marcador():
    """O progreso: un camionciño que vai polo camiño e deixa as rodeiras detrás."""
    d = R(-13, -7, 26, 3, FERRO_E, 1.5) + P('M-15-8-17-17H2L1-8Z', '#f3e4c2') + P('M-13-17C-10-22-4-22-1-17Z', AR_E) + P('M3-6V-16Q3-19 6-19H10Q12-19 13-17L15-11V-6Z', TEAL) + P('M6-11V-15Q6-16.500 7.500-16.500H9.500Q11-16.500 11.500-15L12.500-11Z'.replace('.500', '.5'), VIDRO) + C(-10, -4, 4, T) + C(-3, -4, 4, T) + C(9, -4, 4, T) + ''.join(C(x, -4, 1.5, NATA) for x in (-10, -3, 9))
    return f'<svg class="camionciño" viewBox="-20 -24 40 26" aria-hidden="true">{d}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha escavadora amarela mira con agarimo un ovo pequeno que leva na pa, medio enterrado na area. Ao lado do ovo dorme unha píllara', 'Una excavadora amarilla mira con cariño un huevo pequeño que lleva en la pala, medio enterrado en la arena. Junto al huevo duerme un chorlitejo'), (), (), ()),
    ('arranca', 3, ('Unha obra á beira do mar. Unha escavadora amarela espera, medio durmida. No ceo hai tres nubes tranquilas e, ao lado, un cangrexo cun cono de sombreiro', 'Una obra a la orilla del mar. Una excavadora amarilla espera, medio dormida. En el cielo hay tres nubes tranquilas y, al lado, un cangrejo con un cono de sombrero'),
     ('A escavadora era a máquina máis ruidosa da obra.', 'La excavadora era la máquina más ruidosa de la obra.'), ('Arráncaa', 'Arráncala'),
     ('BRRRUM! Ata as nubes botaban a correr.', '¡BRRRUM! Hasta las nubes echaban a correr.')),
    ('cava', 3, ('A escavadora colle area dunha morea para botala nun camión. Debaixo da terra hai un óso, unha culler e unha toupa que non dá durmido', 'La excavadora coge arena de un montón para echarla en un camión. Debajo de la tierra hay un hueso, una cuchara y un topo que no consigue dormir'),
     ('Cavaba e soltaba, cavaba e soltaba. Catapum!', 'Cavaba y soltaba, cavaba y soltaba. ¡Catapum!'), ('Cava', 'Cava'),
     ('Pero na terceira pada había un ovo.', 'Pero en la tercera palada había un huevo.')),
    ('alto', 1, ('Unha paxariña branca e parda, moi pequena, está plantada diante da escavadora enorme, que leva o ovo na pa', 'Un pajarito blanco y pardo, muy pequeño, está plantado delante de la excavadora enorme, que lleva el huevo en la pala'),
     ('Unha píllara do tamaño dunha pataca púxose diante.', 'Un chorlitejo del tamaño de una patata se puso delante.'), ('Escóitaa', 'Escúchalo'),
     ('—Alto! —dixo. E a escavadora, que pesaba vinte toneladas, parou.', '—¡Alto! —dijo. Y la excavadora, que pesaba veinte toneladas, paró.')),
    ('silencio', 3, ('A obra enteira fai ruído: o camión, a grúa e unha formigoneira que canta coa boca aberta. A escavadora sostén o ovo sen moverse. Ao fondo está o mar', 'La obra entera hace ruido: el camión, la grúa y una hormigonera que canta con la boca abierta. La excavadora sostiene el huevo sin moverse. Al fondo está el mar'),
     ('O ovo precisaba calma. Había que apagalo todo.', 'El huevo necesitaba calma. Había que apagarlo todo.'), ('Apaga as máquinas', 'Apaga las máquinas'),
     ('E por primeira vez oíuse o mar.', 'Y por primera vez se oyó el mar.')),
    ('zapatillas', 3, ('O camión leva unha porta amarela e unha fiestra. Diante das súas rodas hai tres zapatillas de cadros, das de andar pola casa', 'El camión lleva una puerta amarilla y una ventana. Delante de sus ruedas hay tres zapatillas de cuadros, de las de andar por casa'),
     ('Había que seguir coa obra sen facer ruído.', 'Había que seguir con la obra sin hacer ruido.'), ('Ponlle as zapatillas', 'Ponle las zapatillas'),
     ('O camión andaba nas puntas dos pés. Con seis rodas é dificilísimo.', 'El camión andaba de puntillas. Con seis ruedas es dificilísimo.')),
    ('tellado', 1, ('A grúa ten un tellado vermello colgado do gancho, enriba dunha casa que aínda non o ten. No peitoril da fiestra dorme unha bóla de po', 'La grúa tiene un tejado rojo colgado del gancho, encima de una casa que aún no lo tiene. En el alféizar de la ventana duerme una pelusa de polvo'),
     ('A grúa baixaba o tellado coma quen deita un bebé.', 'La grúa bajaba el tejado como quien acuesta a un bebé.'), ('Báixao amodo', 'Bájalo despacio'),
     ('Nin o po se decatou.', 'Ni el polvo se enteró.')),
    ('nana', 3, ('É de noite e todos dormen: o camión coas zapatillas ao lado, a grúa e a píllara. A escavadora, coa luz acesa, achega o ovo á súa cara', 'Es de noche y todos duermen: el camión con las zapatillas al lado, la grúa y el chorlitejo. La excavadora, con la luz encendida, acerca el huevo a su cara'),
     ('De noite, cando todos durmían, a escavadora faláballe ao ovo. Moi baixiño.', 'De noche, cuando todos dormían, la excavadora le hablaba al huevo. Muy bajito.'), ('Fálalle', 'Háblale'),
     ('Brrrum, brrrum… Era a única nana que sabía.', 'Brrrum, brrrum… Era la única nana que sabía.')),
    ('crac', 3, ('Pola mañá, o camión, a grúa e a formigoneira míranse uns aos outros. O ovo segue na pa da escavadora, ao lado da píllara', 'Por la mañana, el camión, la grúa y la hormigonera se miran unos a otros. El huevo sigue en la pala de la excavadora, junto al chorlitejo'),
     ('Unha mañá oíuse un ruído: crac. Quen fora?', 'Una mañana se oyó un ruido: crac. ¿Quién había sido?'), ('Búscao', 'Búscalo'),
     ('Fora o ovo.', 'Había sido el huevo.')),
    ('nace', 1, ('Unha píllara acabada de nacer, redonda e chea de penuxe, cun anaco de casca na cabeza. A súa nai e as máquinas mírana moi de preto', 'Un chorlitejo recién nacido, redondo y lleno de plumón, con un trozo de cáscara en la cabeza. Su madre y las máquinas lo miran muy de cerca'),
     ('A píllara pequena sacudiu a casca, mirou para todos e abriu o peteiro.', 'El chorlitejo pequeño se sacudió la cáscara, miró a todos y abrió el pico.'), ('E que dixo?', '¿Y qué dijo?'),
     ('BRRRUM! Sabía a nana enteira.', '¡BRRRUM! Se sabía la nana entera.')),
    ('todos', 4, ('Todas as máquinas están arredor da casa, que xa ten tellado pero aínda non ten porta', 'Todas las máquinas están alrededor de la casa, que ya tiene tejado pero todavía no tiene puerta'),
     ('E a obra enteira contestou.', 'Y la obra entera contestó.'), ('Fai ruído', 'Haz ruido'),
     ('Así se fixo esta casa. Por iso hai sempre tanto ruído.', 'Así se hizo esta casa. Por eso hay siempre tanto ruido.')),
    ('fin', 0, ('Unha páxina en branco co contorno dun globo de falar, baleiro. Polos bordos asoman, moi calados, a escavadora, a grúa, o camión, a formigoneira, as dúas píllaras e o cangrexo do cono', 'Una página en blanco con el contorno de un globo de hablar, vacío. Por los bordes asoman, muy callados, la excavadora, la grúa, el camión, la hormigonera, los dos chorlitejos y el cangrejo del cono'),
     ('O último brrrum non está aquí. Facédeo vós. Quen o di máis baixiño?', 'El último brrrum no está aquí. Hacedlo vosotros. ¿Quién lo dice más bajito?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {
    'silencio': (('O camión calou.', 'El camión se quedó callado.'), ('A grúa deixou de pitar.', 'La grúa dejó de pitar.'), ('A formigoneira calou. Hip! Case.', 'La hormigonera se quedó callada. ¡Hip! Casi.')),
    'crac': (('O camión non fora.', 'El camión no había sido.'), ('A grúa tampouco.', 'La grúa tampoco.'), ('A formigoneira xa non tiña impo.', 'La hormigonera ya no tenía hipo.')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('A escavadora que falaba baixiño', 'La excavadora que hablaba bajito'),
    rotulo=('<span>A <b>escavadora</b></span> <span>que falaba</span> <span><i>b</i><i>a</i><i>i</i><i>x</i><i>i</i><i>ñ</i><i>o</i></span>', '<span>La <b>excavadora</b></span> <span>que hablaba</span> <span><i>b</i><i>a</i><i>j</i><i>i</i><i>t</i><i>o</i></span>'),
    subtitulo=('Un conto para ler xuntos. Primeiro a berros, despois ao oído.', 'Un cuento para leer juntos. Primero a gritos, después al oído.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={'cava': ('Catapum!', '¡Catapum!'), 'crac': ('crac', 'crac')}, ruidos_despois={'arranca': ('BRRRUM!', '¡BRRRUM!'), 'nana': ('Brrrum, brrrum…', 'Brrrum, brrrum…'), 'nace': ('BRRRUM!', '¡BRRRUM!')},
    rematada={'silencio': 'v0 v1 v2', 'crac': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras)
