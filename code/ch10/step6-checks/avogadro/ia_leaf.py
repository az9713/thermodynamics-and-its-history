import re, urllib.request, os
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
p = OUT + "ia_MxgT_djvu.xml"
if not os.path.exists(p) or os.path.getsize(p) < 100000:
    u = "https://archive.org/download/bub_gb_MxgTAAAAQAAJ/bub_gb_MxgTAAAAQAAJ_djvu.xml"
    d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300).read()
    open(p, "wb").write(d)
x = open(p, encoding="utf-8", errors="replace").read()
print(len(x))
objs = re.split(r"<OBJECT ", x)[1:]
print("objects", len(objs))
def words(o):
    return re.findall(r">([^<>]+)</WORD>", o)
for i, o in enumerate(objs):
    w = words(o)
    head = " ".join(w[:8])
    if i < 12 or (60 <= i <= 160 and re.search(r"\b(JOURNAL|ESSAI|AOUT|JUILLET)\b", " ".join(w[:25]))):
        print(i + 1, head[:90])
print("PASS")
