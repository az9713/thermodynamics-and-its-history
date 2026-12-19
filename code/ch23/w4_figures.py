r"""Stage W4 of chapter 23: place the 25 images of ch23/img in ch23/chapter23.md as 22 figure blocks (Fig. 23.1 to 23.22).
Each block is a <figure> with its images and one caption that gives what the page shows, the source (archive.org item and leaf,
or the Commons or BSB record), the maker and date, the rights reading and the caveat of ch23/img/MANIFEST.md. A block is
inserted after the paragraph that carries the bold label named in AFTER (and after the display equations that follow it, up
to the next label or heading); a BEFORE anchor puts the block before the heading "### Work" of a section. The program only
inserts figures: it never changes a word of the text. A second run inserts 0 (a figure whose id is in the file is skipped).
The table of p. 408 of the paper of 1865 is printed sideways: ch23/fig/sitzungsber-52-1865-p408-table-turned.jpg is the same
page turned 90 degrees to the right (made here with PIL from the file in img/); the block shows the turned copy.
Usage: python -X utf8 code/ch23/w4_figures.py
"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "ch23" / "chapter23.md"
IMG = ROOT / "ch23" / "img"
FIG = ROOT / "ch23" / "fig"

# (file, width, height, alt text); the turned copy has its sides exchanged
I = {
 "loschmidt-almanach-1896-plate.jpg": (2500, 3913, "Engraved portrait of an old man with a high forehead and a signature below"),
 "hann-1896-p261-career.jpg": (2500, 3913, "Printed page of a necrology of 1896, in German, with a date of death"),
 "sitzungsber-52-1865-p395-head.jpg": (1400, 2211, "Printed first page of a paper of the Vienna Academy with the title and the name of the author"),
 "nature-1-1870-p551-head.jpg": (2196, 3166, "Printed first page of a weekly with the date line and the title The Size of Atoms"),
 "nature-1-1870-p553-bounds.jpg": (2196, 3166, "Printed page with the end of an article and the initials W. T."),
 "thomson-peterhouse-dickinson-1869.jpg": (931, 1200, "Oil painting of a man in a red academic gown"),
 "sitzungsber-52-1865-p404-diameter.jpg": (1400, 2181, "Printed page with a line of figures that ends in a very small length in millimetres"),
 "sitzungsber-52-1865-p405-nobert.jpg": (1400, 2242, "Printed page with a sentence on ruled lines of an optician and a count of atoms in a row"),
 "sitzungsber-52-1865-p408-table-turned.jpg": (2196, 1400, "Printed table of volumes of liquids, turned to read upright"),
 "kopp-1856-lithograph.jpg": (1920, 2434, "Lithograph of a man with spectacles in a coat and bow tie, half length, with a facsimile signature"),
 "anzeiger-1865-p163-abstract.jpg": (2067, 3116, "Printed page of an abstract in German with a number of molecules in a cubic millimetre"),
 "sitzungsber-61-1870-p367-head.jpg": (2868, 4488, "Printed first page of a paper on the diffusion of gases with a banner along the top"),
 "sitzungsber-61-1870-p374-table1.jpg": (2256, 1484, "Printed table of seven experiments, scanned in landscape"),
 "theory-of-heat-1872-titlepage.jpg": (2446, 3870, "Title page of a book on heat, third edition, 1872"),
 "theory-of-heat-1872-p294-never-measured.jpg": (2446, 3870, "Printed page of a textbook with a sentence on two quantities never directly measured"),
 "life-1882-p383-campbell-letter.jpg": (2378, 3952, "Printed page with the head of a letter dated Glenlair, 19th October 1872"),
 "life-1882-p384-loschmidt-sentence.jpg": (2378, 3952, "Printed page that continues the letter with a sentence on two professors of Vienna"),
 "stefan-1893-commons.jpg": (1115, 1550, "Photographic copy of an engraved portrait of a man with a beard"),
 "maxwell-frontispiece-life-1882.jpg": (2210, 3880, "Engraved portrait of a bearded man with the printed words of the engraver below"),
 "nature-8-1873-p298-head.jpg": (2245, 3130, "Printed first page of a weekly with the date line August 14, 1873 and a title on Loschmidt's experiments"),
 "nature-8-1873-p300-tables.jpg": (2245, 3130, "Printed page with two tables, the last equations and a signature"),
 "nature-8-1873-p437-molecules-head.jpg": (2245, 3130, "Printed first page of a weekly with the date line Sept. 25, 1873 and the title Molecules"),
 "nature-8-1873-p441-table-molecular-data.jpg": (2245, 3130, "Printed page with the Table of Molecular Data and a second table of diffusion"),
 "boltzmann-1905-p100-maxwell-letter.jpg": (3036, 5040, "Printed page of a German speech with a passage from a letter of Maxwell in translation"),
 "boltzmann-1905-p243-the-name.jpg": (3036, 5040, "Printed page of a German speech with the words Loschmidtsche Zahl and a number of molecules"),
}

# (figure id, anchor, images, caption); in the order of the text
FIGS = [

("img-loschmidt-hann", "BEFORE:### Work@23.1", ["loschmidt-almanach-1896-plate.jpg", "hann-1896-p261-career.jpg"],
  "Loschmidt, and the necrology that gives his career. (1) The engraved plate before the necrology in the <em>Almanach der Kaiserlichen Akademie der Wissenschaften</em> 46 (1896), with the printed signature \"J. Loschmidt\" and the engraver's mark \"A. Steininger sc.\", from the Google scan <code>bub_gb_F_saAAAAYAAJ</code> (Princeton copy), leaf 248. The sitter is shown as an old man; the identity rests on the signature and on the place of the plate before the necrology. (2) P. 261 of the necrology, same item, leaf 251: the career from 1867 to 1891 and the death on \"8. Juli 1895\". The author, Julius Hann, is named by a catalogue entry and not on the page. Print of 1896; the engraver's death year was not found, so the rights reading rests on the date of the print (Public Domain Mark 1.0 on the item). Caveat: Google scans, with the \"Digitized by Google\" mark at the foot of the plate."),
 ("img-sitzungsber-52-p395", "AFTER:23.1", ["sitzungsber-52-1865-p395-head.jpg"],
  "The first page of the paper. J. Loschmidt, \"Zur Grösse der Luftmolecüle\", <em>Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften, mathematisch-naturwissenschaftliche Classe</em> 52 (II) (printed 1866), p. 395, from the Bayerische Staatsbibliothek, <code>bsb10535933</code>, canvas 00431 (canvas = page + 36). Session of 12 October 1865. Maker Josef Loschmidt (died 1895); print of 1866 (public domain by age: the maker died before 1956 and the print is before 1900). Caveat: a Google scan with the statement \"No Known Copyright - Non-Commercial Use Only\", which is a request and not a licence; the paper is toned."),
 ("img-sitzungsber-52-p408", "AFTER:23.13", ["sitzungsber-52-1865-p408-table-turned.jpg"],
  "The table of specific volumes. Same volume, p. 408, <code>bsb10535933</code>, canvas 00444: \"Specifisches Volum\" with the columns \"beobachtet\", \"Kopp\" and \"Loschmidt\". The page is printed sideways; the figure shows the page turned 90 degrees to the right (the scan itself shows it sideways). Josef Loschmidt, print of 1866. Caveat: a Google scan with the same statement as Fig. 23.2; the text on the back of the sheet shows through."),
 ("img-kopp-1856", "AFTER:23.14", ["kopp-1856-lithograph.jpg"],
  "Hermann Kopp. A lithograph by Rudolf Hoffmann (1820 to 1882) after a photograph by L. Horst, dated 1856, with the facsimile \"Hermann Kopp\"; Wikimedia Commons, file \"Hermann Kopp 1856.jpg\" (read 2026-12-19: public domain; credit Gleimhaus Halberstadt, Portraitindex), taken from the version of 1920 pixels (public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the identity rests on the facsimile signature and the Commons title; it was not compared with a second likeness."),
 ("img-sitzungsber-52-p404", "AFTER:23.16", ["sitzungsber-52-1865-p404-diameter.jpg"],
  "The line of the diameter. Same volume, p. 404, <code>bsb10535933</code>, canvas 00440: \"s = 8 x 0.000866 x 0.000140 = 0.000000969 mm\" and \"in runder Zahl: 1 Millionstel des Millimeters\". Josef Loschmidt, print of 1866. Caveat: a Google scan with the same statement as Fig. 23.2 (a request, not a licence)."),
 ("img-sitzungsber-52-p405", "AFTER:23.19", ["sitzungsber-52-1865-p405-nobert.jpg"],
  "The lines of Nobert and the count in a cube. Same volume, p. 405, <code>bsb10535933</code>, canvas 00441: \"250mal grösser\" and \"64 Millionen\". Josef Loschmidt, print of 1866. Caveat: a Google scan with the same statement as Fig. 23.2."),
 ("img-anzeiger-p163", "AFTER:23.21", ["anzeiger-1865-p163-abstract.jpg"],
  "The abstract of the paper. <em>Anzeiger der Kaiserlichen Akademie der Wissenschaften</em> 2 (1865), Nr. XXII, from the item <code>anzeigerderkaise21865kais</code>, leaf 183: \"866 Billionen Molecüle\" in a cubic millimetre and \"1·17 Millionstel-Millimeter\". Kaiserliche Akademie der Wissenschaften, Wien, 1865 (status NOT_IN_COPYRIGHT on the item; public domain by the date of the print). Caveat: the running head is printed \"136\" and \"163\" is written in a hand beside it; the day of issue of the number is not printed."),
 ("img-thomson-peterhouse", "BEFORE:### Work@23.3", ["thomson-peterhouse-dickinson-1869.jpg"],
  "William Thomson. Oil painting by Lowes Cato Dickinson (1819 to 1908), 1869, in a red academic gown, Peterhouse, Cambridge; Wikimedia Commons file, the same copy as in chapter 16 (public domain, PD-Art; artist died 1908). Caveat: the identity rests on the file title and the Peterhouse record, since the face is not named on the image; the picture nearest to the year 1870 that was found."),
 ("img-nature-1-p551", "AFTER:23.121", ["nature-1-1870-p551-head.jpg"],
  "The head of the article. <em>Nature</em> 1, p. 551: \"THURSDAY, MARCH 31, 1870\" and \"THE SIZE OF ATOMS\", from the item <code>paper-doi-10_1038_001551a0</code>, leaf 0. Signed \"W. T.\" on p. 553; William Thomson (died 1907); 31 March 1870 (Public Domain Mark 1.0 on the item; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the page carries a line \"(c) 1870 Nature Publishing Group\" that the scanner added; the item field is the Public Domain Mark."),
 ("img-nature-1-p553", "AFTER:23.128", ["nature-1-1870-p553-bounds.jpg"],
  "The bounds and the signature. <em>Nature</em> 1, p. 553, same item, leaf 2: \"6 x 10^21\", \"1/500,000,000 of a centimetre\" and \"W. T.\". William Thomson, 31 March 1870, same rights reading as Fig. 23.9. Caveat: the same scanner line."),
 ("img-sitzungsber-61-p367", "AFTER:23.182", ["sitzungsber-61-1870-p367-head.jpg"],
  "The first page of part I. J. Loschmidt, \"Experimental-Untersuchungen über die Diffusion von Gasen ohne poröse Scheidewände\", <em>Sitzungsberichte</em> 61 (II), p. 367, \"(Vorgelegt in der Sitzung am 10. März 1870)\", from the item <code>sbaww_61_2_0367-0380</code>, leaf 0. Josef Loschmidt (died 1895); print of 1870 (public domain by age: the maker died before 1956 and the print is before 1900; the item has no licence field and the page is public domain by age). Caveat: a grey banner of the Academy runs along the top (\"(c) Akademie d. Wissenschaften Wien; download unter www.biologiezentrum.at\"); the origin and the terms of the scan are not stated on the item."),
 ("img-sitzungsber-61-p374", "AFTER:23.186", ["sitzungsber-61-1870-p374-table1.jpg"],
  "Table I of part I. Same item, p. 374, leaf 7: \"Kohlensäure - Luft\", four experiments (nine analyses). Josef Loschmidt, 1870, same rights reading as Fig. 23.11. Caveat: the page is scanned in landscape; the same banner."),
 ("img-theory-of-heat", "AFTER:23.193", ["theory-of-heat-1872-titlepage.jpg", "theory-of-heat-1872-p294-never-measured.jpg"],
  "The textbook of 1872. J. Clerk Maxwell, <em>Theory of Heat</em>, third edition, from the Google scan <code>theoryheat00maxwgoog</code>. (1) The title page, leaf 7: \"THIRD EDITION\", \"LONGMANS, GREEN, AND CO.\", \"1872\". (2) P. 294, leaf 310: \"two quantities which have never been directly measured\". Maxwell (died 1879); print of 1872 (status NOT_IN_COPYRIGHT; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the scan is of a copy of the Oxford library (a stamp of the Radcliffe Library is on leaf 8); the catalogue entry of the item reads \"Reprint of the 1872 ed\", \"Westport, Conn., Greenwood Press\" and 1970, but the printed title page is of 1872."),
 ("img-life-1882-p383", "AFTER:23.194", ["life-1882-p383-campbell-letter.jpg", "life-1882-p384-loschmidt-sentence.jpg"],
  "The letter to Campbell of 19 October 1872. Campbell and Garnett, <em>The Life of James Clerk Maxwell</em> (London: Macmillan, 1882), from the item <code>lifeofjamesclerk00campuoft</code>. (1) P. 383, leaf 423: \"To Professor Lewis Campbell. Glenlair, Dalbeattie, 19th October 1872\". (2) P. 384, leaf 424: \"the theory of gases is being experimented on by Profs. Loschmidt and Stefan of Vienna\". Letter of Maxwell (died 1879), printed 1882 (type R, a print of the letter; status NOT_IN_COPYRIGHT; public domain by age: the maker died before 1956 and the print is before 1900)."),
 ("img-stefan-1893", "AFTER:23.195", ["stefan-1893-commons.jpg"],
  "Josef Stefan. A close photographic copy of an engraved portrait, \"originally published in Almanach der Wiener Academie in 1893\" (credit of the Digital Library of Slovenia); Wikimedia Commons, file \"Jožef Stefan.jpg\" (API read 2026-12-19: licence short name \"Public domain\", Copyrighted False; tags PD-1923 and PD-Austria; public domain by the date of the print). Caveat: the maker is unknown, and the plate of the Almanach itself was not found on archive.org. A second, cleaner copy of the same engraving (engraver K. Schönbauer, Smithsonian Libraries record, which asks for personal, research and study use) shows the same sitter and is not used."),
 ("img-maxwell-frontispiece", "BEFORE:### Work@23.5", ["maxwell-frontispiece-life-1882.jpg"],
  "Maxwell, as the frontispiece of the book of 1882 that prints his letters: an engraving by G. J. Stodart after a photograph by Fergus of Greenock; the same file as in the figure of chapter 22; from the item <code>lifeofjamesclerk00campuoft</code>. Print of 1882 (public domain by the date of the print). Caveat: the identity rests on the engraved name."),
 ("img-nature-8-p298", "AFTER:23.241", ["nature-8-1873-p298-head.jpg"],
  "The head of the paper of 14 August 1873. <em>Nature</em> 8, p. 298: \"[Aug. 14, 1873\" and \"On Loschmidt's Experiments on Diffusion in relation to the Kinetic Theory of Gases\", from the item <code>paper-doi-10_1038_008298a0</code>, leaf 0. Maxwell (died 1879); 14 August 1873 (Public Domain Mark 1.0 on the item; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the scanner line \"(c) 1873 Nature Publishing Group\" on the page."),
 ("img-nature-8-p300", "AFTER:23.247", ["nature-8-1873-p300-tables.jpg"],
  "Tables III and IV, the number and the credit. <em>Nature</em> 8, p. 300, same item, leaf 2: \"N = 19 x 10^18\", the sentence that credits Loschmidt, and the signature \"J. CLERK-MAXWELL\". Maxwell, 14 August 1873, same rights reading as Fig. 23.17. Caveats: the scanner line; Table III prints oxygen 500 and carbonic acid 430 (the discourse of September prints 560 and 379)."),
 ("img-nature-8-p437", "AFTER:23.302", ["nature-8-1873-p437-molecules-head.jpg"],
  "The head of the discourse. <em>Nature</em> 8, p. 437: \"Sept. 25, 1873\" and \"MOLECULES\", from the item <code>paper-doi-10_1038_008437a0</code>, leaf 0. Maxwell (died 1879); issue of 25 September 1873 (Public Domain Mark 1.0 on the item; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the scanner line \"(c) 1873 Nature Publishing Group\"."),
 ("img-nature-8-p441", "AFTER:23.307", ["nature-8-1873-p441-table-molecular-data.jpg"],
  "The Table of Molecular Data and the table of diffusion. <em>Nature</em> 8, p. 441, same item, leaf 4. Maxwell, 25 September 1873, same rights reading as Fig. 23.19. Caveat: letters of the heads of the first table are damaged on the scan; the scanner line is on the page."),
 ("img-boltzmann-p243", "AFTER:23.423", ["boltzmann-1905-p243-the-name.jpg"],
  "The name. L. Boltzmann, <em>Populäre Schriften</em> (Leipzig: Barth, 1905), p. 243, from the Google scan <code>populreschrifte00boltgoog</code>, leaf 253: \"welche wir die Loschmidtsche Zahl nennen wollen\" and \"rund gleich 100 Trillionen\". Boltzmann (died 1906); speech of 5 November 1899, printed 1905 (type R; status NOT_IN_COPYRIGHT; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: a Google scan; the year of the speech is not printed on the page."),
 ("img-boltzmann-p100", "AFTER:23.426", ["boltzmann-1905-p100-maxwell-letter.jpg"],
  "The letter of Maxwell in translation. Same book, p. 100 (running head \"Josef Stefan.\"), leaf 110: the passage of a letter of Maxwell in Boltzmann's translation. Boltzmann, speech of 8 December 1895, printed 1905 (type R; same rights reading as Fig. 23.21). Caveats: a Google scan; a translation; the page gives no date for the letter."),
]


def block(fid, imgs, cap, n):
    def src(f):
        return ("fig/" if f.endswith("-turned.jpg") else "img/") + f
    tags = "".join(f'<img src="{src(f)}" alt="{I[f][2]}" style="flex:{I[f][0] / I[f][1]:.3f}">' for f in imgs)
    return f'<figure id="{fid}" class="fig gallery">\n{tags}\n<figcaption><strong>Fig. 23.{n}.</strong> {cap}</figcaption>\n</figure>\n'


def make_turned():
    from PIL import Image
    FIG.mkdir(exist_ok=True)
    out = FIG / "sitzungsber-52-1865-p408-table-turned.jpg"
    if not out.exists():
        Image.open(IMG / "sitzungsber-52-1865-p408-table.jpg").rotate(-90, expand=True).save(out, quality=90)
    assert Image.open(out).size == (2196, 1400), Image.open(out).size


def main():
    make_turned()
    text = P.read_bytes().decode("utf-8")
    lines = text.split("\n")
    onfolder = sorted(p.name for p in IMG.glob("*.jpg"))
    names = [("sitzungsber-52-1865-p408-table.jpg" if f.endswith("-turned.jpg") else f) for _, _, ims, _ in FIGS for f in ims]
    assert sorted(names) == onfolder and len(names) == len(set(names)) == 25, ("each image once", sorted(set(names) ^ set(onfolder)))
    ins = []
    for n, (fid, anchor, imgs, cap) in enumerate(FIGS, 1):
        if f'<figure id="{fid}"' in text:
            continue
        kind, what = anchor.split(":", 1)
        if kind == "BEFORE":
            h, sec = what.split("@")
            sec_at = next(i for i, l in enumerate(lines) if l.startswith(f"## {sec} "))
            at = next(i for i in range(sec_at, len(lines)) if lines[i] == h)
        else:
            a = next(i for i, l in enumerate(lines) if l.startswith(f"**({what})"))
            at = next(i for i in range(a + 1, len(lines)) if re.match(r"\*\*\(23\.|#{1,4} |<figure|\[\^", lines[i]))
        ins.append((at, n, block(fid, imgs, cap, n)))
    for at, n, b in sorted(ins, reverse=True):
        lines[at:at] = b.rstrip("\n").split("\n") + [""]
    P.write_bytes("\n".join(lines).encode("utf-8"))
    print(f"{len(ins)} figure blocks inserted; {len(FIGS)} in all")


if __name__ == "__main__":
    main()
