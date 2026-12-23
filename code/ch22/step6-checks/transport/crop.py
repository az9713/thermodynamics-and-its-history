"""crop.py ID LEAF X0 Y0 X1 Y1 [ZOOM] [W]: crop and enlarge a region (pixel coordinates of the w-size image) of a downloaded leaf."""
import sys, re
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/transport/")
id_, leaf = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"[A-Za-z0-9._-]+", id_) and re.fullmatch(r"\d+", leaf)
x0, y0, x1, y1 = map(int, sys.argv[3:7]); z = float(sys.argv[7]) if len(sys.argv) > 7 else 1.5
w = sys.argv[8] if len(sys.argv) > 8 else "1800"
assert re.fullmatch(r"\d+", w)
im = Image.open(S + f"{id_}/leaf{leaf}_w{w}.jpg")
print("size", im.size)
c = im.crop((x0, y0, x1, y1)); c = c.resize((int(c.width*z), int(c.height*z)), Image.LANCZOS)
out = S + f"{id_}/crop{leaf}_{x0}_{y0}.png"; c.save(out); print(out, c.size)
print("PASS")
