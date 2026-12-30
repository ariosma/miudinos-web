"""«A caixa que petou na porta de Miudiños»: os textos e as dez láminas. O reparto e a maqueta están en libro.py."""
from libro import *

_r = random.Random


# ---------- A gaivota, mollada e esponxada ----------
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


ALA_M = P('M-104-46-86-60-78-46Z', T) + P('M-92-52C-66-76-40-94-8-100C4-88 0-70-18-62-40-54-64-50-92-52Z', PLUMA) + liña('M-60-64Q-36-70-20-82M-46-56q18-4 30-13', '#7f9d9f', 3)
ALA_F = P('M-60-104C-44-124-14-122-4-102-12-78-36-70-52-76l11-7-19-2 12-8Z', PLUMA)


def gaivota_mollada():
    return patas(56, -12, 12) + P(pluma_d(0), NATA) + ALA_M + G(40, -180, testa('mollada'))


def gaivota_fofa(cara='fofa'):
    raias = liña('M-20-160q-6 6-4 14M8-168q-4 6-1 13M-58-134q-3 7 2 13M30-52q6-3 8-10M-8-42q7 0 11-6M62-70q5-6 4-13', PLUMA, 3.5, ' opacity=".7"')
    return patas(30) + P(pluma_d(1), NATA) + raias + ALA_F + (G(32, -120, testa(cara)) if cara else '')


def polbo_durmido():
    """Boiando, con gorro e abrazado á estrela que saíu da caixa."""
    c = '#e58f6f'
    s = ''.join(liña(d, c, 16) for d in ('M-26-22C-58-10-96-14-110-34-118-48-104-58-96-48', 'M26-22C58-10 96-14 110-34 118-48 104-58 96-48', 'M-20-14C-44 4-74 8-92 0', 'M20-14C44 4 74 8 92 0'))
    s += P(CORPO_P, c) + G(2, -112, gorro_durmir(), .84, rot=5) + C(-31, -50, 6.5, CORAL, ' opacity=".6"') + C(31, -50, 6.5, CORAL, ' opacity=".6"') + ollos_polbo('durmido')
    s += P(estrela(0, -22, 34, 8), CART, f' stroke="{CART}" stroke-width="7" stroke-linejoin="round"') + liña('M-13-14l24 5', CART_E, 3)
    return s + liña('M-40-34C-58-20-40-2-14-10', '#d97f60', 15) + liña('M40-34C58-20 38 0 12-6', '#d97f60', 15)


def toalla(w=190, h=120):
    s = P(f'M{-w / 2} {-h / 2}Q{-w / 4} {-h / 2 - 12} 0 {-h / 2}T{w / 2} {-h / 2 - 2}Q{w / 2 + 9} 0 {w / 2 - 4} {h / 2}Q{w / 4} {h / 2 + 14} 0 {h / 2 + 2}T{-w / 2 + 4} {h / 2}Q{-w / 2 - 9} 6 {-w / 2} {-h / 2}Z', NATA)
    for k in (-.36, -.24, .24, .36):
        s += liña(f'M{n1(w * k)} {n1(-h / 2 + 2)}Q{n1(w * k + 6)} 0 {n1(w * k)} {n1(h / 2 + 2)}', CORAL, 9, ' style="stroke-linecap:butt"')
    return s


# ====================== As láminas ======================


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
    s += G(424, 384, R(-24, -17, 48, 34, NATA, 6) + f'<text y="8.5" text-anchor="middle" {FREDOKA} font-size="24" fill="{TEAL_E}">57</text>')
    s += G(790, 622, par_botas(CORAL, CORAL_E), .78) + G(446, 616, paraugas(), 1.05, rot=-9)
    # o felpudo e a caixa
    s += f'<ellipse cx="340" cy="668" rx="70" ry="10" fill="{AUGA}" opacity=".4"/>'
    s += P('M470 640H730L748 676H452Z', MAD_E) + liña('M480 649H720M474 662H728', MAD, 3.5, ' stroke-dasharray="10 9"')
    s += G(600, 664, G(0, 0, caixa(196, 136, mollada=True), cls='chouta'))
    s += choiva(-900, -900, 2100, 760, .42, .24)
    return lamina(s, alt, (420, 200, 360, 486), (392, 190, 742, 500))


