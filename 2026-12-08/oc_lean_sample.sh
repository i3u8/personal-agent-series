cd /workspace/personal-agent-series/2026-12-08
pkill -f "2026-12-08/tools/openclaw/node_modules"; sleep 4
HOME=$PWD/sb/openclaw/home $PWD/tools/openclaw/node_modules/.bin/openclaw config set gateway.resources.profile lean
HOME=$PWD/sb/openclaw/home nohup $PWD/tools/openclaw/node_modules/.bin/openclaw gateway run > logs/openclaw-gateway-lean2.log 2>&1 &
for i in $(seq 1 50); do sleep 3; grep -q "\] ready" logs/openclaw-gateway-lean2.log && break; done
sleep 90; P=$(pgrep -f "2026-12-08/tools/openclaw/node_modules/.bin/openclaw gateway run" | head -1)
./tree_rss.sh $P; sleep 30; ./tree_rss.sh $P
pkill -f "2026-12-08/tools/openclaw/node_modules"
