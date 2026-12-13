"""Internet Archive search helper (task entropy, chapter 18).
python -X utf8 -I ia_search.py "QUERY" [ROWS]
Prints identifier, year, title, creator, licenseurl of each hit. Prints PASS on the last line."""
import sys, json, urllib.parse, urllib.request

q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else "12"
url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
       "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=creator&fl[]=licenseurl&rows=" + rows + "&output=json")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 history-book-research"})
d = json.load(urllib.request.urlopen(req, timeout=60))
for r in d["response"]["docs"]:
    print(r.get("identifier"), "|", r.get("year"), "|", str(r.get("title"))[:90], "|", str(r.get("creator"))[:40], "|", r.get("licenseurl"))
print("hits:", d["response"]["numFound"])
print("PASS")
