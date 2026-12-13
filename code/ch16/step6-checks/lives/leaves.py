"""Helper (prints no PASS): download page images of an archive.org item by printed page, using ID_page_numbers.json for the leaf.
Usage: python -X utf8 -I leaves.py ID PNJSON OUTDIR WIDTH PAGE [PAGE ...]
For a printed page without an entry, the nearest known page gives the offset (printed with a flag)."""
import sys, os, json, urllib.request
UA = "research-client/1.0"
ident, pn, out, width = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
pages = sys.argv[5:]
d = json.load(open(pn))["pages"]
known = {}
for p in d:
    s = p.get("pageNumber")
    if s and s.isdigit():
        known[int(s)] = p["leafNum"]
os.makedirs(out, exist_ok=True)
for ps in pages:
    n = int(ps)
    if n in known:
        leaf = known[n]; flag = "known"
    else:
        near = min(known, key=lambda k: abs(k - n))
        leaf = known[near] + (n - near); flag = f"interpolated from p.{near}"
    url = f"https://archive.org/download/{ident}/page/leaf{leaf}_w{width}.jpg"
    dest = os.path.join(out, f"{ident[:12]}_p{n}_leaf{leaf}.jpg")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        open(dest, "wb").write(data)
        print("OK", n, leaf, flag, len(data), dest)
    except Exception as e:
        print("FAIL", n, leaf, flag, e)
