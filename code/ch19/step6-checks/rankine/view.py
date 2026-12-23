"""Make cropped, reduced page images for reading: python -X utf8 -I view.py ID WIDTH leaf [leaf ...]
Downloads the full leaf if absent (validated id), crops the margins (x 2-99.5 per cent, y 3-97 per cent),
scales to WIDTH pixels and saves vLEAF_WIDTH.jpg in the item's scratch folder. Prints the paths."""
import sys, re, os, urllib.request, time
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/rankine/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
ident = sys.argv[1]
if not re.match(r"^[A-Za-z0-9._-]+$", ident):
    raise SystemExit("bad id")
width = int(sys.argv[2])
d = SCR + ident + "/"
os.makedirs(d, exist_ok=True)
for a in sys.argv[3:]:
    n = int(a)
    src = d + "leaf%d.jpg" % n
    if not os.path.exists(src):
        for k in range(5):
            try:
                req = urllib.request.Request("https://archive.org/download/%s/page/leaf%d_w1800.jpg" % (ident, n), headers=UA)
                data = urllib.request.urlopen(req, timeout=120).read()
                open(src, "wb").write(data)
                break
            except Exception as e:
                time.sleep(5 * (k + 1))
    im = Image.open(src).convert("L")
    W, H = im.size
    c = im.crop((int(0.02 * W), int(0.03 * H), int(0.995 * W), int(0.97 * H)))
    h = int(c.height * width / c.width)
    c = c.resize((width, h), Image.LANCZOS)
    out = d + "v%d_%d.jpg" % (n, width)
    c.save(out, quality=80)
    print(out, c.size, os.path.getsize(out))
print("PASS")

