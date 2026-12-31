"""O libro: o que comparten os contos.

O reparto (a nena, a gaivota, o cangrexo, o polbo, as baleas), a caixa, a porta, o mar, a noite e a maqueta da páxina.
Cada lámina mide 1200x700, co fondo debuxado moito máis alá, e declara o seu rectángulo de acción: o que ten que verse
sempre enteiro. libro.js encádrao segundo a pantalla. As clases .antes e .despois marcan o que cambia co xesto.
"""
import math
import random
import re

import escenas as E
from pezas import *

CART_F, CART_D, CINTA = '#8f5f31', '#6d4526', '#e2c193'
CORAL_E, MOST_E, PLUMA = '#c65a3f', '#c98a1b', '#9db7b7'
ALGA, NOITE, NEGRA = '#8fa56b', '#12303b', '#0c2129'
FREDOKA = 'font-family="Fredoka,sans-serif" font-weight="600"'
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')


def g(inner, cls='', extra=''):
    return f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{extra}>{inner}</g>'


def ruido(x, y, texto, t, cor=T, rot=0, cls=''):
    return G(x, y, f'<text text-anchor="middle" {FREDOKA} font-size="{t}" fill="{cor}">{texto}</text>', rot=rot, cls=cls)


# ---------- A caixa: a mesma en todo o conto ----------
def solapa_d(lado, w, h, ang, d, e):
    """Solapa que xira arredor da súa beira. 0 pechada, 90 de pé, 180 cara a fóra."""
    a, k = math.radians(ang), (w / 2 - e) / (w / 2)
    hx, bx, fx, fy = lado * w / 2, lado * (w / 2 - e), -lado * w / 2 * math.cos(a), -w / 2 * math.sin(a)
    return ''.join(f'{c}{n1(x)} {n1(y)}' for c, x, y in zip('MLLL', (hx, bx, bx + fx * k, hx + fx), (-h, -h - d, -h - d + fy * k, -h + fy))) + 'Z'


def estrela(x, y, r, rot=0, k=.46):
    p = [(x + (r if i % 2 == 0 else r * k) * math.sin(math.radians(i * 36 + rot)), y - (r if i % 2 == 0 else r * k) * math.cos(math.radians(i * 36 + rot))) for i in range(10)]
    return 'M' + 'L'.join(f'{n1(a)} {n1(b)}' for a, b in p) + 'Z'


def frechas(w, h):
    """Impresión «este lado arriba»."""
    u = w / 280
    x, y = w / 2 - 20 * u, -28 * u
    return liña(f'M{n1(x - 60 * u)} {n1(y)}v{n1(-38 * u)}m{n1(-11 * u)} {n1(13 * u)} {n1(11 * u)} {n1(-14 * u)} {n1(11 * u)} {n1(14 * u)}M{n1(x - 22 * u)} {n1(y)}v{n1(-38 * u)}m{n1(-11 * u)} {n1(13 * u)} {n1(11 * u)} {n1(-14 * u)} {n1(11 * u)} {n1(14 * u)}M{n1(x - 76 * u)} {n1(y + 7 * u)}h{n1(72 * u)}', CART_F, n1(6 * u))


def caixa(w=230, h=160, esq=0, der=None, dentro='', cara='', mollada=False, interior=CART_D, impresa=True):
    """Orixe: centro da base. esq e der: ángulo de cada solapa. dentro: o que asoma; cara: o que leva pintado diante."""
    der = esq if der is None else der
    d, e = w * .11, w * .06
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
    return g(s + cara, 'caixa-c')


# ---------- A gaivota ----------
PICO = P('M13 3 46 4Q47 13 37 14L17 15Z', MOST_E) + P('M14-11C32-13 50-9 54 1 55 7 52 11 49 9 46 5 34 6 13 6Z', MOST) + C(38, 9, 2.8, CORAL)
CRISTA = P('M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z', NATA, f' stroke="{NATA}" stroke-width="5" stroke-linejoin="round"')


