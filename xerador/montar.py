"""Monta as 18 páxinas de Miudiños a partir das escenas e dos textos."""
import json
import re
from pathlib import Path
from urllib.parse import quote

import conto as K
import escenas as E

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
BASE = 'https://www.xn--miudios-8za.gal/'
MAPA = 'https://www.google.com/maps/search/?api=1&amp;query=42.9564872,-9.1886793'
INSTA = 'https://www.instagram.com/miudinos.cee/'
V = '3'

FICH = {
    'inicio': ('index.html', 'es.html'),
    'espazo': ('espazo.html', 'espazo-es.html'),
    'actividades': ('actividades.html', 'actividades-es.html'),
    'tarifas': ('tarifas.html', 'tarifas-es.html'),
    'contacto': ('contacto.html', 'contacto-es.html'),
    'aniversarios': ('aniversarios-cee.html', 'cumpleanos-infantiles-cee.html'),
    'obradoiros': ('obradoiros-infantis-cee.html', 'talleres-infantiles-cee.html'),
    'campamentos': ('campamentos-infantis-cee.html', 'campamentos-infantiles-cee.html'),
    'conto': ('conto.html', 'conto-es.html'),
}
META = {
    'inicio': (('Miudiños | Espazo infantil en Cee · Bebeteca e obradoiros', 'Espazo infantil en Cee para crianzas de 0 a 8 anos. Bebeteca en familia, tardes de xogo, obradoiros, aniversarios e campamentos.'),
               ('Miudiños | Espacio infantil en Cee · Bebeteca y talleres', 'Espacio infantil en Cee para peques de 0 a 8 años. Bebeteca en familia, tardes de juego, talleres, cumpleaños y campamentos.')),
    'espazo': (('O espazo · Miudiños, Cee', 'Coñece como xogamos en Miudiños, en Cee. Contos, movemento, construcións e tempo para imaxinar.'),
               ('El espacio · Miudiños, Cee', 'Descubre cómo jugamos en Miudiños, en Cee. Cuentos, movimiento, construcciones y tiempo para imaginar.')),
    'actividades': (('Actividades · Miudiños, Cee', 'Bebeteca de 0 a 3 anos, tardes de xogo e obradoiros de 3 a 8 anos e aniversarios de 0 a 8 anos os venres en Cee.'),
                    ('Actividades · Miudiños, Cee', 'Bebeteca de 0 a 3 años, tardes de juego y talleres de 3 a 8 años y cumpleaños de 0 a 8 años los viernes en Cee.')),
    'tarifas': (('Tarifas e bonos · Miudiños, Cee', 'Consulta os prezos da bebeteca, a hora de xogo e a tarde completa. Bonos de 5, 10 ou 20 tardes.'),
                ('Tarifas y bonos · Miudiños, Cee', 'Consulta los precios de la bebeteca, la hora de juego y la tarde completa. Bonos de 5, 10 o 20 tardes.')),
    'contacto': (('Contacto e preguntas frecuentes · Miudiños, Cee', 'Miudiños está na avenida Fernando Blanco, 57, en Cee. Escríbenos por WhatsApp ao 665 369 101.'),
                 ('Contacto y preguntas frecuentes · Miudiños, Cee', 'Miudiños está en la avenida Fernando Blanco, 57, en Cee. Escríbenos por WhatsApp al 665 369 101.')),
    'aniversarios': (('Aniversarios infantís en Cee | Miudiños', 'Aniversarios para crianzas de 0 a 8 anos en Miudiños, Cee. Celebracións os venres, proposta segundo o grupo e orzamento personalizado. Próxima apertura.'),
                     ('Cumpleaños infantiles en Cee | Miudiños', 'Cumpleaños para niños de 0 a 8 años en Miudiños, Cee. Celebraciones los viernes, propuesta según el grupo y presupuesto personalizado. Próxima apertura.')),
    'obradoiros': (('Obradoiros infantís en Cee | Miudiños', 'Xogo libre e obradoiros infantís en Cee para crianzas de 3 a 8 anos. Arte e experimentación, tardes completas ou horas soltas en Miudiños. Próxima apertura.'),
                   ('Talleres infantiles en Cee | Miudiños', 'Juego libre y talleres infantiles en Cee para niños de 3 a 8 años. Arte y experimentación, tardes completas u horas sueltas en Miudiños. Próxima apertura.')),
    'campamentos': (('Campamentos infantís en Cee | Miudiños', 'Campamentos nas vacacións para crianzas de 3 a 8 anos en Miudiños, Cee. Consulta datas, horarios, actividades, prezos e dispoñibilidade co espazo.'),
                    ('Campamentos infantiles en Cee | Miudiños', 'Campamentos en vacaciones para niños de 3 a 8 años en Miudiños, Cee. Consulta fechas, horarios, actividades, precios y disponibilidad con el espacio.')),
    'conto': (('A caixa que petou na porta de Miudiños | Un conto para ler xuntos', 'A caixa que petou na porta de Miudiños, un conto ilustrado para ler xuntos e tocar. Unha caixa de cartón que é barco, tellado, ceo e faro.'),
              ('La caja que llamó a la puerta de Miudiños | Un cuento para leer juntos', 'La caja que llamó a la puerta de Miudiños, un cuento ilustrado para leer juntos y tocar. Una caja de cartón que es barco, tejado, cielo y faro.')),
}
NOME = {
    'inicio': ('Inicio', 'Inicio'), 'espazo': ('O espazo', 'El espacio'), 'actividades': ('Actividades', 'Actividades'), 'tarifas': ('Tarifas e bonos', 'Tarifas y bonos'),
    'contacto': ('Contacto', 'Contacto'), 'aniversarios': ('Aniversarios', 'Cumpleaños'), 'obradoiros': ('Obradoiros', 'Talleres'), 'campamentos': ('Campamentos', 'Campamentos'), 'conto': ('Un conto', 'Un cuento'),
}
COR = {'espazo': '#3f7f83', 'actividades': '#e77556', 'tarifas': '#e9ae3a', 'contacto': '#8fbdba', 'aniversarios': '#e9ae3a', 'obradoiros': '#e77556', 'campamentos': '#989d65'}
PORTAS = {
    'inicio': ('espazo', 'actividades', 'aniversarios', 'campamentos'), 'espazo': ('actividades', 'obradoiros', 'contacto'), 'actividades': ('tarifas', 'espazo', 'contacto'),
    'tarifas': ('actividades', 'obradoiros', 'aniversarios'), 'contacto': ('espazo', 'actividades', 'tarifas'), 'aniversarios': ('obradoiros', 'campamentos', 'espazo'),
    'obradoiros': ('tarifas', 'aniversarios', 'campamentos'), 'campamentos': ('obradoiros', 'aniversarios', 'espazo'), 'conto': ('espazo', 'obradoiros', 'actividades'),
}

CASA, CABO, CAIXA = ((AQUI / 'fragmentos' / f).read_text().strip() for f in ('casa.svg', 'cabo.svg', 'caixa.html'))


class L:
    def __init__(s, i):
        s.i = i
        s.lang = ('gl', 'es')[i]

    def __call__(s, gl, es):
        return (gl, es)[s.i]

    def url(s, p):
        return FICH[p][s.i]


def wa(texto):
    return f'https://wa.me/34665369101?text={quote(texto)}'


ICONAS = {
    'whatsapp': '<path d="M13.601 2.326A7.85 7.85 0 0 0 7.994 0C3.627 0 .068 3.558.064 7.926c0 1.399.366 2.76 1.057 3.965L0 16l4.204-1.102a7.9 7.9 0 0 0 3.79.965h.004c4.368 0 7.926-3.558 7.93-7.93A7.9 7.9 0 0 0 13.6 2.326zM7.994 14.521a6.6 6.6 0 0 1-3.356-.92l-.24-.144-2.494.654.666-2.433-.156-.251a6.56 6.56 0 0 1-1.007-3.505c0-3.626 2.957-6.584 6.591-6.584a6.56 6.56 0 0 1 4.66 1.931 6.56 6.56 0 0 1 1.928 4.66c-.004 3.639-2.961 6.592-6.592 6.592m3.615-4.934c-.197-.099-1.17-.578-1.353-.646-.182-.065-.315-.099-.445.099-.133.197-.513.646-.627.775-.114.133-.232.148-.43.05-.197-.1-.836-.308-1.592-.985-.59-.525-.985-1.175-1.103-1.372-.114-.198-.011-.304.088-.403.087-.088.197-.232.296-.346.1-.114.133-.198.198-.33.065-.134.034-.248-.015-.347-.05-.099-.445-1.076-.612-1.47-.16-.389-.323-.335-.445-.34-.114-.007-.247-.007-.38-.007a.73.73 0 0 0-.529.247c-.182.198-.691.677-.691 1.654s.71 1.916.81 2.049c.098.133 1.394 2.132 3.383 2.992.47.205.84.326 1.129.418.475.152.904.129 1.246.08.38-.058 1.171-.48 1.338-.943.164-.464.164-.86.114-.943-.049-.084-.182-.133-.38-.232"/>',
    'instagram': '<rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="17.6" cy="6.4" r="1.2" fill="currentColor" stroke="none"/>',
    'correo': '<rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="m3.5 7 8.5 6.5L20.5 7"/>',
    'lugar': '<path d="M12 21.5S4.5 15.5 4.5 9.8a7.5 7.5 0 0 1 15 0c0 5.7-7.5 11.7-7.5 11.7Z"/><circle cx="12" cy="9.8" r="2.6"/>',
}


