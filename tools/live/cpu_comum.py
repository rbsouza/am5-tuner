"""Funcoes comuns aos testes de CPU do live: sensores e erros de hardware no kernel."""
import glob
import re
import subprocess

# erros novos no kernel que reprovam uma rodada (\b evita casar "debug:")
ERRO_KERNEL = re.compile(r'hardware error|machine check|\bmce:|\bedac\b.*\berror|segfault|\btraps:|'
                         r'general protection|\bbug:|\boops\b|lockup', re.I)


def ler(p):
    with open(p) as f:
        return f.read().strip()


def temps():
    """tctl e dimm em C; a chave some se o sensor nao existir."""
    t = {}
    for h in glob.glob('/sys/class/hwmon/hwmon*'):
        try:
            n = ler(h + '/name')
            if n == 'spd5118':
                t['dimm'] = max(t.get('dimm', 0), int(ler(h + '/temp1_input')) / 1000)
            elif n == 'k10temp':
                t['tctl'] = int(ler(h + '/temp1_input')) / 1000
        except (OSError, ValueError):
            pass
    return t


def preparar_kernel():
    """Zera o dmesg (live descartavel) e faz o kernel consultar erros corrigidos a cada 1 s (padrao 300 s)."""
    subprocess.run(['dmesg', '-C'], check=True)
    for f in glob.glob('/sys/devices/system/machinecheck/machinecheck*/check_interval'):
        try:
            with open(f, 'w') as h:
                h.write('1')
        except OSError:
            pass


def erros_kernel():
    """Linhas de erro desde preparar_kernel(). Falha ao ler o dmesg levanta excecao (nao vira zero erros)."""
    d = subprocess.run(['dmesg'], capture_output=True, text=True, check=True).stdout
    return [l for l in d.splitlines() if ERRO_KERNEL.search(l)]

# falha na saida do stress-ng/y-cruncher; "failed: 0" e "skipped: 0" sao rodada boa
SAIDA_RUIM = re.compile(r'\bfail(ed|ure)?\b(?!: *0\b)|mismatch|exception encountered|skipped: *[1-9]|unsuccessful', re.I)
