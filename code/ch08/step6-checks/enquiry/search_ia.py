"""Search Internet Archive metadata. Usage: search_ia.py "QUERY" [ROWS]. Prints identifier | year | title."""
import sys, json, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}
q = sys.argv[1]; rows = sys.argv[2] if len(sys.argv) > 2 else "15"
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    {"q": q, "fl[]": ["identifier", "title", "year", "volume"], "rows": rows, "output": "json"}, doseq=True)
d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("year"), "|", x.get("volume"), "|", (x.get("title") or "")[:90])
print("PASS")
