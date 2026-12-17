#!/usr/bin/env python3
"""Suite de banda/estabilidade no CT pve-bench (9501). Grava /opt/bench/results/<label>.<perfil>.json

Perfis (ordem: falha rapido antes de medir):
  bench      so mede (~5 min)
  quick      smoke 2 min -> mede -> RAM 10 min + VT3 5 min              (~25 min)
  full       smoke -> mede -> RAM 60 min + VT3/N63 30 min + SAT 30 min  (~2h15)
  endurance  RAM + VT3/N63 + SAT alternando por 8 h
"""
import argparse, glob, json, os, re, signal, statistics as st, subprocess, sys, time
B, R = '/opt/bench/bin', '/opt/bench/results'
YC = '/opt/bench/yc/y-cruncher'
DIMM_MAX = 70.0      # para o teste: calor, nao erro => TERMICO (inconclusivo)
TCTL_MAX = 95.5

p = argparse.ArgumentParser()
p.add_argument('--profile', choices=['bench', 'quick', 'full', 'endurance'], default='quick')
p.add_argument('--label', required=True)
p.add_argument('--mem-gb', type=int, default=100)
p.add_argument('--scale', type=float, default=1.0, help='multiplica duracoes (so para testar o script)')
a = p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9._-]{1,80}', a.label):
    sys.exit('label invalido')
OUT = f'{R}/{a.label}.{a.profile}.json'
RAW = f'{R}/{a.label}.{a.profile}.raw'
os.makedirs(RAW, exist_ok=True)
res = {'label': a.label, 'perfil': a.profile, 'inicio': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'mem_gb': a.mem_gb,
       'status': 'RODANDO', 'fase': '', 'metricas': {}, 'testes': [], 'pico_c': {'dimm': 0, 'tctl': 0, 'ccd0': 0, 'ccd1': 0}}


def save():
    with open(OUT + '.tmp', 'w') as f:
        json.dump(res, f, indent=1, ensure_ascii=False); f.flush(); os.fsync(f.fileno())
    os.replace(OUT + '.tmp', OUT)


def temps():
    t = {}
    for h in glob.glob('/sys/class/hwmon/hwmon*'):
        try:
            n = open(h + '/name').read().strip()
            if n == 'spd5118':
                t['dimm'] = max(t.get('dimm', 0), int(open(h + '/temp1_input').read()) / 1000)
            elif n == 'k10temp':
                for f, k in (('temp1', 'tctl'), ('temp3', 'ccd0'), ('temp4', 'ccd1')):
                    t[k] = int(open(f'{h}/{f}_input').read()) / 1000
        except OSError:
            pass
    for k, v in t.items():
        res['pico_c'][k] = max(res['pico_c'][k], v)
    return t


def finish(status, why=''):
    res.update(status=status, motivo=why, fim=time.strftime('%Y-%m-%dT%H:%M:%S%z'), fase='')
    save(); print(status, why, OUT); sys.exit(0 if status in ('PASSOU', 'MEDIDO') else 1)


def stress(name, cmd, secs, bad):
    """Roda um teste vigiando temperatura e texto de erro. Retorna so se passou."""
    secs = max(5, int(secs * a.scale)); cmd = [c.replace('{S}', str(secs)) for c in cmd]
    res['fase'] = name; save()
    log = f'{RAW}/{len(res["testes"]):02d}-{name}.log'; t0 = time.time()
    with open(log, 'w') as f:
        pr = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True)
    verdict = None
    def kill():
        for s in (signal.SIGINT, signal.SIGKILL):
            try: os.killpg(pr.pid, s)
            except ProcessLookupError: return
            try: pr.wait(15); return
            except subprocess.TimeoutExpired: pass
    while pr.poll() is None:
        t = temps()
        if re.search(bad, open(log, errors='replace').read()): verdict = ('FALHOU', f'{name}: erro de dados/computacao')
        elif t.get('dimm', 0) >= DIMM_MAX: verdict = ('TERMICO', f'{name}: DIMM {t["dimm"]:.1f}C')
        elif t.get('tctl', 0) >= TCTL_MAX: verdict = ('TERMICO', f'{name}: Tctl {t["tctl"]:.1f}C')
        elif time.time() - t0 > secs + 300: verdict = ('FALHOU', f'{name}: nao terminou (travou)')
        if verdict: kill(); break
        time.sleep(2)
    el = int(time.time() - t0)
    if not verdict:
        txt = open(log, errors='replace').read()
        if re.search(bad, txt): verdict = ('FALHOU', f'{name}: erro de dados/computacao')
        elif pr.returncode: verdict = ('FALHOU', f'{name}: rc={pr.returncode}')
        elif el < secs * 0.9: verdict = ('FALHOU', f'{name}: terminou cedo ({el}s de {secs}s)')
    res['testes'].append({'nome': name, 'pedido_s': secs, 'rodou_s': el, 'resultado': verdict[0] if verdict else 'PASSOU', 'log': log})
    save()
    if verdict: finish(*verdict)