def icona(nome, t=22):
    trazo = 'viewBox="0 0 16 16" fill="currentColor"' if nome == 'whatsapp' else 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg width="{t}" height="{t}" {trazo} aria-hidden="true">{ICONAS[nome]}</svg>'


def boton(href, texto, cls='boton'):
    fora = ' target="_blank" rel="noopener"' if href.startswith('https://') else ''
    return f'<a class="{cls}" href="{href}"{fora}>{texto}</a>'


def datos_ld(p, l):
    blocos = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', (REPO / FICH[p][l.i]).read_text(), re.S)]
    if p == 'conto':
        blocos = [b for b in blocos if b.get('@type') != 'ShortStory']
        blocos.append({'@context': 'https://schema.org', '@type': 'ShortStory', 'name': l(*TITULO), 'description': META[p][l.i][1], 'inLanguage': l.lang, 'url': BASE + FICH[p][l.i], 'isAccessibleForFree': True, 'publisher': {'@id': BASE + '#miudinos'}})
    imaxe = BASE + 'images/' + l('miudinos-compartir.jpg', 'miudinos-compartir-es.jpg')
    for b in blocos:
        if 'image' in b:
            b['image'] = imaxe
        if 'logo' in b:
            b['logo'] = BASE + 'images/miudinos-logo-2026.png'
    return '\n'.join('  <script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + '</script>' for b in blocos)


def cabeza(p, l):
    titulo, desc = META[p][l.i]
    absoluta = lambda i: BASE + ('' if FICH[p][i] == 'index.html' else FICH[p][i])
    return f'''<!DOCTYPE html>
<html lang="{l.lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{titulo}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{absoluta(l.i)}">
  <link rel="alternate" hreflang="gl" href="{absoluta(0)}">
  <link rel="alternate" hreflang="es" href="{absoluta(1)}">
  <link rel="alternate" hreflang="x-default" href="{absoluta(0)}">
  <link rel="sitemap" type="application/xml" href="{BASE}sitemap.xml">
  <meta name="theme-color" content="#3b6770">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{l('gl_ES', 'es_ES')}">
  <meta property="og:locale:alternate" content="{l('es_ES', 'gl_ES')}">
  <meta property="og:site_name" content="Miudiños">
  <meta property="og:title" content="{titulo}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{absoluta(l.i)}">
  <meta property="og:image" content="{BASE}images/{l('miudinos-compartir.jpg', 'miudinos-compartir-es.jpg')}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{l('Debuxo da casa de Miudiños, acesa por dentro nun día de chuvia', 'Dibujo de la casa de Miudiños, encendida por dentro en un día de lluvia')}">
  <meta name="twitter:card" content="summary_large_image">
{datos_ld(p, l)}
  <link rel="icon" type="image/svg+xml" href="images/miudinos-favicon-2026.svg">
  <link rel="apple-touch-icon" href="images/miudinos-favicon-2026.png">
  <link rel="preload" href="fonts/fredoka-latin-500-600.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/andika-latin-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="miudinos.css?v={V}">{CONTO_CABEZA if p == 'conto' else ''}
</head>
'''


TITULO = ('A caixa que petou na porta de Miudiños', 'La caja que llamó a la puerta de Miudiños')
CONTO_CABEZA = f'''
  <link rel="stylesheet" href="conto.css?v={V}">
  <script src="conto.js?v={V}"></script>'''


def avisar(l):
    return wa(l('Ola! Avisádesme cando abra Miudiños?', '¡Hola! ¿Me avisáis cuando abra Miudiños?'))


def cabeceira(p, l):
    actual = {'aniversarios': 'actividades', 'obradoiros': 'actividades', 'campamentos': 'actividades'}.get(p, p)
    items = ''
    for q in ('inicio', 'espazo', 'actividades', 'tarifas', 'contacto'):
        marca = ' aria-current="page"' if q == p else ' aria-current="true"' if q == actual else ''
        items += f'\n      <a href="{l.url(q)}"{marca}>{NOME[q][l.i]}</a>'
    outra = FICH[p][1 - l.i]
    return f'''<body>
<header class="cabeceira">
  <div class="ancho">
    <a class="marca" href="{l.url('inicio')}" aria-label="Miudiños, {l('inicio', 'inicio')}"><img src="images/miudinos-logo-transparente.webp" alt="Miudiños · Espazo infantil" width="560" height="405"></a>
    <nav class="menu" id="menu" aria-label="{l('Navegación principal', 'Navegación principal')}">{items}
      <a href="{outra}" lang="{l('es', 'gl')}" hreflang="{l('es', 'gl')}">{l('Castellano', 'Galego')}</a>
    </nav>
    {boton(avisar(l), l('Avisádeme', 'Avisadme'))}
    <button class="abrir" type="button" aria-label="{l('Abrir o menú', 'Abrir el menú')}" aria-expanded="false" aria-controls="menu">
      <svg width="22" height="16" viewBox="0 0 22 16" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M2 2h18M2 8h18M2 14h18"/></svg>
    </button>
  </div>
</header>

<main>
'''


CHUVIA = '<div class="chuvia" aria-hidden="true"><i></i><i></i></div>'
def parar(l, chuvia=True):
    a, b = l(('Parar a chuvia', 'Que volva chover'), ('Parar la lluvia', 'Que vuelva a llover')) if chuvia else l(('Parar as animacións', 'Activar as animacións'), ('Parar las animaciones', 'Activar las animaciones'))
    return f'<button class="parar" type="button" data-parar="{a}" data-seguir="{b}">{a}</button>'


def portas(p, l):
    s = ''.join(f'''
      <a class="porta" href="{l.url(q)}" style="--c:{COR[q]}"><span class="vano" aria-hidden="true">{E.detras(q)}<span class="folla"></span></span><span class="nome">{NOME[q][l.i]}</span></a>''' for q in PORTAS[p])
    return f'''
  <section class="corredor" aria-labelledby="t-portas">
    <h2 class="ancho" id="t-portas">{l('Que porta abrimos?', '¿Qué puerta abrimos?')}</h2>
    <div class="portas ancho">{s}
    </div>
  </section>
</main>
'''


def pe(p, l):
    ligazons = ''.join(f'<a href="{l.url(q)}">{NOME[q][l.i]}</a>' for q in ('espazo', 'actividades', 'obradoiros', 'aniversarios', 'campamentos', 'tarifas', 'contacto', 'conto') if q != p)
    datos = '' if p == 'contacto' else f'''
  <div class="ancho datos">
    <div>
      <h2>{l('Estamos en Cee, ao&nbsp;lado de ABANCA', 'Estamos en Cee, al&nbsp;lado de ABANCA')}</h2>
      <p>{l('Avenida Fernando Blanco, 57. Aínda non abrimos, pero xa podes preguntarnos o que queiras.', 'Avenida Fernando Blanco, 57. Aún no hemos abierto, pero ya puedes preguntarnos lo que quieras.')}</p>
    </div>
    <div class="vias">
      {boton('https://wa.me/34665369101', icona('whatsapp') + 'Escribir por WhatsApp')}
      <a href="{INSTA}" target="_blank" rel="noopener">{icona('instagram')}Instagram, @miudinos.cee</a>
      <a href="mailto:contacto@xn--miudios-8za.gal">{icona('correo')}contacto@miudiños.gal</a>
      <a href="{MAPA}" target="_blank" rel="noopener">{icona('lugar')}{l('Como chegar', 'Cómo llegar')}</a>
    </div>
  </div>'''
    return f'''
<footer class="onde{'' if datos else ' breve'}">{datos}
  {E.pe_cidade()}
  <div class="pe">
    <div class="ancho">{ligazons}{'' if p in ('inicio', 'actividades', 'conto') else parar(l, False)}<span class="ano">© 2026 Miudiños</span></div>
  </div>
</footer>

<aside class="falar" aria-label="{l('Contacto rápido', 'Contacto rápido')}">
  <p>{l('Falamos?', '¿Hablamos?')}</p>
  <a class="instagram" href="{INSTA}" target="_blank" rel="noopener" aria-label="{l('Abrir o Instagram de Miudiños', 'Abrir el Instagram de Miudiños')}">{icona('instagram', 26)}</a>
  <a class="whatsapp" href="https://wa.me/34665369101" target="_blank" rel="noopener" aria-label="{l('Abrir o chat de Miudiños en WhatsApp', 'Abrir el chat de Miudiños en WhatsApp')}">{icona('whatsapp', 26)}</a>
</aside>

<script src="miudinos.js?v={V}"></script>
</body>
</html>
'''


def dudas(lista):
    return ''.join(f'<details class="duda"><summary>{q}</summary><p>{r}</p></details>' for q, r in lista)


def bolas(l, nome, desde, marcada=None):
    cores = ['#8fbdba', '#b3b87f', '#e77556', '#e9ae3a', '#cdb48d', '#8fbdba', '#e77556', '#e9ae3a', '#b3b87f']
    n = list(range(desde, 9))
    c = (len(n) - 1) / 2
    return '<div class="bolas">' + ''.join(
        f'<label style="--s:{round(((k - c) / c) ** 2 * 25 - 11)};--c:{cores[i]}"><input type="radio" name="{nome}" value="{i}"{" checked" if i == marcada else ""}><span>{i}</span></label>' for k, i in enumerate(n)) + '</div>'


# ---------- Páxinas ----------
def inicio(l):
    casa = CASA if l.i == 0 else re.sub(r'aria-label="[^"]*"', 'aria-label="La casa de Miudiños encendida por dentro: un tipi con unos pies que asoman, una niña que navega en una caja y una cometa en el temporal"', CASA, 1)
    caixa = CAIXA if l.i == 0 else CAIXA.replace('Cambiar a caixa', 'Cambiar la caja')
    dias = ''.join(f'<span class="dia" aria-hidden="true">{d}</span>' for d in l(('luns', 'martes', 'mércores', 'xoves', 'venres'), ('lunes', 'martes', 'miércoles', 'jueves', 'viernes')))
    return f'''  <section class="fora portada">
    <div class="ancho conto">
      <h1><span>{l('Fóra chove.', 'Fuera llueve.')}</span> <span class="quente">{l('Dentro, xogamos.', 'Dentro, jugamos.')}</span></h1>
      <p class="guia">{l('Miudiños é un espazo infantil en Cee para crianzas de 0&nbsp;a&nbsp;8&nbsp;anos. Aínda non abrimos: déixanos o teu aviso e escribímosche en canto teñamos data.', 'Miudiños es un espacio infantil en Cee para peques de 0&nbsp;a&nbsp;8&nbsp;años. Aún no hemos abierto: déjanos tu aviso y te escribimos en cuanto tengamos fecha.')}</p>
      <div class="accions">
        {boton(avisar(l), icona('whatsapp') + l('Avisádeme cando abrades', 'Avisadme cuando abráis'))}
        <a href="#idades">{l('Ver horarios e prezos', 'Ver horarios y precios')}</a>
      </div>
    </div>
    {CHUVIA}
    <div class="escenario">
      <div class="mar"></div>
      {CABO}
      {casa}
      <svg class="arco" viewBox="0 0 1440 100" preserveAspectRatio="none" aria-hidden="true"><path d="M-20 104Q720-84 1460 104v20H-20Z" fill="#fce6ad" stroke="#bfa67f" stroke-width="7" vector-effect="non-scaling-stroke"/></svg>
    </div>
    {parar(l)}
  </section>

  <section class="idades" id="idades" aria-labelledby="t-idades">
    <div class="ancho">
      <div class="pregunta">
        <h2 id="t-idades">{l('Cantos anos ten?', '¿Cuántos años tiene?')}</h2>
        <fieldset><legend class="oculto">{l('Idade da crianza', 'Edad del peque')}</legend>{bolas(l, 'idade', 0)}</fieldset>
      </div>
      <div class="semana">
        {dias}
        <article class="bloque bebeteca" data-de="0" data-a="3">
          <div>
            <h3>{l('Bebeteca en familia', 'Bebeteca en familia')}</h3>
            <p class="hora">{l('De luns a venres, de 10:00 a 13:00', 'De lunes a viernes, de 10:00 a 13:00')}</p>
            <p>{l('De 0 a 3 anos, sempre cunha persoa adulta', 'De 0 a 3 años, siempre con una persona adulta')}</p>
          </div>
          <div class="prezos"><p><strong>7 €</strong>{l('bebé e acompañante', 'bebé y acompañante')}</p></div>
        </article>
        <article class="bloque tardes" data-de="3" data-a="8">
          <div>
            <h3>{l('Tardes de xogo e obradoiros', 'Tardes de juego y talleres')}</h3>
            <p class="hora">{l('De luns a venres, de 16:30 a 20:00', 'De lunes a viernes, de 16:30 a 20:00')}</p>
            <p>{l('De 3 a 8 anos, materiais incluídos', 'De 3 a 8 años, materiales incluidos')}</p>
          </div>
          <div class="prezos"><p><strong>8 €</strong>{l('unha hora', 'una hora')}</p><p><strong>15 €</strong>{l('a tarde enteira', 'la tarde entera')}</p></div>
        </article>
        <p class="resposta" aria-live="polite">{l('Escolle a idade e dicímosche que opcións tedes.', 'Elige la edad y te decimos qué opciones tenéis.')}</p>
        <article class="bloque celebrar" data-de="0" data-a="8">
          <h3>{l('Aniversarios', 'Cumpleaños')}</h3>
          <p>{l('Os venres, de 0 a 8 anos. Orzamento á medida.', 'Los viernes, de 0 a 8 años. Presupuesto a medida.')}</p>
        </article>
      </div>
      <p class="nota">{l(f'Horarios e prezos orientativos para a apertura; aínda non hai reservas. Se pensades vir a miúdo, hai <a href="{l.url("tarifas")}#bonos">bonos de 5, 10 e 20 tardes</a>.', f'Horarios y precios orientativos para la apertura; aún no hay reservas. Si pensáis venir a menudo, hay <a href="{l.url("tarifas")}#bonos">bonos de 5, 10 y 20 tardes</a>.')}</p>
    </div>
  </section>

  <section class="caixa" aria-labelledby="t-caixa">
    <div class="ancho">
      {caixa}
      <div>
        <h2 id="t-caixa">{l('Cantas cousas pode ser unha caixa?', '¿Cuántas cosas puede ser una caja?')}</h2>
        <p class="que" aria-live="polite">{l('Unha caixa.', 'Una caja.')}</p>
        <div class="accions"><button class="boton outra" type="button">{l('E agora?', '¿Y ahora?')}</button></div>
        <p class="porque">{l('Unha caixa non trae instrucións. Por iso nos gusta deixar tempo para o xogo libre, tamén nas tardes de obradoiro.', 'Una caja no trae instrucciones. Por eso nos gusta dejar tiempo para el juego libre, también en las tardes de taller.')}</p>
        <p><a href="{l.url('espazo')}">{l('Así xogamos en Miudiños', 'Así jugamos en Miudiños')}</a></p>
        <p><a class="ao-conto" href="{l.url('conto')}">{K.mini()}{l('Ler o conto', 'Leer el cuento')}: {l(*TITULO)}</a></p>
      </div>
    </div>
  </section>
'''


def espazo(l):
    textos = l((
        ('Un conto máis', 'Os contos están ao seu alcance. Escollen un, buscan un coxín e xa temos plan.'),
        ('O tipi', 'Para agocharse, para estar tranquilos ou para que só se vexan os pés.'),
        ('Subir, baixar e volver subir', 'A rampla non se acaba nunca. Sempre hai unha vez máis.'),
        ('A cociña de xoguete', 'Hoxe hai sopa de follas. Mañá, o que pida a clientela.'),
        ('A mesa dos obradoiros', 'Unha idea que nace na mesa pode acabar nunha aventura pola sala enteira.'),
    ), (
        ('Un cuento más', 'Los cuentos están a su alcance. Eligen uno, buscan un cojín y ya tenemos plan.'),
        ('El tipi', 'Para esconderse, para estar tranquilos o para que solo se vean los pies.'),
        ('Subir, bajar y volver a subir', 'La rampa no se acaba nunca. Siempre hay una vez más.'),
        ('La cocinita', 'Hoy hay sopa de hojas. Mañana, lo que pida la clientela.'),
        ('La mesa de los talleres', 'Una idea que nace en la mesa puede acabar en una aventura por toda la sala.'),
    ))
    gaivota = l((
        'Estaba enriba dos contos. Xa voou a outro sitio.',
        'Estaba detrás do tipi. Xa voou a outro sitio.',
        'Quería baixar pola rampla. Xa voou a outro sitio.',
        'Viña pola sopa. Xa voou a outro sitio.',
        'Buscaba migallas debaixo da mesa. Xa voou a outro sitio.',
    ), (
        'Estaba encima de los cuentos. Ya ha volado a otro sitio.',
        'Estaba detrás del tipi. Ya ha volado a otro sitio.',
        'Quería bajar por la rampa. Ya ha volado a otro sitio.',
        'Venía a por la sopa. Ya ha volado a otro sitio.',
        'Buscaba migas debajo de la mesa. Ya ha volado a otro sitio.',
    ))
    onde = ((44, 136, 120, 66), (228, 334, 92, 62), (62, 162, 104, 62), (126, 138, 120, 66), (158, 330, 104, 68))
    pct = lambda x, y, w, h: f'left:{x / 4:.1f}%;top:{y / 4.32:.1f}%;width:{w / 4:.1f}%;height:{h / 4.32:.1f}%'
    ler = f'<p><a href="{l.url("conto")}">{l("Ler un agora", "Leer uno ahora")}: {l(*TITULO)}</a></p>'
    sala = ''.join(f'\n      <li><div class="cadro">{s}<button class="cazar" type="button" style="{pct(*o)}" data-di="{g}" aria-label="{l("Gaivota", "Gaviota")}" hidden></button></div><div class="lenda-recuncho"><h2>{a}</h2><p>{b}</p>{lig}</div></li>' for s, (a, b), g, o, lig in zip(E.recunchos(), textos, gaivota, onde, (ler, '', '', '', '')))
    xeito = l((
        ('Poder escoller', 'Os contos, as pezas e os xoguetes están ao seu alcance. Así poden decidir por onde comezar e onde gardar cada cousa ao rematar.'),
        ('Facer sitio aos demais', 'Se dúas crianzas queren o mesmo xoguete, paramos un intre. Escoitamos o que quere cada unha e axudámolas a xogar por quendas ou a inventar un xogo para as dúas.'),
        ('Estar preto', 'Ás veces abonda con suxeitar a base dunha torre. Outras, o que fai falta é sentar ao lado e ver como a levantan.'),
    ), (
        ('Poder elegir', 'Los cuentos, las piezas y los juguetes están a su alcance. Así pueden decidir por dónde empezar y dónde guardar cada cosa al terminar.'),
        ('Hacer sitio a los demás', 'Cuando dos peques quieren el mismo juguete, paramos un momento. Escuchamos, les ayudamos a turnarse o pensamos cómo jugar juntos.'),
        ('Estar cerca', 'A veces basta con sujetar la base de una torre. Otras, lo que hace falta es sentarse al lado y ver cómo la levantan.'),
    ))
    return f'''  <section class="sala paseo" id="galeria">
    <div class="ancho intro">
      <h1>{l('Unha casa á súa altura', 'Una casa a su altura')}</h1>
      <p class="guia">{l('Ás veces, o primeiro que apetece ao chegar é correr cara ao tipi. Outras, quedar un anaco mirando. En Miudiños hai tempo para as dúas cousas.', 'A veces, lo primero que apetece al llegar es correr hacia el tipi. Otras, quedarse un rato mirando. En Miudiños hay tiempo para las dos cosas.')}</p>
      <p class="busca" aria-live="polite">{l('Entrou unha gaivota fuxindo da chuvia. Atópala?', 'Ha entrado una gaviota huyendo de la lluvia. ¿La encuentras?')}</p>
    </div>
    <ul class="recorrido" tabindex="0" aria-label="{l('Percorrido debuxado pola sala; é orientativo, non un plano do local', 'Recorrido dibujado por la sala; es orientativo, no un plano del local')}">{sala}
    </ul>
  </section>

  <section class="xeito" id="metodo">
    <div class="ancho">
      <div>
        <h2>{l('O noso xeito de xogar', 'Nuestra manera de jugar')}</h2>
        <dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in xeito)}</dl>
      </div>
      {E.torre_entre_todos(l('Unha nena coloca a última peza dunha torre, outro peque agarda coa súa e unha persoa adulta suxeita a base', 'Una niña coloca la última pieza de una torre, otro peque espera con la suya y una persona adulta sujeta la base'))}
    </div>
  </section>

  <section class="fora primeira">
    {CHUVIA}
    <div class="ancho">
      {E.entrada(l('Unha persoa adulta e unha crianza con chuvasqueiro chegan da man á porta de Miudiños', 'Una persona adulta y un peque con chubasquero llegan de la mano a la puerta de Miudiños'))}
      <div class="texto">
        <h2>{l('A primeira vez en Miudiños', 'La primera vez en Miudiños')}</h2>
        <p>{l('Hai quen chega cunha pregunta e quen prefire entrar da man. Se nos contas que lle gusta á túa crianza, xa temos un fío do que tirar: quizais un conto de animais ou preparar unha sopa na cociña de xoguete.', 'Hay quien llega con una pregunta y quien prefiere entrar de la mano. Si nos cuentas qué le gusta a tu peque, ya tenemos un hilo del que tirar: quizá un cuento de animales o preparar una sopa en la cocinita.')}</p>
        <p>{l('O resto pode agardar á próxima visita.', 'El resto puede esperar a la próxima visita.')}</p>
        <div class="accions">{boton(wa(l('Ola! Á miña crianza gústalle ', '¡Hola! A mi peque le gusta ')), l('Contarvos que lle gusta', 'Contaros qué le gusta'))}</div>
      </div>
    </div>
  </section>
'''


def actividades(l):
    luva = l('De luns a venres', 'De lunes a viernes')
    andares = (
        ('#fce6ad', '#e77556', E.andar_bebeteca(), 'Bebeteca', f'{luva}, 10:00–13:00', l('De 0 a 3 anos', 'De 0 a 3 años'),
         l('Cada bebé vén cunha persoa maior de idade que queda durante toda a sesión. Unha tea, un cesto, unha peza que roda… Ás veces fai falta ben pouco para empezar a xogar xuntos.', 'Cada bebé viene con una persona mayor de edad que se queda durante toda la sesión. Una tela, una cesta, una pieza que rueda… A veces hace falta muy poco para empezar a jugar juntos.'),
         ('7 €', l('bebé e acompañante', 'bebé y acompañante')), l(('Xogo sensorial', 'Espazo para moverse'), ('Juego sensorial', 'Espacio para moverse')), None),
        ('#f7cdb8', '#3f7f83', E.andar_tardes(), l('Tardes en Miudiños', 'Tardes en Miudiños'), f'{luva}, 16:30–20:00', l('De 3 a 8 anos', 'De 3 a 8 años'),
         l('Unha tarde pode empezar cun pincel e acabar cunha vila de cartón. Combinamos xogo libre e obradoiros de arte e experimentación.', 'Una tarde puede empezar con un pincel y acabar con un pueblo de cartón. Combinamos juego libre y talleres de arte y experimentación.'),
         ('15 €', l('por crianza, a tarde completa', 'por peque, la tarde completa')), l(('Xogo libre e obradoiros', 'Materiais incluídos'), ('Juego libre y talleres', 'Materiales incluidos')), ('obradoiros', l('Así son os obradoiros', 'Así son los talleres'))),
        ('#dfe3c1', '#e77556', E.andar_hora(), l('Unha hora de xogo', 'Una hora de juego'), l('Entre as 16:30 e as 20:00', 'Entre las 16:30 y las 20:00'), l('De 3 a 8 anos', 'De 3 a 8 años'),
         l('Tamén podes vir só unha hora. Un intre para pintar, construír ou inventar historias na cociña de xoguete.', 'También puedes venir solo una hora. Un rato para pintar, construir o inventar historias en la cocinita.'),
         ('8 €', l('por crianza e hora', 'por peque y hora')), l(('Materiais incluídos',), ('Materiales incluidos',)), None),
        ('#cfe3df', '#e9ae3a', E.andar_aniversarios(), l('Aniversarios en Miudiños', 'Cumpleaños en Miudiños'), l('Os venres, horario por acordar', 'Los viernes, horario a convenir'), l('De 0 a 8 anos', 'De 0 a 8 años'),
         l('Que lle fai ilusión a quen cumpre anos? Cóntanos a súa idea, a data e cantos peques virían. Preparamos un orzamento para o grupo.', '¿Qué le hace ilusión a quien cumple años? Cuéntanos su idea, la fecha y cuántos peques vendrían. Preparamos un presupuesto para el grupo.'),
         None, (), ('aniversarios', l('Preparar un aniversario', 'Preparar un cumpleaños'))),
        ('#fce6ad', '#8fa56b', E.andar_campamentos(), 'Campamentos', l('Mañás de vacacións, 9:30–14:00', 'Mañanas de vacaciones, 9:30–14:00'), l('De 3 a 8 anos', 'De 3 a 8 años'),
         l('Proposta de mañás durante as vacacións. Pregunta polas datas, o programa e as prazas dispoñibles.', 'Propuesta de mañanas durante las vacaciones. Pregunta por las fechas, el programa y las plazas disponibles.'),
         None, l(('Cinco mañás laborables', 'Datas por confirmar'), ('Cinco mañanas laborables', 'Fechas por confirmar')), ('campamentos', l('Saber máis dos campamentos', 'Saber más de los campamentos'))),
    )
    s = ''
    for parede, punto, escena, nome, hora, idade, desc, prezo, inclue, lig in andares:
        s += f'''
      <article class="andar" style="--parede:{parede};--punto:{punto}">
        <div class="texto">
          <h2>{nome}</h2>
          <p class="hora">{hora}<br>{idade}</p>
          <p>{desc}</p>
          {f'<div class="prezos"><p><strong>{prezo[0]}</strong>{prezo[1]}</p></div>' if prezo else ''}
          {'<ul class="inclue">' + ''.join(f'<li>{x}</li>' for x in inclue) + '</ul>' if inclue else ''}
          {f'<p><a href="{l.url(lig[0])}">{lig[1]}</a></p>' if lig else ''}
        </div>
        {escena}
      </article>'''
    P, C = E.P, E.C
    tellado = E.R(966, 74, 58, 130, '#c65a3f') + E.R(956, 64, 78, 18, '#fbf0d6', 5) + E.G(994, 64, E.gaivota(), 1.05)
    tellado += P('M48 332V318L650 48l602 270v14Z', '#fbf0d6') + P('M68 332V322L650 62l582 260v10Z', '#fce6ad') + E.G(650, 172, E.xanela(74, 74, redonda=True))
    tellado += E.liña('M26 326 650 40l624 286', '#e77556', 44)
    return f'''  <section class="edificio">
    {CHUVIA}
    {E.rua()}
    <div class="casa-alta">
      {E.montacargas()}
      <svg class="tellado" viewBox="0 0 1300 332" aria-hidden="true">{tellado}</svg>
      <div class="faiado">
        <h1>{l('Que che apetece facer hoxe?', '¿Qué te apetece hacer hoy?')}</h1>
        <p class="guia">{l('Pola mañá, xogo en familia. Pola tarde, unha hora ou a tarde completa. Estes son os horarios que temos previstos para cando abramos.', 'Por la mañana, juego en familia. Por la tarde, una hora o la tarde completa. Estos son los horarios previstos para cuando abramos.')}</p>
      </div>
      <div class="andares">{s}
      </div>
      <div class="cemento"></div>
    </div>
    {parar(l)}
  </section>
'''


def tarifas(l):
    carteis = (
        ('#3f7f83', l('Bebeteca en familia', 'Bebeteca en familia'), '7 €', l('bebé e acompañante', 'bebé y acompañante'), l('Pola mañá, de 10:00 a 13:00<br>De 0 a 3 anos', 'Por la mañana, de 10:00 a 13:00<br>De 0 a 3 años')),
        ('#c8502f', l('Unha hora de xogo', 'Una hora de juego'), '8 €', l('por crianza', 'por peque'), l('Entre as 16:30 e as 20:00<br>De 3 a 8 anos', 'Entre las 16:30 y las 20:00<br>De 3 a 8 años')),
        ('#a86c0a', l('A tarde completa', 'La tarde completa'), '15 €', l('por crianza', 'por peque'), l('De 16:30 a 20:00, materiais incluídos<br>De 3 a 8 anos', 'De 16:30 a 20:00, materiales incluidos<br>De 3 a 8 años')),
    )
    c = ''.join(f'<article class="cartel" style="--c:{a}"><h2>{b}</h2><p class="prezo">{d}</p><p>{e}</p><p>{f}</p></article>' for a, b, d, e, f in carteis)
    bonos = ''
    for n, cor, gl, es in ((5, '#8fbdba', 'Para probar varias tardes de xogo.', 'Para probar varias tardes de juego.'), (10, '#e9ae3a', 'Para quen xa ten un recuncho favorito.', 'Para quien ya tiene un rincón favorito.'), (20, '#e77556', 'Para facer de Miudiños parte da rutina.', 'Para hacer de Miudiños parte de la rutina.')):
        pedir = wa(l(f'Ola, gustaríame consultar o bono de {n} tardes completas de xogo e obradoiros. Poderiades dicirme o prezo e as condicións?', f'Hola, me gustaría consultar el bono de {n} tardes completas de juego y talleres. ¿Podríais decirme el precio y las condiciones?'))
        bonos += f'''
        <article class="bono" style="--c:{cor}">
          <h3>{l(f'{n} tardes', f'{n} tardes')}</h3>
          <p>{l(gl, es)}</p>
          <div class="selos" aria-hidden="true">{''.join(f'<i style="--n:{k}"></i>' for k in range(n))}</div>
          <div class="pedir">{boton(pedir, l('Consultar prezo', 'Consultar precio') + f'<span class="oculto"> {l("do bono de", "del bono de")} {n} tardes</span>', 'boton segundo')}</div>
        </article>'''
    return f'''  <section class="tendina" id="tarifas">
    <div class="ancho">
      <div class="intro">
        <h1>{l('Canto custa vir?', '¿Cuánto cuesta venir?')}</h1>
        <p class="guia">{l('Na bebeteca pagades por bebé, coa súa persoa acompañante. Pola tarde, os prezos son por crianza.', 'En la bebeteca pagáis por bebé, con su acompañante. Por la tarde, los precios son por peque.')}</p>
      </div>
      <div class="posto">
        <div class="toldo" aria-hidden="true"></div>
        <div class="interior">
          <div class="carteis">{c}</div>
          <div class="lado"><a class="lousa" href="#bonos">{l('Bonos de 5, 10 e 20 tardes', 'Bonos de 5, 10 y 20 tardes')}</a>{E.tendeira()}</div>
        </div>
        <div class="mostrador">
          <p><strong>{l('Aniversarios', 'Cumpleaños')}</strong>{l(f'Orzamento segundo o grupo. <a href="{l.url("aniversarios")}">Preparar un aniversario</a>', f'Presupuesto según el grupo. <a href="{l.url("aniversarios")}">Preparar un cumpleaños</a>')}</p>
          <p><strong>Campamentos</strong>{l(f'O prezo vai con cada convocatoria. <a href="{l.url("campamentos")}">Ver os campamentos</a>', f'El precio va con cada convocatoria. <a href="{l.url("campamentos")}">Ver los campamentos</a>')}</p>
        </div>
      </div>
      <p class="nota">{l('Prezos orientativos para a apertura. Aínda non hai reservas.', 'Precios orientativos para la apertura. Las reservas aún no están abiertas.')}</p>
    </div>
  </section>

  <section class="bonos" id="bonos">
    <div class="ancho">
      <h2>{l('Bonos de tarde', 'Bonos de tarde')}</h2>
      <p class="guia">{l('Cada uso do bono inclúe unha tarde completa de xogo e obradoiros, de 16:30 a 20:00. Escolle cantas tardes che interesan e contámosche por WhatsApp canto custa o bono e como usalo.', 'Cada uso del bono incluye una tarde completa de juego y talleres, de 16:30 a 20:00. Elige cuántas tardes te interesan y te contamos por WhatsApp cuánto cuesta el bono y cómo usarlo.')}</p>
      <div class="tacos">{bonos}
      </div>
    </div>
  </section>
'''


def contacto(l):
    faq = l((
        ('Que opcións hai para cada idade?', 'De 0 a 3 anos, a bebeteca é un tempo de xogo en familia. De 3 a 8 anos hai tardes de xogo, obradoiros e campamentos. Aos 3 anos coinciden as dúas franxas. Os aniversarios son para peques de 0 a 8 anos. Se tes dúbidas, axudámosche a escoller.'),
        ('Podo quedar durante a sesión?', 'Na bebeteca, cada peque vén cunha persoa adulta que queda durante toda a sesión. Se queres acompañar a túa crianza nas primeiras tardes, fala connosco antes de vir para ver que opcións hai.'),
        ('Xa podo reservar?', 'Aínda non abrimos as reservas. Dinos que actividade che interesa e avisámoste cando poidas reservar. A consulta non garante praza.'),
        ('Como son os aniversarios?', f'Celebrámolos os venres para peques de 0 a 8 anos. Dinos que venres tes en mente e cantas crianzas virían. Con eses datos podemos falar do horario e preparar un orzamento. <a href="{l.url("aniversarios")}">Preparar un aniversario</a>.'),
        ('E se teño que cambiar de día ou cancelar?', 'Avísanos por WhatsApp canto antes. Revisamos contigo as condicións da actividade e, se queres cambiar de día, miramos que datas hai libres.'),
        ('Hai que levar merenda?', 'Pregúntanos antes de vir, porque depende da actividade. Se hai alerxias ou algunha necesidade específica, cóntanolo con antelación.'),
        ('Por que escolledes xoguetes sen pilas?', 'Gústanos que sexan os peques quen decidan que pasa despois. Unha peza de madeira pode ser un teléfono, un barco ou a última planta dunha torre. Por iso en Miudiños xogamos sen pantallas nin xoguetes con pilas.'),
    ), (
        ('¿Qué opciones hay para cada edad?', 'De 0 a 3 años, la bebeteca es un tiempo de juego en familia. De 3 a 8 años hay tardes de juego, talleres y campamentos. A los 3 años coinciden las dos franjas. Los cumpleaños son para peques de 0 a 8 años. Si tienes dudas, te ayudamos a elegir.'),
        ('¿Puedo quedarme durante la sesión?', 'En la bebeteca, cada peque viene con una persona adulta que se queda durante toda la sesión. Si quieres acompañar a tu peque las primeras tardes, habla con nosotros antes de venir para ver qué opciones hay.'),
        ('¿Ya puedo reservar?', 'Las reservas aún no están abiertas. Dinos qué actividad te interesa y te avisaremos cuando puedas reservar. La consulta no garantiza plaza.'),
        ('¿Cómo son los cumpleaños?', f'Los celebramos los viernes para peques de 0 a 8 años. Dinos qué viernes tienes en mente y cuántos peques vendrían. Con esos datos podemos hablar del horario y preparar un presupuesto. <a href="{l.url("aniversarios")}">Preparar un cumpleaños</a>.'),
        ('¿Y si tengo que cambiar de día o cancelar?', 'Avísanos por WhatsApp cuanto antes. Revisamos contigo las condiciones de la actividad y, si quieres cambiar de día, miramos qué fechas hay libres.'),
        ('¿Hay que llevar merienda?', 'Pregúntanos antes de venir, porque depende de la actividad. Si hay alergias o alguna necesidad específica, cuéntanoslo con antelación.'),
        ('¿Por qué elegís juguetes sin pilas?', 'Nos gusta que sean los peques quienes decidan qué pasa después. Una pieza de madera puede ser un teléfono, un barco o la última planta de una torre. Por eso en Miudiños jugamos sin pantallas ni juguetes con pilas.'),
    ))
    mataselos = '<svg class="mataselos" viewBox="0 0 120 80" aria-hidden="true"><g fill="none" stroke="#17323a" stroke-width="2.5"><circle cx="40" cy="40" r="34"/><circle cx="40" cy="40" r="22"/><path d="M76 24q8-7 16 0t16 0t16 0M78 38q8-7 16 0t16 0t16 0M76 52q8-7 16 0t16 0t16 0"/></g><text x="40" y="45" text-anchor="middle" font-family="Fredoka,sans-serif" font-weight="600" font-size="15" fill="#17323a">CEE</text></svg>'
    plano = '<svg viewBox="0 0 1200 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 318q150-40 330-14t420-12 450 4v110H0Z" fill="#8fbdba"/><path d="M60 352q12-10 24 0t24 0M420 366q12-10 24 0t24 0M820 344q12-10 24 0t24 0M1060 368q12-10 24 0t24 0" fill="none" stroke="#fffaec" stroke-width="4" stroke-linecap="round" opacity=".7"/><g stroke="#fffaec" stroke-linecap="round" fill="none"><path d="M-20 268Q300 214 600 236T1220 190" stroke-width="28"/><path d="M190-20Q220 120 300 236M452-20Q430 110 440 226M790-20Q770 100 740 232M1010-20Q1000 90 1040 208M-20 120Q400 96 800 90T1220 40" stroke-width="13"/></g><path d="M600 222c-42-54-62-84-62-114a62 62 0 0 1 124 0c0 30-20 60-62 114Z" fill="#e77556"/><path d="M568 112l32-30 32 30v30h-64Z" fill="#fffaec"/><path d="M591 142v-15a9 9 0 0 1 18 0v15Z" fill="#e9ae3a"/></svg>'
    return f'''  <section class="fora peirao" id="contacto">
    <div class="ancho">
      <div class="texto">
        <h1>{l('Estamos en Cee', 'Estamos en Cee')}</h1>
        <p class="guia">{l('Avenida Fernando Blanco, 57, ao lado de ABANCA. Aínda non abrimos: se queres que te avisemos en canto teñamos data, mándanos unha postal.', 'Avenida Fernando Blanco, 57, al lado de ABANCA. Aún no hemos abierto: si quieres que te avisemos en cuanto tengamos fecha, mándanos una postal.')}</p>
        <div class="vias">
          {boton('https://wa.me/34665369101', icona('whatsapp') + 'WhatsApp, 665 369 101')}
          <a href="{INSTA}" target="_blank" rel="noopener">{icona('instagram')}Instagram, @miudinos.cee</a>
          <a href="mailto:contacto@xn--miudios-8za.gal">{icona('correo')}contacto@miudiños.gal</a>
          <a href="{MAPA}" target="_blank" rel="noopener">{icona('lugar')}{l('Como chegar', 'Cómo llegar')}</a>
        </div>
      </div>
      <form class="postal" novalidate>
        <h2>{l('Que che gustaría saber?', '¿Qué te gustaría saber?')}</h2>
        <div class="mensaxe">
          <label for="postal-texto">{l('Mensaxe', 'Mensaje')}</label>
          <textarea id="postal-texto" name="mensaxe" required></textarea>
        </div>
        <div class="dereita">
          <div class="franqueo" aria-hidden="true">{mataselos}<div class="selo">{E.selo()}</div></div>
          <p class="enderezo"><span>Miudiños</span><span>Fernando Blanco, 57</span><span>Cee, A Coruña</span></p>
          <div>
            <label for="postal-nome">{l('Asinado', 'Firmado')}</label>
            <input id="postal-nome" name="nome" autocomplete="given-name" placeholder="{l('O teu nome', 'Tu nombre')}" required>
          </div>
        </div>
        <div class="accions">
          <button class="boton" type="submit">{icona('whatsapp')}Enviar por WhatsApp</button>
          <button class="boton segundo por-correo" type="button">{icona('correo')}Enviar por correo</button>
        </div>
        <p class="aviso" role="status">{l('Ábrese WhatsApp ou o correo coa mensaxe escrita: poderás revisala antes de enviala.', 'Se abre WhatsApp o el correo con el mensaje escrito: podrás revisarlo antes de enviarlo.')}</p>
      </form>
    </div>
    {E.porto(l('Rúa de Cee xunto ao mar: a casa de Miudiños entre edificios, unha nena que voa un papaventos e un faro', 'Calle de Cee junto al mar: la casa de Miudiños entre edificios, una niña que vuela una cometa y un faro'))}
  </section>

  <section class="filas" id="faq">
    <div class="ancho">
      <div class="fila" style="border-top:0;padding-top:0">
        <div>
          <h2>{l('Antes de vir', 'Antes de venir')}</h2>
          {E.botas()}
        </div>
        <div>{dudas(faq)}</div>
      </div>
      <div class="mapa" data-mapa="https://www.google.com/maps?q=42.9564872,-9.1886793&amp;hl={l.lang}&amp;z=17&amp;output=embed">{plano}<button class="boton" type="button">{l('Abrir o mapa', 'Abrir el mapa')}</button></div>
    </div>
  </section>
'''


def ficha(l, p, parede, h1, guia, xoguete, escena, feitos, filas, faq):
    debuxo = E.detalle(p)
    cor = ('#8fbdba', '#e9ae3a', '#e77556', '#b3b87f')
    f = ''.join(f'<li style="--b:{cor[k % 4]}">{x}</li>' for k, x in enumerate(feitos))
    r = ''.join(f'<div class="fila"><div><h2>{a}</h2>{debuxo if not faq and k == len(filas) - 1 else ""}</div><div>{"".join(f"<p>{x}</p>" for x in b)}</div></div>' for k, (a, b) in enumerate(filas))
    q = f'<div class="fila"><div><h2>{l("Preguntas frecuentes", "Preguntas frecuentes")}</h2>{debuxo}</div><div>{dudas(faq)}</div></div>' if faq else ''
    return f'''  <section class="sala" style="--parede:{parede}">
    <div class="ancho">
      <div class="texto">
        <p class="migas"><a href="{l.url('actividades')}">{NOME['actividades'][l.i]}</a></p>
        <h1>{h1}</h1>
        <p class="guia">{guia}</p>
        {xoguete}
      </div>
      {escena}
    </div>
  </section>

  <section class="filas">
    <div class="ancho">
      <ul class="feitos">{f}</ul>
      {r}{q}
    </div>
  </section>
'''


CORREO = '<a href="mailto:contacto@xn--miudios-8za.gal">contacto@miudiños.gal</a>'


def aniversarios(l):
    xoguete = f'''<fieldset class="xoguete"><legend>{l('Cantos anos fai?', '¿Cuántos años cumple?')}</legend>{bolas(l, 'cumpre', 1, 4)}</fieldset>
        <div class="accions"><a class="boton pedir-festa" href="{wa(l('Ola! Queremos celebrar un aniversario en Miudiños. Fai 4 anos.', '¡Hola! Queremos celebrar un cumpleaños en Miudiños. Cumple 4 años.'))}" target="_blank" rel="noopener">{l('Pedir orzamento', 'Pedir presupuesto')}</a><button class="boton segundo soprar" type="button">{l('Soprar as velas', 'Soplar las velas')}</button></div>'''
    return ficha(l, 'aniversarios', '#cfe3df', l('Aniversarios infantís en Cee', 'Cumpleaños infantiles en Cee'),
        l('Unha celebración ao seu xeito, para crianzas de 0 a 8 anos. Contádenos cantos seredes e que lle fai ilusión, e preparamos unha proposta para o grupo.', 'Una celebración a su manera, para peques de 0 a 8 años. Contadnos cuántos seréis y qué le hace ilusión, y preparamos una propuesta para el grupo.'),
        xoguete, E.festa(l('Mesa de aniversario cunha torta de velas acesas, globos e dúas crianzas con gorro de festa', 'Mesa de cumpleaños con una tarta de velas encendidas, globos y dos peques con gorro de fiesta')),
        l(('Os venres', 'De 0 a 8 anos', 'Horario por acordar', 'Orzamento segundo o grupo'), ('Los viernes', 'De 0 a 8 años', 'Horario a convenir', 'Presupuesto según el grupo')),
        l((
            ('Un aniversario pensado para o grupo', ('A proposta adáptase ás idades das crianzas e ao grupo que vén celebrar. Cóntanos cantos participarán e que vos gustaría facer: antes de confirmar explicaremos a proposta e o orzamento.', 'Non hai un paquete pechado nin un prezo único para todas as celebracións.')),
            ('Que días se poden celebrar?', ('Os aniversarios están previstos para os venres. O horario acórdase ao consultar a data. Aínda non abrimos, así que preguntar por un día non significa que a celebración estea reservada.',)),
            ('Como pedir un orzamento', (f'Escríbenos por WhatsApp ou a {CORREO} co día que tes en mente, o número de crianzas e as súas idades. Se hai algunha necesidade que debamos coñecer, coméntanola tamén.',)),
        ), (
            ('Un cumpleaños pensado para el grupo', ('La propuesta se adapta a las edades de los niños y al grupo que viene a celebrar. Cuéntanos cuántos participarán y qué os gustaría hacer: antes de confirmar explicaremos la propuesta y el presupuesto.', 'No hay un paquete cerrado ni un precio único para todas las celebraciones.')),
            ('¿Qué días se pueden celebrar?', ('Los cumpleaños están previstos para los viernes. El horario se acuerda al consultar la fecha. Aún no hemos abierto, así que preguntar por un día no significa que la celebración esté reservada.',)),
            ('Cómo pedir un presupuesto', (f'Escríbenos por WhatsApp o a {CORREO} con el día que tienes en mente, el número de niños y sus edades. Si hay alguna necesidad que debamos conocer, coméntanosla también.',)),
        )),
        l((
            ('Para que idades son os aniversarios?', 'A proposta está dirixida a crianzas de 0 a 8 anos.'),
            ('Canto custa celebrar un aniversario?', 'O prezo depende do grupo e da proposta. Pide un orzamento personalizado; non hai pagamento nesta web.'),
            ('A consulta confirma a reserva?', 'Non. Hai que acordar a data, a dispoñibilidade, o horario e o orzamento directamente connosco.'),
        ), (
            ('¿Para qué edades son los cumpleaños?', 'La propuesta está dirigida a niños y niñas de 0 a 8 años.'),
            ('¿Cuánto cuesta celebrar un cumpleaños?', 'El precio depende del grupo y de la propuesta. Pide un presupuesto personalizado; no hay pago en esta web.'),
            ('¿La consulta confirma la reserva?', 'No. Hay que acordar la fecha, la disponibilidad, el horario y el presupuesto directamente con nosotros.'),
        )))


def obradoiros(l):
    xoguete = f'''<div class="xoguete"><p class="lenda pintadas" aria-live="polite">{l('Unha vila de cartón, sen estrear.', 'Un pueblo de cartón, sin estrenar.')}</p></div>
        <div class="accions" style="margin-top:0"><button class="boton brocha" type="button">{l('Pintar unha casa', 'Pintar una casa')}</button><a href="{wa(l('Ola! Quero información sobre os obradoiros e as tardes de xogo.', '¡Hola! Quiero información sobre los talleres y las tardes de juego.'))}" target="_blank" rel="noopener">{l('Preguntar por unha praza', 'Preguntar por una plaza')}</a></div>'''
    return ficha(l, 'obradoiros', '#f7cdb8', l('Obradoiros infantís e tardes de xogo en Cee', 'Talleres infantiles y tardes de juego en Cee'),
        l('Unha tarde pode empezar cun pincel e acabar cunha vila de cartón. Xogo libre e obradoiros de arte e experimentación para nenos e nenas de 3 a 8 anos.', 'Una tarde puede empezar con un pincel y acabar con un pueblo de cartón. Juego libre y talleres de arte y experimentación para niños y niñas de 3 a 8 años.'),
        xoguete, E.vila(l('Dúas nenas pintan unha vila de casas de cartón sobre unha mesa longa', 'Dos niñas pintan un pueblo de casas de cartón sobre una mesa larga')),
        l(('De luns a venres, de 16:30 a 20:00', 'De 3 a 8 anos', '8 € unha hora, 15 € a tarde', 'Materiais incluídos'), ('De lunes a viernes, de 16:30 a 20:00', 'De 3 a 8 años', '8 € una hora, 15 € la tarde', 'Materiales incluidos')),
        l((
            ('Xogo libre, arte e experimentación', ('As tardes combinan tempo de xogo libre con propostas para explorar e crear. A proposta concreta pode cambiar cada semana: pregunta que obradoiro está previsto para a data que che interesa.',)),
            ('Tarde completa ou unha hora solta', (f'O horario previsto é de 16:30 a 20:00. Podedes vir a tarde completa ou unha hora solta dentro dese horario. Se vides a miúdo, hai <a href="{l.url("tarifas")}#bonos">bonos de tarde</a>.',)),
            ('E se é máis pequeno?', (f'Se buscas unha ludoteca en Cee para un bebé, a proposta é distinta: de 0 a 3 anos, a <a href="{l.url("actividades")}">bebeteca</a> polas mañás, sempre cunha persoa adulta.',)),
        ), (
            ('Juego libre, arte y experimentación', ('Las tardes combinan tiempo de juego libre con propuestas para explorar y crear. La propuesta concreta puede cambiar cada semana: pregunta qué taller está previsto para la fecha que te interesa.',)),
            ('Tarde completa o una hora suelta', (f'El horario previsto es de 16:30 a 20:00. Podéis venir la tarde completa o una hora suelta dentro de ese horario. Si venís a menudo, hay <a href="{l.url("tarifas")}#bonos">bonos de tarde</a>.',)),
            ('¿Y si es más pequeño?', (f'Si buscas una ludoteca en Cee para un bebé, la propuesta es distinta: de 0 a 3 años, la <a href="{l.url("actividades")}">bebeteca</a> por las mañanas, siempre con una persona adulta.',)),
        )),
        l((
            ('Hai que contratar a tarde completa?', 'Non. Tamén podes consultar unha hora solta entre as 16:30 e as 20:00.'),
            ('Que obradoiro haberá cada día?', 'Consulta a proposta da semana por WhatsApp. Non publicamos aquí un programa fixo.'),
            ('Como consultar unha praza?', 'Indica o día, a idade da crianza e se prefires unha tarde completa ou unha hora. Aínda non abrimos; a consulta non confirma unha reserva.'),
        ), (
            ('¿Hay que contratar la tarde completa?', 'No. También puedes consultar una hora suelta entre las 16:30 y las 20:00.'),
            ('¿Qué taller habrá cada día?', 'Consulta la propuesta de la semana por WhatsApp. No publicamos aquí un programa fijo.'),
            ('¿Cómo consultar una plaza?', 'Indica el día, la edad del niño y si prefieres una tarde completa o una hora. Aún no hemos abierto; la consulta no confirma una reserva.'),
        )))


def campamentos(l):
    xoguete = f'''<div class="accions">{boton(wa(l('Ola! Quero información sobre os campamentos infantís.', '¡Hola! Quiero información sobre los campamentos infantiles.')), l('Preguntar polas datas', 'Preguntar por las fechas'))}<button class="boton segundo interruptor" type="button" aria-pressed="false">{l('Apagar a luz', 'Apagar la luz')}</button></div>'''
    return ficha(l, 'campamentos', '#fce6ad', l('Campamentos infantís en Cee', 'Campamentos infantiles en Cee'),
        l('Nas vacacións, as mañás son para explorar. Campamentos para nenos e nenas de 3 a 8 anos, adaptados ás idades do grupo.', 'En vacaciones, las mañanas son para explorar. Campamentos para niños y niñas de 3 a 8 años, adaptados a las edades del grupo.'),
        xoguete, E.acampada(l('Dúas crianzas cunha lanterna dentro dunha cabana feita con mantas e cadeiras', 'Dos peques con una linterna dentro de una cabaña hecha con mantas y sillas')),
        l(('Cinco mañás laborables', 'Horario proposto: 9:30–14:00', 'De 3 a 8 anos', 'Datas por confirmar'), ('Cinco mañanas laborables', 'Horario propuesto: 9:30–14:00', 'De 3 a 8 años', 'Fechas por confirmar')),
        l((
            ('Xogo e actividades segundo a idade', ('Damos espazo ao xogo libre e aos obradoiros, con materiais ao alcance das crianzas e acompañamento respectuoso. Pregúntanos que actividades inclúe cada campamento e como se organiza o grupo.',)),
            ('Datas, horarios e prezos', ('Confírmanse en cada convocatoria. Escríbenos para coñecer a proposta vixente e que inclúe: nesta páxina non anunciamos datas nin tarifas sen confirmar.',)),
            ('Como consultar unha praza', (f'Escríbenos por WhatsApp ou a {CORREO}. Indica o período que che interesa, cantas crianzas participarían e as súas idades. Informarémoste da dispoñibilidade, das condicións e dos pasos para confirmar.', 'A consulta non confirma automaticamente unha reserva, e non hai pagamentos nesta web.')),
        ), (
            ('Juego y actividades según la edad', ('Damos espacio al juego libre y a los talleres, con materiales al alcance de los niños y acompañamiento respetuoso. Pregúntanos qué actividades incluye cada campamento y cómo se organiza el grupo.',)),
            ('Fechas, horarios y precios', ('Se confirman en cada convocatoria. Escríbenos para conocer la propuesta vigente y qué incluye: en esta página no anunciamos fechas ni tarifas sin confirmar.',)),
            ('Cómo consultar una plaza', (f'Escríbenos por WhatsApp o a {CORREO}. Indica el período que te interesa, cuántos niños participarían y sus edades. Te informaremos de la disponibilidad, las condiciones y los pasos para confirmar.', 'La consulta no confirma automáticamente una reserva, y no hay pagos en esta web.')),
        )), ())


CONTO = (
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


def conto(l):
    frecha = lambda d: f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
    s = ''
    for k, (nome, pasos, alt, texto, xesto, despois) in enumerate(CONTO):
        lam = K.l2(l(*alt), l('achís!', '¡achís!')) if k == 2 else getattr(K, f'l{k}')(l(*alt))
        feitos = ''.join(f' p{n}' for n in range(1, pasos + 1))
        extra = ' v0 v1 v2 v3 xuntas bico' if nome == 'faro' else ''
        abre = f"""
      <article class="paxina c-{nome} feito{feitos}{extra}" data-paxina="{nome}"{f' data-pasos="{pasos}"' if pasos else ''} aria-label="{l(f'Páxina {k + 1} de {len(CONTO)}', f'Página {k + 1} de {len(CONTO)}')}">
        <div class="lamina">{lam}</div>"""
        if nome == 'cuberta':
            a, b, c = l(('A caixa', 'que <b>petou</b>', 'na porta'), ('La caja', 'que <b>llamó</b>', 'a la puerta'))
            s += abre + f"""
        <div class="rotulo">
          <h1 id="t-conto"><span>{a}</span> <span>{b}</span> <span>{c}</span> <span class="placa">de Miudiños</span></h1>
          <p>{l('Un conto para ler xuntos. Os ruídos facédelos vós.', 'Un cuento para leer juntos. Los ruidos los hacéis vosotros.')}</p>
          <button class="boton comezar" type="button" hidden>{l('Abrir o conto', 'Abrir el cuento')}</button>
        </div>
      </article>"""
            continue
        ruido = f' data-ruido="{l(*RUIDOS[nome])}"' if nome in RUIDOS else ''
        le = f'<p class="le"{ruido}{" tabindex=" + chr(34) + "-1" + chr(34) if nome == "fin" else ""}>{l(*texto)}</p>'
        if nome == 'fin':
            resto = f"""<p class="apagar">{l(*despois)}</p>
            <button class="boton segundo outra-vez" type="button" hidden>{l('Ler outra vez', 'Leer otra vez')}</button>"""
        else:
            resto = f"""<button class="boton facer" type="button" hidden>{l(*xesto)}</button>
            <p class="logo" tabindex="-1">{l(*despois)}</p>"""
        lista = ('\n          <div class="achado"><span class="conta" aria-hidden="true">' + '<i></i>' * len(ATOPADOS) + '</span><ul class="atopados">' + ''.join(f'<li>{l(*t)}</li>' for t in ATOPADOS) + '</ul></div>') if nome == 'faro' else ''
        abre_d, pecha_d = (f'\n          <div class="dereita-f">{lista}', '\n          </div>') if lista else ('', '')
        s += abre + f"""
        <div class="franxa">
          {le}{abre_d}
          <div class="xesto">
            {resto}
          </div>{pecha_d}
        </div>
      </article>"""
    return f"""  <section class="libro" aria-labelledby="t-conto">
    <div class="paxinas" aria-live="polite">{s}
    </div>
    <nav class="pasar" aria-label="{l('Páxinas do conto', 'Páginas del cuento')}">
      <button class="boton segundo adiante" type="button"><span>{l('Seguinte', 'Siguiente')}</span>{frecha('M5 12h14M13 5l7 7-7 7')}</button>
      <div class="puntos"><span class="oculto" data-texto="{l('Páxina # de', 'Página # de')} {len(CONTO)}"></span>{'<i></i>' * len(CONTO)}{K.marcador()}</div>
      <button class="boton segundo atras" type="button">{frecha('M19 12H5M11 5l-7 7 7 7')}<span>Anterior</span></button>
    </nav>
  </section>

  <section class="nota-conto">
    <div class="ancho">
      <p>{l('Para ler no colo ou no chan. Non fai falta tocar todo: tamén podedes pasar as páxinas e contalo ao voso xeito.', 'Para leer en el regazo o en el suelo. No hace falta tocarlo todo: también podéis pasar las páginas y contarlo a vuestra manera.')}</p>
      {parar(l, False)}
    </div>
  </section>
"""


if __name__ == '__main__':
    fns = dict(inicio=inicio, espazo=espazo, actividades=actividades, tarifas=tarifas, contacto=contacto, aniversarios=aniversarios, obradoiros=obradoiros, campamentos=campamentos, conto=conto)
    for p, fn in fns.items():
        for i in (0, 1):
            l = L(i)
            html = cabeza(p, l) + cabeceira(p, l) + fn(l) + portas(p, l) + pe(p, l)
            html = re.sub(r'\n\s*\n\s*\n', '\n\n', re.sub(r'[ \t]+\n', '\n', html))
            html = re.sub(r'(?<=\d)–(?=\d)', '\u2060–\u2060', html)
            (REPO / FICH[p][i]).write_text(html)
            print(f'{FICH[p][i]:38}{len(html.encode()) // 1024:4} KB')
    urls = ''.join(f'  <url><loc>{BASE}{"" if f == "index.html" else f}</loc></url>\n' for par in FICH.values() for f in par)
    (REPO / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
