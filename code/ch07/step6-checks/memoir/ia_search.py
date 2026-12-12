"""Search archive.org metadata. Usage: ia_search.py 'QUERY' [rows]. Prints identifier, year, title. The query is sent to archive.org only (no personal data)."""
import sys, json, urllib.parse, urllib.request
q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else "30"
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    {"q": q, "fl[]": ["identifier", "title", "year", "creator"], "rows": rows, "output": "json"}, doseq=True)
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req, timeout=60).read())
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("year"), "|", str(x.get("title"))[:90], "|", str(x.get("creator"))[:40])
print("found", d["response"]["numFound"])
print("PASS")
