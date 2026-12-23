"""usage: leafimg.py ID leaf [leaf...]   (leaf numbers 1-based as archive.org page/leafN); saves ID_Lnnn.jpg, w1300"""
import sys, urllib.request, time
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ID = sys.argv[1]
for L in sys.argv[2:]:
    ok = False
    for suf in ("_w1300", "_w1000", ""):
        url = "https://archive.org/download/%s/page/leaf%s%s.jpg" % (ID, L, suf)
        try:
            req = urllib.request.Request(url, headers=UA)
            d = urllib.request.urlopen(req, timeout=120).read()
            out = S + "%s_L%03d.jpg" % (ID, int(L))
            open(out, "wb").write(d)
            print(L, suf, len(d), out)
            ok = True
            break
        except Exception as e:
            print(L, suf, "ERR", e)
            time.sleep(2)
    if not ok:
        print(L, "FAILED")
