"""Download page images (leaves) of an IA item. Usage: python -X utf8 -I leaf.py ID N [N...]  -> scratch/ID_leafN.jpg"""
import sys, urllib.request, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/lives/")
i = sys.argv[1]
for n in sys.argv[2:]:
    u = "https://archive.org/download/%s/page/leaf%s_w1000.jpg" % (i, n)
    for k in range(3):
        try:
            d = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read()
            open(OUT + "%s_leaf%s.jpg" % (i, n), "wb").write(d)
            print(n, len(d)); break
        except Exception as e:
            print(n, "ERR", e); time.sleep(4)
print("PASS")
