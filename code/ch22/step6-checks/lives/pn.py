"""Map a printed page number to archive.org leaf numbers using ID_page_numbers.json.
usage: python -X utf8 -I pn.py ID PAGE [PAGE ...]   Last line PASS."""
import re, sys, json, os, urllib.request
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
i = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
p = OUT + i + "_page_numbers.json"
if not os.path.exists(p):
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/%s_page_numbers.json" % (i, i), headers=UA), timeout=120).read())
d = json.load(open(p, encoding="utf-8"))
for pg in sys.argv[2:]:
    hits = [(x["leafNum"], x["pageNumber"]) for x in d["pages"] if str(x.get("pageNumber")) == pg]
    print(pg, "->", hits)
print("PASS")
