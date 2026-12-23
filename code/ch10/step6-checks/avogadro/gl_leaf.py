import re, urllib.request, os
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
ID = "bub_gb_Nl87AAAAcAAJ_2"
FN = "bub_gb_Nl87AAAAcAAJ_djvu.xml"
p = OUT + "arc2_djvu.xml"
if not os.path.exists(p) or os.path.getsize(p) < 100000:
    u = "https://archive.org/download/%s/%s" % (ID, FN)
    d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=600).read()
    open(p, "wb").write(d)
x = open(p, encoding="utf-8", errors="replace").read()
objs = re.split(r"<OBJECT ", x)[1:]
print("objects", len(objs))
for i, o in enumerate(objs):
    w = " ".join(re.findall(r">([^<>]+)</WORD>", o))
    if re.search(r"1[,.]10359|DENSIT[ÉE]S d[eé] diverses|PROPORTIONS de plusieurs|1[,.]52092", w):
        print("object(1-based)", i + 1, "leaf0 =", i, w[:130].replace("\n", " "))
print("PASS")
