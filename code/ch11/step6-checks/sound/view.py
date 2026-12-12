"""view.py ID LEAF W y0 y1 [x0 x1] [maxw] : download leaf, save crop (fractions) as SCR/crop_ID_LEAF.jpg and print path.
Several leaves: ID LEAF1,LEAF2 ... -> stacked vertically in one image (same crop for each)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
from PIL import Image
id_ = sys.argv[1]
leaves = [int(x) for x in sys.argv[2].split(',')]
w = int(sys.argv[3]); y0 = float(sys.argv[4]); y1 = float(sys.argv[5])
x0 = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
x1 = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
maxw = int(sys.argv[8]) if len(sys.argv) > 8 else 1500
ims = []
for n in leaves:
    p = ia.leaf(id_, n, w)
    im = Image.open(p).convert('RGB')
    W, H = im.size
    ims.append(im.crop((int(W * x0), int(H * y0), int(W * x1), int(H * y1))))
Wm = max(i.size[0] for i in ims); Ht = sum(i.size[1] for i in ims)
c = Image.new('RGB', (Wm, Ht), 'white'); y = 0
for i in ims:
    c.paste(i, (0, y)); y += i.size[1]
if c.size[0] > maxw:
    r = maxw / c.size[0]; c = c.resize((maxw, int(c.size[1] * r)))
out = f'{ia.SCR}/crop_{id_[:20]}_{sys.argv[2].replace(",", "_")}.jpg'
c.save(out, quality=85)
print(out, c.size)
