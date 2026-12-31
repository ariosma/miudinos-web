"""«O calcetín que marchou de vacacións»: os textos e as once láminas. O reparto común e a maqueta están en libro.py.

Todos os calcetíns son a mesma función, `medio`: o do conto da peza (`CALC`), de pé e coa cara na perna. Orixe: o nocello.
A cómoda sae tres veces (`par`, `postal`, `pataca`); o que hai dentro vai recortado polo bordo do caixón, que conto12.js
move ao tirar del.
"""
from libro import *
from conto3 import CALC, CORAL_V, boca, elipse, ollos
from conto4 import actor, caras, letras  # despois de libro, que ten outra función `caras`
from conto5 import chan_obra, lonxe, po

_r = random.Random
_k = iter(range(1, 99999))
AR, AR_E, AR_C = '#ecd09a', '#d2ae74', '#f6e2b8'  # a area
METAL, METAL_E = '#c9d3cc', '#9fb0ab'
VIDRO, VIDRO_C = '#4b818b', '#7fb0b4'
FONDO = '#1f474d'  # o escuro do caixón e do tambor
BERRO = 'paint-order="stroke" stroke="#fffaec" stroke-linejoin="round" '
butt = ' style="stroke-linecap:butt"'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_k)
    return f'<clipPath id="k12_{i}">{forma}</clipPath><g clip-path="url(#k12_{i})"{extra}>{dentro}</g>'


def berro(x, y, texto, t, cor='#d9543a', rot=0, cls=''):
    return g(ruido(x, y, texto, t, cor, rot).replace('<text ', f'<text {BERRO}stroke-width="{n1(t * .17)}" '), cls)


# ====================== Os calcetíns ======================
# base, sombra e debuxo
TIPOS = {
    'raias': (CORAL, CORAL_E, NATA),
    'moreno': ('#a5633a', '#7c4526', '#f0d3a2'),
    'lunares': (MOST, MOST_E, NATA),
    'futbol': (TEAL, TEAL_E, NATA),
    'bebe': ('#f6c3ae', '#e09d84', NATA),
    'burato': (OLIVA, '#7d824c', NATA),
    'rombos': (AUGA, '#6fa3a2', NATA),
}


