"""Escenas de cada páxina, compostas coas pezas comúns."""
from pezas import *


def chan(y, x0=-4000, w=9000, alto=400):
    return R(x0, y - 15, w, 15, NATA) + R(x0, y, w, alto, MAD) + R(x0, y, w, 5, '#c08f4e')


def svg(w, h, dentro, cls='', alt=None):
    a = f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" {a}>{dentro}</svg>'


# ---------- O espazo ----------
def recunchos():
    y, b = 376, lambda x=0: grilanda(0, 400, 30, 24, 7)
    gv = lambda x, yy, s=.9, flip=False: f'<g class="agochada">{G(x, yy, gaivota(), s, flip)}</g>'
    pe = lambda x=-2, w=406: R(x, y - 15, w, 15, NATA) + R(x, y, w, 60, MAD) + R(x, y, w, 5, '#c08f4e')
    um = b() + G(296, 158, xanela(104, 104, redonda=True)) + pe(-4000, 9000) + gv(104, 188, 1) + G(112, y + 6, libreria()) + G(292, y + 18, coxin(TEAL, 140)) + G(292, y - 8, sentada(P1, 'media', NEGRO, CORAL, TEAL_E, (-34, -40, -28, -22), (34, -40, 28, -22), ollos='pechados') + G(0, -14, libro(MOST)))
    dous = b() + pe() + gv(262, y + 10) + G(196, y + 14, tipi(), .93) + G(66, y + 20, cesto()) + G(342, y + 18, aneis())
    tres = b() + G(292, 146, xanela(112, 104)) + pe() + G(120, y + 14, pikler() + G(150, -66, esvara(), rot=25), .92) + gv(118, y - 170, .8, True)
    ladle = liña('M-59-128-74-106', AREA, 5)
    catro = b() + pe() + gv(186, 190, 1, True) + G(150, y + 8, cocina() + G(-36, -156, vapor())) + G(212, y + 18, crianza(P1, 'mono', CAST, TEAL, calzas='#c65a3f', dx=-4, esq=(-44, -96, -58, -128), der=(34, -64, 30, -48)) + ladle)
    catro += G(328, y + 22, crianza(P3, 'coletas', ROXO, MOST, vestido=True, pecas=True, calzas=NATA, dx=-4, boca='aberta', esq=(-32, -66, -14, -58), der=(32, -66, 14, -58)) + P('M-24-64h48q-2 20-24 20t-24-20Z', NATA) + P('M-24-64h48v4h-48z', AUGA))
    cinco = b() + G(96, 156, cadro(NATA, 'casa', -5)) + G(170, 150, cadro('#dcebe8', 'sol', 3)) + G(244, 157, cadro(NATA, 'barco', -3)) + pe()
    cinco += G(250, y - 78, busto(P2, 'rizo', NEGRO, CORAL, (-46, -34, -40, -12), (40, -30, 34, -6), raias=NATA, dx=-4) + G(-43, -10, pincel(TEAL, -38)))
    cinco += gv(212, y + 16, .85) + G(210, y + 14, mesa(300, 92)) + G(112, y - 84, casa_carton(54, 62, 'punta', 0), .9) + G(176, y - 84, casa_carton(52, 88, 'torre', 0, SALVIA), .9) + G(306, y - 84, pote(CORAL)) + G(338, y - 84, pote(MOST)) + G(120, y + 26, tallo(AUGA)) + G(310, y + 26, tallo(CORAL))
    return [svg(400, 432, s, 'recuncho') for s in (um, dous, tres, catro, cinco)]


