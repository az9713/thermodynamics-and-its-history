"""Crop and enlarge a part of a saved leaf.  Usage: crop.py ID LEAF x0 y0 x1 y1 (fractions 0..1) OUT.jpg [scale]"""
import sys
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/table/')
ident, leaf = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
out = sys.argv[7]
scale = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
im = Image.open(SCR + f'{ident}_leaf{leaf}.jpg').convert('RGB')
w, h = im.size
c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
if scale != 1.0:
    c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
c.save(SCR + out, quality=85)
print('saved', out, c.size)
print('PASS')
