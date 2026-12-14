"""archive.org advancedsearch, read only. Usage: python -X utf8 -I search.py "QUERY" [ROWS]. Prints id | year | title | creator | volume."""
import sys, json, urllib.parse, urllib.request
q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else "25"
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    {"q": q, "fl[]": ["identifier", "title", "year", "creator", "volume"], "rows": rows, "output": "json"}, doseq=True)
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"})
d = json.load(urllib.request.urlopen(req, timeout=120))
docs = d["response"]["docs"]
print("numFound", d["response"]["numFound"])
for x in docs:
    print(x.get("identifier"), "|", x.get("year"), "|", x.get("title"), "|", x.get("creator"), "|", x.get("volume"))
print("PASS")
