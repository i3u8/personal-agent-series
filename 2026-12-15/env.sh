B=/workspace/personal-agent-series/2026-12-15
oc4(){ HOME=$B/sb/oc4/home OPENCLAW_NO_UPDATE_CHECK=1 $B/tools/oc-2026.12.4/node_modules/.bin/openclaw "$@"; }
oc11(){ HOME=$B/sb/oc11/home OPENCLAW_NO_UPDATE_CHECK=1 $B/tools/oc-2026.12.11/node_modules/.bin/openclaw "$@"; }
upg(){ HOME=$B/sb/upg/home OPENCLAW_NO_UPDATE_CHECK=1 $B/tools/oc-2026.12.11/node_modules/.bin/openclaw "$@"; }
