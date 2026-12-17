#!/usr/bin/env python3
"""Teste de Curve Optimizer em carga leve/ociosa: repouso fundo -> rajada curta CONFERIDA (roda no live, como root).

Uso: cpu_ocioso.py <label> [escala]      escala 1 = ~37 min; 0.05 = fumaca
Fases: (1) por nucleo, dormir e acordar com rajada de 5-400 ms comparada com valor de referencia;
(2) por nucleo, y-cruncher 100m saindo do repouso; (3) 32 threads e queda brusca para 0, depois rajadas;
(4) repouso longo e uma rajada em cada nucleo.
Resultado: /opt/bench/results/ocioso-<label>.json. PASSOU = sem erro nesta triagem, nao e prova de estabilidade.
"""
import glob
import hashlib
import json
import math
import multiprocessing
import os
import random
import re
import subprocess
import sys
import time
import zlib

from cpu_comum import SAIDA_RUIM, erros_kernel, ler, preparar_kernel, temps

YC = '/opt/bench/yc/y-cruncher'
TCTL_MAX, DIMM_MAX = 95.5, 70
NUCLEOS_ESPERADOS = 16
DADOS = hashlib.shake_256(b'am5-tuner').digest(128 * 1024)


def trabalho():
    """~ms de inteiro, SHA, compressao e multiplicacao grande; sempre o mesmo resultado num nucleo sao."""
    z = zlib.compress(DADOS[:32768] + bytes(32768), 6)
    if zlib.decompress(z) != DADOS[:32768] + bytes(32768):
        return b'zlib'
    n = int.from_bytes(DADOS[:512], 'big') | 1
    h = hashlib.sha256(DADOS)
    h.update(z)
    h.update(hashlib.pbkdf2_hmac('sha512', DADOS[:64], DADOS[64:96], 200))
    h.update(pow(3, n >> 3500, n).to_bytes(512, 'big'))
    return h.digest()


def rajada(segundos, ref):
    """Roda trabalho() por pelo menos `segundos`; devolve (quantas, quantas erradas)."""
    fim_, n, ruins = time.monotonic() + segundos, 0, 0
    while True:
        ruins += trabalho() != ref
        n += 1
        if ruins or time.monotonic() >= fim_:
            return n, ruins


def carga_total(cpu, segundos, ref):
    os.sched_setaffinity(0, {cpu})
    sys.exit(1 if rajada(segundos, ref)[1] else 0)


