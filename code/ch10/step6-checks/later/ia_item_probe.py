"""Probe an IA item: metadata, OCR download and a regex search with context. Usage: ia_item_probe.py ID OUTDIR REGEX [MAXN]. Read only."""
import json, os, re, sys, urllib.request
ID, OUT, pat = sys.argv[1], sys.argv[2], sys.argv[3]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
md = json.loads(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/" + ID, headers=UA), timeout=120).read())
m = md.get("metadata", {})
print({k: m.get(k) for k in ("title", "volume", "date", "year", "publisher", "imagecount")})
names = [f["name"] for f in md["files"] if f["name"].endswith("_djvu.txt")]
print("djvu files", names)
for nme in names[:1]:
    p = os.path.join(OUT, nme)
    if not os.path.exists(p):
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/%s" % (ID, nme), headers=UA), timeout=600).read())
    t = re.sub(r"\s+", " ", open(p, encoding="utf-8", errors="replace").read())
    print("len", len(t), "head:", t[:300])
    n = 0
    for mm in re.finditer(pat, t, re.I):
        n += 1
        if n <= mx:
            print(mm.start(), "|", t[max(0, mm.start() - 150): mm.start() + 300])
    print("hits", n)
