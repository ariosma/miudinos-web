"""A caixa que petou na porta: pezas novas e as dez láminas do conto (1200x700, o importante entre x=300 e x=900)."""
import math
import random
import re

import escenas as E
from pezas import *

CART_F, CART_D, CINTA = '#8f5f31', '#6d4526', '#e2c193'
CORAL_E, MOST_E, PLUMA = '#c65a3f', '#c98a1b', '#9db7b7'
ALGA, NOITE, NEGRA = '#8fa56b', '#12303b', '#0c2129'
SERIF = 'font-family="Fredoka,sans-serif" font-weight="600"'
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.') if '.' in f'{v:.1f}' else f'{v:.1f}'


def g(inner, cls='', extra=''):
    return f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{extra}>{inner}</g>'


def ruido(x, y, texto, t, cor=T, rot=0, cls=''):
    return G(x, y, f'<text text-anchor="middle" {SERIF} font-size="{t}" fill="{cor}">{texto}</text>', rot=rot, cls=cls)


# ---------- A caixa: a mesma en todo o conto ----------
def solapa_d(lado, w, h, ang, d, e, largo=None):
    """Solapa que xira arredor da súa beira. 0 pechada, 90 de pé, 180 cara a fóra."""
    a, largo, k = math.radians(ang), largo or w / 2, (w / 2 - e) / (w / 2)
    hx, bx, fx, fy = lado * w / 2, lado * (w / 2 - e), -lado * largo * math.cos(a), -largo * math.sin(a)
    return ''.join(f'{c}{n1(x)} {n1(y)}' for c, x, y in zip('MLLL', (hx, bx, bx + fx * k, hx + fx), (-h, -h - d, -h - d + fy * k, -h + fy))) + 'Z'


def estrela(x, y, r, rot=0, k=.46):
    p = [(x + (r if i % 2 == 0 else r * k) * math.sin(math.radians(i * 36 + rot)), y - (r if i % 2 == 0 else r * k) * math.cos(math.radians(i * 36 + rot))) for i in range(10)]
    return 'M' + 'L'.join(f'{n1(a)} {n1(b)}' for a, b in p) + 'Z'


def frechas(w, h):
    """Impresión «este lado arriba»."""
    u = w / 280
    x, y = w / 2 - 20 * u, -28 * u
    return liña(f'M{n1(x - 60 * u)} {n1(y)}v{n1(-38 * u)}m{n1(-11 * u)} {n1(13 * u)} {n1(11 * u)} {n1(-14 * u)} {n1(11 * u)} {n1(14 * u)}M{n1(x - 22 * u)} {n1(y)}v{n1(-38 * u)}m{n1(-11 * u)} {n1(13 * u)} {n1(11 * u)} {n1(-14 * u)} {n1(11 * u)} {n1(14 * u)}M{n1(x - 76 * u)} {n1(y + 7 * u)}h{n1(72 * u)}', CART_F, n1(6 * u))


def caixa(w=230, h=160, esq=0, der=None, dentro='', cara='', cls='caixa-c', mollada=False, buracos=(), d=None, interior=CART_D, impresa=True):
    der = esq if der is None else der
    d = d or w * .11
    e = w * .06
    s = P(f'M{-w / 2} {-h}L{n1(-w / 2 + e)} {n1(-h - d)}H{n1(w / 2 - e)}L{w / 2} {-h}V{n1(-h + 9)}H{-w / 2}Z', interior, ' class="fondo"')
    datos = f' data-w="{w}" data-h="{h}" data-d="{n1(d)}" data-e="{n1(e)}"'
    sol = P(solapa_d(-1, w, h, esq, d, e), CART_E if esq > 40 else CART_C, f' class="solapa" data-lado="-1"{datos}')
    sol += P(solapa_d(1, w, h, der, d, e), CART_C, f' class="solapa" data-lado="1"{datos}')
    s += sol + g(dentro, 'dentro') if dentro and esq > 90 else (g(dentro, 'dentro') if dentro else '') + sol
    s += R(-w / 2, -h, w, h, CART, 5)
    if mollada:
        s += P(f'M{-w / 2} -5V{n1(-h * .3)}q{n1(w * .08)} {n1(-h * .09)} {n1(w * .17)} 0t{n1(w * .2)} {n1(h * .03)} {n1(w * .2)} {n1(-h * .05)} {n1(w * .22)} {n1(h * .02)} {n1(w * .21)} {n1(-h * .04)}V-5a5 5 0 0 1-5 5H{-w / 2 + 5}a5 5 0 0 1-5-5Z', CART_E, ' opacity=".55"')
    s += P(f'M{-w / 2} {-h}h{w}v7h{-w}Z', CART_F) if max(esq, der) > 0 else P(f'M{-w / 2 + 4} {-h}h{w - 8}v4h{-w + 8}Z', CART_E, ' opacity=".7"')
    s += R(n1(-w * .064), -h, n1(w * .128), n1(h * .38), CINTA) + (frechas(w, h) if impresa else '')
    s += liña(f'M{-w / 2 + 9} -12v{n1(-h * .16)}', CART_C, 4)
    if buracos:
        s += ''.join(P(estrela(x, y, r, a), CART_D, ' class="buraco"') for x, y, r, a in buracos)
    return g(s + cara, cls)


# ---------- A gaivota ----------
N_PLUMAS = 26


def _silueta(puntos, cx, cy, n):
    """Raio dunha silueta (polígono) vista desde un centro, en n direccións."""
    r = []
    for k in range(n):
        a = 2 * math.pi * k / n
        dx, dy, mellor = math.cos(a), math.sin(a), 8
        for (x1, y1), (x2, y2) in zip(puntos, puntos[1:] + puntos[:1]):
            ex, ey = x2 - x1, y2 - y1
            det = dx * -ey + dy * ex
            if abs(det) < 1e-9:
                continue
            t = ((x1 - cx) * -ey + (y1 - cy) * ex) / det
            u = (dx * (y1 - cy) - dy * (x1 - cx)) / det
            if t > 0 and -1e-6 <= u <= 1 + 1e-6:
                mellor = max(mellor, t)
        r.append(mellor)
    return r


def _bezier(d):
    """Mostrea un camiño sinxelo (M, C, L absolutos) como polígono."""
    t = [float(v) if re.match(r'-?[\d.]', v) else v for v in re.findall(r'[MCLZ]|-?[\d.]+', d)]
    pts, i, x, y = [], 0, 0, 0
    while i < len(t):
        c = t[i]
        i += 1
        if c in 'ML':
            while i < len(t) and not isinstance(t[i], str):
                x, y = t[i], t[i + 1]
                pts.append((x, y))
                i += 2
        elif c == 'C':
            while i < len(t) and not isinstance(t[i], str):
                x1, y1, x2, y2, x3, y3 = t[i:i + 6]
                for k in range(1, 13):
                    u = k / 12
                    v = 1 - u
                    pts.append((v ** 3 * x + 3 * v * v * u * x1 + 3 * v * u * u * x2 + u ** 3 * x3, v ** 3 * y + 3 * v * v * u * y1 + 3 * v * u * u * y2 + u ** 3 * y3))
                x, y = x3, y3
                i += 6
    return pts


CENTRO = (2, -98)


def _plumaxes():
    mollada = _bezier('M-92-54C-68-74-54-92-28-100C-6-108 8-114 14-132C18-146 20-158 24-170L52-170C54-150 54-132 48-112C42-84 28-58 4-50C-20-44-54-48-92-54Z')
    n = N_PLUMAS
    a = random.Random(11)
    base_m = _silueta(mollada, *CENTRO, 2 * n)
    r_m = [(base_m[2 * k], base_m[2 * k + 1] + (12 if k in (6, 8, 10) else 0)) for k in range(n)]
    r_f = []
    for k in range(n):
        ang = 2 * math.pi * (2 * k + 1) / (2 * n)
        rb = 78 + 5 * math.cos(ang - .3) + a.uniform(-3, 3)
        rt = rb + a.uniform(15, 24)
        if math.sin(ang) > .8:
            rb, rt = rb - 12, rb - 2
        r_f.append((rb, rt))
    return r_m, r_f


R_MOL, R_FOFA = _plumaxes()


def pluma_d(nivel):
    """Contorno das plumas: 0 empapada, 1 esponxada."""
    n, (cx, cy) = N_PLUMAS, CENTRO
    p = lambda r, a: f'{n1(cx + r * math.cos(a))} {n1(cy + r * math.sin(a))}'
    mix = lambda u, v: u + (v - u) * nivel
    s = ''
    for k in range(n):
        a0, a1, a2 = (2 * math.pi * (2 * k + i) / (2 * n) for i in (0, 1, 2))
        b0, t = (mix(R_MOL[k][i], R_FOFA[k][i]) for i in (0, 1))
        b2 = mix(R_MOL[(k + 1) % n][0], R_FOFA[(k + 1) % n][0])
        a1 += .07 * nivel
        c = .35 + .5 * nivel
        s += (f'M{p(b0, a0)}' if k == 0 else '') + f'Q{p(b0 + (t - b0) * c, a0 + (a1 - a0) * .28)} {p(t, a1)}Q{p(b2 + (t - b2) * c * .7, a1 + (a2 - a1) * .92)} {p(b2, a2)}'
    return s + 'Z'


PICO = P('M13 3 46 4Q47 13 37 14L17 15Z', MOST_E) + P('M14-11C32-13 50-9 54 1 55 7 52 11 49 9 46 5 34 6 13 6Z', MOST) + C(38, 9, 2.8, CORAL)
CRISTA = P('M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z', NATA, f' stroke="{NATA}" stroke-width="5" stroke-linejoin="round"')


def testa(estado='seca'):
    """Cabeza da gaivota. Orixe: centro da testa."""
    s = C(0, 0, 26, NATA) + PICO + C(-3, 11, 6.5, CORAL, ' opacity=".5"')
    if estado == 'mollada':
        s = liña('M-12-22q-14 2-20 13M-6-25q-12 4-20 5', NATA, 7) + s
        return s + C(9, -7, 6.2, T) + P('M.5-6a8.500 8.500 0 0 1 17 0Z'.replace('8.500', '8.5'), PLUMA) + liña('M.5-6h17', T, 2.6)
    if estado == 'resignada':
        return CRISTA + s + C(10, -8, 10.5, '#fff') + C(6, -5, 5.6, T) + P('M-1-8a11 11 0 0 1 22 0Z', PLUMA) + liña('M-1-8h22', T, 2.6)
    if estado == 'fofa':
        return CRISTA + s + C(10, -8, 10.5, '#fff') + C(12, -7, 5.8, T)
    return G(0, 2, CRISTA, .82) + s + C(9, -7, 5.2, T)


def patas(alto=50, x1=-14, x2=14):
    pe = lambda x: liña(f'M{x} {-alto}V-6', MOST, 7) + P(f'M{x - 14} 0Q{x - 3}-3 {x}-13 {x + 6}-4 {x + 17} 0Z', MOST)
    return pe(x1) + pe(x2)


