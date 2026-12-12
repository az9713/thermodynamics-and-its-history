"""IA advanced search. Usage: ia_search.py 'QUERY' [ROWS]. Prints identifier | date | title. Read only."""
import json, sys, urllib.parse, urllib.request
q = sys.argv[1]
rows = int(sys.argv[2]) if len(sys.argv) > 2 else 40
u = ("https://archive.org/advancedsearch.php?q=%s&fl[]=identifier&fl[]=title&fl[]=date&fl[]=year&rows=%d&output=json"
     % (urllib.parse.quote(q), rows))
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read())
print("numFound", d["response"]["numFound"])
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("date") or x.get("year"), "|", (x.get("title") or "")[:110])
