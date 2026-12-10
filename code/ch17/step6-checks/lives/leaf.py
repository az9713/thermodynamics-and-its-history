# usage: leaf.py ID page [page...]  -> prints leaf numbers for printed pages (from page_numbers.json)
import sys, json, os
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dl")
ident = sys.argv[1]
d = json.load(open(os.path.join(base, ident + "_page_numbers.json"), encoding="utf-8"))
pages = d["pages"]
for p in sys.argv[2:]:
    hits = [x["leafNum"] for x in pages if str(x.get("pageNumber")) == p]
    print(ident, "p.", p, "-> leaf", hits)
