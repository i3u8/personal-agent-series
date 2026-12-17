#!/bin/bash
# gw.sh start|stop oc4|oc11
B=/workspace/personal-agent-series/2026-12-15; V=$2; case $V in oc4) T=oc-2026.12.4;; oc11) T=oc-2026.12.11;; esac
if [ "$1" = start ]; then
  (HOME=$B/sb/$V/home nohup $B/tools/$T/node_modules/.bin/openclaw gateway run >> $B/logs/gw-$V.log 2>&1 &)
  for i in $(seq 1 60); do sleep 3; grep -q "post-ready.startup-maintenance [0-9]" $B/logs/gw-$V.log && break; done; echo started
else
  P=$(pgrep -f "$B/tools/$T/node_modules/.bin/openclaw gateway run"); [ -n "$P" ] && kill -TERM $P
  for i in $(seq 1 30); do sleep 2; pgrep -f "$B/tools/$T/" >/dev/null || break; done; echo stopped
fi
