"""Corta cada lectura en frases: voz/<conto>-<lingua>/<páxina><parte>.mp3. Silencio limpo nos bordos, volume parello e un 5 % máis amodo."""
import json, subprocess, os, sys, shutil, numpy as np
F = json.load(open('frases.json')); SR = 44100
# versión escollida de cada lectura e frases que se collen da outra
ESC = {'conto-gl': (2, {'4b': 1}), 'conto-es': (2, {'4b': 1}), 'conto2-gl': (2, {}), 'conto2-es': (2, {}), 'conto3-gl': (1, {}), 'conto3-es': (1, {}), 'conto4-gl': (2, {}), 'conto4-es': (2, {}), 'conto5-gl': (1, {}), 'conto5-es': (1, {}), **{f'conto{n}-{l}': (1, {}) for n in (6, 9, 10, 11, 12, 14, 15) for l in ('gl', 'es')}}
# segundo onde empeza unha frase, cando leva diante un ruído que o recoñecedor non oe
CORTES = {'conto6-es': {'3b': 24.25, '6b': 47.7, '7b': 54.1}, 'conto6-gl': {'3b': 21.04, '6b': 43.6, '7b': 49.77}, 'conto9-es': {'8b': 52.84}, 'conto9-gl': {'8b': 64.9},
    'conto10-es': {'8b': 51.48}, 'conto10-gl': {'8b': 55.1}, 'conto15-es': {'4b': 33.3, '5a': 36.87}, 'conto15-gl': {'4b': 32.9, '5a': 37.},
    'conto11-es': {'1b': 7.95, '2b': 19.45, '3b': 27.4, '4b': 37.93, '5b': 46., '6b': 53.5, '9a': 75.2, '9b': 78.36},
    'conto11-gl': {'1b': 6.1, '2b': 16.2, '3b': 22.53, '4b': 31.77, '5b': 38.7, '6b': 44.95, '9a': 63.98, '9b': 66.76},
    'conto12-gl': {'6b': 40.16, '9a': 56.92}}
le = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def env(x, w=.02): n = int(SR * .005); k = int(SR * w); return np.sqrt(np.convolve(x ** 2, np.ones(k) / k, 'same'))[::n], n
def anacos(k, v):
    x = le(f'bruto/{k}-{v}.mp3'); e, n = env(x); db = 20 * np.log10(e + 1e-7); lim = np.percentile(db, 95) - 36; mudo = db < lim; L = json.load(open(f'bruto/{k}-{v}.json'))['frases']; cortes = [0.]
    for a, b in zip(L, L[1:]):
        if b[0] in CORTES.get(k, {}): cortes.append(CORTES[k][b[0]]); continue
        # o silencio máis longo arredor do comezo da frase seguinte
        # se empeza cun brrrum, o recoñecedor oe tarde a palabra: búscase máis atrás
        for atras in (.75, 1.9):
            i0, i1 = int((b[1] - atras) * SR / n), int((b[1] + .85) * SR / n); mellor = (0, i0); i = max(0, i0)
            while i < min(i1, len(mudo)):
                if mudo[i]:
                    j = i
                    while j < len(mudo) and mudo[j]: j += 1
                    h = i
                    while h > 0 and mudo[h - 1]: h -= 1
                    mellor = max(mellor, (j - h, h)); i = j
                i += 1
            if mellor[0] * n / SR > .15: break
        cortes.append((mellor[1] + mellor[0] / 2) * n / SR); assert mellor[0] * n / SR > .1, (k, v, a[0], b[0], mellor[0] * n / SR)
    cortes.append(len(x) / SR); fora = {}
    for (c, *_), t0, t1 in zip(L, cortes, cortes[1:]):
        y = x[int(t0 * SR):int(t1 * SR)]; e, n = env(y); fala = np.where(20 * np.log10(e + 1e-7) > lim - 4)[0]; a, b = max(0, fala[0] * n - int(.05 * SR)), min(len(y), fala[-1] * n + int(.2 * SR)); fora[c] = y[a:b].copy()
    return fora
rms = lambda y: 20 * np.log10(np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)) + 1e-9)
shutil.rmtree('voz', ignore_errors=True); tot = 0
for k, (v, outras) in ESC.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    A = anacos(k, v); [A.__setitem__(c, anacos(k, w)[c]) for c, w in outras.items()]; assert [c for c, _ in F[k]] == list(A), k; os.makedirs(f'voz/{k}'); med = np.median([rms(y) for y in A.values()]); dur = {}
    for c, y in A.items():
        g = (-19 - med) + (med - rms(y)) * .55; y = y * 10 ** (g / 20); p = np.abs(y).max(); y = y * min(1, .84 / p); m = int(.012 * SR); y[:m] *= np.linspace(0, 1, m); m = int(.09 * SR); y[-m:] *= np.linspace(1, 0, m)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'atempo=0.95', '-c:a', 'libmp3lame', '-q:a', '5', '-map_metadata', '-1', f'voz/{k}/{c}.mp3'], input=y.astype(np.float32).tobytes(), check=True); dur[c] = round(len(y) / SR / .95, 1)
    t = sum(os.path.getsize(f'voz/{k}/{f}') for f in os.listdir(f'voz/{k}')); tot += t; print(k, len(A), 'frases', round(sum(dur.values())), 's', t // 1024, 'KB', dur)
print('total', tot // 1024, 'KB')
