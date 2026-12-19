# Find the leaf (djvu page index) of the first page that holds all given words. Usage: python -X utf8 -I ia_locate.py ITEM OUTDIR word1 word2 ...
import sys, re, os, urllib.request
UA = {"User-Agent": "book-research-client/1.0"}
item, outdir, words = sys.argv[1], sys.argv[2], sys.argv[3:]
assert re.fullmatch(r"[A-Za-z0-9._-]+", item)
os.makedirs(outdir, exist_ok=True)
dest = os.path.join(outdir, item + "_djvu.xml")
if not os.path.exists(dest) or os.path.getsize(dest) < 10000:
    req = urllib.request.Request(f"https://archive.org/download/{item}/{item}_djvu.xml", headers=UA)
    with urllib.request.urlopen(req, timeout=180) as r, open(dest, "wb") as f:
        f.write(r.read())
x = open(dest, encoding="utf-8", errors="replace").read()
objs = re.split(r"<OBJECT ", x)[1:]
for i, o in enumerate(objs):
    txt = " ".join(re.findall(r">([^<]+)</WORD>", o))
    if all(w in txt for w in words):
        pg = re.search(r'name="PAGE" value="[^"]*_(\d+)\.djvu"', o)
        print("object", i, "page-file", pg.group(1) if pg else None)
print("PASS")
