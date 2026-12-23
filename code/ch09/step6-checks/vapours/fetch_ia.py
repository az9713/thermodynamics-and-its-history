"""Download IA page images for Manchester Memoirs vol. 5 (leaf = printed page + 40 near pp. 556 to 563, tested) and make contact sheets.
Usage: python -X utf8 -I fetch_ia.py contact START END STEP OUTNAME   |   python -X utf8 -I fetch_ia.py leaf N [WIDTH]
Scratch folder: ~/AppData/Local/Temp/claude/s/ch09/vapours/ (project folder gets no downloads).
"""
import sys, urllib.request, io, os
from PIL import Image, ImageDraw

ID = 'bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_5'
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/vapours/')

def get(n, w=None):
    suffix = '_w%d' % w if w else ''
    url = 'https://archive.org/download/%s/page/leaf%d%s.jpg' % (ID, n, suffix)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'leaf':
        n = int(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
        open(SCR + 'ia%d_w%d.jpg' % (n, w), 'wb').write(get(n, w))
        print('saved', n)
    elif cmd == 'contact':
        a, b, s = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); name = sys.argv[5]
        ims = []
        for n in range(a, b + 1, s):
            try:
                im = Image.open(io.BytesIO(get(n, 220))).convert('L')
            except Exception as e:
                im = Image.new('L', (220, 360), 128)
            d = ImageDraw.Draw(im); d.rectangle((0, 0, 60, 18), fill=255); d.text((2, 2), str(n), fill=0)
            ims.append(im)
        cols = 8
        w = 220; h = max(i.size[1] for i in ims)
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new('L', (cols * w, rows * h), 255)
        for k, im in enumerate(ims):
            sheet.paste(im.resize((w, int(im.size[1] * w / im.size[0]))), ((k % cols) * w, (k // cols) * h))
        sheet.save(SCR + name)
        print('saved', name, sheet.size)
    print('PASS')
