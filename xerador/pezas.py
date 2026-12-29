"""Biblioteca de ilustración de Miudiños. Orixe de cada peza: centro da base, no chan."""
import itertools
import math

_n = itertools.count(1)
T, CEO, AUGA, MAR = '#17323a', '#3b6770', '#8fbdba', '#284c55'
CORAL, MOST, OLIVA, SALVIA, AREA = '#e77556', '#e9ae3a', '#989d65', '#b3b87f', '#bfa67f'
NATA, LUZ, PAREDE = '#fffaec', '#fce6ad', '#fbf0d6'
CART, CART_E, CART_C = '#c8925a', '#a9743f', '#ddb07a'
MAD, MAD_E = '#d6a462', '#b07b45'
TEAL, TEAL_E = '#3f7f83', '#2f666c'
P1, P2, P3, P4 = '#e8b48a', '#b97f56', '#f3d3ad', '#8a5a3c'
CAST, NEGRO, ROXO, LOURO = '#5b3a2c', '#2f2420', '#c0552f', '#dba544'


def G(x, y, inner, s=1, flip=False, rot=0, cls=''):
    t = f'translate({x} {y})'
    if rot:
        t += f' rotate({rot})'
    if s != 1 or flip:
        t += f' scale({-s if flip else s} {s})'
    if cls:
        inner = f'<g class="{cls}">{inner}</g>'
    return f'<g transform="{t}">{inner}</g>'


