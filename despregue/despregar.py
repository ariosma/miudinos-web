#!/usr/bin/env python3
"""Despregue de miudiños.gal en Dinahosting por FTPS.

  probar     Le o servidor e amosa o plan. Non escribe nada.
  despregar  Copia de seguridade completa do servidor, subida sen borrar nada e verificación.
  volver     Desfai un despregue a partir da súa copia de seguridade.

Servidor, usuario e contrasinal lense de DINAHOSTING_HOST, DINAHOSTING_USER e DINAHOSTING_PASSWORD.
Se falta o contrasinal, pídese por teclado. Nunca se garda nin se amosa.
"""
import argparse
import getpass
import hashlib
import io
import json
import os
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from ftplib import FTP, FTP_TLS, all_errors, error_perm, error_temp
from pathlib import Path

HOST = os.environ.get('DINAHOSTING_HOST', '')
USER = os.environ.get('DINAHOSTING_USER', '')
SITE = 'https://www.xn--miudios-8za.gal/'
REPO = Path(__file__).resolve().parent.parent
BASE = 'produccion-dinahosting-anterior-2026-12-29'
FORA_DA_WEB = ('tests/', 'xerador/', 'despregue/', '.git')
COPIAS = Path(os.environ.get('MIUDINOS_COPIAS') or Path.home() / 'Backups' / 'miudinos-dinahosting')
PROTEGIDOS = ('.htaccess', '.well-known', 'cgi-bin', 'js/site.js', 'js/site-es.js', 'nadal', 'index-anterior-2026-09-26.html')
ORDE = {'.woff2': 0, '.txt': 0, '.webp': 1, '.jpg': 1, '.css': 2, '.js': 3, '.html': 4, '.xml': 5}
UA = {'User-Agent': 'Mozilla/5.0 (despregue Miudinos)', 'Cache-Control': 'no-cache'}


def sha(datos):
    return hashlib.sha256(datos).hexdigest()


def aviso(texto):
    print(texto, flush=True)


def parar(texto):
    sys.exit(f'\nPARADO: {texto}')


def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args])


def preparar_paquete(base):
    """Ficheiros cambiados desde a versión de produción, tal e como están en GitHub."""
    git('fetch', 'origin', '--quiet')
    if git('status', '--porcelain').strip():
        parar('o repositorio ten cambios sen commit; despregar só o que está en GitHub')
    cabeza = git('rev-parse', 'HEAD').decode().strip()
    if cabeza != git('rev-parse', 'origin/main').decode().strip():
        parar('HEAD non coincide con origin/main; fai push antes de despregar')
    nomes = git('diff', '--name-only', '--diff-filter=AM', base, 'HEAD').decode().split('\n')
    paquete = {n: git('show', f'HEAD:{n}') for n in nomes if n and not n.startswith(FORA_DA_WEB)}
    for n in paquete:
        if n == '.htaccess' or n.startswith(PROTEGIDOS[1:]) or n in PROTEGIDOS:
            parar(f'o paquete tocaría un ficheiro protexido: {n}')
    return cabeza, dict(sorted(paquete.items(), key=lambda kv: (ORDE.get(Path(kv[0]).suffix, 9), kv[0])))


