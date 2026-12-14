r"""Insert the plotted figures of chapter 19 (ch19/fig/*.svg) into ch19/chapter19.md, each after a fixed anchor paragraph.
Usage: python code/ch19/add_figures.py   (idempotent: a figure whose id is in the file is skipped)
The 9 figures with the 12 images of ch19/img/ were placed by code/ch19/assemble.py and are NOT inserted here. This script
adds only the plotted figures, then numbers all figures by order of appearance (Fig. 19.1, 19.2, ...: the caption, and the
lead sentence of a plotted figure), and checks that every file of ch19/img/ and of ch19/fig/ is used exactly once.
Each entry: (id, anchor = start of the paragraph after which the block goes, lead sentence, file, alt, caption).
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "ch19" / "chapter19.md"
FIGS = [
 ("fig-timeline", "The chapter does not decide who was first.",
  "Fig. 19.{n} puts the dated documents of 1850 to 1859 on one time scale.",
  "fig/fig-timeline.svg",
  "Time line from February 1850 to September 1859 with 14 dated documents of Rankine, Clausius and Hirn, and of the Institution of Engineers in Scotland",
  "**Fig. 19.{n}.** The dated documents of the chapter, 4 February 1850 to 22 September 1859. The date and the weekday of each are from the head of the chapter or from the section named in brackets; the counts of 441 days (4 February 1850 to 21 April 1851), 461 days (19 January 1854 to 25 April 1855), 110 days (22 March to 10 July 1857, and 10 July to 28 October 1857) and 540 days (31 March 1858 to 22 September 1859) are the counts that the sections print. The days of 25 April 1855 and of 7 November 1855 are from secondary sources. Open circles: the print gives the month and no day (Clausius, *Annalen* 97, Nos. 3 and 4, 1856); they are drawn at mid-month. The day 31 March 1858 is known by the place of the minute in the volume and is not printed on the page. Colour: Rankine orange, Clausius teal, Hirn pink, the Institution of Engineers in Scotland and the chair at Glasgow violet. Drawn by this book."),
 ("fig-cycle", "**(19.128) The duty.**",
  "Fig. 19.{n} draws the four corner points of the cycle of art. 44.",
  "fig/fig-cycle.svg",
  "Pressure against volume on logarithmic scales: four corner points A, B, C and D of a closed cycle, joined by two solid horizontal lines and two dashed lines",
  "**Fig. 19.{n}.** The cycle $ABCD$ of art. 44 of Rankine 1854 (*Phil. Trans.* 144, p. 165), one pound of water between $140$ and $40$ degrees Centigrade, on logarithmic scales. Each corner is a printed number: the pressures $7557$ and $153.34$ pounds on the square foot, $V_B=8.004$, $V_D=49.1$ and $V_C=258.1$ cubic feet (table of (19.127), (19.128)); the volume of the liquid at $A$ is $v=0.017$ cubic foot, from the data of art. 41 (p. 162). $AB$ is the evaporation at $140$ degrees (orange), $CD$ the condensation at $40$ degrees (teal). The paper prints no point of the curves $BC$ and $DA$; the dashed lines are straight lines on these scales and are not the curves, so the figure does not show the area $ABCD$, which the paper prints as $171{,}484.75$ foot-pounds ($0.2424\\times707{,}445.36$). Drawn by this book."),
 ("fig-clausius-pambour", "(The last two columns are computed.) In the first row of the table, above the line,",
  "Fig. 19.{n} draws the two tables of work, without and with a condenser.",
  "fig/fig-clausius-pambour.svg",
  "Two panels, without and with a condenser: work in kilogram-metres against volume, for the equations of Clausius and for the law of Pambour, with a crossing at 0.84 in the left panel",
  "**Fig. 19.{n}.** The work of Clausius and the work by Pambour's law in the two tables of Clausius 1856 (*Annalen* 97 No. 4, pp. 548 and 552), as printed: left, the engine without a condenser, nine rows; right, with a condenser, six rows (19.327). Teal circles: the work of Clausius. Orange squares: the work by Pambour's law, which has one volume ($0.3883$; $1.032$) for the first two rows of each table, so that the orange line rises vertically there. The first row of each table is the engine without clearance and the others have $\\varepsilon=0.05$. The vertical axis is the work $W$ in kilogram-metres and the horizontal axis is the volume $V$ of the print. The crossing at $V=0.84$ is a straight line between the rows $V=0.8$ and $V=0.9$ (computed by this book; the page does not give it); with a condenser the two series do not cross in the volumes of the table. Drawn by this book."),
 ("fig-hirn-cases", "These are quotients of this book.",
  "Fig. 19.{n} sets the printed numbers of the seven cases beside the quotients of (19.190).",
  "fig/fig-hirn-cases.svg",
  "Two panels for the seven cases 1A to 3B of Hirn: printed delta q and printed q0 minus q1 on the left, and quotients of work by delta q on the right, with a band from 424 to 432",
  "**Fig. 19.{n}.** The seven cases of Hirn 1865 (pp. 44 to 46). Left: the printed $\\Delta q$ (orange) and the printed difference $q_0-q_1$ (teal) of each case, in heat units per second (tables of (19.198) and (19.199)); the two agree except in 1C ($38.08$ and $58.08$) and in 3A ($21.5$ and $21.15$). Right: the quotient $F/\\Delta q$ that this book forms with the printed $F$ and the printed $\\Delta q$ (orange), $270.8$ to $314.0$ kilogram-metres per heat unit, and, in open teal circles, the two quotients with the other number, $193.7$ and $319.1$ (19.190). The violet band is Joule's $424$ and Hirn's $432$ kilogram-metres per heat unit (read in section 19.10, p. 56 of the book of 1865). The quotients are the book's own and are not Hirn's equivalents. Drawn by this book."),
 ("fig-admiral-thetis", "**FLAG:** the recomputed mean effective pressure of the top end",
  "Fig. 19.{n} puts the printed and the recomputed pressures of the two engines beside the observed pressures.",
  "fig/fig-admiral-thetis.svg",
  "Two panels, the Admiral and the Thetis: printed and recomputed mean effective pressures at the two ends of the cylinder, with the observed pressure as a dashed line",
  "**Fig. 19.{n}.** The mean effective pressures, in pounds on the square inch, of the two examples of the *Manual* of 1859 (art. 289, pp. 405 to 407; (19.541) to (19.547)). Left, the Admiral: printed $15.1$ and $10.95$, with the printed mean $13.03$ (the mean of the two is $13.025$); recomputed $15.11$ and $10.97$; the approximate formulae $13.17$ (triangle); observed $13.10$. Right, the Thetis: printed $20.7$ and $21.6$, with the printed mean $21.15$; recomputed $20.70$ and $21.46$; observed $21.00$. The differences of the printed mean from the observed number are $-0.07$ ($0.53$ per cent) and $+0.15$ ($0.71$ per cent), against the limit of $0.5$ on p. 404. The pages read do not name the source of the observed numbers. Drawn by this book."),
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
        lines[j] = re.sub(r"(<figcaption><strong>Fig\. 19\.)(\{n\}|\d+)", lambda mm: mm.group(1) + str(k), lines[j], count=1)
        assert f"<strong>Fig. 19.{k}.</strong>" in lines[j], (m.group(1), lines[j][:80])
        if lines[i - 2].startswith("Fig. 19."):
            lines[i - 2] = re.sub(r"^Fig\. 19\.(\{n\}|\d+)", f"Fig. 19.{k}", lines[i - 2])
    s = "\n".join(lines)
    P.write_bytes(s.encode("utf-8"))
    # checks: every image file and every plotted figure file exactly once
    used = re.findall(r'<img src="([^"]+)"', s)
    for folder, pat in (("img", ("*.jpg", "*.png")), ("fig", ("*.svg",))):
        files = sorted(f.name for p in pat for f in (ROOT / "ch19" / folder).glob(p))
        assert files, folder
        for f in files:
            assert used.count(f"{folder}/{f}") == 1, (folder, f, used.count(f"{folder}/{f}"))
        for u in used:
            if u.startswith(folder + "/"):
                assert (ROOT / "ch19" / u).exists(), u
    nfig = s.count("<figure id=")
    print(f"inserted {n}; figures in file {nfig}; image files used once: {sum(u.startswith('img/') for u in used)}; plotted files: {sum(u.startswith('fig/') for u in used)} PASS")

if __name__ == "__main__":
    main()
