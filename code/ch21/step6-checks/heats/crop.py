"""Crop and enlarge a part of a fetched page image (the 1400 px image of gb_fetch.py).
usage: python -X utf8 -I crop.py LABEL Y0 Y1 [SCALE] [X0 X1]
Y0, Y1, X0, X1 are in the pixels of the small 575 x 958 frame (the frame of the first images); SCALE is the output factor
against the crop of the 1400 px image (default 1). Output: scratch/crop_<label>_<y0>_<y1>.png"""
import sys, re
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats/")
label = sys.argv[1]
assert re.fullmatch(r"P[A-Z]\d{1,4}", label)
y0, y1 = int(sys.argv[2]), int(sys.argv[3])
scale = float(sys.argv[4]) if len(sys.argv) > 4 else 1
x0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0
x1 = int(sys.argv[6]) if len(sys.argv) > 6 else 575
im = Image.open(SCR + "gb_" + label + "_w1400.png").convert("L")
f = im.size[0] / 575.0
c = im.crop((int(x0 * f), int(y0 * f), int(x1 * f), int(y1 * f)))
if scale != 1:
    c = c.resize((int(c.size[0] * scale), int(c.size[1] * scale)), Image.LANCZOS)
out = SCR + "crop_%s_%d_%d.png" % (label, y0, y1)
c.save(out)
print(out, c.size)