ALA_M = P('M-104-46-86-60-78-46Z', T) + P('M-92-52C-66-76-40-94-8-100C4-88 0-70-18-62-40-54-64-50-92-52Z', PLUMA) + liña('M-60-64Q-36-70-20-82M-46-56q18-4 30-13', '#7f9d9f', 3)
ALA_F = P('M-60-104C-44-124-14-122-4-102-12-78-36-70-52-76l11-7-19-2 12-8Z', PLUMA)


def gaivota_mollada():
    return patas(56, -12, 12) + P(pluma_d(0), NATA) + ALA_M + G(40, -180, testa('mollada'))


def gaivota_fofa(cara='fofa'):
    raias = liña('M-20-160q-6 6-4 14M8-168q-4 6-1 13M-58-134q-3 7 2 13M30-52q6-3 8-10M-8-42q7 0 11-6M62-70q5-6 4-13', PLUMA, 3.5, ' opacity=".7"')
    return patas(30) + P(pluma_d(1), NATA) + raias + ALA_F + (G(32, -120, testa(cara)) if cara else '')


def corpo_gaivota(ala=True):
    s = P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA)
    if ala:
        s += P('M-134-88-98-84-104-68Z', T) + P('M-112-82C-66-96-10-94 24-70-4-50-58-50-112-82Z', PLUMA) + liña('M-70-74Q-36-66-8-70M-50-64q18 4 34 2', '#7f9d9f', 3)
    return s


def gaivota_c():
    """A gaivota do tellado da portada, máis de preto e aínda despeiteada."""
    return patas(44, -14, 12) + corpo_gaivota() + G(50, -106, testa())


def gaivota_voa():
    """Coas ás abertas, contenta."""
    ala = lambda: P('M0 0C-14-44-52-84-104-92-96-78-94-72-88-66-96-62-98-56-92-48-72-22-40 2-6 14Z', PLUMA) + P('M-104-92C-96-78-94-72-88-66L-122-76Z', T)
    return patas(44, -14, 12) + G(6, -86, ala(), flip=True, rot=14, cls='ala-tras') + corpo_gaivota(False) + G(0, -78, ala(), .98, rot=10, cls='ala-diante') + G(50, -106, testa())


# ---------- O cangrexo ----------
def cangrexo(olla=0, boca='sorriso', sube=0):
    """Orixe: centro da base. Mira de fronte e anda de lado."""
    pata = lambda m, d, i: g(liña(d, CORAL_E, 6.5), f'pata p{i}{m}')
    s = pata('e', 'M-26-22Q-50-32-56-3', 1) + pata('e', 'M-22-18Q-42-24-42-1', 2) + pata('e', 'M-30-28Q-62-42-70-10', 3)
    s += pata('d', 'M26-22Q50-32 56-3', 1) + pata('d', 'M22-18Q42-24 42-1', 2) + pata('d', 'M30-28Q62-42 70-10', 3)
    pinza = P('M-4 4C-22 2-26-20-12-32-10-22-6-18-1-16 1-24 6-30 13-32 21-16 14 4-4 4Z', CORAL)
    s += G(-34, -36, liña('M0 0Q-24 0-26-20', CORAL, 9) + G(-26, -22, pinza, rot=-14), cls='pinza esq') + G(34, -36, liña('M0 0Q24 0 26-20', CORAL, 9) + G(26, -22, pinza, flip=True, rot=14), cls='pinza der')
    s += liña('M-13-46v-18M13-46v-18', CORAL_E, 5.5)
    s += P('M-42-28C-42-56-20-60 0-60S42-56 42-28C42-10 22-4 0-4S-42-10-42-28Z', CORAL)
    s += ''.join(C(x, y, r, CORAL_E, ' opacity=".55"') for x, y, r in ((-24, -46, 3.4), (-14, -51, 2.4), (24, -46, 3.4), (15, -51, 2.4)))
    s += C(-13, -68, 12.5, CORAL) + C(13, -68, 12.5, CORAL) + C(-13, -68, 9, NATA) + C(13, -68, 9, NATA)
    s += g(C(-13 + olla, -67 - sube, 4.6, T) + C(13 + olla, -67 - sube, 4.6, T), 'meniñas')
    bocas = {'sorriso': liña('M-10-26q10 9 20 0', T, 3), 'triste': liña('M-9-20q9-8 18 0', T, 3), 'aberta': P('M-10-28h20a10 10 0 0 1-20 0Z', '#8e3b2a')}
    return s + (bocas[boca] if boca in bocas else g(bocas['triste'], 'boca-t') + g(bocas['sorriso'], 'boca-s'))


def maleta(aberta=False):
    """A maletiña do cangrexo. Orixe: centro da base."""
    if aberta:
        s = P('M-29-15-33-54Q-33-58-28-58H28Q33-58 33-54L29-15Z', MOST_E) + P('M-24-19-27-51H27L24-19Z', NATA) + liña('M-10-51v31M10-51v31', '#efdfb6', 2.5)
        s += G(-1, -26, R(-9, -17, 18, 17, CART_C, 2) + R(-6, -14, 12, 11, '#cfe3df', 1) + C(-1, -8, 2.6, CORAL) + C(3, -9, 1.8, NATA), rot=-5)
        return s + R(-29, -17, 58, 17, MOST, 4) + liña('M-17-17v17M17-17v17', MOST_E, 5) + C(0, -8, 2.6, CART_F)
    return (liña('M-9-36v-7q0-3 3-3h12q3 0 3 3v7', CART_F, 4.5) + R(-27, -37, 54, 37, MOST, 6) + liña('M-15-37v37M15-37v37', MOST_E, 5)
            + P('M-27-27v-4q0-6 6-6h4ZM27-27v-4q0-6-6-6h-4ZM-27-10v4q0 6 6 6h4ZM27-10v4q0 6-6 6h-4Z', CART_F) + P('M-6-15v-6l6-5 6 5v6Z', CORAL))


# ---------- Mar e noite ----------
def onda_d(y, amp, longo, x0=-1500, x1=2700, fondo=760):
    """Crista de onda periódica, para poder correla sen que se note a xunta."""
    n = round((x1 - x0) / longo)
    return f'M{x0} {y}q{n1(longo / 4)} {-amp * 2} {n1(longo / 2)} 0' + f't{n1(longo / 2)} 0' * (2 * n - 1) + f'V{fondo}H{x0}Z'


def balea(aceso=True, feliz=False):
    """A nai. Mira á dereita; orixe: centro, na liña da auga."""
    c, ventre, ollo = (TEAL, '#cfe3df', NATA) if aceso else ('#173540', '#1b3d48', '#fffaec')
    s = G(-150, 6, P('M-8 0C-10-30-2-46 0-62-30-60-52-76-54-100-32-102-12-94-1-78 8-98 30-108 54-104 50-80 30-64 14-62 12-44 14-24 22 0Z', c), rot=-8, cls='cola-b')
    s += P('M-118 4C-122-62-66-112 14-112C92-112 138-72 138-14L136 4Z', c)
    s += P('M20 4C28-26 76-34 138-22L136 4Z', ventre) + liña('M48 2v-19M72 2v-24M96 2v-25M118 2v-24', c, 3.5)
    if feliz:
        return s + liña('M61-60q13 11 26 0', T, 4) + liña('M56-40Q88-26 124-38', T, 4) + C(48, -44, 9, CORAL, ' opacity=".45"')
    s += g(C(74, -62, 13, ollo) + C(76, -61, 7, T), '' if aceso else 'pestanexa')
    return s + liña('M62-84q10-6 20-1', '#2f666c' if aceso else '#0f2a33', 4) + liña('M58-37Q92-30 124-36', T if aceso else '#0f2a33', 4)


def balea_cria(aceso=True, feliz=False):
    """A pequena: case toda ela é cabeza."""
    c, ventre = (AUGA, NATA) if aceso else ('#1d4450', '#22505d')
    s = G(-112, 6, P('M-8 0C-10-26-2-40 0-54-28-52-46-66-48-88-28-90-10-82-1-68 8-86 28-94 48-90 44-70 26-56 13-54 11-38 12-22 18 0Z', c), rot=-10, cls='cola-b')
    s += P('M-94 4C-100-68-48-116 18-116C82-116 118-74 118-14L116 4Z', c) + P('M10 4C18-24 66-32 118-20L116 4Z', ventre) + liña('M38 2v-17M60 2v-22M82 2v-23M102 2v-22', c, 3.5)
    if feliz:
        return s + liña('M42-58q15 13 30 0', T, 5) + liña('M52-34q18 12 38 0', T, 4.5) + C(36, -38, 10, CORAL, ' opacity=".5"')
    s += g(C(58, -60, 19, NATA) + C(63, -58, 10.5, T) + (C(67, -63, 3.4, NATA) if aceso else ''), '' if aceso else 'pestanexa')
    return s + (liña('M38-88q14-10 26-3', '#5f9599', 5) + liña('M64-28q13-9 26 0', T, 4.5) + P('M44-38c5 8 7 11 7 15a7 7 0 0 1-14 0c0-4 2-7 7-15Z', '#e8f3f1') if aceso else '')


def gorro_durmir():
    s = P('M-44 0C-40-48 4-66 44-52 78-40 88-14 86 10 76 14 72 10 70 2 60-18 46-22 40-20 44-12 46-6 46 0Z', CORAL)
    s += P('M-38-22Q0-42 58-42L68-32Q4-32-42-8ZM-22-42Q6-58 34-55L46-51Q8-52-30-34Z', NATA) + R(-50, -7, 100, 15, NATA, 7.5) + C(78, 14, 11, NATA)
    return s


BRAZOS = ('M-20-16C-50 4-88 6-106-12-116-24-108-38-96-32', 'M-24-24C-62-14-100-24-112-54-118-72-106-84-94-74', 'M-28-32C-62-34-88-58-88-92-88-110-74-116-67-104', 'M-32-42C-58-58-70-98-64-132-60-150-45-150-44-137')


CORPO_P = 'M-44-36C-56-100-34-134 0-134S56-100 44-36C38-8-38-8-44-36Z'


def ollos_polbo(estado):
    """asustado, aberto, medio ou durmido."""
    if estado == 'durmido':
        return liña('M-25-64q10 9 20 0M5-64q10 9 20 0', T, 3.8)
    r, m = {'asustado': (15.5, 4), 'aberto': (12, 5.4), 'medio': (12, 5.4)}[estado]
    s = C(-16, -66, r, NATA) + C(16, -66, r, NATA) + C(-14, -65, m, T) + C(18, -65, m, T)
    if estado == 'medio':
        s += P('M-29-65a13 13 0 0 1 26 0ZM3-65a13 13 0 0 1 26 0Z', '#e58f6f') + liña('M-28-65h24M4-65h24', T, 2.8)
    return s


