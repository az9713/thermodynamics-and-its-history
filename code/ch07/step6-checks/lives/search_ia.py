"""Search archive.org: python -X utf8 -I search_ia.py 'query' [rows]. Prints identifier | year | title."""
import sys, json, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else "30"
url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
       "&fl[]=identifier&fl[]=title&fl[]=year&rows=" + rows + "&output=json")
req = urllib.request.Request(url, headers=UA)
with urllib.request.urlopen(req, timeout=60) as r:
    d = json.loads(r.read().decode("utf8"))
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("year"), "|", x.get("title"))
print("PASS")
