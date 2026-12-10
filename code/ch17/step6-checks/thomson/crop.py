import sys, os, urllib.request
from PIL import Image
# usage: crop.py ident dir leaf x0 y0 x1 y1 (fractions) [scale]
ident, d, leaf = sys.argv[1], sys.argv[2], int(sys.argv[3])
x0,y0,x1,y1 = [float(a) for a in sys.argv[4:8]]
scale = float(sys.argv[8]) if len(sys.argv)>8 else 1.0
os.makedirs(d, exist_ok=True)
full = os.path.join(d, f'leaf{leaf}_full.jpg')
if not os.path.exists(full) or os.path.getsize(full) < 50000:
    req = urllib.request.Request(f'https://archive.org/download/{ident}/page/leaf{leaf}.jpg', headers={'User-Agent':'Mozilla/5.0'})
    open(full,'wb').write(urllib.request.urlopen(req, timeout=120).read())
im = Image.open(full)
w,h = im.size
c = im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h)))
if scale != 1.0:
    c = c.resize((int(c.size[0]*scale), int(c.size[1]*scale)), Image.LANCZOS)
out = os.path.join(d, f'crop{leaf}_{int(y0*100)}_{int(x0*100)}.png')
c.save(out); print(out, im.size, c.size)