def liña(d, c, w, extra=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def P(d, c, extra=''):
    return f'<path d="{d}" fill="{c}"{extra}/>'


def C(x, y, r, c, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"{extra}/>'


def R(x, y, w, h, c, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"' + (f' rx="{rx}"' if rx else '') + f' fill="{c}"{extra}/>'


# ---------- Xente ----------
def _pelo(tipo, c):
    if tipo == 'mono':
        return C(-12, -34, 12, c), P('M-28 0c-3-22 11-33 28-33s31 13 28 34c-9-2-14-8-16-15C3-7-12-6-28 0Z', c)
    if tipo == 'rizo':
        a = ''.join(C(x, y, r, c) for x, y, r in ((-22, -16, 12), (-10, -27, 13), (8, -28, 13), (22, -17, 12), (-28, -2, 9), (28, -2, 9)))
        return a, ''.join(C(x, y, r, c) for x, y, r in ((-15, -18, 9), (0, -21, 10), (15, -18, 9)))
    if tipo == 'coletas':
        a = C(-38, 7, 13, c) + C(38, 7, 13, c)
        return a, P('M-28 3c-2-23 11-36 28-36s30 13 28 36C18-1 7-11 0-20-7-11-18-1-28 3Z', c) + C(-28, 2, 5, MOST) + C(28, 2, 5, MOST)
    if tipo == 'media':
        return P('M-32 25V-2a32 33 0 0 1 64 0v27q-8 7-15 0V2h-34v23q-7 7-15 0Z', c), P('M-28 1c0-21 13-34 28-34S28-20 28 1q-28-14-56 0Z', c)
    if tipo == 'curto':
        return '', P('M-28 1c-3-23 10-36 30-35 17 1 28 14 26 34-6-2-8-8-10-13-12 4-28 3-36-2-2 7-5 13-10 16Z', c)
    if tipo == 'bebe':
        return '', P('M-3-25c-7-12 8-17 6-6 9-6 10 6 0 8Z', c)
    return '', ''


def cabeza(pel, tipo, c, dx=0, boca='sorriso', ollos='abertos', gorro=None, rot=0, pecas=False):
    tras, diante = _pelo(tipo, c)
    s = tras + C(-27, 2, 5, pel) + C(27, 2, 5, pel) + C(0, 0, 27, pel)
    if ollos == 'abertos':
        s += C(-9 + dx, 0, 2.8, T) + C(9 + dx, 0, 2.8, T)
    else:
        s += liña(f'M{-13 + dx} 0q4 4 8 0M{5 + dx} 0q4 4 8 0', T, 2.6)
    s += C(-16 + dx, 8, 4.6, CORAL, ' opacity=".5"') + C(16 + dx, 8, 4.6, CORAL, ' opacity=".5"')
    if boca == 'sorriso':
        s += liña(f'M{-6 + dx} 10q6 6 12 0', T, 2.6)
    elif boca == 'aberta':
        s += P(f'M{-8 + dx} 9h16a8 8 0 0 1-16 0Z', '#8e3b2a')
    elif boca == 'o':
        s += f'<ellipse cx="{dx}" cy="13" rx="4" ry="5" fill="#8e3b2a"/>'
    if pecas:
        s += ''.join(C(x + dx, y, 1, ROXO) for x, y in ((-6, 6), (-3, 4), (3, 4), (6, 6)))
    s += diante
    if gorro:
        s += P('M-17-25 2-68 19-25Q0-32-17-25Z', gorro) + C(2, -69, 6, NATA) + liña('M-10-35 9-40M-5-47 7-50', NATA, 4)
    return f'<g transform="rotate({rot})">{s}</g>' if rot else s


def brazo(sx, sy, cx, cy, hx, hy, c, pel, w=13):
    return liña(f'M{sx} {sy}Q{cx} {cy} {hx} {hy}', c, w) + C(hx, hy, round(w * .58, 1), pel)


def corpo(c, raias=None):
    s = P('M-21-38V-78a21 17 0 0 1 42 0v40Z', c)
    if raias:
        s += P('M-21-72h42v6h-42zM-21-60h42v6h-42zM-21-48h42v6h-42z', raias)
    return s


def crianza(pel, tipo, cp, roupa, calzas=TEAL_E, zapatos=T, esq=(-34, -64, -36, -50), der=(34, -64, 36, -50), raias=None, vestido=False, **cara):
    """De pé, mirando de fronte. esq/der: control e man de cada brazo."""
    s = liña('M-10-40v30M10-40v30', calzas, 15)
    s += P('M-22 0v-7q0-7 8-7h10v14ZM22 0v-7q0-7-8-7H4v14Z', zapatos)
    s += P('M-17-86a17 13 0 0 1 34 0L29-32h-58Z', roupa) if vestido else corpo(roupa, raias)
    s += brazo(-17, -80, *esq, roupa, pel) + brazo(17, -80, *der, roupa, pel)
    return s + G(0, -116, cabeza(pel, tipo, cp, **cara))


def busto(pel, tipo, cp, roupa, esq, der, raias=None, **cara):
    """Medio corpo, para poñer detrás dunha mesa. A base é a cintura."""
    s = P('M-22 0V-42a22 17 0 0 1 44 0V0Z', roupa)
    if raias:
        s += P('M-22-36h44v6h-44zM-22-24h44v6h-44zM-22-12h44v6h-44z', raias)
    s += G(0, -80, cabeza(pel, tipo, cp, **cara))
    return s + brazo(-18, -44, *esq, roupa, pel) + brazo(18, -44, *der, roupa, pel)


def sentada(pel, tipo, cp, roupa, calzas, esq, der, **cara):
    s = P('M-40 0q-3-22 20-25h40q23 3 20 25Z', calzas) + liña('M-30-6h22M8-6h22', T, 0)
    s += P('M-20-18V-54a20 17 0 0 1 40 0v36Z', roupa)
    s += G(0, -91, cabeza(pel, tipo, cp, **cara))
    return s + brazo(-17, -56, *esq, roupa, pel) + brazo(17, -56, *der, roupa, pel)


def bebe(pel=P3, roupa=MOST, esq=(-28, -50, -32, -62), der=(28, -50, 32, -62), **cara):
    s = liña('M-12-10-31-6M12-10 31-6', roupa, 16) + C(-38, -7, 7, pel) + C(38, -7, 7, pel)
    s += P('M-21-2V-34a21 17 0 0 1 42 0v32Z', roupa) + C(0, -20, 3, NATA)
    s += brazo(-16, -34, *esq, roupa, pel, 12) + brazo(16, -34, *der, roupa, pel, 12)
    return s + G(0, -64, cabeza(pel, 'bebe', CAST, **cara))


def pai(esq, der, pel=P1, roupa=OLIVA):
    s = P('M-72 0q-5-34 32-38h80q37 4 32 38Z', '#4a6d75') + P('M-62 0q4-20 34-20h24l-10 20Zm124 0q-4-20-34-20H4l10 20Z', '#3f5f67')
    s += P('M-33-30V-98a33 25 0 0 1 66 0v68Z', roupa) + P('M-12-122h24v12q-12 10-24 0Z', pel)
    s += brazo(-28, -98, *esq, roupa, pel, 18) + brazo(28, -98, *der, roupa, pel, 18)
    s += G(0, -148, C(-32, 2, 6, pel) + C(32, 2, 6, pel) + C(0, 0, 32, pel)
           + P('M-32 2c1 23 14 34 32 34S31 25 32 2c-5 6-9 8-15 8-9-5-25-5-34 0-6 0-10-2-15-8Z', CAST)
           + C(-10, -2, 3, T) + C(10, -2, 3, T) + liña('M-7 17q7 6 14 0', NATA, 3)
           + P('M-33 0c-3-27 12-40 33-40S36-27 33 0c-6-4-8-10-10-16-14 4-32 4-46 0-2 6-4 12-10 16Z', CAST))
    return s


def capa(alto, c, c2, botas):
    """Figura de costas con chuvasqueiro."""
    k = alto / 100
    return (P('M-15 0v-14h13V0Zm17 0v-14h13V0Z', botas) + P('M-28-9-16-66a16 14 0 0 1 32 0L28-9Q0-2-28-9Z', c)
            + P('M0-101c15 4 20 19 17 36H-17c-3-17 2-32 17-36Z', c2) + liña('M0-62V-12', c2, 2)).replace('M', 'M') if k == 1 else \
        f'<g transform="scale({k:.3f})">{capa(100, c, c2, botas)}</g>'


# ---------- Mobles ----------
def tipi(pes=True):
    s = liña('m-84 0 114-284M84 0-30-284M0 0v-292', CART_E, 7)
    s += P('M0-246-92 0H92Z', NATA) + P('M0-180-41 0h82Z', '#dd8f2b') + P('M0-132-24 0h48Z', '#f4bb4e') + P('M0-180-41 0h-23Z', '#f0dcb0')
    s += ''.join(C(x, y, 5, CORAL) for x, y in ((-24, -147), (26, -144), (52, -72), (68, -24), (-50, -74)))
    s += ''.join(C(x, y, 5, TEAL) for x, y in ((0, -208), (42, -108), (-38, -110), (-70, -24), (62, -46)))
    if pes:
        s += (f'<g class="pes" fill="{CORAL}"><path d="M-22 2v-22a11 13 0 0 1 22 0V2Z" transform="rotate(-9 -11 2)"/><path d="M3 2v-22a11 13 0 0 1 22 0V2Z" transform="rotate(9 14 2)"/>'
              + liña('m-23-16 21-3M-21-5l21-3m4-8 21 3M3-8l21 3', NATA, 3.5) + '</g>')
    return s


def andel():
    s = liña('M-33-116a32 32 0 0 1 64 0', CORAL, 10, ' style="stroke-linecap:butt"') + liña('M-22-116a21 21 0 0 1 42 0', NATA, 10, ' style="stroke-linecap:butt"') + liña('M-11-116a10 10 0 0 1 20 0', TEAL, 10, ' style="stroke-linecap:butt"')
    s += R(-46, -118, 92, 118, NATA, 4) + P('M-39-110h36v47h-36zM3-110h36v47H3zM-39-56h36v48h-36zM3-56h36v48H3z', '#e9b45c')
    s += P('M-36-100h7v37h-7z', CORAL) + P('M-28-105h7v42h-7z', TEAL) + P('M-20-97h6v34h-6z', NATA) + P('m-13-96 7-2 3 34-6 1Z', OLIVA) + C(21, -77, 14, CORAL) + liña('M8-81q13 7 26 0', NATA, 3)
    s += P('M-36-34h30l-3 26h-24Z', CART_E) + liña('M-37-27h32M-35-18h28', MAD, 2.5) + P('M8-24h16v16H8z', TEAL) + P('m16-41 9 15H7Z', CORAL) + P('M26-18h10v10H26z', NATA)
    return s


def libreria():
    s = R(-80, -214, 160, 214, MAD, 8) + R(-70, -204, 140, 196, '#e4bd80', 4)
    cores = [(CORAL, 0), (TEAL, 1), (MOST, 2), (OLIVA, 3), (NATA, 4), (CEO, 5), (AUGA, 2), (CORAL, 5), (MOST, 0)]
    for i, (c, m) in enumerate(cores):
        x, y = -66 + (i % 3) * 45, -196 + (i // 3) * 64
        d = NATA if c != NATA else CORAL
        s += R(x, y, 40, 48, c, 3)
        s += [C(x + 20, y + 22, 10, d), P(f'M{x + 20} {y + 10}l11 14-11 14-11-14Z', d), liña(f'M{x + 8} {y + 26}q6-7 12 0t12 0', d, 3.5),
              P(f'M{x + 20} {y + 12}l12 20H{x + 8}Z', d), liña(f'M{x + 10} {y + 16}h20M{x + 10} {y + 24}h20M{x + 10} {y + 32}h12', d, 3.5), C(x + 14, y + 20, 5, d) + C(x + 27, y + 28, 7, d)][m]
        if i % 3 == 2:
            s += R(-76, y + 44, 152, 11, MAD_E, 3)
    return s


def coxin(c=CORAL, w=130):
    return P(f'M{-w / 2} -6q-6-26 16-28 {w / 2 - 16}-8 {w - 32} 0 22 2 16 28-4 8-20 6-{w / 2 - 20} 4-{w - 40} 0-14 2-12-6Z', c)


def libro(c=TEAL):
    return P('M-34-22q17-9 34 0 17-9 34 0V8Q17-1 0 8-17-1-34 8Z', c) + P('M-29-24q15-7 29 1V3q-14-7-29-1ZM29-24Q14-31 0-23V3q14-7 29-1Z', NATA)


def pikler():
    """Triángulo coa rampla á dereita."""
    s = P('M-96 8h372a8 8 0 0 0 0-16H-96a8 8 0 0 0 0 16Z', '#8fa56b')
    s += liña('M-78-8 0-196 78-8', '#c98f4f', 12) + ''.join(C(round(-78 + 78 * t, 1), round(-8 - 188 * t, 1), 8, MAD) + C(round(78 - 78 * t, 1), round(-8 - 188 * t, 1), 8, MAD) for t in (.12, .31, .5, .69, .88))
    s += liña('M34-112 256-10', '#c98f4f', 15) + liña('m64-106-5 12m35 3-5 12m35 2-5 12m35 3-5 12m35 3-5 12m35 2-5 12', NATA, 4)
    return s


def esvara(pel=P2):
    """Peque baixando pola rampla (orixe: cu)."""
    s = liña('M4-6 34 0', '#c65a3f', 15) + P('M32 8V-8q12-2 16 8v8Z', T) + P('M-20 2V-36a20 17 0 0 1 40 0V2Z', MOST) + P('M-20-26h40v6h-40zM-20-14h40v6h-40z', NATA)
    s += brazo(-16, -38, -34, -52, -36, -76, MOST, pel) + brazo(16, -38, 36, -48, 44, -70, MOST, pel)
    return s + G(0, -73, cabeza(pel, 'rizo', NEGRO, dx=5, boca='aberta'))


def cocina(pota=True):
    s = R(-82, -214, 164, 214, NATA, 8) + R(-72, -204, 144, 92, '#f1e2bd', 5) + R(-72, -166, 144, 8, MAD)
    s += P('M-60-192h16v26h-16zM-38-186h14v20h-14z', TEAL) + C(-10, -177, 11, CORAL) + P('M12-196h22l-4 30H16Z', MOST) + P('M42-190h20v24H42z', SALVIA)
    s += liña('M20-158v14M36-158v14M52-158v14', MAD_E, 2.5) + C(20, -138, 7, CART_E) + P('M33-146h6v18h-6z', CART_E) + P('M48-146h8l3 16H45Z', CORAL)
    s += R(-88, -112, 176, 13, MAD, 4) + R(-70, -86, 66, 74, SALVIA, 6) + R(-60, -72, 46, 32, T, 5) + R(-56, -26, 38, 5, NATA, 2) + R(6, -86, 64, 74, SALVIA, 6) + C(16, -50, 4, NATA)
    s += ''.join(C(x, -92, 3.5, CORAL) for x in (-58, -44, -30, -16)) + liña('M44-112v-18q0-9-10-9', AREA, 5)
    if pota:
        s += G(-36, -112, P('M-30-34h60v26q0 8-8 8h-44q-8 0-8-8Z', CORAL) + R(-34, -40, 68, 8, '#c65a3f', 4) + liña('M-34-22h-8M34-22h8', '#c65a3f', 6))
    return s


def vapor():
    return f'<g class="vapor">{liña("M-14 0q-9-10 0-20t0-20", NATA, 5)}{liña("M4-4q-9-10 0-20t0-20", NATA, 5)}{liña("M22 0q-9-10 0-20t0-20", NATA, 5)}</g>'


def mesa(w=280, h=88, mantel=None):
    s = R(-w / 2 + 14, -h + 6, 15, h - 6, MAD_E) + R(w / 2 - 29, -h + 6, 15, h - 6, MAD_E)
    if mantel:
        n = round(w / 40)
        p = w / n
        s += P(f'M{-w / 2} {-h + 4}h{w}v26' + f'q{-p / 2} 18 {-p} 0' * n + 'Z', mantel)
    return s + R(-w / 2 - 6, -h - 6, w + 12, 14, MAD, 6)


def tallo(c=NATA, h=48):
    return liña(f'M-20 0-14 {-h + 6}M20 0 14 {-h + 6}', MAD_E, 7) + R(-26, -h, 52, 11, c, 5)


def cesto():
    s = P('M-26-34q-10-26 8-26 8-16 22-2 24-10 22 28Z', AUGA) + P('M-4-36q-2-26 16-20 18 0 12 20Z', CORAL)
    return s + P('M-36-38h72L28 0h-56Z', CART_E) + liña('M-35-28h70M-33-17h66M-31-7h62', MAD, 3) + R(-40, -44, 80, 9, MAD_E, 4)


def aneis():
    s = R(-30, -10, 60, 10, MAD, 5) + R(-4, -78, 8, 70, MAD_E, 4)
    for i, (w, c) in enumerate(((56, TEAL), (46, SALVIA), (37, MOST), (28, CORAL))):
        s += R(-w / 2, -25 - i * 15, w, 14, c, 7)
    return s


def torre(triangulo=True):
    s = P('M-70-120a10 10 0 0 1 10-10H60a10 10 0 0 1 10 10V0H30v-40a30 30 0 0 0-60 0V0h-40Z', AUGA) + R(-46, -222, 92, 86, MOST, 9)
    if triangulo:
        s += G(0, -230, P('M0-66 46 0h-92Z', CORAL, f' stroke="{CORAL}" stroke-width="12" stroke-linejoin="round"'))
    return s


def mochila(c, c2):
    return liña('M-9-66q9-16 18 0', c2, 5) + P('M-28-6v-36q0-26 28-26t28 26v36q0 8-8 8h-40q-8 0-8-8Z', c) + R(-20, -28, 40, 26, c2, 6) + liña('M-20-18h40', c, 3) + C(0, -46, 6, NATA)


# ---------- Parede ----------
def xanela(w=120, h=130, ceo=CEO, chove=True, sol=False, redonda=False):
    i = next(_n)
    forma = C(0, 0, w / 2, '#000') if redonda else R(-w / 2, -h / 2, w, h, '#000', 8)
    marco = C(0, 0, w / 2 + 11, PAREDE) if redonda else R(-w / 2 - 11, -h / 2 - 11, w + 22, h + 22, PAREDE, 14)
    s = f'<clipPath id="x{i}">{forma}</clipPath>' + marco + f'<g clip-path="url(#x{i})">' + R(-w / 2, -h / 2, w, h, ceo)
    if sol:
        s += C(w / 5, -h / 6, 20, MOST)
    s += P(f'M{-w / 2} {h * .32}q{w / 4}-16 {w / 2} 0t{w / 2} 0V{h / 2}H{-w / 2}Z', MAR if not sol else TEAL)
    if chove:
        d = ''.join(f'M{x} {y}l-7 14' for x in range(int(-w / 2) + 4, int(w / 2) + 60, 24) for y in range(int(-h / 2) - 60 + (x % 3) * 13, int(h / 2), 40))
        s += f'<g class="gotas">{liña(d, "#dcebe8", 2.4)}</g>'
    s += '</g>' + liña(f'M0 {-h / 2}V{h / 2}M{-w / 2} 0H{w / 2}', PAREDE, 8, ' style="stroke-linecap:butt"')
    return s + ('' if redonda else R(-w / 2 - 18, h / 2 + 6, w + 36, 11, NATA, 5))


def reloxo(h, m, sector=None, r=40):
    s = C(0, 0, r + 7, TEAL) + C(0, 0, r, NATA)
    if sector:
        a, b = (math.radians(x) for x in sector)
        s += P(f'M0 0L{r * .86 * math.sin(a):.1f} {-r * .86 * math.cos(a):.1f}A{r * .86} {r * .86} 0 0 1 {r * .86 * math.sin(b):.1f} {-r * .86 * math.cos(b):.1f}Z', MOST)
    s += ''.join(f'<path d="M0 {-r + 5}v{7 if k % 3 == 0 else 4}" stroke="{T}" stroke-width="3" transform="rotate({k * 30})"/>' for k in range(12))
    s += f'<path d="M0 3V{-r * .5}" stroke="{T}" stroke-width="6" stroke-linecap="round" transform="rotate({(h % 12 + m / 60) * 30})"/>'
    s += f'<path d="M0 3V{-r * .74}" stroke="{CORAL}" stroke-width="4" stroke-linecap="round" transform="rotate({m * 6})"/>'
    return s + C(0, 0, 4, T)


def grilanda(x0, x1, y, cae=44, n=9, cores=(CORAL, TEAL, NATA, OLIVA)):
    s = liña(f'M{x0} {y}Q{(x0 + x1) / 2} {y + 2 * cae} {x1} {y}', MAD_E, 3) + C(x0, y, 5, MAD_E) + C(x1, y, 5, MAD_E)
    for i in range(n):
        t = (i + .5) / n
        x = x0 + (x1 - x0) * t
        yy = y + 4 * cae * t * (1 - t)
        s += f'<path d="M-16 0h32L1 32Z" fill="{cores[i % len(cores)]}" transform="translate({x:.1f} {yy:.1f}) rotate({(1 - 2 * t) * 10:.1f})"/>'
    return s


def cadro(c, motivo, rot=0):
    m = {'casa': P('M-14 8V-6L0-18 14-6V8Z', CORAL) + R(-4, -2, 8, 10, MOST), 'sol': C(0, -4, 9, MOST) + liña('M0-20v-4M0 12v4M-16-4h-4M16-4h4M-11-15l-3-3M11-15l3-3M-11 7l-3 3M11 7l3 3', MOST, 3),
         'barco': P('M-16 4h32l-6 9h-20Z', TEAL) + P('M0-18V1h-13Z', CORAL) + P('M3-14V1h10Z', MOST)}[motivo]
    return f'<g transform="rotate({rot})">{R(-28, -30, 56, 58, c, 3)}{m}{R(-6, -36, 12, 10, CORAL, 2)}</g>'


def globo(c, corda=90):
    return liña(f'M0 34q-10 {corda / 3} 0 {corda * .6}t0 {corda * .4}', T, 2, ' opacity=".5"') + f'<ellipse rx="27" ry="33" fill="{c}"/>' + P('M-5 32h10l-5-6Z', c) + liña('M-13-14q3-9 11-11', NATA, 4, ' opacity=".7"')


def vela(i, x, y, c):
    return (f'<g class="vela" data-n="{i}" transform="translate({x} {y})">' + R(-4, -34, 8, 34, c, 3) + liña('M-4-8l8-5M-4-19l8-5', NATA, 2.5)
            + f'<g class="chama">{P("M0-62c8 9 9 15 7 20a7.500 7.500 0 0 1-14 0c-2-5-1-11 7-20Z".replace("7.500", "7.5"), CORAL)}{P("M0-51c4 5 4 8 3 10a3.500 3.500 0 0 1-6 0c-1-2-1-5 3-10Z".replace("3.500", "3.5"), "#fbd36b")}</g>'
            + f'<g class="fume">{liña("M0-40q-6-7 0-14t0-14", "#8d978f", 3)}</g></g>')


def torta(velas=8, acesas=None):
    s = f'<ellipse cy="-4" rx="132" ry="10" fill="{AUGA}"/>'
    s += R(-104, -70, 208, 66, '#f7c9b3', 10) + P('M-104-60q0-12 12-12H92q12 0 12 12v10' + 'q-13 22-26 0' * 8 + 'Z', NATA) + ''.join(C(-90 + k * 30, -22, 5, (CORAL, TEAL, MOST)[k % 3]) for k in range(7))
    s += R(-74, -124, 148, 56, CORAL, 10) + P('M-74-114q0-12 12-12H62q12 0 12 12v8' + 'q-12.300 20-24.700 0'.replace('.300', '.3').replace('.700', '.7') * 6 + 'Z', NATA)
    cs = (TEAL, MOST, AUGA, CORAL, OLIVA, TEAL, MOST, AUGA)
    orde = (3, 4, 2, 5, 1, 6, 0, 7)
    vs = ''.join(vela(orde.index(k) + 1, -59.5 + k * 17, -122, cs[k]) for k in range(8) if orde.index(k) < velas)
    return vs + s


def cabana():
    """Cabana de mantas entre dúas cadeiras."""
    cad = liña('M-24 0v-196M24 0v-196M-24-60h48M-24-150h48M-24-180h48', MAD_E, 9)
    s = G(-196, 0, cad) + G(196, 0, cad)
    s += P('M-214-196Q-104-150 0-206 104-150 214-196L236 0H-236Z', '#e58f6f') + P('M-214-196Q-104-150 0-206 104-150 214-196L217-168Q104-124 0-180-104-124-217-168Z', CORAL)
    s += ''.join(C(x, y, 7, NATA) for x, y in ((-176, -110), (-140, -60), (-196, -44), (-120, -116), (176, -110), (140, -60), (196, -44), (120, -116), (-160, -20), (160, -20)))
    s += f'<path class="luz-cabana" d="M-88 0Q-70-138 0-146 70-138 88 0Z" fill="#f4bb4e"/>' + P('M-88 0Q-70-138 0-146-46-120-58 0Z', NATA) + P('M88 0Q70-138 0-146 46-120 58 0Z', NATA)
    s += ''.join(R(x - 5, y - 14, 10, 24, c, 3) for x, y, c in ((-206, -196, TEAL), (0, -206, MOST), (206, -196, TEAL)))
    return s


def casa_carton(w, h, tipo, n, c=CART):
    e, k = CART_E, f'<g class="pinta" data-n="{n}">'
    if tipo == 'punta':
        s = P(f'M{-w / 2} 0V{-h}L0 {-h - w * .55} {w / 2} {-h}V0Z', c, ' class="tinta"') + liña(f'M{-w / 2 - 8} {-h + 6}L0 {-h - w * .55 - 2} {w / 2 + 8} {-h + 6}', e, 10)
    elif tipo == 'torre':
        s = P(f'M{-w / 2} 0V{-h}h{w / 5}v12h{w / 5}v-12h{w / 5}v12h{w / 5}v-12h{w / 5}V0Z', c, ' class="tinta"') + liña(f'M0 {-h + 8}v-44', e, 5) + P(f'M2 {-h - 36}l30 10-30 11Z', CORAL)
    else:
        s = P(f'M{-w / 2} 0V{-h}Q0 {-h - 44} {w / 2} {-h}V0Z', c, ' class="tinta"')
    s += P(f'M-12 0v-30a12 12 0 0 1 24 0V0Z', '#6d4526')
    arriba = -h - 4 if tipo == 'arco' else -h + 26
    for x, y in ((-w / 4, arriba), (w / 4, arriba)) if h > 70 or tipo == 'arco' else ((0, -h + 14),):
        s += R(x - 8, y, 16, 18, NATA, 2) + liña(f'M{x} {y}v18M{x - 8} {y + 9}h16', e, 2.5)
    return k + s + liña(f'M{-w / 2 + 5} -8v-14', CART_C, 4) + '</g>'


def pote(c, lata=NATA):
    return P('M-15-26h30l-3 26h-24Z', lata) + f'<ellipse cy="-26" rx="15" ry="5" fill="{c}"/>' + P('M-15-26q0 14 5 16 5-2 4-11Z', c)


def pincel(c, rot=0):
    return f'<g transform="rotate({rot})">{liña("M0 0V-34", MAD_E, 5)}{R(-4, -44, 8, 11, AREA)}{P("M-5-43q5-20 10 0Z", c)}</g>'


# ---------- Fóra ----------
def casa_mini(s=1, luz='#f9cf74'):
    d = R(-54, -96, 108, 96, PAREDE) + P('M-54-94 0-142 54-94Z', PAREDE) + R(-42, -84, 84, 84, luz) + P('M-42-84 0-122 42-84Z', luz)
    d += P('M-14-66-34 0H6Z', NATA) + P('M-14-40-24 0h20Z', '#dd8f2b') + R(14, -34, 22, 34, NATA) + C(25, -44, 8, CORAL) + liña('M-34-84Q0-66 34-84', MAD_E, 2) + P('M-22-79h10l-5 10ZM-5-75H5L0-65ZM12-79h10l-5 10Z', CORAL)
    return G(0, 0, d + liña('M-66-86 0-144 66-86', CORAL, 14) + R(24, -152, 14, 34, '#c65a3f'), s)


def edificio(w, h, c, plantas, col, galeria=False, acesas=(), tellado='plano', luz='#f9cf74', escuro='#22434b'):
    s = R(-w / 2, -h, w, h, c)
    if tellado == 'punta':
        s += P(f'M{-w / 2 - 6} {-h}L0 {-h - 30} {w / 2 + 6} {-h}Z', '#8c4a3a')
    else:
        s += R(-w / 2 - 4, -h - 7, w + 8, 8, '#8d978f')
    ph = (h - 14) / plantas
    for f in range(plantas):
        y = -h + 12 + f * ph
        if galeria and f < plantas - 1:
            s += R(-w / 2 + 8, y - 2, w - 16, ph - 8, '#e8ece2')
        for k in range(col):
            pw = (w - 20) / col
            on = (f * col + k) in acesas
            s += R(round(-w / 2 + 10 + k * pw + 3, 1), round(y + 2, 1), round(pw - 6, 1), round(ph - 18, 1), luz if on else escuro, 1.5)
    return s


def faro(h=170, varanda=T):
    k = h / 170
    return G(0, 0, '<g class="feixe-g"><path class="feixe" d="M-4-152-420-226v150Z" fill="#fce6ad"/></g>' + P('M-24 0-16-132h32L24 0Z', '#eef0e6') + P('M-20.500-58h41L23-22h-46Z'.replace('.500', '.5'), CORAL) + P('M-17.500-104h35l2 26h-39Z'.replace('.500', '.5'), CORAL)
             + R(-24, -142, 48, 11, varanda, 3) + R(-12, -164, 24, 22, '#fce6ad') + P('M-16-164q16-26 32 0Z', CORAL) + liña('M0-176v-10', T, 3), k)


def buzon():
    return R(-24, -112, 48, 108, MOST, 6) + P('M-28-106a28 24 0 0 1 56 0Z', '#d99a24') + R(-17, -92, 34, 8, T, 3) + R(-15, -70, 30, 26, NATA, 3) + liña('M-9-62h18M-9-54h12', T, 2.5) + R(-28, -8, 56, 8, '#b97f17', 3)


def gaivota():
    return (liña('M-7 0v-14M6 0v-14', MOST, 3.5) + P('M-54-25-30-31C-16-42 8-42 21-31c7 7 3 17-11 19-20 3-33-1-42-8Z', NATA)
            + P('M-44-27c18-9 38-8 50 2-13 9-34 8-50-2Z', '#9db7b7') + C(23, -38, 11, NATA) + P('m32-41 16 5-15 4Z', MOST) + C(27, -40, 2, T))


def papaventos(cola=True):
    s = P('M0-82-56-12H0Z', MOST) + P('M0-82 56-12H0Z', AUGA) + P('M-56-12 0 92V-12Z', CORAL) + P('M56-12 0 92V-12Z', '#aab077') + f'<path d="M0-82V92M-56-12H56" stroke="{NATA}" stroke-width="4"/>'
    if cola:
        s += f'<g class="cola">{liña("M0 92c-6 34-44 26-46 56s-28 38-58 32", NATA, 3.5)}{P("m-22 120-17-9 4 19Zm0 0 13 14 4-19Z", AUGA)}{P("m-47 152-18-8 6 19Zm0 0 17 10 1-19Z", CORAL)}{P("m-86 180-15-13-2 19Zm0 0 13 14 5-18Z", MOST)}</g>'
    return s


def rexistradora():
    s = R(-46, -26, 92, 26, '#c65a3f', 6) + P('M-40-26-30-74H30L40-26Z', CORAL) + R(-26, -100, 52, 26, TEAL, 5) + R(-20, -95, 40, 16, NATA, 3)
    s += ''.join(C(-18 + (k % 4) * 12, -60 + (k // 4) * 12, 4, (NATA, MOST, AUGA)[k % 3]) for k in range(12))
    return s + R(-12, -16, 24, 5, NATA, 2)


def froita():
    s = C(-34, -44, 15, '#e08a2e') + C(-6, -48, 15, CORAL) + C(22, -46, 15, MOST) + C(-20, -60, 14, SALVIA) + C(8, -64, 14, '#e08a2e') + liña('M-20-74v-7M8-78v-7', CART_E, 3)
    return s + P('M-52-38H46L40 0h-86Z', CART) + liña('M-50-25h94M-48-12h90', CART_E, 3)
