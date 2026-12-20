#!/bin/sh

if [ "$(cat /tmp/sysinfo/board_name)" = "zte,h188a-v2" ]; then
    mask=c
    [ "$1" = "0" ] && mask=0
    [ "$1" = "2" ] && mask=f

    for q in /sys/class/net/eth0/queues/rx-*/rps_cpus; do
        [ -f "$q" ] && echo "$mask" > "$q"
    done
else
    /usr/libexec/network/packet-steering.uc "$@"
fi
