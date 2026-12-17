#!/bin/sh
# Uso: boot.sh <label> [perfis...]  — depois do F10/reboot: espera o GRUB do pendrive, sobe o live,
# instala o kit, confere a velocidade da RAM e roda os perfis (padrao: bench quick). Para no 1o que falhar.
cd "$(dirname "$(readlink -f "$0")")/../.." || exit 1
label=$1; shift; [ $# -eq 0 ] && set -- bench quick
# o DHCP pode mudar o IP do live (ex.: apos queda de energia): tenta os candidatos
IPS=${IPS:-"$(sh tools/live/achar-ip.sh) 192.168.1.119 192.168.1.120"}
tela() { tools/bios.py tela 2>/dev/null; }
esperar() { # regex, tentativas; reinicia o KVM quando a imagem fica presa
  i=0
  while [ $i -lt "$2" ]; do
    r=$(tela); echo "$r" | grep -qE "$1" && return 0
    i=$((i+1)); [ $((i % 9)) -eq 0 ] && systemctl restart one-kvm.service
    sleep 10
  done
  return 1
}
digitar() {
  python3 -I - "$1" <<'E'
import importlib.util, sys
s = importlib.util.spec_from_file_location('b', 'tools/bios.py'); b = importlib.util.module_from_spec(s); s.loader.exec_module(b)
b.kvm('one_kvm_execute_actions', {'actions': [{'type': 'type', 'text': sys.argv[1]}, {'type': 'wait', 'ms': 1000},
      {'type': 'keypress', 'keys': ['enter']}]}, False, timeout=60)
E
}
esperar 'Live system' 90 || { echo "SEM-GRUB $(date -u +%T)"; tela | grep '"tela"'; exit 2; }
tools/bios.py tecla enter --forcar >/dev/null 2>&1
esperar 'automatic login|user@debian|ABSOLUTELY' 40 || { echo "SEM-LOGIN $(date -u +%T)"; exit 3; }
sleep 5
digitar 'sudo mount /dev/disk/by-label/AM5 /mnt && sudo sh /mnt/kit/setup.sh'
kh=$(mktemp); ok=
for i in $(seq 1 24); do
  sleep 10
  for IP in $IPS; do
    v=$(ssh -o BatchMode=yes -o ConnectTimeout=5 -o StrictHostKeyChecking=no -o UserKnownHostsFile="$kh" -i keys/am5_ed25519 \
        root@$IP "dmidecode -t 17 | grep -m1 'Configured Memory Speed'" 2>/dev/null) && { ok=1; break; }
  done
  [ -n "$ok" ] && break
done
rm -f "$kh"
[ -n "$ok" ] || { echo "SEM-SSH $(date -u +%T)"; exit 4; }
echo "live no ar $(date -u +%T) | $IP | $v"
for p in "$@"; do
  rm -f "runs/live-$label/.known_hosts"
  out=$(python3 tools/live/live.py $IP "$p" "$label" 2>&1); echo "$out"
  echo "$out" | grep -qE "$p (PASSOU|MEDIDO)" || exit 5
done
