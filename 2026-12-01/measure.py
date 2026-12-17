#!/usr/bin/env python3
"""System prompt and tool schema size per agent, read from the mock's request log."""
import json
def turns(log):
    for l in open(log):
        r = json.loads(l); b = r.get("body") or {}
        if b.get("messages") and b.get("tools"): yield r, b
def size(b):
    m = b["messages"]
    return sum(len(x["content"]) for x in m if x["role"] == "system" and isinstance(x["content"], str)), len(b["tools"]), len(json.dumps(b["tools"]))
rows = []
oc = list(turns("logs/req-openclaw.jsonl"))
rows.append(("openclaw (first run)", *size(oc[0][1])))
steady = [b for r, b in oc if "BOOTSTRAP.md - Birth" not in b["messages"][0]["content"] and "[cron:" not in json.dumps(b["messages"][1:2])]
rows.append(("openclaw (chat)", *size(steady[0])))
cron = [b for r, b in oc if "[cron:" in json.dumps(b["messages"][1:2])]
rows.append(("openclaw (cron run)", *size(cron[0])))
hm = list(turns("logs/req-hermes.jsonl")); rows.append(("hermes-agent (chat)", *size(hm[0][1])))
hc = [b for r, b in hm if "scheduled cron job" in json.dumps(b["messages"][-1])]; rows.append(("hermes-agent (cron)", *size(hc[0])))
nb = list(turns("logs/req-nanobot.jsonl")); rows.append(("nanobot (chat)", *size(nb[0][1])))
print(f"{'agent / turn':<24}{'system chars':>13}{'tools':>7}{'tool schema chars':>19}")
for n, s, t, tj in rows: print(f"{n:<24}{s:>13,}{t:>7}{tj:>19,}")
