#!/usr/bin/env python3
"""Uso (no Debian live, como root): cpu_bench.py <label>
Referencia de CPU: y-cruncher e stress-ng com 1 e 32 threads, amostrando watts (RAPL), clock e temperatura.
Grava /opt/bench/results/cpu-<label>.json. Para se Tctl >= 95,5 C ou DIMM >= 70 C.
status: MEDIDO so com todo rc=0, metrica presente e nenhum erro no kernel; senao FALHOU.
As cargas NAO devem mudar entre rodadas (comparacao com a fabrica). Mede velocidade; estabilidade e cpu_nucleos.py."""
import glob, json, os, re, signal, statistics, subprocess, sys, time

from cpu_comum import SAIDA_RUIM, erros_kernel, ler, preparar_kernel, temps

label = sys.argv[1]
OUT = f'/opt/bench/results/cpu-{label}.json'
YC = '/opt/bench/yc/y-cruncher'
TCTL_MAX, DIMM_MAX = 95.5, 70
RAPL = '/sys/class/powercap/intel-rapl:0'
res = {'label': label, 'status': 'RODANDO', 'testes': []}


def save():
    with open(OUT + '.tmp', 'w') as f:
        json.dump(res, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(OUT + '.tmp', OUT)


def energia():
    try:
        return int(ler(RAPL + '/energy_uj'))
    except OSError:
        return None


def clocks(cpu=None):
    pad = '[0-9]*' if cpu is None else cpu
    return [int(ler(f)) / 1000 for f in glob.glob(f'/sys/devices/system/cpu/cpu{pad}/cpufreq/scaling_cur_freq')]


def roda(nome, cmd, limite=900):
    """Roda um teste amostrando a cada 1 s; guarda tempo, watts medios, clock e pico de temperatura."""
    log = f'/tmp/cpu-{nome}.log'
    with open(log, 'w') as f:
        pr = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                              cwd='/tmp', start_new_session=True)
    pino = cmd[2] if cmd[0] == 'taskset' else None
    t0, e_ant, t_ant = time.monotonic(), energia(), time.monotonic()
    joules = segundos = quente = 0
    t_ini = temps()
    watts, cmax, cmed, tctl, dimm = [], [], [], [], []
    while pr.poll() is None:
        time.sleep(1)
        e, agora, t, c = energia(), time.monotonic(), temps(), clocks(pino)
        if e is not None and e_ant is not None:
            de = (e - e_ant if e >= e_ant else e - e_ant + E_MAX) / 1e6  # o contador RAPL da a volta
            watts.append(de / (agora - t_ant))
            joules += de
            segundos += agora - t_ant
        e_ant, t_ant = e, agora
        if c:
            cmax.append(max(c))
            cmed.append(statistics.mean(c))
        tctl.append(t.get('tctl', 999))  # sensor sumiu = aborta
        dimm.append(t.get('dimm', 999))
        quente += tctl[-1] >= 94
        if tctl[-1] >= TCTL_MAX or dimm[-1] >= DIMM_MAX or time.monotonic() - t0 > limite:
            os.killpg(pr.pid, signal.SIGKILL)
            res.update(status='ABORTADO', motivo=f'{nome}: tctl {tctl[-1]} dimm {dimm[-1]} t {time.monotonic()-t0:.0f}s')
            save()
            sys.exit(res['motivo'])
    texto = re.sub(r'\x1b\[[0-9;]*m', '', open(log, errors='replace').read())
    r = {'teste': nome, 'rc': pr.returncode, 'seg': round(time.monotonic() - t0, 1),
         'w_med': round(joules / segundos, 1) if segundos else None, 'w_max': round(max(watts), 1) if watts else None,
         'mhz_max': round(statistics.median(cmax)) if cmax else None,
         'mhz_med': round(statistics.median(cmed)) if cmed else None,
         'tctl_max': max(tctl or [0]), 'dimm_max': max(dimm or [0]),
         'tctl_ini': t_ini.get('tctl'), 'dimm_ini': t_ini.get('dimm'), 'seg_acima_94': quente}
    m = re.search(r'Total Computation Time:\s*([\d.]+)', texto)
    if m:
        r['yc_seg'] = float(m.group(1))
    m = re.search(r'metrc:\s*\[\d+\]\s+cpu\s+\d+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+([\d.]+)', texto)
    if m:
        r['bogo_s'] = float(m.group(1))
    erros = erros_kernel()[len(res['erros_kernel']):]
    res['erros_kernel'] += erros
    falhas = []
    if pr.returncode:
        falhas.append(f'rc {pr.returncode}')
    if nome != 'ocioso' and 'yc_seg' not in r and 'bogo_s' not in r:
        falhas.append('sem metrica')
    if 'yc_seg' in r and 'Spot Check: Good' not in texto:
        falhas.append('y-cruncher sem conferencia do resultado')
    if SAIDA_RUIM.search(texto):
        falhas.append('saida acusa falha')
    if erros:
        falhas.append('erro no kernel: ' + erros[-1][-200:])
    if falhas:
        r['falhas'] = falhas
        r['log'] = texto[-1500:]
        res['falhas'].append({'teste': nome, 'falhas': falhas})
    res['testes'].append(r)
    save()
    print(json.dumps(r), flush=True)


