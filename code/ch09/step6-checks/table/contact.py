"""Contact sheet of leaves.  Usage: contact.py ID FIRST LAST OUT.jpg"""
import sys
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/table/')
ident, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
ims = []
for n in range(a, b + 1):
    im = Image.open(SCR + f'{ident}_leaf{n}.jpg').convert('RGB')
    im.thumbnail((360, 640))
    ims.append((n, im))
cols = 5
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * 370, rows * 660), 'white')
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(ims):
    x, y = (i % cols) * 370, (i // cols) * 660
    sheet.paste(im, (x, y + 18))
    d.text((x + 4, y + 2), f'leaf {n}', fill='red')
sheet.save(SCR + out, quality=70)
print('saved', out, len(ims))
print('PASS')
