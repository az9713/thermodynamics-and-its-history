"""archive.org helper for the lives task (chapter 21).
usage:
  python -X utf8 -I ia.py meta ID                 -> prints title, volume, year, date, imagecount, licenseurl, rights, file names
  python -X utf8 -I ia.py txt ID                  -> downloads ID_djvu.txt to the scratch folder, prints size
  python -X utf8 -I ia.py grep ID REGEX [CTX]     -> searches the scratch text; prints form-feed page index and the line (CTX lines)
  python -X utf8 -I ia.py leaf ID N [W]           -> downloads leaf N (0-based) as JPEG width W (default 1300); prints path
  python -X utf8 -I ia.py head ID N               -> prints the OCR of leaf N (from the scratch text; pages split at form feeds)
Ids and numbers are validated. Last line of every command: PASS (or an error)."""
import re, sys, os, json, urllib.request
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/lives/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
os.makedirs(OUT, exist_ok=True)
def chk(i):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i), i
    return i
def get(u, t=120):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read()
def txtpath(i):
    return OUT + chk(i) + "_djvu.txt"
cmd = sys.argv[1]
if cmd == "meta":
    i = chk(sys.argv[2])
    d = json.loads(get("https://archive.org/metadata/" + i))
    m = d.get("metadata", {})
    for k in ("title", "volume", "year", "date", "publisher", "imagecount", "licenseurl", "rights", "possible-copyright-status", "language", "scanningcenter", "collection"):
        print(k, "=", m.get(k))
    print("files:", [f["name"] for f in d.get("files", []) if f["name"].endswith((".txt", ".json", ".pdf", ".xml"))][:12])
elif cmd == "txt":
    i = chk(sys.argv[2])
    p = txtpath(i)
    if not os.path.exists(p):
        open(p, "wb").write(get("https://archive.org/download/%s/%s_djvu.txt" % (i, i), 600))
    print(i, os.path.getsize(p), "bytes")
elif cmd == "grep":
    i = chk(sys.argv[2]); rx = re.compile(sys.argv[3], re.I); ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    t = open(txtpath(i), encoding="utf-8", errors="replace").read()
    pages = t.split("\f")
    n = 0
    for pi, pg in enumerate(pages):
        lines = pg.split("\n")
        for li, ln in enumerate(lines):
            if rx.search(ln):
                n += 1
                print("[leaf %d] %s" % (pi, " | ".join(l.strip() for l in lines[max(0, li - ctx):li + ctx + 1])[:400]))
    print("hits:", n, "pages in text:", len(pages))
elif cmd == "leaf":
    i = chk(sys.argv[2]); n = int(sys.argv[3]); w = int(sys.argv[4]) if len(sys.argv) > 4 else 1300
    p = OUT + "%s_leaf%d_w%d.jpg" % (i, n, w)
    if not os.path.exists(p):
        open(p, "wb").write(get("https://archive.org/download/%s/page/leaf%d_w%d.jpg" % (i, n, w)))
    print(p, os.path.getsize(p))
elif cmd == "head":
    i = chk(sys.argv[2]); n = int(sys.argv[3])
    t = open(txtpath(i), encoding="utf-8", errors="replace").read().split("\f")
    # the djvu text of some items has fewer form-feed pages than leaves: say so instead of crashing
    print(t[n][:3000] if n < len(t) else "leaf %d is beyond the %d text pages of this item (use leaf images)" % (n, len(t)))
print("PASS")
