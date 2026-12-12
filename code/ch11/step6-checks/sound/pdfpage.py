"""pdfpage.py PDF IDX[,IDX...] ZOOM [y0 y1 [x0 x1]] [maxw] : render pdf page(s) (0-based index) stacked, crop by fractions, save SCR/pdf_<name>_<idx>.jpg.
PDF is a file name in SCR. Use text with: pdfpage.py PDF IDX text"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia, fitz
from PIL import Image
name = sys.argv[1]
idxs = [int(x) for x in sys.argv[2].split(',')]
d = fitz.open(ia.SCR + '/' + name)
if sys.argv[3] == 'text':
    for i in idxs:
        print('== idx', i); print(d[i].get_text())
    sys.exit()
zoom = float(sys.argv[3])
y0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
y1 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
x0 = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
x1 = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
maxw = int(sys.argv[8]) if len(sys.argv) > 8 else 1500
ims = []
for i in idxs:
    pix = d[i].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    W, H = im.size
    ims.append(im.crop((int(W * x0), int(H * y0), int(W * x1), int(H * y1))))
Wm = max(i.size[0] for i in ims); Ht = sum(i.size[1] for i in ims)
c = Image.new('RGB', (Wm, Ht), 'white'); y = 0
for i in ims:
    c.paste(i, (0, y)); y += i.size[1]
if c.size[0] > maxw:
    r = maxw / c.size[0]; c = c.resize((maxw, int(c.size[1] * r)))
out = f'{ia.SCR}/pdf_{name[:14]}_{"_".join(map(str, idxs))}.jpg'
c.save(out, quality=85)
print(out, c.size)