def polbo(aceso=True, ollos='durmido', brazos=True, boca=True):
    c, c2 = ('#e58f6f', NATA) if aceso else ('#1b3a45', '#22454f')
    s = ''.join(liña(d, c, 16) for d in BRAZOS) + g(''.join(liña(d, c, 16) for d in BRAZOS), '', ' transform="scale(-1 1)"') if brazos else ''
    s += P(CORPO_P, c) + ''.join(C(x, y, r, c2, ' opacity=".55"') for x, y, r in ((-22, -112, 5), (-8, -120, 3.5), (25, -107, 4)))
    s += C(-31, -50, 6.5, CORAL, ' opacity=".6"') + C(31, -50, 6.5, CORAL, ' opacity=".6"') if aceso else ''
    return s + (ollos_polbo(ollos) if ollos else '') + (liña('M-7-45q7 6 14 0', T, 3.4) if aceso and boca else '')


def polbo_durmido():
    """Boiando de costas ao mundo, con gorro e abrazado á estrela que saíu da caixa."""
    c = '#e58f6f'
    s = ''.join(liña(d, c, 16) for d in ('M-26-22C-58-10-96-14-110-34-118-48-104-58-96-48', 'M26-22C58-10 96-14 110-34 118-48 104-58 96-48', 'M-20-14C-44 4-74 8-92 0', 'M20-14C44 4 74 8 92 0'))
    s += P(CORPO_P, c) + G(2, -112, gorro_durmir(), .84, rot=5) + C(-31, -50, 6.5, CORAL, ' opacity=".6"') + C(31, -50, 6.5, CORAL, ' opacity=".6"') + ollos_polbo('durmido')
    s += P(estrela(0, -22, 34, 8), CART, f' stroke="{CART}" stroke-width="7" stroke-linejoin="round"') + liña('M-13-14l24 5', CART_E, 3)
    return s + liña('M-40-34C-58-20-40-2-14-10', '#d97f60', 15) + liña('M40-34C58-20 38 0 12-6', '#d97f60', 15)


# ---------- O faro da gaivota ----------
def faro_c(alto=330, ancho=104, topo=66, aceso=False):
    """Orixe: centro da base da torre. Arriba queda a varanda, na altura -alto."""
    w0, w1 = ancho / 2, topo / 2
    x = lambda y: w0 + (w1 - w0) * y / alto
    banda = lambda a, b: P(f'M{n1(-x(a))} {-a}L{n1(-x(b))} {-b}H{n1(x(b))}L{n1(x(a))} {-a}Z', CORAL)
    s = P(f'M{-w0} 0L{-w1} {-alto}H{w1}L{w0} 0Z', '#eef0e6') + banda(alto * .2, alto * .4) + banda(alto * .6, alto * .8)
    s += P(f'M-15 0v-34a15 15 0 0 1 30 0V0Z', TEAL_E) + C(9, -20, 2.4, NATA) + R(-8, n1(-alto * .54), 16, 22, T, 8) + R(-7, n1(-alto * .92), 14, 20, T, 7)
    return s


# ---------- Toalla ----------
def toalla(w=190, h=120):
    s = P(f'M{-w / 2} {-h / 2}Q{-w / 4} {-h / 2 - 12} 0 {-h / 2}T{w / 2} {-h / 2 - 2}Q{w / 2 + 9} 0 {w / 2 - 4} {h / 2}Q{w / 4} {h / 2 + 14} 0 {h / 2 + 2}T{-w / 2 + 4} {h / 2}Q{-w / 2 - 9} 6 {-w / 2} {-h / 2}Z', NATA)
    for k in (-.36, -.24, .24, .36):
        s += liña(f'M{n1(w * k)} {n1(-h / 2 + 2)}Q{n1(w * k + 6)} 0 {n1(w * k)} {n1(h / 2 + 2)}', CORAL, 9, ' style="stroke-linecap:butt"')
    return s


# ====================== As láminas ======================
_id = iter(range(1, 999))
GOTAS = 'M22 18l-12 24M78 52l-15 30M132 20l-10 20M48 122l-11 22M112 128l-14 28M20 196l-14 28M84 210l-11 22M140 226l-13 26M54 262l-10 20'


ESTRELA_C = G(66, -92, P(estrela(0, 0, 17, 12), CART, f' stroke="{CART}" stroke-width="4" stroke-linejoin="round"') + liña('M-6 3l9 3', CART_E, 2.5))


def lamina(dentro, alt, accion=(300, 210, 600, 490)):
    """accion: o rectángulo que ten que verse sempre enteiro; conto.js achega o encadre ata el."""
    return f'<svg class="debuxo" data-accion="{" ".join(map(str, accion))}" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" role="img" aria-label="{alt}">{dentro}</svg>'


def choiva(x0, y0, x1, y1, preto=.5, lonxe=.26):
    """Dous planos de chuvia, coma os da portada da web."""
    i = next(_id)
    s = f'<pattern id="chove{i}" width="150" height="300" patternUnits="userSpaceOnUse">{liña(GOTAS, "#dcebe8", 2.6)}</pattern>'
    s += f'<pattern id="chove{i}b" width="150" height="300" patternUnits="userSpaceOnUse" patternTransform="scale(.6)"><use href="#chove{i}-d"/>{liña(GOTAS, "#dcebe8", 3.4)}</pattern>'.replace(f'<use href="#chove{i}-d"/>', '')
    r = lambda cls, ref, o: f'<rect class="{cls}" x="{x0}" y="{y0 - 300}" width="{x1 - x0 + 150}" height="{y1 - y0 + 300}" fill="url(#{ref})" opacity="{o}"/>'
    return s + r('cae lonxe', f'chove{i}b', lonxe) + r('cae', f'chove{i}', preto)


def recorta(forma, dentro):
    i = next(_id)
    return f'<clipPath id="corte{i}">{forma}</clipPath><g clip-path="url(#corte{i})">{dentro}</g>'


def chan(y=600, cor=MAD, zocalo=NATA):
    r = _r(3)
    taboas = ''.join(f'M{r.randint(-60, 160) + k * 210} {y + 34 + (k % 3) * 24}h{r.randint(60, 130)}' for k in range(-2, 8))
    return R(-1500, y - 16, 4200, 16, zocalo) + R(-1500, y, 4200, 260, cor) + R(-1500, y, 4200, 5, '#c08f4e') + liña(taboas, '#c08f4e', 3, ' opacity=".6"')


def _r(n):
    return random.Random(n)


def nena(s=1.62, esq=(-34, -64, -36, -50), der=(34, -64, 36, -50), antes=None, despois=None, extra='', por_diante=''):
    """A nena do moño. Dúas caras: antes e despois do xesto."""
    c = liña('M-10-40v30M10-40v30', CORAL_E, 15) + P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', T) + corpo(TEAL)
    c += extra + caras(-116, antes, despois) + brazo(-17, -80, *esq, TEAL, P1) + brazo(17, -80, *der, TEAL, P1) + por_diante
    return g(c, 'nena', f' transform="scale({s})"')


def caras(y, antes, despois, x=0):
    antes = antes or {}
    if despois is None:
        return G(x, y, cabeza(P1, 'mono', CAST, **antes))
    return G(x, y, cabeza(P1, 'mono', CAST, **antes), cls='antes') + G(x, y, cabeza(P1, 'mono', CAST, **despois), cls='despois')


def nena_sentada(esq, der, antes=None, despois=None, por_diante='', cruzada=True):
    s = P('M-40 0q-3-22 20-25h40q23 3 20 25Z', CORAL_E) + P('M-20-18V-54a20 17 0 0 1 40 0v36Z', TEAL)
    s += P('M-44 1v-9q0-8 9-8h11v17ZM44 1v-9q0-8-9-8H24v17Z', T)
    return s + caras(-91, antes, despois) + brazo(-17, -56, *esq, TEAL, P1) + brazo(17, -56, *der, TEAL, P1) + por_diante


def nena_busto(esq, der, antes=None, despois=None, por_diante=''):
    return P('M-22 0V-42a22 17 0 0 1 44 0V0Z', TEAL) + caras(-80, antes, despois) + brazo(-18, -44, *esq, TEAL, P1) + brazo(18, -44, *der, TEAL, P1) + por_diante


# ---------- A porta en arco ----------
VAN = (482, 718, 228, 600)
OLLO = (600, 400, 1000)


def arco(x0, x1, y0, y1):
    r = (x1 - x0) / 2
    return f'M{x0} {y1}V{y0 + r}a{r} {r} 0 0 1 {x1 - x0} 0V{y1}Z'


def folla_formas(dentro=True):
    """Cada peza da folla, en coordenadas da propia folla: u desde as bisagras, v a altura."""
    x0, x1, y0, y1 = VAN
    w, r = x1 - x0, (x1 - x0) / 2
    redondo = lambda cu, cv, rr, n=20: [(cu + rr * math.cos(2 * math.pi * k / n), cv + rr * math.sin(2 * math.pi * k / n)) for k in range(n)]
    cadro = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
    contorno = [(0, y1), (0, y0 + r)] + [(r - r * math.cos(math.pi * k / 16), y0 + r - r * math.sin(math.pi * k / 16)) for k in range(1, 16)] + [(w, y0 + r), (w, y1)]
    return [('canto', contorno, MOST_E, 12), ('folla-p', contorno, MOST, 0), ('panel', cadro(34, 456, 106, 568), MOST_E, 0), ('panel', cadro(130, 456, 202, 568), MOST_E, 0),
            ('marco-v', redondo(118, 352, 60), PAREDE, 0), ('vidro', redondo(118, 352, 47), CEO if dentro else '#f9cf74', 0), ('cruz', cadro(115, 305, 121, 399), PAREDE, 0), ('cruz', cadro(71, 349, 165, 355), PAREDE, 0), ('pomo', redondo(212, 440, 8, 12), NATA, 0)]


def proxecta(puntos, ang, grosor=0):
    a, (cx, cy, dist) = math.radians(ang), OLLO
    s = []
    for u, v in puntos:
        x, z = VAN[0] + u * math.cos(a) - grosor * math.sin(a), u * math.sin(a) + grosor * math.cos(a)
        k = dist / (dist - z)
        s.append(f'{n1(cx + (x - cx) * k)} {n1(cy + (v - cy) * k)}')
    return 'M' + 'L'.join(s) + 'Z'


def folla(ang=0, dentro=True):
    s = ''
    for cls, puntos, cor, grosor in folla_formas(dentro):
        uv = ' '.join(f'{n1(u)} {n1(v)}' for u, v in puntos)
        op = ' opacity=".38"' if cls == 'panel' else ''
        s += f'<path class="{cls}" fill="{cor}"{op} d="{proxecta(puntos, ang, grosor)}" data-uv="{uv}" data-g="{grosor}"/>'
    return g(s, 'folla3d', f' data-camara="{VAN[0]} {OLLO[0]} {OLLO[1]} {OLLO[2]}"')


def par_botas(c, c2):
    return P('M-30 0v-62h26v38q24 2 26 24Z', c) + R(-30, -62, 26, 9, c2) + P('M4 0v-62h26v38q24 2 26 24Z', c) + R(4, -62, 26, 9, c2)


def paraugas(c=AUGA):
    return P('M0 0-10-96Q0-106 10-96Z', c) + liña('M0-98v-24a9 9 0 0 0-18 0', NATA, 5)


def salpicaduras(puntos, cor='#dcebe8', w=2.6):
    return liña(''.join(f'M{x - 7} {y - 3}l-5-7M{x} {y - 5}v-9M{x + 7} {y - 3}l5-7' for x, y in puntos), cor, w)


