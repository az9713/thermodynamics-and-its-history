"""crop.py ID LEAF X0 Y0 X1 Y1 [ZOOM]: crop and enlarge a region (original-pixel coordinates) of a downloaded leaf (w1800)."""
import sys, re
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/law1860/")
id_, leaf = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"[A-Za-z0-9._-]+", id_) and re.fullmatch(r"\d+", leaf)
x0, y0, x1, y1 = map(int, sys.argv[3:7]); z = float(sys.argv[7]) if len(sys.argv) > 7 else 1.5
im = Image.open(S + f"{id_}/leaf{leaf}_w1800.jpg")
c = im.crop((x0, y0, x1, y1)); c = c.resize((int(c.width*z), int(c.height*z)), Image.LANCZOS)
out = S + f"{id_}/crop{leaf}_{x0}_{y0}.png"; c.save(out); print(out, c.size)
