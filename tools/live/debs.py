#!/usr/bin/env python3
"""Uso: debs.py <filesystem.packages da ISO> <pasta destino>
Baixa os .deb (trixie amd64) que faltam na imagem live, conferindo o SHA256 do indice."""
import hashlib, lzma, os, re, sys, urllib.request

QUERO = ['openssh-server', 'stress-ng', 'stressapptest', 'libgomp1', 'numactl']
MIRROR = 'https://deb.debian.org/debian'
lista, destino = sys.argv[1], sys.argv[2]

tem = {l.split()[0].split(':')[0] for l in open(lista) if l.strip()}
idx, virtual = {}, {}
txt = lzma.decompress(urllib.request.urlopen(f'{MIRROR}/dists/trixie/main/binary-amd64/Packages.xz', timeout=300).read()).decode()
for bloco in txt.split('\n\n'):
    c = dict(re.findall(r'^([A-Za-z0-9-]+): (.*)$', bloco, re.M))
    if 'Package' in c:
        idx[c['Package']] = c
        for v in c.get('Provides', '').split(','):
            if v.strip():
                virtual.setdefault(v.split()[0], c['Package'])

fila, pegar = list(QUERO), []
while fila:
    n = fila.pop(0)
    if n in tem or n in pegar:
        continue
    if n not in idx:
        n = virtual.get(n)
        if not n or n in tem or n in pegar:
            continue
    pegar.append(n)
    dep = ','.join(filter(None, (idx[n].get('Pre-Depends'), idx[n].get('Depends'))))
    for grupo in filter(None, (g.strip() for g in dep.split(','))):
        alts = [a.split()[0].split(':')[0] for a in grupo.split('|')]
        if not any(a in tem or a in pegar for a in alts):
            fila.append(alts[0])

for n in pegar:
    c = idx[n]
    dados = urllib.request.urlopen(f"{MIRROR}/{c['Filename']}", timeout=300).read()
    assert hashlib.sha256(dados).hexdigest() == c['SHA256'], f'SHA256 errado: {n}'
    open(os.path.join(destino, os.path.basename(c['Filename'])), 'wb').write(dados)
    print(n, c['Version'])
print(len(pegar), 'pacotes')
