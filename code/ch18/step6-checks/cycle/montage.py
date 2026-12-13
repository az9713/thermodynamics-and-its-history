"""Put two page images side by side. Usage: montage.py OUT.png IN1 IN2 [crop_top crop_bottom] (fractions of height to keep)"""
import sys
from PIL import Image
out, a, b = sys.argv[1:4]
t = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
u = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
ims = []
for p in (a, b):
    im = Image.open(p)
    W, H = im.size
    ims.append(im.crop((int(0.05 * W), int(t * H), int(0.95 * W), int(u * H))))
w = sum(i.width for i in ims)
h = max(i.height for i in ims)
m = Image.new("RGB", (w, h), "white")
x = 0
for i in ims:
    m.paste(i, (x, 0)); x += i.width
m.save(out)
print(out, m.size)
