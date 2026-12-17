#!/bin/bash
# Recria o LXC pve-bench (9501) no PVE. Uso: PVE_KEY=<chave root do PVE> ct/provision.sh [VMID=9501] [IP=192.168.1.173]
# So cria (aborta se o VMID ja existir). Nao apaga nada. Precisa de chave com shell root no PVE (a do am5-tuner nao serve).
set -euo pipefail
ID=${1:-9501}; IP=${2:-192.168.1.173}
R=$(cd "$(dirname "$0")/.." && pwd)
KEY=${PVE_KEY:-$HOME/.ssh/id_ed25519}; PVE=${PVE_HOST:-root@192.168.1.2}
TPL=debian-12-standard_12.12-1_amd64.tar.zst
SHA=50c85eaaece677a3ebe01cc909b83872e9da2a22c29ae652838afce71e83222fdf40f6accecd7d52b180e912fc1f85ecdf7b3fc4d3027da4d865e509a9e76597
O="-i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=accept-new"
H="ssh $O $PVE"; C="ssh $O root@$IP"

$H "! pct status $ID >/dev/null 2>&1" || { echo "CT $ID ja existe"; exit 1; }
# template avulso (storage local/bulk fora do ar)
$H "mkdir -p /root/tpl; cd /root/tpl; [ -f $TPL ] || curl -fsSLO http://download.proxmox.com/images/system/debian-12-standard_$(echo $TPL | cut -d_ -f2-); echo '$SHA  $TPL' | sha512sum -c"
scp -q $O $KEY.pub $PVE:/root/tpl/assistente.pub
$H "pct create $ID /root/tpl/$TPL --hostname pve-bench --unprivileged 1 --ostype debian --memory 6144 --swap 0 \
  --rootfs local-zfs:6 --net0 name=eth0,bridge=vmbr2,gw=192.168.1.1,ip=$IP/24 --nameserver 192.168.1.1 --onboot 1 \
  --ssh-public-keys /root/tpl/assistente.pub --tags managed-by-assistente-vm \
  --description 'Benchmark e captura de BIOS do PVE. Acesso so por SSH. managed-by-assistente-vm' \
  --mp0 /sys/firmware/efi/efivars,mp=/host/efivars,ro=1 && pct start $ID"
for i in $(seq 20); do $C true 2>/dev/null && break; sleep 2; done
$C 'export DEBIAN_FRONTEND=noninteractive; apt-get update -qq && apt-get install -y -qq --no-install-recommends stress-ng stressapptest sysbench fio gcc libc6-dev zstd xz-utils p7zip-full jq curl ca-certificates lm-sensors python3 numactl procps >/dev/null; mkdir -p /opt/bench/{src,bin,results,yc}
# sem nesting o logind nao sobe e cada login SSH espera ate 25 s por ele
systemctl mask systemd-logind.service dbus-org.freedesktop.login1.service 2>/dev/null; pam-auth-update --remove systemd
cd /opt/bench/yc && curl -fsSL -o yc.tar.xz https://github.com/Mysticial/y-cruncher/releases/download/v0.8.7.9547/y-cruncher.v0.8.7.9547-static.tar.xz && echo "e22ff344f42763520d2331f19ed6177f3a7c78ac5bd462e9c060c38267181490  yc.tar.xz" | sha256sum -c && tar xf yc.tar.xz --strip-components=1 && rm yc.tar.xz'

B=$(mktemp -d); trap 'rm -rf $B' EXIT
cp "$R/ct/bench/src/"*.c "$R/ct/bench/bin/"* "$R/ct/bios-read.py" "$R/ct/run_bench.py" "$B/"
tar c -C "$B" . | $C 'tar x -C /opt/bench/bin && mv /opt/bench/bin/*.c /opt/bench/src/'
mkdir "$B/bios" && cp -r "$R/data/map-"*.json "$R/data/dumps/"* "$B/bios/"
tar c -C "$B" bios | $C 'tar x -C /opt/bench'
$C 'cd /opt/bench/src && for f in rw lat ret stream; do gcc -O3 -march=native -fopenmp -o ../bin/$f $f.c -lm; done
chmod +x /opt/bench/bin/*; ln -sf /opt/bench/bin/pvebench /usr/local/bin/pvebench; ln -sfn /opt/bench/bios /opt/bench/bin/bios'
$C 'pvebench bios check && pvebench sys | head -2'
