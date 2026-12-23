"""Crop an image of the scratch folder. python -X utf8 -I crop.py IN OUT x0 y0 x1 y1 [scale]  (fractions 0..1 of the image)"""
import sys
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/plug/")
src, dst = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(float, sys.argv[3:7])
sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
im = Image.open(S + src)
w, h = im.size
c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
if sc != 1.0:
    c = c.resize((int(c.size[0] * sc), int(c.size[1] * sc)), Image.LANCZOS)
c.save(S + dst, quality=90)
print(dst, c.size)