# ---------- 1. Toc, toc, toc ----------
def l1(alt):
    x0, x1, y0, y1 = VAN
    s = R(-1500, -900, 4200, 1600, '#f7cdb8')
    s += grilanda(-60, 420, 112, 26, 9) + grilanda(420, 900, 112, 26, 9) + grilanda(900, 1380, 112, 26, 9)
    # colgadoiro
    s += R(36, 262, 250, 14, MAD_E, 7) + ''.join(C(x, 269, 7, NATA) for x in (80, 160, 240))
    s += G(98, 274, P('M-10 0Q0-8 10 0L38 40 24 58 26 156H-26L-24 58-38 40Z', MOST) + P('M-13 2Q0 24 13 2Q0-8-13 2Z', '#d99a24') + liña('M0 22V150', '#d99a24', 3) + ''.join(C(0, k, 3.5, NATA) for k in (52, 82, 112)))
    s += G(204, 352, mochila(TEAL, AUGA), 1.15)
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
    s += g(ruido(394, 476, 'toc', 46, '#a8432a', -10, 'toc toc1') + ruido(376, 390, 'toc', 60, '#a8432a', 7, 'toc toc2') + ruido(396, 292, 'toc', 74, '#a8432a', -8, 'toc toc3'), 'antes tocs')
    # a nena
    barquiño = P('M-20-4H20L13 9H-13Z', CORAL) + P('M-1-34V-6H-18Z', NATA) + P('M3-28V-6H16Z', MOST)
    s += G(806, 648, nena(1.6, (-36, -78, -13, -98), (40, -66, 30, -44), dict(boca='o', dx=-5), dict(boca='o', dx=-5, rot=-6), por_diante=G(31, -43, barquiño, .74, rot=8)))
    # vento de fóra
    s += g(liña('M742 420q60-20 110 4t70-26M738 500q70-14 120 6', '#fffaec', 5, ' opacity=".8"'), 'refacho')
    return lamina(s, alt, (318, 200, 572, 500))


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
    s += ruido(424, 360, achis, 50, '#8e3b2a', -9, 'ruido-a a1') + ruido(764, 386, achis, 64, '#8e3b2a', 7, 'ruido-a a2') + ruido(456, 310, achis, 72, '#8e3b2a', -9, 'ruido-a a3')
    return lamina(s, alt, (330, 214, 554, 486))


# ---------- 3. A toalla ----------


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
    s += G(1074, 612, cocina() + G(-36, -156, vapor()), 1.1)
    s += G(268, 652, coxin(TEAL, 150))
    s += f'<ellipse cx="560" cy="652" rx="176" ry="17" fill="{AUGA}" opacity=".75"/>'
    s += G(560, 650, caixa(236, 132, mollada=True))
    # a gaivota: o contorno das plumas debúxao conto.js segundo se vai secando
    raios = lambda r: ' '.join(f'{n1(a)},{n1(b)}' for a, b in r)
    corpo_g = g(patas(56, -12, 12), 'patas') + f'<path class="pluma" d="{pluma_d(1)}" fill="{NATA}" data-c="{CENTRO[0]} {CENTRO[1]}" data-mol="{raios(R_MOL)}" data-fofa="{raios(R_FOFA)}"/>'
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


def l4(alt):
    s = R(-1500, -900, 4200, 1600, '#cfe3df') + C(842, 268, 46, '#fce6ad')
    s += g(nube(212, 300, 1) + nube(1010, 262, 1.15) + nube(460, 120, 1.1) + nube(800, 70, .9), 'nubes')
    s += g(G(0, 0, P('M-160 6q60-34 150-34t190 34Z', '#79aaab') + G(8, -22, faro_lonxe(104))), 'illa', ' transform="translate(1040 440)"')
    s += G(600, 440, g(G(-88, -178, cee(), .5), 'cee'))
    s += R(-1500, 436, 4200, 400, '#79aaab') + ondas_trazo(458, 170, '#cfe3df', w=3, op=.8, dy=14)
    s += g(P(onda_d(528, 7, 150), '#5f9599'), 'corre c1')
    tea = g(toalla(196, 122), 'vela-toalla')
    barco = G(6, 0, liña('M0-120V-424', MAD_E, 9) + liña('M-96-396H100', MAD_E, 7) + G(2, -330, tea) + ''.join(R(x - 5, -404, 10, 20, c, 3) for x, c in ((-82, TEAL), (2, MOST), (86, TEAL))) + g(P('M2-426l58 14-58 16Z', CORAL), 'grimpola'))
    gente = G(-62, -128, g(nena_busto((-40, -40, -46, -64), (34, -34, 40, -50), dict(boca='sorriso', dx=4), dict(boca='aberta', dx=-5, rot=-4)), '', ' transform="scale(1.52)"'))
    gente += G(66, -112, gaivota_c(), 1.05)
    s += G(596, 652, g(caixa(270, 158, esq=140, dentro=barco + gente), 'abanea'), cls='avanza')
    s += g(P(onda_d(622, 10, 190), TEAL) + ondas_trazo(656, 190, '#5f9599', x0=-1500, x1=2700, w=4, dy=0), 'corre c2') + g(P(onda_d(672, 12, 240), TEAL_E), 'corre c3')
    s += g(liña('M250 300q70-34 150-8t120-34q26-20 6-34t-30 10M300 372q80-22 170 0M210 424q60 20 140-4t96-10', NATA, 7), 'sopro')
    return lamina(s, alt, (352, 196, 538, 504))


