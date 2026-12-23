# crop and enlarge a region of a saved page image: python -X utf8 -I crop.py canvas x0 y0 x1 y1 [scale]  (coordinates of the original image)
import sys
from PIL import Image
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch24/htheorem")
c = int(sys.argv[1]); x0, y0, x1, y1 = map(int, sys.argv[2:6]); s = float(sys.argv[6]) if len(sys.argv) > 6 else 2.0
im = Image.open(f"{OUT}/oeaw/c{c:03d}.jpg").crop((x0, y0, x1, y1))
im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
im.save(f"{OUT}/crop.png"); print(im.size)
