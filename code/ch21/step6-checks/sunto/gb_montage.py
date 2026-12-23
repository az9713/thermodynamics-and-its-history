"""Montage of single table cells of the Google Books page PA327 (Nuovo Cimento 1858, p. 327), to compare the digit shapes of 3 and 5.
Cells are pixel boxes in the 575x958 z3 image (weight column x 195..265, row centre y +-11). usage: python -X utf8 -I gb_montage.py"""
from PIL import Image
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/")
im = Image.open(S + "gb_PA327.png")
cells = [("NO", 664), ("As 300", 429), ("I2 254", 399), ("PH3 35", 554), ("HCl 36.5", 484), ("Ossigeno 32", 289)]
tiles = []
for lab, yc in cells:
    c = im.crop((195, yc - 11, 265, yc + 11)).resize((70 * 6, 22 * 6), Image.LANCZOS)
    tiles.append(c)
W = 70 * 6 * 3 + 20
H = 22 * 6 * 2 + 10
m = Image.new("RGB", (W, H), "white")
for i, t in enumerate(tiles):
    m.paste(t, ((i % 3) * (70 * 6 + 10), (i // 3) * (22 * 6 + 10)))
m.save(S + "gb_327_montage.png")
print(m.size, [c[0] for c in cells])