# ---------- 0. Portada ----------
def l0(alt):
    r = _r(5)
    x0, x1, y0, y1 = VAN
    s = R(-1500, -900, 4200, 1600, MAR)
    pedras = ''.join(f'M{r.randint(-200, 1320)} {k * 47 + 20}h{r.randint(34, 74)}' for k in range(-14, 13) for _ in range(4))
    s += liña(pedras, '#30585f', 4)
    # fiestra acesa á dereita
    s += G(985, 372, R(-124, -112, 248, 224, PAREDE, 14) + recorta(R(-108, -96, 216, 192, '#000', 6), R(-108, -96, 216, 192, '#f9cf74') + grilanda(-112, 112, -78, 16, 7) + R(-108, 74, 216, 30, MAD) + G(-46, 82, tipi(False), .56) + G(58, 82, andel(), .84)) + liña('M0-96V96M-108-8H108', PAREDE, 9, ' style="stroke-linecap:butt"') + R(-134, 112, 268, 14, NATA, 6))
    s += G(985, 520, R(-112, -22, 224, 30, MAD_E, 6) + ''.join(P(f'M{x} -20q-16-20-4-38 10 10 8 24 4-22 18-24 2 20-12 38Z', (OLIVA, SALVIA, '#8fa56b')[k % 3]) for k, x in enumerate(range(-88, 100, 28))))
    # beirarrúa
    s += R(-1500, 618, 4200, 200, '#1d3d46') + R(-1500, 612, 4200, 9, '#3b6770') + liña('M-300 652h210M40 660h150M250 688h120M880 690h160M1010 652h140M1240 676h180M-60 690h120', '#17323a', 4)
    s += P(f'M{x0} 616H{x1}L930 760H270Z', LUZ, ' opacity=".2"')
    # canalón
    s += R(838, -900, 20, 1462, '#1d3d46') + liña('M848 556q0 30 26 34', '#1d3d46', 20) + R(832, 250, 32, 12, '#17323a', 4) + R(832, 470, 32, 12, '#17323a', 4)
    s += g(liña('M882 592q26 6 34 30M876 598q14 10 18 28', '#8fbdba', 7), 'chorro') + f'<ellipse cx="908" cy="640" rx="76" ry="10" fill="{AUGA}" opacity=".5"/>'
    # a porta
    s += P(arco(x0 - 22, x1 + 22, y0 - 22, y1), PAREDE) + P(arco(x0, x1, y0, y1), MOST_E) + folla(0, False)
    s += recorta(C(600, 352, 47, '#000'), grilanda(540, 660, 319, 9, 6) + G(612, 408, tipi(False), .3))
    s += liña('M600 305v94M553 352h94', PAREDE, 6, ' style="stroke-linecap:butt"')
    s += R(x0 - 44, y1 - 2, x1 - x0 + 88, 22, '#8d978f', 4)
    s += G(424, 384, R(-24, -17, 48, 34, NATA, 6) + f'<text y="8.500" text-anchor="middle" {SERIF} font-size="24" fill="{TEAL_E}">57</text>'.replace('8.500', '8.5'))
    s += G(790, 622, par_botas(CORAL, CORAL_E), .78) + G(446, 616, paraugas(), 1.05, rot=-9)
    # o felpudo e a caixa
    s += f'<ellipse cx="340" cy="668" rx="70" ry="10" fill="{AUGA}" opacity=".4"/>'
    s += P('M470 640H730L748 676H452Z', MAD_E) + liña('M480 649H720M474 662H728', MAD, 3.5, ' stroke-dasharray="10 9"')
    s += G(600, 664, G(0, 0, caixa(196, 136, mollada=True), cls='chouta'))
    s += choiva(-900, -900, 2100, 760, .42, .24)
    return lamina(s, alt, (420, 200, 360, 486))


# ---------- 1. Toc, toc, toc ----------
def l1(alt):
    x0, x1, y0, y1 = VAN
    s = R(-1500, -900, 4200, 1600, '#f7cdb8')
    s += grilanda(-60, 420, 112, 26, 9) + grilanda(420, 900, 112, 26, 9) + grilanda(900, 1380, 112, 26, 9)
    # colgadoiro
    s += R(36, 262, 250, 14, MAD_E, 7) + ''.join(C(x, 269, 7, NATA) for x in (80, 160, 240))
    s += G(98, 274, P('M-10 0Q0-8 10 0L38 40 24 58 26 156H-26L-24 58-38 40Z', MOST) + P('M-13 2Q0 24 13 2Q0-8-13 2Z', '#d99a24') + liña('M0 22V150', '#d99a24', 3) + ''.join(C(0, k, 3.5, NATA) for k in (52, 82, 112)))
    s += G(204, 274, mochila(TEAL, AUGA), 1.15).replace('translate(204 274)', 'translate(204 352)')
    s += chan()
    s += G(86, 622, par_botas(TEAL_E, MOST), .92) + G(190, 622, par_botas(MOST, MOST_E), .66)
    s += G(1044, 624, tipi(), 1.12) + G(1236, 630, aneis(), 1.1)
    # o que hai fóra
    casas = ''.join(G(x, 520, E.edificio(w, h, c, p, k, False, a, escuro='#234750')) for x, w, h, c, p, k, a in ((512, 74, 150, '#345f69', 4, 2, (1, 6)), (590, 66, 104, '#2f5963', 3, 2, (2,)), (668, 82, 176, '#345f69', 5, 2, (0, 5, 7)), (746, 60, 120, '#2f5963', 3, 2, ())))
    fora = R(400, 100, 400, 520, MAR) + casas.replace('#8d978f', '#3b6770') + R(400, 518, 400, 100, '#1d3d46') + P(f'M470 604H730L690 540H510Z', LUZ, ' opacity=".22"')
    fora += P('M508 566H692L706 594H494Z', MAD_E) + liña('M514 574H686M509 584H691', MAD, 3, ' stroke-dasharray="9 8"') + choiva(400, 180, 800, 620, .6, .34)
    fora += G(600, 588, G(0, 0, caixa(164, 114, mollada=True), cls='chouta'))
    s += P(arco(x0 - 22, x1 + 22, y0 - 22, y1), PAREDE) + recorta(P(arco(x0, x1, y0, y1), '#000'), fora)
    s += g(R(x0 - 6, y1 - 4, x1 - x0 + 12, 12, '#c08f4e', 3) + f'<ellipse class="charco" cx="612" cy="628" rx="106" ry="11" fill="{AUGA}" opacity=".8"/>', 'despois')
    s += folla(104)
    # os golpes
    raios = lambda x, y, f: liña(''.join(f'M{n1(x + f * a)} {n1(y + b)}l{n1(f * c)} {n1(d)}' for a, b, c, d in ((0, -16, -11, -9), (-5, 0, -14, 0), (0, 16, -11, 9))), '#a8432a', 5)
    s += g(ruido(394, 476, 'toc', 46, '#a8432a', -10, 'toc toc1') + ruido(376, 390, 'toc', 60, '#a8432a', 7, 'toc toc2') + ruido(396, 292, 'toc', 74, '#a8432a', -8, 'toc toc3'), 'antes tocs')
    # a nena
    barquiño = P('M-20-4H20L13 9H-13Z', CORAL) + P('M-1-34V-6H-18Z', NATA) + P('M3-28V-6H16Z', MOST)
    s += G(806, 648, nena(1.6, (-36, -78, -13, -98), (40, -66, 30, -44), dict(boca='o', dx=-5), dict(boca='o', dx=-5, rot=-6), por_diante=G(31, -43, barquiño, .74, rot=8)))
    # vento de fóra
    s += g(liña('M742 420q60-20 110 4t70-26M738 500q70-14 120 6', '#fffaec', 5, ' opacity=".8"'), 'refacho')
    return lamina(s, alt, (318, 200, 572, 500))


def pingas(x, y, puntos, cor='#cfe3df', t=1, cls='pingas'):
    """Gotas que saen disparadas: --x e --y é o que percorre cada unha."""
    s = ''
    for k, (dx, dy) in enumerate(puntos):
        a = math.degrees(math.atan2(dy, dx)) + 90
        s += f'<g style="--x:{dx}px;--y:{dy}px;--n:{k % 4}"><path d="M0-13C6-4 9 0 9 5A9 9 0 0 1-9 5C-9 0-6-4 0-13Z" fill="{cor}" transform="rotate({n1(a)}) scale({n1(t * (.7 + (k * 37 % 5) / 8))})"/></g>'
    return G(x, y, s, cls=cls)


ALGA_TOUCA = P('M14-196C12-214 34-222 50-214 66-212 72-198 66-188 60-192 56-200 46-200 38-202 30-196 28-186 32-172 26-162 22-150 18-138 24-128 18-118 8-122 12-138 8-150 4-162 14-172 12-184Z', ALGA) + P('M22-206C6-208-2-196 2-184 6-174-2-166-6-156-10-146-4-138-10-130-20-134-18-148-16-158-12-172-14-184-8-198-2-212 14-214 22-206Z', '#74884f') + liña('M22-206q14-6 32-2M14-180q2 14-3 26', '#74884f', 3)


# ---------- 2. Achís ----------
def l2(alt, achis='achís!'):
    s = R(-1500, -900, 4200, 1600, '#8fbdba')
    s += grilanda(-60, 420, 112, 26, 9) + grilanda(420, 900, 112, 26, 9) + grilanda(900, 1380, 112, 26, 9)
    s += G(168, 330, xanela(170, 160)) + G(1096, 612, libreria(), 1.16)
    s += chan()
    s += G(120, 638, cesto(), 1.25) + G(1236, 640, aneis(), 1.1) + G(236, 652, C(0, -20, 20, CORAL) + liña('M-18-24q18 9 36 0', NATA, 4))
    s += f'<ellipse cx="572" cy="648" rx="212" ry="23" fill="#cfe3df"/><ellipse cx="388" cy="676" rx="40" ry="8" fill="#cfe3df" opacity=".8"/>'
    dentro = recorta(P('M-500-900H500V-206H144V-3H-144V-206H-500Z', '#000'), g(G(-20, -52, gaivota_mollada() + ALGA_TOUCA, 1.66), 'asoma'))
    s += G(572, 648, g(caixa(302, 204, esq=124, dentro=dentro, mollada=True), 'chouta'), cls='treme')
    s += pingas(572, 430, ((-200, -90), (-140, -170), (-76, -210), (86, -205), (156, -160), (205, -80), (-236, -20), (236, -10), (18, -235)), '#e8f3f1', 1.25)
    s += G(812, 656, g(nena_sentada((-40, -44, -17, -68), (40, -44, 17, -68), dict(boca='o', dx=-6), dict(boca='aberta', dx=-6, rot=-7)), '', ' transform="scale(1.56)"'))
    s += ruido(388, 462, achis, 50, '#a8432a', -9, 'ruido-a a1') + ruido(792, 384, achis, 66, '#a8432a', 8, 'ruido-a a2') + ruido(398, 300, achis, 80, '#a8432a', -10, 'ruido-a a3')
    return lamina(s, alt, (330, 214, 554, 486))