def http(url, site_cache=True):
    sep = '&' if '?' in url else '?'
    req = urllib.request.Request(url + (f'{sep}x={time.time_ns()}' if site_cache else ''), headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def conectar(a):
    clave = os.environ.get('DINAHOSTING_PASSWORD') or getpass.getpass(f'Contrasinal FTP de {a.user}: ')
    if a.sen_tls:
        f = FTP(timeout=60)
        f.connect(a.host, a.port)
    else:
        f = FTP_TLS(context=ssl.create_default_context(), timeout=60)
        f.connect(a.host, a.port)
        f.auth()
    try:
        f.login(a.user, clave)
    except error_perm as e:
        parar(f'o servidor rexeitou o acceso: {e}')
    if not a.sen_tls:
        f.prot_p()
    f.set_pasv(True)
    f.voidcmd('TYPE I')
    aviso(f'Conectado a {a.host} como {a.user} ({"FTP sen cifrar, só proba" if a.sen_tls else "FTPS"}).')
    return f


def listar(f, ruta):
    saida = {}
    try:
        for nome, fact in f.mlsd(ruta, facts=['type', 'size']):
            tipo = fact.get('type', '')
            if tipo in ('cdir', 'pdir') or nome in ('.', '..'):
                continue
            saida[nome] = ('dir' if tipo == 'dir' else 'file' if tipo == 'file' else 'otro', int(fact.get('size') or -1))
        return saida
    except (error_perm, error_temp):
        pass
    linhas = []
    f.cwd(ruta)
    try:
        f.retrlines('LIST -a', linhas.append)
    except error_perm:
        linhas.clear()
        f.retrlines('LIST', linhas.append)
    for linha in linhas:
        p = linha.split(None, 8)
        if len(p) < 9 or p[8] in ('.', '..'):
            continue
        nome = p[8].split(' -> ')[0]
        saida[nome] = ('dir' if p[0][0] == 'd' else 'file' if p[0][0] == '-' else 'otro', int(p[4]) if p[4].isdigit() else -1)
    return saida


def baixar(f, remoto):
    buf = io.BytesIO()
    f.retrbinary(f'RETR {remoto}', buf.write)
    return buf.getvalue()


def achar_raiz(f):
    """Atopa a carpeta que o servidor web publica: a que ten o mesmo robots.txt e index.html que a web en vivo."""
    vivo = {n: http(SITE + n)[1] for n in ('robots.txt', 'index.html')}
    candidatas = ['/', '/public_html', '/www', '/web', '/httpdocs', '/htdocs', '/html']
    for c in list(candidatas):
        try:
            for nome, (tipo, _) in listar(f, c).items():
                if tipo == 'dir' and nome not in ('.', '..'):
                    candidatas.append(posix(c, nome))
        except all_errors:
            pass
    for c in dict.fromkeys(candidatas):
        try:
            dentro = listar(f, c)
            if all(n in dentro for n in vivo) and all(sha(baixar(f, posix(c, n))) == sha(vivo[n]) for n in vivo):
                return c
        except all_errors:
            continue
    parar('non atopo a carpeta web (ningunha ten o mesmo index.html e robots.txt que a web en vivo)')


def posix(*partes):
    return re.sub(r'/+', '/', '/'.join(partes))


def percorrer(f, raiz, ruta=''):
    for nome, (tipo, tam) in sorted(listar(f, posix(raiz, ruta)).items()):
        rel = posix(ruta, nome).lstrip('/')
        if tipo == 'dir':
            yield from percorrer(f, raiz, rel)
        else:
            yield rel, tipo, tam


def copia_seguridade(f, raiz, destino, max_mb):
    destino.mkdir(parents=True, exist_ok=True)
    manifesto, total = {}, 0
    for rel, tipo, tam in percorrer(f, raiz):
        if tipo != 'file':
            manifesto[rel] = {'tipo': tipo}
            aviso(f'  ! {rel}: non é un ficheiro normal; queda anotado e non se toca')
            continue
        datos = baixar(f, posix(raiz, rel))
        if tam >= 0 and tam != len(datos):
            parar(f'a copia de {rel} non coincide co tamaño do servidor ({len(datos)} != {tam})')
        total += len(datos)
        if total > max_mb * 1024 * 1024:
            parar(f'a copia pasa de {max_mb} MB; revisa o servidor antes de seguir')
        (destino / 'ficheiros' / rel).parent.mkdir(parents=True, exist_ok=True)
        (destino / 'ficheiros' / rel).write_bytes(datos)
        manifesto[rel] = {'tipo': 'file', 'bytes': len(datos), 'sha256': sha(datos)}
    (destino / 'manifesto.json').write_text(json.dumps(manifesto, indent=1, ensure_ascii=False))
    aviso(f'Copia de seguridade: {sum(1 for m in manifesto.values() if m["tipo"] == "file")} ficheiros, {total / 1048576:.1f} MB en {destino}')
    return manifesto


def asegurar_cartafol(f, raiz, rel):
    actual = ''
    for parte in Path(rel).parent.parts:
        actual = posix(actual, parte)
        if parte not in listar(f, posix(raiz, str(Path(actual).parent))):
            f.mkd(posix(raiz, actual))
            aviso(f'  + carpeta {actual}/')
            yield actual


def subir(f, remoto, datos):
    tmp = remoto + '.subida-tmp'
    f.storbinary(f'STOR {tmp}', io.BytesIO(datos))
    if sha(baixar(f, tmp)) != sha(datos):
        parar(f'{remoto}: o ficheiro temporal non coincide tras subilo')
    try:
        f.rename(tmp, remoto)
    except error_perm:
        f.delete(remoto)
        f.rename(tmp, remoto)
    if sha(baixar(f, remoto)) != sha(datos):
        parar(f'{remoto}: o ficheiro final non coincide tras subilo')


def plan(paquete, manifesto):
    nova = [n for n in paquete if n not in manifesto]
    sobre = [n for n in paquete if n in manifesto]
    aviso(f'\nPlan: {len(paquete)} ficheiros -> {len(sobre)} substitúen un existente, {len(nova)} novos.')
    for n in sobre:
        aviso(f'  substitúe  {n}')
    for n in nova:
        aviso(f'  novo       {n}')
    aviso('Non se borra nada. Quedan intactos:')
    ignorados = [n for n in manifesto if n not in paquete]
    aviso(f'  {len(ignorados)} ficheiros do servidor, incluídos ' + ', '.join(p for p in PROTEGIDOS if any(i == p or i.startswith(p + '/') for i in ignorados)))
    return sobre, nova


def estado_publico(manifesto, paquete):
    return {n: http(SITE + n)[0:2] for n in manifesto if n not in paquete and manifesto[n].get('tipo') == 'file' and not n.startswith('.')}


def verificar(paquete, antes, manifesto, destino):
    malas = 0
    aviso('\nVerificación pública (o que ve a xente en ' + SITE + '):')
    for n, datos in paquete.items():
        url = '' if n == 'index.html' else n
        status, corpo = http(SITE + url)
        ok = status == 200 and sha(corpo) == sha(datos)
        malas += not ok
        etiqueta = ''
        if n.endswith('.html'):
            t = corpo.decode('utf-8', 'replace')
            idioma = re.search(r'<html lang="(\w+)"', t)[1]
            titulo = re.sub(r'<[^>]+>|\s+', ' ', re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)[1]).strip()
            etiqueta = f'[{idioma}] {titulo}'
        aviso(f'  {"OK " if ok else "MAL"} {status} {n} {etiqueta}')
        if n.endswith('.html') and ok:
            for ref in sorted(set(re.findall(r'(?:href|src)="((?!https?:|mailto:|#)[^"#?]+)', corpo.decode()))):
                if ref.endswith(('.css', '.js', '.woff2', '.webp', '.jpg', '.svg', '.png')):
                    s2, _ = http(SITE + ref)
                    if s2 != 200:
                        malas += 1
                        aviso(f'      MAL recurso {ref} -> {s2}')
    cambiados = [n for n, previo in antes.items() if http(SITE + n)[0:2] != previo]
    aviso(f'  Ficheiros que non eran meus e seguen igual: {len(antes) - len(cambiados)} de {len(antes)}')
    for n in cambiados:
        malas += 1
        aviso(f'      MAL cambiou sen querer: {n}')
    (destino / 'verificacion.json').write_text(json.dumps({'erros': malas, 'cando': datetime.now().isoformat()}))
    return malas


