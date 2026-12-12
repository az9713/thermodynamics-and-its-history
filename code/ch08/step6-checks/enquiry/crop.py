"""Crop and enlarge. Usage: crop.py IN OUT x0 y0 x1 y1 [scale]  (coordinates as fractions 0-1 of width/height)"""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
scale = float(sys.argv[7]) if len(sys.argv) > 7 else 1.6
im = Image.open(src)
W, H = im.size
c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
c.save(out, quality=90)
print(im.size, "->", c.size)
print("PASS")