def testa(estado='seca'):
    """Cabeza da gaivota. Orixe: centro da testa."""
    s = C(0, 0, 26, NATA) + PICO + C(-3, 11, 6.5, CORAL, ' opacity=".5"')
    if estado == 'mollada':
        s = liña('M-12-22q-14 2-20 13M-6-25q-12 4-20 5', NATA, 7) + s
        return s + C(9, -7, 6.2, T) + P('M.5-6a8.5 8.5 0 0 1 17 0Z', PLUMA) + liña('M.5-6h17', T, 2.6)
    if estado == 'resignada':
        return CRISTA + s + C(10, -8, 10.5, '#fff') + C(6, -5, 5.6, T) + P('M-1-8a11 11 0 0 1 22 0Z', PLUMA) + liña('M-1-8h22', T, 2.6)
    if estado == 'fofa':
        return CRISTA + s + C(10, -8, 10.5, '#fff') + C(12, -7, 5.8, T)
    return G(0, 2, CRISTA, .82) + s + C(9, -7, 5.2, T)


def patas(alto=50, x1=-14, x2=14):
    pe = lambda x: liña(f'M{x} {-alto}V-6', MOST, 7) + P(f'M{x - 14} 0Q{x - 3}-3 {x}-13 {x + 6}-4 {x + 17} 0Z', MOST)
    return pe(x1) + pe(x2)


def gaivota_c():
    """A gaivota do tellado da portada, máis de preto e aínda despeiteada."""
    s = patas(44, -14, 12) + P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA)
    s += P('M-134-88-98-84-104-68Z', T) + P('M-112-82C-66-96-10-94 24-70-4-50-58-50-112-82Z', PLUMA) + liña('M-70-74Q-36-66-8-70M-50-64q18 4 34 2', '#7f9d9f', 3)
    return s + G(50, -106, testa())


# ---------- O cangrexo ----------
def cangrexo(olla=0, boca='sorriso'):
    """Orixe: centro da base. Mira de fronte e anda de lado. Con boca='muda' leva as dúas: triste e contenta."""
    pata = lambda m, d, i: g(liña(d, CORAL_E, 6.5), f'pata p{i}{m}')
    s = pata('e', 'M-26-22Q-50-32-56-3', 1) + pata('e', 'M-22-18Q-42-24-42-1', 2) + pata('e', 'M-30-28Q-62-42-70-10', 3)
    s += pata('d', 'M26-22Q50-32 56-3', 1) + pata('d', 'M22-18Q42-24 42-1', 2) + pata('d', 'M30-28Q62-42 70-10', 3)
    pinza = P('M-4 4C-22 2-26-20-12-32-10-22-6-18-1-16 1-24 6-30 13-32 21-16 14 4-4 4Z', CORAL)
    s += G(-34, -36, liña('M0 0Q-24 0-26-20', CORAL, 9) + G(-26, -22, pinza, rot=-14), cls='pinza esq') + G(34, -36, liña('M0 0Q24 0 26-20', CORAL, 9) + G(26, -22, pinza, flip=True, rot=14), cls='pinza der')
    s += liña('M-13-46v-18M13-46v-18', CORAL_E, 5.5)
    s += P('M-42-28C-42-56-20-60 0-60S42-56 42-28C42-10 22-4 0-4S-42-10-42-28Z', CORAL)
    s += ''.join(C(x, y, r, CORAL_E, ' opacity=".55"') for x, y, r in ((-24, -46, 3.4), (-14, -51, 2.4), (24, -46, 3.4), (15, -51, 2.4)))
    s += C(-13, -68, 12.5, CORAL) + C(13, -68, 12.5, CORAL) + C(-13, -68, 9, NATA) + C(13, -68, 9, NATA)
    s += g(C(-13 + olla, -67, 4.6, T) + C(13 + olla, -67, 4.6, T), 'meniñas')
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
    s += P('M6 4C34-20 84-28 137-19L136 4Z', ventre) + liña('M44-4Q88-18 134-11M76 1q30-7 58-4', c, 3)
    if feliz:
        return s + liña('M61-60q13 11 26 0', T, 4) + liña('M56-40Q88-26 124-38', T, 4) + C(48, -44, 9, CORAL, ' opacity=".45"')
    s += g(C(74, -62, 13, ollo) + C(76, -61, 7, T), '' if aceso else 'pestanexa')
    return s + liña('M62-84q10-6 20-1', '#2f666c' if aceso else '#0f2a33', 4) + liña('M58-37Q92-30 124-36', T if aceso else '#0f2a33', 4)


