"""As frases de cada conto, na orde en que se len, sacadas das páxinas xa xeradas. frases.py <raíz da web> -> frases.json"""
import re, html, json, sys, os
raiz = sys.argv[1]; fora = {}
lim = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
for conto in ('conto', 'conto2', 'conto3', 'conto4', 'conto5'):
    for lang, f in (('gl', f'{conto}.html'), ('es', f'{conto}-es.html')):
        if not os.path.exists(f'{raiz}/{f}'): continue
        h = open(f'{raiz}/{f}').read(); L = [('0a', lim(re.search(r'<title>(.*?) \|', h).group(1)))]
        for i, m in enumerate(re.finditer(r'<article class="paxina[^"]*"[^>]*data-paxina="([^"]+)"[^>]*>(.*?)</article>', h, flags=re.S)):
            if i == 0: continue
            b = re.sub(r'<svg.*?</svg>', '', m.group(2), flags=re.S); L += [(f'{i}a', lim(x)) for x in re.findall(r'<p class="le"[^>]*>(.*?)</p>', b, flags=re.S)]
            u = re.search(r'<ul class="atopados"[^>]*>(.*?)</ul>', b, flags=re.S); L += [(f'{i}c{k + 1}', lim(x)) for k, x in enumerate(re.findall(r'<li[^>]*>(.*?)</li>', u.group(1), flags=re.S))] if u else []
            L += [(f'{i}b', lim(x)) for x in re.findall(r'<p class="logo"[^>]*>(.*?)</p>', b, flags=re.S)]
        fora[f'{conto}-{lang}'] = L; print(f'{conto}-{lang}', len(L), 'frases', sum(len(t) for _, t in L), 'caracteres')
json.dump(fora, open('frases.json', 'w'), ensure_ascii=False, indent=1)
