#!/bin/sh
# imprime os IPs do live: varre a 192.168.1.0/24 e casa pelos MACs do host (o DHCP muda o IP a cada boot)
for i in $(seq 2 254); do ping -c1 -W1 192.168.1.$i >/dev/null 2>&1 & done; wait
ip neigh | awk 'tolower($0) ~ /00:11:22:33:44:55|00:11:22:33:44:55/ {print $1}' | tr '\n' ' '
