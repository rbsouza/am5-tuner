#!/usr/bin/env python3
"""Leitura SOMENTE-LEITURA dos parametros da BIOS do PVE via EFI vars.

Uso:
  bios-read.py fetch [--out DIR]            baixa as EFI vars de setup do host
  bios-read.py show REGEX [--dir DIR]       mostra parametros cujo nome casa REGEX
  bios-read.py diff DIR_A DIR_B             lista o que mudou entre dois dumps
  bios-read.py diff-baseline [--dir DIR]    compara com o baseline versionado
  bios-read.py check                        confere BIOS do host vs mapa
Nunca escreve nas EFI vars.
"""
import argparse, base64, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
BIOS = os.path.join(HERE, 'bios')
HOST = os.environ.get('PVE_HOST', 'root@192.168.1.2')
KEY = os.environ.get('PVE_KEY', '$HOME/.ssh/id_ed25519')
VARS = {
    'Setup': 'Setup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9',
    'AmdSetupRPL': 'AmdSetupRPL-3a997502-647a-4c82-998e-52ef9486a247',
    'AMD_PBS_SETUP': 'AMD_PBS_SETUP-a339d746-f678-49b3-9fc7-54ce0f9df226',
    'AodSetupRpl': 'AodSetupRpl-5ed15dc0-edef-4161-9151-6014c4cc630c',
}
LOCAL = os.path.isdir('/host/efivars')  # dentro do LXC pve-bench: efivars montado ro
def ssh(cmd):
    if LOCAL:
        cmd = cmd.replace('/sys/firmware/efi/efivars', '/host/efivars').replace('dmidecode -s bios-version', 'cat /sys/class/dmi/id/bios_version')
        return subprocess.run(['bash', '-c', cmd], capture_output=True, text=True, timeout=60)
    return subprocess.run(['ssh', '-i', KEY, '-o', 'IdentitiesOnly=yes', '-o', 'ConnectTimeout=8', HOST, cmd],
                          capture_output=True, text=True, timeout=60)
def load_map():
    p = sorted(f for f in os.listdir(BIOS) if f.startswith('map-') and f.endswith('.json'))
    m = json.load(open(os.path.join(BIOS, p[-1])))
    return m
def fetch(a):
    out = a.out or os.path.join('/tmp/bios-read', time.strftime('%Y%m%d-%H%M%S'))
    os.makedirs(out, exist_ok=True)
    for name, full in VARS.items():
        r = ssh(f'base64 /sys/firmware/efi/efivars/{full}')
        if r.returncode:
            print('ERRO', name, r.stderr.strip()); continue
        open(os.path.join(out, name + '.bin'), 'wb').write(base64.b64decode(r.stdout))
    v = ssh('dmidecode -s bios-version').stdout.strip()
    open(os.path.join(out, 'bios-version.txt'), 'w').write(v + '\n')
    link = '/tmp/bios-read/latest'
    try:
        if os.path.islink(link): os.remove(link)
        os.symlink(out, link)
    except OSError: pass
    print(out, 'BIOS', v)
    return out
def load_dump(d):
    out = {}
    for n in VARS:
        p = os.path.join(d, n + '.bin')
        if os.path.exists(p): out[n] = open(p, 'rb').read()[4:]  # 4 bytes = atributos EFI
    return out
def decode(d):
    m = load_map()['q']; dump = load_dump(d); rows = {}
    for k, q in m.items():
        var, off = k.split('|'); off = int(off)
        if var not in dump or off + q['sz'] > len(dump[var]): continue
        v = int.from_bytes(dump[var][off:off + q['sz']], 'little')
        lab = next((o[0] for o in q['opts'] if o[1] == v), None)
        rows[(var, off)] = (q['name'], v, lab if lab is not None else str(v), q['opts'])
    return rows
def default_dir(a):
    d = getattr(a, 'dir', None) or '/tmp/bios-read/latest'
    if not os.path.isdir(d): d = fetch(argparse.Namespace(out=None))
    return d
def show(a):
    pat = re.compile(a.regex, re.I)
    for (var, off), (name, v, lab, _) in sorted(decode(default_dir(a)).items()):
        if pat.search(name): print(f'{var}@{off}\t{name}\t= {lab}')
def diff(da, db):
    A, B = decode(da), decode(db)
    n = 0
    for k in sorted(B):
        if k in A and A[k][1] != B[k][1]:
            print(f'{k[0]}@{k[1]}\t{B[k][0]}: {A[k][2]} -> {B[k][2]}'); n += 1
    print(f'{n} diferencas')
def baseline_dir():
    b = sorted(d for d in os.listdir(BIOS) if d.startswith('baseline-'))
    return os.path.join(BIOS, b[-1]) if b else None
def check(a):
    v = ssh('dmidecode -s bios-version').stdout.strip(); mv = load_map()['bios_version']
    print('host', v, '| mapa', mv, '| OK' if v.endswith(mv) or mv in v else '| ATENCAO: versao diferente, reconstruir o mapa (ifr_all.py)')
def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest='c', required=True)
    f = s.add_parser('fetch'); f.add_argument('--out')
    sh = s.add_parser('show'); sh.add_argument('regex'); sh.add_argument('--dir')
    d = s.add_parser('diff'); d.add_argument('a'); d.add_argument('b')
    db = s.add_parser('diff-baseline'); db.add_argument('--dir')
    s.add_parser('check')
    a = p.parse_args()
    if a.c == 'fetch': fetch(a)
    elif a.c == 'show': show(a)
    elif a.c == 'diff': diff(a.a, a.b)
    elif a.c == 'diff-baseline': diff(baseline_dir(), default_dir(a))
    elif a.c == 'check': check(a)
main()