def torre_entre_todos(alt):
    y = 520
    s = R(20, y, 620, 14, MAD, 7)
    s += G(338, y, torre(False), 1.22)
    s += G(192, y, liña('M-34 0-16-150M34 0 16-150M-29-46h58M-23-98h46', MAD_E, 9) + R(-30, -158, 60, 12, MAD, 5))
    s += G(192, y - 158, crianza(P1, 'mono', CAST, TEAL, calzas='#c65a3f', dx=5, boca='o', esq=(-6, -112, 66, -132), der=(40, -100, 92, -122)))
    s += G(338, y - 296, P('M0-66 46 0h-92Z', CORAL, f' stroke="{CORAL}" stroke-width="12" stroke-linejoin="round"'), 1.22, rot=-13)
    s += G(192, y - 158, C(66, -132, 7.5, P1) + C(92, -122, 7.5, P1))
    s += G(524, y, pai((-66, -108, -94, -72), (52, -64, 46, -36)), 1.12)
    s += G(74, y, crianza(P2, 'rizo', NEGRO, MOST, raias=NATA, dx=6, boca='aberta', esq=(-34, -66, -22, -54), der=(34, -66, 24, -54)) + R(-30, -84, 60, 44, OLIVA, 7) + C(-24, -52, 7.5, P2) + C(26, -52, 7.5, P2))
    s += G(420, y, R(-19, -34, 38, 34, CORAL, 6)) + G(616, y, C(0, -17, 17, TEAL) + liña('M-15-20q15 8 30 0', NATA, 3.5))
    return svg(660, 560, s, 'torre-svg', alt)


def entrada(alt):
    y = 470
    s = P('M330 470 40 540H760L520 470Z', LUZ, ' opacity=".16"')
    s += P(f'M322 {y}V250a103 103 0 0 1 206 0v220Z', PAREDE) + P(f'M340 {y}V252a85 85 0 0 1 170 0v218Z', '#f9cf74')
    s += f'<clipPath id="arco"><path d="M340 {y}V252a85 85 0 0 1 170 0v218Z"/></clipPath><g clip-path="url(#arco)">' + grilanda(330, 520, 214, 18, 5) + R(330, y - 34, 200, 40, MAD) + G(432, y - 8, tipi(False), .62) + '</g>'
    s += P(f'M510 {y}V252a85 85 0 0 0-14-46l70 24q14 20 14 46v206Z', MOST) + P(f'M566 230q14 20 14 46v206l8-4V280q0-28-14-46Z', '#c98a1b') + C(556, 372, 6, NATA)
    s += liña(f'M300 {y}H620', AREA, 7)
    s += f'<ellipse cx="96" cy="{y + 34}" rx="62" ry="9" fill="{AUGA}" opacity=".45"/><ellipse cx="300" cy="{y + 48}" rx="40" ry="6" fill="{AUGA}" opacity=".45"/>'
    s += liña(f'M196 {y - 112}Q226 {y - 92} 244 {y - 66}', '#d9654a', 19) + liña(f'M276 {y - 62}Q262 {y - 56} 246 {y - 62}', '#d99a24', 14) + C(246, y - 63, 9, P1)
    s += G(172, y + 26, capa(212, CORAL, '#d9654a', T)) + G(290, y + 30, capa(126, MOST, '#d99a24', TEAL_E))
    s += G(96, y - 4, P('M0 0-10-96Q0-106 10-96Z', AUGA) + liña('M0-98v-24a9 9 0 0 0-18 0', NATA, 5), rot=6)
    return svg(640, 530, s, 'entrada-svg', alt)


# ---------- Actividades ----------
def andar_bebeteca():
    y = 330
    s = G(112, 140, xanela(118, 116, '#79aaab')) + G(482, 104, reloxo(10, 0)) + chan(y)
    s += f'<ellipse cx="322" cy="{y + 24}" rx="236" ry="18" fill="#8fa56b"/>' + G(76, y + 16, aneis(), 1.1)
    s += G(236, y + 22, pai((-54, -70, -34, -40), (66, -110, 92, -132)))
    s += P(f'M326 {y - 112}c40-34 74 8 118-14 26-12 40 4 32 30-34 22-60-6-92 8-30 12-54 6-58-24Z', AUGA, ' opacity=".9"') + liña(f'M340 {y - 104}c34-18 66 16 112-6', NATA, 3)
    s += C(328, y - 110, 10, P1) + G(410, y + 26, bebe(boca='aberta', esq=(-30, -54, -30, -78), der=(30, -54, 30, -80), dx=-3), 1.12) + G(534, y + 20, cesto(), 1.05)
    return svg(600, 380, s, 'escena')