def balea_cria(aceso=True, feliz=False):
    """A pequena: case toda ela é cabeza."""
    c, ventre = (AUGA, NATA) if aceso else ('#1d4450', '#22505d')
    s = G(-112, 6, P('M-8 0C-10-26-2-40 0-54-28-52-46-66-48-88-28-90-10-82-1-68 8-86 28-94 48-90 44-70 26-56 13-54 11-38 12-22 18 0Z', c), rot=-10, cls='cola-b')
    s += P('M-94 4C-100-68-48-116 18-116C82-116 118-74 118-14L116 4Z', c) + P('M-2 4C24-18 70-26 117-17L116 4Z', ventre) + liña('M34-3Q74-16 114-9M62 1q26-6 52-3', c, 3)
    if feliz:
        return s + liña('M42-58q15 13 30 0', T, 5) + liña('M52-34q18 12 38 0', T, 4.5) + C(36, -38, 10, CORAL, ' opacity=".5"')
    s += g(C(58, -60, 19, NATA) + C(63, -58, 10.5, T) + (C(67, -63, 3.4, NATA) if aceso else ''), '' if aceso else 'pestanexa')
    return s + (liña('M38-88q14-10 26-3', '#5f9599', 5) + liña('M64-28q13-9 26 0', T, 4.5) + P('M44-38c5 8 7 11 7 15a7 7 0 0 1-14 0c0-4 2-7 7-15Z', '#e8f3f1') if aceso else '')


def nube(x, y, s=1, c=NATA):
    return G(x, y, P('M-86 0C-104-2-104-28-82-30-80-54-44-62-30-44-14-70 34-66 36-38 58-50 84-34 76-14 92-12 90 0 80 0Z', c), s)


def ondas_trazo(y, paso, cor, x0=-600, x1=1800, w=4, op=1, dy=22):
    return liña(''.join(f'M{x} {y + (k % 3) * dy}q10-10 20 0t20 0' for k, x in enumerate(range(x0, x1, paso))), cor, w, f' opacity="{op}"')


def peixe(c=CORAL):
    return P('M-30 0C-14-22 16-22 32-2 16 18-14 18-30 0Z', c) + P('M-26 0-48-15-44 0-48 15Z', c) + C(16, -5, 3.4, T) + liña('M2-10q7 9 0 18', NATA, 3)


def rocha(d, cor='#1d3d46', beira='#30585f'):
    return P(d, cor) + liña(d.split('L')[0], beira, 7)


def mexillons(puntos):
    return ''.join(f'<path d="M0 0C-7-8-6-20 1-24 8-20 9-8 5 0Z" fill="{NOITE}" transform="translate({x} {y}) rotate({r})"/>' for x, y, r in puntos)


def astro(x, y, r=9, c='#fbe3a0'):
    k = r / 3
    return P(f'M{n1(x)} {n1(y - r)}l{n1(k)} {n1(2 * k)} {n1(2 * k)} {n1(k)}-{n1(2 * k)} {n1(k)}-{n1(k)} {n1(2 * k)}-{n1(k)}-{n1(2 * k)}-{n1(2 * k)}-{n1(k)} {n1(2 * k)}-{n1(k)}Z', c)


# ---------- O polbo ----------
def gorro_durmir():
    s = P('M-44 0C-40-48 4-66 44-52 78-40 88-14 86 10 76 14 72 10 70 2 60-18 46-22 40-20 44-12 46-6 46 0Z', CORAL)
    s += P('M-38-22Q0-42 58-42L68-32Q4-32-42-8ZM-22-42Q6-58 34-55L46-51Q8-52-30-34Z', NATA) + R(-50, -7, 100, 15, NATA, 7.5) + C(78, 14, 11, NATA)
    return s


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


def polbo_cabeza():
    s = P(CORPO_P, '#e58f6f') + ''.join(C(x, y, r, NATA, ' opacity=".55"') for x, y, r in ((-22, -112, 5), (-8, -120, 3.5), (25, -107, 4)))
    return s + C(-31, -50, 6.5, CORAL, ' opacity=".6"') + C(31, -50, 6.5, CORAL, ' opacity=".6"')


