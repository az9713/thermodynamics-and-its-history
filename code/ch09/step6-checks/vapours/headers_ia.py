"""Tile the top band (running head with the page number) of IA leaves A..B of an item into one image, to find the leaf rule.
Usage: python -X utf8 -I headers_ia.py ID A B OUT.png   Scratch folder as in fetch_ia2.py. Last line: PASS."""
import sys, io, urllib.request
from PIL import Image, ImageDraw
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/vapours/')
ID, A, B, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
bands = []
for n in range(A, B + 1):
    req = urllib.request.Request('https://archive.org/download/%s/page/leaf%d_w700.jpg' % (ID, n), headers={'User-Agent': 'Mozilla/5.0'})
    im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=120).read())).convert('L')
    w, h = im.size
    b = im.crop((0, int(h * 0.04), w, int(h * 0.12)))
    d = ImageDraw.Draw(b); d.rectangle((0, 0, 50, 14), fill=255); d.text((2, 1), 'L%d' % n, fill=0)
    bands.append(b)
W = max(b.width for b in bands); H = sum(b.height for b in bands)
sheet = Image.new('L', (W, H), 255); y = 0
for b in bands:
    sheet.paste(b, (0, y)); y += b.height
sheet.save(SCR + OUT); print(sheet.size); print('PASS')
