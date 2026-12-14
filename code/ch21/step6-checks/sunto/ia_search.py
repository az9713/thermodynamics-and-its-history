"""archive.org advancedsearch helper. usage: python -X utf8 -I ia_search.py "QUERY" """
import sys, json, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
q = sys.argv[1]
url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
       "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&fl[]=date&fl[]=licenseurl&rows=100&output=json")
r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
d = json.load(r)
print(d["response"]["numFound"])
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("title"), "|", x.get("year"), "|", x.get("volume"), "|", x.get("date"), "|", x.get("licenseurl"))
