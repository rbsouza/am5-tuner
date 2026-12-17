#!/usr/bin/env python3
"""kvm - acoes cruas no One-KVM e entrada na BIOS, sem gastar tokens com imagem.

  acao 'JSON'                      lista de acoes do one_kvm_execute_actions (valida o formato antes de enviar)
  clicar X Y [--duplo]             mouse em fracao da tela (0..1): move, espera, move 1 px, clica (a BIOS MSI atrasa
                                   um passo: clique sem mover antes cai na posicao ANTERIOR do ponteiro)
  destravar                        reinicia o one-kvm.service (imagem presa em barras/sem-sinal, ou HID 'eshutdown')
                                   e devolve tela + estado do USB gadget (UDC)
  entrar-bios [--ssh IP | --sem-reboot] [--timeout S]
                                   padrao: Ctrl+Alt+Del (do GRUB do pendrive ou do console do live) e Delete sem parar
                                   ate a BIOS. --ssh IP: reinicia o live por ssh em vez do Ctrl+Alt+Del. --sem-reboot:
                                   depois de './bin/am5 reboot-bios' (PVE). O one-kvm so e reiniciado se o HID ficar
                                   mudo 25 s (nunca por sem-sinal). rc 0 BIOS; 2 caiu no GRUB do live; 3 tempo esgotado

Formato das acoes (o One-KVM recusa o resto):
  {"type":"keypress","keys":["ctrl","alt","delete"]}   keys e LISTA; "key" nao existe
  {"type":"click","x":0.5,"y":0.5}                     click/move exigem x,y (fracao 0..1)
  {"type":"type","text":"abc"}   {"type":"wait","ms":1500}   wait <= 5000 ms   {"type":"scroll","x":..,"y":..,"vertical_steps":N}
  Ate 32 acoes por lote e < 30 s por lote.

NAO TESTADO NO HARDWARE como arquivo unico (13/12/2026). entrar-bios reproduz entra-bios2.py, verificado no
hardware em 13/12 ~04:20; acao/clicar vem do act.py da sessao. Saida em JSON; usa a configuracao do MCP via tools/bios.py.
"""
import argparse, contextlib, importlib.util, io, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
_spec = importlib.util.spec_from_file_location('bios', ROOT + '/tools/bios.py')
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

TIPOS = {'click', 'double_click', 'move', 'drag', 'scroll', 'type', 'keypress', 'wait'}


def out(**k):
    print(json.dumps({'ok': True, **k}, ensure_ascii=False, indent=1))


def die(msg, code=1, **k):
    print(json.dumps({'ok': False, 'erro': msg, **k}, ensure_ascii=False, indent=1)); sys.exit(code)


def sh(cmd, t=120):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=ROOT, timeout=t).stdout


def validar(acts):
    if not isinstance(acts, list) or not acts:
        die('acoes: precisa ser uma lista JSON nao vazia')
    norm = []
    for i, a in enumerate(acts):
        t = a.get('type')
        if t not in TIPOS:
            die(f'acao {i}: type invalido {t!r}; use um de {sorted(TIPOS)}')
        if t == 'keypress' and not isinstance(a.get('keys'), list):
            die(f'acao {i}: keypress exige "keys": [..] (lista), nao "key"')
        if t in ('click', 'double_click', 'move', 'scroll') and not ('x' in a and 'y' in a):
            die(f'acao {i}: {t} exige x e y (fracao 0..1)')
        if t == 'wait':
            ms = int(a.get('ms', 0))
            while ms > 5000:                                   # o One-KVM recusa wait > 5000 ms
                norm.append({'type': 'wait', 'ms': 5000}); ms -= 5000
            norm.append({'type': 'wait', 'ms': ms}); continue
        norm.append(a)
    if len(norm) > 32:
        die(f'{len(norm)} acoes: o limite e 32 por lote; divida')
    return norm


def enviar(acts, timeout=60):
    B.kvm('one_kvm_execute_actions', {'actions': validar(acts)}, False, timeout=timeout)


def tela():
    """tipo da tela; 'bios' so se o estado tambem for da BIOS (o menu GRUB do live ja foi lido como 'bios')."""
    with contextlib.redirect_stdout(io.StringIO()):
        img, rows, tipo, est = B._ver4()
    txt = ' '.join(r['texto'] for r in rows)
    if tipo == 'bios' and (not str(est).startswith('bios_') or 'Live system' in txt or 'GRUB' in txt):
        return 'grub?' if 'GRUB' in txt or 'Live system' in txt else 'bios?'
    return tipo


def udc():
    return sh('cat /sys/class/udc/*/state 2>/dev/null').strip()


def destravar():
    sh('systemctl restart one-kvm.service'); time.sleep(12)
    return tela()


