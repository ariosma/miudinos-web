"""Imaxes para compartir (1200 x 630), feitas coa mesma escena da portada.

Escribe compartir-gl.html e compartir-es.html. Ábreos a 1200 x 630 e garda a captura en
images/miudinos-compartir.jpg e images/miudinos-compartir-es.jpg.
"""
from pathlib import Path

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