def andar_tardes():
    y = 330
    s = G(86, 104, reloxo(16, 30)) + G(300, 118, cadro(NATA, 'casa', -4)) + G(376, 110, cadro('#dcebe8', 'sol', 3)) + G(506, 132, xanela(116, 112)) + chan(y)
    s += G(176, y - 80, busto(P1, 'mono', CAST, TEAL, (-44, -34, -38, -8), (44, -56, 66, -48), dx=4))
    s += G(452, y - 80, busto(P2, 'rizo', NEGRO, MOST, (-44, -56, -66, -48), (44, -34, 38, -8), raias=NATA, dx=-4, boca='aberta'))
    s += G(314, y + 22, mesa(440, 104)) + G(284, y - 88, casa_carton(60, 58, 'punta', 0, CORAL)) + G(346, y - 88, casa_carton(54, 88, 'torre', 0)) + G(118, y - 88, pote(MOST)) + G(508, y - 88, pote(CORAL))
    s += G(176, y - 80, brazo(18, -44, 44, -56, 66, -48, TEAL, P1) + G(66, -48, pincel(TEAL, 62))) + G(452, y - 80, brazo(-18, -44, -44, -56, -66, -48, MOST, P2) + G(-66, -48, pincel(MOST, -62)))
    s += G(210, y + 30, tallo(CORAL)) + G(430, y + 30, tallo(AUGA))
    return svg(600, 380, s, 'escena')


def andar_hora():
    y = 330
    coroa = P('M-24-24-28-50-12-38 0-56 12-38 28-50 24-24Z', MOST) + C(0, -34, 4, CORAL)
    s = G(196, 160, reloxo(17, 0, (150, 180), 92)) + chan(y)
    neno = P('M-16-88-52-14Q0 4 52-14L16-88Z', CORAL) + crianza(P1, 'media', NEGRO, AUGA, calzas=TEAL_E, dx=-4, boca='aberta', esq=(-44, -96, -50, -128), der=(38, -66, 40, -46)) + G(0, -116, coroa)
    neno += liña('M-50-122-58-168', MAD_E, 6) + f'<ellipse cx="-59" cy="-176" rx="9" ry="13" fill="{MAD_E}"/>'
    s += G(430, y + 24, neno, 1.12) + G(540, y + 20, andel(), .95) + G(66, y + 24, C(0, -20, 20, CORAL) + liña('M-18-24q18 9 36 0', NATA, 4)) + G(310, y + 28, R(-20, -36, 40, 36, TEAL, 6) + R(-15, -70, 34, 32, MOST, 6))
    return svg(600, 380, s, 'escena')


def andar_aniversarios():
    y = 330
    s = grilanda(14, 586, 26, 24, 11, (CORAL, TEAL, MOST, NATA)) + G(66, 150, globo(CORAL, 120)) + G(112, 118, globo(MOST, 150)) + G(544, 134, globo(TEAL, 130)) + chan(y)
    s += G(128, y + 26, crianza(P3, 'coletas', ROXO, AUGA, vestido=True, pecas=True, calzas=NATA, gorro=TEAL, dx=4, boca='aberta', esq=(-38, -92, -42, -112), der=(36, -70, 40, -60)))
    s += G(490, y + 26, crianza(P2, 'rizo', NEGRO, MOST, raias=NATA, gorro=CORAL, dx=-4, boca='aberta', esq=(-38, -96, -40, -120), der=(38, -96, 42, -120)))
    s += G(308, y + 24, mesa(280, 92, CORAL)) + G(308, y - 74, torta(5), .9)
    return svg(600, 380, s, 'escena')


def andar_campamentos():
    y = 330
    s = R(36, 78, 150, 12, MAD_E, 6) + G(76, 152, mochila(TEAL, AUGA)) + G(146, 152, mochila(MOST, CORAL)) + G(530, 96, reloxo(9, 30)) + chan(y)
    s += G(312, y + 26, cabana(), .92) + dentro_cabana(312, y + 26, .92)
    return svg(600, 380, s, 'escena')


