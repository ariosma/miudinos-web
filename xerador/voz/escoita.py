"""Escoita unha gravación e di que leu en cada frase, onde empeza e onde remata. escoita.py <clave> <mp3>..."""
import sys, json, re, unicodedata, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
F = json.load(open('frases.json')); clave = sys.argv[1]; L = F[clave]; lang = clave[-2:]
norm = lambda s: re.sub(r'[^a-z0-9ñ]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '~')) if not unicodedata.combining(c)).replace('~', 'ñ'))
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
for f in sys.argv[2:]:
    pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    seg, _ = M.transcribe(pcm, language=lang, word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt=' '.join(t for _, t in L)[:220]); W = [(w.word.strip(), w.start, w.end) for s in seg for w in s.words if norm(w.word)]
    E = [(i, w) for i, (_, t) in enumerate(L) for w in t.split() if norm(w)]; a, b = [norm(w) for _, w in E], [norm(w) for w, _, _ in W]; par = {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1): par.update({i1 + k: j1 + k for k in range(i2 - i1)})
        elif op == 'replace': par.update({i1 + k: j1 + min(k * (j2 - j1) // (i2 - i1), j2 - j1 - 1) for k in range(i2 - i1)})
    res, mal = [], []
    for i, (cod, t) in enumerate(L):
        idx = [k for k, (q, _) in enumerate(E) if q == i]; js = [par[k] for k in idx if k in par]; ben = sum(1 for k in idx if k in par and (a[k] == b[par[k]] or difflib.SequenceMatcher(None, a[k], b[par[k]]).ratio() > .7))
        ouv = ' '.join(W[j][0] for j in range(min(js), max(js) + 1)) if js else ''; res.append((cod, W[min(js)][1] if js else None, W[max(js)][2] if js else None, ben, len(idx), ouv))
        if ben < len(idx): mal.append(f'   {cod} {ben}/{len(idx)}: «{t}» → oído «{ouv}»')
    json.dump({'dur': len(pcm) / 16000, 'frases': res, 'pal': W}, open(f.replace('.mp3', '.json'), 'w'), ensure_ascii=False); tot = sum(r[3] for r in res); n = sum(r[4] for r in res)
    pausas = [round(res[i + 1][1] - res[i][2], 2) for i in range(len(res) - 1) if res[i][2] and res[i + 1][1]]; print(f'{f}: {len(pcm) / 16000:.1f} s | palabras ben {tot}/{n} | oídas {len(W)} | pausas entre frases mín {min(pausas)} media {np.mean(pausas):.2f}'); print('\n'.join(mal))
