"""Helper: archive.org advancedsearch. Usage: python -X utf8 -I ia_search.py 'QUERY' [ROWS]. Prints identifier | year | title | licenseurl-not-shown."""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; rows = sys.argv[2] if len(sys.argv) > 2 else "20"
url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
       "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&rows=" + rows + "&output=json")
req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0"})
d = json.load(urllib.request.urlopen(req, timeout=120))
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("year"), "|", x.get("volume"), "|", x.get("title"))
print("found", d["response"]["numFound"])
