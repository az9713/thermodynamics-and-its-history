"""Crop the top strip (page-number line) of several leaves and stack them into one image, to read printed page numbers."""
import sys
from PIL import Image
base = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/davy/img/bim_eighteenth-century_contributions-to-physica_1799/leaf%d.jpg")
leaves = [int(a) for a in sys.argv[2:]]
strips = []
for n in leaves:
    im = Image.open(base % n)
    w, h = im.size
    strips.append(im.crop((0, int(h*0.12), w, int(h*0.22))))
W = max(s.size[0] for s in strips)
H = sum(s.size[1] for s in strips)
out = Image.new("RGB", (W, H), "white")
y = 0
for s in strips:
    out.paste(s, (0, y)); y += s.size[1]
out.save(sys.argv[1])
print("PASS")