def despregar(a):
    cabeza, paquete = preparar_paquete(a.desde)
    aviso(f'Paquete: {len(paquete)} ficheiros do commit {cabeza[:7]} (GitHub), cambios desde {a.desde}.')
    f = conectar(a)
    raiz = achar_raiz(f)
    aviso(f'Carpeta web no servidor: {raiz}  (index.html e robots.txt coinciden coa web en vivo)')
    destino = COPIAS / datetime.now().strftime('%Y-%m-%d_%H%M%S')
    manifesto = copia_seguridade(f, raiz, destino, a.max_mb)
    sobre, nova = plan(paquete, manifesto)
    if a.accion == 'probar':
        aviso('\nModo proba: non se escribiu nada no servidor. A copia de seguridade quedou gardada igualmente.')
        return
    antes = estado_publico(manifesto, paquete)
    rexistro = {'commit': cabeza, 'raiz': raiz, 'feito': [], 'carpetas': []}
    try:
        for n, datos in paquete.items():
            rexistro['carpetas'] += list(asegurar_cartafol(f, raiz, n))
            subir(f, posix(raiz, n), datos)
            rexistro['feito'].append({'ruta': n, 'accion': 'substituido' if n in manifesto else 'creado', 'sha256': sha(datos)})
            aviso(f'  subido {n}')
    finally:
        (destino / 'despregue.json').write_text(json.dumps(rexistro, indent=1))
    malas = verificar(paquete, antes, manifesto, destino)
    aviso('\nTODO CORRECTO.' if not malas else f'\n{malas} PROBLEMAS. Para desfacer: despregar.py volver {destino}')
    aviso(f'Copia recuperable e rexistro: {destino}')
    sys.exit(1 if malas else 0)


