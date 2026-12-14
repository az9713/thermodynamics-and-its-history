r"""Insert the plotted figures of chapter 18 (ch18/fig/*.svg) into ch18/chapter18.md, each after a fixed anchor paragraph.
Usage: python code/ch18/add_figures.py   (idempotent: a figure whose id is in the file is skipped)
The 16 figures with the 37 images of ch18/img/ were placed by code/ch18/assemble.py and are NOT inserted here. This script
adds only the plotted figures, then numbers all figures by order of appearance (Fig. 18.1, 18.2, ...: the caption, and the
lead sentence of a plotted figure), and checks that every file of ch18/img/ and of ch18/fig/ is used exactly once.
Each entry: (id, anchor = start of the paragraph after which the block goes, lead sentence, file, alt, caption).
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "ch18" / "chapter18.md"
FIGS = [
 ("fig-timeline", "The chapter does not decide who was first.",
  "Fig. 18.{n} puts the dated documents of the chapter on one time scale.",
  "fig/fig-timeline.svg",
  "Time line from December 1851 to September 1865 with 22 dated documents of Thomson, Joule, Rankine and Clausius",
  "**Fig. 18.{n}.** The dated documents of the chapter, 15 December 1851 to 4 September 1865. The date and the weekday of each are from the head of the chapter or from the section named in brackets; the counts of 102, 53 and 27 days are the counts that the head and (18.421) print. Colour: Thomson violet, Joule and Thomson (joint papers) pink, Rankine orange, Clausius teal. The number 12 of volume 93 of the *Annalen* (1854) has no date of issue in the notes and is not on the scale. Drawn by this book (`code/ch18/figures.py`)."),
 ("fig-part4-law", "**(18.195) The theoretical cooling, p. 587.**",
  "Fig. 18.{n} draws the two tables of p. 587 with the two formulas of (18.195).",
  "fig/fig-part4-law.svg",
  "Two panels, air and carbonic acid: printed actual and theoretical cooling against temperature, with the curve of the inverse square of 273.7 plus t",
  "**Fig. 18.{n}.** The tables of p. 587 of Part IV (*Phil. Trans.* 152) against the law of the inverse square of $273.7 + t$, (18.195). Dots: the actual values of the print. Squares: the theoretical values of the print. Line: $.92\\,(273.7/(273.7+t))^2$ for air (left) and $4.64\\,(273.7/(273.7+t))^2$ for carbonic acid (right). Air at 0, 7.1, 39.5 and 92.8 °C; carbonic acid at 0, 7.4, 35.6, 54.0, 93.5 and 97.5 °C. The vertical axis is the quantity of the table, in the unit of the print. The book recomputes each printed theoretical value from its formula to within .015. Drawn by this book."),
 ("fig-zeros", "**(18.198) Three zeros in a row.**",
  "Fig. 18.{n} sets the numbers of (18.198) and of the sections before it side by side.",
  "fig/fig-zeros.svg",
  "Dot chart of nine values of the zero of temperature between 272.48 and 274.6, with a band from 273.4 to 274.0",
  "**Fig. 18.{n}.** Nine numbers for the zero of temperature, each as the print gives it or as the book computes it from a printed number (289.68 − 16 and 288.82 − 16; $1/E$ and $a$ for the two coefficients of air). Colour: Joule and Thomson pink, Thomson violet, Rankine orange, Clausius (with Regnault's $E$) teal. The band is $273.7 \\pm 0.3$: 273.7 is the value of p. 352, and the width .3 is the one that (18.201) takes for the print's \"two- or three-tenths of a degree\". The nine numbers are not nine measurements of one quantity (18.198): Rankine's 272.5 is the zero of his heat scale, and the others belong to the scales named in the labels. Drawn by this book."),
 ("fig-table349", "**(18.201) The two reductions of the same eight experiments.**",
  "Fig. 18.{n} plots the three sets of numbers of (18.187), (18.189) and (18.201).",
  "fig/fig-table349.svg",
  "Eight experiments on the horizontal axis; three series of J over mu at 16 degrees with their means 289.68, 289.33 and 288.82",
  "**Fig. 18.{n}.** The eight experiments of the table of p. 349 of Part II (rows I to VIII). Orange circles: the printed last column, mean 289.68. Teal squares: the last column recomputed by the sum rule from the table's own columns, (18.187), mean 289.33. Violet diamonds: the second calculation of p. 350, (18.189), mean 288.82. Dashed lines: the three means. The gap between the orange and the teal series is the flag of (18.187); the gap between the orange and the violet series is (18.201), .86 on the means. The vertical axis is $J/\\mu$ at 16 °C, in the unit of the print. Drawn by this book."),
]

def block(fid, src, alt, cap):
    cap = re.sub(r"\[([^\]]+)\]\((https?://[^ )]+)\)", r'<a href="\2">\1</a>', cap)
    cap = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", cap))
    cap = re.sub(r"`(.+?)`", r"<code>\1</code>", cap)
    return (f'<figure id="{fid}" class="fig">\n<img src="{src}" alt="{alt}">\n'
            f'<figcaption>{cap}</figcaption>\n</figure>')

def main():
    s = P.read_bytes().decode("utf-8")
    lines = s.split("\n")
    n = 0
    for fid, anchor, lead, src, alt, cap in FIGS:
        if f'id="{fid}"' in s:
            continue
        hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(hits) == 1, (fid, len(hits))
        lines[hits[0] + 1:hits[0] + 1] = ["", lead, "", block(fid, src, alt, cap)]   # the blank line after the anchor stays after the block
        s = "\n".join(lines); n += 1
    lines = s.split("\n")
    # number all figures by order of appearance: the caption, and the lead sentence of a plotted figure
    k = 0
    for i, l in enumerate(lines):
        m = re.match(r'<figure id="([^"]+)"', l)
        if not m:
            continue
        k += 1
        j = next(j for j in range(i, i + 12) if "<figcaption>" in lines[j])
        lines[j] = re.sub(r"(<figcaption><strong>Fig\. 18\.)(\{n\}|\d+)", lambda mm: mm.group(1) + str(k), lines[j], count=1)
        assert f"<strong>Fig. 18.{k}.</strong>" in lines[j], (m.group(1), lines[j][:80])
        if lines[i - 2].startswith("Fig. 18."):
            lines[i - 2] = re.sub(r"^Fig\. 18\.(\{n\}|\d+)", f"Fig. 18.{k}", lines[i - 2])
    s = "\n".join(lines)
    P.write_bytes(s.encode("utf-8"))
    # checks: every image file and every plotted figure file exactly once; the caveats of the two doubtful images
    used = re.findall(r'<img src="([^"]+)"', s)
    for folder, pat in (("img", ("*.jpg", "*.png")), ("fig", ("*.svg",))):
        files = sorted(f.name for p in pat for f in (ROOT / "ch18" / folder).glob(p))
        for f in files:
            assert used.count(f"{folder}/{f}") == 1, (folder, f, used.count(f"{folder}/{f}"))
        for u in used:
            if u.startswith(folder + "/"):
                assert (ROOT / "ch18" / u).exists(), u
    assert "It is a statue and not a likeness of Hirn from life" in s
    assert "a death after 1955 would need an age above 105 years" in s
    assert "inaugurated in 1894" in s
    nfig = s.count("<figure id=")
    print(f"inserted {n}; figures in file {nfig}; image files used once: {sum(u.startswith('img/') for u in used)}; plotted files: {sum(u.startswith('fig/') for u in used)} PASS")

if __name__ == "__main__":
    main()
