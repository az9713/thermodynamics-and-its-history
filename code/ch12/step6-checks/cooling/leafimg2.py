"""usage: leafimg2.py ID leaf [leaf...]  : like leafimg but quiet, w1300 only"""
import sys, urllib.request, time
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ID = sys.argv[1]
bad = []
for L in sys.argv[2:]:
    ok = False
    for suf in ("_w1300", "_w1000", ""):
        url = "https://archive.org/download/%s/page/leaf%s%s.jpg" % (ID, L, suf)
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
            open(S + "%s_L%03d.jpg" % (ID, int(L)), "wb").write(d)
            ok = True
            break
        except Exception as e:
            time.sleep(2)
    if not ok:
        bad.append(L)
print("failed:", bad)