# ---------- 3. A toalla ----------
def faro_lonxe(h=120, aceso=False):
    """O faro da gaivota visto de lonxe, sen acender."""
    c = ('#eef0e6', CORAL, '#fce6ad') if aceso else ('#8ba6a8', '#8f5f58', '#17323a')
    k = h / 170
    return G(0, 0, P('M-24 0-16-132h32L24 0Z', c[0]) + P('M-20.5-58h41L23-22h-46Z', c[1]) + P('M-17.5-104h35l2 26h-39Z', c[1]) + R(-24, -142, 48, 11, T, 3) + R(-12, -164, 24, 22, c[2]) + P('M-16-164q16-26 32 0Z', c[1]) + liña('M0-176v-10', T, 3), n1(k) if k == 1 else round(k, 3))


def l3(alt):
    s = R(-1500, -900, 4200, 1600, '#fce6ad')
    s += grilanda(-60, 420, 54, 30, 9) + grilanda(420, 900, 54, 30, 9) + grilanda(900, 1380, 54, 30, 9)
    # a fiestra grande, co faro apagado ao fondo
    vx, vy, vw, vh = 330, 204, 470, 282
    fora = R(vx, vy, vw, vh, MAR) + P(f'M{vx - 10} {vy + 236}q80-20 150-10t120 26H{vx + vw + 10}V{vy + vh}H{vx - 10}Z', '#1d3d46') + R(vx, vy + 246, vw, 60, '#234750') + P(f'M{vx - 10} {vy + 250}q50-42 120-36t110 40Z', '#17323a')
    fora += G(408, 424, faro_lonxe(150)) + liña(f'M610 {vy + 262}q9-9 18 0t18 0M700 {vy + 256}q9-9 18 0t18 0', '#3b6770', 3) + choiva(vx, vy, vx + vw, vy + vh, .5, .3)
    s += R(vx - 16, vy - 16, vw + 32, vh + 32, PAREDE, 16) + recorta(R(vx, vy, vw, vh, '#000', 6), fora) + liña(f'M724 {vy}V{vy + vh}', PAREDE, 10, ' style="stroke-linecap:butt"') + R(vx - 34, vy + vh + 12, vw + 68, 15, NATA, 7)
    # lámpada e cociña
    s += P('M116 286H252L330 600H38Z', NATA, ' opacity=".5"') + chan() + liña('M184 292V618', MAD_E, 8) + P('M146 222H222L256 296H112Z', CORAL) + P('M146 222H222L229 238H139Z', CORAL_E) + R(148, 614, 72, 12, MAD_E, 6)
    s += G(1074, 612, cocina() + G(-36, -156, vapor()), 1.1) + G(944, 640, tallo(TEAL), .01).replace('scale(0.01 0.01)', 'scale(0)')
    s += G(268, 652, coxin(TEAL, 150))
    s += f'<ellipse cx="560" cy="652" rx="176" ry="17" fill="{AUGA}" opacity=".75"/>'
    s += G(560, 650, caixa(236, 132, mollada=True))
    # a gaivota: o contorno das plumas debúxao conto.js segundo se vai secando
    wet = ' '.join(f'{n1(a)},{n1(b)}' for a, b in R_MOL)
    dry = ' '.join(f'{n1(a)},{n1(b)}' for a, b in R_FOFA)
    corpo_g = g(patas(56, -12, 12), 'patas') + f'<path class="pluma" d="{pluma_d(1)}" fill="{NATA}" data-c="{CENTRO[0]} {CENTRO[1]}" data-mol="{wet}" data-fofa="{dry}"/>'
    corpo_g += g(ALA_M, 'ala-m') + g(liña('M-20-160q-6 6-4 14M8-168q-4 6-1 13M-58-134q-3 7 2 13M30-52q6-3 8-10M-8-42q7 0 11-6M62-70q5-6 4-13', PLUMA, 3.5, ' opacity=".7"') + ALA_F, 'ala-f')
    corpo_g += G(0, 0, G(32, -120, testa('mollada')), cls='testa-m') + G(0, 0, G(32, -120, testa('fofa')), cls='testa-f')
    s += G(566, 506, g(corpo_g, 'gaivota-seca'), 1.2, flip=True)
    s += pingas(560, 380, ((-190, -60), (-150, -130), (-60, -170), (60, -180), (150, -120), (190, -40), (-200, 40), (120, 60)), '#cfe3df', 1.3)
    # a nena e a toalla
    s += G(856, 656, nena(1.62, (-44, -92, -66, -104), (-6, -62, -58, -66), dict(boca='sorriso', dx=-6), dict(boca='aberta', dx=-6, rot=-5)))
    s += G(700, 520, G(0, 0, toalla(120, 128)), cls='toalla')
    s += G(856, 656, C(-66, -104, 7.5, P1) + C(-58, -66, 7.5, P1), 1.62)
    return lamina(s, alt, (364, 208, 552, 492))


# ---------- 4. O barco ----------
def _sen_grupo(s, inicio):
    """Quita un <g ...>…</g> enteiro a partir da súa etiqueta de apertura."""
    a = s.index(inicio)
    n, i = 0, a
    for m in re.finditer(r'<g[ >]|</g>', s[a:]):
        n += 1 if m[0] != '</g>' else -1
        if n == 0:
            i = a + m.end()
            break
    return s[:a] + s[i:]


def cee():
    """A mesma rúa do porto de Contacto, de día e vista desde o mar. O faro da gaivota non está aí."""
    s, y = E.cidade(False)
    s = _sen_grupo(s, '<g transform="translate(1392 ')
    return re.sub(r'<path d="M1250 [^>]*/>', '', s)


def nube(x, y, s=1, c=NATA):
    return G(x, y, P('M-86 0C-104-2-104-28-82-30-80-54-44-62-30-44-14-70 34-66 36-38 58-50 84-34 76-14 92-12 90 0 80 0Z', c), s)


def ondas_trazo(y, paso, cor, x0=-600, x1=1800, w=4, op=1, dy=22):
    return liña(''.join(f'M{x} {y + (k % 3) * dy}q10-10 20 0t20 0' for k, x in enumerate(range(x0, x1, paso))), cor, w, f' opacity="{op}"')


def l4(alt):
    s = R(-1500, -900, 4200, 1600, '#cfe3df') + C(842, 268, 46, '#fce6ad')
    s += g(nube(212, 300, 1) + nube(1010, 262, 1.15) + nube(460, 120, 1.1) + nube(800, 70, .9), 'nubes')
    s += g(G(0, 0, P('M-160 6q60-34 150-34t190 34Z', '#79aaab') + G(8, -22, faro_lonxe(104))), 'illa', ' transform="translate(1040 440)"')
    s += G(600, 440, g(G(-88, -178, cee(), .5), 'cee'))
    s += R(-1500, 436, 4200, 400, '#79aaab') + ondas_trazo(458, 170, '#cfe3df', w=3, op=.8, dy=14)
    s += g(P(onda_d(528, 7, 150), '#5f9599'), 'corre c1')
    tea = g(toalla(196, 122), 'vela-toalla')
    barco = G(6, 0, liña('M0-120V-424', MAD_E, 9) + liña('M-96-396H100', MAD_E, 7) + G(2, -330, tea) + ''.join(R(x - 5, -404, 10, 20, c, 3) for x, c in ((-82, TEAL), (2, MOST), (86, TEAL))) + g(P('M2-426l58 14-58 16Z', CORAL), 'grimpola'))
    gente = G(-62, -128, g(nena_busto((-40, -40, -46, -64), (34, -34, 40, -50), dict(boca='sorriso', dx=4), dict(boca='aberta', dx=-5, rot=-4)), '', ' transform="scale(1.52)"'), cls='')
    gente += G(66, -112, gaivota_c(), 1.05)
    s += G(596, 652, g(caixa(270, 158, esq=140, dentro=barco + gente), 'abanea'), cls='avanza')
    s += g(P(onda_d(622, 10, 190), TEAL) + ondas_trazo(656, 190, '#5f9599', x0=-1500, x1=2700, w=4, dy=0), 'corre c2') + g(P(onda_d(672, 12, 240), TEAL_E), 'corre c3')
    s += g(liña('M250 300q70-34 150-8t120-34q26-20 6-34t-30 10M300 372q80-22 170 0M210 424q60 20 140-4t96-10', NATA, 7), 'sopro')
    return lamina(s, alt, (352, 196, 538, 504))


# ---------- 5. Do revés ----------
def peixe(c=CORAL):
    return P('M-30 0C-14-22 16-22 32-2 16 18-14 18-30 0Z', c) + P('M-26 0-48-15-44 0-48 15Z', c) + C(16, -5, 3.4, T) + liña('M2-10q7 9 0 18', NATA, 3)


def rocha(d, cor='#1d3d46', beira='#30585f'):
    return P(d, cor) + liña(d.split('L')[0], beira, 7)


def mexillons(puntos):
    return ''.join(f'<path d="M0 0C-7-8-6-20 1-24 8-20 9-8 5 0Z" fill="{NOITE}" transform="translate({x} {y}) rotate({r})"/>' for x, y, r in puntos)