def dentro_cabana(x, y, s):
    d = '<clipPath id="boca-cabana"><path d="M-88 0Q-70-138 0-146 70-138 88 0Z"/></clipPath><g clip-path="url(#boca-cabana)">'
    d += G(-24, 8, busto(P1, 'mono', CAST, TEAL, (-30, -20, -16, -10), (26, -26, 14, -14), dx=3)) + G(28, 14, busto(P3, 'curto', LOURO, CORAL, (-26, -24, -12, -14), (30, -20, 18, -10), dx=-3, boca='o'))
    d += '</g>' + G(4, 0, P('M-6-4h12l3 22h-18Z', T) + P('M-10-12h20l-4 9H-6Z', MOST))
    return G(x, y, d, s)


# ---------- Tarifas ----------
def tendeira():
    delantal = P('M-13-38h26V0h-26Z', NATA) + liña('M-11-38-16-50M11-38l5-12', NATA, 4)
    s = G(150, 236, busto(P1, 'mono', CAST, TEAL, (-48, -30, -50, -6), (50, -44, 58, -78), boca='aberta') + delantal, 1.3)
    s += G(296, 236, rexistradora(), 1.08) + G(438, 236, froita(), 1.12)
    return svg(520, 236, s, 'tendeira')


# ---------- Contacto e pé ----------
def cidade(noite=True, alt=None):
    luz = '#f9cf74'
    on = (lambda *a: a) if noite else (lambda *a: ())
    c = ['#5c7f84', '#6b8b8d', '#547880', '#63868a', '#4f737b'] if noite else ['#e9d8b4', '#d9c3a0', '#efe2c4', '#cfd6c8', '#e3c9a6']
    y = 300
    rua = ''
    e = [(70, 92, 150, 0, 3, 3, False, (1, 5)), (172, 96, 190, 1, 4, 3, True, (0, 7, 11)), (276, 96, 128, 2, 3, 3, False, (4,)), (386, 108, 210, 3, 5, 3, True, (2, 4, 9, 13)),
         (500, 104, 164, 4, 4, 3, True, (3, 8)), (836, 118, 196, 1, 5, 3, False, (1, 6, 7, 12)), (950, 92, 142, 2, 3, 2, True, (0, 3)), (1052, 96, 176, 0, 4, 3, True, (5, 9)), (1154, 90, 118, 3, 2, 3, False, (2,))]
    if not noite:
        e.pop()
    for k, (x, w, h, ci, p, co, ga, a) in enumerate(e):
        if k == 5:
            i = 'rua-noite' if noite else 'rua-dia'
            rua = f'<g id="{i}">{rua}</g>' + ''.join(f'<use href="#{i}" transform="{t}"/>' for t in ('translate(40 0) scale(-1 1)', 'translate(-1072 0)', 'translate(-1032 0) scale(-1 1)'))
        rua += G(x, y, edificio(w, h, c[ci], p, co, ga, on(*a), 'punta' if h < 150 else 'plano', escuro='#2b4d56' if noite else '#5f8a8f'))
    s = rua + G(668, y, casa_mini(1.32)) + G(1392, y - 6, faro(178, '#5c7f84' if noite else T))
    s += P(f'M1250 {y}q70-18 142-18t150 18ZM1660 {y}q190-40 420-34t560 34Z', '#24444d' if noite else MAR)
    s += R(-2000, y, 3230, 12, '#8d978f' if not noite else '#47656b') + R(-2000, y + 12, 3230, 44, '#6f7b77' if not noite else '#35535a')
    s += ''.join(R(x, y - 34, 4, 34, T if noite else '#40555a') + C(x + 2, y - 38, 6, luz if noite else NATA) for x in (120, 330, 560, 780, 1000, 1200))
    return s, y


def pe_cidade():
    s, y = cidade(True)
    s += R(-2000, y + 56, 6000, 200, '#122a31') + R(1230, y, 3000, 60, '#122a31')
    s += liña(f'M660 {y + 72}h34M640 {y + 84}h52M668 {y + 96}h20M1386 {y + 28}h22M1378 {y + 42}h34', '#f9cf74', 4, ' opacity=".45"')
    return f'<div class="vista vista-noite"><svg class="noite" viewBox="0 0 1560 410" aria-hidden="true">{s}</svg></div>'


