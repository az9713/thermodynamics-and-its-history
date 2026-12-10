# usage: pagetext.py ID leaf_from leaf_to   -> prints OCR text per image leaf (leaf = hocr idx + 1 by default; OFFSET env overrides)
#        pagetext.py ID grep PATTERN [ctx]  -> prints leaf and printed page where regex matches
import sys, json, gzip, os, re
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dl")
ident = sys.argv[1]
OFF = int(os.environ.get("OFFSET", "1"))
idx = json.load(gzip.open(os.path.join(base, ident + "_hocr_pageindex.json.gz")))
txt = gzip.open(os.path.join(base, ident + "_hocr_searchtext.txt.gz")).read().decode("utf-8", "replace")
pn = {}
try:
    d = json.load(open(os.path.join(base, ident + "_page_numbers.json"), encoding="utf-8"))
    for x in d["pages"]:
        pn[x["leafNum"]] = x.get("pageNumber")
except Exception as e:
    pass
def page(i):
    a, b = idx[i][0], idx[i][1]
    return txt[a:b]
if sys.argv[2] == "grep":
    pat = re.compile(sys.argv[3], re.I)
    ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 80
    for i in range(len(idx)):
        t = page(i)
        for m in pat.finditer(t):
            s = t[max(0, m.start()-ctx): m.end()+ctx].replace("\n", " ")
            print(f"[leaf {i+OFF} p.{pn.get(i+OFF)}] ...{s}...")
else:
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for L in range(a, b+1):
        i = L - OFF
        print(f"===== leaf {L} (p.{pn.get(L)}) =====")
        print(page(i))
