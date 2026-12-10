r"""Insert the figures of chapter 17 into ch17/chapter17.md, each after a fixed anchor line.
Usage: python code/ch17/add_figures.py   (idempotent: a figure whose id is in the file is skipped)
Each entry: (id, anchor text that starts or is inside the line after which the block goes, lead sentence, file, alt, caption).
"""
import pathlib, re
from PIL import Image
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
 ("fig-carnot-clapeyron", "Carnot proved in 1824 that the work from heat depends only on the temperatures",
  "Fig. 17.{n} shows Carnot, and Clapeyron, through whose paper of 1834 Clausius knew Carnot's theorem.",
  ["img/carnot-1813.jpg", "img/clapeyron.jpg"],
  ["Sadi Carnot as a young man in the uniform of the Ecole Polytechnique", "Emile Clapeyron, seated, reading a sheet"],
  "**Fig. 17.{n}.** Left: Sadi Carnot at 17, in the uniform of the École polytechnique; an engraving of 1878 after the painting by L.-L. Boilly of 1813 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sadi_Carnot_Boilly_1813.jpg), public domain). Right: Émile Clapeyron, who put Carnot's theory into equations and graphs in 1834; a photograph by an unknown maker, date not known, after 1839 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Clapeyron-reading.jpg), public domain; the file is small)."),
 ("fig-rankine", "## 17.1 Edinburgh, 4 February 1850.",
  "Fig. 17.{n} shows Rankine, a view of Edinburgh, and the plate of his paper of July 1849.",
  ["img/rankine-annan.jpg", "img/edinburgh-royal-institution-1829.jpg", "img/rankine-1849-plate1.jpg"],
  ["W. J. M. Rankine, seated, in an academic gown", "The Royal Institution building on the Mound, Edinburgh, engraving", "Plate I: curves of vapour pressure against temperature for four liquids"],
  "**Fig. 17.{n}.** Left: W. J. M. Rankine; photograph by Thomas Annan, date not known, 1872 or earlier ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:William_John_Macquorn_Rankine_by_Thomas_Annan.jpg), public domain). Centre: the Royal Institution on the Mound, Edinburgh; engraving after T. H. Shepherd, 1829 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MA(1829)_p.148_-_Royal_Institution,_or_School_of_Arts,_Edinburgh_-_Thomas_Hosmer_Shepherd.jpg), public domain). Right: Plate I of Rankine's paper in the *Edinburgh New Philosophical Journal* XLVII (July 1849): his formula for the pressure of the vapours of alcohol, ether, turpentine and petroleum against Ure's experiments ([Internet Archive](https://archive.org/details/sim_the-edinburgh-new-philosophical-journal_april-1849-october-1849_47), leaf 45)."),
 ("fig-clausius", "## 17.2 Berlin, 18 February 1850.",
  "Fig. 17.{n} shows Clausius, Berlin, and the first page of his paper.",
  ["img/clausius-1865.jpg", "img/berlin-unter-den-linden-1845.jpg", "img/clausius-1850-p368.jpg"],
  ["Rudolf Clausius, standing, one hand on a book", "Painting of the Opera House and the street Unter den Linden in Berlin", "Printed page 368 with the title of Clausius's paper"],
  "**Fig. 17.{n}.** Left: Rudolf Clausius, about 1865; photograph by J. Keller, ETH-Bibliothek Zürich ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ETH-BIB-Clausius,_Rudolf_Immanuel_(1822-1888)-Portrait-Portr_08873.png), public domain). Centre: the Royal Opera House and Unter den Linden, Berlin; painting by Eduard Gaertner, 1845 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Eduard_Gaertner_-_Ansicht_der_K%C3%B6niglichen_Oper_und_Unter_den_Linden,_Berlin_(1845).jpg), public domain). Right: the first page of the paper, *Annalen der Physik und Chemie* 79 (1850), p. 368 ([Internet Archive](https://archive.org/details/sim_annalen-der-physik_1850_79_3/page/368))."),
 ("fig-regnault", "## 17.4 The same paper, pages 504 to 524.",
  "Fig. 17.{n} shows Regnault, whose measurements on steam the chapter uses.",
  ["img/regnault-1861-65.jpg"],
  ["Henri Victor Regnault, seated at a table with books"],
  "**Fig. 17.{n}.** Henri Victor Regnault; carte-de-visite photograph by Léon Crémière, 1861 to 1865, Metropolitan Museum of Art ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Henri_Victor_Regnault_carte_de_visite.jpg), public domain)."),
 ("fig-poggendorff", "## 17.5 Glasgow, 14 September 1850.",
  "Fig. 17.{n} shows the editor to whom Rankine wrote, and the old College of Glasgow.",
  ["img/poggendorff-1856.jpg", "img/glasgow-college-1870.jpg"],
  ["J. C. Poggendorff, lithograph, half length", "The old University of Glasgow buildings on the High Street"],
  "**Fig. 17.{n}.** Left: J. C. Poggendorff, editor of the *Annalen der Physik und Chemie*; lithograph by Rudolf Hoffmann, 1856, after a photograph by Halffter ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Poggendorff_Litho.jpg), public domain). Right: the old College of the University of Glasgow on the High Street; photograph by T. and R. Annan, about 1870 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Front_of_The_University_of_Glasgow_1870.png), public domain)."),
 ("fig-thomson", "## 17.6 Edinburgh, 17 March 1851.",
  "Fig. 17.{n} shows Thomson, Joule, and the first page of Thomson's paper.",
  ["img/thomson-1860s.jpg", "img/joule-1860.jpg", "img/thomson-1851-p261.jpg"],
  ["William Thomson, seated, in a gown, with a paper", "James Prescott Joule, head and shoulders", "Printed page 261 with the title of Thomson's paper"],
  "**Fig. 17.{n}.** Left: William Thomson, professor at Glasgow; photograph of the 1860s, maker not known ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lord_Kelvin.jpg), public domain). Centre: James Prescott Joule, about 1860, maker not known, ETH-Bibliothek Zürich ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ETH-BIB-Joule,_James_Prescott_(1818-1889)-Portrait-Portr_08162.tif), public domain). Right: the first page of Thomson's paper, *Trans. RSE* XX, p. 261, read 17 March 1851 ([Internet Archive](https://archive.org/details/transactionsofro20royal/page/261))."),
]

def block(fid, src, alt, cap):
    srcs, alts = (src, alt) if isinstance(src, list) else ([src], [alt])
    def flex(x):   # flex-grow = width/height, so the images of one row get one height
        if not x.endswith(".jpg"):
            return ""
        w, h = Image.open(P.parent / x).size
        return f' style="flex:{round(w / h, 3)}"'
    imgs = "".join(f'<img src="{x}" alt="{a}"{flex(x)}>' for x, a in zip(srcs, alts))   # one line: numbering needs it
    cap = re.sub(r"\[([^\]]+)\]\((https?://[^ ]+?\.(?:jpg|png|tif)|https?://[^ )]+)\)", r'<a href="\2">\1</a>', cap)
    cap = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", cap))
    cap = re.sub(r"`(.+?)`", r"<code>\1</code>", cap)
    cls = "fig gallery" if srcs[0].endswith(".jpg") else "fig"   # photographs and scans sit in one row
    return (f'<figure id="{fid}" class="{cls}">\n{imgs}\n'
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
