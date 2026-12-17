#!/bin/bash
# Uso (LXC pve-bench; limite de RAM do CT): memstress.sh <rotulo> [duracao_s=3600] [GB=100]
# Para no 1o erro de RAM/kernel, DIMM >= 60C. Restaura hugepages ao sair.
cd /opt/bench/results || exit 1
D=${2:-3600}; G=${3:-4}; T=$(date +%Y%m%dT%H%M%S)
L=memstress-$1-$T.log; C=memstress-$1-$T.temps.csv; S=memstress-$1.status
HP=$(cat /proc/sys/vm/nr_hugepages); BOOT=$(date +%s)
P=
fim(){ [ -n "$P" ] && kill -INT $P 2>/dev/null && wait $P; echo "hugepages restauradas: $(cat /proc/sys/vm/nr_hugepages)/$HP" >> $S; echo "FIM $(date +%T)" >> $S; }
trap fim EXIT; trap 'echo "INTERROMPIDO" >> $S; exit 1' INT TERM
echo "INICIO $(date +%T) dur=${D}s ${G}G log=$L" > $S; sync $S
[ -w /proc/sys/vm/nr_hugepages ] && echo 0 > /proc/sys/vm/nr_hugepages; sync; sleep 3
A=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
[ $A -lt $((G+1)) ] && { echo "ABORTADO: so ${A}G disponiveis" >> $S; exit 1; }
stress-ng --vm 32 --vm-bytes ${G}G --vm-keep --verify --abort --oomable --timeout ${D}s --metrics > $L 2>&1 &
P=$!
echo "seg,dimm_max_C,tctl_C" > $C; MAX=0
while kill -0 $P 2>/dev/null; do
  d=$(for h in /sys/class/hwmon/hwmon*; do [ "$(cat $h/name)" = spd5118 ] && cat $h/temp1_input; done | sort -n | tail -1); d=$((d/1000))
  t=$(for h in /sys/class/hwmon/hwmon*; do [ "$(cat $h/name)" = k10temp ] && cat $h/temp1_input; done); t=$((t/1000))
  [ $d -gt $MAX ] && MAX=$d; echo "$(( $(date +%s)-BOOT )),$d,$t" >> $C
  k=$(dmesg 2>/dev/null | grep -ciE 'oops|general protection|hardware error|BUG:|out of memory')
  if grep -q 'fail:' $L; then R="FALHOU: erro de memoria"; break; fi
  if [ $k -gt 0 ]; then R="FALHOU: erro no kernel"; break; fi
  if [ $d -ge 60 ]; then R="PARADO: DIMM ${d}C"; break; fi
  sleep 10
done
if [ -z "$R" ]; then wait $P; rc=$?; P=; E=$(( $(date +%s)-BOOT ))
  if [ $rc -eq 0 ] && ! grep -q 'fail:' $L && [ $E -ge $D ]; then R="PASSOU"; else R="FALHOU: stress-ng rc=$rc em ${E}s"; fi; fi
echo "RESULTADO $R | $(( $(date +%s)-BOOT ))s | DIMM max ${MAX}C" >> $S
