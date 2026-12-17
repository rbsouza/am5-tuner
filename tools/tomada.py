#!/usr/bin/env python3
"""Tomada inteligente do servidor pela API REST do Home Assistant (so stdlib).

    tomada.py status
    tomada.py listar                      entidades switch (para achar o entity_id)
    tomada.py on
    tomada.py off   [--forcar]
    tomada.py ciclo [segundos=30] [--forcar]

Config FORA do repo, chmod 600 (ou o caminho em AM5_TOMADA_CONFIG):
    /root/.config/am5-tomada.json
    {"url": "http://127.0.0.1:8123", "token": "...", "entity_id": "switch.xxx"}

Trava: `off` e `ciclo` recusam se o PVE responder a ping, SSH (22) ou web (8006), ou se
nao der para verificar. Silencio NAO prova que esta desligado (ex.: subindo ou desligando,
com disco em uso): olhe a tela pelo KVM antes. --forcar pula a trava.

`ciclo` pode levar ate ~7 min se o religamento falhar. Rode com timeout de 600000 ms. Ele
ignora Ctrl-C/TERM/HUP durante o corte; um kill -9 no meio deixa o servidor SEM energia.
O servidor so volta sozinho com `Restore after AC Power Loss = Power On` na BIOS (Clear CMOS
e F6 apagam isso).

Saida: 0 ok; 1 erro ou recusa; 2 religado, mas o corte nao foi confirmado; 3 NAO religou.

TESTADO (2026-12-13): contra um Home Assistant falso local (status, listar, on, off, ciclo,
falha e repeticao do `on`, corte nao confirmado, trava com alvo vivo e mudo, TERM no meio
do ciclo) e contra o HA real so ate a recusa de token invalido.
NAO TESTADO: qualquer coisa com o token verdadeiro e a tomada Tuya (nomes de entidade,
atraso da nuvem, corte fisico de energia, o servidor voltar sozinho); a trava contra o PVE
real; o religamento com o HA ou a internet caindo de verdade.
"""
import errno
import json
import os
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

PVE_IP = "192.168.1.2"
PVE_PORTAS = (22, 8006)
CONFIG = os.environ.get("AM5_TOMADA_CONFIG", "/root/.config/am5-tomada.json")

PRAZO_CONFIRMA_OFF = 30
PRAZO_CONFIRMA_ON = 20
PRAZO_RELIGAR = 300
REPASSE = 10  # releitura depois do `on`, para pegar um `off` atrasado da nuvem
PASSO = 2
PAUSA = 5

# sem proxy: o token nao pode sair da rede local
_HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class Erro(Exception):
    pass


def log(msg):
    try:
        print(f"{time.strftime('%H:%M:%S')} {msg}", flush=True)
    except OSError:
        pass  # saida fechada nao pode impedir o religamento


def carregar(com_entidade=True):
    try:
        with open(CONFIG) as f:
            cfg = json.load(f)
        modo = os.stat(CONFIG).st_mode
    except FileNotFoundError:
        raise Erro(f"falta o arquivo {CONFIG} (veja o topo de tools/tomada.py)")
    except (OSError, ValueError) as e:
        # nao repetir o conteudo: tem o token
        raise Erro(f"nao li {CONFIG}: {type(e).__name__}")
    if modo & 0o077:
        log(f"AVISO: {CONFIG} legivel por outros; rode chmod 600")
    if not isinstance(cfg, dict) or not cfg.get("url") or not cfg.get("token"):
        raise Erro(f"{CONFIG} precisa de url e token")
    if com_entidade and not str(cfg.get("entity_id", "")).startswith("switch."):
        raise Erro(f"{CONFIG} precisa de entity_id switch.* (ache com: tomada.py listar)")
    return cfg


def api(cfg, caminho, dados=None):
    pedido = urllib.request.Request(
        cfg["url"].rstrip("/") + caminho,
        data=None if dados is None else json.dumps(dados).encode(),
        headers={"Authorization": f"Bearer {cfg['token']}", "Content-Type": "application/json"},
    )
    try:
        with _HTTP.open(pedido, timeout=15) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        motivo = {401: "token recusado", 404: "entidade ou rota inexistente"}.get(e.code, "")
        raise Erro(f"HA respondeu {e.code} em {caminho} {motivo}".rstrip())
    except Exception as e:  # rede, timeout, JSON quebrado
        raise Erro(f"sem resposta do HA em {caminho}: {type(e).__name__}")


def estado(cfg):
    return api(cfg, f"/api/states/{cfg['entity_id']}").get("state")


def chamar(cfg, servico):
    api(cfg, f"/api/services/switch/{servico}", {"entity_id": cfg["entity_id"]})


def exigir_disponivel(cfg):
    atual = estado(cfg)
    if atual not in ("on", "off"):
        raise Erro(f"tomada em estado '{atual}': nao vou mexer")
    return atual


def esperar(cfg, alvo, prazo):
    fim = time.monotonic() + prazo
    while True:
        try:
            if estado(cfg) == alvo:
                return True
        except Exception as e:  # nada pode pular o religamento
            log(str(e))
        if time.monotonic() >= fim:
            return False
        time.sleep(PASSO)


