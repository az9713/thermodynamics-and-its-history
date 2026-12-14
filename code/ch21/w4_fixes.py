r"""Stage W4 text corrections of ch21/chapter21.md that the page images settle (2026-12-14).
Each edit replaces one exact string, asserts its count, and is skipped when the new string is already present (idempotent).
The images were read in the stage W4:
 - p. 55 of the translation of 1910 (archive.org b21687158, leaf 63, width 1600): "Genoa, 12th March 1858." and "abstract" are on the image;
 - It. p. 327 (Google Books VQOrAAAAIAAJ, label PA327, width 1502): the first glyph of the weight cell of nitric oxide has the
   shape of the 3 of "325" (code/ch21/w4_images.py prints the correlation of the glyph images: 0.88 against 0.61 for the 5);
 - It. p. 321 (label PA321, width 1400): "cioè che volumi eguali di essi" has no article before "volumi"; the chapter has it so;
 - Revue germanique p. 727 (leaf 733, width 1600): the second digit of "15 juin" has a flat top bar; not settled; both readings stay;
 - Chemical News p. 226 (leaf 558, the image of ch21/img): "a banquet laid for 120 persons"; the machine text said 110.
Only these strings change; no other text.
Usage: python -X utf8 code/ch21/w4_fixes.py
"""
import pathlib, re
P =pathlib.Path(__file__).resolve().parents[2] / "ch21" / "chapter21.md"
EDITS = [
 # (old, new, count of old)
 ("translation p. 55, machine text only]", "translation p. 55, IMG]", 2),
 ('The translation of 1910 has "Genoa, 12th March 1858." on its p. 55; in the machine text that this book used the digit 1 of "12th" is read as a backslash ("\\2th"), so that this book does not rest the date on the translation: p. 55 was read in machine text only.',
  'The translation of 1910 has "Genoa, 12th March 1858." on its p. 55, read on the page image (IMG; leaf 63 of the item `b21687158`, at width 1600): the date line stands under the last sentence, "But of all this I will give you an abstract in another letter."; the machine text of the item reads the digit 1 of "12th" as a backslash ("\\2th"), and the image shows the digit 1.', 1),
 ("Type D (the date line, IMG-IT); the counts are RECOMPUTED.", "Type D (the date line, IMG-IT and IMG); the counts are RECOMPUTED.", 1),
 ('has "abstract" where the Italian has "sunto" in the sentence of the promise (p. 55, machine text only).',
  'has "abstract" where the Italian has "sunto" in the sentence of the promise (p. 55, IMG).', 1),
 ("[historical claim; PRINTED, It. p. 327, IMG-IT; doubt of a digit]", "[historical claim; PRINTED, It. p. 327, IMG-IT]", 1),
 ("The cell of the weight shows a first digit that, at the size of the scan, can be read as 3 or as 5.",
  "The cell of the weight shows a first digit that, at the size of the first scan, could be read as 3 or as 5.", 1),
 ("This book reads the cell as 30. It is a reading of a small image, by a comparison of the shapes of the digits, and not a reading of a large image of a clear print. If the cell had 50, the row would not add up.",
  "This book read the cell again on the largest image that the service gives (1502 pixels wide, enlarged seven times): the first glyph has the shape of the 3 of 325 and not that of the 5 that ends 325. The cell is 30. If the cell had 50, the row would not add up.", 1),
 ("nitric oxide, is read as 30 from a small image (21.70).", "nitric oxide, is read as 30 on the largest image of the page, as the sum of its components requires (21.70).", 1),
 ("The nitric oxide cell reads **30** with the digit 3 or 5 not settled on the Italian image; 14 + 16 = 30.",
  "The nitric oxide cell reads **30**; the first digit is read as 3 on the largest image of the page (the glyph of the 3 of 325), and 14 + 16 = 30.", 1),
 ("The scan is small, and the first digit of the weight cell can be read as 3 or as 5 at the size of the image.",
  "The first digit of the weight cell could be read as 3 or as 5 at the size of the first scan.", 1),
 ("A larger image of the print would settle the digit, and none was available. Type D; IMG-IT with a doubt of a digit.",
  "The page image at the largest width of the service (1502 pixels) gives this result: the first glyph of the cell has the shape of the 3 of 325 (a flat top bar) and not that of the 5 that ends 325, and the cell is read as 30. Type D; IMG-IT.", 1),
 ('The second digit of "15" is set in bold and close to a 6 in the scan; both readings are given,',
  'The second digit of "15" is set in bold and close to a 6 in the scan. At eight-fold enlargement it has a flat top bar, as a 5 has, while the 6 of "1860" in the same type on p. 728 (leaf 734) has a rounded top; this favours 15, but the scan does not settle it, and both readings are given,', 1),
 # Chemical News p. 226 (archive.org chemicalnewsand05croogoog, leaf 558, width 4100): the image reads "a banquet laid for 120 persons"
 ('The *Chemical News* has "110" for the banquet in the machine text of its page; this book did not check the figure on the image.',
  'The *Chemical News* has "120" for the banquet on the image of its page (p. 226: "a banquet laid for 120 persons"); the machine text of that page reads "110", and the image does not.', 1),
 ("Banquet: **120** couverts (Moniteur) or **110** (Chemical News, OCR).",
  "Banquet: **120** couverts (Moniteur) and **120** persons (Chemical News, on the image; its machine text reads 110).", 1),
 # Fig. 21.5 (Meyer p. 106, leaf 114): the print has "von einander" in two words (line break after "unabhängig"); the alt text counted 3 footnotes, the page has 6 (*, **, ***, †, ††, †††)
 ('stated the view "fast gleichzeitig und unabhängig voneinander" (translation by this book: "almost at the same time and independently of one another")',
  'stated the view "fast gleichzeitig und unabhängig von einander" (translation by this book: "almost at the same time and independently of one another")', 1),
 ("Printed page of the same book with a paragraph and three numbered footnotes", "Printed page of the same book with a paragraph and six footnotes", 1),
 ('("110" for the banquet, not checked on the image)', '("120" for the banquet, read on the image; the machine text has "110")', 1),
]
def main():
    t = P.read_bytes().decode("utf-8")
    done = skipped = 0
    for old, new, n in EDITS:
        if t.count(old) == 0:
            plain = re.sub(r"\[([^\]]*)\]\([^)\s]*\)", r"\1", t)       # add_links.py may have wrapped words of the new text
            assert plain.count(new) >= 1, ("neither the old nor the new text", old[:60])
            skipped += 1
            continue
        assert t.count(old) == n, (old[:60], t.count(old), n)
        t = t.replace(old, new)
        done += 1
    P.write_bytes(t.encode("utf-8"))
    print(f"edits applied {done}; already applied {skipped}; PASS")

if __name__ == "__main__":
    main()