def l5(alt):
    s = R(-1500, -900, 4200, 1600, CEO)
    s += g(nube(240, 150, 1.9, '#2f5963') + nube(620, 96, 2.1, '#345f69') + nube(1010, 170, 2, '#2f5963') + nube(860, 268, 1.1, '#345f69'), 'nubes')
    s += R(-1500, 470, 4200, 400, MAR) + ondas_trazo(492, 150, '#47737c', w=3.5, dy=18)
    onda = P('M-1500 800V452C-900 452-420 470-190 430 20 394 150 318 236 262 326 204 446 190 516 236 566 270 574 322 546 356 548 316 512 294 474 300 404 310 366 382 372 462 380 556 452 622 560 660V800Z', TEAL)
    onda += liña('M-120 470C60 440 170 372 262 304 330 256 420 236 476 254', AUGA, 13, ' opacity=".75"') + liña('M-60 552C80 520 180 440 270 356 318 312 366 288 418 284', AUGA, 11, ' opacity=".5"') + liña('M70 640C150 590 230 520 300 420M210 690C260 640 300 580 330 510', AUGA, 10, ' opacity=".4"')
    onda += ''.join(C(x, y, r, NATA) for x, y, r in ((226, 262, 15), (258, 240, 20), (298, 220, 24), (344, 206, 26), (392, 200, 28), (440, 206, 28), (484, 222, 27), (520, 248, 26), (544, 282, 24), (552, 318, 20), (546, 348, 14), (508, 294, 15), (478, 296, 11)))
    onda += ''.join(C(x, y, r, NATA) for x, y, r in ((590, 262, 9), (612, 300, 6), (578, 356, 7), (566, 214, 7), (604, 226, 5), (560, 388, 5)))
    s += g(onda, 'ondona')
    s += rocha('M352 800C360 706 380 644 426 628 520 604 620 622 700 616 790 606 872 612 908 640 944 672 956 720 962 800L352 800Z')
    s += mexillons(((440, 660, -20), (454, 664, 4), (468, 660, 26), (842, 656, -14), (856, 661, 10), (870, 657, 26)))
    espuma = ''.join(C(x, y, r, NATA) for x, y, r in ((316, 676, 13), (340, 666, 19), (370, 662, 23), (402, 672, 18), (424, 682, 12), (912, 680, 13), (938, 668, 19), (968, 664, 22), (996, 674, 17), (1018, 684, 11)))
    beira_mar = g(g(espuma) + P(onda_d(680, 6, 150), '#234750') + ondas_trazo(692, 220, '#47737c', w=3.5, dy=0), 'preto')
    s += g(choiva(-600, -300, 1800, 760, .5, .3), 'antes')
    # debaixo do tellado non chove
    seco = '<path clip-rule="evenodd" d="M-1500-900H2700V800H-1500ZM404 456 518 304H742L856 456 826 630H440Z"/>'
    s += g(recorta(seco, choiva(-600, -300, 1800, 760, .5, .3)), 'despois')
    s += g(liña('M618 622V330', MAD_E, 10), 'despois pau')
    s += G(526, 624, g(nena_sentada((-34, -34, -20, -16), (36, -30, 28, -12), dict(boca='o', dx=5, ollos='abertos'), dict(boca='sorriso', dx=6)) + G(-14, -122, P(estrela(0, 0, 13, 12), CORAL, f' stroke="{CORAL}" stroke-width="6" stroke-linejoin="round"') + C(-3, -1, 1.8, CORAL_E) + C(3, 2, 1.8, CORAL_E), cls='antes'), '', ' transform="scale(1.48)"'))
    mol = P(pluma_d(0), NATA) + ALA_M
    s += G(670, 621, g(g(patas(56, -12, 12), 'patas-5') + mol + G(40, -180, testa('mollada'), cls='antes') + G(40, -180, testa(), cls='despois') + g(ALGA_TOUCA, 'antes'), 'senta'), 1.04, flip=True)
    # a caixa: primeiro chea de auga, despois tellado
    auga = g(P('M-108-138-96-152Q0-166 96-152L108-138Q60-128 0-132-70-128-108-138Z', AUGA) + liña('M-60-146q9-8 18 0t18 0', NATA, 3) + G(34, -148, g(peixe(MOST), '', ' transform="rotate(118)"')) + P('M-115-132q-8 40-2 62 8-20 6-60ZM106-134q12 34 6 84 12-30 9-84Z', AUGA), 'antes auga-c')
    s += g(caixa(230, 138, esq=157, cara=auga, mollada=True), 'vira')
    s += G(790, 470, g(peixe(MOST), ''), cls='peixe-voa') + pingas(752, 440, ((-120, -110), (-70, -170), (0, -190), (70, -170), (130, -100), (160, -30), (-160, -40)), '#8fbdba', 1.4)
    s += g(salpicaduras(((534, 292), (590, 292), (668, 292), (726, 292))) + g(liña('M405 476v15M856 476v15M411 540v11M850 552v11', '#dcebe8', 5), 'pinga-beira'), 'despois')
    molla = liña('M-46-6v9M-20 0v8M30-1v9M50-8v8', '#8fbdba', 4) + P('M-30-58c4 6 5 8 5 11a5 5 0 0 1-10 0c0-3 1-5 5-11ZM22-40c3 5 4 7 4 9a4 4 0 0 1-8 0c0-2 1-4 4-9Z', '#e8f3f1')
    s += f'<ellipse class="despois" cx="772" cy="630" rx="96" ry="7" fill="{AUGA}" opacity=".45"/>'
    s += g(G(746, 628, g(cangrexo(-3, 'muda') + G(92, 1, maleta(), 1.02, rot=4) + g(molla, 'molla-c'), 'paso', '') , .98), 'chega') + beira_mar
    return lamina(s, alt, (400, 206, 512, 494))


# ---------- 6. Estrelas ----------
def astro(x, y, r=9, c='#fbe3a0'):
    k = r / 3
    return P(f'M{n1(x)} {n1(y - r)}l{n1(k)} {n1(2 * k)} {n1(2 * k)} {n1(k)}-{n1(2 * k)} {n1(k)}-{n1(k)} {n1(2 * k)}-{n1(k)}-{n1(2 * k)}-{n1(2 * k)}-{n1(k)} {n1(2 * k)}-{n1(k)}Z', c)


CONSTELACIONS = (
    # casa, barco, papaventos, peixe, paraugas, gaivota: puntos e liñas
    (((-30, 32), (-30, -6), (0, -34), (30, -6), (30, 32)), ((0, 1, 2, 3, 4, 0),)),
    (((-38, 12), (-20, 34), (22, 34), (40, 12), (0, 12), (0, -36), (26, 0)), ((0, 1, 2, 3, 0), (4, 5, 6))),
    (((0, -40), (25, -10), (0, 34), (-25, -10), (14, 50)), ((0, 1, 2, 3, 0), (2, 4))),
    (((-38, 2), (-6, -20), (24, 0), (-6, 22), (42, -18), (42, 18)), ((0, 1, 2, 3, 0), (2, 4, 5, 2))),
    (((-36, -2), (-20, -28), (0, -36), (20, -28), (36, -2), (0, -2), (0, 32), (13, 36)), ((0, 1, 2, 3, 4, 0), (5, 6, 7))),
    (((-42, -12), (-20, -26), (0, -4), (20, -26), (42, -12), (0, 12)), ((0, 1, 2, 3, 4), (2, 5))),
)
CEOS = ((342, 352), (424, 260), (534, 284), (662, 274), (774, 264), (860, 356))
BURACOS = ((-96, -140, 21, -10), (-54, -94, 24, 8), (-94, -46, 19, 20), (58, -142, 22, 14), (4, -58, 23, -6), (98, -106, 20, -16))
CAIXA6 = (624, 640)


def l6(alt):
    r = _r(21)
    s = R(-1500, -900, 4200, 1600, NOITE)
    s += R(-1500, 540, 4200, 300, '#0f2a34') + ondas_trazo(560, 190, '#1d414c', w=3.5, dy=20)
    s += P('M930 542q80-34 190-30t240 30Z', '#0c2129') + G(1096, 520, faro_c(96, 34, 22)).replace('#eef0e6', '#2b4d56').replace(CORAL, '#1d3d46').replace(TEAL_E, '#17323a') + G(1096, 424, R(-17, -5, 34, 7, '#17323a', 2) + R(-8, -20, 16, 16, '#17323a') + P('M-12-19q12-17 24 0Z', '#1d3d46'))
    grupos, apagadas = '', ''
    bx, by = CAIXA6
    for k, ((cx, cy), (pts, liñas)) in enumerate(zip(CEOS, CONSTELACIONS), 1):
        hx, hy, hr, _ = BURACOS[(0, 1, 2, 3, 4, 5)[k - 1]]
        px, py = bx + hx, by + hy
        ang = math.atan2(cy - py, cx - px)
        nx, ny = -math.sin(ang), math.cos(ang)
        feixe = P(f'M{n1(px + nx * 9)} {n1(py + ny * 9)}L{n1(cx + nx * 62 + math.cos(ang) * 60)} {n1(cy + ny * 62 + math.sin(ang) * 60)}L{n1(cx - nx * 62 + math.cos(ang) * 60)} {n1(cy - ny * 62 + math.sin(ang) * 60)}L{n1(px - nx * 9)} {n1(py - ny * 9)}Z', '#fce6ad', ' opacity=".17" class="raio-e"')
        lin = liña(''.join('M' + 'L'.join(f'{cx + pts[i][0]} {cy + pts[i][1]}' for i in l) for l in liñas), '#fbe3a0', 2.4, ' opacity=".45"')
        soltas = [(r.randint(292, 908), r.randint(12, 180)) for _ in range(4)] + [(r.randint(-90, 270), r.randint(214, 470)) for _ in range(3)] + [(r.randint(930, 1290), r.randint(214, 400)) for _ in range(3)]
        grupos += g(feixe + g(lin + ''.join(astro(cx + x, cy + y, 9 + (i * 5 + k) % 4) for i, (x, y) in enumerate(pts)) + ''.join(astro(x, y, 5 + (i + k) % 4) for i, (x, y) in enumerate(soltas)), 'ceo-e'), f'desde desde{k}')
        apagadas += ''.join(C(cx + x, cy + y, 2.4, '#3b6770') for x, y in pts) + ''.join(C(x, y, 1.8, '#30585f') for x, y in soltas)
    s += apagadas
    s += rocha('M250 780C262 706 292 660 346 646 440 628 520 642 600 640 700 636 800 630 872 648 920 662 946 716 958 780L250 780Z', '#1b3a44', '#2b4d56')
    s += mexillons(((330, 690, -18), (344, 694, 6), (358, 690, 24), (880, 688, -12), (894, 693, 12))).replace(NOITE, '#0c2129')
    luz = P('M-5-232-46-420H46L5-232Z', '#fce6ad', ' opacity=".2"')
    marcas = ''.join(P(estrela(x, y, q, a), 'none', f' stroke="{CART_F}" stroke-width="3" stroke-linejoin="round" opacity=".8" class="marca-e m{k}"') for k, (x, y, q, a) in enumerate(BURACOS, 1))
    marcas += ''.join(f'<g class="desde desde{k}"><path class="burato" style="transform-origin:{x}px {y}px" d="{estrela(x, y, q + 2, a)}" fill="#fff3cb" stroke="#fbd36b" stroke-width="4" stroke-linejoin="round"/></g>' for k, (x, y, q, a) in enumerate(BURACOS, 1))
    s += G(bx, by, g(luz + caixa(270, 184, esq=17, interior='#fbd36b', cara=marcas), 'chouta'))
    s += grupos
    # o polbo, detrás da gaivota: só se lle ven os ollos ata que hai luz
    olla = lambda e, cls: g(ollos_polbo(e), cls)
    medo = g(P(CORPO_P, '#1b3a45') + ''.join(liña(d, '#1b3a45', 16) for d in ('M-30-34C-52-24-50-2-28-2', 'M30-34C52-24 50-2 28-2')), 'escuro')
    calma = g(''.join(liña(d, '#e58f6f', 16) for d in ('M-28-30C-48-24-54-2-36 2', 'M-20-18C-34 2-20 8-4 4')) + polbo(True, None, False, False), 'claro')
    s += G(356, 646, g(medo + calma + g(liña('M-6-42q3-5 6 0t6 0', NATA, 3.2), 'boca-medo') + g(liña('M-7-44q7 6 14 0', T, 3.4), 'boca-calma') + olla('asustado', 'ol0') + olla('aberto', 'ol2') + olla('medio', 'ol4') + olla('durmido', 'ol6'), 'encolle'), .98)
    s += G(448, 652, g(gaivota_fofa(None) + G(32, -120, testa('fofa'), cls='antes') + G(32, -120, testa('resignada'), cls='despois'), 'bafo'), .7)
    abrazo = lambda d, n: f'<path class="abrazo b{n}" d="{d}" fill="none" stroke="{("#e58f6f", "#d97f60", "#e58f6f")[n - 1]}" stroke-width="15" stroke-linecap="round" pathLength="1"/>'
    s += abrazo('M358 618C388 654 444 660 490 634 506 624 500 606 488 612', 1) + abrazo('M362 596C392 624 434 630 470 616 484 608 478 594 468 599', 2) + abrazo('M368 556C388 516 424 498 460 510 474 516 470 532 458 528', 3)
    s += g(ruido(338, 486, 'z', 34, '#8fbdba', -8, 'zz z1') + ruido(362, 460, 'z', 42, '#8fbdba', 6, 'zz z2') + ruido(334, 428, 'z', 52, '#8fbdba', -6, 'zz z3'), 'despois')
    s += G(828, 654, g(nena_sentada((-40, -46, -52, -62), (36, -34, 30, -14), dict(boca='sorriso', dx=-6), dict(boca='sorriso', dx=-6, rot=-7), G(-52, -62, liña('M0 6-14-18', MAD_E, 6), cls='antes')), '', ' transform="scale(1.46)"'))
    s += G(566, 692, G(66, -4, maleta(), .9, rot=6) + cangrexo(-4), .54)
    return lamina(s, alt, (286, 212, 610, 488))


