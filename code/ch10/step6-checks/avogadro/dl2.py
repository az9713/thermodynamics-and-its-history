import urllib.request, os, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
ID = "bub_gb_MxgTAAAAQAAJ"
for leaf in [8, 85, 63]:
    name = "ia_leaf%d.jpg" % leaf
    p = OUT + name
    if os.path.exists(p) and os.path.getsize(p) > 5000:
        print("have", name); continue
    u = "https://archive.org/download/%s/page/leaf%d_w1000.jpg" % (ID, leaf)
    try:
        d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
        open(p, "wb").write(d)
        print("ok", name, len(d))
    except Exception as e:
        print("FAIL", name, e)
    time.sleep(1)
print("PASS")
