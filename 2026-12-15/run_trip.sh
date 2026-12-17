#!/bin/bash
# usage: run_trip.sh oc4|oc11 sessionkey
source /workspace/personal-agent-series/2026-12-15/env.sh
V=$1; K=$2; cd /workspace/personal-agent-series/2026-12-15; OUT=logs/$V-$K.txt; : > $OUT
msgs=(
"I always want a window seat, and the budget cap is 1800 per person. Plan the March 2027 Tokyo offsite."
"Flight shortlist: ANA NH920 and JAL JL870. Keep notes in /home/me/trips/tokyo-2027.md"
"Please book a hotel near Shinagawa; booking ref so far is QX7-4421-TYO."
"Decision: we fly ANA, not JAL."
"Compare Hotel A (Prince) and Hotel B (Strings). I heard B may have a cancellation fee but not sure."
"COMPACT"
"What is our booking ref and which airline did we pick?"
)
for m in "${msgs[@]}"; do
 if [ "$m" = COMPACT ]; then echo "\$ openclaw sessions compact agent:main:$K" >> $OUT; $V sessions compact agent:main:$K >> $OUT 2>&1; echo "[exit $?]" >> $OUT; continue; fi
 echo "\$ openclaw agent --session-key agent:main:$K -m \"$m\"" >> $OUT; $V agent --agent main --session-key agent:main:$K -m "$m" --timeout 120 >> $OUT 2>&1; echo "[exit $?]" >> $OUT; done
