#!/bin/sh
# Roda no Debian live (sudo sh setup.sh): instala o kit, poe os binarios em /opt/bench e abre SSH so por chave.
# Nao toca em disco interno: nenhum pool e importado, nada e montado alem deste pendrive.
set -e
D=$(dirname "$(readlink -f "$0")")
dpkg -i "$D"/debs/*.deb
mkdir -p /opt/bench/results /root/.ssh
tar -xf "$D"/bench.tar -C /opt/bench
cp "$D"/authorized_keys /root/.ssh/authorized_keys
chmod 700 /root/.ssh; chmod 600 /root/.ssh/authorized_keys
modprobe spd5118 2>/dev/null || true
modprobe k10temp 2>/dev/null || true
systemctl restart ssh
ip -4 -br addr