# ---------- O faro e Cee ----------
def faro_c(alto, ancho, topo):
    """Orixe: centro da base da torre. Arriba queda a varanda, na altura -alto."""
    w0, w1 = ancho / 2, topo / 2
    x = lambda y: w0 + (w1 - w0) * y / alto
    banda = lambda a, b: P(f'M{n1(-x(a))} {-a}L{n1(-x(b))} {-b}H{n1(x(b))}L{n1(x(a))} {-a}Z', CORAL)
    s = P(f'M{-w0} 0L{-w1} {-alto}H{w1}L{w0} 0Z', '#eef0e6') + banda(alto * .2, alto * .4) + banda(alto * .6, alto * .8)
    s += P(f'M-15 0v-34a15 15 0 0 1 30 0V0Z', TEAL_E) + C(9, -20, 2.4, NATA) + R(-8, n1(-alto * .54), 16, 22, T, 8) + R(-7, n1(-alto * .92), 14, 20, T, 7)
    return s


def faro_lonxe(h=120, aceso=False):
    """O faro da gaivota visto de lonxe, sen acender."""
    c = ('#eef0e6', CORAL, '#fce6ad') if aceso else ('#8ba6a8', '#8f5f58', '#17323a')
    k = h / 170
    return G(0, 0, P('M-24 0-16-132h32L24 0Z', c[0]) + P('M-20.5-58h41L23-22h-46Z', c[1]) + P('M-17.5-104h35l2 26h-39Z', c[1]) + R(-24, -142, 48, 11, T, 3) + R(-12, -164, 24, 22, c[2]) + P('M-16-164q16-26 32 0Z', c[1]) + liña('M0-176v-10', T, 3), round(k, 3))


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


# ---------- A lámina ----------
_id = iter(range(1, 9999))
_r = random.Random
GOTAS = 'M22 18l-12 24M78 52l-15 30M132 20l-10 20M48 122l-11 22M112 128l-14 28M20 196l-14 28M84 210l-11 22M140 226l-13 26M54 262l-10 20'


def lamina(dentro, alt, accion=(300, 210, 600, 490), ancha=None):
    """accion: o rectángulo que ten que verse sempre enteiro; conto.js achega o encadre ata el."""
    return f'<svg class="debuxo" data-accion="{" ".join(map(str, accion))}"{f" data-ancha={chr(34)}{chr(32).join(map(str, ancha))}{chr(34)}" if ancha else ""} viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" role="img" aria-label="{alt}">{dentro}</svg>'


def choiva(x0, y0, x1, y1, preto=.5, lonxe=.26):
    """Dous planos de chuvia, coma os da portada da web."""
    i = next(_id)
    s = f'<pattern id="chove{i}" width="150" height="300" patternUnits="userSpaceOnUse">{liña(GOTAS, "#dcebe8", 2.6)}</pattern>'
    s += f'<pattern id="chove{i}b" width="150" height="300" patternUnits="userSpaceOnUse" patternTransform="scale(.6)">{liña(GOTAS, "#dcebe8", 3.4)}</pattern>'
    r = lambda cls, ref, o: f'<rect class="{cls}" x="{x0}" y="{y0 - 300}" width="{x1 - x0 + 150}" height="{y1 - y0 + 300}" fill="url(#{ref})" opacity="{o}"/>'
    return s + r('cae lonxe', f'chove{i}b', lonxe) + r('cae', f'chove{i}', preto)


def recorta(forma, dentro):
    """Só se ve o que cae dentro da forma."""
    i = next(_id)
    return f'<clipPath id="corte{i}">{forma}</clipPath><g clip-path="url(#corte{i})">{dentro}</g>'


def chan(y=600, cor=MAD, zocalo=NATA):
    r = _r(3)
    taboas = ''.join(f'M{r.randint(-60, 160) + k * 210} {y + 34 + (k % 3) * 24}h{r.randint(60, 130)}' for k in range(-2, 8))
    return R(-1500, y - 16, 4200, 16, zocalo) + R(-1500, y, 4200, 260, cor) + R(-1500, y, 4200, 5, '#c08f4e') + liña(taboas, '#c08f4e', 3, ' opacity=".6"')


def pingas(x, y, puntos, cor='#cfe3df', t=1, cls='pingas'):
    """Gotas que saen disparadas: --x e --y é o que percorre cada unha."""
    s = ''
    for k, (dx, dy) in enumerate(puntos):
        a = math.degrees(math.atan2(dy, dx)) + 90
        s += f'<g style="--x:{dx}px;--y:{dy}px;--n:{k % 4}"><path d="M0-13C6-4 9 0 9 5A9 9 0 0 1-9 5C-9 0-6-4 0-13Z" fill="{cor}" transform="rotate({n1(a)}) scale({n1(t * (.7 + (k * 37 % 5) / 8))})"/></g>'
    return G(x, y, s, cls=cls)