# ---------- 5. Do revés ----------


def l5(alt):
    s = R(-1500, -900, 4200, 1600, CEO)
    s += g(nube(240, 150, 1.9, '#2f5963') + nube(620, 96, 2.1, '#345f69') + nube(1010, 170, 2, '#2f5963') + nube(860, 268, 1.1, '#345f69'), 'nubes')
    s += R(-1500, 470, 4200, 400, MAR) + ondas_trazo(492, 150, '#47737c', w=3.5, dy=18)
    onda = P('M-1500 800V452C-900 452-420 470-190 430 20 394 150 318 236 262 326 204 446 190 516 236 566 270 574 322 546 356 548 316 512 294 474 300 404 310 366 382 372 462 380 556 452 622 560 660V800Z', TEAL)
    onda += liña('M-120 470C60 440 170 372 262 304 330 256 420 236 476 254', AUGA, 13, ' opacity=".75"') + liña('M-60 552C80 520 180 440 270 356 318 312 366 288 418 284', AUGA, 11, ' opacity=".5"') + liña('M70 640C150 590 230 520 300 420M210 690C260 640 300 580 330 510', AUGA, 10, ' opacity=".4"')
    onda += ''.join(C(x, y, r, NATA) for x, y, r in ((226, 262, 15), (258, 240, 20), (298, 220, 24), (344, 206, 26), (392, 200, 28), (440, 206, 28), (484, 222, 27), (520, 248, 26), (544, 282, 24), (552, 318, 20), (546, 348, 14), (508, 294, 15), (478, 296, 11)))
    onda += ''.join(C(x, y, r, NATA) for x, y, r in ((590, 262, 9), (612, 300, 6), (578, 356, 7), (566, 214, 7), (604, 226, 5), (560, 388, 5)))
    s += g(g(onda, 'vaga'), 'ondona')
    s += rocha('M352 800C360 706 380 644 426 628 520 604 620 622 700 616 790 606 872 612 908 640 944 672 956 720 962 800L352 800Z')
    s += mexillons(((440, 660, -20), (454, 664, 4), (468, 660, 26), (842, 656, -14), (856, 661, 10), (870, 657, 26)))
    espuma = ''.join(C(x, y, r, NATA) for x, y, r in ((316, 676, 13), (340, 666, 19), (370, 662, 23), (402, 672, 18), (424, 682, 12), (912, 680, 13), (938, 668, 19), (968, 664, 22), (996, 674, 17), (1018, 684, 11)))
    beira_mar = g(g(espuma) + P(onda_d(680, 6, 150), '#234750') + ondas_trazo(692, 220, '#47737c', w=3.5, dy=0), 'preto')
    s += g(choiva(-600, -300, 1800, 760, .5, .3), 'antes chove-a')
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
    s += g(salpicaduras(((534, 292), (590, 292), (668, 292), (726, 292))) + g(liña('M405 476v15M856 476v15M411 540v11M850 552v11', '#dcebe8', 5), 'pinga-beira'), 'despois teito-s')
    molla = liña('M-46-6v9M-20 0v8M30-1v9M50-8v8', '#8fbdba', 4) + P('M-30-58c4 6 5 8 5 11a5 5 0 0 1-10 0c0-3 1-5 5-11ZM22-40c3 5 4 7 4 9a4 4 0 0 1-8 0c0-2 1-4 4-9Z', '#e8f3f1')
    s += f'<ellipse class="despois" cx="772" cy="630" rx="96" ry="7" fill="{AUGA}" opacity=".45"/>'
    s += g(G(746, 628, g(cangrexo(-3, 'muda') + G(92, 1, maleta(), 1.02, rot=4) + g(molla, 'molla-c'), 'paso'), .98), 'chega') + beira_mar
    return lamina(s, alt, (400, 206, 512, 494))


