"""Rotate and split a leaf image. Usage: rot.py ID leaf width angle parts   (angle: degrees counterclockwise as PIL rotate)"""
import sys
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/gases/img/")
ident, leaf, w, ang, parts = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
im = Image.open(f"{S}{ident}_{leaf:04d}_w{w}.jpg")
im = im.rotate(ang, expand=True)
W, H = im.size
print(W, H)
if parts == 1:
    im.save(f"{S}{ident}_{leaf:04d}_r{ang}.jpg", quality=85)
else:
    # vertical split into parts along the height, with 3% overlap
    step = H // parts
    for i in range(parts):
        a = max(0, i * step - int(0.03 * H)); b = min(H, (i + 1) * step + int(0.03 * H))
        im.crop((0, a, W, b)).save(f"{S}{ident}_{leaf:04d}_r{ang}_p{i+1}.jpg", quality=88)
