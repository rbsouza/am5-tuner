#!/usr/bin/env python3
"""Teste de estabilidade nucleo a nucleo para Curve Optimizer (roda no live, como root).

Uso: cpu_nucleos.py <label> [seg_por_carga] [voltas]
Para cada nucleo fisico: cargas de 1 thread que CONFEREM o resultado (stress-ng int64/int128 --verify; fft e
matrixprod do stress-ng nao conferem) e y-cruncher (vetorial, confere o resultado), com pausas ociosas.
Para no primeiro erro de calculo, erro novo no kernel ou temperatura alta.
Resultado: /opt/bench/results/nucleos-<label>.json. PASSOU = sem erro nesta triagem, nao e prova de estabilidade.
"""
import json
import os
import re
import signal
import subprocess
import sys
import time

from cpu_comum import SAIDA_RUIM, erros_kernel, ler, preparar_kernel, temps

YC = '/opt/bench/yc/y-cruncher'
TCTL_MAX, DIMM_MAX = 95.5, 70
NUCLEOS_ESPERADOS = 16

label = sys.argv[1]
seg = int(sys.argv[2]) if len(sys.argv) > 2 else 15
voltas = int(sys.argv[3]) if len(sys.argv) > 3 else 1
saida = f'/opt/bench/results/nucleos-{label}.json'
res = {'label': label, 'seg_por_carga': seg, 'voltas': voltas, 'status': 'RODANDO', 'testes': [], 'avisos': []}


def grava():
    with open(saida + '.tmp', 'w') as f:
        json.dump(res, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(saida + '.tmp', saida)


def fim(status, motivo=None):
    res.update(status=status, motivo=motivo)
    res.pop('em_curso', None)
    grava()
    print(status, json.dumps(motivo))
    sys.exit(status != 'PASSOU')


def nucleos():
    """Um por nucleo fisico: threads, core_id e tamanho do L3 (o CCD com V-Cache tem 96M)."""
    achados = {}
    cpus = sorted(os.sched_getaffinity(0))
    for n in cpus:
        base = f'/sys/devices/system/cpu/cpu{n}'
        chave = ler(base + '/topology/thread_siblings_list')
        achados.setdefault(chave, {'cpus': [], 'core_id': int(ler(base + '/topology/core_id')),
                                   'l3': ler(base + '/cache/index3/size')})['cpus'].append(n)
    return list(achados.values())


def stress(n, metodo, carga):
    return ['stress-ng', '--cpu', str(n), '--cpu-method', metodo, '--cpu-load', str(carga), '--verify', '-t', str(seg)]


# (nome, threads, comando, segundos maximos)
CARGAS = [('int64', 1, stress(1, 'int64', 100), seg + 60),
          ('int128', 1, stress(1, 'int128', 100), seg + 60),
          ('int64-25', 1, stress(1, 'int64', 25), seg + 60),
          ('ycruncher', 1, [YC, 'skip-warnings', 'bench', '100m', '-PF:none', '-o', '/tmp'], 300),
          ('int128-smt', 2, stress(2, 'int128', 100), seg + 60)]

if seg < 1 or voltas < 1:
    fim('INCONCLUSIVO', 'seg e voltas devem ser >= 1')
lista = nucleos()
if len(lista) != NUCLEOS_ESPERADOS or any(len(x['cpus']) != 2 for x in lista):
    fim('INCONCLUSIVO', f'topologia inesperada: {len(lista)} nucleos')
if set(temps()) != {'tctl', 'dimm'}:
    fim('INCONCLUSIVO', f'sensor ausente: {temps()}')
preparar_kernel()
res['nucleos'] = lista
for volta in range(voltas):
    for i, nuc in enumerate(lista):
        for nome, threads, cmd, maximo in CARGAS:
            cpus = nuc['cpus'][:threads]
            res['em_curso'] = {'volta': volta, 'nucleo': i, 'carga': nome}  # se travar, fica gravado quem era
            grava()
            log = f'/tmp/nucleo-{i}-{nome}.log'
            with open(log, 'w') as f:
                p = subprocess.Popen(['taskset', '-c', ','.join(map(str, cpus))] + cmd, stdout=f,
                                     stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd='/tmp',
                                     start_new_session=True)
            t0, mhz, tctl = time.monotonic(), 0, 0
            while p.poll() is None:
                time.sleep(0.5)
                t = temps()
                tctl = max(tctl, t.get('tctl', 999))
                if tctl >= TCTL_MAX or t.get('dimm', 999) >= DIMM_MAX or time.monotonic() - t0 > maximo:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait()
                    fim('INCONCLUSIVO', f'nucleo {i} {nome}: tctl {tctl} ou prazo de {maximo}s')
                for c in cpus:
                    mhz = max(mhz, int(ler(f'/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq')) // 1000)
            with open(log, errors='replace') as f:
                texto = re.sub(r'\x1b\[[0-9;]*m', '', f.read())
            ruim = SAIDA_RUIM.search(texto)
            if nome == 'ycruncher' and 'Spot Check: Good' not in texto:
                ruim = True
            time.sleep(3)  # ocio: transicao de clock/tensao, e tempo do kernel registrar erro corrigido
            erros = erros_kernel()
            res['testes'].append({'volta': volta, 'nucleo': i, 'cpus': cpus, 'carga': nome, 'rc': p.returncode,
                                  'mhz_max': mhz, 'tctl_max': tctl})
            if p.returncode or ruim or erros:
                fim('FALHOU', {'nucleo': i, 'core_id': nuc['core_id'], 'l3': nuc['l3'], 'carga': nome,
                               'rc': p.returncode, 'saida': texto[-2000:], 'erros_kernel': erros[-5:]})
            if nome == 'int64' and mhz < 5000:
                res['avisos'].append(f'nucleo {i}: so chegou a {mhz} MHz (CO nao testado no topo)')
fim('PASSOU')