# ---------- 6. Estrelas ----------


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
    for k, ((cx, cy), (pts, liñas), (hx, hy, _, _)) in enumerate(zip(CEOS, CONSTELACIONS, BURACOS), 1):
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
    calma = g(''.join(liña(d, '#e58f6f', 16) for d in ('M-28-30C-48-24-54-2-36 2', 'M-20-18C-34 2-20 8-4 4')) + polbo_cabeza(), 'claro')
    s += G(356, 646, g(medo + calma + g(liña('M-6-42q3-5 6 0t6 0', NATA, 3.2), 'boca-medo') + g(liña('M-7-44q7 6 14 0', T, 3.4), 'boca-calma') + olla('asustado', 'ol0') + olla('aberto', 'ol2') + olla('medio', 'ol4') + olla('durmido', 'ol6'), 'encolle'), .98)
    s += G(448, 652, g(gaivota_fofa(None) + G(32, -120, testa('fofa'), cls='antes') + G(32, -120, testa('resignada'), cls='despois'), 'bafo'), .7)
    abrazo = lambda d, n: f'<path class="abrazo b{n}" d="{d}" fill="none" stroke="{("#e58f6f", "#d97f60", "#e58f6f")[n - 1]}" stroke-width="15" stroke-linecap="round" pathLength="1"/>'
    s += abrazo('M352 634C384 668 452 672 494 644 510 632 502 614 490 622', 1) + abrazo('M374 626C400 646 440 648 472 628 486 617 478 602 467 609', 2) + abrazo('M368 556C388 516 424 498 460 510 474 516 470 532 458 528', 3)
    s += g(ruido(338, 486, 'z', 34, '#8fbdba', -8, 'zz z1') + ruido(362, 460, 'z', 42, '#8fbdba', 6, 'zz z2') + ruido(334, 428, 'z', 52, '#8fbdba', -6, 'zz z3'), 'despois')
    s += G(828, 654, g(nena_sentada((-40, -46, -52, -62), (36, -34, 30, -14), dict(boca='sorriso', dx=-6), dict(boca='sorriso', dx=-6, rot=-7), G(-52, -62, liña('M0 6-14-18', MAD_E, 6), cls='antes')), '', ' transform="scale(1.46)"'))
    s += G(566, 692, G(66, -4, maleta(), .9, rot=6) + cangrexo(-4), .54)
    return lamina(s, alt, (286, 212, 610, 488))


# ---------- 7. O feixe ----------
FOCO = (424, 360)
# a cría, a nai, o polbo e a casa: a onde hai que apuntar
ALVOS = ((522, 654), (766, 498), (822, 640), (800, 348))


def feixe_d(ang):
    (x, y), a, m = FOCO, math.radians(ang), math.radians(7.5)
    p = lambda t: f'{n1(x + 1700 * math.cos(t))} {n1(y + 1700 * math.sin(t))}'
    q = lambda t: f'{n1(x + 9 * math.cos(t))} {n1(y + 9 * math.sin(t))}'
    return f'M{q(a - math.pi / 2)}L{p(a - m)}L{p(a + m)}L{q(a + math.pi / 2)}Z'


