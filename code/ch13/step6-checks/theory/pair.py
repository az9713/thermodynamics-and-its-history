"""Stitch two leaves side by side. usage: python -X utf8 -I pair.py LEAF_A LEAF_B OUT [crop_top_frac crop_bottom_frac]"""
import sys
from PIL import Image
D = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch13/theory/img")
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ct = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
cb = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
ims = []
for n in (a, b):
    im = Image.open(f"{D}/leaf{n:03d}.jpg").convert("L")
    w, h = im.size
    im = im.crop((int(w * 0.08), int(h * ct), int(w * 0.95), int(h * cb)))
    ims.append(im)
W = sum(i.size[0] for i in ims)
H = max(i.size[1] for i in ims)
s = Image.new("L", (W, H), 255)
x = 0
for i in ims:
    s.paste(i, (x, 0)); x += i.size[0]
s.save(out, quality=88)
print(s.size)
