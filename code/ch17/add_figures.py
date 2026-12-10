r"""Insert the figures of chapter 17 into ch17/chapter17.md, each after a fixed anchor line.
Usage: python code/ch17/add_figures.py   (idempotent: a figure whose id is in the file is skipped)
Each entry: (id, anchor text that starts or is inside the line after which the block goes, lead sentence, file, alt, caption).
"""
import pathlib, re
P = pathlib.Path(__file__).resolve().parents[2] / "ch17" / "chapter17.md"
FIGS = [
 ("fig-timeline", "Can Carnot's theorem stay true if heat is not conserved?",
  "Fig. 17.{n} shows the dated events of the chapter in time order.",
  "img/fig-timeline.svg",
  "Timeline from February 1850 to August 1851 with ten dated events of Rankine, Clausius and Thomson",
  "**Fig. 17.{n}.** The events of the chapter, February 1850 to August 1851. Each date is from the section named in brackets. Colour: Rankine orange, Clausius teal, Thomson violet. Drawn by this book (`code/ch17/figures.py`)."),
 ("fig-cycle", "Thus the volumes at $\\mathrm a$, $\\mathrm b$, $\\mathrm d$, $\\mathrm c$ are",
  "Fig. 17.{n} shows the four steps for a cycle of finite size.",
  "img/fig-cycle.svg",
  "Pressure against volume: isotherm ab, adiabat bc, isotherm cd, adiabat da; the enclosed area is the work",
  "**Fig. 17.{n}.** The cycle $\\mathrm a \\to \\mathrm b \\to \\mathrm c \\to \\mathrm d \\to \\mathrm a$ of a gas in the plane of $v$ and $p$, drawn for a finite cycle: the isotherms are at $t_1$ and $t_2$; in Clausius's small cycle of (c) they are at $t$ and $t - dt$. The area inside the curve is the work $W$. Shape only (air, $k = 1{,}421$, D11.2); the axes carry no scale. Clausius's own figure is his Fig. 1, p. 379. Drawn by this book."),
 ("fig-carnot-clausius", "On p. 501 Clausius compared the two quantities in the small cycles",
  "Fig. 17.{n} draws the two parts of (17.40).",
  "img/fig-carnot-clausius.svg",
  "Two diagrams: Carnot, heat Q1 in equals heat Q2 out; Clausius, Q2 equals Q1 minus A W",
  "**Fig. 17.{n}.** The two parts of Carnot's assumption, (17.40). Left: Carnot's body gives out the heat that it takes in, $Q_2 = Q_1$. Right: Clausius keeps the transfer of heat from $\\mathcal S$ to $\\mathcal R$ and rejects the conservation; the heat consumed is $A\\,W = Q_1 - Q_2$, by the principle (17.20). Drawn by this book."),
 ("fig-values-J", "**(17.75)** [historical claim: the numbers and the conclusion as printed on p. 522 to 524].",
  "Fig. 17.{n} puts these values next to the values of Rankine and Thomson from §17.1, §17.5 and §17.6.",
  "img/fig-values-J.svg",
  "Dot chart of nine values of J between 370 and 460 kilogram-metres per heat unit",
  "**Fig. 17.{n}.** Values of $J = 1/A$ in kg·m per heat unit, as this chapter prints them: (17.11), (17.74), (17.75), (17.82), (17.117). Joule's three values are in the form that Clausius reduced to French measures. Drawn by this book."),
 ("fig-h-steam", "Rankine printed no value of $K_S$; the two Rankine columns are this book's.",
  "Fig. 17.{n} draws the four columns of the table.",
  "img/fig-h-steam.svg",
  "Line chart of h against temperature from 0 to 200 degrees; all values are negative",
  "**Fig. 17.{n}.** The heat $h$ that saturated steam must receive per kg and degree, 0° to 200°: Clausius's (33.), (17.70), as a line; his printed Table VI as dots; Rankine's (17.81) with two sets of constants. Every value is below zero (17.13). Drawn by this book from the table above."),
]

def block(fid, src, alt, cap):
    cap = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", cap)   # a raw HTML block gets no Markdown
    cap = re.sub(r"`(.+?)`", r"<code>\1</code>", cap)
    return (f'<figure id="{fid}" class="fig">\n<img src="{src}" alt="{alt}">\n'
            f'<figcaption>{cap}</figcaption>\n</figure>')

def main():
    s = P.read_text(encoding="utf-8")
    lines = s.split("\n")
    n = 0
    for fid, anchor, lead, src, alt, cap in FIGS:
        if f'id="{fid}"' in s:
            continue
        hits = [i for i, l in enumerate(lines) if anchor in l]
        assert len(hits) == 1, (fid, len(hits))
        i = hits[0]
        if fid == "fig-carnot-clausius":       # before the paragraph of the anchor, after (17.40) and its label
            ins = ["", lead, "", block(fid, src, alt, cap), ""]
            lines[i:i] = ins
        else:
            add = ([lead, ""] if lead else []) + [block(fid, src, alt, cap), ""]
            lines[i + 1:i + 1] = [""] + add
        s = "\n".join(lines); n += 1
    s = "\n".join(lines)
    order = re.findall(r'<figure id="([^"]+)"', s)
    for k, fid in enumerate(order, 1):   # number by order of appearance; the lead sentence is the line 2 above the block
        s = re.sub(r'(Fig\. 17\.)(\{n\}|\d+)(?=[^\n]*\n\n<figure id="%s")' % re.escape(fid), r'\g<1>%d' % k, s)
        s = re.sub(r'(<figure id="%s"[^\n]*\n[^\n]*\n<figcaption><strong>Fig\. 17\.)(\{n\}|\d+)' % re.escape(fid), r'\g<1>%d' % k, s)
    lines = s.split("\n")
    P.write_text(s, encoding="utf-8")
    print(f"inserted {n}; figures in file {s.count('<figure id=')}")

if __name__ == "__main__":
    main()