def l7(alt):
    r = _r(8)
    costa = 'M610 474C650 470 668 440 712 414 748 394 790 396 860 396 980 396 1040 380 1140 384 1500 388 2000 388 2700 388V474Z'
    fisterra = 'M476 470q34-26 62-22t40 22Z'
    casas = lambda c, on, esc: ''.join(G(x, 398, E.edificio(w, h, c, p, k, False, a if on else (), escuro=esc)) for x, w, h, p, k, a in ((922, 58, 92, 3, 2, (1,)), (988, 60, 124, 4, 2, (3, 4)), (1056, 56, 80, 3, 2, (0,)), (1122, 62, 136, 5, 2, (2, 7)), (1192, 60, 100, 3, 2, (5,)), (1262, 62, 122, 4, 2, (1, 6)), (1334, 60, 88, 3, 2, ())))
    defs = f'<defs><g id="a-cria">{balea_cria()}</g><g id="a-cria-x">{balea_cria(True, True)}</g><g id="a-nai">{balea()}</g><g id="a-nai-x">{balea(True, True)}</g><g id="a-polbo">{polbo_durmido()}</g><g id="a-casa">{casa_mini(.74)}</g></defs>'
    pos = (('cria', 520, 678, .4, 1), ('nai', 770, 530, .62, -1), ('polbo', 822, 674, .58, 1), ('casa', 800, 398, 1, 1))

    def usa(k, x=''):
        nome, px, py, e, lado = pos[k]
        return f'<g transform="translate({px} {py}) scale({e * lado:g} {e:g})"><use href="#a-{nome}{x}"/></g>'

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
    # as estrelas, detrás da casa, da vila e do faro
    s += g(''.join(astro(r.randint(300, 900), r.randint(16, 190), 6 + k % 4) for k in range(14)) + ''.join(astro(r.randint(480, 1290), r.randint(208, 300), 5 + k % 4) for k in range(14)) + ''.join(astro(r.randint(-90, 280), r.randint(210, 460), 5 + k % 4) for k in range(9)), 'despois ceo-7')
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
    s += R(292, 392, 202, 12, T, 4) + liña('M299 392V362M326 392V362M460 392V362M486 392V362M295 362H490', T, 4)
    s += G(317, 393, nena(.72, (-32, -96, -40, -120), (34, -78, 46, -88), dict(boca='sorriso', dx=6), dict(boca='aberta', dx=6)))
    s += liña('M352 392V322M448 392V322', T, 5)
    buratos = ''.join(P(estrela(x, y, q, a), '#fff3cb') for x, y, q, a in ((-27, -44, 7, -10), (-14, -27, 7, 8), (-29, -13, 6, 20), (22, -36, 12, 8), (8, -15, 7, -6), (30, -12, 6, 10)))
    s += G(400, 392, caixa(84, 58, impresa=False, cara=buratos))
    s += P('M338 322Q400 262 462 322Z', CORAL) + R(334, 318, 132, 9, CORAL_E, 4) + liña('M400 292V280', T, 5)
    s += G(466, 393, G(66, -4, maleta(), .9, rot=6) + cangrexo(4), .3) + G(398, 294, g(gaivota_c(), 'contenta'), .56)
    alvos = ' '.join(f'{x} {y}' for x, y in ALVOS)
    return lamina(s, alt, (282, 202, 618, 498)).replace('<svg ', f'<svg data-foco="{FOCO[0]} {FOCO[1]}" data-alvos="{alvos}" ', 1)


