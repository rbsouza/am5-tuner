#!/bin/sh
# Uso: tools/live/subir.sh <label> [perfis...]        (padrao: bench quick)
#      tools/live/subir.sh --ja-no-ar <label> [perfis] (live ja de pe com o kit instalado: so mede)
# Depois do F10 com boot #1 = pendrive: espera o GRUB do live, Enter, espera o login automatico, digita a instalacao
# do kit (no console do DEBIAN LIVE, nunca no do PVE), confere a velocidade da RAM e roda os perfis (para no 1o que
# falhar). Versao de tools/live/boot.sh com o que faltou nele em 12-13/12:
#  - o GRUB do pendrive nao tem tempo limite e o KVM muitas vezes nao mostra a imagem: depois de ~6 min sem ver o
#    menu, manda Enter as cegas (so o GRUB do live e esperado aqui: NVMe fica desabilitado no boot);
#  - so digita a instalacao se o PVE (192.168.1.2) NAO responder e a tela/ping indicar o live.
# NAO TESTADO NO HARDWARE (13/12/2026). Saida: "live no ar" + linhas do live.py; rc 2..5 = onde parou.
cd "$(dirname "$(readlink -f "$0")")/../.." || exit 1
ja=; [ "$1" = "--ja-no-ar" ] && { ja=1; shift; }
label=$1; [ -n "$label" ] || { echo "uso: $0 [--ja-no-ar] <label> [perfis...]"; exit 1; }
shift; [ $# -eq 0 ] && set -- bench quick
IP=192.168.1.119; PVE=192.168.1.2
tela() { tools/bios.py tela 2>/dev/null; }
pinga() { ping -c1 -W2 "$1" >/dev/null 2>&1; }
esperar() { # regex, tentativas de ~10 s; reinicia o KVM quando a imagem fica presa
  i=0
  while [ $i -lt "$2" ]; do
    tela | grep -qE "$1" && return 0
    i=$((i+1)); [ $((i % 9)) -eq 0 ] && systemctl restart one-kvm.service
    sleep 10
  done
  return 1
}
if [ -z "$ja" ]; then
  if ! esperar 'Live system' 36; then
    pinga $PVE && { echo "PVE-SUBIU: o boot nao foi pelo pendrive (confira a ordem de boot) $(date -u +%T)"; exit 2; }
    if tela | grep -qiE 'fTPM|TPM|Press'; then echo "PERGUNTA NA TELA (fTPM? a resposta e N): nao mando Enter $(date -u +%T)"; exit 2; fi
    echo "GRUB nao visto (imagem presa?): Enter as cegas $(date -u +%T)"
  fi
  tools/bios.py tecla enter --forcar >/dev/null 2>&1
  if ! esperar 'automatic login|user@debian|ABSOLUTELY' 15; then
    sleep 30; pinga $IP || { echo "SEM-LOGIN: live nao visto nem pingando; nao digito as cegas $(date -u +%T)"; exit 3; }
  fi
  if pinga $PVE; then echo "PVE-NO-AR: nao digito nada no console do PVE $(date -u +%T)"; exit 3; fi
  sleep 5
  python3 -I - <<'E'
import importlib.util
s = importlib.util.spec_from_file_location('b', 'tools/bios.py'); b = importlib.util.module_from_spec(s); s.loader.exec_module(b)
b.kvm('one_kvm_execute_actions', {'actions': [{'type': 'type', 'text': 'sudo mount /dev/disk/by-label/AM5 /mnt && sudo sh /mnt/kit/setup.sh'},
      {'type': 'wait', 'ms': 1000}, {'type': 'keypress', 'keys': ['enter']}]}, False, timeout=60)
E
fi
kh=$(mktemp); ok=
for i in $(seq 1 24); do
  sleep 10
  v=$(ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=no -o UserKnownHostsFile="$kh" -i keys/am5_ed25519 \
      root@$IP "dmidecode -t 17 | grep -m1 'Configured Memory Speed'" 2>/dev/null) && { ok=1; break; }
done
rm -f "$kh"
[ -n "$ok" ] || { echo "SEM-SSH $(date -u +%T) (live sem kit? rode de novo com a tela visivel)"; exit 4; }
echo "live no ar $(date -u +%T) | $v"
for p in "$@"; do
  rm -f "runs/live-$label/.known_hosts"
  out=$(python3 tools/live/live.py $IP "$p" "$label" 2>&1); echo "$out"
  echo "$out" | grep -qE "$p (PASSOU|MEDIDO)" || exit 5
done
