"""Crop a region of a saved page image and save it enlarged.
Usage: python -X utf8 -I crop.py IN.jpg OUT.png x0 y0 x1 y1 [zoom]   (fractions 0..1 of width/height)
"""
import sys
from PIL import Image
a = sys.argv
im = Image.open(a[1])
W, H = im.size
x0, y0, x1, y1 = [float(v) for v in a[3:7]]
z = float(a[7]) if len(a) > 7 else 1.0
c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
if z != 1.0:
    c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS)
c.save(a[2])
print(a[2], c.size)