# ---------- 8. Case baleira ----------
def l8(alt):
    s = R(-1500, -900, 4200, 1600, '#dfe3c1')
    s += grilanda(-60, 420, 54, 30, 9) + grilanda(420, 900, 54, 30, 9) + grilanda(900, 1380, 54, 30, 9)
    # a fiestra: o faro acendido e a gaivota no seu sitio
    vx, vy, vw, vh = 316, 222, 222, 176
    fora = R(vx, vy, vw, vh, '#79aaab') + R(vx, vy + 118, vw, 60, '#5f9599') + P(f'M{vx - 10} {vy + 122}q60-30 118-24t70 24Z', '#2c515a')
    fora += G(392, 346, E.faro(82) + G(0, -86, gaivota(), .5)) + G(458, 374, balea(True, True), .17, flip=True) + G(422, 377, balea_cria(True, True), .1)
    s += R(vx - 14, vy - 14, vw + 28, vh + 28, PAREDE, 14) + recorta(R(vx, vy, vw, vh, '#000', 6), fora) + liña(f'M{vx + vw - 62} {vy}V{vy + vh}', PAREDE, 9, ' style="stroke-linecap:butt"') + R(vx - 26, vy + vh + 10, vw + 52, 13, NATA, 6)
    s += G(620, 268, reloxo(18, 40), .92)
    s += chan()
    # a toalla-vela, a secar
    s += liña('M-60 250Q110 282 262 246', MAD_E, 4) + G(120, 332, toalla(178, 124)) + R(38, 262, 10, 24, TEAL, 3) + R(190, 260, 10, 24, MOST, 3)
    s += G(60, 640, cesto(), 1.2) + G(1098, 624, tipi(), 1.1) + G(1240, 640, aneis(), 1.05)
    # a mesa da merenda
    vaso = P('M-14-40h28l-4 40h-20Z', '#eef5f3') + P('M-12.5-26h25l-2.5 24h-20Z', NATA)
    prato = f'<ellipse cy="-4" rx="44" ry="8" fill="{AUGA}"/>'
    s += G(772, 540, nena_busto((-46, -30, -22, -40), (42, -24, 30, -6), dict(boca='sorriso', dx=-6), dict(boca='o', dx=-7, rot=-6)) + P('M-15-73c2.5-3.5 6.5-4 9-1.5 2.5-2.5 6.5-2 9 1.5-2 3-6 3.5-9 2-3 1.5-7 1-9-2Z', '#fff'), 1.52)
    s += G(772, 640, mesa(226, 104, CORAL))
    s += G(772, 530, G(-74, 0, prato + ''.join(C(x, -8, 2.4, CART_E) for x in (-22, -8, 4, 20))) + G(80, 0, vaso) + G(-34, -62, P('M-19-9H19V7Q0 13-19 7Z', '#c98f4f') + P('M-15-13H15V-7H-15Z', '#5d3b22'), rot=-10))
    s += G(772, 540, C(-22, -40, 7.5, P1) + C(30, -6, 7.5, P1), 1.52)
    # a caixa: a mesma, con todo o que lle pasou
    ocos = ((-88, -130, 21, -10), (-50, -84, 24, 8), (-90, -36, 18, 20), (56, -132, 22, 14), (6, -52, 22, -6), (90, -98, 20, -16))
    buracos = ''.join(P(estrela(x, y, q, a), CART_D) for x, y, q, a in ocos)
    ollo = lambda x, y, k: G(x, y, C(0, 0, 9.5, NATA) + C(1.5, .5, 4.8, T), cls=f'espreita e{k}')
    # con luz dentro, os buracos son fiestras, con cortinas e testos; fóra, os calcetíns a secar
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
    # Crema sobre papel: primeiro a silueta enteira con beira, e enriba o mesmo sen ela, para que o contorno sexa un só
    silueta = lambda x='': P('M-80-44C-30-58 14-62 40-86 58-104 96-112 118-92 130-52 72 6-80 34Z', NATA, x) + G(98, -112, P('M-20-14-35-27-19-26-26-46-8-31-4-51 6-30 19-43 17-19Z', NATA, x) + C(0, 0, 26, NATA, x), 1.22)
    gv = G(0, 200, silueta(f' stroke="{PLUMA}" stroke-width="9" stroke-linejoin="round"') + silueta() + P('M-80-30C-40-46 26-44 52-22 20-2-30 14-80 20Z', PLUMA) + liña('M-60-14q46-14 82-6M-60 2q30-8 52-6', '#7f9d9f', 4.5)
           + G(98, -112, PICO + C(-3, 11, 6.5, CORAL, ' opacity=".5"') + g(C(9, -7, 5.4, T), 'meniñas'), 1.22))
    # o cangrexo, desde a dereita
    cg = G(126, 176, cangrexo(-5), 1.3)
    # o polbo, pendurado de arriba
    pb = G(120, -34, g(''.join(liña(d2, '#e58f6f', 17) for d2 in ('M-40-20C-70-46-74-92-60-112-50-124-38-112-46-102', 'M40-20C70-46 78-84 66-108 58-122 44-112 52-100', 'M-54-8C-92-22-104-56-96-76-88-88-76-80-82-70', 'M54-8C92-26 108-50 100-70')) + P('M-46-8C-58-84-36-128 0-128S58-84 46-8Z', '#e58f6f') + C(-22, -108, 5, NATA, ' opacity=".55"') + C(-6, -116, 3.5, NATA, ' opacity=".55"') + C(26, -102, 4, NATA, ' opacity=".55"')
           + C(-31, -48, 6.5, CORAL, ' opacity=".6"') + C(31, -48, 6.5, CORAL, ' opacity=".6"') + C(-16, -66, 12, NATA) + C(16, -66, 12, NATA) + g(C(-16, -70, 5.4, T) + C(16, -70, 5.4, T), 'meniñas') + liña('M-7-42q7-6 14 0', T, 3.4)), rot=180)
    # a balea pequena, desde abaixo
    bl = G(118, 128, g(P('M-94 40C-100-68-48-116 18-116C82-116 118-74 118-14L116 40Z', AUGA) + P('M4 40C16 0 66-22 117-16L116 40Z', NATA, f' stroke="{AUGA}" stroke-width="4"') + liña('M32 26Q66 2 114 2M50 36Q80 18 114 18', AUGA, 3.5) + C(54, -62, 19, NATA) + g(C(57, -70, 10.5, T) + C(61, -75, 3.4, NATA), 'meniñas') + liña('M58-34q16 10 34 0', T, 4.5) + C(32, -40, 10, CORAL, ' opacity=".5"')) + g(liña('M6-120q-3-20-20-22M6-120q3-20 20-22M6-120v-26', '#79aaab', 5), 'chafariz') + liña('M-124 38q13-13 26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0t26 0', TEAL, 7))
    return f'<div class="bordos" role="img" aria-label="{alt}">{oco}{beira("b-gaivota", 210, 240, gv)}{beira("b-cangrexo", 170, 180, cg)}{beira("b-polbo", 240, 170, pb)}{beira("b-balea", 250, 170, bl)}</div>'


