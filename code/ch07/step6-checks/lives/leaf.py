"""Find the leaf (form-feed index) of a string in an archive.org _djvu.txt and optionally download the page image.
python -X utf8 -I leaf.py TXTFILE REGEX [ITEMID OUTDIR [width]]
Leaf numbers printed are 0-based form-feed indices (n) and 1-based (leaf = n+1); the image URL uses /page/n{index}_w{width}.jpg (0-based).
"""
import sys, re, os, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
txt, pat = sys.argv[1], sys.argv[2]
data = open(txt, encoding="utf8", errors="replace").read()
pages = data.split("\f")
print("pages (form feeds):", len(pages))
rx = re.compile(pat, re.I)
hits = [i for i, p in enumerate(pages) if rx.search(p)]
print("hits at 0-based page index:", hits[:20])
if len(sys.argv) >= 5:
    item, outdir = sys.argv[3], sys.argv[4]
    w = sys.argv[5] if len(sys.argv) > 5 else "1000"
    os.makedirs(outdir, exist_ok=True)
    for i in hits[:3]:
        for kind in ("n", "leaf"):
            idx = i if kind == "n" else i + 1
            url = f"https://archive.org/download/{item}/page/{kind}{idx}_w{w}.jpg"
            out = os.path.join(outdir, f"{item}_{kind}{idx}.jpg")
            try:
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=120) as r:
                    b = r.read()
                open(out, "wb").write(b)
                print("OK", len(b), out)
                break
            except Exception as e:
                print("ERR", url, e)
print("PASS")
