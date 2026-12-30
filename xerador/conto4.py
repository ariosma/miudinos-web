"""«O foguete que deitou os planetas»: os textos e as doce láminas. O reparto común e a maqueta están en libro.py.

O foguete é a lámpada da mesa de noite: debúxaos a mesma función, `foguete`. E os planetas son os do móbil que colga enriba
da cama: a orde, o tamaño e a cor están nun só sitio, PLANETAS, e de alí saen os grandes, os do móbil e os do final.
Orixe do foguete: onde pousan as patas. Orixe de cada planeta: o seu centro.
"""
import json
from pathlib import Path

from conto2 import de_noite
from conto3 import boca, elipse, ollos
from libro import *

_r = random.Random
_f = iter(range(1, 99999))  # ids propios, para non mover os dos outros contos; levan un «v» diante para que `noite` non os tome por cores
AZUL = (16, 36, 58)
PIX, PIX_E, PL_E = '#a9d2cd', '#7fb3b1', '#7f9d9f'
MORNA, MEL = '#ffdf94', '#fbd36b'
noite = lambda d, k=.5, fondo=AZUL: de_noite(d, k, fondo)
butt = ' style="stroke-linecap:butt"'


def corta(forma, dentro, extra=''):
    """Só se ve o que cae dentro da forma."""
    i = next(_f)
    return f'<clipPath id="v{i}">{forma}</clipPath><g clip-path="url(#v{i})"{extra}>{dentro}</g>'


def luz(x, y, r, c=MORNA, o=.5, cls='', medio=.45, vai=None):
    """Un resplandor que se esvae cara a fóra. vai: as cores polas que pasa antes de chegar ao azul da noite."""
    i, cores = next(_f), (c, *(vai or (c,)), '#33406e' if vai else c)
    paradas = zip(cores, (o, *([o * .42] if len(cores) == 3 else [o * .56, o * .24]), 0), (0, *([medio] if len(cores) == 3 else [medio * .8, medio * 1.35]), 1))
    s = f'<radialGradient id="v{i}">' + ''.join(f'<stop{f" offset={chr(34)}{round(q, 2)}{chr(34)}" if q else ""} stop-color="{k}" stop-opacity="{round(p, 3):g}"/>' for k, p, q in paradas) + '</radialGradient>'
    return s + C(n1(x), n1(y), n1(r), f'url(#v{i})', f' class="{cls}"' if cls else '')


LUME = ('#e8895a', '#8a5a80')  # o que hai entre o amarelo e a noite


# ====================== O ceo ======================
# Ascensión recta en horas, declinación en graos e brillo. O norte, arriba, e o leste, á esquerda, coma se ven de verdade.
CONSTELACIONS = {
    'orion': ((5.92, 7.4, .5), (5.24, -8.2, .1), (5.42, 6.3, 1.6), (5.53, -.3, 2.2), (5.6, -1.2, 1.7), (5.68, -1.9, 1.8), (5.8, -9.7, 2.1), (5.58, 9.9, 3.4), (5.59, -5.4, 3)),
    'carro': ((11.06, 61.8, 1.8), (11.03, 56.4, 2.4), (11.9, 53.7, 2.4), (12.26, 57, 3.3), (12.9, 56, 1.8), (13.4, 54.9, 2.2), (13.79, 49.3, 1.9)),
    'casiopea': ((.15, 59.2, 2.3), (.68, 56.5, 2.2), (.95, 60.7, 2.5), (1.43, 60.2, 2.7), (1.9, 63.7, 3.4)),
    'cisne': ((20.69, 45.3, 1.3), (20.37, 40.3, 2.2), (20.77, 34, 2.5), (19.75, 45.1, 2.9), (19.51, 28, 3.1), (19.94, 35.1, 3.9)),
    'leon': ((10.14, 12, 1.4), (10.12, 16.8, 3.5), (10.33, 19.8, 2), (10.28, 23.4, 3.4), (9.88, 26, 3.9), (9.76, 23.8, 3), (11.24, 20.5, 2.6), (11.24, 15.4, 3.3), (11.82, 14.6, 2.1)),
    'escorpion': ((16.49, -26.4, 1), (16.09, -19.8, 2.6), (16, -22.6, 2.3), (15.98, -26.1, 2.9), (16.35, -25.6, 2.9), (16.6, -28.2, 2.8), (16.84, -34.3, 2.3), (16.87, -38, 3), (16.91, -42.4, 3.6), (17.2, -43.2, 3.3), (17.62, -43, 1.9), (17.79, -40.1, 3), (17.71, -39, 2.4), (17.56, -37.1, 1.6)),
}


def constelacion(nome, x, y, e=9, rot=0):
    """As estrelas dunha constelación arredor dun punto, a e unidades por grao. Ninguén di que están aí."""
    pts = CONSTELACIONS[nome]
    a0, d0 = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    fora = []
    for a, d, m in pts:
        u, v = -(a - a0) * 15 * math.cos(math.radians(d)) * e, -(d - d0) * e
        fora.append((x + u * c - v * s, y + u * s + v * c, max(1.7, 4.6 - m * .8)))
    return fora


