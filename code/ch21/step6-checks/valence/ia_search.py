"""Search archive.org (advancedsearch) for a list of queries and print identifier, title, volume, year, date, creator.
usage: python -X utf8 -I ia_search.py 'query one' 'query two' ...   (each query is passed as q=; output rows are filtered to safe ids)
Last line: PASS"""
import json, re, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
seen = {}
for q in sys.argv[1:]:
    u = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&fl[]=title&fl[]=volume&fl[]=year&fl[]=date&fl[]=creator&rows=60&output=json"
    try:
        d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read())["response"]
    except Exception as e:
        print("Q failed:", q, e); continue
    print("Q:", q, "->", d.get("numFound"))
    for x in d["docs"]:
        i = x.get("identifier", "")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", i) or i in seen:
            continue
        seen[i] = 1
        print("  %-42s | %-60s | vol %s | yr %s | %s" % (i, str(x.get("title"))[:60], x.get("volume"), x.get("year"), str(x.get("date"))[:10]))
    time.sleep(1.5)
print("PASS")
