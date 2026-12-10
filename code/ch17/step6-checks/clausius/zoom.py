import sys
from PIL import Image
# usage: zoom.py src dst x0 y0 x1 y1 (fractions) [scale]
src, dst = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = [float(a) for a in sys.argv[3:7]]
scale = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
im = Image.open(src).convert('L')
w, h = im.size
im = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h)))
if scale != 1.0:
    im = im.resize((int(im.size[0]*scale), int(im.size[1]*scale)), Image.LANCZOS)
im.save(dst, quality=90)
print(im.size)