def ram(s): stress('stressng-vm', ['stress-ng', '--vm', '32', '--vm-bytes', f'{a.mem_gb}G', '--vm-keep', '--verify', '--abort',
                                   '--oomable', '--timeout', '{S}s', '--metrics'], s, r'fail:|error detected|bit errors')
def yc(s, *alg): stress('ycruncher-' + '-'.join(alg), [YC, 'skip-warnings', 'stress', f'-M:{a.mem_gb}G', '-D:60', '-TL:{S}', *alg],
                        s, r'(?i)\bfailed\b|error\(s\)|errors? encountered|exception')
def sat(s): stress('stressapptest', ['stressapptest', '-M', str(a.mem_gb * 1024 * 95 // 100), '-s', '{S}', '-W'], s,
                   r'Report Error|miscompare|Status: FAIL')


def run(cmd, **env):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, env={**os.environ, **env}, timeout=600).stdout


def measure(reps=5):
    """Mesmos binarios/pinagem do historico do host. leitura_GBs (cpus 0-15 = afinidade da VM do servico de inferencia) e a metrica-alvo."""
    res['fase'] = 'medicao'; save()
    m = {k: [] for k in ('leitura_GBs', 'escrita_GBs', 'leitura_CCD0_GBs', 'leitura_CCD1_GBs', 'triad_MBs', 'lat_CCD0_ns', 'lat_CCD1_ns')}
    rw = lambda cpus, n: [float(x) for x in re.findall(r'(?:leitura|escrita\(NT\)) ([\d.]+)', run(f'taskset -c {cpus} {B}/rw', OMP_NUM_THREADS=str(n), OMP_PROC_BIND='true'))]
    lat = lambda c: float(run(f'taskset -c {c} {B}/lat 1024', GLIBC_TUNABLES='glibc.malloc.hugetlb=1').split()[1])
    for i in range(reps):
        r, w = rw('0-15', 16); m['leitura_GBs'].append(r); m['escrita_GBs'].append(w)
        m['triad_MBs'].append(float(re.search(r'triad *(\d+)', run(f'{B}/stream', OMP_NUM_THREADS='32', OMP_PROC_BIND='true')).group(1)))
        m['lat_CCD0_ns'].append(lat(0)); m['lat_CCD1_ns'].append(lat(8))
        if i < 3:
            m['leitura_CCD0_GBs'].append(rw('0-7', 8)[0]); m['leitura_CCD1_GBs'].append(rw('8-15', 8)[0])
        temps()
    res['metricas'] = {k: {'mediana': st.median(v), 'min': min(v), 'max': max(v), 'n': len(v)} for k, v in m.items()}
    save()


try:
    save()
    if a.profile == 'bench':
        measure(); finish('MEDIDO')
    avail = int(re.search(r'MemAvailable:\s+(\d+)', open('/proc/meminfo').read()).group(1)) / 2**20
    if avail < a.mem_gb + 1:
        finish('ERRO', f'so {avail:.1f} GiB no CT para {a.mem_gb} GiB de teste (faltou am5-hostctl prep?)')
    if a.profile == 'endurance':
        for _ in range(4):
            ram(3600); yc(1800, 'VT3', 'N63'); sat(1800)
    else:
        ram(120); measure()
        if a.profile == 'quick':
            ram(600); yc(300, 'VT3')
        else:
            ram(3600); yc(1800, 'VT3', 'N63'); sat(1800)
    finish('PASSOU')
except SystemExit:
    raise
except BaseException as e:
    finish('ERRO', f'{type(e).__name__}: {e}')