def porto(alt):
    s, y = cidade(False)
    s += R(-2000, y + 56, 6000, 300, MAR) + R(1230, y, 3000, 80, MAR)
    s += liña(''.join(f'M{x} {y + 84 + (x % 3) * 16}q9-9 18 0t18 0' for x in range(-1210, 2740, 130)), '#5f8a8f', 3)
    s += G(1128, y + 8, buzon()) + G(1186, y + 8, crianza(P1, 'mono', CAST, MOST, calzas=TEAL_E, zapatos=CORAL, dx=5, esq=(-34, -64, -32, -48), der=(44, -88, 48, -112)), .92)
    s += liña(f'M1230 {y - 95}Q1290 {y - 170} 1318 {y - 236}', NATA, 2.5) + G(1322, y - 236, papaventos(), .62, rot=20) + G(840, y - 203, gaivota(), .6, flip=True)
    return f'<div class="vista"><svg class="porto" viewBox="0 0 1560 430" role="img" aria-label="{alt}">{s}</svg></div>'


# ---------- Aniversarios, obradoiros, campamentos ----------
def festa(alt):
    y = 540
    s = grilanda(24, 758, 40, 44, 12, (CORAL, TEAL, NATA, MOST)) + G(90, 236, globo(CORAL, 150), 1.25) + G(150, 190, globo(MOST, 190), 1.1) + G(690, 210, globo(TEAL, 170), 1.25) + G(640, 256, globo(NATA, 130)) + chan(y)
    s += G(388, y + 34, mesa(440, 118, AUGA)) + G(388, y - 90, torta(8), 1.3)
    s += G(96, y + 40, crianza(P3, 'coletas', ROXO, CORAL, vestido=True, pecas=True, calzas=NATA, gorro=TEAL, dx=5, boca='o', esq=(-36, -68, -34, -50), der=(38, -74, 46, -62)), 1.36)
    s += G(690, y + 40, crianza(P2, 'rizo', NEGRO, MOST, raias=NATA, gorro=CORAL, dx=-5, boca='aberta', esq=(-40, -96, -42, -122), der=(40, -96, 44, -122)), 1.36)
    return svg(780, 610, s, 'escena festa', alt)


def vila(alt):
    y = 540
    s = G(212, 170, cadro(NATA, 'casa', -5), 1.25) + G(306, 158, cadro('#dcebe8', 'sol', 3), 1.25) + G(400, 172, cadro(NATA, 'barco', -3), 1.25) + G(612, 176, xanela(150, 140)) + chan(y)
    s += G(86, y - 92, busto(P1, 'mono', CAST, TEAL, (-46, -34, -40, -8), (44, -52, 62, -44), dx=5), 1.42)
    s += G(706, y - 92, busto(P1, 'media', NEGRO, OLIVA, (-44, -52, -62, -44), (46, -34, 40, -8), dx=-5), 1.42)
    t = y - 90
    s += G(396, y + 36, mesa(720, 120))
    for x, w, h, tipo, n in ((196, 74, 74, 'punta', 1), (278, 66, 116, 'torre', 2), (362, 82, 62, 'arco', 3), (446, 70, 104, 'punta', 4), (528, 64, 76, 'arco', 5), (600, 62, 94, 'torre', 6)):
        s += G(x, t, casa_carton(w, h, tipo, n), 1.06)
    s += '<g pointer-events="none">' + G(86, y - 92, brazo(18, -44, 44, -52, 62, -44, TEAL, P1) + G(62, -44, pincel(CORAL, 58)), 1.42) + G(706, y - 92, brazo(-18, -44, -44, -52, -62, -44, OLIVA, P1) + G(-62, -44, pincel(TEAL, -58)), 1.42) + '</g>'
    s += G(130, t + 1, pote(CORAL)) + G(662, t + 1, pote(TEAL)) + G(250, y + 48, tallo(CORAL), 1.2) + G(540, y + 48, tallo(AUGA), 1.2)
    return svg(792, 610, s, 'escena vila', alt)