def volver(a):
    destino = Path(a.carpeta)
    rex = json.loads((destino / 'despregue.json').read_text())
    manifesto = json.loads((destino / 'manifesto.json').read_text())
    f = conectar(a)
    raiz = rex['raiz']
    for e in rex['feito']:
        remoto = posix(raiz, e['ruta'])
        if e['accion'] == 'substituido':
            subir(f, remoto, (destino / 'ficheiros' / e['ruta']).read_bytes())
            aviso(f'  restaurado {e["ruta"]} (sha {manifesto[e["ruta"]]["sha256"][:8]})')
        else:
            try:
                f.delete(remoto)
                aviso(f'  eliminado (creado polo despregue) {e["ruta"]}')
            except error_perm:
                aviso(f'  xa non estaba {e["ruta"]}')
    for c in reversed(rex['carpetas']):
        try:
            f.rmd(posix(raiz, c))
            aviso(f'  carpeta {c}/ eliminada (creada polo despregue)')
        except error_perm:
            aviso(f'  carpeta {c}/ queda (non está baleira)')
    aviso('Volta feita. Comproba ' + SITE)


def main():
    global SITE
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('accion', choices=['probar', 'despregar', 'volver'])
    p.add_argument('carpeta', nargs='?', help='para volver: carpeta da copia de seguridade')
    p.add_argument('--host', default=HOST)
    p.add_argument('--port', type=int, default=21)
    p.add_argument('--user', default=USER)
    p.add_argument('--site-url', default=SITE)
    p.add_argument('--desde', default=BASE, help='etiqueta ou commit que está agora en produción')
    p.add_argument('--max-mb', type=int, default=400)
    p.add_argument('--sen-tls', action='store_true', help='só para probas contra un servidor local')
    p.add_argument('--confirmo', action='store_true', help='obrigatorio para escribir ou restaurar no servidor real')
    a = p.parse_args()
    SITE = a.site_url
    if not a.host or not a.user:
        parar('faltan o servidor e o usuario: define DINAHOSTING_HOST e DINAHOSTING_USER')
    if a.sen_tls and a.host not in ('127.0.0.1', 'localhost'):
        parar('--sen-tls só vale para probas locais')
    if a.accion != 'probar' and not a.sen_tls and not a.confirmo:
        parar('esta acción escribe no servidor real; engade --confirmo se é o que queres')
    if a.accion == 'volver':
        if not a.carpeta:
            parar('indica a carpeta da copia de seguridade')
        volver(a)
    else:
        despregar(a)


if __name__ == '__main__':
    main()
