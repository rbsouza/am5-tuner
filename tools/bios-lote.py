#!/usr/bin/env python3
"""bios-lote - aplica uma lista de ajustes na BIOS MSI pela busca (Ctrl+F), item a item, e para no F10 SEM confirmar.

Uso:
  tools/bios-lote.py ARQ [--dry-run] [--de N] [--sem-f10]

ARQ, uma linha por item ('#' comenta):
  lista "Nome na BIOS" down*3        busca, foca o resultado, Enter abre o popup, manda as teclas uma a uma, Enter
  num   "Nome na BIOS" 1270          busca, foca o resultado, digita o valor, Enter ('auto' digitado volta a Auto)

Regras (o que funcionou em 12-13/12/2026; a skill msi-mapa tem as contagens):
- O popup abre no valor ATUAL: as teclas contam a partir dele (lista circular: 'up' a partir de Auto vai ao fim).
- Tensao em volts com 3 casas (1.400); SoC numerico = "Override CPU NB/SoC Voltage" (o modo e uma lista).
- tRCD nao existe nesta BIOS: sao dois campos, tRCDRD e tRCDWR.
- A busca precisa achar o nome exato; senao o item e PULADO e o lote para (corrija e retome com --de N).
- Cada item leva ~1 a 1,5 min (a busca da BIOS e lenta). 28 itens ~ 40 min: rode em segundo plano.
- No fim abre o F10 e salva a foto: confira item a item (e o que o preset muda sozinho) e so entao confirme
  com 'tools/bios.py tecla enter --forcar'. Este script nunca confirma o F10.

NAO TESTADO NO HARDWARE como arquivo (13/12/2026): consolida abre.sh/num.sh da sessao, que funcionaram.
Nao valida contra data/limits.json: o lote tem de ser a proposta aceita pelo 'am5 propose'.
"""
import argparse, contextlib, importlib.util, io, json, os, re, shlex, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
_spec = importlib.util.spec_from_file_location('bios', ROOT + '/tools/bios.py')
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)
TECLA = re.compile(r'^(down|up)(\*\d+)?$')


def log(*a):
    print(time.strftime('%H:%M:%S', time.gmtime()), *a, flush=True)


def ler(arq):
    passos = []
    for n, l in enumerate(open(arq), 1):
        l = l.split('#', 1)[0].strip()
        if not l:
            continue
        p = shlex.split(l)
        if p[0] == 'lista' and len(p) >= 3 and all(TECLA.match(t) for t in p[2:]):
            passos.append(('lista', p[1], p[2:], n))
        elif p[0] == 'num' and len(p) == 3:
            passos.append(('num', p[1], p[2], n))
        else:
            sys.exit(f'{arq}:{n}: linha invalida: {l!r} (use: lista "Nome" down*N | num "Nome" VALOR)')
    return passos


def quieto(f, *a):
    """Chama uma funcao do bios.py sem o JSON dela no stdout; erro (die) vira excecao com a mensagem."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            return f(*a)
    except SystemExit:
        raise RuntimeError(buf.getvalue().strip()[:600])


def teclas(specs):
    for s in specs:
        k, _, n = s.partition('*')
        for _ in range(int(n or 1)):
            quieto(B.tecla, k); time.sleep(0.3)


def focar(nome):
    """Busca e devolve quantos 'down' levam ao resultado de nome exato."""
    img, rows, achados = quieto(B.buscar, nome)
    nomes = [a['nome'] for a in achados]
    exatos = [i for i, a in enumerate(achados) if B.norm(a['nome']) == B.norm(nome)]
    if exatos:
        return exatos[0] + 1, nomes
    if len(achados) == 1:
        return 1, nomes
    raise RuntimeError(f'PULADO: busca por {nome!r} achou {nomes}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('arq'); p.add_argument('--dry-run', action='store_true')
    p.add_argument('--de', type=int, default=1, help='comeca no N-esimo item (retomar depois de um PULADO)')
    p.add_argument('--sem-f10', action='store_true')
    a = p.parse_args()
    passos = ler(a.arq)
    for i, (tipo, nome, arg, n) in enumerate(passos, 1):
        if i < a.de:
            continue
        desc = f'[{i}/{len(passos)}] {tipo} {nome} = {" ".join(arg) if tipo == "lista" else arg}'
        if a.dry_run:
            log('dry-run', desc); continue
        try:
            downs, nomes = focar(nome)
            teclas([f'down*{downs}'])
            if tipo == 'lista':
                quieto(B.tecla, 'enter'); time.sleep(1.5)       # abre o popup no valor atual
                teclas(arg)
                quieto(B.tecla, 'enter')
            else:
                quieto(B.tecla, 'texto:' + arg); time.sleep(1)
                quieto(B.tecla, 'enter')
            log('feito', desc, f'(busca: {nomes})')
        except RuntimeError as e:
            log('PAROU', desc, str(e))
            print(json.dumps({'ok': False, 'item': i, 'retome_com': f'--de {i}', 'erro': str(e)}, ensure_ascii=False))
            sys.exit(4)
    if a.dry_run or a.sem_f10:
        return
    try:
        quieto(B.tecla, 'f10'); time.sleep(3)                # F10 funciona na tela de busca; Esc ali pode descartar
        quieto(B.shot)
    except RuntimeError as e:
        log('F10 nao abriu:', e); sys.exit(5)
    log('F10 aberto, NAO confirmado. Foto:', B.TELAS + '/ultima.jpg', '(role com down*4 ou "tools/bios.py revisar LABEL")')


if __name__ == '__main__':
    main()
