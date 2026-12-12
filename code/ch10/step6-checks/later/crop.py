"""Crop a vertical band of a page image. Usage: crop.py in.jpg out.jpg top_frac bottom_frac [out_width]"""
import sys
from PIL import Image
src, dst, t, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
w = int(sys.argv[5]) if len(sys.argv) > 5 else 1100
im = Image.open(src)
W, H = im.size
c = im.crop((int(W * 0.04), int(H * t), int(W * 0.96), int(H * b)))
r = w / c.size[0]
c = c.resize((w, int(c.size[1] * r)))
c.save(dst, quality=85)
print(c.size)
