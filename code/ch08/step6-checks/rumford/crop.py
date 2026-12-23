"""Crop a region of a leaf image (original pixel coordinates) and save it in the scratch folder.
usage: crop.py leaf.jpg name x0 y0 x1 y1 [scale]"""
import sys
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/")
src, name = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7])
sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
im = Image.open(S + src).crop((x0, y0, x1, y1))
if sc != 1.0:
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
im.save(S + name, quality=92)
print(name, im.size)
print("PASS")