# ---------- 7. O feixe ----------
FOCO = (424, 360)
# a cría, a nai, o polbo e a casa: a onde hai que apuntar
ALVOS = ((522, 654), (766, 498), (822, 640), (800, 348))

def feixe_d(ang, medio=7.5, longo=1700, x=FOCO[0], y=FOCO[1]):
    a, m = math.radians(ang), math.radians(medio)
    p = lambda t: f'{n1(x + longo * math.cos(t))} {n1(y + longo * math.sin(t))}'
    q = lambda t: f'{n1(x + 9 * math.cos(t))} {n1(y + 9 * math.sin(t))}'
    return f'M{q(a - math.pi / 2)}L{p(a - m)}L{p(a + m)}L{q(a + math.pi / 2)}Z'


def l7(alt, frases=None):
    r = _r(8)
    costa = 'M610 474C650 470 668 440 712 414 748 394 790 396 860 396 980 396 1040 380 1140 384 1500 388 2000 388 2700 388V474Z'
    fisterra = 'M476 470q34-26 62-22t40 22Z'
    casas = lambda c, on, esc: ''.join(G(x, 398, E.edificio(w, h, c, p, k, False, a if on else (), escuro=esc)) for x, w, h, p, k, a in ((922, 58, 92, 3, 2, (1,)), (988, 60, 124, 4, 2, (3, 4)), (1056, 56, 80, 3, 2, (0,)), (1122, 62, 136, 5, 2, (2, 7)), (1192, 60, 100, 3, 2, (5,)), (1262, 62, 122, 4, 2, (1, 6)), (1334, 60, 88, 3, 2, ())))
    defs = f'<defs><g id="a-cria">{balea_cria()}</g><g id="a-cria-x">{balea_cria(True, True)}</g><g id="a-nai">{balea()}</g><g id="a-nai-x">{balea(True, True)}</g><g id="a-polbo">{polbo_durmido()}</g><g id="a-casa">{casa_mini(.74)}</g></defs>'
    pos = (('cria', 520, 678, .4, 1), ('nai', 770, 530, .62, -1), ('polbo', 822, 674, .58, 1), ('casa', 800, 398, 1, 1))
    usa = lambda k, x='': f'<g transform="translate({pos[k][1]} {pos[k][2]}) scale({n1(pos[k][3] * pos[k][4]) if pos[k][3] == 1 else round(pos[k][3] * pos[k][4], 2)} {pos[k][3]})"><use href="#a-{pos[k][0]}{x}"/></g>'
    # noite pechada
    s = defs + R(-1500, -900, 4200, 1600, NEGRA) + R(-1500, 470, 4200, 400, '#0e2730') + ondas_trazo(498, 170, '#16353f', w=3.5, dy=30) + ondas_trazo(592, 210, '#16353f', w=4, dy=34)
    s += P(costa, '#112c35') + P(fisterra, '#112c35') + casas('#15333d', False, '#0f2a33').replace('#8d978f', '#1a3b46').replace('#8c4a3a', '#1a3b46')
    escura = casa_mini(.74, luz='#12303a')
    for a, b in ((PAREDE, '#1a3b46'), (NATA, '#183741'), (CORAL_E, '#15333d'), (CORAL, '#1d414c'), ('#dd8f2b', '#15333d'), (MAD_E, '#15333d')):
        escura = escura.replace(a, b)
    noite_p = polbo_durmido()
    for a, b in (('#e58f6f', '#1b3a45'), ('#d97f60', '#1f414c'), (CORAL, '#1f414c'), (NATA, '#22454f'), (CART_E, '#1b3a45'), (CART, '#22454f'), (T, '#0f2a33')):
        noite_p = noite_p.replace(a, b)
    s += g(G(520, 678, balea_cria(False), .4), 'sombra s0') + g(f'<g transform="translate(770 530) scale(-.62 .62)">{balea(False)}</g>', 'sombra s1') + g(G(822, 674, noite_p, .58), 'sombra s2') + g(G(800, 398, escura), 'sombra s3')
    # o mesmo mundo, con luz: só se ve dentro do feixe
    luz = R(-1500, -900, 4200, 1600, '#4b7781') + ''.join(nube(x, y, e, '#79aaab') for x, y, e in ((700, 262, .8), (980, 226, 1), (560, 180, .9), (840, 120, 1), (1240, 280, 1)))
    luz += R(-1500, 470, 4200, 400, TEAL) + ondas_trazo(498, 170, '#8fbdba', w=3.5, dy=30) + ondas_trazo(592, 210, '#8fbdba', w=4, dy=34)
    luz += P(fisterra, ALGA) + G(526, 450, faro_lonxe(38, True)) + P(costa, ALGA) + casas('#d9c3a0', True, '#5f8a8f')
    luz += G(934, 560, peixe(MOST), .8) + G(1080, 620, peixe(CORAL), .7, flip=True) + G(1010, 512, P('M-13 0-8-26H8L13 0Z', CORAL) + R(-10, -16, 20, 6, NATA) + liña('M0-26v-12', T, 3) + C(0, -41, 4, MOST))
    luz += ''.join(g(usa(k), f'lus l{k}') for k in range(4))
    s += f'<clipPath id="feixe-c"><path class="feixe-l" d="{feixe_d(-24)}"/></clipPath><g clip-path="url(#feixe-c)">{luz}</g><path class="feixe-l" d="{feixe_d(-24)}" fill="#fce6ad" opacity=".26"/>'
    # atopados: quedan visibles
    auga_l = lambda x, y, w: f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{n1(w * .13)}" fill="{TEAL_E}"/>' + liña(f'M{n1(x - w * .7)} {y + 4}q8-7 16 0t16 0M{n1(x + w * .36)} {y + 3}q8-7 16 0t16 0', AUGA, 3)
    s += g(P('M690 430C706 414 726 404 756 398 800 392 846 394 878 400 900 408 912 420 922 432 850 452 760 452 690 430Z', '#5d7a52') + usa(3), 'atopado a3')
    chafariz = lambda x, y, e: g(liña(f'M{x} {y}q-3-26-24-30M{x} {y}q3-26 24-30M{x} {y}v-34', '#cfe3df', 5), 'chafariz', f' style="transform-origin:{x}px {y}px"')
    s += g(g(g(usa(1), 'soa') + g(usa(1, '-x') + chafariz(766, 458, 1), 'xunta') + auga_l(780, 531, 114), 'nada nai'), 'atopado a1')
    s += g(g(g(usa(0), 'soa') + g(usa(0, '-x') + chafariz(524, 630, .6), 'xunta') + auga_l(518, 679, 58), 'nada cria'), 'atopado a0')
    s += g(usa(2) + auga_l(822, 676, 68) + ruido(860, 598, 'z', 22, '#8fbdba', 8, 'zz z1') + ruido(876, 574, 'z', 30, '#8fbdba', -6, 'zz z2'), 'atopado a2')
    s += g(casas('#234750', True, '#17323a').replace('#8d978f', '#2b4d56').replace('#8c4a3a', '#2b4d56'), 'despois vila-7')
    # o faro
    s += P('M-1500 800V640C-600 640 40 650 180 640 270 632 320 642 400 650 450 654 462 676 470 800Z', '#122f39') + liña('M-1500 640C-600 640 40 650 180 640 270 632 320 642 400 650 440 653 456 668 462 696', '#1d414c', 6)
    s += G(400, 650, faro_c(250, 96, 62))
    s += P('M400 400H440L452 650H400Z', T, ' opacity=".16"')
    s += R(306, 392, 188, 12, T, 4) + liña('M314 392V362M340 392V362M460 392V362M486 392V362M310 362H490', T, 4)
    s += G(334, 393, nena(.72, (-32, -96, -40, -120), (34, -78, 46, -88), dict(boca='sorriso', dx=6), dict(boca='aberta', dx=6)))
    s += liña('M352 392V322M448 392V322', T, 5)
    buratos = ''.join(P(estrela(x, y, q, a), '#fff3cb') for x, y, q, a in ((-27, -44, 7, -10), (-14, -27, 7, 8), (-29, -13, 6, 20), (22, -36, 12, 8), (8, -15, 7, -6), (30, -12, 6, 10)))
    s += G(400, 392, caixa(84, 58, impresa=False, cara=buratos))
    s += P('M338 322Q400 262 462 322Z', CORAL) + R(334, 318, 132, 9, CORAL_E, 4) + liña('M400 292V280', T, 5)
    s += G(466, 393, G(66, -4, maleta(), .9, rot=6) + cangrexo(4), .3) + G(398, 294, g(gaivota_c(), 'contenta'), .56)
    s += g(''.join(astro(r.randint(300, 900), r.randint(16, 190), 6 + k % 4) for k in range(14)) + ''.join(astro(r.randint(480, 1290), r.randint(208, 300), 5 + k % 4) for k in range(14)) + ''.join(astro(r.randint(-90, 280), r.randint(210, 460), 5 + k % 4) for k in range(9)), 'despois ceo-7')
    alvos = ' '.join(f'{x} {y}' for x, y in ALVOS)
    return lamina(s, alt, (290, 202, 610, 498)).replace('<svg ', f'<svg data-foco="{FOCO[0]} {FOCO[1]}" data-alvos="{alvos}" ', 1)


