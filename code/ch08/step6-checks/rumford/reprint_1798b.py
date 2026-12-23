"""More contexts in the OCR of Complete Works vol. 1 and the leaf of its pages (scratch folder)."""
import re, json, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-client"}
P = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/s6a/completeworksofc11870rumf_djvu.txt")
t = open(P, encoding="utf-8", errors="replace").read()
a = 801739
seg = t[a - 1500: a + 27000]
def show(label, pat, w=500, before=100):
    m = re.search(pat, seg, re.S)
    print("=====", label)
    if m:
        s = max(0, m.start() - before)
        print(seg[s: s + w].replace("\n", " "))
show("pressure", r"pressure\s+against", 400, 200)
show("revolutions", r"revolutions", 300)
show("table", r"Quantity of ice", 900, 300)
show("dust 4145", r"4145|4,145", 500)
show("In the first experiment", r"In the first experiment", 300)
show("exhaust", r"exhaust", 300)
show("matter/ motion", r"except it be", 300, 300)
show("what is heat", r"What\s+is\s+[Hh]eat", 300)
show("no mention", r"no\s+mention", 400, 200)
show("Newton", r"N[eE][wW][tT][oO][nN]", 200, 150)
# page numbers
url = "https://archive.org/download/completeworksofc11870rumf/completeworksofc11870rumf_page_numbers.json"
req = urllib.request.Request(url, headers=UA)
d = json.loads(urllib.request.urlopen(req, timeout=120).read())
open(S + "cw1_page_numbers.json", "w").write(json.dumps(d))
pg = d.get("pages", d)
hits = [(p.get("leafNum"), p.get("pageNumber")) for p in pg if str(p.get("pageNumber")) in ("469", "470", "473", "475", "480", "481", "482", "483", "492")]
print("leaf/page pairs:", hits)
print("PASS")
