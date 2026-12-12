"""usage: iasearch.py 'lucene query' [rows]  : print identifier | date | title from Internet Archive advancedsearch"""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; rows = sys.argv[2] if len(sys.argv) > 2 else "40"
u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    [("q", q), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "date"), ("fl[]", "volume"), ("rows", rows), ("output", "json")])
d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
for r in d["response"]["docs"]:
    print(r.get("identifier"), "|", r.get("date"), "|", r.get("volume"), "|", (r.get("title") or "")[:90])
print("numFound", d["response"]["numFound"])