def entrar_bios(ip, sem_reboot, timeout):
    """Logica de entra-bios2.py (verificada no hardware em 13/12 ~04:20; a versao anterior falhou 3x):
    reboot (Ctrl+Alt+Del, ou ssh ao live, ou nenhum se ja houve am5 reboot-bios) e Delete SEM PARAR.
    O one-kvm so e reiniciado se o HID ficar mudo por 25 s; NUNCA por 'sem-sinal' (reiniciar no sem-sinal do POST
    perde a janela do Delete). A tela e lida numa thread, sem interromper o Delete."""
    import glob, threading
    def udc_():
        return ','.join(open(f).read().strip() for f in glob.glob('/sys/class/udc/*/state'))
    def envia(acts):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                B.kvm('one_kvm_execute_actions', {'actions': acts}, False, timeout=40)
            return True
        except SystemExit:
            return False
    visto = ['']
    def olhar():
        r = sh('tools/bios.py tela 2>/dev/null')
        t = [l.strip() for l in r.splitlines() if '"tela"' in l]
        visto[0] = (t[0] if t else '') + (' GRUB-LIVE' if 'Live system' in r or 'Live Boot Menu' in r else '')
    if ip:
        sh(f'ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null '
           f'-i keys/am5_ed25519 root@{ip} systemctl reboot', 30)
    elif not sem_reboot:
        # Ctrl+Alt+Del so no GRUB/console do live: com o PVE no ar isso contornaria o am5-hostctl
        if sh('ping -c1 -W2 192.168.1.2 >/dev/null 2>&1 && echo ok').strip():
            die('PVE no ar (192.168.1.2 responde): use ./bin/am5 reboot-bios e depois entrar-bios --sem-reboot')
        olhar()
        live = sh('for h in 192.168.1.119 192.168.1.120 192.168.1.129; do ping -c1 -W2 $h >/dev/null 2>&1 && { echo ok; break; }; done').strip()
        if not live and 'GRUB-LIVE' not in visto[0]:
            die('nao vejo o live (.119/.120/.129 mudos) nem o GRUB do pendrive: nao mando Ctrl+Alt+Del as cegas',
                tela=visto[0])
        envia([{'type': 'keypress', 'keys': ['ctrl', 'alt', 'delete']}])
    dels = [x for _ in range(4) for x in ({'type': 'keypress', 'keys': ['delete']}, {'type': 'wait', 'ms': 300})]
    ini, mudo, n, th, reinicios, traj = time.time(), None, 0, None, 0, []
    while time.time() - ini < timeout:
        ok = envia(dels); n += 1
        if ok:
            mudo = None
        else:
            mudo = mudo or time.time(); time.sleep(0.7)
            if time.time() - mudo > 25:
                sh('systemctl restart one-kvm.service'); reinicios += 1; time.sleep(4); mudo = None
        if th is None or (not th.is_alive() and n % 8 == 0):
            seg = int(time.time() - ini)
            if visto[0] and (not traj or traj[-1][1] != visto[0]):
                traj.append((seg, visto[0]))
            if '"bios"' in visto[0] and 'GRUB-LIVE' not in visto[0]:
                return out(tela='bios', segundos=seg, reinicios_one_kvm=reinicios, trajeto=traj)
            if 'GRUB-LIVE' in visto[0] and seg > 40:
                die('caiu no GRUB do pendrive (Delete nao pegou): repita entrar-bios (Ctrl+Alt+Del a partir do GRUB funciona)',
                    2, trajeto=traj)
            th = threading.Thread(target=olhar, daemon=True); th.start()
    die('tempo esgotado sem BIOS; visor parado (64/65) = travamento de POST: skill am5-recovery', 3,
        trajeto=traj, reinicios_one_kvm=reinicios, udc=udc_())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='c', required=True)
    s.add_parser('acao').add_argument('json')
    x = s.add_parser('clicar'); x.add_argument('x', type=float); x.add_argument('y', type=float)
    x.add_argument('--duplo', action='store_true')
    s.add_parser('destravar')
    x = s.add_parser('entrar-bios'); x.add_argument('--ssh', metavar='IP'); x.add_argument('--sem-reboot', action='store_true')
    x.add_argument('--timeout', type=int, default=600)
    a = p.parse_args()
    if a.c == 'acao':
        try:
            acts = json.loads(a.json)
        except ValueError as e:
            die(f'JSON invalido: {e}')
        enviar(acts); out(enviadas=len(acts))
    elif a.c == 'clicar':
        if not (0 <= a.x <= 1 and 0 <= a.y <= 1):
            die('x e y sao fracoes da tela (0..1)')
        enviar([{'type': 'move', 'x': a.x, 'y': a.y}, {'type': 'wait', 'ms': 1500},
                {'type': 'move', 'x': min(1, a.x + 0.0005), 'y': min(1, a.y + 0.0005)}, {'type': 'wait', 'ms': 1500},
                {'type': 'double_click' if a.duplo else 'click', 'x': a.x, 'y': a.y}, {'type': 'wait', 'ms': 2500}])
        out(clicou=[a.x, a.y], tela=tela(), foto=B.TELAS + '/ultima.jpg')
    elif a.c == 'destravar':
        t = destravar(); out(tela=t, udc=udc())
    elif a.c == 'entrar-bios':
        entrar_bios(a.ssh, a.sem_reboot, a.timeout)


if __name__ == '__main__':
    main()