def ceo(cor, semente=1, n=280, libre=(), consts=(), via=.05, titilan=9, brillos=24, cores=('#dfe9f2', '#fbe3a0'), caixa=(-150, -60, 1350, 700), sen=()):
    """O fondo de cada lámina do espazo. libre: círculos (x, y, r) sen estrelas; via: canto se nota a Vía Láctea.
    sen: rectángulos (x0, y0, x1, y1) con letras, onde unha estrela parecería un punto ou un apóstrofo."""
    r = _r(semente)
    x0, y0, x1, y1 = caixa
    eixo = lambda x: 470 - .4 * (x - 200) + 46 * math.sin(x / 210 + semente)

    def onde():
        while True:
            x, y = r.randint(x0, x1), r.randint(y0, y1)
            # a metade delas, na Vía Láctea
            if via and r.random() < .42:
                y = round(eixo(x) + r.gauss(0, 74))
            if y0 < y < y1 and all(math.hypot(x - a, y - b) > c for a, b, c in libre):
                return x, y
    tapa = lambda x, y: any(a < x < c and b < y < d for a, b, c, d in sen)
    s = R(-1500, -1300, 4200, 2300, cor)
    for k in (1, .52) if via else ():
        lado = lambda q: [(x, eixo(x) + q * k * (118 + 34 * math.sin(x / 127 + q * 2 + k))) for x in range(-900, 2101, 100)]
        a, b = lado(-1), lado(1)[::-1]
        s += P(f'M{a[0][0]} {a[0][1]:.0f}' + ''.join(f'Q{x} {y:.0f} {(x + u) / 2:.0f} {(y + v) / 2:.0f}' for (x, y), (u, v) in zip(a + b, a[1:] + b + a[:1])) + 'Z', '#cfe0ef', f' opacity="{via}"')
    # os puntos van en tres trazos de liñas sen longo, para que pesen pouco
    for w, k, o in ((2, .64, .5), (3, .27, .72), (4.4, .09, .92)):
        s += liña(''.join(f'M{x} {y}h0' for x, y in [onde() for _ in range(int(n * k))] if not tapa(x, y)), cores[0], w, f' opacity="{o}"')
    s += ''.join(C(n1(x), n1(y), n1(q), cores[0]) for c in consts for x, y, q in constelacion(*c))
    fixas = [(*onde(), 5 + k * 5 % 6) for k in range(n // brillos)] if brillos else []
    s += P(''.join(re.search(r'd="([^"]+)"', astro(*q))[1] for q in fixas if not tapa(*q[:2])), cores[1], ' opacity=".85"') if fixas else ''
    moven = [(*onde(), 6 + k % 4, k) for k in range(titilan)]
    return s + ''.join(g(astro(x, y, q, cores[1]), 'titila', f' style="--k:{k}"') for x, y, q, k in moven if not tapa(x, y) and all(math.hypot(x - a, y - b) > 20 for a, b, _ in fixas))


# ====================== A lámpada ======================
CORPO_R, CORPO_Y = 76, -116
ARO_Y = CORPO_Y - CORPO_R - 8  # a altura do bordo da pantalla
PUNTA = ARO_Y - 164


def pantalla(acesa=True, w=196, h=158, top=34, plis=5):
    """A tea da lámpada, que é a punta do foguete, con flocos ao redor. Orixe: o centro do bordo."""
    d = f'M0 {-h - 4}C{n1(-top * .3)} {-h - 4} {-top / 2} {-h - 2} {-top / 2 - 1} {-h + 8}L{-w / 2 + 2} -14Q{-w / 2 - 6} 2 {-w / 2 + 8} 5Q0 24 {w / 2 - 8} 5Q{w / 2 + 6} 2 {w / 2 - 2} -14L{top / 2 + 1} {-h + 8}C{top / 2} {-h - 2} {n1(top * .3)} {-h - 4} 0 {-h - 4}Z'
    p = ''.join(f'M{n1(x * top * .42)} {-h + 4}L{n1(x * w * .49)} {n1(17 - 15 * x * x)}' for x in [-1 + 2 * k / plis for k in range(1, plis)])
    dentro = P(f'M5 {-h - 9}L{n1(w * .2)} 30H{w}V{-h - 9}Z', CORAL_E, ' opacity=".42"') + liña(p, CORAL_E, 3.2)
    dentro += P(f'M{-w / 2 - 9} -92Q0 -68 {w / 2 + 9} -92V40H{-w / 2 - 9}ZM{-w / 2 - 9} -52Q0 -30 {w / 2 + 9} -52V40H{-w / 2 - 9}Z', MEL, ' opacity=".2" class="tea-luz" fill-rule="nonzero"') if acesa else ''
    dentro += liña(f'M{-w / 2 - 6} -17Q0 6 {w / 2 + 6} -17', MOST, 10)
    flocos = ''.join(C(n1(x * (w / 2 - 10)), n1(22 - 15 * x * x), 6, NATA) for x in [-1 + k / 5 for k in range(11)])
    return flocos + P(d, CORAL) + corta(P(d, '#000'), dentro) + C(0, -h - 6, 9, MOST) + C(-2.6, -h - 9, 2.8, '#fff3cb')


def cadea(l=84, cls='cadea'):
    """A cadeíña coa súa bóla. conto4.js estíraa ao tirar dela. Orixe: por onde colga."""
    bola_c = C(0, 0, 12.5, CORAL) + C(-4, -4, 3.6, NATA, ' opacity=".75"')
    return f'<g class="{cls}" data-longo="{l}"><path class="elos" d="M0 4V{l - 2}" fill="none" stroke="{MOST}" stroke-width="5" stroke-linecap="round" stroke-dasharray="0 7"/><g class="boliña" style="transform:translateY({l + 9}px)">{bola_c}</g></g>'


def lume(w=36, h=128):
    """A luz que sae por debaixo."""
    f = lambda a, b, c: P(f'M{n1(-a)} 0C{n1(-a)} {n1(b * .5)} {n1(-a * .4)} {n1(b * .7)} 0 {n1(b)}C{n1(a * .4)} {n1(b * .7)} {n1(a)} {n1(b * .5)} {n1(a)} 0Z', c)
    return g(f(w, h, '#f4b34a') + f(w * .7, h * .74, MEL) + f(w * .4, h * .46, '#fff3cb'), 'lume')


def foguete(dentro='', voa=1, acesa=True, mans='', enriba='', fulgor=LUME, lado=1):
    """dentro: quen asoma polo ollo de boi (orixe: a cintura, no bordo de abaixo). mans: o que leva por fóra; enriba: o que vai na punta.
    voa: canto lume bota. fulgor: as cores que colle a súa luz antes de perderse. lado: de que lado colga a cadea."""
    r, cy = CORPO_R, CORPO_Y
    s = (luz(0, 4, 200, MORNA, .62 if fulgor else .34, 'luz-f', vai=fulgor) + G(0, -34, lume(h=128 * voa)) if voa else '')
    pata = lambda k: liña(f'M{k * 34} -52Q{k * 72} -44 {k * 76} -8', MAD_E, 14) + C(k * 76, -7, 10, MOST)
    s += pata(-1) + pata(1) + liña('M0-44V-12', '#94673a', 14) + C(0, -7, 10, MOST_E)
    b = C(0, cy, r, MAD)
    s += b + corta(b, P(f'M16 {cy - r}Q66 {cy} 22 {cy + r}H90V{cy - r}Z', MAD_E, ' opacity=".42"') + liña(f'M{-r - 4} {cy - 40}Q0 {cy - 26} {r + 4} {cy - 40}M{-r - 4} {cy + 42}Q0 {cy + 58} {r + 4} {cy + 42}M-66 {cy - 8}q10 3 16 1M52 {cy + 14}q10-2 18-6', MAD_E, 3.4))
    s += R(-20, cy - r - 14, 40, 24, MOST, 5) + R(4, cy - r - 14, 16, 24, MOST_E, 4)
    vidro = '#f9cf74' if dentro else '#2c4a5c'
    s += G(0, cy + 8, C(0, 0, 51, MOST_E) + C(0, 0, 48, MOST) + C(0, 0, 44, vidro) + ('' if dentro else P('M-30-14A34 34 0 0 1-6-33L4-30A40 40 0 0 0-26-6Z', '#fff', ' opacity=".28"')) + (corta(P('M-190-230H190V4H44A44 44 0 0 1-44 4H-190Z', '#000'), G(0, 44, dentro, .98)) if dentro else ''))
    return s + mans + G(lado * 72, ARO_Y, cadea()) + G(0, ARO_Y, pantalla(acesa)) + enriba


# ====================== A nena, en pixama ======================
def torso_p():
    return P('M-22 0V-42a22 17 0 0 1 44 0V0Z', PIX) + P('M-15-50h5V0h-5ZM-3-58h6V0h-6ZM10-50h5V0h-5Z', NATA, ' opacity=".55"') + P('M-13-57Q0-44 13-57L8-61H-8Z', NATA) + C(0, -36, 2.4, CORAL) + C(0, -22, 2.4, CORAL)


def nena_p(esq=(-40, -34, -44, -58), der=(38, -28, 34, -8), por_diante='', testa_='', **cara):
    """Medio corpo. testa_: o que leva na cabeza."""
    cara = dict(dict(boca='sorriso', dx=0), **cara)
    rot = cara.pop('rot', 0)
    return torso_p() + G(0, -80, cabeza(P1, 'mono', CAST, **cara) + testa_, rot=rot) + brazo(-18, -44, *esq, PIX, P1) + brazo(18, -44, *der, PIX, P1) + por_diante


def zapatilla_p():
    """As zapatillas de cadros do conto da peza, no seu tamaño. Orixe: centro da sola."""
    d = 'M-24-3C-26-12-24-17-22-19-8-15 6-16 16-9 24-7 26-4 24 0H-22Q-24 0-24-3Z'
    return P(d, '#5f8f93') + corta(P(d, '#000'), liña('M-14-22V2M-2-22V2M10-22V2M-26-10H28', '#3f6c73', 4) + liña('M-8-22V2M4-22V2M-26-5H28', MOST, 1.4)) + liña('M-23-19Q-12-14-1-17', NATA, 6) + C(6, -14, 5, CORAL) + liña('M-23 1H24', T, 3.4)


# ====================== A gaivota copiloto, con antifaz ======================
def antifaz(sube=0):
    """Coas pestanas bordadas. Orixe: centro da testa."""
    s = P('M-25-13C-14-19 10-22 23-15 29-9 27 3 19 5 11 7 8 1 0 1-10 1-18-1-26-3Z', TEAL) + liña('M-26-8h0', TEAL_E, 9) + liña('M3-7q7 6 15 1M6-3.5l-2 4M12-2.5v4.5M17-5l3 3.5', NATA, 2.3)
    return G(0, -2, s, rot=sube) if sube else s


def testa_d(aberto=0, crista=True):
    """A cabeza durmida. aberto: canto abre o peteiro ao roncar."""
    baixo = P('M13 3 46 4Q47 13 37 14L17 15Z', MOST_E)
    s = (G(0, 2, CRISTA, .82) if crista else '') + (f'<g transform="rotate({aberto} 14 6)">{baixo}</g>' if aberto else baixo) + C(0, 0, 26, NATA)
    return s + P('M14-11C32-13 50-9 54 1 55 7 52 11 49 9 46 5 34 6 13 6Z', MOST) + C(38, 6 if aberto else 9, 2.8, CORAL) + C(-3, 11, 6.5, CORAL, ' opacity=".5"') + antifaz()


PE_G = P('M-14 0Q-3-3 0-13L6-4 17 0Z', MOST)


def g_de_pe(cab=26):
    """Nunha pata. Orixe: o pé."""
    return liña('M0-44V-6', MOST, 7) + PE_G + liña('M18-44 28-30 14-26', MOST, 6) + G(4, 0, P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA) + P('M-134-88-98-84-104-68Z', T) + P('M-112-82C-66-96-10-94 24-70-4-50-58-50-112-82Z', PLUMA) + liña('M-70-74Q-36-66-8-70M-50-64q18 4 34 2', PL_E, 3) + G(56, -96, testa_d(), rot=cab))


def g_dobrada():
    """Coma unha toalla enriba dun pau. Orixe: o pau."""
    s = P('M-10 2C-12-22 34-24 40 0L44 86Q44 100 30 98 18 96 16 80L12 14Z', NATA) + P('M14-2C-6-20-34-14-38 6L-50 78-66 104-38 92C-24 70-10 40 14 20Z', NATA) + P('M-52 82-70 112-36 96Z', T)
    s += P('M-34 10C-34-14 4-22 26-8 42 4 40 44 36 76 34 92 14 92 10 76L4 26Z', NATA) + P('M-26 6C-30 30-42 56-54 74-26 74 0 50 8 16 4-4-18-8-26 6Z', PLUMA) + liña('M-34 58Q-14 44-6 20', PL_E, 3)
    return s + G(22, 92, testa_d(14), rot=84) + liña('M-30 60-34 96M-20 62-18 100', MOST, 6.5) + G(-34, 106, PE_G, rot=8) + G(-18, 110, PE_G, rot=-6)


def g_morcego():
    """Pendurada das patas. Orixe: por onde se colle."""
    s = liña('M-10 2V34M10 2V34', MOST, 7) + P('M-19 6Q-20-6-10-6T-1 6ZM1 6Q0-6 10-6T19 6Z', MOST) + P('M-12 26-6 6 6 6 14 26Z', T) + P('M0 22C34 24 42 62 36 104 32 132 16 146 0 146S-32 132-36 104C-42 62-34 24 0 22Z', NATA)
    s += P('M-6 26C-44 34-50 84-32 128-10 118 0 80-2 40Z', PLUMA) + P('M6 26C44 34 50 84 32 128 10 118 0 80 2 40Z', '#a9c2c1') + liña('M-28 54Q-32 84-24 108M28 54Q32 84 24 108', PL_E, 3)
    return s + G(0, 160, testa_d(12), rot=180, flip=True)


PE_ARRIBA = P('M-16-4Q-6-6 0 6L6-4 18-8 4-16Z', MOST)


def g_panza():
    """Panza arriba, coas patas tesas. Orixe: o centro do corpo."""
    s = P('M-60-6C-100 4-120 26-132 44-100 50-66 40-44 20Z', PLUMA) + P('M-132 44-104 52-106 32Z', T) + P('M-88 0C-70-34-20-46 26-38 58-32 70-10 60 10 44 34-20 38-60 24Z', NATA) + P('M-104 6-76-8-74 18Z', T)
    s += P('M20 14C6 44-24 66-52 72-46 44-30 20-6 8Z', PLUMA) + liña('M-2 22Q-14 42-32 54', PL_E, 3) + liña('M-24-34-30-76M-2-38 4-80', MOST, 7) + G(-30, -78, PE_ARRIBA, rot=-12) + G(4, -82, PE_ARRIBA, rot=14)
    return s + liña('M-28-28q8 5 16 1M4-30q8 4 15-1M-8-12q8 5 15 1', PLUMA, 3) + G(74, 6, testa_d(16), rot=52)


def g_bandeira():
    """Collida co peteiro, no vento, cara á esquerda. Orixe: a punta do peteiro."""
    s = liña('M-196-6-250-2M-190 6-244 16', MOST, 6.5) + P('M-244-8-272-14-262 0-274 8-246 6ZM-240 10-268 8-256 20-266 30-240 24Z', MOST) + P('M-86-12C-130-34-176-28-228-14L-226 4C-170 26-120 24-84 12Z', NATA) + P('M-228-18-252-10-226 6Z', T)
    s += P('M-104-14C-140-48-190-58-226-50-206-26-160-2-116 4Z', PLUMA) + P('M-226-50-246-52-216-36Z', T) + liña('M-124-14Q-160-30-190-38M-122-4Q-150-12-176-20', PL_E, 3)
    return s + G(-54, -2, testa_d(crista=False) + P('M-18-14-46-24-28-12-52-8-26-2-40 10-18 8Z', NATA))


def g_caida():
    """A mesma, cando para o vento. Orixe: a punta do peteiro."""
    s = liña('M-10 176-14 226M8 176 12 226', MOST, 6.5) + G(-14, 234, PE_G) + G(12, 234, PE_G) + P('M-20 78C-40 110-34 160-12 206L6 206C30 164 36 112 18 76Z', NATA) + P('M-12 200-2 224 10 202Z', T)
    return s + P('M-16 88C-46 116-46 160-28 194-8 170 0 130-2 96Z', PLUMA) + liña('M-28 120Q-32 144-26 168', PL_E, 3) + G(0, 54, testa_d(), rot=-90)


def g_gorro():
    """Durmida enriba da cabeza de alguén. Orixe: onde pousa o ventre."""
    s = P('M-64 8C-70-26-30-44 6-42 44-40 66-20 62 6 30 18-34 20-64 8Z', NATA) + P('M-88-6-58-14-60 8Z', T) + P('M-60-2C-44-30 0-36 26-20 10 6-30 14-60-2Z', PLUMA) + liña('M-38-8Q-14-14 4-16', PL_E, 3)
    return s + G(62, -14, testa_d(), rot=34)


def g_desperta():
    """A do final: os ollos coma pratos e o antifaz na testa. Orixe: o centro da cabeza."""
    s = G(0, 2, CRISTA, .82) + C(0, 0, 29, NATA) + P('M10 8 44 10Q45 18 35 19L15 19Z', MOST_E) + P('M10-6C28-8 48-4 52 6 53 12 50 15 47 13 44 9 32 10 9 10Z', MOST) + C(-12, 14, 6.5, CORAL, ' opacity=".5"')
    ollo = lambda x, r: C(x, -8, r, '#fff', f' stroke="{PLUMA}" stroke-width="2.5"')
    return s + ollo(-4, 14.5) + ollo(22, 13) + g(C(-2, -7, 4.2, T) + C(23, -7, 4.2, T), 'meniñas') + f'<g transform="translate(-4 -20) rotate(-14)">{antifaz()}</g>'


# ====================== Os planetas ======================
# Do máis preto do Sol ao máis afastado: raio no móbil, cor da súa luz
PLANETAS = {'mercurio': (7, '#d8d4cc'), 'venus': (11, '#fbe9b8'), 'terra': (12, '#9fcbe6'), 'marte': (9, '#f0905f'), 'xupiter': (26, '#f5ddb0'), 'saturno': (17, '#f5e0b4'), 'urano': (14, '#bfeae6'), 'neptuno': (13.5, '#7fabea')}
circ = lambda x, y, r: f'M{n1(x - r)} {n1(y)}a{n1(r)} {n1(r)} 0 1 0 {n1(2 * r)} 0a{n1(r)} {n1(r)} 0 1 0 {n1(-2 * r)} 0Z'
medra = lambda d, k: re.sub(r'-?[\d.]+', lambda m: n1(float(m[0]) * k), d)


def bola(r, base, dentro, sombra=.26):
    """Un planeta redondo, coa parte onde non lle dá o Sol."""
    return corta(C(0, 0, n1(r), '#000'), C(0, 0, n1(r), base) + dentro + P(circ(0, 0, r * 1.06) + circ(-r * .2, -r * .17, r * 1.04), '#0b1a2e', f' fill-rule="evenodd" opacity="{sombra}"'))


def banda(y0, y1, amp, longo, r, fase=0):
    """Unha banda ondulada que cruza un planeta de lado a lado. longo: medio longo da onda."""
    n = math.ceil((2 * r + 2 * longo) / longo)
    x0 = -r - fase * longo
    arriba = f'M{n1(x0)} {n1(y0)}q{n1(longo / 2)} {n1(-2 * amp)} {n1(longo)} 0' + f't{n1(longo)} 0' * (n - 1)
    return arriba + f'V{n1(y1)}q{n1(-longo / 2)} {n1(2 * amp)} {n1(-longo)} 0' + f't{n1(-longo)} 0' * (n - 1) + 'Z'


def cr(x, y, r, e='#8f8a82', l='#cdc8be', f='#9b968d'):
    return C(n1(x + r * .12), n1(y + r * .12), n1(r * 1.14), l) + C(n1(x), n1(y), n1(r), e) + C(n1(x + r * .16), n1(y + r * .18), n1(r * .8), f)


def mercurio(r, mini=False):
    k = r / 100
    pts = ((-58, -52, 17), (-20, -80, 10), (30, -66, 13), (68, -34, 9), (74, 18, 14), (52, 66, 19), (4, 84, 10), (-42, 70, 14), (-82, 12, 11), (-74, 44, 6), (-36, -34, 6), (14, -88, 5), (46, -92, 6), (30, 88, 6))
    if mini:
        return bola(r, '#b1aca3', ''.join(C(n1(x * k), n1(y * k), n1(q * k * 1.3), '#8f8a82') for x, y, q in pts[:8:2]))
    return bola(r, '#b1aca3', ''.join(cr(x * k, y * k, q * k) for x, y, q in pts))


def venus(r, mini=False):
    k = r / 100
    return bola(r, '#f6e3b4', ''.join(P(banda(a * k, b * k, 6 * k, 74 * k, r, f), c) for a, b, c, f in ((-74, -56, '#fbf0d0', 0), (-34, -12, '#efd59c', .4), (6, 26, '#fbf0d0', .8), (46, 70, '#efd59c', .2))))


def marte(r, mini=False):
    """Coas súas manchas escuras, o casquete de xeo e o monte Olimpo, o volcán máis grande que se coñece."""
    k = r / 100
    d = P(medra('M-110 34C-70 14-44 34-14 26 20 16 34 36 66 30 90 26 104 40 110 44V70C70 60 50 78 14 72-20 66-60 84-110 66Z', k), '#b1512f') + P(medra('M-104-34C-80-42-62-26-42-30-50-12-80-6-108-14Z', k), '#b1512f', ' opacity=".7"')
    d += P(medra('M-70-110C-50-66-34-76-8-72 20-70 40-60 62-96L40-120H-60Z', k), '#fbeee0')
    v = ((31, 24, '#bb5631'), (25, 19.5, '#dd8257'), (18, 13.5, '#e79a6f'), (7.5, 5.4, '#a94a2d'))
    return bola(r, '#cf6a42', d + ''.join(elipse(56 * k, -22 * k, a * k, b * k, c) for a, b, c in (v[1::2] if mini else v)) + ('' if mini else C(n1(-34 * k), n1(86 * k), n1(9 * k), '#a94a2d', ' opacity=".5"')))


def xupiter(r, mini=False, mancha=True):
    k = r / 100
    bs = ((-88, -74, '#c99468', 1.6, .1), (-62, -46, '#e6c69a', 1.4, .5), (-40, -18, '#c47e52', 2, .9), (-6, 10, '#f7ecd6', 1.4, .2), (20, 44, '#bf734a', 2, .6), (54, 66, '#e6c69a', 1.4, .3), (74, 90, '#c99468', 1.4, .8))
    mx, my = (46, 56) if mini else (30, 38)
    m = ''.join(elipse(mx * k, my * k, a * k, b * k, c) for a, b, c in ((27, 17, '#f3dcb6'), (22, 13, '#d2563c'), (12, 6, '#e77556'))) if mancha else ''
    return bola(r, '#efdcb8', ''.join(P(banda(a * k, b * k, amp * k, 27 * k, r, f), c) for a, b, c, amp, f in bs) + m, .22)


def saturno_b(r):
    k = r / 100
    return bola(r, '#edd3a0', ''.join(P(banda(a * k, b * k, 1.2 * k, 100 * k, r), c) for a, b, c in ((-80, -60, '#dcb87c'), (-44, -26, '#f7e9c8'), (-10, 4, '#dcb87c'), (28, 46, '#f7e9c8'), (62, 80, '#dcb87c'))))


AROS_S = ((1.36, '#b7a37c'), (1.46, '#e3cfa4'), (1.56, '#f4e6c6'), (1.66, '#cdb68a'), (1.76, '#f4e6c6'), (1.86, '#e3cfa4'), (2, '#d9e2dd'), (2.1, '#c0b28f'))
medio_aro = lambda rx, ry, diante: f'M{n1(-rx)} 0A{n1(rx)} {n1(ry)} 0 0 {0 if diante else 1} {n1(rx)} 0'


def saturno(r, mini=False, xiro=-18):
    """r: o raio do planeta, sen os aneis."""
    aros = lambda diante: ''.join(liña(medio_aro(r * q, r * q * .27, diante), c, n1(r * w), butt) for q, c, w in (((1.5, '#d9c79c', .2), (1.86, '#f4e6c6', .3)) if mini else tuple((q, c, .062) for q, c in AROS_S)))
    return f'<g transform="rotate({xiro})">{aros(False)}{saturno_b(r)}{aros(True)}</g>'


def urano(r, mini=False):
    """Pálido e case sen nubes."""
    k = r / 100
    return bola(r, '#acdedb', P(banda(-110 * k, -52 * k, 3 * k, 100 * k, r), '#c7ebe6') + P(banda(40 * k, 110 * k, 3 * k, 100 * k, r, .5), '#93cfcd'), .2)


def neptuno(r, mini=False):
    k = r / 100
    b = P(banda(-70 * k, -48 * k, 4 * k, 66 * k, r), '#5b8ed0') + P(banda(-14 * k, 8 * k, 4 * k, 66 * k, r, .5), '#335f9f') + P(banda(44 * k, 66 * k, 4 * k, 66 * k, r, .8), '#5b8ed0')
    if not mini:
        b += elipse(-26 * k, -54 * k, 17 * k, 8 * k, '#274a80') + liña(medra('M-76 24q16-8 40-2M20-62q20 6 40 2M44 24q14 5 30 1', k), '#dfeaf5', n1(4 * k))
    return bola(r, '#4274b8', b)


def terra_m(r, mini=True):
    """A Terra do móbil: mar, terra e unha nube."""
    k = r / 100
    d = P(medra('M-30-96C-10-70-46-56-40-30-34-6-4-14 2 10 6 36-24 40-16 70-60 60-104 10-100-40Z', k), ALGA) + P(medra('M40-60C70-66 96-30 98 0 70 6 66-20 46-22 34-34 30-52 40-60Z', k), ALGA) + liña(medra('M-20-50q30-14 60 0M-60 40q30 12 56 2', k), '#eef5f3', n1(11 * k))
    return bola(r, '#4d93b3', d)


DEBUXO = dict(mercurio=mercurio, venus=venus, terra=terra_m, marte=marte, xupiter=xupiter, saturno=saturno, urano=urano, neptuno=neptuno)


def cara_p(x=0, y=0, d=26, r=15, como='abertos', b='sorriso', dx=0, dy=0, k=1.2, yb=30, mx=48, mr=9, pel='#fff', mc=CORAL, mo=.5, tinta=T, cellas=None):
    """A cara dun planeta. cellas: canto se inclinan, se as leva."""
    s = ''.join(C(n1(x + q * mx), n1(y + yb * .62), mr, mc, f' opacity="{mo}"') for q in (-1, 1)) + ollos(x, y, d, r, como, dx, dy, pel, tinta) + boca(x + dx * .5, round(y + yb, 1), b, k, tinta)
    if cellas is not None:
        s += ''.join(liña(f'M{n1(x + q * (d - r * .8))} {n1(y - r * 1.55 - cellas)}L{n1(x + q * (d + r * .8))} {n1(y - r * 1.55 + cellas * .5)}', tinta, n1(max(3, r * .24))) for q in (-1, 1))
    return s


def caras(quen, *lista, fin=-1):
    """Varias caras para o mesmo; só se ve unha. fin: a do final, que é coa que nace a páxina."""
    fin %= len(lista)
    return f'<g data-caras="{quen}">' + ''.join(f'<g class="cara"{"" if i == fin else " style=" + chr(34) + "display:none" + chr(34)}>{c}</g>' for i, c in enumerate(lista)) + '</g>'


def gorro(c=CORAL, c2=NATA, e=1, rot=0, x=0, y=0):
    """Gorro de durmir. Orixe: o centro do bordo."""
    return G(x, y, gorro_durmir().replace(CORAL, '@').replace(NATA, c2).replace('@', c), e, rot=rot)


def zz(x, y, e=1, c=NATA, t=None):
    """Tres zetas que soben. t: canto tardan en saír despois do xesto."""
    return G(x, y, f'<g{"" if t is None else f" class={chr(34)}despois tarde{chr(34)} style={chr(34)}--t:{t}s{chr(34)}"}>' + ''.join(ruido(a, b, 'z', t, c, q, f'zz z{i}') for i, (a, b, t, q) in enumerate(((0, 0, 30, -8), (26, -34, 40, 6), (2, -76, 52, -6)), 1)) + '</g>', e)


def letras(nome, x, y, texto, t, cor, rot=0, borde='#0f2338'):
    """Un ruído escrito, que salta no momento."""
    return G(n1(x), n1(y), f'<g class="son" data-son="{nome}">' + ruido(0, 0, texto, t, cor).replace('<text ', f'<text paint-order="stroke" stroke="{borde}" stroke-width="{n1(t * .16)}" stroke-linejoin="round" ') + '</g>', rot=rot)


def actor(nome, poses, dentro, cls=''):
    """Alguén que se move. poses: (x, y, xiro, tamaño) en cada estado; nace na última e conto4.js lévao ás demais."""
    completa = [(*p, 0, 1)[:4] if len(p) == 2 else (*p, 1)[:4] for p in poses]
    x, y, r, e = completa[-1]
    datos = ';'.join(' '.join(f'{v:.3f}'.rstrip('0').rstrip('.') for v in p) for p in completa)
    return f'<g class="actor{" " + cls if cls else ""}" data-actor="{nome}" data-poses="{datos}" style="transform:translate({n1(x)}px,{n1(y)}px) rotate({n1(r)}deg) scale({e:g})">{dentro}</g>'


# ====================== O cuarto: a primeira páxina e a penúltima ======================
CAMA_X, MESA_X, MESA_Y, LAMP = 440, 618, 556, .72
FX0, FX1, FY0, FY1 = 708, 904, 150, 476  # o van da fiestra
MOBIL = (440, 166)
K_1 = .5  # canta noite hai na primeira páxina
FIOS = {'mercurio': (-132, 44), 'venus': (-106, 78), 'terra': (-76, 50), 'marte': (-49, 86), 'xupiter': (-2, 72), 'saturno': (58, 52), 'urano': (103, 84), 'neptuno': (135, 48)}


def mobil(luce=False):
    """O móbil: un aro de madeira e os oito planetas, na súa orde. luce: só o que brilla ás escuras."""
    x0, y0 = MOBIL
    s = ''
    if not luce:
        s += liña(f'M0-460V-44M0-44L-120-2M0-44L118-3M0-44L-26 13', NATA, 2, ' opacity=".55"') + f'<ellipse rx="134" ry="13" fill="none" stroke="{MAD_E}" stroke-width="8"/><ellipse rx="134" ry="13" fill="none" stroke="{MAD}" stroke-width="5" transform="translate(0 -1.500)"/>'.replace('.500', '.5')
        s += liña(''.join(f'M{dx} {n1(12 * math.sqrt(max(0, 1 - (dx / 136) ** 2)))}V{n1(dy - PLANETAS[p][0])}' for p, (dx, dy) in FIOS.items()), NATA, 1.8, ' opacity=".6"')
    for p, (dx, dy) in FIOS.items():
        r, c = PLANETAS[p]
        if luce:
            k = r / 100 * 1.12
            f = '#17323a' if p != 'neptuno' else '#0f2338'
            olliños = liña(medra('M-52-4q18 18 36 0M16-4q18 18 36 0', k), f, n1(max(1.2, 9 * k))) + (liña(medra('M-14 26q14 12 28 0', k), f, n1(max(1.1, 8 * k))) if r > 8 else '')
            s += g(luz(0, 0, r * 2.7, c, .5, medio=.4) + DEBUXO[p](r, True) + olliños, f'l-{p}', f' transform="translate({dx} {dy})"')
        else:
            s += g(DEBUXO[p](r, True), f'm-{p}', f' transform="translate({dx} {dy})"')
    return G(x0, y0, g(s, 'abanea-m'))


def adhesivos(luce=False):
    """As estrelas pegadas na parede. De día case non se ven."""
    r = _r(23)
    pts = [(r.randint(-120, 1330), r.randint(60, 440), 7 + k * 5 % 9) for k in range(60)]
    pts = [(x, y, q) for x, y, q in pts if not (FX0 - 80 < x < FX1 + 80 or 270 < x < 700 and y > 128)]
    if not luce:
        return P(''.join(estrela(x, y, q, x * 7 % 40) for x, y, q in pts), '#b9d6dc', ' opacity=".6"')
    return P(''.join(estrela(x, y, q * 1.5, x * 7 % 40) for x, y, q in pts), '#cdeba8', ' opacity=".08"') + P(''.join(estrela(x, y, q * .9, x * 7 % 40) for x, y, q in pts), '#d8efb8', ' opacity=".4"')


def colcha(aberta=False):
    """A colcha de anacos, vista desde os pés da cama. aberta: botada para un lado."""
    cx = CAMA_X
    q = lambda u, v: (cx + (u - .5) * (228 + 84 * v), 506 + 176 * v + 16 * (2 * u - 1) ** 2 * (1 - v) + 14 * (1 - (2 * u - 1) ** 2) * v)
    p = lambda u, v: '{} {}'.format(*map(n1, q(u, v)))
    lado = lambda us, v: ''.join(f'L{p(u, v)}' for u in us)
    us = [k / 8 for k in range(9)]
    contorno = 'M' + lado(us, 0)[1:] + lado(reversed(us), 1) + 'Z'
    if aberta:
        s = P(contorno, NATA) + liña(f'M{p(.1, .1)}L{p(.06, .96)}M{p(.5, .12)}L{p(.5, .97)}M{p(.86, .1)}L{p(.9, .96)}', '#e9dfc6', 4)
        return s + P(f'M{p(-.02, .52)}C{n1(cx - 60)} 560 {n1(cx - 10)} 640 {n1(cx + 40)} 600 {n1(cx + 90)} 566 {n1(cx + 130)} 600 {p(1.06, .72)}L{p(1.08, 1.06)}Q{cx} 716 {p(-.08, 1.06)}Z', SALVIA) + liña(f'M{p(.02, .7)}C{cx - 60} 604 {cx - 10} 672 {cx + 44} 634 {cx + 90} 612 {cx + 130} 640 {p(1.04, .86)}', '#9aa368', 5) + ''.join(C(x, y, 5, NATA) for x, y in ((cx - 100, 640), (cx - 40, 660), (cx + 20, 672), (cx + 76, 640), (cx + 120, 664), (cx - 80, 682), (cx + 60, 684)))
    s, cores = P(contorno, SALVIA), (SALVIA, MOST, NATA, AUGA, '#c3cb93', PIX)
    for i in range(6):
        for j in range(5):
            u0, u1, v0, v1 = i / 6, (i + 1) / 6, .12 + j * .176, .12 + (j + 1) * .176
            s += P(f'M{p(u0, v0)}L{p(u1, v0)}L{p(u1, v1)}L{p(u0, v1)}Z', cores[(i * 2 + j * 3 + i * j) % 6])
    s += liña(''.join(f'M{p(i / 6, .13)}L{p(i / 6, .98)}' for i in range(1, 6)) + ''.join('M' + lado(us, .12 + j * .176)[1:] for j in range(1, 5)), '#8d9660', 2, ' stroke-dasharray="6 5" opacity=".55"')
    return s + P('M' + lado(us, -.02)[1:] + lado(reversed(us), .13) + 'Z', NATA) + liña('M' + lado(us, .13)[1:], '#e9dfc6', 3)


def casas_fiestra(acesas=True):
    """Os tellados de Cee, por debaixo da fiestra."""
    s = ''
    for x, w, h, a in ((704, 52, 58, (0, 3, 4)), (752, 44, 84, (1, 2, 5)), (800, 56, 48, (0, 1, 3)), (850, 40, 72, (2, 3)), (886, 50, 56, (0, 1))):
        s += G(x + 6, FY1 + 6, E.edificio(w, h, '#2b4d63', 1 if h < 50 else 2 if h < 80 else 3, 2, False, a if acesas else (), 'punta' if h < 60 else 'plano', escuro='#1d3a50'))
    return s.replace('#8c4a3a', '#3b4a58').replace('#8d978f', '#365a70')


def cuarto(k, fora, halo=''):
    """A habitación, sen quen a habita. k: canta noite hai; fora: o que se ve pola fiestra; halo: a luz da lámpada na parede.
    Devolve o fondo e a mesa de noite. O que non cambia vai debuxado só na primeira páxina, #cuarto-4: a penúltima cóllea de alí."""
    y = 520
    s = R(-1500, -900, 4200, 1600, '#8fb7c4') + ''.join(R(x, -900, 62, 1500, '#98bfca') for x in range(-1480, 2700, 124)) + adhesivos()
    s += R(-1500, y - 22, 4200, 22, NATA) + R(-1500, y, 4200, 400, MAD) + R(-1500, y, 4200, 5, '#c08f4e') + liña(''.join(f'M{x} {y + 30 + (j % 4) * 42}h{90 + j % 3 * 40}' for j, x in enumerate(range(-520, 1700, 118))), '#c08f4e', 3, ' opacity=".55"')
    s += elipse(690, 640, 250, 46, AUGA) + elipse(690, 640, 214, 37, NATA) + elipse(690, 640, 178, 28.500, AUGA).replace('28.500', '28.5')
    # o andel, coas cousas dos outros contos
    s += G(118, 560, R(-128, -196, 256, 196, MAD, 8) + R(-116, -184, 232, 84, '#e4bd80', 4) + R(-116, -90, 232, 80, '#e4bd80', 4) + ''.join(R(x, -178 + d, w, 78 - d, c, 2) for x, w, d, c in ((-110, 15, 0, TEAL), (-93, 12, 8, MOST), (-79, 17, 3, CORAL), (-60, 11, 12, NATA), (-47, 15, 4, OLIVA)))
           + G(48, -100, caixa(84, 54, impresa=False, cara=''.join(P(estrela(a, b, q, 8), MEL) for a, b, q in ((-26, -30, 8), (-8, -16, 7), (24, -32, 8))))) + G(-54, -10, elipse(0, -26, 30, 26, CORAL) + liña('M-26-30q26 13 52 0', NATA, 5)) + G(52, -10, R(-30, -34, 27, 34, TEAL, 5) + P('M4 0 22-34 40 0Z', MOST, f' stroke="{MOST}" stroke-width="5" stroke-linejoin="round"'))) + G(118, 364, aneis(), 1.02)
    s += G(212, 280, cadro(NATA, 'barco', -4), 1.2) + G(30, 262, cadro('#dcebe8', 'casa', 5), 1.2)
    # a cadeira, coa roupa de todos os días
    s += G(1080, 640, liña('M-46-8V-206M46-8V-206', MAD_E, 11) + liña('M-46-150H46M-46-190H46', MAD, 11) + P('M-54-110H54V-94H-54Z', MAD) + liña('M-48-92V-4M48-92V-4', MAD, 11) + P('M-46-204Q0-222 46-204L60-128 40-120 38-150V-104H-38V-150L-40-120-60-128Z', TEAL) + liña('M-16-204q16 12 32 0', TEAL_E, 6) + P('M-40-112H12L18-34H-6L-14-92-20-34H-42Z', CORAL_E)) + G(1176, 652, par_botas(T, '#1f4048'), .8)
    s += G(1262, 640, cesto(), 1.15) + G(1000, 268, cadro(NATA, 'sol', 4), 1.2)
    # o cabeceiro
    cx = CAMA_X
    s += P(f'M{cx - 124} 620V404Q{cx - 124} 384 {cx - 104} 380 {cx} 326 {cx + 104} 380 {cx + 124} 384 {cx + 124} 404V620Z', MAD_E) + P(f'M{cx - 112} 620V410Q{cx - 112} 394 {cx - 94} 388 {cx} 340 {cx + 94} 388 {cx + 112} 394 {cx + 112} 410V620Z', MAD) + P(f'M{cx + 7} 366a15 15 0 1 0 9 24a12 12 0 0 1-9-24Z', '#94673a')
    s = (g(noite(s, k), '', ' id="cuarto-4"') if k == K_1 else '<use href="#cuarto-4"/>' + R(-1500, -900, 4200, 1900, '#10243a', 0, f' opacity="{round(1 - (1 - k) / (1 - K_1), 2)}"')) + halo
    # a fiestra
    w, h = FX1 - FX0, FY1 - FY0
    s += R(FX0 - 14, FY0 - 14, w + 28, h + 28, noite(PAREDE, k * .8), 12) + corta(R(FX0, FY0, w, h, '#000', 5), fora) + R(FX0 - 28, FY1 + 8, w + 56, 13, noite(NATA, k * .8), 6)
    cort = lambda m: P(f'M{m(FX0 - 30)} {FY0 - 28}H{m(FX0 + 26)}C{m(FX0 + 20)} {FY0 + 90} {m(FX0 + 6)} {FY0 + 150} {m(FX0 - 14)} {FY0 + 186}L{m(FX0 - 8)} {FY1 + 40}H{m(FX0 - 34)}Z', CORAL) + liña(f'M{m(FX0 - 14)} {FY0 - 22}Q{m(FX0 - 14)} {FY0 + 110} {m(FX0 - 22)} {FY0 + 180}M{m(FX0 + 8)} {FY0 - 22}Q{m(FX0 + 4)} {FY0 + 100} {m(FX0 - 14)} {FY0 + 176}M{m(FX0 - 21)} {FY0 + 206}V{FY1 + 32}', CORAL_E, 4) + liña(f'M{m(FX0 - 35)} {FY0 + 190}H{m(FX0 - 9)}', MOST, 9)
    s += noite(g(cort(lambda x: n1(x)), 'cortina-e') + g(cort(lambda x: n1(FX0 + FX1 - x)), 'cortina-d') + R(FX0 - 46, FY0 - 36, w + 92, 10, MAD, 5) + C(FX0 - 48, FY0 - 31, 8, MOST) + C(FX1 + 48, FY0 - 31, 8, MOST), k * .7)
    # a mesa de noite
    mesa_n = R(-48, 0, 96, 13, MAD, 4) + R(-42, 13, 84, 58, MAD_E, 3) + R(-34, 21, 68, 24, MAD, 3) + C(0, 33, 5, NATA) + R(-42, 71, 11, 26, MAD_E, 2) + R(31, 71, 11, 26, MAD_E, 2)
    return s, noite(G(MESA_X, MESA_Y, mesa_n), k * .6)


def almofada(k):
    cx = CAMA_X
    return noite(P(f'M{cx - 96} 440Q{cx - 104} 420 {cx - 84} 424 {cx} 410 {cx + 84} 424 {cx + 104} 420 {cx + 96} 440 {cx + 104} 500 {cx + 88} 518 {cx} 530 {cx - 88} 518 {cx - 104} 500 {cx - 96} 440Z', NATA) + liña(f'M{cx - 78} 446q10 6 14 16M{cx + 78} 446q-10 6-14 16', '#e9dfc6', 4), k)


ESPERTA = liña('M-1 13h12', T, 2.8) + liña('M-10-11q5-4 10-2M10-13q5-2 10 2', T, 2.6)  # cando non hai xeito de durmir


def l1(alt):
    k = K_1
    # un ceo no que ninguén apagou a luz
    f = R(FX0 - 4, FY0 - 4, 210, 340, '#123253')
    r = _r(5)
    f += liña(''.join(f'M{r.randint(FX0, FX1)} {r.randint(FY0, 410)}h0' for _ in range(80)), '#f3f0dd', 2.6, ' opacity=".9"') + P(''.join(re.search(r'd="([^"]+)"', astro(r.randint(FX0, FX1), r.randint(FY0, 396), 5 + q % 4))[1] for q in range(18)), '#fbe3a0')
    lampos = ((742, 184, 7, 'mercurio'), (800, 172, 10, 'venus'), (868, 190, 9, 'terra'), (884, 250, 8, 'marte'), (752, 252, 16, 'xupiter'), (824, 272, 12, 'saturno'), (736, 330, 10, 'urano'), (876, 340, 9, 'neptuno'))
    f += ''.join(luz(x, y, q * 4.4, PLANETAS[p][1], .8) + C(x, y, q, PLANETAS[p][1]) + C(x, y, n1(q * .55), '#fffdf2') for x, y, q, p in lampos)
    nena_f = nena_p((-44, -52, -50, -84), (36, -26, 26, -6), boca='aberta', dx=-3)
    f += casas_fiestra() + actor('voa-1', ((690, 540, 30, .56), (800, 452, 10, .56)), g(foguete(nena_f, enriba=G(2, PUNTA + 2, g_de_pe(), .72, flip=True)), 'flota'), 'voa-1')
    s, mesa = cuarto(k, f, luz(MESA_X, 430, 330, MORNA, .55, 'halo-l'))
    s += noite(mobil(), k * .6) + almofada(k * .5)
    s += g(G(CAMA_X - 4, 514, nena_p((-40, -22, -20, -8), (40, -22, 22, -8), testa_=G(5, 0, ESPERTA), boca='', dx=6), 1.52), 'antes nena-1') + g(G(CAMA_X - 78, 398, g_de_pe(), .56), 'antes gaivota-1')
    s += g(noite(colcha(), k * .5), 'antes') + g(noite(colcha(True), k * .5), 'despois')
    s += luz(MESA_X - 40, 470, 250, MORNA, .34, 'halo-l') + mesa
    s += g(noite(G(540, 684, zapatilla_p(), 1.15) + G(596, 692, zapatilla_p(), 1.15), k * .5), 'antes')
    asomada = G(0, CORPO_Y + 8, C(0, 0, 44, '#f9cf74') + corta(P('M-190-230H190V4H44A44 44 0 0 1-44 4H-190Z', '#000'), G(0, 44, nena_p((-40, -34, -44, -58), (38, -28, 34, -8), boca='aberta'), .98)))
    # o ronsel, desde a mesa ata a fiestra
    s += g(P('M616 552C592 668 716 690 752 566 764 520 776 488 784 452L812 456C804 498 792 540 776 580 730 700 600 690 616 552Z', MEL, ' opacity=".42"') + P('M618 560C606 650 706 668 748 570 766 524 778 490 789 454L805 457C796 494 782 534 766 574 722 676 612 660 618 560Z', '#fff3cb', ' opacity=".6"')
           + ''.join(astro(x, y, q, '#fff3cb') for x, y, q in ((600, 612, 9), (648, 672, 7), (716, 668, 10), (770, 610, 7), (728, 560, 6), (812, 532, 8))), 'despois ronsel')
    s += actor('lampada', ((MESA_X, MESA_Y, 0, LAMP),), g(luz(0, -70, 190, MORNA, .7, 'luz-pe') + f'<g transform="scale(-1 1)">{foguete(mans=g(asomada, "xa-dentro"))}</g>', 'treme'), 'lampada')
    s += ''.join(letras(q, x, y, 'clic', t, MORNA, a) for q, x, y, t, a in (('1', 520, 396, 42, -10), ('2', 706, 420, 50, 8), ('3', 528, 350, 62, -8)))
    return lamina(s, alt, (296, 128, 628, 572))


# ====================== De camiño ======================
def sol(x, y, r):
    """Un Sol enorme. Non ten cara: é o único que non dorme nunca."""
    s = luz(x, y, r * 2.5, '#ffc766', .95, medio=.5, vai=('#ef8f5a', '#8d5a86'))
    def coroa(n, a, b, q=0):
        pts = [((a if i % 2 else b * (1 + .03 * math.sin(i * 2.4))) * math.cos(math.pi * i / n + q), (a if i % 2 else b * (1 + .03 * math.sin(i * 2.4))) * math.sin(math.pi * i / n + q)) for i in range(2 * n)]
        m = [((u + s_) / 2, (v + t) / 2) for (u, v), (s_, t) in zip(pts, pts[1:] + pts[:1])]
        return f'M{n1(m[-1][0])} {n1(m[-1][1])}' + ''.join(f'Q{n1(u)} {n1(v)} {n1(c)} {n1(d)}' for (u, v), (c, d) in zip(pts, m)) + 'Z'
    s += G(x, y, g(P(coroa(22, r * .98, r * 1.24), '#f49a3c', ' opacity=".5"'), 'coroa') + g(P(coroa(17, r * .97, r * 1.13, .1), '#fbb54a'), 'coroa inversa'))
    d = C(0, 0, r, '#fbc65a') + C(n1(-r * .08), n1(-r * .06), n1(r * .86), '#fdd273') + C(n1(-r * .14), n1(-r * .1), n1(r * .62), '#ffdf92')
    q = _r(4)
    d += ''.join(elipse(q.uniform(-.9, .9) * r, q.uniform(-.9, .9) * r, q.uniform(.04, .1) * r, q.uniform(.02, .04) * r, c, f' opacity="{o}"') for c, o in (('#f5a93e', .5), ('#fff3cb', .5)) for _ in range(12))
    return s + G(x, y, corta(C(0, 0, r, '#000'), d))


def m_corredor(estado='corre'):
    """Mercurio, cos seus tenis. Orixe: o centro."""
    perna = lambda k: g(liña('M0 0L9 15-1 30', '#8f8a82', 7) + P('M-8 25H5C14 26 20 30 20 37H-8Z', CORAL) + liña('M-8 37H20', NATA, 3.4), f'perna pn{k}')
    s = G(-3, 20, perna(2)) + mercurio(27)
    s += G(3, 20, perna(1))
    brazo_m = lambda k: g(liña('M0 0L-12 9-5 19', '#9b968d', 6), f'brazo-m bm{k}')
    s += G(-20, 2, brazo_m(1))
    if estado == 'corre':
        return liña('M-44-14h-34M-48 2h-52M-42 18h-30', NATA, 3.6, ' opacity=".75" class="estela-m"') + s + G(4, -3, ollos(0, 0, 9, 7.4, 'abertos', 2, 0) + boca(1, 10, 'aberta', .72))
    return s + G(3, -2, ollos(0, 0, 9, 7, 'pechados') + boca(0, 9, 'sorriso', .72) + C(-15, 7, 4, CORAL, ' opacity=".5"') + C(15, 7, 4, CORAL, ' opacity=".5"'))


ORBITA = (404, 462, 366, 104, 8)  # centro, semieixes e inclinación


def na_orbita(a):
    x, y, rx, ry, q = ORBITA
    u, v, q = rx * math.cos(math.radians(a)), ry * math.sin(math.radians(a)), math.radians(q)
    return x + u * math.cos(q) - v * math.sin(q), y + u * math.sin(q) + v * math.cos(q)


def l2(alt):
    x, y, rx, ry, q = ORBITA
    s = ceo('#17355c', 2, 300, libre=((404, 462, 300),), consts=(('cisne', 800, 200, 6.5, -20),), via=.035)
    pista = lambda diante: f'<g transform="translate({x} {y}) rotate({q})">' + liña(medio_aro(rx, ry, diante), '#fff3cb', 2.6, f' stroke-dasharray="3 13" opacity="{.7 if diante else .3}"') + '</g>'
    corre = lambda k: f'<g class="corre-m {k}">{g(m_corredor(), "vira-m")}</g>'
    s += pista(False) + corre('tras') + sol(x, y, 232) + pista(True)
    # a nena bótalle as mans cando pasa
    collido = G(-86, -64, g(m_corredor('dorme'), 'arrola'), .94, rot=-58)
    nena_a = nena_p((-48, -44, -70, -46), (-6, -26, -62, -30), boca='aberta', dx=-6, rot=-5)
    nena_d = nena_p((-52, -34, -84, -38), (0, -20, -72, -28), collido, boca='sorriso', dx=-7, rot=-9)
    s += actor('foguete', ((812, 634, -4, .94),), g(foguete(g(nena_a, 'antes') + g(nena_d, 'despois'), enriba=G(57, -50, g_dobrada(), .65)), 'flota'))
    s += zz(682, 482, .6, t=.7) + corre('diante')
    s += ''.join(letras(k, a, b, 'fiu!', t, '#fff3cb', c) for k, a, b, t, c in (('1', 610, 300, 48, -10), ('2', 556, 590, 56, 8)))
    return lamina(s, alt, (290, 150, 620, 550)).replace('<svg ', f'<svg data-orbita="{" ".join(map(str, ORBITA))}" ', 1)


# ---------- 3. Venus ----------
def nube_manta(k):
    """Unha das tres mantas de nubes, co seu oco para a cara. k: 0 é a de fóra."""
    R_, n, c, e, p = ((218, 15, '#fff4d8', '#ecd6a4', 4), (192, 13, '#f8dfa9', '#e2bd76', 17), (168, 12, '#efc683', '#d39f52', 9))[k]
    pts = [(R_ * math.cos(math.radians(p + 360 * i / n)), R_ * math.sin(math.radians(p + 360 * i / n))) for i in range(n)]
    ra = R_ * math.sin(math.pi / n) * 1.12
    d = f'M{n1(pts[0][0])} {n1(pts[0][1])}' + ''.join(f'A{n1(ra)} {n1(ra)} 0 0 1 {n1(a)} {n1(b)}' for a, b in pts[1:] + pts[:1]) + 'Z'
    ox, oy = 104 - 9 * k, 74 - 7 * k
    oco = f'M{-ox} -4a{ox} {oy} 0 1 0 {2 * ox} 0a{ox} {oy} 0 1 0 {-2 * ox} 0Z'
    s = P(d + oco, c, ' fill-rule="evenodd"') + f'<ellipse cy="-4" rx="{ox + 5}" ry="{oy + 5}" fill="none" stroke="{e}" stroke-width="9"/><ellipse cy="-4" rx="{ox + 19}" ry="{oy + 19}" fill="none" stroke="{e}" stroke-width="3" stroke-dasharray="9 8" stroke-linecap="round"/>'
    # o acolchado: máis nubes
    q = _r(k + 3)
    rizos = ''
    for i in range(n):
        a = math.radians(p + 360 * (i + .5) / n)
        z = R_ * .84
        x, y = z * math.cos(a), z * math.sin(a)
        if (x / (ox + 34)) ** 2 + ((y + 4) / (oy + 34)) ** 2 > 1:
            rizos += f'M{n1(x - 17)} {n1(y + 5)}q0-13 13-13 4-10 14-6 11 0 9 12'
    return s + liña(rizos, e, 4)


def dobrada_n(k):
    """A mesma manta, xa dobrada."""
    c, e = (('#fff4d8', '#ecd6a4'), ('#f8dfa9', '#e2bd76'), ('#efc683', '#d39f52'))[k]
    return P('M-66 0C-76-2-78-20-66-24-64-34-48-36-42-30-34-40-18-40-12-32-2-42 16-40 20-31 28-39 44-37 48-29 60-32 70-24 66-15 76-10 72 0 62 0Z', c) + liña('M-64-11H62M-52-24q8-7 16 0M-6-25q8-7 16 0M34-23q8-6 15 0', e, 3.4)


VX, VY = 520, 440


def l3(alt):
    s = ceo('#143052', 3, libre=((VX, VY, 250),), consts=(('casiopea', 806, 226, 6.5, 20),))
    calor = ''.join(g(liña(f'M{x} {y}q-12-14 0-28t0-28', '#f3b27a', 6), 'cheira', f' style="--k:{i}"') for i, (x, y) in enumerate(((VX - 96, 184), (VX - 6, 170), (VX + 92, 186))))
    gota = lambda x, y, e, k: G(x, y, g(P('M0-15C8-5 11 0 11 6A11 11 0 0 1-11 6C-11 0-8-5 0-15Z', '#bfe3ea'), 'sua', f' style="--k:{k}"'), e)
    s += luz(VX, VY, 330, '#fbe3a8', .5, 'halo') + g(calor, 'ata2 calor')
    cs = [cara_p(y=-14, d=36, r=21, como='mareados', b='', mc='#e2502f', mo=.75, mr=17, mx=70, yb=36) + P('M-15 24h30v11q0 17-15 17T-15 35Z', '#e8705a') + liña('M-19 23Q0 31 19 23', T, 4) + liña('M0 33v12', '#c9503c', 3) + gota(-62, -48, 1, 0) + gota(70, -40, .8, 1),
          cara_p(y=-14, d=36, r=21, como='medio', b='ondas', pel='#f6e3b4', mc='#e2653f', mo=.65, mr=16, mx=70, yb=40, k=1.8) + gota(-62, -46, .9, 0),
          cara_p(y=-14, d=36, r=21, como='abertos', b='o', mc=CORAL, mo=.55, mr=14, mx=68, yb=40, k=1.5, dy=3),
          cara_p(y=-14, d=36, r=21, como='pechados', b='sorriso', mc=CORAL, mo=.42, mr=13, mx=68, yb=38, k=1.8)]
    s += G(VX, VY, g(g(venus(150) + g(C(0, 0, 150, '#0b1a2e'), 'baixa'), 'respira-p') + caras('venus', *cs), 'planeta'))
    s += ''.join(f'<g class="manta m{k}" data-manta="{k}" style="transform:translate({VX}px,{VY}px)">{nube_manta(k)}</g>' for k in (2, 1, 0))
    pila = ''.join(g(G(0, -k * 29, dobrada_n(k)), f'dobra d{k}') for k in (0, 1, 2))
    nena_v = nena_p((-46, -46, -62, -44), (-10, -36, -50, -48), boca='aberta', dx=-6)
    s += actor('foguete', ((818, 684, 3, .84),), g(foguete(nena_v, mans=G(-104, -72, pila, .94) + C(-54, -86, 7.4, P1), enriba=G(70, ARO_Y + 12, g_morcego(), .66)), 'flota'))
    s += zz(VX + 126, 292, .8, t=1.1)
    return lamina(s, alt, (290, 126, 620, 574)).replace('<svg ', f'<svg data-venus="{VX} {VY}" ', 1)


# ---------- 4. Marte ----------
AREA_M, AREA_E = '#dd8a5c', '#b9603a'
SABA = (536, 474, 232, 22)  # a beira da saba: centro, altura, medio ancho e canto cae polos lados


def beira_saba(x):
    cx, y, w, c = SABA
    return y + c * ((x - cx) / w) ** 2


def saba():
    cx, _, w, _ = SABA
    n, s = 12, ''
    for i in range(n):
        a, b = cx - w + 2 * w * i / n, cx - w + 2 * w * (i + 1) / n
        pts = [a + (b - a) * j / 4 for j in range(5)]
        s += f'<path class="raia-s" data-x="{n1(a)} {n1(b)}" fill="{(NATA, "#9fc8cc")[i % 2]}" d="M' + 'L'.join(f'{n1(x)} {n1(beira_saba(x))}' for x in pts) + f'V760H{n1(a)}Z"/>'
    xs = [cx - w + 2 * w * j / 24 for j in range(25)]
    return s + f'<path class="dobra-s" fill="none" stroke="#e6dcc0" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" d="M' + 'L'.join(f'{n1(x)} {n1(beira_saba(x) + 4)}' for x in xs) + '"/>'


def castelo():
    torre = lambda x, w, h: P(f'M{x - w / 2 - 3} 0L{x - w / 2} {-h}h{n1(w * .24)}v6h{n1(w * .14)}v-6h{n1(w * .24)}v6h{n1(w * .14)}v-6h{n1(w * .24)}L{x + w / 2 + 3} 0Z', AREA_M)
    s = P('M-58 6Q-44-14-20-12H30Q56-12 66 6Z', AREA_E) + torre(-22, 26, 40) + torre(26, 26, 34) + torre(2, 32, 58)
    return s + P('M-5 0v-13a7 7 0 0 1 14 0V0Z', AREA_E) + liña('M2-58v-24', MAD_E, 3) + P('M3-82l20 7-20 8Z', TEAL) + liña('M-30-22h6M20-18h7M-4-36h9', AREA_E, 3)


def caldeiro():
    return P('M-17-32H17L12 0H-12Z', TEAL) + elipse(0, -32, 17, 5, TEAL_E) + liña('M-16-32Q0-62 16-32', NATA, 3) + liña('M-15-20H15', MOST, 4)


def lua_m(r, cara_, buraco):
    """Fobos e Deimos: dúas patacas con cara."""
    k = r / 30
    s = P(medra('M-28-8C-26-26-8-32 8-28 26-26 34-10 30 6 28 22 12 30-6 27-24 26-32 10-28-8Z', k), '#a8968a') + P(medra('M14-26C30-22 36-6 30 8 26 24 8 30-8 27 14 20 22-4 14-26Z', k), '#8d7b70')
    return s + C(n1(buraco[0] * k), n1(buraco[1] * k), n1(buraco[2] * k), '#7d6c62') + cara_


def area_voa(x, y, n, semente, ancho=170, alto=230):
    r = _r(semente)
    s = ''
    for i in range(n):
        a = r.uniform(-ancho, ancho)
        s += f'<g style="--x:{n1(a)}px;--y:{n1(-r.uniform(.35, 1) * alto)}px;--n:{i % 5}">{C(n1(a * .7), n1(r.uniform(-8, 26)), r.choice((2.4, 3.2, 4.2, 5.4)), r.choice((AREA_M, AREA_E, "#eaa478")))}</g>'
    return G(x, y, s, cls='area-voa')


def l4(alt):
    mx, my, r = SABA[0], 372, 150
    s = ceo('#122a49', 4, libre=((mx, my, 226), (mx + 208, 250, 60)), consts=(('escorpion', 220, 300, 7, 0), ('leon', 1010, 330, 7, 0)))
    s += luz(mx, my, 300, '#f0905f', .5, 'halo')
    # a cama: un cabeceiro de latón, coas dúas lúas de remate
    tubo = lambda d, w=11: liña(d, MOST_E, w) + liña(d, MOST, w - 5)
    b = tubo('M352 720V268M768 720V268') + tubo('M352 330C420 196 700 196 768 330') + tubo('M352 440H768', 8) + ''.join(tubo(f'M{x} 440V{y}', 7) for x, y in ((404, 268), (456, 244), (664, 244), (716, 268)))
    lua_e = caras('fobos', G(2, 0, ollos(0, -2, 10, 6.4, 'abertos', 1.5, 1) + boca(0, 10, 'recta', .8)), G(2, 0, ollos(0, -2, 10, 6.4, 'forza') + boca(0, 9, 'O', .9)), G(2, 0, ollos(0, -2, 10, 6.4, 'pechados') + boca(0, 9, 'sorriso', .8)))
    lua_d = caras('deimos', ollos(0, -2, 7.5, 5, 'abertos', -1.2, 1) + boca(0, 8, 'recta', .6), ollos(0, -2, 7.5, 5, 'forza') + boca(0, 7, 'O', .7), ollos(0, -2, 7.5, 5, 'pechados') + boca(0, 7, 'sorriso', .65))
    b += G(352, 244, g(lua_m(33, lua_e, (-14, -16, 8)), 'espirra-e')) + G(768, 250, g(lua_m(24, lua_d, (14, 12, 5)), 'espirra-d'))
    b += P('M372 470C360 430 384 414 416 420 500 404 620 404 704 420 736 414 760 430 748 470 762 540 742 560 704 556H416C378 560 358 540 372 470Z', NATA) + liña('M394 434q14 6 18 20M726 434q-14 6-18 20', '#e6dcc0', 5)
    s += G(mx - 560, 0, b)
    cm = [cara_p(y=-6, d=34, r=19, como='abertos', b='ondas', dy=8, mc='#f3a07c', mo=.6, mr=13, mx=72, yb=38, k=1.8, cellas=6), cara_p(y=-6, d=34, r=19, como='forza', b='ondas', mc='#f3a07c', mo=.6, mr=13, mx=72, yb=38, k=1.8), cara_p(y=-6, d=34, r=19, como='pechados', b='sorriso', mc='#f3a07c', mo=.6, mr=13, mx=72, yb=36, k=1.8)]
    s += G(mx, my, g(g(marte(r) + g(C(0, 0, r, '#0b1a2e'), 'baixa'), 'respira-p') + caras('marte', *cm), 'planeta'))
    monte = lambda x, w, h: P(f'M{x - w} {n1(beira_saba(x - w) + 6)}Q{n1(x - w * .4)} {n1(beira_saba(x) - h)} {x} {n1(beira_saba(x) - h)}T{x + w} {n1(beira_saba(x + w) + 6)}Z', AREA_M) + P(f'M{n1(x - w * .1)} {n1(beira_saba(x) + 8)}Q{n1(x + w * .3)} {n1(beira_saba(x) - h * .9)} {x + w} {n1(beira_saba(x + w) + 6)}Z', AREA_E, ' opacity=".5"')
    graos = _r(8)
    onde = lambda: (graos.randint(mx - 222, mx + 222), round(500 + 200 * graos.random() ** 1.7))
    sucia = ''.join(elipse(x, y, a, a * .34, AREA_M, ' opacity=".8"') for x, y, a in ((mx - 170, 524, 40), (mx - 60, 540, 52), (mx + 66, 522, 44), (mx + 176, 540, 36), (mx - 120, 590, 24), (mx + 20, 604, 30), (mx + 130, 616, 22)))
    sucia += liña(''.join('M{} {}h0'.format(*onde()) for _ in range(120)), AREA_E, 5) + liña(''.join('M{} {}h0'.format(*onde()) for _ in range(80)), AREA_M, 6.5)
    s += saba() + g(sucia, 'ata3') + g(monte(mx - 148, 76, 44), 'ata2') + g(monte(mx, 96, 26), 'ata3') + g(monte(mx + 140, 82, 36), 'ata2')
    s += g(G(mx - 560, 0, G(694, 462, castelo(), 1.12) + G(420, 454, caldeiro(), 1.05, rot=-10) + G(486, 506, liña('M0 0-16-34', MAD_E, 6) + P('M-6-2 10-6Q16 12 8 22-4 20-6-2Z', CORAL), rot=64) + G(596, 500, P(estrela(0, 0, 15, 12), CORAL, f' stroke="{CORAL}" stroke-width="7" stroke-linejoin="round"') + C(-3, -1, 2, CORAL_E) + C(3, 2, 2, CORAL_E))), 'ata1')
    s += area_voa(mx, 480, 46, 5)
    # o foguete, e a gaivota, que tomaba o sol
    s += actor('foguete', ((838, 568, 5, .64),), g(foguete(nena_p((-46, -40, -62, -44), (34, -50, 40, -80), boca='aberta', dx=-6), voa=.62), 'flota'))
    s += G(-28, 0, G(842, 690, P('M-104-6H72L92 10H-92Z', NATA) + P('M-84-6h22l-6 16h-24ZM-40-6h22l-2 16h-23ZM4-6h22l2 16H4ZM46-6h22l12 16H54Z', CORAL)) + G(838, 664, g_panza(), .66))
    s += g(G(-28, 0, P('M752 700C770 664 790 640 826 636 862 634 880 660 892 700Z', AREA_M) + P('M822 700C850 684 858 652 846 638 870 646 884 670 892 700Z', AREA_E, ' opacity=".5"') + liña('M790 672h0M812 656h0M830 680h0M856 676h0M804 688h0', AREA_E, 5) + G(818, 640, liña('M0 0v-30', MAD_E, 3) + P('M1-30l18 6-18 7Z', MOST), rot=-8)), 'despois monton-a')
    s += zz(676, 250, .8, t=1.5) + ''.join(letras(k, a, b, 'achís', t, '#fff3cb', c) for k, a, b, t, c in (('1', 350, 200, 38, -8), ('2', 740, 204, 32, 8), ('3', 364, 200, 44, -6)))
    return lamina(s, alt, (290, 150, 620, 550)).replace('<svg ', f'<svg data-saba="{" ".join(map(str, SABA))}" ', 1)


# ---------- 5. Xúpiter ----------
def l5(alt):
    cx, cy, r, tx, ty = 600, 716, 584, 600, 548
    s = ceo('#102544', 5, 260, libre=((cx, cy, r + 8),), sen=((715, 110, 790, 235),))
    # as catro lúas grandes, na súa orde: Ío, Europa, Ganimedes e Calisto
    s += ''.join(G(x, y, bola(q, c, C(n1(q * .3), n1(-q * .2), n1(q * .3), e)) + liña(medra('M-52 2q18 18 36 0M16 2q18 18 36 0', q / 100), T, n1(q * .12))) for x, y, q, c, e in ((206, 226, 13, '#ecd07a', '#d98f3a'), (136, 262, 11, '#efe6d2', '#d8c2a0'), (62, 300, 17, '#b3a493', '#94846f'), (-26, 346, 16, '#7f756c', '#a39a90')))
    s += luz(cx, cy, r * 1.26, '#f5ddb0', .75, 'halo', medio=.86, vai=('#d99a78',))

    def franxa_x(y0, y1, c, amp=5, fase=0):
        """As bandas afástanse para deixarlle sitio á tormenta."""
        aparta = lambda x, y: y + math.copysign(1, y - ty) * 62 * math.exp(-((x - tx) / 190) ** 2 - ((y - ty) / 96) ** 2)
        f = lambda y, d: [(x, aparta(x, y) + amp * math.sin(x / 57 + fase + d)) for x in range(-20, 1241, 42)]
        return P('M' + 'L'.join(f'{x} {y:.0f}' for x, y in f(y0, 0)) + 'L' + 'L'.join(f'{x} {y:.0f}' for x, y in reversed(f(y1, 1.4))) + 'Z', c)
    b = R(-20, 100, 1240, 700, '#efdcb8') + franxa_x(100, 176, '#d9ab7c', 4) + franxa_x(204, 232, '#e6c69a', 5, 1) + franxa_x(250, 318, '#f7ecd6', 6, 2) + franxa_x(330, 344, '#d9ab7c', 5, .4) + franxa_x(372, 446, '#c47e52', 9, .8) + franxa_x(396, 414, '#d6966a', 7, 1.4) + franxa_x(466, 500, '#f7ecd6', 6, 2.4) + franxa_x(520, 580, '#e6c69a', 6, 1) + franxa_x(604, 676, '#bf734a', 9, 2) + franxa_x(630, 646, '#d6966a', 7, .2)
    b += liña('M90 408q30-26 62 0t62 0M240 430q26-20 50 0M900 420q30-24 62 0t62 0M160 640q28-22 56 0t56 0M860 652q30-24 60 0t60 0M330 640q20-16 40 0', '#efdcb8', 5, ' opacity=".6"') + ''.join(elipse(x, y, a, a * .55, '#f7ecd6') for x, y, a in ((214, 590, 17), (264, 596, 12), (966, 590, 15), (1010, 598, 11), (378, 696, 14)))
    s += corta(C(cx, cy, r, '#000'), b + P(circ(cx, cy, r * 1.06) + circ(cx - 50, cy - 46, r * 1.02), '#0b1a2e', ' fill-rule="evenodd" opacity=".2"') + g(R(-20, 100, 1240, 700, '#0b1a2e'), 'baixa'))
    # a cara, alá arriba
    cs = [cara_p(600, 268, 92, 37, 'abertos', 'ondas', dx=0, dy=13, k=3.4, yb=82, mx=186, mr=30, mo=.42, cellas=11), cara_p(600, 268, 92, 37, 'medio', 'recta', dy=10, k=3.2, yb=80, mx=186, mr=30, mo=.42, pel='#f0debb'), cara_p(600, 268, 92, 37, 'pechados', 'sorriso', k=3.6, yb=74, mx=186, mr=30, mo=.42)]
    s += caras('xupiter', *cs)
    # a tormenta: un remuíño que se pode fregar
    def espiral(w0, w1, fase):
        q = [((w0 + (w1 - w0) * t / 28) * math.cos(t * .46 + fase), (w0 + (w1 - w0) * t / 28) * math.sin(t * .46 + fase)) for t in range(29)]
        return f'M{n1(q[0][0])} {n1(q[0][1])}' + ''.join(f'Q{n1(a)} {n1(b)} {n1((a + c) / 2)} {n1((b + d) / 2)}' for (a, b), (c, d) in zip(q[1:], q[2:]))
    rem = C(0, 0, 178, '#f3dcb6') + C(0, 0, 156, '#cf5a3c') + g(liña(espiral(150, 30, 0), '#e77556', 17) + liña(espiral(150, 30, math.pi), '#e98a6a', 12) + liña(espiral(140, 60, 1.6), '#b3452b', 7), 'xira-t') + C(0, 0, 84, '#cf5a3c')
    k_t = dict(mc='#8e2f1c', mo=.4, mx=78, mr=12, yb=34)
    ct = [cara_p(0, -8, 38, 21, 'abertos', '', cellas=-11, **k_t) + boca(0, 28, 'dentes', 2), cara_p(0, -8, 38, 21, 'medio', '', pel='#cf5a3c', **k_t) + boca(0, 28, 'recta', 2.2), cara_p(0, -12, 38, 21, 'forza', '', **k_t) + elipse(0, 24, 18, 21, '#7c2414') + elipse(0, 35, 11, 8, '#e8836a'), cara_p(0, -8, 38, 21, 'pechados', 'sorriso', k=2, **k_t)]
    s += G(tx, ty, g(f'<g transform="scale(1 .6)">{rem}</g>' + caras('tormenta', *ct), 'tormenta'))
    # o foguete, pequeno coma unha mosca, e a gaivota atada coma un globo
    s += actor('foguete', ((786, 306, 6, .36),), g(foguete(nena_p((-46, -56, -56, -86), (34, -26, 26, -6), boca='o', dx=-4), fulgor=None), 'flota'))
    s += g(liña('M813 300C834 276 824 250 846 230', NATA, 2) + G(850, 194, g_panza(), .4, rot=8), 'globo-g')
    s += zz(736, 218, .72, t=1.9) + zz(716, 470, .62, '#fff3cb', t=1.4)
    return lamina(s, alt, (290, 136, 620, 564)).replace('<svg ', f'<svg data-tormenta="{tx} {ty}" ', 1)


# ---------- 6. Saturno ----------
SX, SY, SR, XIRO_S = 470, 408, 108, -17
FOG_S = (806, 664, .96)
AROS_N, QUEDAN = 15, 4
COR_ARO = ('#e3cfa4', '#cfe0e4', '#f4e6c6', '#b9a57c', '#dfe9ea', '#d9b98a', '#f7efda', '#9fb9c2')


def pose_aro(i):
    """Onde leva cada aro Saturno e onde queda na punta do foguete: x, y, xiro e semieixes."""
    x, y, e = FOG_S
    q = SR * (1.36 + i * .077)
    j = AROS_N - 1 - i
    d = 14 + 9.6 * j  # canto sobe pola pantalla
    ancho = (98 - 81 * d / 158 / e) * e + 6
    return (SX, SY, XIRO_S, q, q * .27), (x + (j % 3 - 1) * 1.6, y + ARO_Y * e - d, (j * 5 % 7 - 3) * .9, ancho, ancho * .16)


def l6(alt):
    s = ceo('#0e2140', 6, 340, libre=((SX, SY, 130),), consts=(('carro', 1050, 236, 8, -14),))
    s += luz(SX, SY, 300, '#f5e0b4', .55, 'halo', vai=('#c98f78',))
    tras, diante = '', ''
    for i in range(AROS_N):
        a, b = pose_aro(i)
        x, y, r, rx, ry = a if i < QUEDAN else b
        datos = f'class="aro" stroke="{COR_ARO[i % 8]}" style="transform:translate({n1(x)}px,{n1(y)}px) rotate({n1(r)}deg)"'
        tras += f'<path {datos} d="{medio_aro(rx, ry, False)}"/>'
        diante += f'<path data-a="{" ".join(map(n1, a))}" data-b="{" ".join(map(n1, b))}" {datos} d="{medio_aro(rx, ry, True)}"/>'
    cs = [cara_p(y=-30, d=30, r=17, como='medio', b='recta', pel='#e9cd98', mo=.45, mr=11, mx=60, yb=30, k=1.6, cellas=3, dy=2), cara_p(y=-30, d=30, r=17, como='abertos', b='o', mo=.45, mr=11, mx=60, yb=30, k=1.4, dx=7, dy=2), cara_p(y=-30, d=30, r=17, como='pechados', b='sorriso', mo=.45, mr=11, mx=60, yb=28, k=1.7)]
    s += g(tras, 'aros-t', ' fill="none" stroke-width="6.6"')
    s += G(SX, SY, g(g(saturno_b(SR) + g(C(0, 0, SR, '#0b1a2e'), 'baixa') + caras('saturno', *cs), 'respira-p'), '', f' transform="rotate({XIRO_S})"'))
    # a gaivota fai o pino co peteiro, na punta do foguete
    x, y, e = FOG_S
    s += actor('foguete', ((x, y, 0, e),), foguete(nena_p((-44, -56, -46, -92), (44, -56, 46, -92), boca='aberta', dx=-3), voa=.9, enriba=G(0, PUNTA - 12, g(G(0, 0, g_caida(), .56, rot=180), 'pino'))))
    s += g(diante, 'aros-d', ' fill="none" stroke-width="6.6"')
    s += zz(SX + 84, 262, .8, t=2.4) + ''.join(letras(k, a, b, 'tin', t, '#fff3cb', c) for k, a, b, t, c in (('1', 700, 330, 38, -10), ('2', 876, 372, 34, 9), ('3', 716, 268, 46, -6)))
    return lamina(s, alt, (290, 146, 620, 554))


# ---------- 7. Urano ----------
def l7(alt):
    x, y, r = 508, 424, 142
    s = ceo('#0b1b37', 7, 300, libre=((x, y, 190),), consts=(('casiopea', 1080, 250, 6, 0),), titilan=7)
    s += luz(x, y, 300, '#bfeae6', .4, 'halo')
    # os aneis de pé: finos e escuros, coma os de verdade
    aro_u = lambda diante: ''.join(liña(f'M0 {-b}A{a} {b} 0 0 {1 if diante else 0} 0 {b}', c, w, butt + f' opacity="{o}"') for a, b, c, w, o in ((40, 206, '#8fb3bd', 2.4, .8), (45, 218, '#8fb3bd', 2.4, .8), (50, 229, '#a9cbd0', 2.8, .85), (57, 244, '#dcebe8', 4.6, .95)))
    # o colchón e a almofada
    c = P('M318 574Q306 574 306 590V606Q306 624 324 624H792Q810 624 810 606V590Q810 574 798 574Z', '#e9e4d6') + liña(''.join(f'M{a} 577V621' for a in range(336, 800, 29)), '#8fb3c4', 6) + liña('M312 624H804', '#b9b4a4', 5)
    c += G(396, 556, P('M-96 14C-112-6-108-46-88-58-40-70 40-68 84-54 104-40 104 0 90 16 40 28-46 28-96 14Z', NATA) + liña('M-82-44q12 6 14 18M76-42q-12 6-14 18', '#dcd6c4', 4), rot=-5)
    s += noite(c, .16)
    s += f'<g transform="translate({x} {y}) rotate(7)">{aro_u(False)}</g>'
    cs = [cara_p(como='medio', b='sorriso', pel='#b9e3df', d=32, r=18, mx=64, mr=12, yb=36, k=1.8, mo=.34, dy=2, dx=3), cara_p(como='pechados', b='sorriso', d=32, r=18, mx=64, mr=12, yb=36, k=1.8, mo=.34)]
    s += G(x, y, g(urano(r) + g(C(0, 0, r, '#0b1a2e'), 'baixa') + f'<g transform="translate(-22 6) rotate(-83)">{caras("urano", *cs)}</g>' + G(-128, 6, gorro('#5c6fa8', '#d9e6ef', 1.12), flip=True, rot=-83), 'respira-p'))
    s += f'<g transform="translate({x} {y}) rotate(7)">{aro_u(True)}</g>'
    # a manta: conto4.js súbea co dedo
    dm = 'M556 268C640 236 742 306 768 430 780 490 796 540 800 580H470C452 556 470 520 500 486 540 440 546 400 540 356 534 318 534 286 556 268Z'
    m = P(dm, '#4a5590') + corta(P(dm, '#000'), P('M556 262C644 226 752 300 778 430L744 440C722 340 656 276 578 292 558 312 560 340 566 372 572 420 556 462 520 506 496 536 486 556 492 584H452L440 560C452 530 470 510 494 480 530 438 540 400 532 356 526 314 530 280 556 262Z', '#d9e6ef')
            + ''.join(P(estrela(a, b, q, a % 40), '#a9b6dd', ' opacity=".55"') for a, b, q in ((640, 350, 10), (700, 420, 12), (610, 440, 11), (660, 510, 12), (740, 510, 10), (570, 540, 10), (690, 340, 7), (600, 510, 7), (724, 560, 9), (640, 566, 8))) + liña('M640 306C700 330 736 390 744 452M600 560C640 540 700 540 780 556', '#3d477c', 5))
    s += f'<g class="manta-u">{m}</g>'
    # o foguete, tamén deitado; e a gaivota, tesa coma unha táboa
    nena_u = lambda o: nena_p((-34, -30, -10, -18), (36, -30, 16, -16), ollos=o, dx=-1)
    s += actor('foguete', ((906, 240, -86, .62),), g(foguete(g(nena_u('abertos'), 'antes') + g(nena_u('pechados'), 'despois'), voa=.34, enriba=G(100, ARO_Y + 6, g_caida(), .76)), 'flota'))
    s += zz(408, 250, .8, '#dfe9f2', t=2.6)
    return lamina(s, alt, (290, 148, 620, 552))


# ---------- 8. Neptuno ----------
def l8(alt):
    x, y, r = 710, 398, 88
    s = ceo('#07132c', 8, 150, libre=((x, y, 130),), via=0, titilan=0, brillos=0)
    s += f'<g class="lonxe-n" style="transform-origin:{x}px {y}px">' + luz(x, y, 220, '#6f9fe6', .55, 'halo-n')
    k_n = dict(d=25, r=15, mx=52, mr=9, yb=28, mc='#f0a0b8', mo=.5)
    cs = [cara_p(como='pratos', b='o', dx=-5, dy=2, k=1, cellas=6, tinta='#0f2338', **k_n), cara_p(como='pechados', b='sorriso', k=1.5, tinta='#0f2338', **k_n)]
    s += G(x, y, g(neptuno(r) + caras('neptuno', *cs), 'respira-p')) + '</g>'
    # o vento máis forte do sistema solar
    liñas = ('M1240 262C1060 236 960 300 800 272S560 214 380 262 120 300-60 262', 'M1240 330C1080 356 940 318 836 336 700 360 620 306 470 330S180 380-60 338', 'M1240 470C1100 440 980 500 850 476S640 520 500 486 240 440-60 480', 'M1240 556C1060 590 930 530 770 560S480 610 330 566 90 540-60 566', 'M1240 196C1030 170 900 216 720 188S430 140 260 186 40 200-60 180',
             'M1240 640C1080 612 900 660 720 634S420 600 240 640 60 650-60 636', 'M900 420C800 452 640 420 560 440 470 462 450 420 482 404 512 392 524 430 490 436', 'M860 520C760 500 700 548 600 526 520 508 500 552 536 562 566 566 566 534 540 536')
    s += g(''.join(f'<path class="vento-l" style="--k:{k}" d="{d}" pathLength="100" fill="none" stroke="{("#9dbbe6", "#dfe9f2", "#6f93c8")[k % 3]}" stroke-width="{(4, 3, 5)[k % 3]}" stroke-linecap="round" stroke-dasharray="{(26, 18, 34)[k % 3]} 100" stroke-dashoffset="{-(k * 23 % 60)}" opacity="{(.6, .5, .42)[k % 3]}"/>' for k, d in enumerate(liñas)), 'vento')
    nena_a = nena_p((-40, -34, -38, -10), (46, -52, 60, -78), boca='sorriso', dx=6)
    nena_d = G(4, 0, nena_p((-34, -30, -20, -8), (30, -30, 24, -12), boca='sorriso', ollos='pechados', dx=6), rot=31)
    s += actor('foguete', ((474, 640, 15, .88), (602, 560, -14, .88)), g(foguete(g(nena_a, 'antes') + g(nena_d, 'despois'), voa=.8, lado=-1, mans=g(brazo(40, -92, 74, -60, 104, -82, PIX, P1), 'despois'), enriba=g(G(-78, -8, g_bandeira(), .56), 'antes bandeira') + g(G(-76, -4, g(g_caida(), 'colga'), .6, rot=14), 'despois')), 'treme-v'))
    return lamina(s, alt, (290, 168, 620, 532))


# ---------- 9. A Terra ----------
COSTA = json.loads((Path(__file__).parent / 'fragmentos' / 'costa.json').read_text())  # Natural Earth, dominio público
R_T, K_D, K_E = 210, 20000, 120000  # raio do globo; canto hai que achegarse para ver a vila e a casa no seu tamaño
MAR_D, TERRA_D, NOITE_D = '#3f83a6', '#7fae72', '#0a1633'


def camino_costa(nivel):
    """A costa, coas esquinas redondeadas: pasa polo medio de cada treito. Abonda con dar os puntos medios (T); cada dez
    vólvese dar o canto enteiro, para que o redondeo non se vaia acumulando."""
    s = ''
    for p in COSTA[nivel]:
        q = lambda v: f'{v:.0f}' if abs(v) > 260 else n1(v)  # lonxe de Cee non fai falta afinar
        m = [((a + c) / 2, (b + d) / 2) for (a, b), (c, d) in zip(p, p[1:] + p[:1])]
        s += f'M{q(m[-1][0])} {q(m[-1][1])}' + ''.join((f'T{q(c)} {q(d)}' if k % 10 else f'Q{q(a)} {q(b)} {q(c)} {q(d)}') for k, ((a, b), (c, d)) in enumerate(zip(p, m))) + 'Z'
    return s.replace(' -', '-')


def nivel(k, dentro, entra='', sae='', cls=''):
    """Un treito do achegamento. k: canto hai que achegarse para velo no seu tamaño; entra e sae: entre que valores aparece e marcha."""
    fin = float(k)
    vese = (not sae or K_E < float(sae.split()[0])) and (not entra or K_E >= float(entra.split()[1]))
    x, y = FOCO_9[1]
    return f'<g class="nivel{" " + cls if cls else ""}" data-k="{k}"{f" data-entra={chr(34)}{entra}{chr(34)}" if entra else ""}{f" data-sae={chr(34)}{sae}{chr(34)}" if sae else ""} style="transform:translate({x}px,{y}px) scale({K_E / fin:g}){"" if vese else ";display:none"}">{dentro}</g>'


FOCO_9 = ((600 + COSTA['cee'][0] + 20, 428 + COSTA['cee'][1]), (600, 452))  # onde está a luz ao comezo e ao final


def globo():
    gx, gy = -COSTA['cee'][0], -COSTA['cee'][1]
    disco = f'<circle cx="{gx}" cy="{gy}" r="{R_T}" fill="{MAR_D}"/>'
    s = disco + P(camino_costa('globo'), TERRA_D)
    # xeos polares
    s += corta(C(gx, gy, R_T, '#000'), elipse(gx - 14, gy - R_T + 4, 84, 17, '#eef5f3') + elipse(gx, gy + R_T, 96, 15, '#eef5f3'))
    return s


def noite_terra():
    """A metade onde xa é de noite. O bordo vai en tres pasos, coma o luscofusco."""
    gx, gy = -COSTA['cee'][0], -COSTA['cee'][1]
    m = lambda b, o: P(f'M0 {-R_T}A{R_T} {R_T} 0 0 1 0 {R_T}A{b} {R_T} 0 0 1 0 {-R_T}Z', NOITE_D, f' opacity="{o}"')
    return f'<g transform="translate({gx} {gy}) rotate(-13)">{m(74, .2)}{m(58, .28)}{m(42, .48)}</g>'


def casa_9():
    """A casa, de preto: unha fiestra acesa debaixo do tellado, coa lámpada, a nena e a gaivota."""
    s = P('M-236 520V-14L0-268 236-14V520Z', '#46627a') + liña('M-236 60H236M-236 150H236M-236 240H236', '#3d566c', 4) + P('M-236 520V-14L-206-46V520Z', '#3d566c', ' opacity=".5"')
    s += luz(0, 0, 330, MORNA, .62, vai=('#e0986a',), medio=.4)
    s += ''.join(R(x - 34, 206, 68, 90, '#38516a', 6) + R(x - 27, 213, 54, 76, '#1c334b', 3) + liña(f'M{x} 213V289M{x - 27} 250H{x + 27}', '#38516a', 5, butt) for x in (-132, 0, 132))
    s += R(118, -300, 50, 150, '#7d4a44') + R(110, -310, 66, 16, '#5a6f80', 4) + liña('M-286 40L0-268 286 40', '#a6563f', 38) + liña('M-279 58L0-242 279 58', '#7f4436', 7)
    # a fiestra
    w, h = 98, 106
    i = R(-w, -h, 2 * w, 2 * h, '#f2c06a') + ''.join(R(x, -h, 18, 2 * h, '#f5ca7a') for x in range(-w + 9, w, 36)) + luz(60, 10, 150, '#fff0c0', .8)
    i += G(8, -h - 6, ''.join(liña(f'M{dx} 0V{n1(dy * .5)}', '#a9743f', 1.4) + G(dx, n1(dy * .5), DEBUXO[p](PLANETAS[p][0] * .62, True)) for p, (dx, dy) in ((p, (a * .62, b)) for p, (a, b) in FIOS.items()))) + liña(f'M-76 {-h + 1}H92', '#a9743f', 4)
    i += G(60, 112, f'<g transform="scale(-1 1)">{foguete(voa=0)}</g>', .37)
    i += G(-24, h + 8, nena_p((-40, -14, -12, -6), (40, -14, 14, -6), testa_=G(-1, -37, g_gorro(), .66), boca='sorriso', dx=2), 1.36)
    s += R(-w - 15, -h - 15, 2 * w + 30, 2 * h + 30, '#c9bfa6', 10) + corta(R(-w, -h, 2 * w, 2 * h, '#000', 4), i)
    cort = lambda k: P(f'M{k * (w + 4)} {-h - 4}H{k * (w - 40)}C{k * (w - 44)} {-h + 60} {k * (w - 34)} {-h + 96} {k * (w - 8)} {-h + 112}L{k * (w - 12)} {h}H{k * (w + 4)}Z', '#d9694d') + liña(f'M{k * (w - 16)} {-h}Q{k * (w - 18)} {-h + 70} {k * (w - 6)} {-h + 104}', '#b5503a', 4) + liña(f'M{k * (w - 14)} {-h + 116}H{k * (w + 5)}', MOST, 7)
    s += cort(-1) + cort(1) + R(-w - 26, h + 8, 2 * w + 52, 15, '#d8ceb4', 6)
    return s + G(-70, h + 8, P('M-16-20H16L12 0H-12Z', '#b5503a') + ''.join(C(a, b, 6, c) for a, b, c in ((-9, -26, '#8fa56b'), (0, -31, MOST), (9, -26, '#8fa56b')))) + G(70, h + 8, P('M-16-20H16L12 0H-12Z', '#b5503a') + ''.join(C(a, b, 6, c) for a, b, c in ((-9, -26, '#8fa56b'), (1, -32, CORAL), (9, -26, '#8fa56b'))))


def vila_9():
    """Cee desde a ría: montes, a rúa do porto e as dornas, todo durmido."""
    r = _r(31)
    montes = P('M-2800 90C-1700-60-1100-150-620-104-400-80-260 10-80 14 60 16 220-60 460-110 860-160 1500-90 2800 70V400H-2800Z', '#122a47') + P('M-2800 96C-1600 20-900-54-420-24-240-8-140 34-40 36 80 38 160-4 330-26 700-70 1500 0 2800 90V400H-2800Z', '#183653')
    montes += ''.join(G(x, y, liña('M0 0V-13', '#12283c', 3) + C(0, -22, 13, '#1f4a55') + C(9, -14, 9, '#1b414d')) for x, y in ((-520, -34), (-470, -30), (-300, -18), (330, -20), (378, -26), (560, -34), (640, -36), (-700, -34)))
    c = ('#39566e', '#425f76', '#334f67', '#4a667b', '#3c5a72')
    casas = ''
    for k, (x, w, h, p, col, ga) in enumerate(((-452, 74, 96, 3, 3, False), (-368, 82, 128, 4, 3, True), (-282, 76, 84, 3, 2, False), (-200, 78, 142, 5, 3, True), (-114, 78, 70, 2, 3, False), (112, 80, 62, 2, 3, True), (202, 84, 136, 4, 3, False), (290, 76, 90, 3, 2, False), (372, 80, 120, 4, 3, True), (-540, 80, 112, 4, 3, False), (458, 74, 82, 3, 2, False))):
        casas += G(x, 74, E.edificio(w, h, c[k % 5], p, col, ga, (), 'punta' if h < 100 else 'plano', escuro='#20384f'))
    casas = casas.replace('#e8ece2', '#5a7689').replace('#8c4a3a', '#6d4742').replace('#8d978f', '#5a7082')
    porto = R(-2800, 74, 5600, 10, '#5a7082') + R(-2800, 84, 5600, 30, '#2b465e') + R(-2800, 114, 5600, 2400, '#10294a') + ondas_trazo(150, 96, '#25466c', x0=-900, x1=900, w=3, dy=26)
    porto += ''.join(R(x, 52, 3, 24, '#1c3148') + C(x + 1.5, 49, 4, '#4a667b') for x in (-330, -160, 160, 330))
    porto += ''.join(liña(f'M{-w} {y}H{w}', MORNA, 5, f' opacity="{o}"') for w, y, o in ((13, 128, .6), (18, 143, .5), (11, 158, .42), (16, 175, .32), (9, 192, .24), (13, 211, .16)))
    dorna_9 = lambda c2: P('M-44-14C-30-6 30-6 46-18 40 2 28 10 8 10H-16C-32 10-42 0-44-14Z', c2) + liña('M-42-12C-28-4 30-4 44-15', '#c9bfa6', 3.4) + liña('M0-6V-52', '#6d5a48', 3) + liña('M-44 14q11-6 22 0t22 0 22 0 22 0', '#2f5580', 3)
    porto += G(-214, 164, dorna_9('#a6563f')) + G(150, 190, dorna_9('#3f6c73'), 1.15) + G(330, 150, dorna_9('#b08a3c'), .8)
    faro_9 = noite(faro_c(150, 50, 34) + G(0, -150, R(-24, -6, 48, 9, T, 3) + R(-12, -26, 24, 22, '#8fa5b0') + P('M-17-25q17-24 34 0Z', CORAL)), .42)
    porto += P('M470 118C500 78 560 70 640 76 760 84 1200 96 2800 100V130H470Z', '#1c3b52') + G(560, 82, faro_9)
    return montes, casas, porto


def l9(alt):
    """Un achegamento sen cortes, do espazo á fiestra. Cada treito vai debuxado no seu tamaño e conto4.js lévaos todos xuntos."""
    s = ceo('#060f24', 12, 300, via=.03, titilan=6, libre=((620, 428, R_T + 24),), consts=(('orion', 1010, 520, 7.5, 8),))
    gx, gy = -COSTA['cee'][0], -COSTA['cee'][1]
    aire = luz(gx, gy, R_T * 1.24, '#7fc4ee', .7, medio=.88)
    s += nivel(1, aire + globo(), sae='26 30', cls='globo-9')
    escuma = f' stroke="#dff1f7" stroke-opacity=".5" stroke-width="1.6" vector-effect="non-scaling-stroke"'
    s += nivel(40, R(-5200, -5200, 10400, 10400, MAR_D) + P(camino_costa('europa'), TERRA_D, escuma), entra='11 15', sae='900 1000')
    fx, fy = COSTA['fisterra']
    ria = R(-3000, -3000, 6000, 6000, MAR_D) + P(camino_costa('ria'), TERRA_D, escuma)
    # leiras, bosques e a estrada que vai dunha vila á outra
    ria += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{cor}" transform="rotate({z} {x} {y})"/>' for x, y, a, b, z, cor in ((-120, -40, 46, 22, -20, '#94bd7c'), (90, -70, 54, 24, 16, '#6c9a66'), (170, 70, 40, 22, 30, '#94bd7c'), (-190, 90, 40, 26, 60, '#6c9a66'), (20, -150, 60, 26, -8, '#94bd7c'), (-60, -210, 50, 24, 24, '#6c9a66'), (230, -90, 60, 28, -24, '#94bd7c'), (-230, -110, 50, 24, -40, '#94bd7c'), (290, 130, 52, 26, 40, '#6c9a66'), (140, -260, 60, 30, 10, '#6c9a66')))
    ria += liña('M4 4C-26 22-52 18-74 40-104 74-150 60-186 96-214 130-226 190-244 262-252 300-262 340-268 372M4 2C40-20 60-60 110-84 170-112 240-96 330-150', '#e3d6b0', 3.4, ' opacity=".55"')
    ria += liña(''.join(f'M{x} {y}q9-9 18 0t18 0' for x, y in ((-90, 240), (-150, 420), (40, 330), (-40, 520), (-420, 300), (-460, 60), (120, 520), (-330, 560), (10, 180), (-560, 420), (-200, 640))), '#a9cfe0', 4) + G(fx + 8, fy - 16, faro_lonxe(74, True)) + C(-8, 330, 7, TERRA_D) + C(6, 344, 5, TERRA_D)
    ria += ''.join(G(x, y, C(0, -9, 10, '#5f7d52') + C(9, -5, 7, '#6b8a5b') + liña('M0 0V-6', '#5b4a38', 3)) for x, y in ((-170, 124), (-154, 132), (-210, 60), (150, 30), (166, 38), (210, 150), (120, -128), (104, -120), (-90, -150), (-76, -142), (260, -60), (-150, -66), (60, -230), (320, 90), (56, -34), (70, -28), (-46, -34)))
    s += nivel(1500, ria, entra='560 700', sae='17000 18000')
    s += nivel(1, noite_terra(), sae='9000 15000')
    # nubes e cara: só se ven de lonxe
    nube_t = lambda x, y, e, o: G(x, y, g(elipse(0, 0, 34, 6, '#fffdf4') + elipse(-10, -5, 17, 6, '#fffdf4') + elipse(12, -4, 14, 5, '#fffdf4') + elipse(24, 5, 20, 4, '#fffdf4'), '', f' opacity="{o}"'), e)
    n_t = nube_t(-120, -70, 1.1, .8) + nube_t(-60, -140, .9, .7) + nube_t(-150, 78, .8, .7) + nube_t(-66, 130, 1.1, .75) + nube_t(96, 92, 1, .1) + nube_t(108, -72, .9, .1)
    s += nivel(1, f'<g transform="translate({gx} {gy})">{n_t}</g>', sae='2.4 5')
    # medio planeta está esperto e o outro medio, durmido
    s += nivel(1, f'<g transform="translate({gx} {gy})">' + g(C(-72, 34, 19, NATA) + C(-68, 32, 10, T) + C(-71, 28, 3, NATA), 'pestanexa lento') + liña('M34 36q16 15 32 0', '#dfe9f2', 5) + liña('M-28 78q12 11 24 0', '#dfe9f2', 4.6) + C(-96, 66, 13, CORAL, ' opacity=".5"') + C(76, 66, 13, CORAL, ' opacity=".4"') + '</g>', sae='1.12 2')
    # xa en terra: o ceo non medra ao achegarse
    estr = _r(17)
    ceo_v = R(-1500, -1300, 4200, 2300, '#0c1f3c') + P('M-1500 700V260C-600 300 300 240 1100 300 1700 330 2300 280 2700 300V700Z', '#173354', ' opacity=".6"')
    for w, n, o in ((2, 150, .55), (3, 64, .75), (4.2, 20, .9)):
        ceo_v += liña(''.join(f'M{estr.randint(-150, 1350)} {estr.randint(-60, 470)}h0' for _ in range(n)), '#dfe9f2', w, f' opacity="{o}"')
    ceo_v += ''.join(luz(x, y, q * 4, PLANETAS[p][1], .4) + C(x, y, q, PLANETAS[p][1], ' opacity=".75"') for p, x, y, q in (('mercurio', 352, 330, 3), ('venus', 404, 280, 4), ('marte', 468, 238, 3.4), ('xupiter', 742, 176, 6), ('saturno', 806, 204, 5), ('urano', 862, 250, 4), ('neptuno', 902, 306, 4)))
    s += f'<g class="nivel fixo" data-entra="4600 15000">{ceo_v}</g>'
    montes, casas, porto = vila_9()
    casiña = P('M-39 74V-2L0-44 39-2V74Z', '#46627a') + liña('M-47 7L0-44 47 7', '#a6563f', 6.4) + R(-18, -19, 36, 38, '#c9bfa6', 2) + R(-15.5, -17, 31, 33, MEL)
    s += nivel(K_D, montes + porto, entra='4200 13000') + nivel(K_D, casas + luz(0, 0, 90, MORNA, .7, vai=('#e0986a',)) + casiña, entra='2600 5200')
    s += nivel(K_E, casa_9(), entra='30000 62000')
    # a luz: do mesmo tamaño toda a viaxe, ata que xa é unha fiestra
    x, y = FOCO_9[1]
    s += f'<g class="nivel faísca" data-sae="16000 60000" style="display:none;transform:translate({x}px,{y}px)">{luz(0, 0, 46, MORNA, .95, vai=("#f0a05a",))}{C(0, 0, 4.6, "#fff6d8")}</g>'
    nena_t = nena_p((-40, -30, -30, -8), (44, -56, 58, -86), testa_=G(-1, -38, g_gorro(), .8), boca='aberta', dx=6)
    s += actor('foguete', ((396, 694, 25, .62), (600, 452, 25, .02)), g(foguete(nena_t), 'flota'))
    return lamina(s, alt, (290, 146, 620, 554)).replace('<svg ', f'<svg data-focos="{" ".join(n1(v) for p in FOCO_9 for v in p)}" data-fin="{K_E}" ', 1)


def l10(alt):
    """O mesmo cuarto e o mesmo xesto. Ao apagar, brilla o que levaba aí desde a primeira páxina."""
    k = .6
    r = _r(9)
    f = R(FX0 - 4, FY0 - 4, 210, 340, '#0d2440') + ''.join(C(r.randint(FX0, FX1), r.randint(FY0, 400), r.choice((1.2, 1.6, 2.2)), '#cfdcea', ' opacity=".7"') for _ in range(34))
    # os oito, xa coa luz baixa
    f += ''.join(C(x, y, q, PLANETAS[p][1], ' opacity=".5"') for x, y, q, p in ((742, 184, 3, 'mercurio'), (800, 172, 4, 'venus'), (884, 250, 3.4, 'marte'), (752, 252, 6, 'xupiter'), (824, 272, 5, 'saturno'), (736, 330, 4, 'urano'), (876, 340, 4, 'neptuno'))) + casas_fiestra(False)
    s, mesa = cuarto(k, f, luz(MESA_X, 430, 330, MORNA, .5, 'halo-l'))
    s += noite(mobil(), k * .7) + almofada(k * .5)
    # a gaivota ocupa media cama; a nena, o que lle deixan
    cx = CAMA_X
    s += G(cx - 62, 466, testa_d(18), 1.02, rot=-74) + zz(cx - 118, 404, .5, '#dcebe8')
    cara_n = lambda o, b: cabeza(P1, 'mono', CAST, boca=b, ollos=o, dx=-1)
    s += G(cx + 56, 468, g(cara_n('pechados', '') + elipse(-1, 15, 6.5, 8.5, '#8e3b2a') + elipse(-1, 20, 4, 3, CORAL), 'antes bocexa') + g(cara_n('pechados', 'sorriso'), 'despois'), 1.42, rot=9)
    s += noite(colcha(), k * .5)
    vulto = P(f'M{cx - 112} 530C{cx - 104} 486 {cx - 20} 480 {cx - 4} 526 {cx + 4} 560 {cx - 20} 600 {cx - 60} 604 {cx - 104} 600 {cx - 122} 566 {cx - 112} 530Z', '#cdd59e', ' opacity=".5"')
    s += noite(vulto, k * .5) + liña(f'M{cx - 82} 560L{cx - 90} 528M{cx - 44} 560L{cx - 38} 526', MOST, 7) + G(cx - 91, 526, PE_ARRIBA, 1.1, rot=-14) + G(cx - 37, 524, PE_ARRIBA, 1.1, rot=16) + noite(elipse(cx - 82, 562, 13, 6, '#8d9660') + elipse(cx - 44, 562, 13, 6, '#8d9660'), k * .5)
    s += luz(MESA_X - 40, 470, 250, MORNA, .3, 'halo-l') + mesa + noite(G(566, 688, zapatilla_p(), 1.15) + G(636, 692, zapatilla_p(), 1.15, flip=True), k * .5)
    s += actor('lampada', ((MESA_X, MESA_Y, 0, LAMP),), g(luz(0, -70, 190, MORNA, .6, 'luz-pe') + f'<g transform="scale(-1 1)">{foguete(voa=0)}</g>', 'treme'), 'lampada')
    # ás escuras
    s += f'<path class="escuro" d="M-1500-900H2700V900H-1500Z" fill="#050b15"/>'
    ceo_n = R(FX0, FY0, FX1 - FX0, FY1 - FY0, '#1b3f66', 5, ' opacity=".22"') + ''.join(C(r.randint(FX0 + 6, FX1 - 6), r.randint(FY0 + 6, 380), 1.7, '#dfe9f2', ' opacity=".6"') for _ in range(18))
    s += g(ceo_n + adhesivos(True) + luz(MOBIL[0], MOBIL[1] + 70, 250, '#9fc4e8', .16) + mobil(True), 'luce')
    s += letras('1', 512, 400, 'clic', 40, MORNA, -8)
    return lamina(g(s, 'mundo-10'), alt, (296, 128, 628, 572))


# ---------- 0. Portada ----------
def l0(alt):
    """Os planetas, xa en pixama e sen sono ningún, arredor da lámpada."""
    s = ceo('#12294a', 21, 440, caixa=(-720, -200, 1240, 700), via=.06, titilan=14, consts=(('carro', 60, 140, 9, -10), ('orion', 1010, 420, 9, 6)), sen=((-150, 205, 252, 562), (268, -200, 884, 146)))
    # a luz da lámpada
    s += luz(596, 560, 430, MORNA, .4, vai=LUME)
    # Xúpiter xa trae o pixama de raias posto
    cx = dict(d=34, r=18, mx=70, mr=12, yb=38, k=1.9, mo=.5)
    s += G(872, 640, g(xupiter(156, mancha=False) + G(74, 84, elipse(0, 0, 40, 24, '#f3dcb6') + elipse(0, 0, 32, 18, '#d2563c') + elipse(0, 0, 18, 9, '#e77556')) + cara_p(-22, -26, como='abertos', b='sorriso', dx=-5, dy=-3, **cx) + gorro(TEAL, NATA, 1.7, 12, 16, -138), 'boia', ' style="--k:0"'))
    s += G(842, 306, g(f'<g transform="rotate(-16)">' + ''.join(liña(medio_aro(64 * q, 64 * q * .27, False), c, 4, butt) for q, c in AROS_S) + saturno_b(64) + cara_p(-3, -10, d=17, r=9.500, como='medio', b='sorriso', dx=-2, pel='#e9cd98', mx=36, mr=6, yb=19, k=1.05) + ''.join(liña(medio_aro(64 * q, 64 * q * .27, True), c, 4, butt) for q, c in AROS_S) + gorro(CORAL, NATA, .76, 8, 6, -55) + '</g>', 'boia', ' style="--k:1"'))
    s += G(352, 352, g(P(re.search(r' d="([^"]+)"', nube_manta(1))[1], '#fff4d8', ' fill-rule="evenodd" transform="scale(.42)"') + venus(60) + f'<g transform="scale(.42)">{nube_manta(1)}</g>' + cara_p(0, -7, d=15, r=9, como='abertos', b='o', dx=3, mx=31, mr=6, yb=16, k=.7, mc='#e2653f'), 'boia', ' style="--k:2"'))
    s += G(370, 552, g(marte(52) + cara_p(0, 2, d=15, r=9, como='abertos', b='aberta', dx=4, dy=-1, mx=31, mr=5.5, yb=17, k=1, mc='#f3a07c', mo=.7) + gorro(MOST, NATA, .84, -10, -5, -42), 'boia', ' style="--k:3"'))
    s += G(448, 622, g(g(''.join(liña(f'M0 {-b}A{a} {b} 0 0 {q} 0 {b}', '#a9cbd0', 2.6, butt) for a, b in ((22, 74), (27, 80)) for q in (0,)), '', ' transform="rotate(8)"') + urano(46) + f'<g transform="translate(-6 0) rotate(-80)">{cara_p(0, 0, d=13, r=8, como="medio", b="sorriso", pel="#acdedb", dx=1, mx=27, mr=5, yb=15, k=.95, mo=.35)}</g>' + g(''.join(liña(f'M0 {-b}A{a} {b} 0 0 1 0 {b}', '#dcebe8', 2.6, butt) for a, b in ((22, 74), (27, 80))), '', ' transform="rotate(8)"'), 'boia', ' style="--k:4"'), .9)
    s += G(786, 178, g(neptuno(25) + cara_p(0, 0, d=7.500, r=5, como='pratos', b='o', dx=-1, mx=15, mr=3, yb=9, k=.45, tinta='#0f2338') + gorro('#dfe9f2', '#7fabea', .42, 8, 4, -21), 'boia', ' style="--k:5"')).replace('7.500', '7.5')
    s += G(300, 224, terra_m(23) + G(0, 2, C(-7.500, -2, 5, NATA) + C(-6.500, -2, 2.4, T) + liña('M3-2q4 4 8 0M-5 7q4 4 8 0', T, 2)), 1, cls='boia').replace('.500', '.5')
    s += G(452, 250, g(m_corredor(), 'bota-m'), 1.05, rot=-8)
    nena_c = nena_p((-44, -54, -50, -88), (38, -28, 30, -6), boca='aberta', dx=-3)
    s += G(590, 632, g(foguete(nena_c, voa=1.15, enriba=G(3, PUNTA + 1, g_de_pe(), .62)), 'flota'), 1.08, rot=9, cls='protagonista')
    return lamina(s, alt, (272, 156, 660, 500), (262, 150, 704, 552))


# ---------- 11. A última luz ----------
def l11(alt):
    """Papel de noite. A lámpada que falta, os planetas xa durmidos polos bordos e, esperta, só ela."""
    traz = ' stroke="#e2c193" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12" fill="none"'
    k = lambda d: f'<path d="{d}"{traz}/>'
    lamp = k('M-9-346Q0-354 9-346L96-196Q100-182 86-180H-86Q-100-182-96-196Z') + k(circ(0, -104, 74)) + k(circ(0, -98, 40)) + k('M-34-40Q-70-34-76-4M34-40Q70-34 76-4M0-30V-4') + k('M66-178V-98') + k(circ(66, -84, 12)).replace('15 12', '9 8')
    oco = f'<svg class="debuxo" data-accion="478 268 244 372" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(600, 632, lamp, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    baixa = lambda d, r: g(d + C(0, 0, r, '#16224e', ' opacity=".22"'), 'dorme')
    dor = lambda **q: cara_p(como='pechados', b='sorriso', **q)
    xu = G(112, 150, baixa(xupiter(140, mancha=False), 140) + dor(y=-34, d=36, r=19, mx=74, mr=12, yb=32, k=1.9) + gorro(TEAL, NATA, 1.5, 14, 14, -122))
    sa = G(118, 92, f'<g transform="rotate(-20)">' + ''.join(liña(medio_aro(62 * q, 62 * q * .27, False), noite(c, .2), 4, butt) for q, c in AROS_S) + baixa(saturno_b(62), 62) + dor(y=-10, d=17, r=9.5, mx=36, mr=6, yb=18, k=1.1) + ''.join(liña(medio_aro(62 * q, 62 * q * .27, True), noite(c, .2), 4, butt) for q, c in AROS_S) + gorro(CORAL, NATA, .76, 8, 6, -53) + '</g>')
    ma = G(70, 28, baixa(marte(58), 58) + dor(y=2, d=17, r=10, mx=34, mr=6, yb=17, k=1.1, mc='#f3a07c') , rot=172)
    ur = G(92, 86, f'<g transform="rotate(-82)">{baixa(urano(72), 72)}{dor(y=0, d=20, r=11, mx=40, mr=7, yb=22, k=1.3, mo=.35)}{gorro("#5c6fa8", "#d9e6ef", .98, -8, 0, -60)}</g>')
    ne = G(44, 50, baixa(neptuno(36), 36) + dor(y=0, d=11, r=7, mx=22, mr=4, yb=12, k=.75, tinta='#0f2338', mc='#f0a0b8'))
    ve = G(76, 104, baixa(venus(72), 72) + dor(y=-22, d=20, r=11, mx=40, mr=7, yb=20, k=1.2) + P('M-86 16Q-60-2-40 10-18-4 0 8 20-6 42 8 64-4 88 18V80H-86Z', '#f8dfa9') + liña('M-84 20Q-60 2-40 14-18 0 0 12 20-2 42 12 64 0 86 22', '#e2bd76', 5))
    me = G(46, 64, g(m_corredor('dorme'), 'arrola'), 1.2, rot=-64)
    ga = G(116, 126, P('M-70 80C-74 10-40-20 0-22 44-20 76 10 74 80Z', NATA) + P('M-70 80C-74 34-56 6-34 0-30 30-34 60-44 80Z', PLUMA) + G(0, -46, g_desperta(), 1.5))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-xupiter", 260, 176, xu)}{beira("b-saturno", 236, 190, sa)}{beira("b-marte", 140, 90, ma)}{beira("b-urano", 150, 176, ur)}{beira("b-neptuno", 88, 96, ne)}{beira("b-venus", 152, 150, ve)}{beira("b-mercurio", 120, 110, me)}{beira("b-gaivota", 220, 200, ga)}</div>'


# ====================== Miniaturas ======================
def mini():
    """O foguete, en pequeno, que acompaña a ligazón da portada: ao pasar por riba, despega."""
    s = liña('M-34-52Q-72-44-76-8M34-52Q72-44 76-8M0-44V-10', MAD_E, 17) + C(0, CORPO_Y, 76, MAD) + C(0, CORPO_Y + 8, 46, MOST) + C(0, CORPO_Y + 8, 34, '#2c4a5c') + liña(f'M76-206V-120', MOST, 9) + C(76, -108, 17, CORAL) + G(0, ARO_Y, P('M-14-160Q0-172 14-160L98-8Q98 8 84 8H-84Q-98 8-98-8Z', CORAL) + liña('M-94-14H94', MOST, 15))
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(20, 37, g(P("M-26-30Q0 110 26-30Z", MEL) + s, "curiosa"), .104, rot=14), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a noite, e a lámpada que pasa."""
    r = _r(3)
    s = R(0, 0, 200, 259, '#12294a') + liña(''.join(f'M{r.randint(4, 196)} {r.randint(4, 250)}h0' for _ in range(46)), '#dfe9f2', 2, ' opacity=".7"') + P(''.join(re.search(r'd="([^"]+)"', astro(r.randint(90, 196), r.randint(20, 240), 5))[1] for _ in range(6)), '#fbe3a0')
    return s + G(150, 66, saturno(17)) + G(132, 232, foguete(nena_p((-44, -54, -50, -88), (38, -28, 30, -6), boca='aberta', dx=-3), voa=.8), .46, rot=8)


def marcador():
    """O progreso: unha fila de lucecitas que se van apagando. A última non está: só queda o seu contorno."""
    cores = (MOST, '#f7c65a', '#c9c4ba', '#f6e3b4', '#e07a50', '#e6b98a', '#edd3a0', '#a5dcd8', '#6b9be0', '#8fcf9a', '#f7c65a')
    n, s = 12, ''
    x = lambda k: 9 + k * 190 / 11
    y = lambda k: 6 + 5.5 * math.sin(math.pi * ((k + .5) / 4 % 1))
    s += liña('M0 4' + ''.join(f'Q{n1(x(1.5 + 4 * i))} 17 {n1(x(3.5 + 4 * i) if i < 2 else 208)} 4' for i in range(3)), 'currentColor', 1.6, ' opacity=".55"')
    for k in range(n):
        b = 'M0 1C4 2.4 5.4 5.2 5.4 7.8A5.4 5.4 0 0 1-5.4 7.8C-5.4 5.2-4 2.4 0 1Z'
        casquete = R(-2.4, -2.4, 4.8, 4.4, '#8a6a3a', 1.2)
        if k == n - 1:
            d = casquete + f'<path d="{b}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-dasharray="2.6 2.2" stroke-linecap="round" opacity=".8"/>'
        else:
            d = casquete + g(C(0, 7.4, 10.5, cores[k], ' opacity=".3"') + P(b, cores[k], ' stroke="#7a5a2c" stroke-opacity=".35" stroke-width=".8"') + C(-1.8, 5.8, 1.5, '#fff', ' opacity=".8"'), f'acesa a{k}') + f'<path class="apagada x{k}" d="{b}" fill="#8b97a0" fill-opacity=".35" stroke="currentColor" stroke-opacity=".4" stroke-width="1"/>'
        s += G(n1(x(k)), n1(y(k)), d)
    return f'<svg class="luciñas" viewBox="0 0 208 26" aria-hidden="true">{s}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha lámpada de pantalla coral voa polo espazo coma un foguete, cunha nena en pixama asomada. Arredor, os planetas, con gorros de durmir e os ollos abertos', 'Una lámpara de pantalla coral vuela por el espacio como un cohete, con una niña en pijama asomada. Alrededor, los planetas, con gorros de dormir y los ojos abiertos'), (), (), ()),
    ('cadea', 3, ('Un cuarto en penumbra cunha fiestra chea de luces. Unha nena en pixama está sentada na cama, sen sono; ao seu lado, unha lámpada de pantalla coral cunha cadeíña e unha gaivota que dorme cun antifaz', 'Un cuarto en penumbra con una ventana llena de luces. Una niña en pijama está sentada en la cama, sin sueño; a su lado, una lámpara de pantalla coral con una cadenita y una gaviota que duerme con antifaz'),
     ('Era hora de durmir. Pero o ceo estaba cheo de luces acesas.', 'Era hora de dormir. Pero el cielo estaba lleno de luces encendidas.'), ('Tira da cadea', 'Tira de la cadena'),
     ('Tres, dous, un… A lámpada era un foguete!', 'Tres, dos, uno… ¡La lámpara era un cohete!')),
    ('mercurio', 3, ('Mercurio, gris e pequeno, corre con tenis arredor dun Sol enorme. A nena bótalle as mans desde o foguete', 'Mercurio, gris y pequeño, corre con zapatillas alrededor de un Sol enorme. La niña le echa las manos desde el cohete'),
     ('Mercurio era o máis pequeno e non paraba de correr.', 'Mercurio era el más pequeño y no paraba de correr.'), ('Cólleo', 'Cógelo'),
     ('Quedou durmido correndo.', 'Se quedó dormido corriendo.')),
    ('venus', 3, ('Venus, afogado de calor, envolto en tres mantas de nubes. Só se lle ve a cara, coa lingua fóra', 'Venus, sofocado de calor, envuelto en tres mantas de nubes. Solo se le ve la cara, con la lengua fuera'),
     ('Venus tiña moita calor e non podía durmir.', 'Venus tenía mucho calor y no podía dormir.'), ('Quítalle a manta', 'Quítale la manta'),
     ('Levaba postas todas as nubes.', 'Llevaba puestas todas las nubes.')),
    ('marte', 3, ('Marte, vermello e co seu gran volcán, nunha cama chea de area, cun castelo e un caldeiro. As súas dúas lúas mírano desde o cabeceiro', 'Marte, rojo y con su gran volcán, en una cama llena de arena, con un castillo y un cubo. Sus dos lunas lo miran desde el cabecero'),
     ('Marte tiña a cama chea de area.', 'Marte tenía la cama llena de arena.'), ('Sacode as sabas', 'Sacude las sábanas'),
     ('Coma cando volves da praia.', 'Como cuando vuelves de la playa.')),
    ('xupiter', 3, ('Xúpiter, de raias, é tan grande que non cabe na páxina. Na barriga ten unha tormenta vermella que xira, enfadada', 'Júpiter, a rayas, es tan grande que no cabe en la página. En la barriga tiene una tormenta roja que gira, enfadada'),
     ('Xúpiter era o máis grande e tiña unha tormenta na barriga.', 'Júpiter era el más grande y tenía una tormenta en la barriga.'), ('Frégalle a barriga', 'Frótale la barriga'),
     ('Á tormenta tamén lle entrou o sono.', 'A la tormenta también le entró sueño.')),
    ('saturno', 3, ('Saturno, canso, con moitos aros finos ao redor. Ao seu lado, o foguete, coa punta libre para colgalos', 'Saturno, cansado, con muchos aros finos alrededor. A su lado, el cohete, con la punta libre para colgarlos'),
     ('Saturno non sabía durmir cos aneis postos.', 'Saturno no sabía dormir con los anillos puestos.'), ('Quítallos', 'Quítaselos'),
     ('Un, dous, tres… Tiña moitísimos.', 'Uno, dos, tres… Tenía muchísimos.')),
    ('urano', 1, ('Urano, turquesa e pálido, deitado de lado nunha cama, cos seus aneis de pé. A manta quedoulle aos pés', 'Urano, turquesa y pálido, tumbado de lado en una cama, con sus anillos de pie. La manta se le quedó a los pies'),
     ('Urano xa estaba deitado.', 'Urano ya estaba tumbado.'), ('Arróupao', 'Arrópalo'),
     ('De lado, coma ti.', 'De lado, como tú.')),
    ('neptuno', 1, ('Case todo é escuridade. Ao lonxe, Neptuno, azul e pequeno, só no medio dun vento moi forte', 'Casi todo es oscuridad. A lo lejos, Neptuno, azul y pequeño, solo en medio de un viento muy fuerte'),
     ('Neptuno estaba tan lonxe que ninguén lle daba as boas noites.', 'Neptuno estaba tan lejos que nadie le daba las buenas noches.'), ('Dálle as boas noites', 'Dale las buenas noches'),
     ('E o vento calou.', 'Y el viento se calló.')),
    ('terra', 1, ('A Terra desde o espazo, medio de día e medio de noite. Na metade durmida, en Galicia, hai unha soa luz acesa', 'La Tierra desde el espacio, mitad de día y mitad de noche. En la mitad dormida, en Galicia, hay una sola luz encendida'),
     ('De volta viron un planeta azul, cunha luz acesa.', 'De vuelta vieron un planeta azul, con una luz encendida.'), ('Achégate', 'Acércate'),
     ('Era a túa.', 'Era la tuya.')),
    ('apaga', 1, ('O cuarto do comezo, máis escuro e tranquilo. A nena bocexa na cama, a gaivota ocupa media almofada e só queda acesa a lámpada', 'El cuarto del principio, más oscuro y tranquilo. La niña bosteza en la cama, la gaviota ocupa media almohada y solo queda encendida la lámpara'),
     ('Só quedaba unha luz.', 'Solo quedaba una luz.'), ('Tira da cadea', 'Tira de la cadena'),
     ('Boas noites.', 'Buenas noches.')),
    ('fin', 0, ('Unha páxina de noite co contorno dunha lámpada e a súa cadea. Polos bordos asoman os planetas, durmidos, e unha gaivota cos ollos moi abertos', 'Una página de noche con el contorno de una lámpara y su cadena. Por los bordes asoman los planetas, dormidos, y una gaviota con los ojos muy abiertos'),
     ('A última luz non está aquí. Apagádea vós. Quen deita a quen?', 'La última luz no está aquí. Apagadla vosotros. ¿Quién acuesta a quién?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
# O que se descobre ao apagar: a descrición da lámina cambia con ela
AS_ESCURAS = ('Ás escuras, o móbil que colga enriba da cama brilla amodo: son os oito planetas, na súa orde e durmidos', 'A oscuras, el móvil que cuelga encima de la cama brilla despacio: son los ocho planetas, en su orden y dormidos')


def lamina_de(l, k, alt):
    """As liñas van todas coas puntas redondas: dise unha vez no <svg> e non en cada unha, que pesa."""
    s = (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11)[k](alt)
    redondas = ' stroke-linecap="round" stroke-linejoin="round"'
    s = s.replace(redondas, '').replace('<svg ', f'<svg{redondas} ')
    return s.replace('<svg ', f'<svg data-despois="{l(*AS_ESCURAS)}" ', 1) if k == 10 else s


CONTO = dict(
    titulo=('O foguete que deitou os planetas', 'El cohete que acostó a los planetas'),
    rotulo=('<span>O <b>foguete</b></span> <span>que deitou</span> <span>os planetas</span>', '<span>El <b>cohete</b></span> <span>que acostó</span> <span>a los planetas</span>'),
    subtitulo=('Un conto para ler xuntos. Mellor xa co pixama posto.', 'Un cuento para leer juntos. Mejor ya con el pijama puesto.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados=(), ruidos={}, ruidos_despois={'cadea': ('Tres, dous, un…', 'Tres, dos, uno…'), 'saturno': ('Un, dous, tres…', 'Uno, dos, tres…')},
    rematada={}, marcador=marcador, mini=mini, tras=tras)
