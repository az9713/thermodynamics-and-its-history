"""Guareschi 1911 reprint: find the printed page (and IA leaf) of each regex match, using the IA page index.
Usage: guar_find.py DIR REGEX [MAXN] [CONTEXT]. DIR holds 003875_hocr_searchtext.txt.gz, 003875_hocr_pageindex.json
and 003875_page_numbers.json (made by guar_pages.py and the earlier download). Read only."""
import gzip, json, os, re, sys
D, pat = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 10
ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 250
raw = gzip.open(os.path.join(D, "003875_hocr_searchtext.txt.gz"), "rb").read()
idx = json.load(open(os.path.join(D, "003875_hocr_pageindex.json")))
pn = {x["leafNum"]: x["pageNumber"] for x in json.load(open(os.path.join(D, "003875_page_numbers.json")))["pages"]}
# page k text = raw[idx[k][0]:idx[k][1]] (byte offsets) ; try both unit hypotheses
def pages_text(unit):
    out = []
    for a, b, c, d in idx:
        if unit == "chars":
            out.append(raw.decode("utf-8", "replace")[a:b])
        else:
            out.append(raw[a:b].decode("utf-8", "replace"))
    return out
txt = raw.decode("utf-8", "replace")
pages = [txt[a:b] for a, b, c, d in idx]
n = 0
LMIN = int(os.environ.get("LMIN", 0))
LMAX = int(os.environ.get("LMAX", 10 ** 6))
for k, p in enumerate(pages):
    if not LMIN <= k <= LMAX:
        continue
    for m in re.finditer(pat, re.sub(r"\s+", " ", p), re.I):
        n += 1
        if n > mx:
            sys.exit()
        s = re.sub(r"\s+", " ", p)
        print("leaf", k, "(or", k + 1, ") printed page", pn.get(k), pn.get(k + 1), "|", s[max(0, m.start() - ctx): m.start() + ctx])
        print("--")
