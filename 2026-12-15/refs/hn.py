import json,urllib.request,urllib.parse
since=1764518400  # 2026-12-01 UTC approx (fix below)
import datetime
since=int(datetime.datetime(2026,12,1,tzinfo=datetime.timezone.utc).timestamp())
seen={}
for q in ["personal agent","personal assistant","openclaw","self-hosted agent","agent telegram","hermes agent","always-on agent","AI assistant open source","claw","nanobot","agent whatsapp"]:
    u="https://hn.algolia.com/api/v1/search?"+urllib.parse.urlencode({"query":q,"tags":"story","numericFilters":f"created_at_i>{since}","hitsPerPage":30})
    d=json.load(urllib.request.urlopen(u))
    for h in d["hits"]:
        if (h.get("points") or 0)>=20: seen[h["objectID"]]=(h["points"],h["num_comments"],h["created_at"][:10],h["title"][:110],h.get("url") or "")
for k,v in sorted(seen.items(),key=lambda x:-x[1][0]): print(v[0],v[1],k,v[2],v[3],v[4],sep="\t")