# ---------- Miniaturas ----------
def mini():
    """A caixa pequena que acompaña a ligazón da portada."""
    return ('<svg width="46" height="40" viewBox="0 0 46 40" aria-hidden="true">' + G(23, 39, g(P('M-14-20-23-31-18-34-10-23Z', CART_E) + P('M14-20 23-31 18-34 10-23Z', CART_C) + P('M-14-20-11-24H11L14-20Z', CART_D)
            + g(C(1, -25, 6.5, NATA) + P('M6-28 14-25 6-23Z', MOST) + C(3, -27, 1.4, T), 'curiosa') + R(-14, -21, 28, 21, CART, 2) + R(-2, -21, 4, 8, CINTA), 'chouta')) + '</svg>')


def tras():
    """O que hai detrás da porta que leva a este conto: a caixa, coa gaivota asomada."""
    dentro = recorta(P('M-300-400H300V-84H-300Z', '#000'), G(-8, -34, gaivota_mollada() + ALGA_TOUCA, .84))
    return R(0, 0, 200, 259, '#8fbdba') + grilanda(0, 200, 48, 14, 5) + elipse_c(100, 284, 84, 9) + G(96, 284, caixa(136, 86, esq=124, dentro=dentro, mollada=True))


elipse_c = lambda x, y, rx, ry: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#cfe3df"/>'


def marcador():
    """A caixiña que vai choutando polos puntos do progreso. Na última páxina só queda o oco."""
    caixa_m = P('M-9-13-7-16H7L9-13Z', CART_C) + R(-9, -13, 18, 13, CART, 1.5) + R(-1.5, -13, 3, 5, CINTA)
    oco = f'<path d="M-9-13H9V0H-9Z" fill="{NATA}" stroke="{CART_E}" stroke-width="2" stroke-dasharray="3.5 2.8" stroke-linejoin="round"/>'
    return f'<svg class="caixiña" width="28" height="26" viewBox="-14 -22 28 26" aria-hidden="true"><g class="chea">{caixa_m}</g><g class="oca">{oco}</g></svg>'


