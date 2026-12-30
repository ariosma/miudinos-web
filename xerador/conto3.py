"""«A peza que non tiña oco»: os textos e as dez láminas. O reparto común e a maqueta están en libro.py.

Todo sae dunha soa táboa. As pezas (Bóla, Dado e Pico) teñen a súa forma nun só sitio, FORMAS, e dela saen a peza, o oco
da caixa, o raio de lúa e o cóbado de Nube no que encaixa. A veta tamén é unha soa: cada peza leva o anaco que lle toca
segundo de onde se cortou; por iso, cando volve ao seu sitio, as liñas seguen dunha madeira á outra.
Orixe de cada peza: o seu centro. Orixe de Nube: o centro da base, no chan.
"""
from conto2 import cunca, de_noite
from libro import *

_r = random.Random
PINO, PINO_E, VETA, FURO = '#efcf9b', '#cd9d60', '#d6a86c', '#c08d4f'
NOGAL, NOGAL_C, NOGAL_E, NOGAL_D = '#b57b48', '#c98f58', '#8f5c33', '#4a2f1d'
CORAL_V, TEAL_V, MOST_V = '#d5634a', '#306a6f', '#d0941f'
BOCA = '#8e3b2a'
elipse = lambda x, y, rx, ry, c, extra='': f'<ellipse cx="{n1(x)}" cy="{n1(y)}" rx="{n1(rx)}" ry="{n1(ry)}" fill="{c}"{extra}/>'


# ====================== Xeometría ======================
def desprazar(e, k):
    """A paralela dunha recta ou dun arco, k unidades cara a dentro da figura."""
    if e[0] == 'c':
        return ('c', e[1], e[2], e[3] - k * e[4], e[4])
    _, x1, y1, x2, y2 = e
    l = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / l * k, (x2 - x1) / l * k
    return ('l', x1 + nx, y1 + ny, x2 + nx, y2 + ny)


def cortes(a, b):
    if a[0] == 'l' and b[0] == 'l':
        (_, x1, y1, x2, y2), (_, x3, y3, x4, y4) = a, b
        t = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / ((x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3))
        return [(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)]
    if a[0] == 'l':
        a, b = b, a
    _, cx, cy, r, _ = a
    if b[0] == 'l':
        _, x1, y1, x2, y2 = b
        l = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / l, (y2 - y1) / l
        t = (cx - x1) * ux + (cy - y1) * uy
        px, py = x1 + ux * t, y1 + uy * t
        h = r * r - (px - cx) ** 2 - (py - cy) ** 2
    else:
        _, x2, y2, r2, _ = b
        d = math.hypot(x2 - cx, y2 - cy)
        k = (r * r - r2 * r2 + d * d) / (2 * d)
        px, py, ux, uy = cx + (x2 - cx) / d * k, cy + (y2 - cy) / d * k, -(y2 - cy) / d, (x2 - cx) / d
        h = r * r - k * k
    assert h > -.01, f'non se cortan {a} {b}'
    h = math.sqrt(max(0, h))
    return [(px + ux * h, py + uy * h), (px - ux * h, py - uy * h)]


def _tanxente(e, p):
    if e[0] == 'l':
        l = math.hypot(e[3] - e[1], e[4] - e[2])
        return (e[3] - e[1]) / l, (e[4] - e[2]) / l
    return -(p[1] - e[2]) / e[3] * e[4], (p[0] - e[1]) / e[3] * e[4]