def salpicaduras(puntos, cor='#dcebe8', w=2.6):
    return liña(''.join(f'M{x - 7} {y - 3}l-5-7M{x} {y - 5}v-9M{x + 7} {y - 3}l5-7' for x, y in puntos), cor, w)


# ---------- A nena ----------
def nena(s, esq, der, antes, despois, por_diante=''):
    """A nena do moño. Dúas caras: antes e despois do xesto."""
    c = liña('M-10-40v30M10-40v30', CORAL_E, 15) + P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', T) + corpo(TEAL)
    c += caras(-116, antes, despois) + brazo(-17, -80, *esq, TEAL, P1) + brazo(17, -80, *der, TEAL, P1) + por_diante
    return g(c, 'nena', f' transform="scale({s})"')


def caras(y, antes, despois):
    return G(0, y, cabeza(P1, 'mono', CAST, **antes), cls='antes') + G(0, y, cabeza(P1, 'mono', CAST, **despois), cls='despois')


def nena_sentada(esq, der, antes, despois, por_diante=''):
    s = P('M-40 0q-3-22 20-25h40q23 3 20 25Z', CORAL_E) + P('M-20-18V-54a20 17 0 0 1 40 0v36Z', TEAL)
    s += P('M-44 1v-9q0-8 9-8h11v17ZM44 1v-9q0-8-9-8H24v17Z', T)
    return s + caras(-91, antes, despois) + brazo(-17, -56, *esq, TEAL, P1) + brazo(17, -56, *der, TEAL, P1) + por_diante


def nena_busto(esq, der, antes, despois):
    return P('M-22 0V-42a22 17 0 0 1 44 0V0Z', TEAL) + caras(-80, antes, despois) + brazo(-18, -44, *esq, TEAL, P1) + brazo(18, -44, *der, TEAL, P1)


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
    redondo = lambda cu, cv, rr, n=40: [(cu + rr * math.cos(2 * math.pi * k / n), cv + rr * math.sin(2 * math.pi * k / n)) for k in range(n)]
    cadro = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
    contorno = [(0, y1), (0, y0 + r)] + [(r - r * math.cos(math.pi * k / 30), y0 + r - r * math.sin(math.pi * k / 30)) for k in range(1, 30)] + [(w, y0 + r), (w, y1)]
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


# ---------- Cousas ----------
def par_botas(c, c2):
    return P('M-30 0v-62h26v38q24 2 26 24Z', c) + R(-30, -62, 26, 9, c2) + P('M4 0v-62h26v38q24 2 26 24Z', c) + R(4, -62, 26, 9, c2)


def paraugas(c=AUGA):
    return P('M0 0-10-96Q0-106 10-96Z', c) + liña('M0-98v-24a9 9 0 0 0-18 0', NATA, 5)


# ====================== A maqueta ======================
FRECHA = lambda d: f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'


def altofalante():
    """Con ondas cando a voz está acesa, cunha cruz cando está calada."""
    return ('<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 9.6v4.8h3.3l4.7 3.8V5.8L6.8 9.6Z" fill="currentColor"/>'
            '<path class="o1" d="M15 9.3a3.9 3.9 0 0 1 0 5.4"/><path class="o2" d="M17.8 6.6a7.7 7.7 0 0 1 0 10.8"/><path class="calada" d="m15.6 9.6 4.8 4.8m0-4.8-4.8 4.8"/></svg>')