def acampada(alt):
    y = 540
    s = R(64, 128, 190, 14, MAD_E, 7) + G(114, 236, mochila(TEAL, AUGA), 1.35) + G(206, 236, mochila(CORAL, MOST), 1.35) + G(640, 178, xanela(150, 140, '#79aaab', chove=False, sol=True)) + chan(y)
    s += f'<ellipse cx="400" cy="{y + 34}" rx="360" ry="22" fill="#8fa56b"/>' + G(400, y + 30, cabana(), 1.36)
    s += f'<rect class="escuridade" x="-4000" y="-1200" width="9000" height="2400" fill="#12303b"/>'
    raio = ''.join(P(f'M{x} {yy}l3 9 9 3-9 3-3 9-3-9-9-3 9-3Z', '#fbe3a0') for x, yy in ((90, 90), (210, 40), (330, 84), (470, 30), (590, 96), (700, 50), (740, 210), (40, 240), (-120, 120), (-240, 60), (-60, 330), (860, 120), (960, 60)))
    s += f'<g class="aceso">{raio}' + G(400, y + 30, P('M-236 0-214-196Q-104-150 0-206 104-150 214-196L236 0Z', '#f0a35e', ' opacity=".85"') + P('M-88 0Q-70-138 0-146 70-138 88 0Z', '#ffd978'), 1.36) + '</g>'
    s += dentro_cabana(400, y + 30, 1.36)
    return svg(792, 610, s, 'escena acampada', alt)


# ---------- A rúa da casa alta ----------
def rua():
    """Veciñanza a cada lado da casa: 2400 de ancho, chan en y=360."""
    y, c, e = 360, ['#4b7781', '#447079', '#527e86', '#4a7480'], '#36616b'
    casas = [(556, 104, 226, 0, 5, 3, False, (4, 10)), (446, 96, 150, 1, 3, 3, False, (1,)), (338, 108, 262, 2, 6, 3, False, (3, 8, 13)), (228, 96, 184, 3, 4, 3, False, (6,)), (122, 100, 128, 0, 3, 2, False, ()), (14, 104, 214, 1, 5, 3, False, (2, 9))]
    lado = ''.join(G(x, y, edificio(w, h, c[ci], p, co, ga, a, 'punta' if h < 160 else 'plano', escuro=e)) for x, w, h, ci, p, co, ga, a in casas)
    lado = lado.replace('#8c4a3a', '#7d5148').replace('#8d978f', '#6b8b8d')
    farol = lambda x: R(x - 3, y - 96, 6, 96, '#2c515a') + liña(f'M{x} {y - 96}q0-16 16-16', '#2c515a', 6) + C(x + 20, y - 106, 9, '#f9cf74')
    s = f'<g id="vecinas">{lado}</g><use href="#vecinas" transform="translate(-648 0)"/><use href="#vecinas" transform="translate(2400 0) scale(-1 1)"/><use href="#vecinas" transform="translate(3048 0) scale(-1 1)"/>'
    s += farol(500) + farol(172) + farol(-160) + farol(2210) + farol(2540) + G(1866, y, buzon(), .9)
    return f'<svg class="rua" viewBox="0 0 2400 360" aria-hidden="true">{s}</svg>'


def montacargas():
    """Cesta con peque de chuvasqueiro. Baixa a medida que se le a páxina."""
    neno = P('M-39-80a39 43 0 0 1 78 0q0 32-22 42h-34q-22-10-22-42Z', '#d99a24') + busto(P4, 'curto', NEGRO, MOST, (-46, -52, -54, -90), (36, -40, 40, -14), boca='aberta', dx=4)
    s = liña('M75 6 24 168M75 6l51 162', MAD, 3.5) + G(75, 190, neno)
    s += P('M14 160h122l-12 62q-2 8-10 8H36q-8 0-10-8Z', CART_E) + liña('M20 180h110M23 197h104M27 213h96', MAD, 3.5) + R(8, 154, 134, 13, MAD_E, 6)
    polea = liña('M-70 14H26', MAD_E, 13) + liña('M-60 50-22 18', MAD_E, 9) + C(0, 24, 15, T) + C(0, 24, 6, NATA)
    return (f'<div class="montacargas" aria-hidden="true"><svg class="polea" viewBox="-75 0 150 44">{polea}</svg>'
            f'<div class="pozo"><svg class="cesta" viewBox="0 0 150 232">{s}</svg></div></div>')


