#!/bin/sh
# Uso: medir_cpu.sh <label> [bench|nucleos|ocioso] [rapido|seg|escala]  — espera o live, copia os testes, roda um e traz o resultado.
# Saida: 0 = MEDIDO/PASSOU; qualquer outra coisa nao vale como resultado.
set -u
cd /root/pve || exit 1
L=${1:?falta o label}; TIPO=${2:-bench}; SEG=${3:-}
case $SEG in rapido) ;; *[!0-9.]*) echo SEG-INVALIDO; exit 1;; esac
case $L in *[!A-Za-z0-9._-]*) echo LABEL-INVALIDO; exit 1;; esac
case $TIPO in bench) PRE=cpu;; nucleos) PRE=nucleos;; ocioso) PRE=ocioso;; *) echo TIPO-INVALIDO; exit 1;; esac
S=$(mktemp -d); trap 'rm -rf "$S"' EXIT
O="-o BatchMode=yes -o ConnectTimeout=5 -o StrictHostKeyChecking=no -o UserKnownHostsFile=$S/kh -i keys/am5_ed25519"

digitar() {
  python3 -I - "$1" <<'P'
import importlib.util, sys
s = importlib.util.spec_from_file_location('b', 'tools/bios.py'); b = importlib.util.module_from_spec(s); s.loader.exec_module(b)
b.kvm('one_kvm_execute_actions', {'actions': [{'type': 'type', 'text': sys.argv[1]}, {'type': 'wait', 'ms': 1000},
      {'type': 'keypress', 'keys': ['enter']}]}, False, timeout=60)
P
}
achar() { for IP in $(sh tools/live/achar-ip.sh); do ssh $O root@$IP 'test -d /opt/bench' 2>/dev/null && { echo $IP; return; }; done; }

ip=$(achar)
if [ -z "$ip" ]; then
  ok=
  for i in $(seq 1 36); do
    sleep 10; r=$(tools/bios.py tela 2>/dev/null)
    echo "$r" | grep -qiE 'proxmox' && { echo "TELA-DO-PVE: nao mando tecla"; exit 4; }
    echo "$r" | grep -qE 'automatic login|user@debian|ABSOLUTELY' && { ok=1; break; }
    if [ $i -ge 6 ] && echo "$r" | grep -qE '"tela": "preta"|Live system'; then tools/bios.py tecla enter --forcar >/dev/null 2>&1; fi
  done
  [ -n "$ok" ] || { echo SEM-LIVE; exit 2; }
  digitar 'sudo mount /dev/disk/by-label/AM5 /mnt && sudo sh /mnt/kit/setup.sh'
  for i in $(seq 1 30); do sleep 8; ip=$(achar); [ -n "$ip" ] && break; done
fi
[ -n "$ip" ] || { echo SEM-SSH; exit 2; }

scp -q $O tools/live/cpu_comum.py tools/live/cpu_bench.py tools/live/cpu_nucleos.py tools/live/cpu_ocioso.py root@$ip:/opt/bench/bin/ || { echo SCP-FALHOU; exit 3; }
ssh $O root@$ip "dmidecode -t 17 | grep -m1 -E 'Configured Memory Speed: [0-9]'; modprobe intel_rapl_msr
  systemctl reset-failed cpu-teste 2>/dev/null; rm -f /opt/bench/results/$PRE-$L.json
  systemd-run --unit=cpu-teste --collect python3 /opt/bench/bin/cpu_$TIPO.py $L $SEG" || { echo NAO-DISPAROU; exit 3; }

# no teste de ocioso, olhar de minuto em minuto: cada SSH acorda nucleos
PASSO=10; [ $TIPO = ocioso ] && PASSO=60
mkdir -p runs/$L
sem=0; fim=
for i in $(seq 1 540); do          # ate 90 min (9 h no ocioso, na pratica nunca)
  sleep $PASSO
  scp -q $O root@$ip:/opt/bench/results/$PRE-$L.json runs/$L/andamento.json 2>/dev/null
  if a=$(ssh $O root@$ip 'systemctl is-active cpu-teste; true' 2>/dev/null); then
    sem=0; [ "$a" = active ] || [ "$a" = activating ] || { fim=1; break; }
  else
    sem=$((sem+1)); [ $sem -ge 6 ] && { echo "CAIU: live sem resposta durante o teste (trava ou reinicio)"; grep -A4 em_curso runs/$L/andamento.json; exit 5; }
  fi
done
[ -n "$fim" ] || { echo PRAZO-ESGOTADO; exit 6; }

rm -f runs/$L/andamento.json
scp -q $O root@$ip:/opt/bench/results/$PRE-$L.json runs/$L/ || { echo SEM-RESULTADO; exit 3; }
python3 - runs/$L/$PRE-$L.json <<'P'
import json, sys
r = json.load(open(sys.argv[1]))
print(r['status'], r.get('motivo') or '', r.get('falhas') or '', r.get('avisos') or '')
if 'cpu-' in sys.argv[1].rsplit('/', 1)[1][:4]:
    for t in r['testes']:
        print(f"{t['teste']:22} {t.get('yc_seg') or t.get('bogo_s') or '-'} W {t['w_med']}/{t['w_max']} "
              f"MHz {t['mhz_max']}/{t['mhz_med']} Tctl {t['tctl_max']} rc {t['rc']}")
elif 'ocioso-' in sys.argv[1].rsplit('/', 1)[1][:7]:
    print(len(r['testes']), 'etapas; rajadas fase 1:', sum(t.get('rajadas', 0) for t in r['testes']), 'tctl max', max((t['tctl'] for t in r['testes']), default=None))
else:
    print(len(r['testes']), 'cargas; menor mhz_max int64:', min((t['mhz_max'] for t in r['testes'] if t['carga'] == 'int64'), default=None))
sys.exit(r['status'] not in ('MEDIDO', 'PASSOU'))
P