def libro(l, c, parar, outro, url_outro, voz):
    """O libro enteiro. Sen JavaScript lese en vertical, con todo xa contado; por iso cada páxina nace rematada.
    outro: o conto que se ofrece ao rematar, no sitio de «Seguinte», que na última páxina queda libre.
    voz: onde están as gravacións, se as hai; # é a parte que toca. O botón, a nota e o altofalante amósaos voz.js."""
    s, total = '', len(c['paxinas'])
    for k, (nome, pasos, alt, texto, xesto, despois) in enumerate(c['paxinas']):
        achados = () if nome not in c['rematada'] else c['atopados'][nome] if isinstance(c['atopados'], dict) else c['atopados']
        clases = f'c-{nome}' + (' con-achados' if achados else '') + ' feito' + ''.join(f' p{n}' for n in range(1, pasos + 1)) + (f' {c["rematada"][nome]}' if achados else '')
        abre = f"""
      <article class="paxina {clases}" data-paxina="{nome}"{f' data-pasos="{pasos}"' if pasos else ''} aria-label="{l(f'Páxina {k + 1} de {total}', f'Página {k + 1} de {total}')}">
        <div class="lamina">{c['lamina'](l, k, l(*alt))}</div>"""
        if k == 0:
            s += abre + f"""
        <div class="rotulo">
          <h1 id="t-conto">{l(*c['rotulo'])}</h1>
          <p>{l(*c['subtitulo'])}</p>
          <div class="entradas">
            <button class="boton comezar" type="button" hidden>{l('Abrir o conto', 'Abrir el cuento')}</button>
            <button class="boton segundo escoitar" type="button" hidden>{altofalante()}<span>{l('Que o lea Inés', 'Que lo lea Inés')}</span></button>
            <p class="con-ia" hidden>Voz de Inés</p>
          </div>
        </div>
      </article>"""
            continue
        ruido_t = f' data-ruido="{l(*c["ruidos"][nome])}"' if nome in c['ruidos'] else ''
        ruido_d = f' data-ruido="{l(*c["ruidos_despois"][nome])}"' if nome in c.get('ruidos_despois', {}) else ''
        le = f'<p class="le"{ruido_t}{" tabindex=" + chr(34) + "-1" + chr(34) if nome == "fin" else ""}>{l(*texto)}</p>'
        if nome == 'fin':
            resto = f"""<p class="apagar">{l(*despois)}</p>
            <button class="boton segundo outra-vez" type="button" hidden>{l('Ler outra vez', 'Leer otra vez')}</button>"""
        else:
            resto = f"""<button class="boton facer" type="button" hidden>{l(*xesto)}</button>
            <p class="logo"{ruido_d} tabindex="-1">{l(*despois)}</p>"""
        abre_d, pecha_d = '', ''
        if achados:
            abre_d = '\n          <div class="dereita-f">\n          <div class="achado"><span class="conta" aria-hidden="true">' + '<i></i>' * len(achados) + '</span><ul class="atopados">' + ''.join(f'<li>{l(*t)}</li>' for t in achados) + '</ul></div>'
            pecha_d = '\n          </div>'
        s += abre + f"""
        <div class="franxa">
          {le}{abre_d}
          <div class="xesto">
            {resto}
          </div>{pecha_d}
        </div>
      </article>"""
    return f"""  <section class="libro" aria-labelledby="t-conto"{f' data-voz="{voz}"' if voz else ''}>
    <div class="paxinas" aria-live="polite">{s}
    </div>
    <button class="voz" type="button" aria-pressed="false" aria-label="Voz de Inés" hidden>{altofalante()}</button>
    <nav class="pasar" aria-label="{l('Páxinas do conto', 'Páginas del cuento')}">
      <button class="boton segundo adiante" type="button"><span>{l('Seguinte', 'Siguiente')}</span>{FRECHA('M5 12h14M13 5l7 7-7 7')}</button>
      <a class="boton segundo outro-conto" href="{url_outro}" aria-label="{l('Outro conto', 'Otro cuento')}: {l(*outro['titulo'])}">{outro['mini']()}<span>{l('Outro conto', 'Otro cuento')}</span></a>
      <div class="puntos"{f' style="--ultimo:{total - 1}"' if total != 10 else ''}><span class="oculto" data-texto="{l('Páxina # de', 'Página # de')} {total}"></span>{'<i></i>' * total}{c['marcador']()}</div>
      <button class="boton segundo atras" type="button">{FRECHA('M19 12H5M11 5l-7 7 7 7')}<span>Anterior</span></button>
    </nav>
  </section>

  <section class="nota-conto">
    <div class="ancho">
      <p>{l('Para ler no colo ou no chan. Non fai falta tocar todo: tamén podedes pasar as páxinas e contalo ao voso xeito.', 'Para leer en el regazo o en el suelo. No hace falta tocarlo todo: también podéis pasar las páginas y contarlo a vuestra manera.')}</p>
      {parar}
    </div>
  </section>
"""
