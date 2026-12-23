"""Download full-size page image. Usage: getfull.py ITEM PREFIX LEAF [LEAF...]"""
import sys, urllib.request, os
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppData Chrome/120 Safari/537.36"}
item, prefix = sys.argv[1], sys.argv[2]
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/img/")
for a in sys.argv[3:]:
    lf = int(a)
    out = f"{d}{prefix}_full{lf}.jpg"
    url = f"https://archive.org/download/{item}/page/leaf{lf}.jpg"
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()
    open(out, "wb").write(data)
    from PIL import Image
    print(lf, len(data), Image.open(out).size)
print("PASS")