def _toca(e, p):
    """O punto de e máis preto de p."""
    if e[0] == 'c':
        d = math.hypot(p[0] - e[1], p[1] - e[2])
        return e[1] + (p[0] - e[1]) / d * e[3], e[2] + (p[1] - e[2]) / d * e[3]
    _, x1, y1, x2, y2 = e
    t = ((p[0] - x1) * (x2 - x1) + (p[1] - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return x1 + (x2 - x1) * t, y1 + (y2 - y1) * t


def contorno(lista):
    """Serra unha figura, no sentido do reloxo. Cada elemento é unha recta ('l', x1, y1, x2, y2) ou un arco ('c', x, y, r, 1 cara a
    fóra ou -1 cara a dentro), co radio do canto que fai co seguinte e unha pista de onde está ese canto."""
    preto = lambda ps, q: min(ps, key=lambda p: math.hypot(p[0] - q[0], p[1] - q[1]))
    n, xuntas = len(lista), []
    for i, (a, f, pista) in enumerate(lista):
        b = lista[(i + 1) % n][0]
        p = preto(cortes(a, b), pista)
        (ax, ay), (bx, by) = _tanxente(a, p), _tanxente(b, p)
        if not f:
            xuntas.append((p, p, None))
            continue
        s = 1 if ax * by - ay * bx > 0 else -1
        c = preto(cortes(desprazar(a, f * s), desprazar(b, f * s)), p)
        xuntas.append((_toca(a, c), _toca(b, c), ('c', *c, f, s)))
    s = []
    for i, (e, _, _) in enumerate(lista):
        s.append((e, xuntas[i - 1][1], xuntas[i][0]))
        if xuntas[i][2]:
            s.append((xuntas[i][2], xuntas[i][0], xuntas[i][1]))
    return s


def _xiro(e, a, b):
    t0, t1 = math.atan2(a[1] - e[2], a[0] - e[1]), math.atan2(b[1] - e[2], b[0] - e[1])
    return ((t1 - t0) * e[4]) % (2 * math.pi), t0


def camiño(anacos):
    s = f'M{n1(anacos[0][1][0])} {n1(anacos[0][1][1])}'
    for e, a, b in anacos:
        s += f'L{n1(b[0])} {n1(b[1])}' if e[0] == 'l' else f'A{n1(e[3])} {n1(e[3])} 0 {int(_xiro(e, a, b)[0] > math.pi)} {int(e[4] > 0)} {n1(b[0])} {n1(b[1])}'
    return s + 'Z'


def poligono(anacos, paso=.1):
    pts = []
    for e, a, b in anacos:
        pts.append(a)
        if e[0] == 'c':
            d, t0 = _xiro(e, a, b)
            m = max(1, int(d / paso))
            pts += [(e[1] + e[3] * math.cos(t0 + e[4] * d * k / m), e[2] + e[3] * math.sin(t0 + e[4] * d * k / m)) for k in range(1, m)]
    return pts


def dentro_de(poli, x, y):
    r = False
    for (x1, y1), (x2, y2) in zip(poli, poli[1:] + poli[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            r = not r
    return r


# ---------- As tres formas ----------
RB = 42                                  # raio de Bóla
LD, FD = 40, 13                          # medio lado de Dado e o radio dos seus cantos
TB, TH, FT, TP = 55, 97, 12, 31          # Pico: media base, altura, cantos e canto queda a base por debaixo do centro


def forma(cal, marxe=0):
    """O contorno dunha peza arredor do seu centro. marxe: canto medra por todos os lados, para facerlle un oco."""
    m = marxe
    if cal == 'bola':
        e = ('c', 0, 0, RB + m, 1)
        return [(e, (RB + m, 0), (-RB - m, 0)), (e, (-RB - m, 0), (RB + m, 0))]
    if cal == 'dado':
        h = LD + m
        v, f = [(-h, -h), (h, -h), (h, h), (-h, h)], FD + m
    else:
        k = m / math.sin(math.atan2(TH, TB) / 2) * math.cos(math.atan2(TH, TB) / 2)
        v, f = [(-TB - k, TP + m), (0, TP - TH - m * math.hypot(TB, TH) / TB), (TB + k, TP + m)], FT + m
    return contorno([(('l', *a, *b), f, b) for a, b in zip(v, v[1:] + v[:1])])


FORMAS = {k: camiño(forma(k)) for k in ('bola', 'dado', 'pico')}
OCOS = {k: camiño(forma(k, 3)) for k in FORMAS}
CHAN = {'bola': RB, 'dado': LD, 'pico': TP}  # do centro ao chan
TINTA = {'bola': (CORAL, CORAL_V), 'dado': (TEAL, TEAL_V), 'pico': (MOST, MOST_V)}


# ---------- Nube: o que queda da táboa cando se cortan as outras tres ----------
SITIO = {'bola': (-142, -80), 'dado': (128, -128), 'pico': (66, -TP)}
MAN_N = (-44, -66, .74, -11)  # onde leva o oco da man, a escala e o xiro


def _nube():
    w, v, xi = 164, 150, SITIO['dado'][0] - LD
    (bx, by), (_, dy), (ax, _) = SITIO['bola'], SITIO['dado'], SITIO['pico']
    recta = lambda *p: ('l', *p)
    return contorno([
        (recta(ax - TB, 0, -w, 0), 20, (-w, 0)), (recta(-w, 0, -w, -44), 9, (-w, -44)), (('c', bx, by, RB, -1), 9, (-w, -116)), (recta(-w, -116, -w, -158), 19, (-w, -158)), (recta(-w, -158, -120, -158), 10, (-138, -158)),
        (('c', -100, -186, 46, 1), 9, (-84, -230)), (('c', -24, -214, 66, 1), 9, (36, -244)), (('c', 64, -216, RB, 1), 10, (100, -212)),
        (recta(90, dy - 84, v, dy - 84), 19, (v, dy - 84)), (recta(v, dy - 84, v, dy - LD), 9, (v, dy - LD)), (recta(v, dy - LD, xi, dy - LD), FD, (xi, dy - LD)), (recta(xi, dy - LD, xi, dy + LD), FD, (xi, dy + LD)), (recta(xi, dy + LD, v, dy + LD), 9, (v, dy + LD)),
        (recta(v, dy + LD, v, -42), 18, (v, -42)), (recta(v, -42, 84, -42), 9, (ax + 31, -42)), (recta(ax + TB, 0, ax, -TH), FT, (ax, -TH)), (recta(ax, -TH, ax - TB, 0), 15, (ax - TB, 0))])


def _man():
    """A man dunha crianza, coa palma cara abaixo. Uns 100 de alto; orixe: o centro da palma."""
    # base, xiro, longo e grosor de cada dedo, do polgar ao maimiño
    dedos = ((-10, 30, -61, 46, 8.8), (-19.5, 1, -21, 33, 7.4), (-6.3, -5, -6, 38, 7.7), (7.6, -4, 8.5, 35, 7.5), (20.5, 3, 24, 26, 6.9))
    lista = []
    for bx, by, xiro, l, r in dedos:
        ux, uy = math.sin(math.radians(xiro)), -math.cos(math.radians(xiro))
        tx, ty = bx + ux * l, by + uy * l
        lista.append((('l', bx + uy * r, by - ux * r, tx + uy * r, ty - ux * r), ('c', tx, ty, r, 1), ('l', tx - uy * r, ty + ux * r, bx - uy * r, by + ux * r)))
    s = []
    for i, (sobe, punta, baixa) in enumerate(lista):
        s += [(sobe, 0, sobe[3:]), (punta, 0, baixa[1:3])]
        s.append((baixa, (6, 2.6, 2.6, 2.6)[i], cortes(baixa, lista[i + 1][0])[0]) if i < 4 else (baixa, 18, (29, 8)))
    return contorno(s + [(('c', 2, 19, 28.5, 1), 30, (-18, 40))])


NUBE_C, MAN_C = _nube(), _man()
NUBE, MAN = camiño(NUBE_C), camiño(MAN_C)

# ---------- A veta ----------
# Nós da madeira: x, y, canto se estende a cada lado e canto aparta as liñas. O primeiro é a man; os outros tres están xusto
# onde a serra separou cada peza, así que cada unha leva medio nó.
NOS = ((MAN_N[0], MAN_N[1] + 2, 62, 34, 37), (-101, -72, 32, 15, 15), (88, -134, 36, 17, 15), (45, -40, 30, 15, 14), (-52, -238, 40, 15, 9))


def _liñas():
    r, s, y = _r(4), [], -278
    while y < 6:
        s.append((y, r.uniform(0, 6), r.uniform(.6, 2)))
        y += 15 * r.uniform(.72, 1.28)
    return s


LIÑAS = _liñas()


def onda_veta(l, x):
    y, fase, amp = l
    s = y + amp * math.sin(x / 46 + fase) + .7 * amp * math.sin(x / 19 + 2 * fase)
    for kx, ky, rx, ry, q in NOS:
        s += math.copysign(q, y - ky) * math.exp(-((x - kx) / rx) ** 2 - abs(y - ky) / ry)
    return s


def veta(poli, dx=0, dy=0, x0=-200, x1=200):
    """A parte da veta que cae dentro dun polígono, xa levada á orixe da peza."""
    s = ''
    for l in LIÑAS:
        xs = [x for x in range(x0, x1) if dentro_de(poli, x, onda_veta(l, x))]
        # ao chegar a un bordo de través, remata nel; se corre pegada a el, apártase antes
        folga = lambda x: all(dentro_de(poli, x, onda_veta(l, x) + k) for k in (-2, 2))
        cortes_ = [i for i in range(1, len(xs)) if xs[i] - xs[i - 1] > 1]
        for i, j in zip([0] + cortes_, cortes_ + [len(xs)]):
            tramo = xs[i:j]
            boas = [k for k, x in enumerate(tramo) if folga(x)]
            if not boas:
                continue
            tramo = tramo[boas[0] if boas[0] > 5 else 0:boas[-1] + 1 if len(tramo) - boas[-1] > 6 else None]
            if len(tramo) < 10:
                continue
            a, b = tramo[0] + .6, tramo[-1] - .6
            n = max(1, round((b - a) / 28))
            d = (b - a) / n
            y = lambda x: onda_veta(l, x)
            s += f'M{n1(a - dx)} {n1(y(a) - dy)}'
            for k in range(n):
                p, q = a + d * k, a + d * (k + 1)
                s += f'c{n1(d / 3)} {n1((y(p + .5) - y(p - .5)) * d / 3)} {n1(d * 2 / 3)} {n1(y(q) - y(p) - (y(q + .5) - y(q - .5)) * d / 3)} {n1(d)} {n1(y(q) - y(p))}'
    return s


def medio_no(poli, x, y, dx=0, dy=0):
    """Os aneis dun nó da madeira, só ata onde chega a figura."""
    s = ''
    for rx, ry in ((5, 3.4), (11, 7.4), (18, 12)):
        dentro = [dentro_de(poli, x + rx * math.cos(a), y + ry * math.sin(a)) for a in (math.radians(k) for k in range(360))]
        if all(dentro) or not any(dentro):
            continue
        i = next(k for k in range(360) if dentro[k] and not dentro[k - 1])
        n = next(k for k in range(1, 360) if not dentro[(i + k) % 360])
        a, b = math.radians(i), math.radians(i + n - 1)
        s += f'M{n1(x + rx * math.cos(a) - dx)} {n1(y + ry * math.sin(a) - dy)}A{rx} {ry} 0 {int(n > 180)} 1 {n1(x + rx * math.cos(b) - dx)} {n1(y + ry * math.sin(b) - dy)}'
    return s


def veta_de(poli, dx=0, dy=0):
    return veta(poli, dx, dy) + ''.join(medio_no(poli, x, y, dx, dy) for x, y, *_ in NOS[1:4])


fibra = lambda d, c: liña(d, c, 2.2, ' style="stroke-linecap:butt"')
VETA_N = veta_de(poligono(NUBE_C))
VETAS = {k: veta_de([(x + SITIO[k][0], y + SITIO[k][1]) for x, y in poligono(forma(k))], *SITIO[k]) for k in FORMAS}


# ====================== Caras ======================
# centro dos ollos, separación, raio, altura da boca e meixelas (x, y, raio, cor, opacidade)
_pisca = iter(range(1, 999))
CARA = {
    'bola': (0, -5, 14.5, 11, 17, (26, 11, 5.5, '#f6b09a', .75)),
    'dado': (0, -8, 15.5, 10.5, 15, (27, 10, 5.5, CORAL, .8)),
    'pico': (0, -2, 12, 9.5, 17, (21, 15, 4.6, CORAL, .75)),
    'nube': (-26, -178, 31, 17.5, -148, (49, -157, 9.5, CORAL, .42)),
}


def ollos(x, y, d, r, como='abertos', dx=0, dy=0, pel=PINO, tinta=T):
    """abertos, pratos (como pratos), medio, pechados, felices, forza (apertados), mareados ou un de cada (guiño)."""
    s, meniñas, lin = '', '', max(2.6, r * .24)
    palpebras = ''
    for k in (-1, 1):
        cx = x + k * d
        if como == 'pechados':
            s += liña(f'M{n1(cx - r * .8)} {n1(y + 1)}q{n1(r * .8)} {n1(r * .75)} {n1(r * 1.6)} 0', tinta, n1(lin))
        elif como == 'felices':
            s += liña(f'M{n1(cx - r * .8)} {n1(y + r * .35)}q{n1(r * .8)} {n1(-r * .95)} {n1(r * 1.6)} 0', tinta, n1(lin))
        elif como == 'forza':
            s += liña(f'M{n1(cx - k * r * .7)} {n1(y - r * .6)}L{n1(cx + k * r * .55)} {n1(y)} {n1(cx - k * r * .7)} {n1(y + r * .6)}', tinta, n1(lin))
        elif como == 'mareados':
            s += C(n1(cx), y, r, NATA) + liña('M{} {}'.format(n1(cx), n1(y)) + ''.join(f'L{n1(cx + r * .8 * t / 22 * math.cos(t * .62 * k))} {n1(y + r * .8 * t / 22 * math.sin(t * .62 * k))}' for t in range(2, 23, 1)), T, n1(max(1.8, r * .13)))
        else:
            g_ = r * (1.22 if como == 'pratos' else 1)
            m = r * (.36 if como == 'pratos' else .52)
            s += C(n1(cx), y, n1(g_), NATA)
            meniñas += C(n1(cx + dx), n1(y + dy), n1(m), T) + C(n1(cx + dx - m * .34), n1(y + dy - m * .38), n1(m * .3), NATA)
            if como == 'medio':
                palpebras += P(f'M{n1(cx - g_ - .8)} {n1(y + .5)}a{n1(g_ + .8)} {n1(g_ + .8)} 0 0 1 {n1(2 * g_ + 1.6)} 0Z', pel) + liña(f'M{n1(cx - g_)} {n1(y + .5)}h{n1(2 * g_)}', T, n1(lin * .9))
    # onde están, para onde miran e canto poden moverse
    return s + (f'<g class="meniñas" data-ollos="{n1(x)} {n1(y)} {n1(dx)} {n1(dy)} {n1(r)}">{meniñas}</g>' if meniñas else '') + palpebras


def boca(x, y, como='sorriso', k=1, tinta=T):
    q = lambda v: n1(v * k)
    if como == 'sorriso':
        return liña(f'M{n1(x - 7 * k)} {y}q{q(7)} {q(7)} {q(14)} 0', tinta, q(3))
    if como == 'aberta':
        return P(f'M{n1(x - 9 * k)} {n1(y - 1)}h{q(18)}a{q(9)} {q(9)} 0 0 1 {q(-18)} 0Z', BOCA)
    if como == 'o':
        return elipse(x, y + 2 * k, 4 * k, 5 * k, BOCA)
    if como == 'O':
        return elipse(x, y + 3 * k, 6 * k, 8 * k, BOCA)
    if como == 'recta':
        return liña(f'M{n1(x - 6 * k)} {n1(y + 2 * k)}h{q(12)}', tinta, q(3))
    if como == 'ondas':
        return liña(f'M{n1(x - 9 * k)} {n1(y + 2 * k)}q{q(3)} {q(-5)} {q(6)} 0t{q(6)} 0t{q(6)} 0', tinta, q(3))
    if como == 'triste':
        return liña(f'M{n1(x - 6 * k)} {n1(y + 4 * k)}q{q(6)} {q(-6)} {q(12)} 0', tinta, q(3))
    if como == 'dentes':
        return R(n1(x - 9 * k), n1(y - 2 * k), q(18), q(9), NATA, q(4)) + liña(f'M{n1(x - 3 * k)} {n1(y - 2 * k)}v{q(9)}M{n1(x + 3 * k)} {n1(y - 2 * k)}v{q(9)}', T, q(1.4))
    return ''


def cara_de(quen, como='abertos', b='sorriso', dx=0, dy=0, cls='', cellas=0):
    """cellas: inclinación, positiva se se preocupa e negativa se se empeña."""
    x, y, d, r, yb, (mx, my, mr, mc, mo) = CARA[quen]
    s = ''.join(C(n1(x + k * mx), my, mr, mc, f' opacity="{mo}"') for k in (-1, 1))
    tinta = '#f7ecd0' if quen == 'dado' else T
    o = ollos(x, y, d, r, como, dx, dy, PINO if quen == 'nube' else TINTA[quen][0], tinta)
    s += g(o, 'pestanexa', f' style="animation-delay:-{next(_pisca) * 13 % 44 / 10}s"') if como in ('abertos', 'pratos') else o
    if cellas:
        s += ''.join(liña(f'M{n1(x + k * (d - r * .7))} {n1(y - r * 1.5 - cellas)}L{n1(x + k * (d + r * .7))} {n1(y - r * 1.5 + cellas * .4)}', T, n1(r * .24)) for k in (-1, 1))
    s += boca(x + dx * .5, yb, b, 1.45 if quen == 'nube' else 1, tinta)
    return g(s, cls) if cls else s


# ====================== As pezas ======================
CANTO = {'bola': (5, 5), 'dado': (6, 5), 'pico': (6, 5)}


def de_dia(corpo, forma_, canto):
    return corpo


def ás_escuras(k=.42, fondo=(18, 48, 59)):
    """As mesmas cores sen luz; os ollos quedan fóra, que brillan igual."""
    return lambda corpo, forma_, canto: de_noite(corpo, k, fondo)


def con_capa(corpo, forma_, canto):
    """A noite vai nunha capa á parte, para poder quitala aos poucos."""
    capa = lambda extra='': f'<path class="noite-c" d="{forma_}"{extra}/>'
    return corpo.replace('<!--canto-->', capa(f' transform="translate({canto[0]} {canto[1]})"')) + capa()


def peza(cal, cara=None, luz=de_dia, cls='', preto=False):
    """Unha peza de madeira pintada. cara: o que devolve cara_de (ou varias, unha para cada estado). preto: vese moi de preto."""
    cara = cara_de(cal) if cara is None else cara
    c, e = TINTA[cal]
    canto = P(FORMAS[cal], e, f' transform="translate({CANTO[cal][0]} {CANTO[cal][1]})"') + '<!--canto-->'
    corpo = P(FORMAS[cal], c) + (recorta(P(FORMAS[cal], '#000'), fibra(VETAS[cal], e).replace('butt', 'square')) if preto else fibra(VETAS[cal], e))
    if cal == 'bola':  # a que roda: o canto queda quieto
        s = luz(canto, '', CANTO[cal]) if luz is not con_capa else canto.replace('<!--canto-->', f'<path class="noite-c" d="{FORMAS[cal]}" transform="translate(5 5)"/>')
        s += g(luz(corpo, FORMAS[cal], CANTO[cal]) + cara, 'xira')
    else:
        s = luz(canto + corpo, FORMAS[cal], CANTO[cal]) + cara
    return g(s.replace('<!--canto-->', ''), f'peza {cal}{" " + cls if cls else ""}')


def oco_man(cor=None, extra=''):
    """O oco da man no peito de Nube. Vai rebaixado, coma se a cortase a mesma serra."""
    x, y, e, r = MAN_N
    return G(x, y, recorta(P(MAN, '#000'), P(MAN, FURO) + P(MAN, cor or '#dcb37c', ' transform="translate(5 6)"')) + extra, e, rot=r)


def nube(cara=None, luz=de_dia, man=None, cls='', diante=''):
    cara = cara_de('nube') if cara is None else cara
    corpo = P(NUBE, PINO_E, ' transform="translate(8 6)"') + '<!--canto-->' + P(NUBE, PINO) + fibra(VETA_N, VETA) + (man or oco_man())
    return g(luz(corpo, NUBE, (8, 6)).replace('<!--canto-->', '') + cara + diante, f'nube{" " + cls if cls else ""}')


# ====================== A caixa das pezas ======================
CX_W, CX_H = 272, 252
FUROS = {'bola': (-63, -173), 'dado': (63, -173), 'pico': (0, -58)}  # centro de cada oco, desde o centro da base


def anel(k):
    return camiño(forma(k, 12))


def oco_caixa(k, dentro=''):
    """Un oco da caixa: a beira pintada, o grosor da táboa e, no fondo, o que asome."""
    x, y = FUROS[k]
    return G(x, y, P(anel(k), TINTA[k][0]) + recorta(P(OCOS[k], '#000'), P(OCOS[k], NOGAL_E) + P(OCOS[k], NOGAL_D, ' transform="translate(6 6)"') + g(dentro, 'asoma')))


def pomo():
    return g(R(-9, -10, 18, 12, NOGAL_E, 3) + C(3, -21, 15, NOGAL_E) + C(0, -23, 15, '#dfae74') + C(-5, -28, 4, '#f3d3a4'), 'pomo')


def tapa(w=CX_W + 26, con_pomo=True):
    """Orixe: centro da base da tapa."""
    s = G(0, -22, pomo()) if con_pomo else ''
    s += P(f'M{n1(w / 2 - 6)} -22L{n1(w / 2 + 18)} -26V-8L{n1(w / 2 - 6)} 0Z', NOGAL_E) + R(-w / 2, -22, w, 22, NOGAL_C, 6) + liña(f'M{-w / 2 + 14} -14h{n1(w * .34)}m22 5h{n1(w * .3)}', NOGAL, 2.6)
    return g(s, 'tapa')


def caixa_p(asoman=None, con_tapa=True, enriba='', diante=''):
    """O cubo de madeira cos tres ocos. asoman: {forma: debuxo} co que se ve dentro de cada un; enriba e diante: o que hai na tapa, detrás ou diante dela. Orixe: centro da base."""
    w, h, asoman = CX_W, CX_H, asoman or {}
    s = P(f'M{w / 2 - 6} {-h}L{w / 2 + 20} {-h - 4}V-9L{w / 2 - 6} 0Z', NOGAL_E)
    s += R(-w / 2, -h, w, h, NOGAL, 5)
    # as xuntas das esquinas, encaixadas coma dedos
    n, a = 7, h / 7
    s += ''.join(R(n1(lado), n1(-h + k * a), 15, n1(a), NOGAL_C if k % 2 == 0 else '#a56d3e', 2) for k in range(n) for lado in (-w / 2, w / 2 - 15))
    s += liña('M-104-236q60 5 92-1t116 2M-108-116q50 6 80 0M34-118q40-5 72 1M-106-34q24-5 46 0M62-30q20 6 44 0M-104-14q70 5 118 0t88 1', '#a56d3e', 2.4)
    s += ''.join(oco_caixa(k, asoman.get(k, '')) for k in FUROS)
    return g(s + (enriba + G(0, -h, tapa()) if con_tapa else '') + diante, 'caixa-p')


# ====================== O calcetín solto ======================
CALC = 'M-32-96H30V-14C32 0 42 6 58 8 86 11 98 24 97 41 96 57 82 64 60 65H0C-22 65-36 52-36 32-36 16-32 2-32-14Z'


def calcetin(rot=0, s=1, cls='', flip=False):
    """O calcetín de raias dos pés que asoman no tipi da portada, co resto do par en paradoiro descoñecido. Orixe: o nocello."""
    raias = ''.join(P(f'M-40 {y}H40V{y + 14}H-40Z', NATA) for y in (-68, -40, -12)) + P('M20 0 40-2 34 70H12ZM48 0 66 0 64 70H46Z', NATA)
    d = P(CALC, CORAL) + recorta(P(CALC, '#000'), raias + C(-22, 46, 31, CORAL_E) + C(88, 38, 24, CORAL_E) + R(-40, -100, 80, 17, CORAL_E)) + liña('M-14-96v11M4-96v11M20-96v11', CORAL_V, 2.4)
    return G(0, 0, P(CALC, CORAL_V, ' transform="translate(5 4)"') + d, s, flip=flip, rot=rot, cls=f'calcetin{" " + cls if cls else ""}')


# ====================== O cuarto, a rente do chan ======================
HOR = 396  # o horizonte: a altura dos ollos de quen mide coma un xoguete


def chan_b(y=560, cor=MAD, raia='#c08f4e', fondo='#b98447'):
    """O chan visto desde abaixo: as táboas veñen cara a nós."""
    k = (y - HOR) / (800 - HOR)
    xs = range(-3060, 4300, 244)
    s = R(-1500, y, 4200, 500, cor) + R(-1500, y, 4200, 7, fondo, 0, ' opacity=".55"')
    s += liña(''.join(f'M{n1(600 + (x - 600) * k)} {y + 4}L{x} 800' for x in xs), raia, 3.4)
    r = _r(6)
    for i, x in enumerate(xs):
        yy = r.choice((y + 26, y + 52, y + 88, y + 120))
        q = (yy - HOR) / (800 - HOR)
        a, b = 600 + (x - 600) * q, 600 + (x + 244 - 600) * q
        if -700 < a < 1900:
            s += liña(f'M{n1(a)} {yy}H{n1(b)}', raia, 3.4) + liña(f'M{n1(a + (b - a) * .3)} {yy + 15}h{n1((b - a) * .34)}', raia, 2.8, ' opacity=".55"')
            s += ''.join(C(n1(a + (b - a) * t), yy - 6, 2.2, fondo) for t in (.12, .88))
    return s


def rodape(y=560, h=124, c=NATA, e='#eadfc2'):
    """O rodapé: desde aquí abaixo, un muro."""
    return R(-1500, y - h, 4200, h, c) + R(-1500, y - h + 13, 4200, 6, e) + R(-1500, y - h - 5, 4200, 5, '#17323a', 0, ' opacity=".08"') + R(-1500, y - 24, 4200, 5, e) + R(-1500, y - 15, 4200, 15, e, 0, ' opacity=".6"')


def cuarto(parede, papel=None, y=560, h=124, chan=True):
    s = R(-1500, -900, 4200, 1600, parede)
    if papel:
        s += ''.join(R(x, -900, 62, 1500, papel) for x in range(-1480, 2700, 124))
    return s + rodape(y, h) + (chan_b(y) if chan else '')


def mantel_xigante(x0, x1, y=232, c=CORAL, e=CORAL_E, onda=62):
    """A beira do mantel coral, que desde o chan é un teito. En x1 remata nunha esquina."""
    n = round((x1 - x0) / onda)
    p = (x1 - x0) / n
    d = lambda dy, dx=0: f'M{x0} -900H{x1 + dx}V{y + dy - 10}q2 {n1(p * .6)} {n1(-p * .56 - dx)} {n1(p * .6)}-22 0-{n1(p * .44)}-{n1(p * .6 - 10)}' + f'q{n1(-p / 2)} {n1(p * .56)} {n1(-p)} 0' * (n - 1) + 'Z'
    return P(d(13, 7), e) + P(d(0), c) + liña(f'M{x0} {y - 24}H{x1 - 5}', '#f0957d', 5) + liña(f'M{x1 - 30} -600V{y - 40}', CORAL_V, 4, ' opacity=".6"')


def pata_mesa(x, y=606, w=46):
    return elipse(x + w / 2 + 8, y, w * .9, 9, '#8f5f31', ' opacity=".3"') + R(x, -900, w, y + 900, MAD_E, 4) + R(x + w - 13, -900, 13, y + 900, '#94673a', 4) + liña(f'M{x + 12} 250q6 90 0 190t2 120', '#94673a', 2.6)


def pes_nena(x, y, s=1, cls=''):
    """O que se ve da nena desde aquí: os leotardos e as botas."""
    pe = lambda k: g(R(-38, -1100, 76, 1000, CORAL_E) + liña('M-14-700V-130', '#b0503c', 5, ' opacity=".5"') + P('M-46-128H46Q48-70 52-50C64-34 62-14 56 0H-56C-62-14-64-34-52-50Q-48-70-46-128Z', T) + R(-50, -138, 100, 26, '#1f4048', 12) + P('M-57-13H57Q60 0 50 0H-50Q-60 0-57-13Z', '#0d2027') + liña('M-30-44q30-12 60 0', '#2b4d56', 5), f'pe{k}')
    return G(x - 66, y, pe(1), s) + G(x + 66, y - 5, pe(2), s)


def libros_xigantes(x, y=560, w=420):
    """O andel de abaixo: os lombos dos contos, altos coma casas."""
    s = R(x - 26, -900, w + 52, y + 900, '#94673a') + R(x, -900, w, y + 884, '#7a5230') + R(x - 26, y - 22, w + 52, 22, MAD_E) + R(x - 26, -900, 26, y + 900, MAD) + R(x + w, -900, 26, y + 900, MAD) + R(x - 26, y - 22, w + 52, 6, '#dcae6c')
    caixiña = lambda: P('M-15-9-22-20-13-23-8-11ZM15-9 22-20 13-23 8-11Z', CART_C) + R(-15, -10, 30, 21, CART, 2) + R(-2.5, -10, 5, 9, CINTA)
    mesiña = lambda: R(-14, -4, 4, 18, MAD_E) + R(10, -4, 4, 18, MAD_E) + P('M-19-9H19V1q-3.200 5-6.300 0t-6.300 0-6.300 0-6.300 0-6.300 0-6.300 0Z'.replace('.200', '.2').replace('.300', '.3'), NATA) + C(0, -14, 4.5, '#dba765')
    xx = x + 8
    for w_, c, motivo in ((74, TEAL, caixiña), (62, MOST, None), (80, CORAL, mesiña), (54, NATA, None), (70, OLIVA, None), (60, CEO, None)):
        if xx + w_ > x + w - 4:
            break
        s += R(xx, -900, w_, y + 878, c, 5) + R(xx + w_ - 11, -900, 11, y + 878, '#17323a', 5, ' opacity=".14"') + liña(f'M{xx + 10} {y - 58}h{w_ - 28}M{xx + 10} {y - 70}h{w_ - 28}', MOST if c != MOST else NATA, 4)
        if motivo:
            s += G(xx + w_ / 2 - 4, y - 152, R(-27, -36, 54, 62, '#fffaec' if c != CORAL else '#c65a3f', 8) + motivo(), 1)
        xx += w_ + 4
    return s


def garabato(x, y, c=CORAL, e=1):
    """Alguén debuxou no rodapé, á altura que lle quedaba ben."""
    return G(x, y, liña('M-34 20V-6L-8-30 20-6V20ZM-16 20V4H0V20M4-20V-32H12V-14M34 20C40 4 40-12 46-22M46-22C34-26 34-40 46-42 60-42 60-26 46-22M-58 18q8-10 16-2', c, 4.4, ' opacity=".8"'), e)


def sombra(x, y, w, h=10, c='#8f5f31', o=.3):
    return elipse(x, y, w, h, c, f' opacity="{o}"')


def solta(k, x, y, e, cara, xeito, oco, luz=de_dia, no_sitio=False):
    """Unha peza que se pode coller. x, y: onde pousa no chan; oco: a onde vai; no_sitio: nace xa encaixada."""
    cy = y - CHAN[k] * e
    a, b = oco if no_sitio else (x, cy)
    return f'<g class="solta" data-peza="{k}" data-x="{n1(x)}" data-y="{n1(cy)}" data-ox="{n1(oco[0])}" data-oy="{n1(oco[1])}" style="transform:translate({n1(a)}px,{n1(b)}px)">' + G(0, 0, g(peza(k, cara, luz), xeito), e) + '</g>'


def letras(k, x, y, texto, t, cor, rot=0, cls='son'):
    """Un ruído escrito, que salta no momento."""
    return G(n1(x), n1(y), f'<g class="{cls}" data-peza="{k}">{ruido(0, 0, texto, t, cor)}</g>', rot=rot)


# ====================== As láminas ======================
# ---------- 0. Portada ----------
def asoman(caras, dy=16, mais=lambda k, d: d):
    """As tres pezas nos seus ocos, asomadas."""
    return {k: mais(k, G(0, dy if k != 'pico' else dy * .7, peza(k, caras[k]))) for k in FORMAS}


def luz_fiestra(x, y, o=.17, c=NATA):
    """A luz dunha fiestra, deitada na parede."""
    q = lambda u, v: f'{n1(x + u * 150 - v * 62)} {n1(y + v * 176 + u * 14)}'
    return P(''.join(f'M{q(u, v)}L{q(u + .92, v)} {q(u + .92, v + .92)} {q(u, v + .92)}Z' for u in (0, 1) for v in (0, 1)), c, f' opacity="{o}"')


CALC_TAPA = lambda x=92: G(x, -286, calcetin(-88, .62, flip=True))


def l0(alt):
    s = cuarto('#8fbdba', '#98c3c0', 588, 94) + luz_fiestra(470, 96)
    s += pata_mesa(1052, 630) + G(1480, 0, mantel_xigante(-1200, 480), flip=True)
    s += sombra(716, 640, 186, 15) + sombra(424, 674, 158, 12)
    curiosos = {'bola': cara_de('bola', 'abertos', 'o', dx=-5, dy=3), 'dado': cara_de('dado', 'medio', 'recta', dx=-5, dy=3), 'pico': cara_de('pico', 'pratos', 'ondas', dx=-4, dy=2)}
    s += G(700, 636, caixa_p(asoman(curiosos, mais=lambda k, d: g(d, 'espreita')), diante=CALC_TAPA()), 1.12)
    s += G(418, 670, g(nube(cara_de('nube', 'abertos', 'sorriso')), 'protagonista'), 1.04)
    return lamina(s, alt, (238, 318, 664, 374), (238, 200, 690, 492))


# ---------- 1. Cada peza, no seu oco ----------
def l1(alt):
    e, bx, by = 1.06, 590, 640
    s = cuarto('#dfe3c1', '#e5e8cb')
    s += libros_xigantes(930) + garabato(832, 502)
    s += pata_mesa(196) + pes_nena(74, 626) + mantel_xigante(-640, 446)
    s += G(792, 580, calcetin(-86, .74, flip=True)) + sombra(bx + 8, by + 4, 168, 14)
    mete = lambda k, d: f'<g class="metida" data-peza="{k}">{d}</g>'
    s += G(bx, by, caixa_p(asoman({'bola': cara_de('bola', 'felices', 'aberta'), 'dado': cara_de('dado', 'medio', 'sorriso'), 'pico': cara_de('pico', 'abertos', 'sorriso')}, mais=mete)), e)
    oco = lambda k: (bx + FUROS[k][0] * e, by + FUROS[k][1] * e)
    s += solta('bola', 362, 654, e, cara_de('bola', 'abertos', 'aberta', dx=3), 'roda', oco('bola')) + solta('dado', 840, 636, e, cara_de('dado', 'medio', 'sorriso', dx=-3), 'senta', oco('dado')) + solta('pico', 752, 690, e, cara_de('pico', 'abertos', 'sorriso', dx=-3), 'treme', oco('pico'))
    s += ''.join(letras(k, bx + FUROS[k][0] * e + dx, by + FUROS[k][1] * e + dy, 'plop', t, '#8e3b2a', r) for k, dx, dy, t, r in (('bola', -66, -56, 54, -12), ('dado', 74, -52, 54, 10), ('pico', 92, 10, 54, 8)))
    return lamina(s, alt, (300, 210, 600, 490))


# ---------- 2. Tres intentos ----------
def actor(nome, poses, dentro, e=1, cls=''):
    """Alguén que se move. poses: (x, y, xiro) en cada estado; nace na última e conto3.js lévao ás demais."""
    x, y, r = poses[-1]
    datos = ';'.join(f'{n1(a)} {n1(b)} {n1(c)}' for a, b, c in poses)
    return f'<g class="actor{" " + cls if cls else ""}" data-actor="{nome}" data-poses="{datos}" style="transform:translate({n1(x)}px,{n1(y)}px) rotate({n1(r)}deg)">{G(0, 0, dentro, e) if e != 1 else dentro}</g>'


def caras_de(quen, lista, fin=-1, extra=None):
    """Varias caras para a mesma peza; só se ve unha. fin: a do final."""
    fin %= len(lista)
    s = ''.join(f'<g class="cara"{"" if i == fin else " style=" + chr(34) + "display:none" + chr(34)}>{cara_de(quen, *c) + (extra or {}).get(i, "")}</g>' for i, c in enumerate(lista))
    return f'<g data-caras="{quen}">{s}</g>'


def enganche(nube_, rc, e, punto=(136, -190), oco=(63, -173)):
    """Onde vai a caixa se un punto de Nube está metido nun dos seus ocos."""
    nx, ny, rn = nube_
    r = lambda p, a: (e * (p[0] * math.cos(math.radians(a)) - p[1] * math.sin(math.radians(a))), e * (p[0] * math.sin(math.radians(a)) + p[1] * math.cos(math.radians(a))))
    (ax, ay), (bx, by) = r(punto, rn), r(oco, rc)
    return nx + ax - bx, ny + ay - by, rc


def estrelas_testa():
    """O que se ve despois dun golpe."""
    return g(''.join(f'<g style="--k:{k}">{astro(x, y, 13, c)}</g>' for k, (x, y, c) in enumerate(((-108, -262, MOST), (-24, -304, NATA), (62, -286, MOST)))), 'voltas')


def l2(alt):
    e = .9
    cx, cy = 744, 640
    s = cuarto('#f7cdb8', '#f9d5c3')
    s += libros_xigantes(1012, w=330) + pata_mesa(150) + mantel_xigante(-640, 380)
    # dentro da caixa: primeiro míranna, despois xa non saben onde mirar
    d = asoman({'bola': caras_de('bola', (('abertos', 'o', -5, 3), ('pratos', 'o', -3, 2), ('pratos', 'O', -4, 4))), 'dado': caras_de('dado', (('medio', 'recta', -5, 3), ('medio', 'recta', -5, 3), ('pratos', 'O', -4, 2))),
                'pico': caras_de('pico', (('abertos', 'sorriso', -4, 2), ('felices', 'aberta'), ('pratos', 'triste', -3, 2)))}, mais=lambda k, v: g(v, 'dentro'))
    casa = (454, 652, 0)
    posta = (440, 652, -8)
    s += actor('sombra', ((cx + 8, cy + 4, 0), (cx + 8, cy + 4, 0), (590, cy + 8, 0), (760, cy + 4, 0)), sombra(0, 0, 146, 12))
    s += actor('caixa', ((cx, cy, 0), (cx, cy, 0), enganche(posta, -19, e), (606, cy - CX_W / 2 * e, 90)), caixa_p(d, enriba=g(G(74, -304, calcetin(-90, .74)), 'caida-n'), diante=g(CALC_TAPA(), 'dentro')), e)
    s += sombra(casa[0] - 10, casa[1] + 4, 140, 12)
    s += actor('nube', (casa, (casa[0] - 6, casa[1], -5), posta, (casa[0] - 14, casa[1], 0)), g(nube(caras_de('nube', (('abertos', 'sorriso', 6, 1), ('mareados', 'ondas'), ('pratos', 'O', 9, 5), ('abertos', 'recta', -8, 7), ('forza', 'dentes'), ('felices', 'aberta')), 3, {1: estrelas_testa()})), 'bambea'), e)
    # as tres, no chan
    s += ''.join(actor(f'c-{k}', ((x, y, r),), sombra(4, 40, 44, 7) + g(peza(k, cara_de(k, 'mareados', 'ondas')), '', f' transform="rotate({r2})"'), e, 'caida') for k, x, y, r, r2 in (('bola', 598, 654, 0, -24), ('dado', 708, 656, 0, 92), ('pico', 818, 654, 0, 166)))
    s += letras('1', 640, 330, 'boing!', 62, '#8e3b2a', -10) + letras('2', 706, 322, 'clonc', 58, '#2f666c', 7) + letras('3', 690, 330, 'patapum!', 60, '#8e3b2a', -5)
    return lamina(s, alt, (292, 210, 616, 490))


# ---------- 3. Por toda a casa ----------
def zapatilla(parte='toda'):
    """Zapatilla de cadros, das de andar pola casa. parte: tras (o que queda detrás de quen se mete), diante ou toda. Orixe: centro da sola."""
    tras = elipse(-100, -146, 100, 25, '#e9ddc0') + elipse(-100, -143, 84, 17, '#3a2a22')
    corpo = 'M-200-20C-212-60-208-110-200-146C-176-124-24-124 0-150C70-148 150-124 186-84 206-60 206-34 200-20Z'
    cadros = R(-230, -160, 450, 150, '#5f8f93') + ''.join(R(x, -170, 26, 170, '#4a7a80') for x in range(-216, 220, 62)) + ''.join(R(-230, y, 450, 20, '#3f6c73', 0, ' opacity=".55"') for y in (-138, -92, -46))
    cadros += liña(''.join(f'M{x} -170V0' for x in range(-172, 220, 62)) + ''.join(f'M-230 {y}H220' for y in (-106, -60)), MOST, 3)
    diante = P('M-214-4C-222-26-206-30-196-30H190C222-30 222-6 208 0H-200Q-210 0-214-4Z', T) + recorta(P(corpo, '#000'), cadros + P('M120-170C190-120 210-60 200 0H240V-170Z', '#17323a', ' opacity=".16"')) + liña('M-196-30H196', '#8fa5a6', 4)
    # o peluche do forro, por riba do bordo
    la = ''.join(C(n1(-200 + k * 20), n1(-146 + 23 * math.sin(math.pi * k / 10)), 13 - (k % 2) * 2, NATA) for k in range(11))
    diante += la + G(66, -132, ''.join(C(n1(17 * math.cos(a * .9)), n1(17 * math.sin(a * .9)), 12, CORAL) for a in range(7)) + C(0, 0, 17, CORAL) + C(-6, -6, 7, '#f0957d'))
    return {'tras': tras, 'diante': diante}.get(parte, tras + diante)


def cheiro(x, y, k=0):
    return g(liña(f'M{x} {y}q-14-16 0-32t0-32 0-30', '#8fa56b', 6), 'cheira', f' style="--k:{k}"')


def mosca():
    return elipse(-5, -7, 9, 6, NATA, ' opacity=".9" transform="rotate(24)"') + elipse(6, -8, 9, 6, NATA, ' opacity=".9" transform="rotate(-24)"') + elipse(0, 0, 9, 7, T) + C(7, -2, 2.4, NATA)


def pota(parte='toda'):
    """A pota da sopa, sen a súa tapa. Orixe: centro da base."""
    tras = elipse(0, -176, 146, 30, '#27565b') + elipse(0, -170, 130, 23, '#d98f3a') + elipse(0, -168, 118, 18, '#e9ae3a')
    tras += liña('M-96-166q16-9 30 0t30 0 28 0M20-160q14-8 28 0t28 0M-60-176q12-6 22 0t22 0', '#fbe3a0', 6) + C(-40, -160, 8, '#e08a2e') + C(74, -172, 8, '#e08a2e') + P('M-6-172q10-8 20-2-8 8-20 2Z', ALGA)
    corpo = 'M-146-176C-146-138 146-138 146-176V-44C146-10 124 0 98 0H-98C-124 0-146-10-146-44Z'
    diante = liña('M-150-116q-34-2-34 20t34 20M150-116q34-2 34 20t-34 20', TEAL_E, 17) + P(corpo, TEAL) + recorta(P(corpo, '#000'), R(96, -200, 60, 210, '#17323a', 0, ' opacity=".15"') + R(-160, -40, 320, 50, TEAL_E)) + liña('M-118-112v54', AUGA, 9, ' opacity=".6"')
    diante += P('M-146-176C-146-138 146-138 146-176L146-164C146-124-146-124-146-164Z', AUGA)
    return {'tras': tras, 'diante': diante}.get(parte, tras + diante)


def fideo():
    """O que queda na cabeza."""
    return liña('M-64-262C-40-296-6-288 0-268 6-250 26-250 34-266 42-284 66-280 70-256 72-240 60-230 66-214', '#c98a1b', 14) + liña('M-64-262C-40-296-6-288 0-268 6-250 26-250 34-266 42-284 66-280 70-256 72-240 60-230 66-214', '#fbe3a0', 9)


def cangrexo_molesto():
    """Ninguén lle preguntou se quería visitas."""
    s = cangrexo(-5, 'triste')
    s += ''.join(P(f'M{x - 13} -69a13 13 0 0 1 26 0Z', CORAL) + liña(f'M{x - 12} -69h24', T, 2.8) for x in (-13, 13)) + liña('M-27-88-4-81M27-88 4-81', T, 4)
    return G(-62, -66, cunca(NATA, w=26), .95) + s


def casa_cangrexo(sae=''):
    """A caixa do primeiro conto, vista desde o chan: un edificio de cartón con estrelas por fiestras. Orixe: esquina de abaixo, á esquerda."""
    w, h, u = 520, 392, 2.9
    s = R(0, -h, w, h, CART, 6) + P(f'M0 {-h}H{w}V{-h + 60}q-40 30-84 6t-100 4-106-10-108 12-122-6Z', CART_E, ' opacity=".5"') + R(w / 2 - 34, -h, 68, 74, CINTA)
    s += f'<g transform="translate({w * .5 + 64} -170) scale(1 -1)" opacity=".5">{frechas(330, 200)}</g>'
    s += P('M-26 0 0-34V0ZM0-34H' + str(w) + 'V-26H0Z', CART_E) + P(f'M-54 8 0-28H{w}L{w + 40} 8Z', CART_C) + liña(f'M-54 8H{w + 40}', CART_E, 4)
    # fiestras con cortinas
    for x, y, q, a in ((318, -232, 40, 12), (446, -196, 36, -8), (48, -244, 30, -6)):
        s += P(estrela(x, y, q, a), '#fbd36b') + P(f'M{x - q} {n1(y - q * .7)}h{n1(q * .95)}q-4 {n1(q * .7)}-{n1(q * .95)} {n1(q * 1.1)}ZM{x + q} {n1(y - q * .7)}h-{n1(q * .95)}q4 {n1(q * .7)} {n1(q * .95)} {n1(q * 1.1)}Z', CORAL) + liña(f'M{x - q - 8} {n1(y - q * .72)}h{2 * q + 16}', MAD_E, 7)
    # a estrela de abaixo, por onde se entra; quen asoma cobre o bordo por arriba, pero non por abaixo
    ex, ey, er = 168, -122, 104
    porta = estrela(ex, ey, er, 0, .54)
    s += P(porta, CART_E, f' stroke="{CART_E}" stroke-width="10" stroke-linejoin="round"') + recorta(P(porta, '#000'), R(0, -300, 340, 320, '#6d4526') + P(estrela(ex + 8, ey + 8, er, 0, .54), CART_D) + elipse(ex, ey + 6, 82, 74, '#e98f3a', ' opacity=".34"') + elipse(ex, ey, 52, 46, '#fbd36b', ' opacity=".3"'))
    # o tendal
    s += liña(f'M-30-352Q210-300 {w + 30}-360', MAD_E, 5)
    pinza = lambda x, y, c, r: G(x, y, P('M-12 0H12V34Q12 42 24 44T24 62H0Q-14 60-12 42Z', c) + P('M-12 0H12V10H-12Z', NATA) + R(-4, -12, 8, 20, MAD_E, 2), .92, rot=r)
    s += ''.join(pinza(x, y, c, r) for x, y, c, r in ((112, -331, TEAL, 5), (151, -330, MOST, 2), (384, -337, CORAL, -3), (424, -341, TEAL, -6)))
    return s + (recorta(P(f'M-400-900H900V{ey + 20}H{ex + er}L{ex + 60} {ey + 70}Q{ex} {ey + 34} {ex - 60} {ey + 70}L{ex - er} {ey + 20}H-400Z', '#000'), sae) if sae else '')


def chan_longo(y=560, cor=MAD, raia='#c08f4e', fondo='#b98447'):
    """Táboas ao longo da parede, para as láminas nas que se anda de lado."""
    s = R(-1500, y, 5900, 500, cor) + R(-1500, y, 5900, 7, fondo, 0, ' opacity=".55"') + liña(''.join(f'M-1500 {y + d}H4400' for d in (34, 82, 144)), raia, 3.4)
    r = _r(3)
    for a, b in ((6, 34), (34, 82), (82, 144)):
        x = -1500 + r.randint(0, 300)
        while x < 4300:
            s += liña(f'M{x} {y + a}L{n1(x + (b - a) * .5)} {y + b}M{x + 90} {y + (a + b) // 2}h{r.randint(60, 150)}', raia, 3)
            x += r.randint(420, 640)
    return s


D3 = 700  # do centro dun sitio ao do seguinte


def l3(alt):
    e = .66
    # o fondo: a entrada, a cociña e a sala
    f = R(-1500, -900, 2450, 1600, '#f7cdb8') + ''.join(R(x, -900, 62, 1500, '#f9d5c3') for x in range(-1480, 900, 124))
    azul = R(950, -900, 760, 1600, '#cfe3df') + liña(''.join(f'M{x} -900V440' for x in range(950, 1720, 95)) + ''.join(f'M950 {y}H1710' for y in range(-860, 440, 95)), '#bdd7d2', 4)
    f += azul + R(1710, -900, 2600, 1600, '#fce6ad') + ''.join(R(x, -900, 62, 1500, '#fdebbd') for x in range(1772, 4200, 124)) + rodape() + chan_longo()
    f += ''.join(R(x - 17, -900, 34, 1466, PAREDE) + R(x + 17, -900, 7, 1466, '#d9cba6') for x in (950, 1710))
    # a entrada: o felpudo, un paraugas e a outra zapatilla
    f += G(252, 600, P('M-8 0-34-420H34L8 0Z', AUGA) + liña('M0 0-14-420M0 0 14-420', '#76a8a6', 5) + P('M-6 0H6L2 26H-2Z', T), rot=-7)
    f += G(1096, 604, zapatilla(), .94) + sombra(1100, 610, 200, 9)
    f += sombra(702, 652, 214, 14) + G(700, 648, zapatilla('tras') + g(G(-112, -168, calcetin(14, .86)), 'ata1'))
    # a cociña: o forno de xoguete, a tapa apoiada e unha cenoria
    kx = D3 + 700
    f += G(kx + 306, 590, R(-150, -900, 300, 882, NATA, 8) + R(-124, -330, 248, 262, SALVIA, 14) + R(-92, -282, 184, 124, T, 12) + liña('M-78-196H78M-78-228H78', '#2f4f58', 5) + R(-74, -108, 148, 14, NATA, 7) + ''.join(C(x, -356, 13, CORAL) + liña(f'M{x} -356v-9', NATA, 4) for x in (-84, -28, 28, 84)) + ''.join(R(x, -20, 34, 26, MAD_E, 4) for x in (-140, 106)))
    f += sombra(kx + 4, 652, 176, 14) + G(kx - 176, 604, G(0, -104, P('M-100 0A100 100 0 0 1 100 0A100 100 0 0 1-100 0Z', TEAL_E) + C(0, 0, 84, TEAL) + C(0, 0, 20, NATA) + C(-3, -4, 14, '#fffdf4')), .84)
    f += G(kx, 650, pota('tras')) + ''.join(cheiro(kx + x, 470, i).replace('#8fa56b', '#fffaec') for i, x in enumerate((-90, 0, 96)))
    # a sala: a casa do cangrexo
    cx = 2 * D3 + 540
    crab = g(G(168, -84, cangrexo_molesto(), 1.12), 'sae-cangrexo')
    f += sombra(cx + 262, 652, 300, 14) + G(cx, 640, casa_cangrexo(crab))
    f += G(cx + 610, 650, maleta(), 1.9)
    # diante de Nube: o que a tapa cando se mete dentro
    diante = G(700, 648, zapatilla('diante')) + G(kx, 650, pota('diante')) + g(''.join(cheiro(700 + x, 440 - d, i) for i, (x, d) in enumerate(((-196, 0), (-36, 26), (60, 0)))) + G(700, 300, g(mosca(), 'zoa')), 'so1')
    diante += g(pingas(kx, 480, ((-150, -90), (-96, -150), (96, -150), (150, -90), (-190, -20), (190, -20)), '#e9ae3a', 1.5), 'so2')
    # a caixa segue a Nube a todas partes, coas tres dentro; ninguén repara en que leva unha tapa
    sx, sy = 412, 690
    q = lambda k, xs: caras_de(k, xs)
    dentro_c = asoman({'bola': q('bola', (('abertos', 'aberta', 4, -4), ('forza', 'O'), ('felices', 'aberta'), ('pratos', 'o', 4, -3))), 'dado': q('dado', (('medio', 'sorriso', 4, -2), ('pechados', 'ondas'), ('medio', 'sorriso', 4, -2), ('medio', 'recta', 5, -2))), 'pico': q('pico', (('abertos', 'sorriso', 4, -4), ('mareados', 'ondas'), ('felices', 'aberta'), ('pratos', 'ondas', 4, -3)))}, dy=14)
    ee = .56
    caixa = sombra(sx + 6, sy + 2, 92, 8) + G(sx, sy, g(caixa_p(dentro_c, diante=g(CALC_TAPA(104), 'de2')), 'brinca-c'), ee)
    riba = sy - (CX_H + 21) * ee
    casa = (sx - 4, riba, 0)
    n = actor('nube', (casa, (604, 590, 0), (kx - D3 + 2, 578, 0), casa), g(nube(caras_de('nube', (('abertos', 'aberta', 8, 3), ('mareados', 'ondas'), ('abertos', 'recta', 0, -9), ('abertos', 'triste', 7, 4), ('forza', 'dentes'))), diante=g(G(-92, -238, calcetin(112, .8)), 'so1') + g(fideo(), 'so2')), 'bambea'), e)
    mundo = lambda d, c: f'<g class="mundo {c}" data-actor="{c}" data-poses="0 0 0;0 0 0;{-D3} 0 0;{-2 * D3} 0 0" style="transform:translate({-2 * D3}px,0px)">{d}</g>'
    pom = G(sx, riba + 1, pomo(), ee)
    return lamina(mundo(f, 'fondo-3') + caixa + n + pom + mundo(diante, 'diante-3'), alt, (300, 210, 600, 490))


# ---------- 4. A noite ----------
PRATA, AZUL_N = '#fdf3d2', '#1b4450'


def fiestra_noite(x, y=560, w=270, h=430, lua=(.36, .3), faro_=.76):
    """Unha fiestra que chega ao chan: a lúa, o mar e o faro. x: beira esquerda."""
    i = R(x, y - h, w, h, AZUL_N) + ''.join(astro(x + w * a, y - h + h * b, r) for a, b, r in ((.1, .1, 6), (.74, .12, 7), (.88, .34, 5), (.58, .07, 4.5), (.12, .5, 5), (.66, .46, 4.5), (.24, .02, 5)))
    lx_, ly = x + w * lua[0], y - h + h * lua[1]
    i += C(lx_, ly, 74, PRATA, ' opacity=".09"') + C(lx_, ly, 58, PRATA, ' opacity=".13"') + C(lx_, ly, 43, PRATA) + ''.join(C(lx_ + a, ly + b, r, '#ecdcae') for a, b, r in ((-15, -10, 8), (13, 12, 10), (12, -19, 5), (-12, 19, 5)))
    mar = y - h * .3
    i += R(x, mar, w, h * .3, '#143742') + liña(f'M{n1(lx_ - 24)} {n1(mar + 16)}h48M{n1(lx_ - 15)} {n1(mar + 34)}h36M{n1(lx_ - 28)} {n1(mar + 54)}h44M{n1(lx_ - 10)} {n1(mar + 76)}h30', PRATA, 4, ' opacity=".5"')
    i += P(f'M{n1(x + w * .5)} {n1(mar + 4)}q{n1(w * .2)}-26 {n1(w * .6)}-20v24Z', '#0f2a34') + G(n1(x + w * faro_), n1(mar - 14), faro_lonxe(62, True) + P('M2-54-150-84V-26Z', LUZ, ' opacity=".16"'))
    return R(x - 20, y - h - 20, w + 40, h + 20, '#93aca9', 10) + recorta(R(x, y - h, w, h, '#000', 4), i) + liña(f'M{x + w / 2} {y - h}V{y}M{x} {n1(y - h * .52)}H{x + w}', '#93aca9', 11, ' style="stroke-linecap:butt"') + R(x - 20, y - 13, w + 40, 13, '#7d9896')


def cuarto_noite(parede='#a9cdc8', papel='#b3d3ce', x=266, k=.6, **f):
    s = de_noite(cuarto(parede, papel), k)
    s += fiestra_noite(x, **f)
    # a lúa deita a fiestra no chan
    w = f.get('w', 270)
    q = lambda a, b: f'{n1(x + 30 + a * w * 1.12 + b * 118)} {n1(566 + b * 150)}'
    return s + P(''.join(f'M{q(u, v)}L{q(u + .47, v)} {q(u + .47, v + .46)} {q(u, v + .46)}Z' for u in (0, .53) for v in (.04, .54)), PRATA, ' opacity=".13"')


def nota(x, y, k, e=1):
    return G(x, y, g(elipse(-9, 0, 8, 6, NATA, ' transform="rotate(-18 -9 0)"') + liña('M-2-1V-32Q12-28 14-16', NATA, 4), 'nota', f' style="--k:{k}"'), e)


def dentro_caixa():
    """O interior visto a través da parede: moito máis sitio do que parecía."""
    w, h, a = CX_W / 2 - 14, CX_H, 74
    y0, y1 = -h + 66, -74
    s = P(f'M{-w} {-h}H{w}V-8H{-w}Z', '#2b1a10') + P(f'M{-w} {-h}L{-a} {y0}V{y1}L{-w} -8Z', '#54361f') + P(f'M{w} {-h}L{a} {y0}V{y1}L{w} -8Z', '#472d1a') + P(f'M{-w} -8L{-a} {y1}H{a}L{w} -8Z', '#6b4527') + P(f'M{-a} {y0}H{a}V{y1}H{-a}Z', '#5e3d23')
    s += liña(f'M{-w * .5} -8L{-a * .5} {y1}M0 -8V{y1}M{w * .5} -8L{a * .5} {y1}', '#54361f', 2.4) + liña(f'M{-a + 8} -150h40M{a - 60} -120h44M-20 -104h50', '#54361f', 2.4)
    mira = lambda k, x, y, e, dx, b_: sombra(x + 2, y, 30 * e * 1.5, 4, '#1d110a', .5) + G(x, y - CHAN[k] * e, peza(k, cara_de(k, 'pratos', b_, dx=dx, dy=-2), ás_escuras(.12, (43, 26, 16))), e)
    return s + mira('bola', -88, -30, .62, 3, 'recta') + mira('dado', 2, -58, .5, 0, 'recta') + mira('pico', 86, -24, .62, -3, 'ondas')


def l4(alt):
    s = cuarto_noite()
    bx, by, e = 742, 642, 1.05
    s += sombra(bx + 8, by + 4, 166, 14, '#0c2129', .5)
    fora = de_noite(caixa_p(), .44)
    aneis_n = g(''.join(G(*FUROS[k], f'<path d="{anel(k)}" fill="none" stroke="{TINTA[k][0]}" stroke-width="3" stroke-dasharray="9 9" opacity=".75"/>') for k in FUROS), 'despois')
    s += G(bx, by, g(dentro_caixa(), 'dentro-4') + g(fora, 'parede-4') + aneis_n + de_noite(R(-CX_W / 2, -CX_H, 14, CX_H, NOGAL_C, 3) + R(CX_W / 2 - 14, -CX_H, 14, CX_H, NOGAL_C, 3) + R(-CX_W / 2, -9, CX_W, 9, NOGAL_C, 3) + P(f'M{CX_W / 2 - 1} {-CX_H}L{CX_W / 2 + 20} {-CX_H - 4}V-9L{CX_W / 2 - 1} 0Z', NOGAL_E) + G(0, -CX_H, tapa()), .44), e)
    s += G(bx, by - 128, ''.join(f'<circle class="oida" r="70" fill="none" stroke="{PRATA}" stroke-width="5" style="--k:{k}"/>' for k in range(3)))
    nx, ny = 440, 652
    s += sombra(nx, ny + 4, 156, 12, '#0c2129', .5)
    c = caras_de('nube', (('abertos', 'o', 7, -9), ('pratos', 'recta', 7, 1)))
    s += G(nx, ny, g(nube(c, ás_escuras(.27)) + G(-6, -24, de_noite(calcetin(-92, 1.4), .24), rot=3), 'bambea'), .96)
    s += g(nota(470, 322, 0) + nota(520, 286, 1, 1.2) + nota(566, 330, 2, .9), 'antes')
    return lamina(s, alt, (290, 210, 612, 490))


# ---------- 5. O interior ----------
F5 = {'dado': (468, 304), 'bola': (732, 304), 'pico': (600, 366)}  # por dentro, os ocos vense do revés


def envolvente(pts):
    """O contorno convexo dun feixe de puntos."""
    pts = sorted(pts)
    xira = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lado = []
    for orde in (pts, pts[::-1]):
        l = []
        for p in orde:
            while len(l) > 1 and xira(l[-2], l[-1], p) <= 0:
                l.pop()
            l.append(p)
        lado += l[:-1]
    return 'M' + 'L'.join(f'{n1(a)} {n1(b)}' for a, b in lado) + 'Z'


def feixe_lua(k, x, y, px, py, e, i):
    """O raio que entra por un oco: do bordo do oco ao debuxo que deixa no chan."""
    pts = poligono(forma(k, 3), .34)
    chan_ = [(px + a * e * 1.2 + b * e * .3, py + b * e * .5) for a, b in pts]
    raio = envolvente([(x + a, y + b) for a, b in pts] + chan_)
    luz = P('M' + 'L'.join(f'{n1(a)} {n1(b)}' for a, b in chan_) + 'Z', PRATA, f' stroke="{PRATA}" stroke-width="6" stroke-linejoin="round"')
    po_ = _r(i + 5)
    motas = ''.join(C(n1(x + (px - x) * t + po_.uniform(-34, 34)), n1(y + (py - y) * t), po_.choice((1.6, 2.2, 2.8)), PRATA) for t in (.3, .42, .55, .63, .74, .86))
    return g(luz, '', ' opacity=".7"') + g(P(raio, PRATA), 'raio', f' style="--k:{i}" opacity=".15"') + g(motas, 'motas', f' style="--k:{i}" opacity=".7"')


def ceo_estrelado(x0=-420, x1=1620, y0=-420, y1=420, libre=None):
    r = _r(17)

    def onde():
        while True:
            x, y = r.randint(x0, x1), r.randint(y0, y1)
            if not libre or math.hypot(x - libre[0], y - libre[1]) > libre[2]:
                return x, y
    s = P('M-420 330C-60 210 180 60 420-60 700-190 1100-300 1620-420V-150C1200-90 860 40 640 170 380 320 60 400-420 470Z', '#cfe3df', ' opacity=".07"') + P('M-420 380C-40 270 220 110 470-10 760-140 1140-240 1620-340V-230C1200-150 820-20 580 110 320 260 0 360-420 430Z', '#cfe3df', ' opacity=".08"')
    # os puntos pequenos van nun só trazo de liñas sen longo
    for w, n, o in ((3, 210, .6), (4.4, 120, .75), (6, 34, .9)):
        s += liña(''.join('M{} {}h0'.format(*onde()) for _ in range(n)), '#dcebe8', w, f' opacity="{o}"')
    puntas = lambda k: re.search(r'd="([^"]+)"', astro(*onde(), 5 + k * 5 % 9))[1]
    s += P(''.join(puntas(k) for k in range(74)), '#fbe3a0')
    return s + ''.join(g(P(puntas(k + 3), '#fbe3a0'), 'titila', f' style="--k:{k % 7}"') for k in range(26))


def constelacion_man(x, y, e=1):
    """Cinco dedos. Ninguén di nada dela."""
    pts = ((0, 34), (-44, 6), (-26, -34), (-3, -46), (20, -38), (40, -10))
    return G(x, y, liña(''.join(f'M0 34L{a} {b}' for a, b in pts[1:]), '#fbe3a0', 2.2, ' opacity=".4"') + ''.join(astro(a, b, 9 if i else 11) for i, (a, b) in enumerate(pts)), e, rot=-8)


def lúa(x, y, r):
    k = r / 50
    return C(x, y, n1(92 * k), PRATA, ' opacity=".08"') + C(x, y, n1(70 * k), PRATA, ' opacity=".12"') + C(x, y, r, PRATA) + ''.join(C(n1(x + a * k), n1(y + b * k), n1(q * k), '#ecdcae') for a, b, q in ((-17, -12, 9), (15, 14, 12), (14, -22, 6), (-14, 22, 6)))


def l5(alt):
    x0, x1, y0, y1 = 236, 964, 232, 474
    s = R(-1500, -1300, 4200, 2300, '#12303b') + ceo_estrelado(y0=-340, y1=250, libre=(386, 78, 84)) + constelacion_man(386, 78, 1.05) + lúa(866, 56, 42)
    # Nube, asomada por fóra coa tapa de sombreiro
    n = nube(caras_de('nube', (('felices', 'aberta'),)), ás_escuras(.1), diante=G(-14, -266, de_noite(tapa(), .1), rot=-5))
    s += g(G(652, 330, n, .94), 'asoma-5')
    # as paredes: a do fondo, cos ocos, e as dos lados, que veñen cara a nós
    fondo, lado_e, lado_d, piso, raia = '#5a3a24', '#482d1b', '#3f2717', '#6b4629', '#472d1b'
    s += P(f'M{x0} {y0}V{y1}L-700 1080V-470Z', lado_e) + P(f'M{x1} {y0}V{y1}L1900 1080V-470Z', lado_d) + R(x0, y0, x1 - x0, y1 - y0, fondo) + P(f'M{x0} {y1}H{x1}L1900 1080H-700Z', piso)
    s += liña(''.join(f'M{n1(x0 + (x1 - x0) * k / 6)} {y1}L{n1(-700 + 2600 * k / 6)} 1080' for k in range(1, 6)), '#583822', 4)
    s += liña(f'M{x0 + 20} 262q90 6 180 0t170 2M560 250q80 5 160 0t200 3M{x0 + 16} 356q60-6 120 0M846 366q50 5 100 0M300 440q80 6 150 0M700 446q90-6 210 0', raia, 3)
    s += liña('M-20 250Q90 330 206 372M-60 420Q80 470 190 470M1230 236Q1110 320 994 366M1270 430Q1130 470 1010 462', '#37220f', 3.4, ' opacity=".7"')
    s += liña(f'M{x0} {y0}L-700 -470M{x1} {y0}L1900 -470', '#7a5030', 7) + R(x0 - 2, y0 - 4, x1 - x0 + 4, 8, '#8f6038')
    s += liña(f'M{x0} {y0}V{y1}M{x1} {y0}V{y1}', '#33200f', 4) + liña(f'M{x0} {y1}H{x1}', '#33200f', 5)
    # a escuridade cae na madeira, non na luz nin en quen a mira
    s += f'<path class="penumbra" d="M-1500-1300H{x0}V-1300L-700 -470 {x0} {y0}H{x1}L1900 -470 2700 -1300V1100H-1500Z" fill="#0b2536"/>'
    s += g(recorta(R(700, y0 - 5, 300, 300, '#000'), G(852, y0 + 6, de_noite(calcetin(-6, .82), .14))), 'asoma-c5')
    chan_ = {'dado': (398, 612, 1.02), 'bola': (806, 612, 1.02), 'pico': (596, 664, 1.02)}
    for i, (k, (x, y)) in enumerate(F5.items()):
        s += G(x, y, P(camiño(forma(k, 26)), PRATA, ' opacity=".06"') + P(camiño(forma(k, 14)), PRATA, ' opacity=".09"') + P(camiño(forma(k, 7)), '#2a190e') + P(OCOS[k], PRATA)) + feixe_lua(k, x, y, *chan_[k], i)
    # os tres, mirando para onde nunca miraran; a lúa dálles nas costas
    e = 1.08
    luz = lambda corpo, f_, canto: P(f_, PRATA, ' opacity=".8" transform="translate(-3.4 -4)"') * bool(f_) + ás_escuras(.2, (24, 34, 42))(corpo, f_, canto)
    for k, x, y, xs in (('bola', 748, 516, (('pratos', 'recta', -4, 0), ('pratos', 'aberta', -3, -6))), ('dado', 600, 522, (('abertos', 'recta', 0, -6), ('abertos', 'aberta', 1, -6))), ('pico', 450, 518, (('pratos', 'ondas', 4, 0), ('pratos', 'aberta', 3, -5)))):
        s += sombra(x + 4, y + 6, 66, 10, '#0a1a22', .55) + G(x, y - CHAN[k] * e, g(peza(k, caras_de(k, xs), luz), f'mira-{k}'), e)
    # a tapa, vista por debaixo: ocupa todo o ceo ata que alguén a levanta. No medio asoma o parafuso do pomo
    t_ = P(f'M{x0 - 4} {y0 - 7}H{x1 + 4}L2700 -1077H-1500Z', '#22160f') + liña(''.join(f'M{n1(x0 + (x1 - x0) * k / 5)} {y0 - 26}L{n1(-760 + 2720 * k / 5)} -900' for k in range(1, 5)), '#180e08', 5) + P(f'M{x0 - 4} {y0 - 7}H{x1 + 4}L{x1 + 30} {y0 - 27}H{x0 - 30}Z', '#33211380')
    t_ += C(600, 128, 14, '#7a5030') + liña('M593 121l14 14M607 121l-14 14', '#22160f', 4)
    regaña = P(f'M{x0} {y0 - 8}H{x1}L{x1 - 4} {y0 + 1}H{x0 + 4}Z', PRATA) + ''.join(P(f'M{x0 + 4} {y0}H{x1 - 4}L{x1 - a} {y0 + b}H{x0 + a}Z', PRATA, f' opacity="{o}"') for a, b, o in ((30, 22, .16), (62, 46, .1), (110, 78, .06)))
    regaña += liña(f'M{x0} {y0 - 4}L-700 -474M{x1} {y0 - 4}L1900 -474', PRATA, 7)
    s += g(regaña, 'regaña') + g(g(t_, 'tapa-i'), 'tapa-5')
    return lamina(g(s, 'mundo-5'), alt, (300, 178, 600, 522))


# ---------- 6. O espello da primeira ----------
def l6(alt):
    e, nx, ny = 1.06, 602, 642
    # todo está de día; a noite e a calor van en capas que suben e baixan
    s = cuarto('#a9cdc8', '#b3d3ce') + pata_mesa(150) + pata_mesa(1046) + mantel_xigante(-640, 236) + G(1650, 0, mantel_xigante(-1200, 650), flip=True)
    s += sombra(330, 604, 110, 9) + G(330, 600, caixa_p(con_tapa=False) + G(66, -240, calcetin(4, .86)), .66) + sombra(880, 602, 60, 7) + G(862, 560, tapa(), .66, rot=-74)
    capa = lambda cls: f'<path class="{cls}" d="M-1500-900H2700V800H-1500Z"/>'
    s += capa('noite-c') + capa('calor-c') + fiestra_noite(467, lua=(.5, .29), faro_=.86)
    s += g(C(nx, 480, 400, LUZ, ' opacity=".12"') + C(nx, 490, 300, LUZ, ' opacity=".15"') + C(nx, 500, 214, LUZ, ' opacity=".2"'), 'lareira')
    s += sombra(nx - 4, ny + 5, 176, 14, '#0c2129', .4)
    s += G(nx, ny, g(nube(caras_de('nube', (('abertos', 'sorriso', 0, 3), ('felices', 'aberta'), ('pechados', 'sorriso'))), con_capa), 'abre-6'), e)
    sitio = lambda k: (nx + SITIO[k][0] * e, ny + SITIO[k][1] * e)
    bafo = lambda x, y: g(C(x, y, 9, NATA, ' opacity=".55"') + C(x + 11, y - 9, 7, NATA, ' opacity=".4"') + C(x + 20, y - 20, 5, NATA, ' opacity=".28"'), 'bafiño')
    for k, x, y, como in (('bola', 352, 660, ('forza', 'dentes')), ('dado', 850, 640, ('medio', 'ondas')), ('pico', 748, 692, ('pratos', 'dentes'))):
        s += solta(k, x, y, e, caras_de(k, (como, ('felices', 'aberta'), ('pechados', 'sorriso')), extra={0: bafo(*{'bola': (50, 18), 'dado': (54, 12), 'pico': (50, 6)}[k])}), 'tirita', sitio(k), con_capa, no_sitio=True)
    s += g(ruido(354, 566, 'brrr', 38, '#dcebe8', -9) + ruido(824, 516, 'brrr', 32, '#dcebe8', 8), 'antes brrr')
    s += ''.join(letras(k, sitio(k)[0] + dx, sitio(k)[1] + dy, 'clic', 54, NATA, r).replace('<text ', '<text paint-order="stroke" stroke="#12303b" stroke-width="8" stroke-linejoin="round" ') for k, dx, dy, r in (('bola', -44, -72, -12), ('dado', 66, -64, 10), ('pico', 104, 4, 8)))
    s += g(''.join(ruido(x, y, 'z', t, NATA, r, f'zz z{i}') for i, (x, y, t, r) in enumerate(((716, 344, 34, -8), (746, 306, 44, 6), (784, 264, 56, -6)), 1)), 'despois')
    return lamina(s, alt, (300, 210, 600, 490))


# ---------- 7. Agora entra quen quere ----------
def cono(x, y, c, rot=0, e=1):
    """Gorro de festa."""
    return G(x, y, P('M-20 0-1-50 20 0Q0 8-20 0Z', c) + liña('M-13-14 11-22M-7-30 5-34', NATA, 4.5) + C(-1, -52, 6.5, NATA), e, rot=rot)


def gaivota_festa(rot=0):
    """A gaivota das galletas. Leva posto un calcetín que non é seu."""
    pata = P('M-14 0Q-3-3 0-13L6-4 17 0Z', MOST)
    s = liña('M-14-44V-6M12-44V-6', MOST, 7) + G(-14, 0, pata) + G(8, -24, calcetin(0, .36))
    s += P('M-128-72-78-84C-42-108 14-112 44-88C66-66 54-42 24-36-16-30-62-42-92-60Z', NATA) + P('M-134-88-98-84-104-68Z', T) + P('M-112-82C-66-96-10-94 24-70-4-50-58-50-112-82Z', PLUMA) + liña('M-70-74Q-36-66-8-70M-50-64q18 4 34 2', '#7f9d9f', 3)
    return s + G(50, -106, testa())


def media_gaivota():
    """A metade que non coubo: a cola, as patas e o calcetín. Orixe: onde a corta o bordo da caixa."""
    pe = P('M-19-46Q-6-51 0-66L8-52 21-45Q2-39-19-46Z', MOST)
    a_e = P('M-44 24C-84 14-122-16-140-58-112-60-66-48-40-20Z', PLUMA) + P('M-140-58-118-58-112-32C-124-40-134-48-140-58Z', T) + liña('M-58 4Q-86-10-106-34', '#7f9d9f', 3)
    s = g(f'<g transform="scale(-1 1)">{a_e}</g>', 'a-d')
    s += g(G(-22, -66, liña('M0 14V-46', MOST, 9) + pe, rot=-26), 'pata-1') + g(G(24, -66, liña('M0 14V-30', MOST, 9) + G(0, -58, calcetin(180, .6)), rot=18), 'pata-2')
    s += P('M-20-84C-18-108-14-126-9-140H9C14-126 18-108 20-84Z', NATA) + P('M-13-126C-11-136-8-148 0-158 8-148 11-136 13-126Q0-118-13-126Z', T)
    s += P('M-58 60C-70 0-52-60-20-92Q0-104 20-92C52-60 70 0 58 60Z', NATA) + liña('M-30-12q7 7 14 0M-12-46q7 7 14 0M16-6q7 7 14 0', PLUMA, 3.4)
    return s


def l7(alt):
    e, bx, by = 1, 590, 640
    s = cuarto('#fce6ad', '#fdebbd') + luz_fiestra(250, 60, .3)
    s += libros_xigantes(1010, w=330) + pata_mesa(118) + mantel_xigante(-640, 330)
    s += grilanda(286, 760, 96, 40, 9) + grilanda(760, 1240, 96, 40, 9)
    r = _r(8)
    s += ''.join(f'<path d="M-7-4H7V4H-7Z" fill="{r.choice((CORAL, TEAL, MOST, NATA, ALGA))}" transform="translate({r.randint(-60, 1260)} {r.randint(580, 694)}) rotate({r.randint(0, 180)}) scale({r.choice((1, 1.3))} .7)"/>' for _ in range(54))
    s += sombra(bx + 20, by + 4, 190, 14)
    rim = by - CX_H * e
    # quen xa está dentro: Nube, que agora entra por onde quere, e cada visita segundo vai chegando
    d = G(bx - 100, rim + 8, g(G(0, 0, zapatilla(), .66, flip=True, rot=70), 'zapa-d de2'))
    d += G(bx + 2, rim + 80, g(nube(caras_de('nube', (('abertos', 'aberta', -7, 4), ('felices', 'aberta'))), diante=cono(-24, -272, CORAL, -8, 1.1)), 'bota-n'), .76)
    d += G(bx - 102, rim + 45, g(cangrexo(5, 'aberta'), 'crab-d de1'), .86) + G(bx + 92, rim + 10, g(media_gaivota(), 'media de3'), .94, rot=7)
    s += recorta(P(f'M-1500 -900H2700V{rim + 90}H{bx + CX_W / 2 + 12}V{rim + 4}H-1500Z', '#000'), d)
    s += G(bx, by, caixa_p({'pico': G(0, 9, peza('pico', cara_de('pico', 'felices', 'aberta')))}, con_tapa=False), e)
    # a tapa xa é outra cousa: un tobogán. O pomo queda por debaixo
    ax, ay, largo = bx + CX_W / 2 + 4, rim - 2, CX_W + 26
    ang = math.degrees(math.asin((by - ay) / largo))
    cor, sin = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    s += sombra(ax + 150, by + 4, 44, 7) + G(n1(ax + largo / 2 * cor), n1(ay + largo / 2 * sin), tapa(), rot=n1(ang + 180))
    ra = RB * .9
    na = lambda d: (ax + d * cor + ra * sin, ay + d * sin - ra * cor)  # onde está Bóla tras baixar d
    (xa, ya), (xb, yb), (xc, yc) = na(8), na(largo - 26), na(104)
    s += f'<g class="esbara" style="--x0:{n1(xa)}px;--y0:{n1(ya)}px;--x1:{n1(xb)}px;--y1:{n1(yb)}px;transform:translate({n1(xc)}px,{n1(yc)}px)">{G(0, 0, peza("bola", cara_de("bola", "felices", "aberta")), .9)}</g>'
    s += sombra(792, 692, 46, 7) + G(790, 690 - LD * .94, g(peza('dado', cara_de('dado', 'medio', 'sorriso', dx=-4)) + cono(0, -38, CORAL, 6), 'senta'), .94)
    s += G(664, 670, calcetin(-86, .64))
    # a cola de visitas
    chega = lambda *xs: tuple((x, 662, 0) for x in xs)
    s += actor('gaivota', chega(-190, 40, 392, 392), g(gaivota_festa(), 'ven'), 1.24, 'ata3')
    s += actor('zapatilla', chega(120, 396, 396, 396), g(zapatilla(), 'ven'), .58, 'ata2')
    s += actor('cangrexo', chega(398, 398, 398, 398), g(cangrexo(5, 'sorriso') + G(80, 2, maleta(), .86), 'ven'), 1.12, 'ata1')
    return lamina(s, alt, (300, 210, 600, 490))


# ---------- 8. O último oco ----------
S8, X8, Y8 = 4.9, 600, 502  # Nube, case cinco veces máis preto, co oco da man no medio


def fibras():
    """A veta de preto: puntos cada 24, para que conto3.js poida ondeala."""
    s, (hx, hy) = [], MAN_N[:2]
    medias = [((a[0] + b[0]) / 2, a[1], a[2] * .7) for a, b in zip(LIÑAS, LIÑAS[1:])]
    for fina, grupo in ((False, LIÑAS), (True, medias)):
        for l in grupo:
            pts = [(x, Y8 + (onda_veta(l, hx + (x - X8) / S8) - hy) * S8) for x in range(-96, 1330, 24)]
            if max(y for _, y in pts) > 60 and min(y for _, y in pts) < 760:
                s.append((fina, 'M' + 'L'.join(f'{x} {n1(y)}' for x, y in pts)))
    return s


def l8(alt):
    hx, hy, he, hr = MAN_N
    tx, ty = X8 - hx * S8, Y8 - hy * S8
    s = R(-1500, -900, 4200, 1700, '#cfe3df') + G(tx, ty, P(NUBE, PINO_E, ' transform="translate(5 4)"') + P(NUBE, PINO), S8)
    trazo = ''.join(f'<path class="fibra" d="{d}" stroke-width="{3 if fina else 6}"/>' for fina, d in fibras())
    s += f'<clipPath id="nube-8"><path d="{NUBE}" transform="translate({n1(tx)} {n1(ty)}) scale({S8})"/></clipPath><clipPath id="onda-8"><circle class="onda-8" cx="{X8}" cy="{Y8}" r="1500"/></clipPath>'
    s += f'<g clip-path="url(#nube-8)" fill="none" stroke-linecap="round" stroke-linejoin="round"><g stroke="{VETA}"><g id="fibras-8">{trazo}</g></g><g clip-path="url(#onda-8)"><g class="pintada"><use href="#fibras-8"/></g></g></g>'
    # quen durmiu aquí segue aquí: asoman polos bordos
    for k, c in (('bola', cara_de('bola', 'abertos', 'sorriso', dx=5, dy=2)), ('dado', cara_de('dado', 'medio', 'sorriso', dx=-5, dy=3)), ('pico', cara_de('pico', 'abertos', 'sorriso', dx=-4, dy=-3))):
        s += G(n1(tx + SITIO[k][0] * S8), n1(ty + SITIO[k][1] * S8), peza(k, c, preto=True), S8)
    # a cara, mirando para o oco
    caras = ''
    for n, (como, b, dy) in enumerate((('abertos', 'sorriso', 17), ('felices', 'aberta', 0))):
        c = ollos(612, 204, 108, 46, como, -2, dy) + boca(610, 254, b, 2.5) + ''.join(C(x, 262, 28, CORAL, ' opacity=".4"') for x in (448, 776))
        caras += f'<g class="cara"{"" if n else " style=" + chr(34) + "display:none" + chr(34)}>{c}</g>'
    s += f'<g data-caras="nube">{caras}</g>'
    # o oco: rebaixado, e a pintura que o enche desde o medio
    liñas = liña('M-19 10Q-4 4 4 14T8 40M-22 20Q-8 16-3 26T-1 42M-8 2Q10-2 24 12', NATA, 1.9, ' opacity=".75"') + liña('M-28-16l9-3M-31-9l9-3M-12-22h9M-12-14h9M5-20l9 1M4-12l9 1M21-8l8 3M18-1l8 3M-37 19l6 7', NATA, 1.7, ' opacity=".6"')
    man = recorta(P(MAN, '#000'), P(MAN, FURO) + P(MAN, '#dcb37c', ' transform="translate(3 3.6)"') + g(P(MAN, NATA), 'latexo') + '<circle class="tinta-8" cx="0" cy="12" r="80"/>' + g(liñas, 'pegada'))
    s += f'<g class="oco-8" transform="translate({X8} {Y8}) rotate({hr}) scale({n1(he * S8)})">{man}</g>'
    s += G(842, 128, calcetin(10, 1.24)) + G(352, 708, pomo(), 1.7) + R(200, 706, 300, 40, NOGAL_C, 8)
    return lamina(s, alt, (300, 148, 600, 552))


# ---------- 9. A última peza ----------
def tesoiras(rot=0, e=1, flip=False):
    """Tesoiras de crianza, coas puntas redondas. Orixe: o eixo."""
    folla = lambda k: P(f'M-14 {-9 * k}L70 {-15 * k}Q92 {-13 * k} 90 {-2 * k}L-6 {5 * k}Z', '#b9c9c8') + liña(f'M0 {-6 * k}L66 {-10 * k}', '#dfe6dc', 3)
    asa = lambda c, k: f'<ellipse cx="-58" cy="{17 * k}" rx="31" ry="20" fill="none" stroke="{c}" stroke-width="13" transform="rotate({-14 * k} -58 {17 * k})"/>' + liña(f'M-32 {9 * k}L-6 {2 * k}', c, 15)
    s = g(folla(1) + asa(TEAL, 1), 'folla-1') + g(folla(-1) + asa(CORAL, -1), 'folla-2') + C(0, 0, 7, MOST) + C(0, 0, 2.6, MOST_E)
    return G(0, 0, s, e, flip=flip, rot=rot)


def peza_nova():
    """Unha peza que aínda non é ninguén: ten de todo un pouco, e ocos por todas partes."""
    recta = lambda *p: ('l', *p)
    return camiño(contorno([
        (recta(690, 604, 500, 604), 26, (500, 604)), (recta(500, 604, 500, 548), 10, (500, 548)), (('c', 494, 502, 46, -1), 10, (500, 456)), (recta(500, 456, 500, 420), 12, (500, 424)),
        (('c', 520, 384, 44, 1), 9, (548, 350)), (recta(548, 350, 596, 268), 10, (596, 268)), (recta(596, 268, 640, 344), 10, (636, 338)), (('c', 676, 352, 48, 1), 9, (716, 378)),
        (recta(690, 392, 780, 392), 17, (780, 392)), (recta(780, 392, 780, 436), 9, (780, 436)), (recta(780, 436, 712, 436), 13, (712, 436)), (recta(712, 436, 712, 508), 13, (712, 508)), (recta(712, 508, 748, 508), 10, (742, 508)),
        (('c', 762, 556, 48, 1), 8, (732, 594)), (('c', 700, 606, 34, -1), 9, (666, 604))]))


def l9(alt):
    """O oco no papel, as tesoiras e, polos bordos, todos os que xa teñen sitio."""
    corte = f'<path d="{peza_nova()}" fill="none" stroke="{CART_E}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="15 12"/>'
    oco = f'<svg class="debuxo" data-accion="446 262 366 350" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{g(corte, "recorte")}{G(530, 240, g(tesoiras(80, .8), "corta"))}</svg>'
    beira = lambda cls, vw, vh, d: f'<svg class="beira {cls}" viewBox="0 0 {vw} {vh}" aria-hidden="true"><g class="asomado">{d}</g></svg>'
    n = G(96, 304, nube(cara_de('nube', 'abertos', 'aberta', dx=8, dy=-3), diante=G(-34, -264, tapa(), rot=-6)) + G(MAN_N[0], MAN_N[1], g(P(MAN, CORAL), 'man-c'), MAN_N[2] * .96, rot=MAN_N[3]))
    bo = G(96, 60, peza('bola', cara_de('bola', 'abertos', 'aberta', dx=-5, dy=1)), 1.2)
    da = G(60, 22, peza('dado', cara_de('dado', 'abertos', 'sorriso', dx=2, dy=-5)), 1.2, rot=180)
    pi = G(66, 96, peza('pico', cara_de('pico', 'pratos', 'o', dx=-2, dy=-4)), 1.2)
    cg = G(112, 172, G(-62, -66, cunca(TEAL, w=26), .95) + cangrexo(-5), 1.3)
    ga = G(34, 150, P('M-80-44C-30-58 14-62 40-86L70-20C40 20-20 40-80 44Z', NATA, f' stroke="{PLUMA}" stroke-width="7" stroke-linejoin="round"') + P('M-80-30C-40-46 20-44 42-22 14-2-30 14-80 20Z', PLUMA) + G(78, -84, P('M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z', NATA, f' stroke="{PLUMA}" stroke-width="6" stroke-linejoin="round"') + C(0, 0, 29, PLUMA) + testa(), 1.2) + G(140, -20, calcetin(7, .5)) + G(126, -18, calcetin(-5, .5, flip=True)) + G(78, -84, PICO, 1.2))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-nube", 262, 300, n)}{beira("b-gaivota", 200, 170, ga)}{beira("b-dado", 120, 84, da)}{beira("b-cangrexo", 170, 180, cg)}{beira("b-pico", 132, 100, pi)}{beira("b-bola", 120, 120, bo)}</div>'


# ====================== Miniaturas ======================
def mini():
    """Nube, en pequeno, que acompaña a ligazón da portada."""
    s = P(NUBE, PINO_E, ' transform="translate(12 10)"') + P(NUBE, PINO) + liña('M-150-150Q-60-160 20-148T146-190M-90-214Q-20-226 90-216M-150-20Q-60-8 20-22', VETA, 7) + G(MAN_N[0], MAN_N[1], P(MAN, FURO), MAN_N[2], rot=MAN_N[3])
    s += ollos(-26, -176, 40, 24) + boca(-26, -132, 'sorriso', 2.4)
    return f'<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">{g(G(23.5, 38, g(s, "curiosa"), .132), "chouta")}</svg>'


def tras():
    """O que hai detrás da porta que leva a este conto: a caixa, coas tres asomadas, e Nube diante."""
    caras = {'bola': cara_de('bola', 'abertos', 'o', dx=-5, dy=3), 'dado': cara_de('dado', 'medio', 'recta', dx=-5, dy=3), 'pico': cara_de('pico', 'pratos', 'ondas', dx=-4, dy=2)}
    return R(0, 0, 200, 259, '#8fbdba') + G(104, 262, caixa_p(asoman(caras)), .64) + G(142, 285, nube(cara_de('nube', dx=-4)), .44)


def marcador():
    """O progreso: unha táboa con dez mosas, que se van enchendo. A última é a man."""
    s = R(2.5, 2.5, 205, 23, PINO_E, 6) + R(0, 0, 205, 23, PINO, 6) + liña('M4 5q40-2 90 0t106-1M4 18.500q50 2 100 0t96 1'.replace('.500', '.5'), VETA, 1.1)
    for k in range(10):
        x, cal = n1(12.8 + k * 19.9 + (k == 9) * 1.8), ('bola', 'dado', 'pico')[k % 3]
        d, e, y = (MAN, .19, 12.2) if k == 9 else (FORMAS[cal], .155, 13.3 if cal == 'pico' else 11.5)
        s += f'<g transform="translate({x} {y}) scale({e})"><path d="{d}" fill="{NOGAL_D}" opacity=".55"/><path class="f f{k + 1}" d="{d}" fill="{CORAL if k == 9 else TINTA[cal][0]}"/></g>'
    return f'<svg class="taboiña" viewBox="0 0 208 26" aria-hidden="true">{s}</svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Unha peza de madeira con forma de nube e cóbados de táboa, diante dunha caixa. Polos tres ocos asoman unha bóla, un dado e un triángulo, e mírana', 'Una pieza de madera con forma de nube y codos de tabla, delante de una caja. Por los tres huecos asoman una bola, un dado y un triángulo, y la miran'), (), (), ()),
    ('ocos', 3, ('A rente do chan, unha caixa de madeira con tres ocos: un redondo, un cadrado e un triangular. Arredor, tres pezas con cara: un círculo coral, un cadrado azul e un triángulo mostaza', 'A ras de suelo, una caja de madera con tres huecos: uno redondo, uno cuadrado y uno triangular. Alrededor, tres piezas con cara: un círculo coral, un cuadrado azul y un triángulo mostaza'),
     ('Cada peza tiña o seu oco. Bóla, o redondo. Dado, o cadrado. Pico, o de tres puntas.', 'Cada pieza tenía su hueco. Bola, el redondo. Dado, el cuadrado. Pico, el de tres puntas.'), ('Mete as pezas', 'Mete las piezas'),
     ('Plop, plop, plop. Todo no seu sitio.', 'Plop, plop, plop. Todo en su sitio.')),
    ('proba', 3, ('Unha peza grande de madeira sen pintar, con forma de nube e cóbados de táboa, chega onda a caixa. As outras tres mírana desde os seus ocos', 'Una pieza grande de madera sin pintar, con forma de nube y codos de tabla, llega junto a la caja. Las otras tres la miran desde sus huecos'),
     ('Un día chegou unha peza que parecía unha nube con cóbados.', 'Un día llegó una pieza que parecía una nube con codos.'), ('Proba a metela', 'Prueba a meterla'),
     ('Non entraba polo redondo. Nin polo cadrado. Nin polo de tres puntas.', 'No entraba por el redondo. Ni por el cuadrado. Ni por el de tres puntas.')),
    ('busca', 3, ('Nube percorre a casa a rente do chan: unha zapatilla enorme, unha pota que bota fume e a caixa de cartón do cangrexo', 'Nube recorre la casa a ras de suelo: una zapatilla enorme, una olla que echa humo y la caja de cartón del cangrejo'),
     ('Buscáronlle un oco por toda a casa.', 'Le buscaron un hueco por toda la casa.'), ('Busca un oco', 'Busca un hueco'),
     ('Ningún era o seu.', 'Ninguno era el suyo.')),
    ('durmir', 1, ('Noite tranquila: a lúa entra pola ventá, a caixa está calada e Nube quedou fóra, tapada cun calcetín de raias', 'Noche tranquila: la luna entra por la ventana, la caja está callada y Nube se ha quedado fuera, tapada con un calcetín de rayas'),
     ('Á hora de durmir, cada quen entrou polo seu oco. Nube quedou fóra, coma se nada.', 'A la hora de dormir, cada cual entró por su hueco. Nube se quedó fuera, como si nada.'), ('Escoita', 'Escucha'),
     ('Dentro sobraba sitio. E non durmía ninguén.', 'Dentro sobraba sitio. Y no dormía nadie.')),
    ('tapa', 1, ('O interior da caixa, ás escuras. Pola parede entran tres raios de lúa: un redondo, un cadrado e un triangular. Arriba, unha regaña de luz', 'El interior de la caja, a oscuras. Por la pared entran tres rayos de luna: uno redondo, uno cuadrado y uno triangular. Arriba, una rendija de luz'),
     ('Entón Dado mirou para arriba.', 'Entonces Dado miró hacia arriba.'), ('Levanta a tapa', 'Levanta la tapa'),
     ('A caixa tiña tapa! Levaban toda a vida entrando polos ocos.', '¡La caja tenía tapa! Llevaban toda la vida entrando por los huecos.')),
    ('cobados', 3, ('Noite fría. Nube, no medio, abre os cóbados; arredor agardan Bóla, Dado e Pico', 'Noche fría. Nube, en el medio, abre los codos; alrededor esperan Bola, Dado y Pico'),
     ('Saíron todos. Fóra ía frío, e Nube abriu os cóbados.', 'Salieron todos. Fuera hacía frío, y Nube abrió los codos.'), ('Arrímaos', 'Arrímalos'),
     ('Nube non tiña oco. Tiña tres.', 'Nube no tenía hueco. Tenía tres.')),
    ('entra', 3, ('Mañá de festa: a caixa está aberta e a tapa fai de rampla. Vén unha fila de visitas', 'Mañana de fiesta: la caja está abierta y la tapa hace de rampa. Llega una fila de visitas'),
     ('A caixa quedou aberta. Agora entra quen quere.', 'La caja se quedó abierta. Ahora entra quien quiere.'), ('Que pasen', 'Que pasen'),
     ('Pasaron un cangrexo, unha zapatilla e media gaivota.', 'Pasaron un cangrejo, una zapatilla y media gaviota.')),
    ('man', 1, ('Nube moi de preto: case todo é madeira. No medio hai un oco coa forma da man dunha crianza', 'Nube muy de cerca: casi todo es madera. En el medio hay un hueco con la forma de la mano de un niño'),
     ('A Nube aínda lle quedaba un oco. Era este.', 'A Nube aún le quedaba un hueco. Era este.'), ('Pon a man', 'Pon la mano'),
     ('É o teu.', 'Es el tuyo.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha peza que aínda non existe, unhas tesoiras infantís e, polos bordos, todos os amigos asomados', 'Una página en blanco con el contorno de una pieza que aún no existe, unas tijeras infantiles y, por los bordes, todos los amigos asomados'),
     ('A última peza non está aquí. Recortádea vós. Quen cabe nela?', 'La última pieza no está aquí. Recortadla vosotros. ¿Quién cabe en ella?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = (('Na zapatilla cheiraba a pé.', 'En la zapatilla olía a pie.'), ('Na pota había sopa.', 'En la olla había sopa.'), ('E na caixa do cangrexo, un cangrexo.', 'Y en la caja del cangrejo, un cangrejo.'))

CONTO = dict(
    titulo=('A peza que non tiña oco', 'La pieza que no tenía hueco'),
    rotulo=('<span>A peza</span> <span>que non tiña</span> <span><b>oco</b></span>', '<span>La pieza</span> <span>que no tenía</span> <span><b>hueco</b></span>'),
    subtitulo=('Un conto para ler xuntos. As tesoiras, para o final.', 'Un cuento para leer juntos. Las tijeras, para el final.'),
    paxinas=PAXINAS, lamina=lambda l, k, alt: (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9)[k](alt), atopados=ATOPADOS, ruidos={}, ruidos_despois={'ocos': ('Plop, plop, plop', 'Plop, plop, plop')},
    rematada={'busca': 'v0 v1 v2'}, marcador=marcador, mini=mini, tras=tras)
