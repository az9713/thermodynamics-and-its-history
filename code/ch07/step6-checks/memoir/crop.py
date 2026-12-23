"""Download a leaf at full size and crop a box. Usage: crop.py LEAF X0 Y0 X1 Y1 [scale] (box in fractions of width/height, 0..1000)
Writes crop_LEAF_X0_Y0.png to the scratch folder img/."""
import sys, os, urllib.request
from PIL import Image
ID = "histoiredelacad80hist"
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/memoir/img")
leaf = int(sys.argv[1])
x0, y0, x1, y1 = [int(v) for v in sys.argv[2:6]]
scale = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
full = f"{OUT}/leaf{leaf}_full.jpg"
if not os.path.exists(full) or os.path.getsize(full) < 50000:
    url = f"https://archive.org/download/{ID}/page/leaf{leaf}.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    open(full, "wb").write(urllib.request.urlopen(req, timeout=90).read())
im = Image.open(full)
W, H = im.size
box = (int(W * x0 / 1000), int(H * y0 / 1000), int(W * x1 / 1000), int(H * y1 / 1000))
c = im.crop(box)
if scale != 1.0:
    c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
name = f"{OUT}/crop_{leaf}_{x0}_{y0}.png"
c.save(name)
print(name, im.size, c.size)
