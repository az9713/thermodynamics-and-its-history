# archive.org advancedsearch: python -X utf8 -I ia_search.py "query" [rows]
import sys, json, urllib.request, urllib.parse
UA = {"User-Agent": "book-research-client/1.0"}
q = sys.argv[1]; rows = sys.argv[2] if len(sys.argv) > 2 else "40"
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": q, "fl[]": ["identifier", "title", "date", "volume", "licenseurl"], "rows": rows, "output": "json"}, doseq=True)
with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
    d = json.loads(r.read())
print("QUERY:", q, "numFound", d["response"]["numFound"])
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", str(x.get("title"))[:90], "|", x.get("date"), "|", x.get("volume"), "|", x.get("licenseurl"))
print("PASS")
