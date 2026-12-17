#!/usr/bin/env python3
"""Uso: live.py <ip> <bench|quick|full|endurance> <label> [mem_gb]
Roda run_bench.py no Debian live (boot pelo pendrive), grava temperaturas e traz o resultado para runs/live-<label>/.
O live roda em RAM: dmesg, journal e logs crus sao copiados DURANTE o teste, para sobreviverem a um travamento."""
import atexit, json, os, subprocess, sys, time

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ip, perfil, label = sys.argv[1:4]
mem = int(sys.argv[4]) if len(sys.argv) > 4 else 90
dest = f'{RAIZ}/runs/live-{label}'
os.makedirs(dest, exist_ok=True)
# a chave do host muda a cada boot do live: known_hosts proprio, descartavel
OPTS = ['-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8', '-o', 'StrictHostKeyChecking=accept-new',
        '-o', f'UserKnownHostsFile={dest}/.known_hosts', '-i', f'{RAIZ}/keys/am5_ed25519']


def ssh(cmd, t=60):
    return subprocess.run(['ssh', *OPTS, f'root@{ip}', cmd], capture_output=True, text=True, timeout=t)


TEMPS = r'''for h in /sys/class/hwmon/hwmon*; do n=$(cat $h/name)
[ $n = spd5118 ] && echo dimm $(cat $h/temp1_input)
[ $n = k10temp ] && echo tctl $(cat $h/temp1_input) && echo ccd0 $(cat $h/temp3_input) && echo ccd1 $(cat $h/temp4_input)
done; systemctl is-active am5-bench'''


def amostra():
    linhas = ssh(TEMPS, 30).stdout.split('\n')
    t = {}
    for ln in linhas:
        p = ln.split()
        if len(p) == 2:
            t[p[0]] = max(t.get(p[0], 0), int(p[1]) / 1000)
    return t, any(ln.strip() in ('active', 'activating') for ln in linhas)


t, ativo = amostra()
if 'dimm' not in t or 'tctl' not in t:
    sys.exit(f'sem sensor de temperatura ({t}); nao rodo as cegas')
if ativo:
    sys.exit('ja ha um teste rodando')
print('partida', t)
r = ssh(f'rm -f /opt/bench/results/{label}.{perfil}.json; systemd-run --unit=am5-bench --collect '
        f'python3 /opt/bench/bin/run_bench.py --profile {perfil} --label {label} --mem-gb {mem}')
if r.returncode:
    sys.exit(f'nao iniciou: {r.stderr.strip()}')
carimbo = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
csv = f'{dest}/termico-{perfil}-{carimbo}.csv'
# kernel e servico em fluxo continuo: o que sair antes de um travamento fica aqui
for nome, cmd in (('dmesg', 'dmesg -w'), ('journal', 'journalctl -f -n 200 -u am5-bench')):
    fluxo = subprocess.Popen(['ssh', *OPTS, '-o', 'ServerAliveInterval=10', f'root@{ip}', cmd], stdin=subprocess.DEVNULL,
                             stdout=open(f'{dest}/{nome}-{perfil}-{carimbo}.log', 'w'), stderr=subprocess.DEVNULL)
    atexit.register(fluxo.kill)


def copia():
    """Traz o JSON parcial e os logs crus. Falha nao para o teste."""
    try:
        subprocess.run(['scp', '-r', '-q', *OPTS, f'root@{ip}:/opt/bench/results/{label}.{perfil}*', dest],
                       timeout=30, capture_output=True)
    except subprocess.TimeoutExpired:
        pass


t0, mudo, n = time.time(), 0, 0
with open(csv, 'w') as f:
    f.write('seg,dimm,tctl,ccd0,ccd1\n')
    while True:
        time.sleep(10)
        try:
            t, ativo = amostra()
        except subprocess.TimeoutExpired:
            t, ativo = {}, True
        if t:
            mudo = 0
            f.write(f'{int(time.time() - t0)},' + ','.join(str(t.get(k, '')) for k in ('dimm', 'tctl', 'ccd0', 'ccd1')) + '\n')
            f.flush()
            if not ativo:
                break
            n += 1
            if n % 6 == 0:
                copia()
        else:
            mudo += 1
            if mudo >= 18:
                sys.exit(f'CAIU: {ip} sem resposta (temperaturas ate aqui em {csv})')
subprocess.run(['scp', '-r', '-q', *OPTS, f'root@{ip}:/opt/bench/results/{label}.{perfil}*', dest], timeout=120)
erros = ssh("dmesg | grep -ciE 'hardware error|machine check events|edac .*: [1-9][0-9]* (ce|ue) |segfault'").stdout.strip()
res = json.load(open(f'{dest}/{label}.{perfil}.json'))
print(label, perfil, res['status'], res.get('motivo', ''), 'picos', res['pico_c'], 'erros_kernel', erros)
for k, v in res['metricas'].items():
    print(f"{k:20} {v['mediana']:8}  {v['min']}..{v['max']}")