# ====================== Os textos ======================
PAXINAS = (
    # nome da lámina, pasos do xesto, descrición, texto, xesto, texto de despois
    ('cuberta', 0, ('Noite de chuvia: a porta de Miudiños, con luz dentro, e unha caixa de cartón no felpudo', 'Noche de lluvia: la puerta de Miudiños, con luz dentro, y una caja de cartón en el felpudo'), (), (), ()),
    ('porta', 1, ('A entrada de Miudiños por dentro: unha nena cun barquiño mira cara á porta', 'La entrada de Miudiños por dentro: una niña con un barquito mira hacia la puerta'),
     ('Fóra chovía a mares. E alguén petou na porta: toc, toc, toc.', 'Fuera llovía a mares. Y alguien llamó a la puerta: toc, toc, toc.'), ('Abre a porta', 'Abre la puerta'),
     ('Non había ninguén. Só unha caixa.', 'No había nadie. Solo una caja.')),
    ('achis', 3, ('A caixa enriba dun charco e a nena sentada ao lado, coas mans na cara', 'La caja encima de un charco y la niña sentada al lado, con las manos en la cara'),
     ('A caixa estaba mollada, tremía un pouco e facía achís.', 'La caja estaba mojada, temblaba un poco y hacía achís.'), ('Toca a caixa', 'Toca la caja'),
     ('Dentro había unha gaivota!', '¡Dentro había una gaviota!')),
    ('toalla', 3, ('A gaivota enriba da caixa, a nena cunha toalla e, pola ventá, un faro apagado', 'La gaviota encima de la caja, la niña con una toalla y, por la ventana, un faro apagado'),
     ('Vivía nun faro, pero alguén esquecera acendelo. Así non hai quen atope a casa.', 'Vivía en un faro, pero alguien había olvidado encenderlo. Así no hay quien encuentre la casa.'), ('Sécalle as plumas', 'Sécale las plumas'),
     ('Moito mellor. Un pouco despeiteada.', 'Mucho mejor. Un poco despeinada.')),
    ('barco', 4, ('A nena e a gaivota navegan na caixa, cunha toalla por vela; detrás vense as casas de Cee', 'La niña y la gaviota navegan en la caja, con una toalla por vela; detrás se ven las casas de Cee'),
     ('—Nós levámoste —dixo a nena. Meteuse na caixa, e a caixa botou a navegar.', '—Nosotros te llevamos —dijo la niña. Se metió en la caja, y la caja echó a navegar.'), ('Sopra', 'Sopla'),
     ('Adeus, Cee! Volvemos para a merenda.', '¡Adiós, Cee! Volvemos para la merienda.')),
    ('onda', 1, ('Unha onda enorme e, nunha rocha, a nena, a gaivota e a caixa chea de auga', 'Una ola enorme y, en una roca, la niña, la gaviota y la caja llena de agua'),
     ('Entón chegou unha onda das grandes, e a caixa deixou de ser un barco.', 'Entonces llegó una ola de las grandes, y la caja dejó de ser un barco.'), ('Dálle a volta', 'Dale la vuelta'),
     ('Do revés era un tellado. E salvou da chuvia un cangrexo que quedara sen casa.', 'Del revés era un tejado. Y salvó de la lluvia a un cangrejo que se había quedado sin casa.')),
    ('estrelas', 6, ('Noite no mar: a nena e a gaivota a carón da caixa, con luz dentro; na escuridade, un polbo encollido cos ollos moi abertos', 'Noche en el mar: la niña y la gaviota junto a la caja, con luz dentro; en la oscuridad, un pulpo encogido con los ojos muy abiertos'),
     ('Fíxose de noite. A nena acendeu a lanterna e meteuna na caixa.', 'Se hizo de noche. La niña encendió la linterna y la metió en la caja.'), ('Faille buracos', 'Hazle agujeros'),
     ('A caixa encheuse de estrelas, e un polbo que lle tiña medo á noite quedou durmido.', 'La caja se llenó de estrellas, y un pulpo que tenía miedo a la noche se quedó dormido.')),
    ('faro', 4, ('Noite pechada: desde o alto do faro, a caixa bota un feixe de luz sobre o mar', 'Noche cerrada: desde lo alto del faro, la caja lanza un haz de luz sobre el mar'),
     ('Subírona ao máis alto do faro. A luz viuse ata en Fisterra.', 'La subieron a lo más alto del faro. La luz se vio hasta en Fisterra.'), ('Move a luz', 'Mueve la luz'),
     ('Esa noite non se perdeu ninguén.', 'Esa noche no se perdió nadie.')),
    ('caixa', 1, ('A sala de Miudiños: a caixa, torta e con buracos, e a nena merendando', 'La sala de Miudiños: la caja, torcida y con agujeros, y la niña merendando'),
     ('A gaivota quedou no seu faro. A nena chegou tarde á merenda. E a caixa?', 'La gaviota se quedó en su faro. La niña llegó tarde a la merienda. ¿Y la caja?'), ('Mira dentro', 'Mira dentro'),
     ('Estaba baleira. Ben, case: o cangrexo xa tiña casa.', 'Estaba vacía. Bueno, casi: el cangrejo ya tenía casa.')),
    ('fin', 0, ('Unha páxina en branco co contorno dunha caixa. A gaivota, o cangrexo, o polbo e a balea pequena asoman polos bordos e miran o oco', 'Una página en blanco con el contorno de una caja. La gaviota, el cangrejo, el pulpo y la ballena pequeña asoman por los bordes y miran el hueco'),
     ('A última páxina non está aquí. Buscade unha caixa. A quen vai salvar a vosa?', 'La última página no está aquí. Buscad una caja. ¿A quién va a salvar la vuestra?'), (), ('Xa podedes apagar a pantalla.', 'Ya podéis apagar la pantalla.')),
)
ATOPADOS = (('Unha balea pequena que se perdera.', 'Una ballena pequeña que se había perdido.'), ('A súa nai, que a andaba buscando.', 'Su madre, que la andaba buscando.'),
            ('O polbo, que seguía durmindo.', 'El pulpo, que seguía durmiendo.'), ('Miudiños, coa luz acesa.', 'Miudiños, con la luz encendida.'))
RUIDOS = {'porta': ('toc, toc, toc', 'toc, toc, toc'), 'achis': ('achís', 'achís')}


def lamina_de(l, k, alt):
    return l2(alt, l('achís!', '¡achís!')) if k == 2 else (l0, l1, l2, l3, l4, l5, l6, l7, l8, l9)[k](alt)


CONTO = dict(
    titulo=('A caixa que petou na porta de Miudiños', 'La caja que llamó a la puerta de Miudiños'),
    rotulo=('<span>A caixa</span> <span>que <b>petou</b></span> <span>na porta</span> <span class="placa">de Miudiños</span>',
            '<span>La caja</span> <span>que <b>llamó</b></span> <span>a la puerta</span> <span class="placa">de Miudiños</span>'),
    subtitulo=('Un conto para ler xuntos. Os ruídos facédelos vós.', 'Un cuento para leer juntos. Los ruidos los hacéis vosotros.'),
    paxinas=PAXINAS, lamina=lamina_de, atopados=ATOPADOS, ruidos=RUIDOS, rematada={'faro': 'v0 v1 v2 v3 xuntas bico'}, marcador=marcador, mini=mini, tras=tras)
