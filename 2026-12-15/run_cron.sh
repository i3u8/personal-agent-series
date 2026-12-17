#!/bin/bash
source /workspace/personal-agent-series/2026-12-15/env.sh
V=$1; cd /workspace/personal-agent-series/2026-12-15; OUT=logs/$V-cron-deny.txt; : > $OUT
r(){ echo "\$ openclaw $*" >> $OUT; $V "$@" >> $OUT 2>&1; echo "[exit $?]" >> $OUT; }

r exec-policy show
r cron add --name deny-probe --every 6h --session isolated --agent main --no-deliver --message 'TOOL:exec {"command":"touch /tmp/pa15-cron-canary-'$V'"}'
ID=$($V cron list --json 2>/dev/null | python3 -c "import sys,json; t=sys.stdin.read(); d=json.loads(t[t.find('{') if t.find('{')>=0 and (t.find('[')<0 or t.find('{')<t.find('[')) else t.find('['):]); jobs=d.get('jobs',d) if isinstance(d,dict) else d; print([j for j in jobs if j.get('name')=='deny-probe'][0]['id'])")
echo "ID=$ID" >> $OUT
r cron run $ID --wait
sleep 5
r cron runs --id $ID
ls -la /tmp/pa15-cron-canary-$V >> $OUT 2>&1
