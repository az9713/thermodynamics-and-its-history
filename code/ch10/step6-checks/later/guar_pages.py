"""Guareschi 1911 reprint (IA dbc.wroc.pl.003875): download the per-page search text and the page-number map,
then print, for a regex, the leaf (page index + 1) and the printed page number. Usage: guar_pages.py OUTDIR REGEX [MAXN]."""
import gzip, json, os, re, sys, urllib.request
OUT, pat = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 20
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
ID = "dbc.wroc.pl.003875"
def get(name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        u = "https://archive.org/download/%s/%s" % (ID, name)
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300).read())
    return p
txt = gzip.open(get("003875_hocr_searchtext.txt.gz"), "rt", encoding="utf-8", errors="replace").read().split("\n")
pn = json.load(open(get("003875_page_numbers.json")))
leafpage = {x["leafNum"]: x["pageNumber"] for x in pn["pages"]}
print("lines", len(txt), "leaves in map", len(leafpage))
n = 0
for i, line in enumerate(txt):
    if re.search(pat, line, re.I):
        n += 1
        if n > mx:
            break
        leaf = i  # line index; check against the map by printing both neighbours
        print("line", i, "leaf-candidates", i, i + 1, "printed page of leaf i:", leafpage.get(i), "leaf i+1:", leafpage.get(i + 1), "|", line[:160])
