#!/bin/bash
# Uso (no host PVE): ./membench.sh <rotulo> [referencia.csv]
# 5 repeticoes de cada metrica; compara mediana e faixa com a referencia.
cd /opt/bench/results || exit 1
OUT=mem-$1-$(date +%Y%m%dT%H%M%S).csv
export OMP_PROC_BIND=true
lat(){ GLIBC_TUNABLES=glibc.malloc.hugetlb=1 taskset -c $1 /opt/bench/bin/lat 1024 | awk '{print $2}'; }
echo "host: $(cat /sys/class/dmi/id/bios_version) cargaHost=$(cut -d" " -f1-3 /proc/loadavg)"
for i in 1 2 3 4 5; do
  echo "leitura_GBs,$(OMP_NUM_THREADS=16 taskset -c 0-15 /opt/bench/bin/rw | awk '{print $2}')"
  echo "triad_MBs,$(OMP_NUM_THREADS=32 /opt/bench/bin/stream | sed 's/.*triad *\([0-9]*\).*/\1/')"
  echo "latCCD0_ns,$(lat 0)"
  echo "latCCD1_ns,$(lat 8)"
done > $OUT
stats(){ grep "^$2," $1 | cut -d, -f2 | sort -g | awk '{v[NR]=$1}END{print v[int((NR+1)/2)],v[1],v[NR]}'; }
for m in leitura_GBs triad_MBs latCCD0_ns latCCD1_ns; do
  read med lo hi <<<"$(stats $OUT $m)"
  line="$m mediana=$med faixa=$lo..$hi"
  if [ -n "$2" ]; then
    read rm rl rh <<<"$(stats $2 $m)"
    line+=" $(awk -v m=$med -v l=$lo -v h=$hi -v rm=$rm -v rl=$rl -v rh=$rh -v n=$m 'BEGIN{d=(m-rm)/rm*100; good=(n~/_ns/)?-d:d
      v="empate"; if((l>rh||h<rl)&&(good>2))v="MELHOR"; if((l>rh||h<rl)&&(good<-2))v="PIOR"; printf "ref=%s delta=%+.1f%% %s",rm,d,v}')"
  fi
  echo "$line"
done
echo "erros no kernel: $(journalctl -k -b | grep -ciE 'oops|general protection|hardware error')"
echo "salvo: /opt/bench/results/$OUT"
