import json,urllib.request,urllib.parse,time
since=int(time.mktime(time.strptime("2026-12-01","%Y-%m-%d")))
qs=["personal agent","personal assistant","openclaw","claw","self-hosted assistant","telegram agent","wechat agent","hermes agent","CowAgent","QwenPaw","zeroclaw","nanobot","always-on agent","AI assistant open source"]
seen=set()
for q in qs:
    u="https://hn.algolia.com/api/v1/search?"+urllib.parse.urlencode({"query":q,"tags":"story","numericFilters":"created_at_i>%d"%since,"hitsPerPage":10})
    try: d=json.load(urllib.request.urlopen(u,timeout=20))
    except Exception as e: print("==",q,"ERR",e); continue
    print("==",q,d.get("nbHits"))
    for h in d["hits"]:
        print(" ",h.get("points"),h.get("num_comments"),h["objectID"],h["created_at"][:10],h.get("title"),h.get("url") or "")
