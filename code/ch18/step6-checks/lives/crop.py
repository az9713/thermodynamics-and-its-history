"""Crop a saved page image. Usage: python -X utf8 -I crop.py FILE x0 y0 x1 y1 [scale]  (fractions 0..1 of width/height)
Writes FILE_crop.jpg next to FILE (scratch folder) and prints its path and pixel size. PASS on last line."""
import sys
from PIL import Image
f = sys.argv[1]
x0, y0, x1, y1 = [float(v) for v in sys.argv[2:6]]
s = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
im = Image.open(f)
W, H = im.size
c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
if s != 1.0:
    c = c.resize((int(c.size[0] * s), int(c.size[1] * s)), Image.LANCZOS)
out = f.replace(".jpg", "_crop.jpg")
c.save(out, quality=88)
print(out, c.size, "orig", (W, H))
print("PASS")
