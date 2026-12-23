r"""Stage W4 image reading of chapter 21 (needs the network and PIL): the nitric oxide cell of It. p. 327.
Fetches the page image of Google Books VQOrAAAAIAAJ, label PA327 (the printed page 327; largest width 1502 px), cuts the glyph
of the first digit of the weight cell of "Biossido d'azoto" and the glyphs of the row "325" (percloruro di ferro: 3, 2, 5),
and prints the correlation of the glyph images (20 x 28 px grey). The cell is read as 3 when it matches the 3 of 325 better than
the 5 of 325. Glyph boxes (y, x, h, w) were found by connected components in the weight column (x 540 to 700) of the image.
The image goes to the scratch folder, never into ROOT. Prints PASS when the 3 matches better than the 5 by more than 0.2.
Usage: python -X utf8 -I code/ch21/w4_images.py
"""
import re, html, os, urllib.request
import numpy as np
from PIL import Image
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21W4/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}
LABEL = "PA327"
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
def page_image():
    f = SCR + f"gb_{LABEL}_w1800.png"
    if not os.path.exists(f):
        os.makedirs(SCR, exist_ok=True)
        p = get("https://www.google.com/books/edition/_/VQOrAAAAIAAJ?hl=en&gbpv=1&pg=" + LABEL).decode("utf-8", "replace")
        u = re.findall(r"books/content\?id=VQOrAAAAIAAJ&amp;pg=" + LABEL + r"&amp;img=1&amp;zoom=\d&amp;hl=en&amp;sig=[A-Za-z0-9_-]+", p)
        assert u, "no signed url"
        open(f, "wb").write(get("https://books.google.com/" + html.unescape(u[0]) + "&w=1800"))
    return np.array(Image.open(f).convert("L")).astype(float)
def glyph(im, y, x, h, w):
    c = Image.fromarray(im[y:y + h, x:x + w].astype("uint8")).resize((20, 28), Image.LANCZOS)
    return np.array(c).astype(float)
def corr(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
def main():
    im = page_image()
    assert im.shape[1] == 1502, im.shape
    bio = glyph(im, 1724, 595, 23, 15)                      # first digit of the weight cell of "Biossido d'azoto"
    three, two, five = glyph(im, 1641, 580, 24, 15), glyph(im, 1641, 597, 23, 13), glyph(im, 1641, 612, 23, 15)
    c3, c2, c5 = corr(bio, three), corr(bio, two), corr(bio, five)
    print(f"first digit of the nitric oxide cell against the 3 of 325: {c3:.2f}; against its 2: {c2:.2f}; against its 5: {c5:.2f}")
    assert c3 - c5 > 0.2 and c3 > 0.8
    print("the first digit is the print's 3: PASS")

if __name__ == "__main__":
    main()
