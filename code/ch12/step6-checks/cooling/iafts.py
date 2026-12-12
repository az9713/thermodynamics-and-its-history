"""usage: iafts.py 'query' : IA full-text search; print identifier | date | title | highlight"""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]
u = "https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=" + urllib.parse.quote(q) + "&hits_per_page=25&page=1"
try:
    d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
    for h in d["response"]["body"]["hits"]["hits"]:
        f = h["fields"]
        print(f.get("identifier"), "|", f.get("date"), "|", (f.get("title") or "")[:70], "|", str(h.get("highlight"))[:150])
except Exception as e:
    print("ERR", e)