def pve_sinais():
    """Lista de motivos para nao cortar a energia; vazia = PVE mudo."""
    duvida = []
    for _ in range(3):
        try:
            rc = subprocess.run(["ping", "-n", "-c1", "-W1", PVE_IP], timeout=5,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
        except (OSError, subprocess.TimeoutExpired):
            rc = None
        if rc == 0:
            return [f"{PVE_IP} respondeu a ping"]
        if rc != 1:
            duvida = [f"nao consegui pingar {PVE_IP} (problema de rede neste Orange Pi?)"]
    for porta in PVE_PORTAS:
        try:
            socket.create_connection((PVE_IP, porta), timeout=2).close()
            return [f"{PVE_IP} aceitou conexao na porta {porta}"]
        except ConnectionRefusedError:
            return [f"{PVE_IP} recusou a porta {porta}, ou seja, esta ligado"]
        except socket.timeout:
            pass
        except OSError as e:
            if e.errno != errno.EHOSTUNREACH:
                duvida = [f"nao consegui testar {PVE_IP}:{porta} ({e.strerror})"]
    return duvida


def travar(forcar):
    sinais = pve_sinais()
    if not sinais:
        return
    if not forcar:
        raise Erro(f"RECUSADO: {sinais[0]}. Cortar a energia pode corromper o SSD sem espelho. "
                   "Desligue o PVE antes, ou use --forcar se a tela mostrar que ele travou.")
    log(f"--forcar: ignorando que {sinais[0]}")


def religar(cfg):
    fim = time.monotonic() + PRAZO_RELIGAR
    tentativa = 0
    while True:
        tentativa += 1
        try:
            chamar(cfg, "turn_on")
        except Exception as e:
            log(f"on, tentativa {tentativa}: {e}")
        if esperar(cfg, "on", PRAZO_CONFIRMA_ON):
            time.sleep(REPASSE)
            if esperar(cfg, "on", 0):
                log("tomada LIGADA (confirmado)")
                return True
        if time.monotonic() >= fim:
            return False
        log(f"on nao confirmado na tentativa {tentativa}; repetindo")
        time.sleep(PAUSA)


def ciclo(cfg, segundos, forcar):
    exigir_disponivel(cfg)
    travar(forcar)
    sinais = [s for s in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)]
    antigos = [signal.signal(s, signal.SIG_IGN) for s in sinais]
    cortou = False
    try:
        try:
            log("desligando a tomada")
            chamar(cfg, "turn_off")
        except Exception as e:
            log(str(e))  # o comando pode ter chegado mesmo assim: confira o estado
        cortou = esperar(cfg, "off", PRAZO_CONFIRMA_OFF)
        if cortou:
            log(f"tomada desligada; religando em {segundos} s")
            time.sleep(segundos)
        else:
            log("o off nao foi confirmado; religando ja")
    finally:
        religou = religar(cfg)
        for s, antigo in zip(sinais, antigos):
            signal.signal(s, antigo)
    if not religou:
        log("FALHA GRAVE: a tomada NAO religou. O servidor pode estar sem energia. "
            "Rode `tomada.py on` ou ligue pelo app Smart Life.")
        return 3
    if not cortou:
        log("ciclo NAO confirmado: nao conte que o servidor perdeu energia")
        return 2
    log("ciclo concluido")
    return 0


def main(argv):
    forcar = "--forcar" in argv
    args = [a for a in argv if a != "--forcar"]
    cmd = args[0] if args else ""
    extras = args[1:]
    if cmd not in ("status", "listar", "on", "off", "ciclo") or len(extras) > (cmd == "ciclo") \
            or (forcar and cmd not in ("off", "ciclo")):
        print(__doc__.split("Config FORA")[0].strip())
        return 1
    try:
        if cmd == "listar":
            cfg = carregar(com_entidade=False)
            chaves = [e for e in api(cfg, "/api/states") if e["entity_id"].startswith("switch.")]
            for e in chaves:
                print(f"{e['entity_id']}\t{e['state']}\t{e['attributes'].get('friendly_name', '')}")
            if not chaves:
                print("nenhuma entidade switch: falta adicionar a integracao Tuya?")
            return 0
        if cmd == "ciclo":
            try:
                segundos = int(extras[0]) if extras else 30
            except ValueError:
                raise Erro("segundos precisa ser um numero inteiro")
            if not 5 <= segundos <= 600:
                raise Erro("segundos fora de 5..600")
        cfg = carregar()
        if cmd == "status":
            sinais = pve_sinais()
            print(f"tomada {cfg['entity_id']}: {estado(cfg)}")
            print(f"PVE: {sinais[0] if sinais else 'sem resposta a ping, 22 e 8006'}")
            return 0
        if cmd == "on":
            return 0 if religar(cfg) else 3
        if cmd == "off":
            exigir_disponivel(cfg)
            travar(forcar)
            chamar(cfg, "turn_off")
            if not esperar(cfg, "off", PRAZO_CONFIRMA_OFF):
                raise Erro("off NAO confirmado; confira com `tomada.py status`")
            log("tomada DESLIGADA (confirmado)")
            return 0
        return ciclo(cfg, segundos, forcar)
    except Erro as e:
        print(e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
