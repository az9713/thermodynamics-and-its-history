"""Crop a leaf image: usage python -X utf8 -I crop.py IN.jpg OUT.jpg X0 Y0 X1 Y1 (fractions 0..1 of the width and height). Prints the size. Last line PASS."""
import sys
from PIL import Image
im = Image.open(sys.argv[1]); w, h = im.size
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
c = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h)))
c.save(sys.argv[2], quality=85)
print(im.size, "->", c.size)
print("PASS")
