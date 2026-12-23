"""Contact sheet of leaves. usage: python -X utf8 -I sheet.py FIRST LAST OUT"""
import sys
from PIL import Image, ImageDraw
D = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch13/theory/img")
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
leaves = list(range(a, b + 1))
cols = 6
tw, th = 330, 470
rows = (len(leaves) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th), "white")
dr = ImageDraw.Draw(sheet)
for i, n in enumerate(leaves):
    im = Image.open(f"{D}/leaf{n:03d}.jpg").convert("RGB")
    im.thumbnail((tw - 4, th - 24))
    x, y = (i % cols) * tw, (i // cols) * th
    sheet.paste(im, (x + 2, y + 22))
    dr.text((x + 4, y + 4), f"leaf {n}", fill="red")
sheet.save(out)
print(sheet.size)
