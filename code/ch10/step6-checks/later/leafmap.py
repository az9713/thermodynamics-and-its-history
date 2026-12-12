"""Print the IA leaf for printed pages. Usage: leafmap.py ITEM PAGE [PAGE ...]. Saves ITEM_page_numbers.json next to this script's cwd-free temp dir given by env LM_DIR (default '.')."""
import json, os, sys, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
item = sys.argv[1]
d = os.environ.get("LM_DIR", ".")
p = os.path.join(d, item + "_page_numbers.json")
if not os.path.exists(p):
    u = "https://archive.org/download/%s/%s_page_numbers.json" % (item, item)
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read())
j = json.load(open(p))
m = {}
for x in j["pages"]:
    if x["pageNumber"]:
        m.setdefault(x["pageNumber"], x["leafNum"])
for q in sys.argv[2:]:
    print(q, m.get(q))
print("n pages", len(j["pages"]), "numbered", len(m))
