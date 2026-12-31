"""Imaxes para compartir (1200 x 630): a da casa e a portada de cada conto.

Escribe nesta carpeta un HTML por imaxe. Ábreos a 1200 x 630 e garda a captura en images/, en JPG e con menos de 150 KB:
  compartir-gl.html, compartir-es.html                images/miudinos-compartir.jpg, images/miudinos-compartir-es.jpg
  compartir-conto-gl.html, compartir-conto-es.html    images/conto-compartir.jpg, images/conto-compartir-es.jpg
  compartir-conto2-gl.html, compartir-conto2-es.html  images/conto2-compartir.jpg, images/conto2-compartir-es.jpg
  compartir-conto3-gl.html, compartir-conto3-es.html  images/conto3-compartir.jpg, images/conto3-compartir-es.jpg
  compartir-conto4-gl.html, compartir-conto4-es.html  images/conto4-compartir.jpg, images/conto4-compartir-es.jpg
  compartir-conto5-gl.html, compartir-conto5-es.html  images/conto5-compartir.jpg, images/conto5-compartir-es.jpg
"""
import re

import montar as M

for i, (a, b, c) in enumerate((('Fóra chove.', 'Dentro, xogamos.', 'Espazo infantil en Cee<br>Bebeteca, obradoiros e aniversarios'), ('Fuera llueve.', 'Dentro, jugamos.', 'Espacio infantil en Cee<br>Bebeteca, talleres y cumpleaños'))):
    (M.AQUI / f'compartir-{("gl", "es")[i]}.html').write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../miudinos.css"><style>
*{{animation:none!important}} body{{width:1200px;height:630px;overflow:hidden}} .portada{{height:630px}} .casa{{height:101%!important;right:6px!important;max-width:none!important}} .cabo{{display:none}} .mar{{height:118px}} .arco{{height:64px}}
.cartaz{{position:absolute;z-index:5;left:56px;top:50px}} .cartaz img{{height:150px;padding:14px 22px;border-radius:22px;background:var(--papel);margin-bottom:30px}}
.cartaz h1{{font-size:61px;line-height:1.04}} .cartaz h1 span{{display:block}} .cartaz .quente{{color:var(--mostaza)}} .cartaz p{{font:500 27px/1.35 var(--titulo);margin-top:20px}}
.chuvia{{mask-image:linear-gradient(90deg,#0003 40%,#000 60%)}}</style></head><body><section class="fora portada">
<div class="cartaz"><img src="../images/miudinos-logo-transparente.webp" alt=""><h1><span>{a}</span><span class="quente">{b}</span></h1><p>{c}</p></div>
{M.CHUVIA}<div class="mar"></div>{M.CABO}{M.CASA}<svg class="arco" viewBox="0 0 1440 100" preserveAspectRatio="none"><path d="M-20 104Q720-84 1460 104v20H-20Z" fill="#fce6ad" stroke="#bfa67f" stroke-width="7" vector-effect="non-scaling-stroke"/></svg></section></body></html>''')


def encadre(lamina, esquerda):
    """O mesmo encadre ca libro.js: a acción, enteira, na parte que deixa libre o rótulo."""
    x, y, w, h = map(float, re.search(r'data-ancha="([^"]+)"', lamina)[1].split())
    e = min((1200 - esquerda) / w, 630 / h)
    caixa = (x + w / 2 - (esquerda + (1200 - esquerda) / 2) / e, y + h - 630 / e, 1200 / e, 630 / e)
    return re.sub(r'viewBox="[^"]+"', 'viewBox="{:.1f} {:.1f} {:.1f} {:.1f}"'.format(*caixa), lamina, count=1)


for p, conto in M.CONTOS.items():
    for i in (0, 1):
        l = M.L(i)
        subtitulo = f"<p>{l(*conto['subtitulo'])}</p>"
        novo = int(p[5:] or 1) > 5  # desde o sexto, só o título: o subtítulo caía enriba do debuxo
        subtitulo = '' if novo else subtitulo
        # no navegador, as letras que medran ponas conto2.js
        rotulo = re.sub(r'<b>(medrar|crecer)</b>', lambda m: '<b class="medra">' + ''.join(f'<i style="--k:{k}">{x}</i>' for k, x in enumerate(m[1])) + '</b>', l(*conto['rotulo']))
        (M.AQUI / f'compartir-{p}-{l.lang}.html').write_text(f'''<!DOCTYPE html><html class="con-conto"><head><meta charset="utf-8">
<link rel="stylesheet" href="../miudinos.css"><link rel="stylesheet" href="../libro.css"><link rel="stylesheet" href="../{p}.css"><style>
*{{animation:none!important}} body{{width:1200px;height:630px;padding:0;overflow:hidden}} .libro,.paxina.c-cuberta{{position:relative!important;width:1200px;height:630px!important}}
.con-conto .c-cuberta .rotulo{{position:absolute;left:56px;top:0;height:630px;width:560px;padding:0 0 {88 if p == 'conto5' else 10}px;justify-content:center}} .flores{{display:none}} .rotulo h1{{font-size:{66 if novo else 74}px}} .rotulo p{{font-size:25px;margin-top:24px}}
.rotulo img{{height:128px;padding:12px 20px;border-radius:20px;background:var(--papel);margin-bottom:34px}}</style></head>
<body><section class="libro"><article class="paxina c-cuberta"><div class="lamina">{encadre(conto['lamina'](l, 0, ''), 470)}</div>
<div class="rotulo"><img src="../images/miudinos-logo-transparente.webp" alt=""><h1>{rotulo}</h1>{subtitulo}</div></article></section></body></html>''')
