"""Search archive.org by title/creator query; print identifier, year, title. Usage: python -X utf8 -I ia_search.py "query" [rows]"""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else "25"
url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q)
       + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=creator&rows=" + rows + "&output=json")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("year"), "|", str(x.get("creator"))[:30], "|", str(x.get("title"))[:90])
print("PASS")
