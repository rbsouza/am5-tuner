#!/bin/sh
# Janela longa de estabilidade da CPU (~7 h), num unico boot do live. Para na primeira fase que falhar.
# Uso: tools/janela_longa.sh <label-base>      ex.: tools/janela_longa.sh cpu-w1
# Ordem: bench completo, ocioso x5 (onde o CO costuma falhar), por nucleo, RAM+CPU (live.py full).
# Resultados: runs/<label>-*/ ; resumo em runs/<label>-janela.log
set -u
cd /root/pve || exit 1
B=${1:?falta o label-base}
case $B in *[!A-Za-z0-9._-]*) echo LABEL-INVALIDO; exit 1;; esac
LOG=runs/$B-janela.log
O="-o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -i keys/am5_ed25519"

nota() { echo "$(date -u +%FT%TZ) $*" | tee -a "$LOG"; }
ip=; for c in $(sh tools/live/achar-ip.sh); do ssh $O root@$c 'test -d /opt/bench' 2>/dev/null && { ip=$c; break; }; done
[ -n "$ip" ] || { echo "live nao encontrado"; exit 2; }
boot() { ssh $O root@$ip 'cat /proc/sys/kernel/random/boot_id' 2>/dev/null; }
BOOT0=$(boot); [ -n "$BOOT0" ] || { echo "sem boot_id"; exit 2; }
nota "inicio base=$B ip=$ip boot_id=$BOOT0"

fase() {  # fase <nome> <comando...>
  nome=$1; shift
  nota "FASE $nome: comeca"
  "$@" >> "runs/$B-janela.$nome.txt" 2>&1; rc=$?
  b=$(boot)
  if [ "$b" != "$BOOT0" ]; then nota "FASE $nome: boot_id MUDOU ($b) - reinicio durante o teste"; exit 5; fi
  if [ $rc -ne 0 ]; then nota "FASE $nome: REPROVOU (rc=$rc), ver runs/$B-janela.$nome.txt"; exit 4; fi
  nota "FASE $nome: passou"
}

fase bench   sh tools/live/medir_cpu.sh $B-bench bench
fase ocioso  sh tools/live/medir_cpu.sh $B-ocioso ocioso 5
fase nucleos sh tools/live/medir_cpu.sh $B-nucleos nucleos 30
fase ram     sh -c "python3 tools/live/live.py $ip full $B-full 90 | tee -a runs/$B-janela.ram.out | grep -q ' PASSOU'"
nota "JANELA COMPLETA: passou em todas as fases, mesmo boot_id"
