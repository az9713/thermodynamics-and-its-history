"""Crop and enlarge part of an archive.org page image (step 6, chapter 9, task essays).
usage: python -X utf8 -I crop_leaf.py ITEM_ID LEAF OUTDIR X0 Y0 X1 Y1 [SCALE]
Coordinates are fractions of the page (0 to 1) of the full-size image. Writes OUTDIR/leafN_crop.png. Prints PASS.
"""
import sys, os, io, urllib.request
from PIL import Image

item, leaf, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
x0, y0, x1, y1 = [float(v) for v in sys.argv[4:8]]
scale = float(sys.argv[8]) if len(sys.argv) > 8 else 2.0
os.makedirs(out, exist_ok=True)
full = os.path.join(out, "leaf%d_full.jpg" % leaf)
if not os.path.exists(full) or os.path.getsize(full) < 5000:
    url = "https://archive.org/download/%s/page/leaf%d.jpg" % (item, leaf)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    open(full, "wb").write(urllib.request.urlopen(req, timeout=120).read())
im = Image.open(full)
W, H = im.size
box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
c = im.crop(box)
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
fn = os.path.join(out, "leaf%d_crop.png" % leaf)
c.save(fn)
print("full size", W, H, "crop", box, "->", fn)
print("PASS")
