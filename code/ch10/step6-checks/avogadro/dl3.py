import urllib.request
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
for n in (263, 264):
    u = "https://archive.org/download/bub_gb_Nl87AAAAcAAJ_2/page/leaf%d_w1600.jpg" % n
    d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=200).read()
    open(OUT + "arc2_leaf%d.jpg" % n, "wb").write(d)
    print(n, len(d))
print("PASS")