def main():
    label = sys.argv[1]
    escala = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    saida = f'/opt/bench/results/ocioso-{label}.json'
    res = {'label': label, 'escala': escala, 'status': 'RODANDO', 'testes': [], 'avisos': []}
    todas = sorted(os.sched_getaffinity(0))
    if not (math.isfinite(escala) and 0 < escala <= 8):
        sys.exit('escala deve ser > 0 e <= 8')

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

    def confere(onde):
        erros = erros_kernel()
        t = temps()
        if erros:
            fim('FALHOU', {**onde, 'erros_kernel': erros[-5:]})
        if t.get('tctl', 999) >= TCTL_MAX or t.get('dimm', 999) >= DIMM_MAX:
            fim('INCONCLUSIVO', {**onde, 'temps': t})
        return t

    def fundo(cpu):
        """(entradas, microssegundos) no estado de repouso mais fundo que o kernel expoe."""
        estados = sorted(glob.glob(f'/sys/devices/system/cpu/cpu{cpu}/cpuidle/state*'),
                         key=lambda p: int(p.rsplit('state', 1)[1]))
        if not estados:
            return 0, 0
        return int(ler(estados[-1] + '/usage')), int(ler(estados[-1] + '/time'))

    achados = {}
    for n in todas:
        chave = ler(f'/sys/devices/system/cpu/cpu{n}/topology/thread_siblings_list')
        achados.setdefault(chave, []).append(n)
    nucleos = list(achados.values())
    if len(nucleos) != NUCLEOS_ESPERADOS or any(len(x) != 2 for x in nucleos):
        fim('INCONCLUSIVO', f'topologia inesperada: {len(nucleos)} nucleos')
    if set(temps()) != {'tctl', 'dimm'}:
        fim('INCONCLUSIVO', f'sensor ausente: {temps()}')
    preparar_kernel()  # antes das referencias, para nao apagar erro nascido nelas
    refs = []
    for c in (nucleos[0][0], nucleos[8][0]):
        os.sched_setaffinity(0, {c})
        refs += [trabalho(), trabalho()]
    if len(set(refs)) != 1 or len(refs[0]) != 32:
        fim('FALHOU', 'referencia diverge entre os CCDs')
    ref = refs[0]
    sorteio = random.Random(20261215)
    ordem = [i for par in zip(range(8), range(8, 16)) for i in par]  # alterna os CCDs
    ini = {c: fundo(c) for c in todas}

    # fase 1: repouso -> rajada 1T
    for i in ordem:
        res['em_curso'] = {'fase': 1, 'nucleo': i}
        grava()
        t0, total, antes = time.monotonic(), 0, fundo(nucleos[i][0])
        while time.monotonic() - t0 < 60 * escala:
            irma = time.monotonic() - t0 > 45 * escala and total % 2
            os.sched_setaffinity(0, {nucleos[i][1 if irma else 0]})
            time.sleep(sorteio.choice((0.05, 0.15, 0.5, 1.5)))
            n, ruins = rajada(sorteio.choice((0.005, 0.02, 0.1, 0.4)), ref)
            total += 1
            if ruins:
                fim('FALHOU', {'fase': 1, 'nucleo': i, 'erro': 'resultado diferente'})
        os.sched_setaffinity(0, set(todas))
        entradas = fundo(nucleos[i][0])[0] - antes[0]
        if entradas <= 0:
            res['avisos'].append(f'fase 1 nucleo {i}: nao entrou no repouso fundo')
        t = confere({'fase': 1, 'nucleo': i})
        res['testes'].append({'fase': 1, 'nucleo': i, 'rajadas': total, 'repousos': entradas, 'tctl': t['tctl']})

    # fase 2: vetorial conferido saindo do repouso
    for i in reversed(ordem):
        res['em_curso'] = {'fase': 2, 'nucleo': i}
        grava()
        os.sched_setaffinity(0, {nucleos[i][0]})
        for _ in range(3 if escala >= 1 else 1):
            time.sleep(5 * escala)
            try:
                p = subprocess.run([YC, 'skip-warnings', 'bench', '100m', '-PF:none', '-o', '/tmp'], cwd='/tmp',
                                   stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   text=True, errors='replace', timeout=300)
            except subprocess.TimeoutExpired:
                fim('INCONCLUSIVO', {'fase': 2, 'nucleo': i, 'motivo': 'y-cruncher passou do prazo'})
            texto = re.sub(r'\x1b\[[0-9;]*m', '', p.stdout)
            if p.returncode or 'Spot Check: Good' not in texto or SAIDA_RUIM.search(texto):
                fim('FALHOU', {'fase': 2, 'nucleo': i, 'rc': p.returncode, 'saida': texto[-1500:]})
        os.sched_setaffinity(0, set(todas))
        t = confere({'fase': 2, 'nucleo': i})
        res['testes'].append({'fase': 2, 'nucleo': i, 'tctl': t['tctl']})

    # fase 3: 32 threads, queda brusca, rajadas com o chip quente
    for ciclo in range(3):
        res['em_curso'] = {'fase': 3, 'ciclo': ciclo}
        grava()
        procs = [multiprocessing.Process(target=carga_total, args=(c, 45 * escala, ref)) for c in todas]
        for p in procs:
            p.start()
        pico = 0
        while any(p.is_alive() for p in procs):
            time.sleep(1)
            t = temps()
            pico = max(pico, t.get('tctl', 999))
            if t.get('tctl', 999) >= TCTL_MAX:
                for p in procs:
                    p.kill()
                fim('INCONCLUSIVO', {'fase': 3, 'temps': t})
        if any(p.exitcode for p in procs):
            fim('FALHOU', {'fase': 3, 'ciclo': ciclo, 'saidas': [p.exitcode for p in procs]})
        time.sleep(30 * escala)
        for i in ordem:
            os.sched_setaffinity(0, {nucleos[i][0]})
            t0 = time.monotonic()
            while time.monotonic() - t0 < 1.5 * escala:
                if rajada(0.02, ref)[1]:
                    fim('FALHOU', {'fase': 3, 'nucleo': i, 'erro': 'resultado diferente'})
                time.sleep(0.2)
        os.sched_setaffinity(0, set(todas))
        confere({'fase': 3, 'ciclo': ciclo})
        res['testes'].append({'fase': 3, 'ciclo': ciclo, 'tctl': pico})

    # fase 4: repouso longo e uma rajada em cada nucleo
    res['em_curso'] = {'fase': 4}
    grava()
    time.sleep(300 * escala)
    for i in ordem:
        for c in nucleos[i]:
            os.sched_setaffinity(0, {c})
            if rajada(0.05, ref)[1]:
                fim('FALHOU', {'fase': 4, 'nucleo': i, 'erro': 'resultado diferente'})
    os.sched_setaffinity(0, set(todas))
    time.sleep(3)  # tempo do kernel registrar erro corrigido
    t = confere({'fase': 4})
    res['repouso_fundo'] = {str(c): [fundo(c)[0] - ini[c][0], fundo(c)[1] - ini[c][1]] for c in todas}
    sem = [c for c in todas if res['repouso_fundo'][str(c)][0] <= 0]
    if sem:
        fim('INCONCLUSIVO', f'CPUs que nunca entraram no repouso fundo: {sem}')
    if escala >= 1 and res['avisos']:
        fim('INCONCLUSIVO', res['avisos'])
    res['testes'].append({'fase': 4, 'tctl': t['tctl']})
    fim('PASSOU')


if __name__ == '__main__':
    main()
