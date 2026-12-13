"""crop.py IMAGE OUT ZOOM x0,y0,x1,y1 [x0,y0,x1,y1 ...] : crops in DISPLAYED coordinates (1624 wide view of a 2525 px image; factor 1.55), stacked vertically with a gap, enlarged by ZOOM (relative to the original)."""
import sys
from PIL import Image
img = Image.open(sys.argv[1]).convert('RGB')
W = img.size[0]
f = W / 1624.0
zoom = float(sys.argv[3])
parts = []
for a in sys.argv[4:]:
    x0, y0, x1, y1 = [float(v) * f for v in a.split(',')]
    c = img.crop((int(x0), int(y0), int(x1), int(y1)))
    c = c.resize((int(c.size[0] * zoom), int(c.size[1] * zoom)), Image.LANCZOS)
    parts.append(c)
w = max(p.size[0] for p in parts); h = sum(p.size[1] for p in parts) + 10 * len(parts)
out = Image.new('RGB', (w, h), 'white')
y = 0
for p in parts:
    out.paste(p, (0, y)); y += p.size[1] + 10
out.save(sys.argv[2], quality=90)
print(img.size, out.size)