# ---------- 8. Case baleira ----------
def l8(alt):
    s = R(-1500, -900, 4200, 1600, '#dfe3c1')
    s += grilanda(-60, 420, 54, 30, 9) + grilanda(420, 900, 54, 30, 9) + grilanda(900, 1380, 54, 30, 9)
    # a fiestra: o faro acendido e a gaivota no seu sitio
    vx, vy, vw, vh = 316, 222, 222, 176
    fora = R(vx, vy, vw, vh, '#79aaab') + R(vx, vy + 118, vw, 60, TEAL) + P(f'M{vx - 10} {vy + 122}q60-30 118-24t70 24Z', '#2c515a')
    fora += G(392, 346, E.faro(82) + G(0, -86, gaivota(), .5)) + G(452, 372, balea(True, True), .13, flip=True) + G(424, 376, balea_cria(True, True), .08)
    s += R(vx - 14, vy - 14, vw + 28, vh + 28, PAREDE, 14) + recorta(R(vx, vy, vw, vh, '#000', 6), fora) + liña(f'M{vx + vw - 62} {vy}V{vy + vh}', PAREDE, 9, ' style="stroke-linecap:butt"') + R(vx - 26, vy + vh + 10, vw + 52, 13, NATA, 6)
    s += G(620, 268, reloxo(18, 40), .92)
    s += chan()
    # a toalla-vela, a secar
    s += liña('M-60 250Q110 282 262 246', MAD_E, 4) + G(120, 332, toalla(178, 124)) + R(38, 262, 10, 24, TEAL, 3) + R(190, 260, 10, 24, MOST, 3)
    s += G(60, 640, cesto(), 1.2) + G(1098, 624, tipi(), 1.1) + G(1240, 640, aneis(), 1.05)
    # a mesa da merenda
    vaso = P('M-14-40h28l-4 40h-20Z', '#eef5f3') + P('M-12.500-26h25l-2.500 24h-20Z'.replace('.500', '.5'), NATA)
    prato = f'<ellipse cy="-4" rx="44" ry="8" fill="{AUGA}"/>'
    s += G(772, 540, nena_busto((-46, -30, -22, -40), (42, -24, 30, -6), dict(boca='sorriso', dx=-6), dict(boca='o', dx=-7, rot=-6)) + liña('M-15-72.5q9-6 18 0', '#fff', 5), 1.52)
    s += G(772, 640, mesa(226, 104, CORAL))
    s += G(772, 530, G(-74, 0, prato + ''.join(C(x, -8, 2.4, CART_E) for x in (-22, -8, 4, 20))) + G(80, 0, vaso) + G(-34, -62, P('M-19-9H19V7Q0 13-19 7Z', '#c98f4f') + P('M-15-13H15V-7H-15Z', '#5d3b22'), rot=-10))
    s += G(772, 540, C(-22, -40, 7.5, P1) + C(30, -6, 7.5, P1), 1.52)
    # a caixa: a mesma, con todo o que lle pasou
    ocos = ((-88, -130, 21, -10), (-50, -84, 24, 8), (-90, -36, 18, 20), (56, -132, 22, 14), (6, -52, 22, -6), (90, -98, 20, -16))
    buracos = ''.join(P(estrela(x, y, q, a), CART_D) for x, y, q, a in ocos)
    ollo = lambda x, y, k: G(x, y, C(0, 0, 9.5, NATA) + C(1.5, .5, 4.8, T), cls=f'espreita e{k}')
    # con luz dentro, os buracos son fiestras: cortinas da toalla, un testo e unha cruz de paus
    cortina = lambda x, y, q: P(f'M{x - q} {n1(y - q * .72)}h{n1(q * .95)}q-2 {n1(q * .7)}-{n1(q * .95)} {n1(q * 1.15)}ZM{x + q} {n1(y - q * .72)}h-{n1(q * .95)}q2 {n1(q * .7)} {n1(q * .95)} {n1(q * 1.15)}Z', CORAL) + liña(f'M{x - q - 5} {n1(y - q * .72)}h{2 * q + 10}', MAD_E, 4)
    testo = lambda x, y: R(x - 20, y, 40, 5, MAD_E, 2.5) + P(f'M{x - 9} {y - 13}h18l-3 13h-12Z', CORAL_E) + liña(f'M{x} {y - 13}v-9', ALGA, 3) + C(x, y - 27, 5.5, MOST) + P(f'M{x} {y - 16}q-9-1-10-8 9 0 10 8ZM{x} {y - 16}q9-1 10-8-9 0-10 8Z', ALGA)
    fogar = ''.join(f'<g class="acende i{k}">{P(estrela(x, y, q, a), "#fbd36b")}</g>' for k, (x, y, q, a) in enumerate(ocos))
    fogar = g(fogar + g(cortina(-50, -84, 24) + cortina(56, -132, 22) + testo(6, -26) + testo(90, -76), 'enfeites'), 'fogar')
    calcetin = lambda x, y, c, r: G(x, y, P('M-4 0H5V11Q5 14 9 15T9 21H0Q-4 20-4 14Z', c) + P('M-4 0H5V4H-4Z', NATA) + R(-1.5, -5, 4, 8, MAD_E, 1), rot=r)
    corda = g(liña('M-176-272Q-4-238 166-278', MAD_E, 3) + ''.join(calcetin(x, y, c, r) for x, y, c, r in ((-138, -263, TEAL, 5), (-108, -258, CORAL, -4), (-78, -255, MOST, 3), (-48, -253, TEAL, -3), (40, -256, CORAL, 4), (70, -259, MOST, -5), (100, -263, TEAL, 3), (130, -268, CORAL, -3))), 'tendal')
    dentro = corda + recorta(P('M-500-900H500V-172H120V-3H-120V-172H-500Z', '#000'), g(G(84, -158, maleta(True), .98, rot=4), 'asoma-m') + g(G(-22, -122, cangrexo(-3, 'aberta'), 1.12), 'asoma-c'))
    corpo_c = caixa(250, 170, esq=116, der=112, dentro=dentro, mollada=True, cara=buracos + ollo(-50, -84, 1) + ollo(6, -52, 2) + fogar + P('M-118-168q10 22 2 44 10 8 4 26-12-6-12-24-6-22 6-46Z', ALGA))
    s += f'<ellipse cx="486" cy="654" rx="150" ry="13" fill="#c08f4e" opacity=".5"/>' + G(486, 652, g(g(corpo_c, 'chouta'), '', ' transform="rotate(-3) skewX(4)"'))
    return lamina(s, alt, (284, 206, 614, 494))


# ---------- 9. A última ----------
def l9(alt):
    """O oco da caixa no medio e, pegado a cada bordo da páxina, quen a está agardando."""
    w, h, x, y, ang, d, e = 300, 208, 600, 600, 128, 30, 18
    traz = f' stroke="{CART_E}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 13" fill="none"'
    k = lambda p: f'<path d="{p}"{traz}/>'
    s = k(f'M{-w / 2} {-h}H{w / 2}V0H{-w / 2}Z') + k(solapa_d(-1, w, h, ang, d, e)) + k(solapa_d(1, w, h, ang, d, e)) + k(f'M{-w / 2 + e} {-h - d}H{w / 2 - e}')
    oco = f'<svg class="debuxo" data-accion="350 266 500 340" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{G(x, y, s, cls="recorte")}</svg>'
    beira = lambda cls, vw, vh, dentro: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{dentro}</g></svg>'
    # a gaivota, desde a esquerda
    traza = f' stroke="{PLUMA}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    crista = 'M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z'
    gv = G(0, 200, P('M-60 60V-30C-30-52 14-58 40-84 62-108 116-118 122-84 126-44 86 14 40 60Z', NATA, traza) + P('M-60-14C-26-34 28-30 58-6 34 22 0 44-60 52Z', PLUMA) + liña('M-40 6q30-10 62 0M-40 24q22-6 42 0', '#7f9d9f', 4.5)
           + G(98, -104, P(crista, NATA, traza) + C(0, 0, 26, NATA, traza) + P(crista, NATA) + C(0, 0, 25, NATA) + P('M-22 8 8 23 18 40-30 40Z', NATA) + PICO + C(-3, 11, 6.5, CORAL, ' opacity=".5"') + g(C(9, -7, 5.4, T), 'meniñas'), 1.22))
    # o cangrexo, desde a dereita
    cg = G(126, 176, cangrexo(-5), 1.3)
    # o polbo, pendurado de arriba
    pb = G(120, -34, g(''.join(liña(d2, '#e58f6f', 17) for d2 in ('M-40-20C-70-46-74-92-60-112-50-124-38-112-46-102', 'M40-20C70-46 78-84 66-108 58-122 44-112 52-100', 'M-54-8C-92-22-104-56-96-76-88-88-76-80-82-70', 'M54-8C92-26 108-50 100-70')) + P('M-46-8C-58-84-36-128 0-128S58-84 46-8Z', '#e58f6f') + C(-22, -108, 5, NATA, ' opacity=".55"') + C(-6, -116, 3.5, NATA, ' opacity=".55"') + C(26, -102, 4, NATA, ' opacity=".55"')
           + C(-31, -48, 6.5, CORAL, ' opacity=".6"') + C(31, -48, 6.5, CORAL, ' opacity=".6"') + C(-16, -66, 12, NATA) + C(16, -66, 12, NATA) + g(C(-16, -70, 5.4, T) + C(16, -70, 5.4, T), 'meniñas') + liña('M-7-42q7-6 14 0', T, 3.4)), rot=180)
    # a balea pequena, desde abaixo
    bl = G(118, 128, g(P('M-94 40C-100-68-48-116 18-116C82-116 118-74 118-14L116 40Z', AUGA) + P('M10 40C6-10 66-32 118-20L116 40Z', NATA) + liña('M44 40v-52M70 40v-60M94 40v-61', AUGA, 3.5) + C(54, -62, 19, NATA) + g(C(57, -70, 10.5, T) + C(61, -75, 3.4, NATA), 'meniñas') + liña('M58-34q16 10 34 0', T, 4.5) + C(32, -40, 10, CORAL, ' opacity=".5"')) + g(liña('M6-120q-3-20-20-22M6-120q3-20 20-22M6-120v-26', '#79aaab', 5), 'chafariz') + liña('M-124 38q13-13 26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0', TEAL, 7))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-gaivota", 210, 240, gv)}{beira("b-cangrexo", 170, 180, cg)}{beira("b-polbo", 240, 170, pb)}{beira("b-balea", 250, 170, bl)}</div>'


# ---------- Miniaturas ----------
def mini():
    """A caixa pequena que acompaña a ligazón da portada."""
    return ('<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">' + G(23, 39, g(P('M-14-20-23-31-18-34-10-23Z', CART_E) + P('M14-20 23-31 18-34 10-23Z', CART_C) + P('M-14-20-11-24H11L14-20Z', CART_D)
            + g(C(1, -25, 6.5, NATA) + P('M6-28 14-25 6-23Z', MOST) + C(3, -27, 1.4, T), 'curiosa') + R(-14, -21, 28, 21, CART, 2) + R(-2, -21, 4, 8, CINTA), 'chouta')) + '</svg>')


def marcador():
    """A caixiña que vai choutando polos puntos do progreso. Na última páxina só queda o oco."""
    caixa_m = P('M-9-13-7-16H7L9-13Z', CART_C) + R(-9, -13, 18, 13, CART, 1.5) + R(-1.5, -13, 3, 5, CINTA)
    oco = f'<path d="M-9-13H9V0H-9Z" fill="{NATA}" stroke="{CART_E}" stroke-width="2" stroke-dasharray="3.5 2.8" stroke-linejoin="round"/>'
    return f'<svg class="caixiña" width="28" height="26" viewBox="-14 -22 28 26" aria-hidden="true"><g class="chea">{caixa_m}</g><g class="oca">{oco}</g></svg>'
