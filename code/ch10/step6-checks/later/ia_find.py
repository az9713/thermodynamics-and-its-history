"""Find the IA leaf (and printed page where mapped) of each regex match in one IA item, using IA's per-page index.
Usage: ia_find.py ITEM OUTDIR REGEX [MAXN] [CONTEXT]   (env LMIN, LMAX limit the leaves). Downloads
ITEM_hocr_searchtext.txt.gz, ITEM_hocr_pageindex.json.gz, ITEM_page_numbers.json into OUTDIR. Read only otherwise."""
import gzip, json, os, re, sys, urllib.request
ITEM, D, pat = sys.argv[1], sys.argv[2], sys.argv[3]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 10
ctx = int(sys.argv[5]) if len(sys.argv) > 5 else 250
os.makedirs(D, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
def get(name):
    p = os.path.join(D, name)
    if not os.path.exists(p):
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/%s" % (ITEM, name), headers=UA), timeout=600).read())
    return p
raw = gzip.open(get(ITEM + "_hocr_searchtext.txt.gz"), "rb").read().decode("utf-8", "replace")
idx = json.loads(gzip.open(get(ITEM + "_hocr_pageindex.json.gz"), "rb").read())
pn = {x["leafNum"]: x["pageNumber"] for x in json.load(open(get(ITEM + "_page_numbers.json")))["pages"]}
LMIN = int(os.environ.get("LMIN", 0))
LMAX = int(os.environ.get("LMAX", 10 ** 6))
n = 0
for k, (a, b, c, d) in enumerate(idx):
    if not LMIN <= k <= LMAX:
        continue
    s = re.sub(r"\s+", " ", raw[a:b])
    for m in re.finditer(pat, s, re.I):
        n += 1
        if n > mx:
            sys.exit()
        print("leaf", k, "mapped page", pn.get(k), "|", s[max(0, m.start() - ctx): m.start() + ctx])
        print("--")
