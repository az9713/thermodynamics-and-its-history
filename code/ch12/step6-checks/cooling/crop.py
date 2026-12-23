"""usage: crop.py infile outfile x0 y0 x1 y1 [scale]   (fractions 0-1 of width/height)"""
import sys
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
im = Image.open(S + sys.argv[1])
W, H = im.size
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
if sc != 1.0:
    c = c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS)
c.save(S + sys.argv[2], quality=90)
print(c.size)