def fria(alvo=50, max_s=180):
    t0 = time.time()
    while temps().get('tctl', 0) > alvo and time.time() - t0 < max_s:
        time.sleep(5)


subprocess.run(['modprobe', 'intel_rapl_msr'], capture_output=True)
res['rapl'] = energia() is not None
if not res['rapl'] or set(temps()) != {'tctl', 'dimm'}:
    res.update(status='ABORTADO', motivo=f'sem RAPL ou sensor: {temps()}')
    save()
    sys.exit(res['motivo'])
E_MAX = int(ler(RAPL + '/max_energy_range_uj'))
preparar_kernel()
res.update(erros_kernel=[], falhas=[], kernel=ler('/proc/sys/kernel/osrelease'))
res['cpu0_max_mhz'] = {c: int(ler(f'/sys/devices/system/cpu/cpu{c}/cpufreq/cpuinfo_max_freq')) / 1000 for c in (0, 8)}
roda('ocioso', ['sleep', '60'])
SNG = ['stress-ng', '--metrics-brief', '--cpu-method']


def rapido():
    """Triagem de ~5 min. yc-32t e 1t usam o mesmo comando do teste completo (comparaveis)."""
    res['modo'] = 'rapido'
    for rep in (1, 2):
        roda(f'yc-32t-{rep}', [YC, 'skip-warnings', 'bench', '2.5b', '-o', '/tmp'])
    for nome, c in (('int64-1t-ccd0', '0'), ('int64-1t-ccd1', '8')):
        roda(nome, ['taskset', '-c', c] + SNG + ['int64', '--cpu', '1', '-t', '15'])
    roda('int64-32t', SNG + ['int64', '--cpu', '32', '-t', '30'])
    for n in range(16):  # y-cruncher confere o resultado em cada nucleo
        roda(f'nucleo-{n}', ['taskset', '-c', str(n), YC, 'skip-warnings', 'bench', '100m', '-PF:none', '-o', '/tmp'])


if sys.argv[2:] == ['rapido']:
    rapido()
    res['status'] = 'FALHOU' if res['falhas'] else 'MEDIDO'
    save()
    print(res['status'], OUT)
    sys.exit(bool(res['falhas']))
for metodo in ('matrixprod', 'int64'):
    for nome, pre, n in (('1t-ccd0', ['taskset', '-c', '0'], 1), ('1t-ccd1', ['taskset', '-c', '8'], 1), ('32t', [], 32)):
        fria()
        roda(f'{metodo}-{nome}', pre + SNG + [metodo, '--cpu', str(n), '-t', '60'])
for rep in (1, 2, 3):
    fria()
    roda(f'yc-32t-{rep}', [YC, 'skip-warnings', 'bench', '2.5b', '-o', '/tmp'])
for nome, c in (('yc-1t-ccd0', '0'), ('yc-1t-ccd1', '8')):
    fria()
    roda(nome, ['taskset', '-c', c, YC, 'skip-warnings', 'bench', '500m', '-PF:none', '-o', '/tmp'])
fria()
roda('sustentado-32t-600s', SNG + ['matrixprod', '--cpu', '32', '-t', '600'])
res['status'] = 'FALHOU' if res['falhas'] else 'MEDIDO'
save()
print(res['status'], OUT)
sys.exit(bool(res['falhas']))