# ---------- Portas ----------
def detras(quen, debuxo=None):
    """O que se ve ao entreabrir cada porta. Os contos traen o seu propio debuxo."""
    y = 268
    base = R(0, 0, 200, 300, '#f9d88a') + R(0, y - 9, 200, 9, NATA) + R(0, y, 200, 40, MAD)
    if debuxo:
        d = base + debuxo
    elif quen == 'contacto':
        d = R(0, 0, 200, 300, CEO) + P('M30 236q60-26 170-8v8Z', '#2c515a') + R(0, 232, 200, 70, MAR) + liña('M20 252q9-9 18 0t18 0M120 268q9-9 18 0t18 0M60 284q9-9 18 0t18 0', '#5f8a8f', 3) + G(142, 228, faro(150)) + G(50, 120, gaivota(), .5)
    else:
        d = base + {
            'espazo': grilanda(0, 200, 58, 14, 5) + G(138, y + 14, tipi(), .58) + G(40, y + 16, aneis(), .8),
            'actividades': G(146, 82, reloxo(16, 30), .66) + G(146, y + 14, torre(), .5) + G(46, y + 16, R(-20, -36, 40, 36, CORAL, 6) + R(-14, -68, 32, 30, OLIVA, 6), .9),
            'tarifas': G(104, y + 14, mesa(190, 74)) + G(142, y - 64, rexistradora(), .82) + G(54, y - 64, froita(), .6),
            'aniversarios': grilanda(0, 200, 48, 14, 5) + G(36, 128, globo(TEAL, 80), .8) + G(112, y + 14, mesa(180, 74, AUGA)) + G(138, y - 64, torta(3), .42),
            'obradoiros': G(142, 96, cadro(NATA, 'barco', 4)) + G(104, y + 14, mesa(190, 74)) + G(128, y - 64, casa_carton(54, 56, 'punta', 0, CORAL)) + G(174, y - 64, pote(MOST)) + G(54, y - 64, pote(TEAL)),
            'campamentos': G(148, 112, mochila(TEAL, AUGA), .86) + G(142, y + 16, cabana(), .44)}[quen]
    return f'<svg class="detras" viewBox="0 0 200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{d}</svg>'


def selo():
    return svg(120, 140, G(62, 62, papaventos(), .56, rot=14), 'selo-debuxo')


def botas():
    par = lambda c, c2: P('M-30 0v-62h26v38q24 2 26 24Z', c) + R(-30, -62, 26, 9, c2) + P('M4 0v-62h26v38q24 2 26 24Z', c) + R(4, -62, 26, 9, c2)
    s = G(96, 150, par(MOST, '#c98a1b'), 1.35) + G(226, 150, par(CORAL, '#c65a3f'), .82) + liña('M16 152h270', AREA, 6)
    return svg(300, 160, s, 'botas')


# ---------- Detalles para as columnas de texto ----------
def detalle(quen):
    if quen == 'aniversarios':
        gorro = lambda c, c2: P('M-34 0 0-92 34 0Q0-12-34 0Z', c) + liña('M-23-26 17-40M-13-54 9-62', NATA, 7) + C(0, -94, 9, c2)
        agasallo = R(-34, -50, 68, 50, AUGA, 4) + R(-38, -60, 76, 16, TEAL, 4) + R(-7, -60, 14, 60, MOST) + liña('M0-60q-24-26-28-8t28 8q24-26 28-8t-28 8', MOST, 6)
        s = G(64, 150, gorro(CORAL, MOST)) + G(136, 150, gorro(TEAL, CORAL), .74) + G(226, 150, agasallo)
    elif quen == 'obradoiros':
        s = G(150, 140, pincel(TEAL, 0), 2.1, rot=14) + G(66, 150, pote(CORAL, SALVIA), 2.1) + G(146, 150, pote(TEAL, '#d3dcc9'), 2.1) + G(222, 150, pote(MOST, '#e4cfa6'), 1.7)
    else:
        lanterna = P('M-6-16h44v24H-6Z', TEAL) + P('M36-22h16v36H36Z', MOST) + R(8, -20, 12, 5, CORAL, 2)
        s = P('M196 131 290 92v60H196Z', MOST, ' opacity=".35"') + G(76, 150, mochila(CORAL, MOST), 1.45) + G(150, 137, lanterna)
    return svg(300, 160, s + liña('M16 152h270', AREA, 6), 'botas')
