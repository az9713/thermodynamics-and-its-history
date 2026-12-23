"""Download page images of an IA item. Usage: getleaves.py ITEM PREFIX LEAF [LEAF...]  (LEAF may be a-b range)"""
import sys, urllib.request, time
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppData Chrome/120 Safari/537.36"}
item, prefix = sys.argv[1], sys.argv[2]
leaves = []
for a in sys.argv[3:]:
    if "-" in a:
        x, y = a.split("-"); leaves += list(range(int(x), int(y) + 1))
    else:
        leaves.append(int(a))
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/img/")
import os; os.makedirs(d, exist_ok=True)
for lf in leaves:
    out = f"{d}{prefix}_leaf{lf}.jpg"
    if os.path.exists(out) and os.path.getsize(out) > 5000:
        continue
    for suffix in ("_w1000", ""):
        url = f"https://archive.org/download/{item}/page/leaf{lf}{suffix}.jpg"
        try:
            req = urllib.request.Request(url, headers=UA)
            data = urllib.request.urlopen(req, timeout=120).read()
            open(out, "wb").write(data)
            print(lf, len(data), suffix)
            break
        except Exception as e:
            print(lf, "ERR", suffix, e)
            time.sleep(2)
print("PASS")
