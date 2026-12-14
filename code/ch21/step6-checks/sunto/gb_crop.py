"""Crop a region of a Google Books page image and enlarge it. usage: python -X utf8 -I gb_crop.py IN.png OUT.png X0 Y0 X1 Y1 [SCALE]
(X0..Y1 are fractions 0 to 1 of the image)"""
import sys
from PIL import Image
im = Image.open(sys.argv[1])
w, h = im.size
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
s = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
if s != 1.0:
    c = c.resize((int(c.size[0] * s), int(c.size[1] * s)), Image.LANCZOS)
c.save(sys.argv[2])
print(im.size, "->", c.size)