def medio(tipo='raias', cara='', h=0, tras='', diante='', oco=''):
    """h: canto máis longa ten a perna. tras e diante: brazos e o que leva posto. oco: o que se ve por un burato."""
    c, e, b = TIPOS[tipo]
    y0 = -96 - h
    d = CALC.replace('M-32-96', f'M-32{y0}')
    talon, punta, puño = C(-22, 46, 31, e), C(88, 38, 24, e), R(-40, y0 - 4, 80, 17, e)
    if tipo in ('raias', 'moreno'):
        m = ''.join(P(f'M-40 {y}H40V{y + 14}H-40Z', b) for y in range(-68 - h // 28 * 28, 0, 28)) + P('M20 0 40-2 34 70H12ZM48 0 66 0 64 70H46Z', b)
    elif tipo == 'lunares':
        m = ''.join(C(x, y, 6.5, b) for x, y in ((-20, -72), (18, -72), (-1, -90), (-24, -20), (0, -6), (22, -22), (14, 20), (36, 40), (52, 20), (6, 46), (-14, 14)))
    elif tipo == 'futbol':
        m = P(f'M-40 {y0 + 20}H40V{y0 + 32}H-40ZM-40 {y0 + 39}H40V{y0 + 51}H-40Z', b) + P('M36 70C30 48 48 50 52 40 60 50 70 44 76 54L80 70Z', CART_F)
    elif tipo == 'rombos':
        m = ''.join(P(f'M{x} {y - 15}L{x + 11} {y} {x} {y + 15} {x - 11} {y}Z', b) for x, y in ((-20, -20), (18, -20), (0, 6), (28, 34), (52, 38)))
    elif tipo == 'burato':
        m = P(f'M-40 {y0 + 20}H40V{y0 + 27}H-40Z', b) + R(16, 18, 30, 26, CORAL, 4, ' transform="rotate(8 30 30)"') + liña('M14 24h7M14 34h7M43 24h7M42 38h7M26 14v7M38 14v7M24 42v7M36 43v7', b, 3)
    else:
        m = P('M20 0 40-2 34 70H12Z', b)
    s = P(d, e, ' transform="translate(5 4)"') + P(d, c) + corta(P(d, '#000'), m + talon + punta + puño) + liña(f'M-14{y0}v11M4{y0}v11M20{y0}v11', TIPOS[tipo][1] if tipo == 'bebe' else FONDO if tipo == 'futbol' else c, 2.4)
    if tipo == 'bebe':
        s += ''.join(C(n1(-1 + 9 * math.cos(a * .9)), n1(y0 + 22 + 9 * math.sin(a * .9)), 6, CORAL) for a in range(7)) + C(-1, y0 + 22, 9, CORAL)
    return tras + s + oco + cara + diante


def lentes(y=-58, x=-1, rot=0):
    s = P('M-34-12H-3Q-1 14-17 14-34 14-34-12ZM3-12H34Q34 14 17 14 1 14 3-12Z', T) + liña('M-33-11H33', T, 6) + liña('M-26-5l7 9M11-5l7 9', '#5c8790', 3.4)
    return G(x, y, s, rot=rot)


def cara_m(como='abertos', b='sorriso', dx=4, dy=0, cellas=0, y=-58, tipo='raias', k=1.15, d=15.5, r=12.5):
    """Os ollos van sobre un parche da cor do calcetín, para que as raias non os coman. O moreno ten a marca dos lentes."""
    c, e, _ = TIPOS[tipo]
    s = P('M-37-14H-3Q0 17-18 17-37 17-37-14ZM3-14H37Q37 17 18 17 0 17 3-14Z', '#f0a283', f' transform="translate(-1 {y})"') + liña(f'M-34 {y - 12}H32', '#f0a283', 6) if tipo == 'moreno' else C(-1 - d, y, r + 3.4, c) + C(-1 + d, y, r + 3.4, c) + R(-14, y + 15, 26, 20, c, 9)
    if tipo == 'moreno':
        s = corta(R(-32, y - 40, 62, 80, '#000'), R(-6, y - 10, 10, 34, c) + s) + R(-14, y + 15, 26, 20, c, 8)
    s += C(-24, y + 19, 5.5, CORAL if tipo not in ('raias', 'bebe') else CORAL_V, ' opacity=".6"') + C(22, y + 19, 5.5, CORAL if tipo not in ('raias', 'bebe') else CORAL_V, ' opacity=".6"')
    o = ollos(-1, y, d, r, como, dx, dy, e)
    s += g(o, 'pestanexa', f' style="animation-delay:-{next(_k) * 17 % 44 / 10}s"') if como in ('abertos', 'pratos') else o
    s += boca(-1 + dx * .5, y + 24, b, k)
    if cellas:
        s += ''.join(liña(f'M{n1(-1 + q * 7)} {n1(y - 19 - cellas)}L{n1(-1 + q * 24)} {n1(y - 19 + cellas * .6)}', T, 3.8) for q in (-1, 1))
    return s


def cara_l(b='sorriso', y=-58, tipo='raias'):
    """Coas lentes de sol postas."""
    return R(-14, y + 14, 26, 21, TIPOS[tipo][0], 9) + C(-24, y + 21, 5.5, CORAL_V, ' opacity=".6"') + C(22, y + 21, 5.5, CORAL_V, ' opacity=".6"') + boca(1, y + 25, b, 1.15) + lentes(y)


def brazo_m(x0, y0, qx, qy, x, y, c=CORAL_E):
    return liña(f'M{x0} {y0}Q{qx} {qy} {x} {y}', c, 9) + C(x, y, 7.5, c)


# ====================== A lavadora ======================
def tambor():
    return C(0, 0, 122, FONDO) + ''.join(C(n1(r * math.cos(a)), n1(r * math.sin(a)), 5, '#17383d') for r, n in ((34, 6), (68, 11), (101, 16)) for a in (2 * math.pi * i / n for i in range(n)))


def espuma(puntos, c='#fffdf6', e='#d5e8e6'):
    return ''.join(C(x + 2, y + 3, r, e) for x, y, r in puntos) + ''.join(C(x, y, r, c) for x, y, r in puntos)


def burbullas(puntos):
    return ''.join(C(x, y, r, '#e6f4f3', ' opacity=".6"') + liña(f'M{n1(x - r * .55)} {n1(y - r * .1)}q{n1(r * .05)} {n1(-r * .45)} {n1(r * .45)} {n1(-r * .5)}', '#fffdf6', n1(max(2, r * .16))) for x, y, r in puntos)


def lavadora(cara='', dentro='', aberta=False, sae=''):
    """A boca é a porta e os ollos, os mandos. Orixe: o centro da base. dentro: arredor do centro do tambor."""
    s = R(-160, -14, 40, 14, T, 4) + R(120, -14, 40, 14, T, 4) + R(-190, -486, 380, 476, '#fdf3dc', 26) + P('M190-36V-460A26 26 0 0 0 164-486H150V-10H164A26 26 0 0 0 190-36Z', '#e9dab6')
    s += R(-176, -400, 338, 6, '#e9dab6', 3) + R(-168, -468, 74, 50, NATA, 8) + R(-150, -434, 38, 7, '#e2d2ac', 3) + C(136, -444, 11, MOST) + R(-176, -56, 338, 5, '#eee0bf', 2)
    s += cara
    y = -222
    aro = C(5, y + 6, 148, '#e2d2ac') + C(0, y, 146, METAL) + C(0, y, 126, METAL_E)
    if not aberta:
        s += aro + G(0, y, C(0, 0, 120, VIDRO) + corta(C(0, 0, 118, '#000'), dentro)) + P(f'M-88 {y - 32}A94 94 0 0 1-30 {y - 89}L-22 {y - 72}A76 76 0 0 0-70 {y - 26}Z', '#fff', ' opacity=".34"') + R(118, y - 30, 26, 60, NATA, 10)
        return s + sae
    s += aro + G(0, y, tambor() + corta(C(0, 0, 121, '#000'), dentro))
    s += R(-168, y - 26, 34, 52, METAL_E, 6) + elipse(-214, y, 52, 146, METAL_E) + elipse(-222, y, 50, 144, METAL) + elipse(-224, y, 37, 118, VIDRO) + liña(f'M-240 {y - 60}q-10 30-8 74', VIDRO_C, 9)
    return s + sae


def cara_w(como='abertos', dx=0, dy=0, cellas=0):
    s = C(-24, -444, 26, METAL_E) + C(44, -444, 26, METAL_E) + ollos(10, -444, 34, 20, como, dx, dy, '#e9dab6')
    return s + ''.join(liña(f'M{10 + q * 18} {n1(-474 - cellas)}L{10 + q * 50} {n1(-474 + cellas * .6)}', T, 5) for q in (-1, 1)) if cellas else s


def azulexos(c='#c5e2ea', l='#b3d5df', y=560, chan='#e8d6ae', chan_l='#d7c193'):
    s = R(-1500, -900, 4200, 1700, c) + liña(''.join(f'M{x} -900V{y}' for x in range(-1460, 2700, 92)) + ''.join(f'M-1500 {v}H2700' for v in range(y - 92, -900, -92)), l, 4)
    s += R(-1500, y, 4200, 400, chan) + R(-1500, y - 16, 4200, 20, NATA)
    return s + liña(''.join(f'M{n1(600 + (x - 600) * .62)} {y + 6}L{x} 800' for x in range(-2600, 3900, 190)) + f'M-1500 {y + 46}H2700M-1500 {y + 108}H2700', chan_l, 3.4)


# ====================== A cómoda ======================
def fronte(y=0):
    return R(-256, y, 512, 156, '#4f9094', 14) + R(-256, y + 138, 512, 18, TEAL_E, 9, ' opacity=".6"') + ''.join(C(x, y + 74, 16, MOST_E) + C(x - 2, y + 71, 14, MOST) for x in (-130, 130))


def comoda(dentro, diante='', enriba=''):
    """Orixe: o centro do taboleiro de arriba. O caixón de arriba vai aberto; conto12.js pode pechalo."""
    s = enriba + R(-284, 0, 568, 520, TEAL) + P('M284 0V520H250V0Z', TEAL_E) + R(-262, 26, 524, 160, FONDO, 6) + fronte(204) + fronte(378)
    s += P('M-262 30H262V190H-262Z', FONDO) + P('M-262 30-268 184H-248L-240 30ZM262 30 268 184H248L240 30Z', '#2c5c63')
    s += R(-306, -18, 612, 26, MAD, 9) + R(-300, 2, 600, 7, MAD_E, 3)
    s += f'<clipPath id="k12_caixon"><rect class="corte" x="-500" y="-700" width="1000" height="892"/></clipPath><g clip-path="url(#k12_caixon)"><g class="contido">{dentro}</g></g>'
    return s + g(g(fronte(0), '', ' transform="scale(1.05)"'), 'fronte', ' style="transform:translate(0px,178px)"') + diante


def novelos():
    """O resto do caixón: calcetíns feitos unha bóla e roupa dobrada."""
    s = ''
    for x, y, r, c, e in ((-206, 176, 44, AUGA, '#6fa3a2'), (206, 178, 46, SALVIA, '#939960'), (4, 186, 42, NATA, '#e2d2ac')):
        s += C(x, y, r, c) + liña(f'M{x - r + 8} {y - 12}Q{x} {y - 34} {x + r - 8} {y - 12}M{x - 14} {y - r + 6}q14 10 30 0', e, 5)
    return s


def cuarto_c(parede, papel, y=640):
    s = R(-1500, -900, 4200, 1700, parede) + ''.join(R(x, -900, 62, 1600, papel) for x in range(-1480, 2700, 124))
    return s + chan(y)


def pe_pint(c=T, w=5):
    """Un pé, en dúas liñas. Orixe: o medio."""
    return P('M-15 22C-24 6-20-8-10-10 2-12 14-8 14 4 14 14 6 24-2 28-8 31-13 28-15 22Z', c) + ''.join(C(x, y, r, c) for x, y, r in ((-14, -19, 6.2), (-2, -21, 4.8), (7, -18, 4.2), (14, -13, 3.7), (19, -6, 3.2)))


def globo_f(x, y, dentro, lado=1, cls=''):
    return G(x, y, P(f'M-46-34H46Q60-34 60-20V20Q60 34 46 34H{8 * lado}L{-14 * lado} 56 {-14 * lado} 34H-46Q-60 34-60 20V-20Q-60-34-46-34Z', NATA) + dentro, cls=cls)


# ---------- 0. Portada ----------
def l0(alt):
    s = R(-1500, -900, 4200, 1700, '#a9d3e6') + liña(''.join(f'M{x} -900V606' for x in range(-1440, 2700, 108)) + ''.join(f'M-1500 {v}H2700' for v in range(498, -900, -108)), '#9cc9de', 4)
    s += R(-1500, 606, 4200, 300, '#7fb4cc') + R(-1500, 598, 4200, 16, '#d5ebf2')
    s += elipse(604, 672, 250, 16, '#5f9ab5', ' opacity=".6"')
    xemelgo = G(-52, 44, medio('raias', cara_m('abertos', 'triste', dx=6, dy=2, cellas=5)), .92, rot=-12)
    s += G(600, 672, lavadora(cara_w('abertos', dx=5, dy=8), xemelgo, True), .95)
    s += g(espuma(((548, 566, 22), (584, 578, 30), (632, 580, 26), (672, 572, 18), (520, 606, 16), (566, 616, 22), (608, 624, 14))), 'espuma')
    calc = medio('raias', cara_l('aberta'), tras=brazo_m(-26, -26, -62, -30, -70, -68), diante=brazo_m(24, -26, 54, -20, 66, 8) + G(68, 62, maleta(), 1.24))
    s += G(684, 556, g(calc, 'protagonista'), 1.5)
    s += g(burbullas(((452, 256, 20), (420, 330, 12), (838, 300, 24), (872, 388, 13), (800, 226, 10), (1010, 210, 26), (1090, 420, 16), (160, 380, 22), (250, 160, 14))), 'burbullas')
    s += G(1080, 664, cesto(), 1.7)
    return lamina(s, alt, (346, 206, 536, 488), (300, 176, 640, 520))


# ---------- 1. Dous iguais ----------
def l1(alt):
    s = cuarto_c('#f7cdb8', '#f9d6c4') + G(236, 250, cadro(NATA, 'barco', -4), 1.25) + G(968, 246, cadro('#dcebe8', 'casa', 5), 1.25)
    par = lambda x, dx, k: G(x, 134, g(caras(f'par{k}', medio('raias', cara_m('medio', 'recta', dx=dx, dy=2)), medio('raias', cara_m('abertos', 'aberta', dx=dx)))), 1.7)
    puños = ''.join(P(f'M{x - 26} 30q-6-26 6-34h40q12 8 6 34Z', CORAL_E) + liña(f'M{x - 10} 2v16M{x + 2} 2v16M{x + 14} 2v16', CORAL, 3) for x in (-74, 78))
    enriba = G(-232, -16, aneis(), 1.2) + G(232, -16, maleta(), 1.6)
    s += G(600, 338, comoda(novelos() + par(-92, 6, 1) + par(98, -6, 2), g(puños, 'antes'), enriba))
    s += globo_f(438, 236, G(0, 0, pe_pint(), .9, rot=-8), -1, 'despois fala f1') + globo_f(772, 226, G(0, 0, pe_pint(), .9, flip=True, rot=8), 1, 'despois fala f2')
    s += G(958, 690, po(), 1.2)
    return lamina(s, alt, (296, 176, 608, 516))


# ---------- 2. A lavadora ----------
def l2(alt):
    s = azulexos() + elipse(604, 690, 236, 14, '#c4ab79', ' opacity=".7"')
    auga = P('M-130 8q16-14 33 0t33 0 33 0 33 0 33 0 33 0 33 0V130H-130Z', '#8fc6c8')
    roupa = P('M-96 60C-104 4-60-34-20-22 20-62 84-30 94 20 104 66 60 104 0 108-50 110-90 96-96 60Z', TEAL) + liña('M-70 60Q-40 8 6 30M10-10Q44 4 62 44', TEAL_E, 8) + P('M-100-20C-96-62-60-92-30-84-18-60-50-22-66-2Z', NATA) + liña('M-84-34q22-6 40-34', AUGA, 7)
    a = actor('viaxeiro', ((-40, 36, -8, .84), (-40, 36, -8, .84)), g(medio('raias', cara_m('felices', 'aberta'), tras=brazo_m(-26, -24, -58, -30, -66, -66)) + G(-66, -72, maleta(), .9, rot=-12), 'antes tarde'))
    b = G(48, 36, g(medio('raias', cara_m('abertos', 'sorriso', dx=-5)), 'antes tarde') + g(medio('raias', cara_m('pratos', 'O', dx=-5, cellas=7)), 'despois tarde'), .84, rot=6)
    esp = g(liña('M0 0a6 6 0 0 1 12 2 16 16 0 0 1-30 6 26 26 0 0 1 44-30 38 38 0 0 1 20 52', '#e6f4f3', 7), 'remuiño')
    s += G(600, 690, lavadora(g(cara_w('abertos', dx=-2, dy=9), 'antes tarde') + g(cara_w('abertos', dx=11, dy=-7, cellas=-4), 'despois tarde'), auga + g(roupa + a + b, 'xira') + G(-34, -46, esp)))
    s += G(330, 690, cesto(), 1.7)
    s += G(878, 690, R(-46, -132, 92, 132, CORAL, 8) + P('M46-8V-124A8 8 0 0 0 38-132H28V0H38A8 8 0 0 0 46-8Z', CORAL_E) + R(-46, -132, 92, 24, NATA, 8) + C(-8, -62, 30, NATA) + C(-16, -58, 12, AUGA) + C(2, -70, 9, AUGA) + C(4, -50, 7, AUGA))
    # nunha burbulla vai a punta dun calcetín
    s += g(burbullas(((846, 330, 14), (872, 280, 22), (340, 330, 16), (366, 276, 9), (322, 246, 24))), 'burbullas') + g(C(862, 420, 32, '#e6f4f3', ' opacity=".7"') + G(854, 420, calcetin_m(), .28, rot=-20) + liña('M840 414q2-14 16-18', '#fffdf6', 4), 'despois tarde burbulla-c')
    s += letras('glub', 420, 214, 'glub', 46, '#2a6a6f', -10, '#fffaec') + letras('plop', 770, 250, 'plop!', 60, '#d9543a', 8, '#fffaec')
    return lamina(s, alt, (330, 184, 540, 516))


calcetin_m = lambda: medio('raias')


# ---------- 3. O tendal ----------
TENDAL = (226, 974, 250, 42)  # onde empeza, onde acaba, a altura e canto cae
corda_y = lambda x: TENDAL[2] + 4 * TENDAL[3] * (t := (x - TENDAL[0]) / (TENDAL[1] - TENDAL[0])) * (1 - t)


def pinza(cara='', e=1):
    """Pinza de madeira. Orixe: por onde colle a corda."""
    s = P('M-15-24Q-15-30-9-30H9Q15-30 15-24L11 34Q11 40 5 40H3V6H-3V40H-5Q-11 40-11 34Z', MAD) + P('M9-30Q15-30 15-24L11 34Q11 40 5 40H3V6L7-30Z', MAD_E, ' opacity=".55"') + liña('M-12 4H12', METAL_E, 5)
    return G(0, 0, s + cara, e)


def cara_z(como='abertos', b='sorriso', dx=0, dy=0, cellas=0):
    s = ollos(0, -15, 6.4, 5.4, como, dx, dy, MAD) + boca(0, -5, b, .55)
    return s + (''.join(liña(f'M{q * 3} {n1(-23 - cellas)}L{q * 10} {n1(-23 + cellas * .6)}', T, 2) for q in (-1, 1)) if cellas else '')


def xersei():
    s = P('M-34 0Q0 16 34 0L64 14 92 104 62 114 48 66V146H-48V66L-62 114-92 104-64 14Z', TEAL) + P('M34 0 64 14 92 104 62 114 48 66V146H30V10Z', TEAL_E, ' opacity=".55"')
    return s + liña('M-32 2Q0 20 32 2', TEAL_E, 9) + liña('M-46 140H46', TEAL_E, 11) + liña('M-88 100-66 107M88 100 66 107', TEAL_E, 9)


def calzas():
    s = P('M-40 0H40L50 150H12L0 58-12 150H-50Z', CORAL_E) + P('M22 0H40L50 150H30Z', '#a94a32', ' opacity=".5"') + R(-42, -4, 84, 15, '#a94a32', 6)
    return s + P('M-34 104l26-3 2 24-26 2Z', MOST) + liña('M-34 104h5M-31 120h5M-14 100v5M-12 118v5', NATA, 3)


ROUPA = ((352, calzas, 1, (470, 566, -14, .84)), (520, xersei, 1, (600, 548, 8, .84)), (690, None, 1.12, (722, 556, 16, 1)))


def l3(alt):
    s = R(-1500, -900, 4200, 1700, '#d9ead0') + nube(420, 170, .8) + nube(1080, 190, 1.05) + nube(90, 240, 1) + lonxe(486, '#93c4bf', '#c3cc92', '#b2bd83', onda='#c3e0da')
    s += chan_obra(560, '#a9b274', '#8b955a', '#c1c88b')
    x0, x1, y, cae = TENDAL
    s += ''.join(liña(f'M{x} 690V{y - 34}', MAD_E, 17) + liña(f'M{x - 34} {y - 6}H{x + 34}', MAD_E, 13) for x in (x0, x1)) + liña(f'M{x0} {y}Q600 {y + 2 * cae} {x1} {y}', NATA, 6)
    outras = lambda k: caras(f'pinza-{k}', cara_z('abertos', 'o'), cara_z('felices'))
    pezas_, soltas = '', ''
    for k, (x, d, e, cesta) in enumerate(ROUPA):
        yy = corda_y(x)
        debuxo = G(0, 0, d()) if d else G(2, 98, medio('raias', cara_m('abertos', 'triste', dx=6, dy=-2, y=-34)))
        soltas += actor(f'roupa-{k}', (cesta, (x, round(yy + 8, 1), 0, e)), g(debuxo, f'abanea a{k}'), 'roupa')
        pezas_ += G(x, n1(yy), pinza(outras(k), 1.25))
    s += G(600, 690, elipse(0, -104, 176, 26, '#7a5230')) + soltas
    s += G(600, 690, P('M-184-104Q0-60 184-104L156-6Q154 2 144 2H-144Q-154 2-156-6Z', CART) + liña('M-172-66Q0-28 172-66M-164-36Q0 0 164-36', CART_E, 5) + liña('M-120-86-104-2M-60-76-52 0M0-74V0M60-76 52 0M120-86 104-2', CART_E, 5, ' opacity=".7"') + liña('M-184-104Q0-60 184-104', CART_C, 13))
    x = 850
    s += pezas_ + G(x, n1(corda_y(x)), g(pinza(caras('pinza-s', cara_z('abertos', 'sorriso'), cara_z('abertos', 'triste', dx=-2.2, dy=1.4, cellas=2.4)), 1.7), 'soa'))
    # as pinzas do cangrexo tamén collen
    s += G(906, 690, cangrexo(-4, 'sorriso'), .8)
    return lamina(s, alt, (262, 184, 676, 514))


# ---------- 4. O outro lado ----------
BOCA_4 = (462, 494)


def sombrilla(c=CORAL, c2=NATA):
    return liña('M0 0V-190', MAD_E, 9) + P('M-120-176C-104-250-50-276 0-276S104-250 120-176Q100-194 80-176 60-194 40-176 20-194 0-176-20-194-40-176-60-194-80-176-100-194-120-176Z', c) + P('M-80-176C-74-236-40-270 0-276-20-250-38-216-40-176Q-60-194-80-176ZM40-176C38-216 20-250 0-276 40-270 74-236 80-176Q60-194 40-176Z', c2) + C(0, -279, 7, MOST)


def toalla_p(c=TEAL, c2=NATA, w=210):
    return P(f'M{-w / 2 + 26} -34H{w / 2 + 26}L{w / 2} 6H{-w / 2}Z', c) + ''.join(P(f'M{n1(-w / 2 + 26 + w * t)} -34h{n1(w * .1)}l-26 40h{n1(-w * .1)}Z', c2) for t in (.12, .36, .6, .84)) + liña(''.join(f'M{n1(-w / 2 + 6 + w * t / 9)} 6v9' for t in range(9)), c, 4)


def chan_area(y, semente=5):
    r = _r(semente)
    s = P(f'M-1500 {y + 10}C-900 {y - 14}-300 {y + 16} 300 {y}S1500 {y - 10} 2700 {y + 8}V900H-1500Z', AR_C)
    return s + ''.join(elipse(r.randint(-420, 1580), r.randint(y + 24, 696), r.randint(3, 7), r.randint(2, 4), (AR, AR_E)[k % 2]) for k in range(46))


def cuncha(c='#f3b7a0', e='#dd8f72'):
    return P('M-7 0-22-13C-26-32-12-40 0-40S26-32 22-13L7 0Z', c) + liña('M0-4V-34M-5-5-13-30M5-5 13-30', e, 3)


def l4(alt):
    x, y = BOCA_4
    s = R(-1500, -900, 4200, 1700, '#fbe0a0')
    s += g(''.join(P(f'M{x} {y}L{n1(x + 1900 * math.cos(math.radians(a)))} {n1(y + 1900 * math.sin(math.radians(a)))} {n1(x + 1900 * math.cos(math.radians(a + 9)))} {n1(y + 1900 * math.sin(math.radians(a + 9)))}Z', '#fdecc0') for a in range(-180, 0, 18)), 'despois raio')
    s += C(806, 268, 52, '#fffaec') + lonxe(452, '#7fbcc2', '#c9c79a', '#b9bb88', False, '#b5dbd9')
    s += ''.join(g(G(px, py, medio(t, cara_m('pratos', 'o', dx=5, dy=5, tipo=t), h=h), .9, rot=q), f'despois mira m{k}') for k, (px, py, t, q, h) in enumerate(((322, 350, 'rombos', -14, 0), (436, 318, 'lunares', 2, 0), (556, 350, 'burato', 14, 16))))
    s += P('M-1500 640C-700 600-300 640-40 610 160 586 210 330 440 316 640 306 690 520 900 566 1300 640 1800 600 2700 630V900H-1500Z', AR_C) + P('M900 566C690 520 640 306 440 316 600 340 600 560 760 640 1000 700 1500 660 2700 690V630C1800 600 1300 640 900 566Z', AR)
    r = _r(4)
    s += ''.join(elipse(r.randint(-300, 1500), r.randint(642, 696), r.randint(3, 7), 3, AR_E) for _ in range(26)) + liña('M330 410q-22 30-34 64M588 420q12 34 26 60M300 540q-14 24-36 38', AR_E, 5)
    # a porta, no medio da duna
    s += C(x + 4, y + 6, 134, AR_E) + C(x, y, 130, METAL) + C(x, y, 112, METAL_E) + G(x, y, g(tambor(), '', ' transform="scale(.88)"'))
    s += g(espuma(((400, 576, 22), (440, 590, 30), (492, 592, 26), (536, 580, 20), (376, 612, 18), (424, 628, 24), (478, 634, 20), (528, 622, 22), (572, 634, 12))), 'despois espuma-4')
    s += actor('viaxeiro', ((x, y + 10, -80, .24), (756, 590, 0, 1.4)), g(caras('viaxeiro', medio('raias', cara_m('mareados', 'ondas')), medio('raias', cara_l('aberta'), tras=brazo_m(-26, -26, -60, -40, -58, -84) + brazo_m(26, -26, 62, -40, 60, -84))), 'chega'))
    s += g(f'<g class="porta-4 pecha">{C(x, y, 126, METAL)}{C(x, y, 104, VIDRO)}' + corta(C(x, y, 103, '#000'), P(f'M{x - 120} {y + 16}q15-13 30 0t30 0 30 0 30 0 30 0 30 0 30 0 30 0V{y + 120}H{x - 120}Z', '#8fc6c8') + g(espuma(((x - 60, y + 6, 14), (x - 30, y + 12, 18), (x + 14, y + 6, 13), (x + 50, y + 12, 17))), 'treme-e')) + P(f'M{x - 76} {y - 28}A82 82 0 0 1 {x - 26} {y - 78}L{x - 19} {y - 63}A66 66 0 0 0 {x - 61} {y - 23}Z', '#fff', ' opacity=".34"') + R(x + 98, y - 28, 24, 56, NATA, 10) + '</g>', 'antes tarde')
    s += g(elipse(x - 150, y, 40, 126, METAL_E) + elipse(x - 157, y, 38, 124, METAL) + elipse(x - 159, y, 27, 101, VIDRO) + liña(f'M{x - 170} {y - 52}q-8 26-6 62', VIDRO_C, 8), 'despois tarde')
    s += g(G(884, 690, maleta(), 1.5), 'despois maleta-4') + G(640, 690, cuncha(), .9) + letras('plop', 640, 300, 'plop!', 72, '#d9543a', 6, '#fffaec')
    return lamina(s, alt, (276, 184, 652, 516))


# ---------- 5. A praia ----------
def castelo_m():
    s = P('M-70 0-58-62H58L70 0Z', AR) + P('M30-62H58L70 0H44Z', AR_E, ' opacity=".6"')
    return s + ''.join(R(x, -76, 22, 18, AR, 3) for x in (-58, -28, 2, 34)) + P('M-14 0V-20a14 14 0 0 1 28 0V0Z', AR_E) + C(-38, -34, 5, AR_E) + C(40, -34, 5, AR_E)


def gorra_c():
    """A gorra de capitán. Orixe: o centro do bordo."""
    return P('M-36-6C-46-34-20-44 0-44S46-34 36-6Z', NATA) + P('M-34-8Q0-20 34-8V4Q0-8-34 4Z', T) + P('M-26 0Q0-10 34 2 30 12 14 8-6 4-26 0Z', '#0d2027') + C(0, -25, 7, MOST)


def l5(alt):
    s = R(-1500, -900, 4200, 1700, '#bfe4e6') + C(420, 262, 50, '#fdeec4') + nube(650, 190, .8) + nube(1110, 170, 1.1) + nube(60, 200, 1) + lonxe(406, '#6fb3bb', onda='#a9d6d6')
    s += R(-1500, 424, 4200, 110, '#6fb3bb') + g(liña(''.join(f'M{x} {y}q14 12 28 0t28 0 28 0' for x, y in ((180, 448), (420, 470), (560, 446), (720, 484), (980, 452), (1160, 476), (-60, 470), (300, 496))), '#b8dedd', 5), 'ondas-5')
    s += P('M-1500 524C-700 508-100 536 500 522S1600 508 2700 528V560H-1500Z', '#fffdf6') + chan_area(540)
    # ao fondo, máis calcetíns ao sol
    s += G(1120, 560, sombrilla(MOST), .8) + G(1090, 612, toalla_p(CORAL, NATA, 170)) + G(1050, 582, medio('rombos', cara_l()), .72, rot=-80) + G(110, 566, sombrilla(TEAL), .8) + G(90, 618, toalla_p(MOST, NATA, 170)) + G(60, 588, medio('lunares', cara_l(tipo='lunares')), .72, rot=-80)
    maquina = lambda k, d, son: f'<g class="maquina q{k}" data-maquina="{k}">{d}{son}</g>'
    s += G(476, 574, sombrilla(), 1)
    # 1. o de fútbol, por fin deitado
    fut = lambda q, b: medio('futbol', cara_m(q, b, tipo='futbol', y=-62, dx=-4), h=56)
    s += maquina(1, G(536, 650, toalla_p(MOST, NATA, 262)) + G(598, 610, g(caras('futbol', fut('medio', 'recta'), fut('felices', 'sorriso')), 'ronca'), 1.02, rot=-84), g(berro(540, 530, 'aaah…', 46, '#2a6a6f', -6), 'son-5'))
    # 2. o de bebé, que manda
    beb = lambda q, b, **m: medio('bebe', cara_m(q, b, tipo='bebe', k=1.4, y=-44, dx=0, d=14, r=11.5, **m), tras=brazo_m(24, -20, 56, -30, 58, -66, '#e09d84') + brazo_m(-26, -20, -50, -10, -40, 14, '#e09d84'), diante=G(-1, -90, gorra_c(), 1.05, rot=-6))
    s += maquina(2, G(704, 624, castelo_m(), 1.0) + G(696, 510, g(caras('bebe', beb('abertos', 'recta', cellas=-5), beb('forza', 'aberta', cellas=-6)), 'manda'), .8), g(berro(738, 392, 'piii!', 46, '#d9543a', 8), 'son-5'))
    # 3. o do burato
    oco = 'M-17-20C-14-34 14-38 20-22 26-6 18 10 2 12-14 14-22-4-17-20Z'
    mar = R(-60, -60, 120, 100, '#bfe4e6') + R(-60, -16, 120, 60, '#6fb3bb') + liña('M-22-4q6 5 12 0t12 0 12 0', '#b8dedd', 3) + g(P('M-11-14H13L8-5H-7Z', CORAL) + P('M0-34V-16H-10Z', NATA) + P('M3-32V-16H12Z', MOST), 'barquiño')
    bur = lambda q, b, **m: medio('burato', cara_m(q, b, tipo='burato', y=-78, **m), h=40, oco=C(1, -13, 25, '#7d824c') + corta(P(oco, '#000'), mar) + liña('M-20-22l-8-4M22-20l8-6M4 13l2 8M-14 8l-7 6', NATA, 3), tras=brazo_m(-26, -40, -58, -34, -40, -14, '#7d824c') + brazo_m(26, -44, 58, -56, 56, -92, '#7d824c'))
    s += maquina(3, G(858, 572, g(caras('burato', bur('medio', 'sorriso', dx=-3), bur('felices', 'aberta')), 'presume'), 1.42), g(berro(866, 352, 'ooh!', 46, '#5d6a34', -8), 'son-5'))
    # o noso, mirando para todo; e o cangrexo, enterrado
    s += G(318, 606, g(medio('raias', cara_l('sorriso'), tras=brazo_m(-26, -30, -60, -40, -56, -80)), 'antes') + g(medio('raias', cara_l('aberta'), tras=brazo_m(-26, -30, -60, -50, -50, -92) + brazo_m(26, -30, 62, -44, 58, -86)), 'despois'), 1.16)
    s += corta(R(560, 560, 160, 118, '#000'), G(622, 706, cangrexo(3), .72)) + elipse(622, 678, 50, 9, AR)
    return lamina(s, alt, (266, 186, 678, 512))


# ---------- 6. A postal ----------
def anverso(w=344, h=232):
    v = R(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, '#000', 4)
    d = R(-200, -140, 400, 180, '#fbe0a0') + C(92, -58, 34, '#fffaec') + R(-200, 8, 400, 40, '#6fb3bb') + liña('M-140 26q9 8 18 0t18 0M40 22q9 8 18 0t18 0', '#b8dedd', 4) + P('M-200 44Q0 30 200 46V140H-200Z', AR_C)
    d += G(-86, 66, sombrilla(), .74) + G(8, 90, toalla_p(TEAL, NATA, 214)) + G(24, 58, medio('raias', cara_l('aberta')), .98, rot=-80) + G(128, 100, maleta(), .9)
    return R(-w / 2, -h / 2, w, h, NATA, 8) + corta(v, d)


def reverso(w=344, h=232):
    s = R(-w / 2, -h / 2, w, h, NATA, 8) + liña('M10-88V92', '#d8c59b', 3.5)
    # aquí non cheira a pés
    s += G(-86, -34, pe_pint('#8e6a4a'), 1.5, rot=-8) + f'<circle cx="-84" cy="-32" r="52" fill="none" stroke="{CORAL}" stroke-width="9"/>' + liña('M-121 5-47-69', CORAL, 9)
    s += liña('M-150 48q9-10 18 0t18 0 18 0 18 0 18 0M-150 74q9-10 18 0t18 0 18 0', '#5c7f86', 4) + P('M-26 66C-40 56-42 44-34 41-29 39-26 43-26 46-26 43-22 39-17 41-10 44-12 56-26 66Z', CORAL)
    s += R(94, -98, 62, 74, '#fffdf6', 2, ' stroke="#d8c59b" stroke-width="3" stroke-dasharray="5 5"') + R(101, -91, 48, 60, AUGA, 2) + G(125, -40, cangrexo(), .27)
    s += ''.join(f'<circle cx="82" cy="-62" r="{r}" fill="none" stroke="#5c7f86" stroke-width="3" opacity=".7"/>' for r in (20, 27)) + liña('M58-62h48', '#5c7f86', 3, ' opacity=".7"')
    s += G(52, 38, R(-22, -20, 44, 40, TEAL, 4) + R(-17, -14, 34, 13, '#7fb3b5', 3) + R(-17, 3, 34, 13, '#7fb3b5', 3) + C(0, -7.5, 2.6, MOST) + C(0, 9.5, 2.6, MOST)) + liña('M88 24h60M88 42h48', '#5c7f86', 4) + f'<text x="112" y="78" text-anchor="middle" {FREDOKA} font-size="24" fill="{TEAL_E}">57</text>'
    return s


def l6(alt):
    s = cuarto_c('#f5e3b6', '#f8eac6') + G(352, 226, cadro(NATA, 'barco', -4), 1.2)
    ela = lambda *a, **m: medio('raias', cara_m(*a, **m))
    dentro = novelos() + G(-172, 132, caras('casa', ela('abertos', 'o', dx=8, dy=3, cellas=3), ela('medio', 'recta', dx=8, dy=3)), 1.72)
    ga = G(212, -16, gaivota_c() + G(12, -24, calcetin_m(), .3) + P('M-54-84C-30-70 0-70 28-88L30-80C4-60-30-60-52-74Z', CORAL_E) + P('M-68-76H-20L-24-36H-64Z', MOST) + P('M-68-76H-20L-44-56Z', MOST_E), .8, flip=True)
    s += G(600, 344, comoda(dentro, enriba=ga))
    carta = '<g class="xira-p">' + g(anverso(), 'anverso') + g(reverso(), 'reverso') + '</g>'
    man = lambda: brazo_m(0, 0, 40, 34, 78, 12)
    s += G(690, 508, g(carta, 'carta', ' transform="rotate(4)"'), 1.08) + G(432, 470, man(), 1.1)
    s += g(''.join(C(x, y, q, AR_E) for x, y, q in ((560, 654, 4), (584, 664, 5), (612, 658, 3.5), (640, 668, 5), (668, 660, 4), (700, 670, 5), (734, 662, 4), (764, 670, 3.5))), 'despois area-6')
    return lamina(s, alt, (300, 190, 612, 504))


# ---------- 7. O paseo ----------
CADRIL, NOC = (600, -80), 660  # de onde colgan as pernas e a que distancia queda o nocello
PASO_7 = 12


def sandalia():
    return P('M-44 60H60C84 60 100 48 104 56 108 76 90 84 70 84H-36C-50 84-52 62-44 60Z', '#8f5f31') + P('M-46 74H98C92 82 82 84 70 84H-36C-44 84-46 80-46 74Z', '#6d4526') + liña('M36 60C34 34 46 14 62 6', TEAL_E, 15) + liña('M-34 58C-40 30-20 22 20 24', TEAL_E, 11) + C(40, 40, 5, METAL)


def perna(nome, debuxo, ang):
    e = 1.5
    s = P(f'M-46 {-NOC}H46L{n1(29 * e)} {n1(-84 * e)}H{n1(-31 * e)}Z', P1) + P(f'M22 {-NOC}H46L{n1(29 * e)} {n1(-84 * e)}H{n1(12 * e)}Z', '#d79d70', ' opacity=".5"')
    s += P(f'M-74 {-NOC - 60}H74L66 {-NOC + 236}H-66Z', CORAL_E) + R(-72, -NOC + 220, 144, 26, '#a94a32', 10)
    return f'<g class="perna" data-perna="{nome}" style="transform:translate({CADRIL[0]}px,{CADRIL[1]}px) rotate({ang}deg)">' + g(G(0, NOC, s + G(0, 0, debuxo + sandalia(), e)), 'alza') + '</g>'


def rua_7():
    s = ''
    for x, w, c, e in ((-900, 420, '#dfd3b8', '#cbbd9d'), (-480, 380, '#b9c9c4', '#a3b7b1'), (-100, 440, '#e4c9b4', '#d2b198'), (340, 400, '#d8d6b4', '#c3c195'), (740, 420, '#b9c9c4', '#a3b7b1'), (1160, 460, '#e6d6b2', '#d2bf94'), (1620, 420, '#e4c9b4', '#d2b198'), (2040, 500, '#b9c9c4', '#a3b7b1'), (2540, 600, '#d8d6b4', '#c3c195')):
        s += R(x, -900, w, 1470, c) + R(x, 500, w, 70, e) + R(x + w - 7, -900, 7, 1470, e)
        s += R(x + 60, 180, 128, 390, FONDO if (x // 20) % 2 else TEAL_E, 6) + R(x + 74, 200, 100, 150, '#7fa6a8', 4) + C(x + 168, 392, 7, MOST) + R(x + 44, 560, 160, 14, '#c9c4b2', 3)
    s += R(-1500, 570, 4600, 400, '#c3bfae') + R(-1500, 570, 4600, 8, '#aca794') + liña(''.join(f'M{x} 580L{x - 60} 800' for x in range(-1400, 3100, 150)) + 'M-1500 636H3100', '#aca794', 4)
    s += G(232, 604, buzon(), 1.3) + G(842, 616, G(0, 0, liña('M-26-2H26', '#8a6b4d', 9) + C(-6, -18, 17, CART) + liña('M-6-18a5 5 0 0 1 9 2 11 11 0 0 1-20 0', CART_E, 3.4) + liña('M26-3V-22M20-3 17-19', '#8a6b4d', 4) + C(26, -23, 2.6, T)))
    # unhas formigas levan un calcetín pequeno
    s += G(1290, 690, G(0, -13, medio('lunares'), .3, rot=-90) + ''.join(C(x, -6, 5, T) + C(x + 7, -7, 4, T) + C(x - 8, -6, 5.500, T) + liña(f'M{x - 4} -4l-4 6M{x + 2} -4v6M{x + 6} -4l4 6', T, 2) for x in (-22, 4, 30)).replace('5.500', '5.5'))
    return s


def l7(alt):
    s = R(-1500, -900, 4200, 1700, '#d5dcd3') + f'<g class="rua-7" style="transform:translateX(-660px)">{rua_7()}</g>'
    s += elipse(600, 690, 260, 10, '#8f8b79', ' opacity=".5"')
    a = caras('raias', medio('raias', cara_m('abertos', 'sorriso', dx=6)), medio('raias', cara_m('abertos', 'ondas', dx=0, dy=-4)), medio('raias', cara_m('medio', 'recta', dx=6)))
    b = caras('lunares', medio('lunares', cara_m('abertos', 'recta', dx=6, tipo='lunares', cellas=-4)), medio('lunares', cara_m('abertos', 'recta', dx=-6, tipo='lunares')), medio('lunares', cara_m('medio', 'recta', dx=-6, tipo='lunares')))
    s += perna('b', b, PASO_7) + perna('a', a, -PASO_7)
    s += P('M430-900H770V60Q600 100 430 60Z', TEAL)
    s += ''.join(globo_f(x, y, C(-22, 0, 6.5, T) + C(0, 0, 6.5, T) + C(22, 0, 6.5, T), l, f'despois fala f{k}') for k, (x, y, l) in enumerate(((352, 398, -1), (846, 398, 1)), 1))
    s += letras('1', 480, 300, 'tap', 44, '#5c6f70', -8, '#fffaec') + letras('2', 720, 300, 'tap', 44, '#5c6f70', 8, '#fffaec')
    return lamina(s, alt, (284, 330, 632, 370))


# ---------- 8. A volta ----------
NENA_8, E_8 = (600, 424), 2.1


def pe_nu():
    """O pé dereito, espido. Orixe: o nocello."""
    return P('M-8-14H8V8C8 22 0 25-10 25H-38C-49 25-49 12-40 11-26 9-8 8-8-4Z', P1) + ''.join(C(x, y, q, P1) for x, y, q in ((-44, 18, 6), (-47, 11, 4))) + liña('M-43 21v-7M-37 22v-7', '#d79d70', 1.6)


def perna_8(k, posta):
    """k: -1 a dereita dela (a nosa esquerda) e 1 a esquerda."""
    s = liña(f'M{k * 13}-8C{k * 23} 8 {k * 24} 24 {k * 24} 46', CORAL_E, 19)
    s += G(k * 24, 62, g(G(0, 0, pe_nu(), flip=k > 0), f'nu nu{k + 1}')) + G(k * 24, 62, g(G(0, 0, posta, round(1 / E_8 * 1.12, 3), flip=k < 0), f'posta z{(k + 1) // 2}'))
    return g(s, 'perna-d' if k < 0 else 'perna-e')


def nena_8(posta_d, posta_e):
    s = P('M-34 0Q-36-18-14-20H14Q36-18 34 0Z', CORAL_E) + P('M-20-6V-46a20 17 0 0 1 40 0v40Z', TEAL)
    cab = lambda **c: G(0, -82, cabeza(P1, 'mono', CAST, **c))
    s += g(cab(dx=0, boca='o'), 'antes tarde') + g(cab(dx=-4, boca='aberta'), 'despois tarde')
    s += g(brazo(-17, -46, -34, -30, -30, -8, TEAL, P1) + brazo(17, -46, 34, -30, 30, -8, TEAL, P1), 'antes tarde') + g(brazo(-17, -46, -44, -50, -56, -70, TEAL, P1) + brazo(17, -46, 44, -54, 50, -82, TEAL, P1), 'despois tarde')
    return s + perna_8(1, posta_e) + perna_8(-1, posta_d)


def l8(alt):
    s = azulexos('#fbdfae', '#f6d39a', 580, '#d9b27c', '#c49a62')
    # a lavadora, aberta e chea de area
    dentro = P('M-130 60Q-60 20 0 44T130 40V130H-130Z', AR) + G(40, 58, cangrexo(-2), .8)
    s += G(338, 610, lavadora(cara_w('felices'), dentro, True), .62)
    s += P('M282 604C320 520 352 520 384 604L470 640C420 668 270 664 226 640Z', AR) + P('M352 540C372 560 380 590 384 604L470 640C440 654 400 658 360 658 400 620 380 580 352 540Z', AR_E, ' opacity=".6"')
    s += G(1010, 640, cesto(), 1.9) + G(900, 250, cadro(NATA, 'sol', 4), 1.3)
    x, y = NENA_8
    mo = lambda *a, **m: medio('moreno', cara_m(*a, tipo='moreno', **m))
    ra = lambda *a, **m: medio('raias', cara_m(*a, **m))
    s += elipse(x + 6, 688, 130, 12, '#a97c48', ' opacity=".6"') + liña(f'M{x - 66} 684 {x - 48} {y + 14}M{x + 66} 684 {x + 48} {y + 14}', MAD_E, 17) + liña(f'M{x - 58} 610H{x + 58}', MAD_E, 11) + R(x - 92, y - 4, 184, 24, MAD, 11) + R(x - 86, y + 12, 172, 8, MAD_E, 4)
    s += G(x, y, nena_8(caras('posto-m', mo('abertos', 'sorriso', dx=-3), mo('felices', 'aberta')), caras('posto-r', ra('abertos', 'sorriso', dx=-3), ra('felices', 'aberta'))), E_8)
    e = 1.24
    chapeu = G(-1, -98, cuncha(), 1.1, rot=-8)
    s += G(300, 690, maleta(), 1.5) + G(262, 690, cuncha(), .8, rot=-10)
    s += actor('calc-0', ((410, 606, 0, e), (n1f(x - 24 * E_8), y + 62 * E_8, 0, 1.12)), G(0, 0, mo('abertos', 'aberta', dx=-6) + chapeu, flip=True), 'solta')
    s += actor('calc-1', ((790, 606, 0, e), (n1f(x + 24 * E_8), y + 62 * E_8, 0, 1.12)), G(0, 0, ra('pratos', 'O', dx=-7, cellas=6)), 'solta')
    return lamina(s, alt, (262, 156, 660, 542))


n1f = lambda v: round(v, 1)


# ---------- 9. A pataca ----------
def pataca():
    """Unha pataca que se fai pasar por calcetín. Orixe: o centro."""
    f = 'M-52 8C-62-40-40-92-2-94 40-96 60-50 54 0 50 44 30 76-2 76-34 76-48 46-52 8Z'
    s = P(f, '#cfa56a') + corta(P(f, '#000'), P('M20-100C50-40 40 40 4 80H80V-100Z', '#b48850', ' opacity=".7"') + R(-80, -98, 160, 21, CORAL_E) + R(-80, -48, 160, 13, CORAL, 0, ' opacity=".0"') + P('M-80 34Q0 48 80 34V50Q0 64-80 50Z', CORAL) + P('M-80 10Q0 24 80 10V24Q0 38-80 24Z', NATA)) + liña('M-14-94v14M4-95v14M20-90v12', CORAL, 3)
    s += elipse(-38, -56, 4, 3, '#94673a') + elipse(38, -60, 4, 3, '#94673a') + elipse(-42, 0, 3, 2.4, '#94673a')
    # a cara, pintada con rotulador
    return s + f'<circle cx="-17" cy="-42" r="11" fill="{NATA}" stroke="{T}" stroke-width="4"/><circle cx="16" cy="-45" r="14" fill="{NATA}" stroke="{T}" stroke-width="4"/>' + C(-13, -40, 4, T) + C(12, -48, 4.6, T) + liña('M-16-14q8 8 16 0 8 6 18-3', T, 4)


def manta():
    """Un pano con dous vultos. Orixe: a da cómoda."""
    d = 'M-196 196C-208 110-190-46-98-48-52-50-32-6-2 40 26 24 40-34 98-34 172-32 202 100 194 196Z'
    s = P(d, AUGA) + corta(P(d, '#000'), liña('M-220 60C-150 10-60 20-6 96 60 20 140 0 220 60M-220 120C-150 70-60 80-6 150 60 80 140 60 220 120M-220 174C-150 130-60 140-6 200 60 140 140 120 220 174', NATA, 11) + P('M98-34C172-32 202 100 194 196H152C164 100 144 6 98-34Z', '#6fa3a2', ' opacity=".6"'))
    return s


def l9(alt):
    s = cuarto_c('#fbdf9c', '#fce7b2')
    # a luz da mañá na parede, a postal cravada e o oco que deixou a maleta
    s += P('M900-900 1130-900 830 320 600 320Z', '#fff6da', ' opacity=".55"') + G(410, 240, G(0, 0, anverso(), .42, rot=-5) + C(0, -46, 6, CORAL))
    dorme = medio('moreno', cara_m('pechados', 'sorriso', dx=0, tipo='moreno'))
    esperta = medio('moreno', cara_m('abertos', 'sorriso', dx=7, dy=-2, tipo='moreno'))
    dentro = novelos() + G(-98, 134, caras('moreno', dorme, esperta), 1.7) + G(98, 112, g(pataca(), 'pataca'), 1.22)
    enriba = G(-232, -16, aneis(), 1.2)
    pano = actor('manta', ((0, 0, 0, 1), (150, 420, 24, .9)), manta(), 'antes tarde')
    s += G(600, 338, comoda(dentro, enriba=enriba)).replace('<g class="fronte"', f'<g class="pano-g">{pano}</g><g class="fronte"')
    s += G(520, 300, g(ruido(0, 0, 'z', 30, '#8a6a2c', -8, 'zz z1') + ruido(24, -28, 'z', 40, '#8a6a2c', 8, 'zz z2'), 'antes'))
    # alguén marchou con présa: as pegadas de escuma
    s += espuma(((914, 684, 11), (932, 676, 7), (966, 690, 12), (984, 680, 7), (1024, 684, 11), (1044, 676, 7))) + G(1190, 690, lavadora(cara_w('abertos', dx=11, dy=-7), tambor()), .74)
    return lamina(s, alt, (296, 176, 608, 516))


# ---------- 10. O último calcetín ----------
def l10(alt):
    t = f' stroke="{CART}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    oco = f'<path d="{CALC}" stroke-width="3.2"{t} stroke-dasharray="9.500 7.500"/>'.replace('.500', '.5') + liña('M-22-66H22M-22-38H22M-22-10H22', CART, 3, ' stroke-dasharray="0 8" opacity=".7"')
    s = f'<svg class="debuxo" data-accion="452 380 300 262" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(552, 532, oco, 1.56, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    mo = G(78, 236, medio('moreno', cara_m('abertos', 'sorriso', dx=6, dy=-1, tipo='moreno', cellas=4)), 2.05)
    fu = G(122, 262, medio('futbol', cara_m('abertos', 'o', dx=6, dy=-2, tipo='futbol', y=-66), h=56), 1.7, flip=True)
    pi = G(42, 44, pinza(cara_z('abertos', 'triste', dx=-1.6, dy=2, cellas=2), 1.9))
    la = G(130, 330, lavadora(cara_w('abertos', dx=8, dy=-6)), .62)
    pa = G(66, 104, pataca(), .98)
    be = G(44, 100, medio('bebe', cara_m('abertos', 'recta', tipo='bebe', y=-44, dx=-3, d=14, r=11.5, cellas=-4), diante=G(-1, -90, gorra_c(), 1.05, rot=-6)), .74)
    return f'<div class="bordos" role="img" aria-label="{alt}">{s}{beira("b-moreno", 230, 300, mo)}{beira("b-futbol", 190, 300, fu)}{beira("b-pinza", 84, 124, pi)}{beira("b-lavadora", 260, 130, la)}{beira("b-pataca", 132, 130, pa)}{beira("b-bebe", 120, 130, be)}</div>'


# ====================== Miniaturas ======================
def mini():
    """O calcetín coas lentes de sol, en pequeno, que acompaña a ligazón da portada."""
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(16, 24.5, g(medio("raias", lentes(-52) + boca(1, -26, "sorriso", 1.7)), "curiosa"), .22), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a lavadora, e o calcetín saíndo coa maleta."""
    s = R(0, 0, 200, 259, '#a9d3e6') + R(0, 222, 200, 40, '#7fb4cc') + R(0, 218, 200, 6, '#d5ebf2')
    calc = medio('raias', cara_l('aberta'), tras=brazo_m(-26, -26, -58, -34, -62, -70))
    return s + G(108, 244, lavadora(cara_w('abertos', dx=3, dy=8), tambor()), .42) + G(116, 206, calc, .68) + G(176, 248, maleta(), .66)


def marcador():
    """O progreso: un calcetín que vai dando saltiños."""
    return f'<svg class="calcetinciño" viewBox="-14 -21 34 21" aria-hidden="true">{G(0, -8, medio("raias"), .122)}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Un calcetín de raias coral e crema, con lentes de sol e unha maleta amarela, sae dunha lavadora. Dentro queda outro calcetín igual, mirándoo', 'Un calcetín de rayas coral y crema, con gafas de sol y una maleta amarilla, sale de una lavadora. Dentro se queda otro calcetín igual, mirándolo'), (), (), ()),
    ('par', 1, ('Unha cómoda verde azulada, co caixón de arriba pechado. Polo bordo asoman dous puños de calcetín, os dous da mesma cor. Enriba hai unha maleta amarela', 'Una cómoda verde azulada, con el cajón de arriba cerrado. Por el borde asoman dos puños de calcetín, los dos del mismo color. Encima hay una maleta amarilla'),
     ('Eran dous calcetíns iguais. Ían xuntos a todas partes.', 'Eran dos calcetines iguales. Iban juntos a todas partes.'), ('Abre o caixón', 'Abre el cajón'),
     ('Levaban a vida enteira falando de pés.', 'Llevaban toda la vida hablando de pies.')),
    ('tambor', 2, ('Unha lavadora de fronte: os mandos parecen ollos e a porta redonda, unha boca. Dentro van a roupa e os dous calcetíns de raias; un deles leva unha maleta', 'Una lavadora de frente: los mandos parecen ojos y la puerta redonda, una boca. Dentro van la ropa y los dos calcetines de rayas; uno de ellos lleva una maleta'),
     ('Un día entraron os dous na lavadora.', 'Un día entraron los dos en la lavadora.'), ('Dálle voltas', 'Dale vueltas'),
     ('Entraron dous. Saíu un.', 'Entraron dos. Salió uno.')),
    ('tendal', 3, ('Un tendal á beira do mar con catro pinzas que esperan. Debaixo hai un cesto coa roupa mollada: unhas calzas, un xersei e un só calcetín de raias', 'Un tendedero a la orilla del mar con cuatro pinzas que esperan. Debajo hay un cesto con la ropa mojada: unas mallas, un jersey y un solo calcetín de rayas'),
     ('Ao tender, cada cousa tiña a súa pinza.', 'Al tender, cada cosa tenía su pinza.'), ('Tende a roupa', 'Tiende la ropa'),
     ('E unha pinza quedou sen calcetín.', 'Y una pinza se quedó sin calcetín.')),
    ('praia', 1, ('Unha duna á beira do mar. No medio da area hai unha porta redonda de lavadora, pechada, chea de auga e escuma', 'Una duna a la orilla del mar. En medio de la arena hay una puerta redonda de lavadora, cerrada, llena de agua y espuma'),
     ('Pero os calcetíns non se perden. Saen polo outro lado.', 'Pero los calcetines no se pierden. Salen por el otro lado.'), ('Abre a porta', 'Abre la puerta'),
     ('E marchan de vacacións.', 'Y se van de vacaciones.')),
    ('saudo', 3, ('Unha praia chea de calcetíns desparellados: un de fútbol deitado nunha toalla, un de bebé con gorra de capitán enriba dun castelo de area e un verde cun burato polo que se ve o mar', 'Una playa llena de calcetines desparejados: uno de fútbol tumbado en una toalla, uno de bebé con gorra de capitán encima de un castillo de arena y uno verde con un agujero por el que se ve el mar'),
     ('Na praia había calcetíns soltos de toda a costa.', 'En la playa había calcetines sueltos de toda la costa.'), ('Saúdaos', 'Salúdalos'),
     ('Ninguén botaba en falta os pés.', 'Nadie echaba de menos los pies.')),
    ('postal', 1, ('O calcetín que quedou na casa asoma do caixón e sostén unha postal cunha praia. A gaivota que a trouxo leva unha bolsa do correo e un calcetín nunha pata', 'El calcetín que se quedó en casa asoma del cajón y sostiene una postal con una playa. La gaviota que la trajo lleva una bolsa del correo y un calcetín en una pata'),
     ('Un día chegou unha postal ao caixón.', 'Un día llegó una postal al cajón.'), ('Dálle a volta', 'Dale la vuelta'),
     ('Dicía: «Aquí non cheira a pés. Bicos».', 'Decía: «Aquí no huele a pies. Besos».')),
    ('paseo', 3, ('As pernas da nena, de preto, pola beirarrúa. Leva sandalias e un calcetín distinto en cada pé: un de raias e outro de lunares', 'Las piernas de la niña, de cerca, por la acera. Lleva sandalias y un calcetín distinto en cada pie: uno de rayas y otro de lunares'),
     ('Na casa, a nena levaba un de raias e outro de lunares.', 'En casa, la niña llevaba uno de rayas y otro de lunares.'), ('Camiña', 'Camina'),
     ('Non tiñan nada de que falar.', 'No tenían nada de que hablar.')),
    ('volta', 2, ('A nena está sentada nun tallo cos pés espidos. A un lado, o calcetín viaxeiro, morenísimo e coa marca das lentes de sol; ao outro, a súa parella, coa boca aberta. Da lavadora sae area', 'La niña está sentada en un taburete con los pies descalzos. A un lado, el calcetín viajero, morenísimo y con la marca de las gafas de sol; al otro, su pareja, con la boca abierta. De la lavadora sale arena'),
     ('E un día volveu. Viña tan moreno que xa non eran iguais.', 'Y un día volvió. Venía tan moreno que ya no eran iguales.'), ('Cálzaos', 'Pónselos'),
     ('Por fin a nena soubo cal era o pé dereito: o moreno.', 'Por fin la niña supo cuál era el pie derecho: el moreno.')),
    ('pataca', 1, ('O caixón aberto pola mañá. Debaixo dun pano de raias hai dous vultos do mesmo tamaño. A maleta xa non está enriba da cómoda', 'El cajón abierto por la mañana. Debajo de un paño de rayas hay dos bultos del mismo tamaño. La maleta ya no está encima de la cómoda'),
     ('Pola mañá había dous vultos no caixón.', 'Por la mañana había dos bultos en el cajón.'), ('Destápaos', 'Destápalos'),
     ('Un era unha pataca. Ao outro calcetín tocáballe marchar de vacacións.', 'Uno era una patata. Al otro calcetín le tocaba irse de vacaciones.')),
    ('fin', 0, ('Unha páxina en branco co contorno dun calcetín, a trazos. Polos bordos asoman o calcetín moreno, o de fútbol, o de bebé, a pinza, a lavadora e a pataca', 'Una página en blanco con el contorno de un calcetín, a trazos. Por los bordes asoman el calcetín moreno, el de fútbol, el de bebé, la pinza, la lavadora y la patata'),
     ('O último calcetín non está aquí. Mirade no voso caixón. Onde estará de vacacións?', 'El último calcetín no está aquí. Mirad en vuestro cajón. ¿Dónde estará de vacaciones?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = {
    'saudo': (('O de fútbol por fin descansaba.', 'El de fútbol por fin descansaba.'), ('O de bebé era o que máis mandaba.', 'El de bebé era el que más mandaba.'), ('O do burato tiña vistas ao mar.', 'El del agujero tenía vistas al mar.')),
}


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    return s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')


CONTO = dict(
    titulo=('O calcetín que marchou de vacacións', 'El calcetín que se fue de vacaciones'),
    rotulo=('<span>O <b>calcetín</b></span> <span>que marchou</span> <span>de vacacións</span>', '<span>El <b>calcetín</b></span> <span>que se fue</span> <span>de vacaciones</span>'),
    subtitulo=('Un conto para ler xuntos. Mellor descalzos.', 'Un cuento para leer juntos. Mejor descalzos.'),
    meta=(('O calcetín que marchou de vacacións | Un conto para ler xuntos', 'O calcetín que marchou de vacacións, un conto ilustrado para ler xuntos, para nenas e nenos de 0 a 8 anos. Dous calcetíns iguais entran na lavadora e só sae un. O outro anda ao sol.'),
          ('El calcetín que se fue de vacaciones | Un cuento para leer juntos', 'El calcetín que se fue de vacaciones, un cuento ilustrado para leer juntos, para niñas y niños de 0 a 8 años. Dos calcetines iguales entran en la lavadora y solo sale uno. El otro anda al sol.')),
    compartir=('Portada do conto: un calcetín de raias con lentes de sol e unha maleta sae dunha lavadora', 'Portada del cuento: un calcetín de rayas con gafas de sol y una maleta sale de una lavadora'),
    cor='#a9d3e6',
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos={}, rematada={'saudo': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras)
