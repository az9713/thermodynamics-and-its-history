# list archive.org items whose title has "Sitzungsberichte der Kaiserlichen Akademie"; save raw JSON; print compact rows
import json, urllib.request, urllib.parse, sys
UA = {"User-Agent": "book-research-client/1.0"}
q = sys.argv[1]; out = sys.argv[2]
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": q, "fl[]": ["identifier", "title", "date", "volume", "year"], "rows": "1000", "output": "json"}, doseq=True)
with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
    d = json.loads(r.read())
open(out, "w", encoding="utf-8").write(json.dumps(d))
print("numFound", d["response"]["numFound"])
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", str(x.get("title"))[-70:], "|", x.get("volume"), "|", x.get("date"))
print("PASS")
