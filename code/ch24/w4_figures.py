r"""Stage W4 of chapter 24: place the 21 images of ch24/img and 3 drawn figures in ch24/chapter24.md as 23 figure blocks (Fig. 24.1 to 24.23).
Each block is a <figure> with its image or images and one caption. A caption of a page or portrait gives what the page shows, the source
(archive.org item and leaf, or the Commons file), the maker and date, the rights reading and the caveat of ch24/img/MANIFEST.md. A caption of
a drawn figure says that the figure is drawn by this book from the numbers of (24.k). A block is inserted after the paragraph that carries the
bold label named in AFTER (and after the display equations that follow it, up to the next label, heading or figure), or before the heading
"### Work" of a section (BEFORE). The program only inserts figures: it asserts that the text without the figure blocks is the text before, byte
for byte. A second run inserts 0 (a figure whose id is in the file is skipped).
The three drawn figures are made here with matplotlib from the formulas of code/ch24/ep246_threelevels.py (a), code/ch24/ep242_shell.py (b) and
code/ch24/ep247_device.py (c); each number that the text prints is asserted. They are written to ch24/fig/ as PNG at 150 dpi.
Usage: python -X utf8 code/ch24/w4_figures.py
"""
import re, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "ch24" / "chapter24.md"
IMG = ROOT / "ch24" / "img"
FIG = ROOT / "ch24" / "fig"
AO = "https://archive.org/details/"


def A(item):
    return f'<a href="{AO}{item}"><code>{item}</code></a>'


ACAD = 'a grey banner of the Academy runs along the top ("©Akademie d. Wissenschaften Wien; download unter www.biologiezentrum.at"); the origin and the terms of the scan are not stated on the item'

# file -> alt text
ALT = {
 "knott-1911-p213-letter-head.jpg": "Printed page of a biography with a quotation from a letter of Maxwell dated Dec. 11, 1867",
 "knott-1911-p214-finite-being.jpg": "Printed page with the letter of Maxwell about a finite being and a pencilled note by Thomson",
 "theory-of-heat-1871-p308-being.jpg": "Printed page of a textbook with the heading Limitation of the Second Law of Thermodynamics",
 "thomson-peterhouse-dickinson-1869.jpg": "Oil painting of a man in a red academic gown",
 "nature-9-1874-p442-demons.jpg": "Printed page of a weekly dated April 9, 1874 with a footnote that defines a demon",
 "maxwell-papers-1890-p713-boltzmann.jpg": "Printed first page of a paper on Boltzmann's theorem on the average distribution of energy",
 "boltzmann-bude-commons.jpg": "Carte de visite of a man with glasses and a beard, half length, with the studio mark Leop. Bude Graz",
 "wienber-63-1871-p397-head-p2.jpg": "Printed first page of a paper of the Vienna Academy on the heat equilibrium of gas molecules of several atoms",
 "wienber-63-1871-p414-trial-form.jpg": "Printed page with the formula f equals A times e to the power minus h phi",
 "wienber-63-1871-p418-specific-heats.jpg": "Printed page with the ratio of specific heats 1.33 and 1.41",
 "wienber-63-1871-p679-head-p3.jpg": "Printed first page of a paper on some general theorems of heat equilibrium, with the session date 13 April 1871",
 "wienber-63-1871-p707-hypothesis.jpg": "Printed page with equation (27) and the heading of section 3, under a hypothesis",
 "wienber-63-1871-p711-not-yet.jpg": "Printed last page of a paper with six lines of text and the rest blank",
 "clausius-portrait-eth-c1886.jpg": "Carte de visite of an elderly man with a beard, with a studio mark of Bonn",
 "annalen-143-1871-p211-priority-head.jpg": "Printed page with the title of a note on the priority of a relation between the second law and the principle of least action",
 "annalen-144-1871-p265-clausius-head.jpg": "Printed page with the title of remarks on the claim of priority of Mr. Boltzmann by R. Clausius",
 "annalen-144-1871-p271-boltzmann-letter.jpg": "Printed page with a passage of a letter of Boltzmann in quotation marks",
 "stefan-1893-commons.jpg": "Photographic copy of an engraved portrait of a man with a beard",
 "maxwell-frontispiece-life-1882.jpg": "Engraved portrait of a bearded man with the printed words of the engraver below",
 "knott-1911-p114-unable-to-understand.jpg": "Printed page of a biography with paragraph (5) of a letter of Maxwell about the study of Boltzmann",
 "nature-8-1873-p438-claim.jpg": "Printed page of a weekly dated Sept. 25, 1873 in two columns",
}

DRAWN = {
 "f24-threelevels-24305.png": "Two panels against time: the numbers f1, f2, f3, and the quantity E3 that falls",
 "f24-shell-marginal-2474.png": "Curves of the density of the vis viva of one point for n equal to 2, 3, 4 and 10, a dashed exponential and dots of a count",
 "f24-device-error-24367.png": "Log-log plot of five errors that fall as epsilon falls, with a dashed line of slope three halves",
}

# (figure id, anchor, files, caption); in the order of the text. [[id]] is replaced by "Fig. 24.n" of that figure.
FIGS = [
 ("img-knott-1911", "AFTER:24.2", ["knott-1911-p213-letter-head.jpg", "knott-1911-p214-finite-being.jpg"],
  f"""Maxwell's letter of 11 December 1867, in the book of 1911. C. G. Knott, <em>Life and Scientific Work of Peter Guthrie Tait</em> (Cambridge University Press, 1911), from the Cornell copy {A("cu31924064123148")}. (1) P. 213, leaf 236 (running head "SKETCH OF THERMODYNAMICS"): Knott's words that Maxwell's reply "of date Dec. 11, 1867" was "probably the first occasion on which he put in writing his conception of those fine intelligences", and the start of the letter, "I do not know in a controversial manner the history of thermodynamics". (2) P. 214, leaf 237: the letter, with "Now conceive a finite being who knows the paths and velocities of all the molecules by simple inspection" and the last words "Only we can't, not being clever enough.", then Knott's line "To this is appended a pencilled annotation by Thomson" and the note. Below the note the same page shows Knott's line on an undated letter and the first lines of the Catechism ("Concerning Demons", questions 1 and 2); section 24.1 cites the Catechism from p. 215, as machine text, and does not take it from this page. Maxwell (died 1879) for the letter, Thomson (died 1907) for the note, Knott (died 1922) for the book; print of 1911 (type R: a print of the letter, the original not seen). The item has no licence field; public domain by age (rule A: each maker died before 1956). Caveats: the letter begins on p. 213; the passage is Maxwell's, not Tait's; the phrases "a finite being" and "Only we can't, not being clever enough" are both on p. 214."""),
 ("img-theory-of-heat-p308", "AFTER:24.4", ["theory-of-heat-1871-p308-being.jpg"],
  f"""The being in the textbook. J. Clerk Maxwell, <em>Theory of Heat</em>, p. 308, leaf 325, from the Google scan {A("theoryheat02maxwgoog")}: the heading "LIMITATION OF THE SECOND LAW OF THERMODYNAMICS" and "if we conceive a being whose faculties are so sharpened that he can follow every molecule in its course". Maxwell (died 1879); text of 1871 (status NOT_IN_COPYRIGHT on the item; public domain by age: the maker died before 1956). Caveats: a Google scan of a reprint (the item record reads "Westport, Conn., Greenwood Press" and 1970); the edition of this copy is not confirmed, because leaf 7, where the title page would stand, is blank in the scan; the right margin is clipped, so some lines are cut at the right edge, but the heading and the phrase quoted are complete."""),
 ("img-thomson-peterhouse", "AFTER:24.6", ["thomson-peterhouse-dickinson-1869.jpg"],
  """William Thomson, whose pencilled note [[img-knott-1911]] shows. Oil painting by Lowes Cato Dickinson (1819 to 1908), 1869, in a red academic gown, Peterhouse, Cambridge; Wikimedia Commons file, the same copy as in chapters 16 and 23 (public domain, PD-Art; the artist died in 1908). Caveats: the identity rests on the file title and the Peterhouse record, since the face is not named on the image; the painting is of 1869 and is not a picture of the year of the note, which has no date."""),
 ("img-nature-9-p442", "AFTER:24.7", ["nature-9-1874-p442-demons.jpg"],
  f"""The first print of the word. <em>Nature</em> 9, p. 442, headed "April 9, 1874", from the item {A("paper-doi-10_1038_009441c0")}, leaf 1: the sentence "an army of Maxwell's 'intelligent demons' stationed at the surface" and the footnote that begins "The definition of a 'demon,' according to the use of this word by Maxwell, is an intelligent being". No signature stands on this page; the catalogue entry of the item names William Thomson as the author (type R, as in (24.7)). Issue of 9 April 1874 (Public Domain Mark 1.0 on the item; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the foot of the scan, which carries the line "(c) 1874 Nature Publishing Group", is cropped (191 px); the text of the page is complete."""),
 ("draw-shell", "AFTER:24.74", ["f24-shell-marginal-2474.png"],
  """The count on the energy shell, drawn by this book from the numbers of (24.74). The density of the vis viva k of one point, (n-1)(nκ-k)<sup>n-2</sup>/(nκ)<sup>n-1</sup> with κ = 1, for n = 2, 3, 4 and 10 (full lines; each is zero beyond k = n), against the limit e<sup>-k</sup> (dashed), and the density of the discrete count for n = 3 with p = 600 parts (dots; every tenth of the 601 values). At k = κ the count gives 0.44334 and the formula for n = 3 gives 4/9 = 0.44444, as in (24.73). The curves approach e<sup>-k</sup> as n grows. Axes: k in units of κ, and the density in units of 1/κ (arbitrary units: κ is the mean vis viva of one point)."""),
 ("img-maxwell-papers-p713", "AFTER:24.79", ["maxwell-papers-1890-p713-boltzmann.jpg"],
  f"""Maxwell on the paper of 1868. J. Clerk Maxwell, <em>The Scientific Papers</em> II (Cambridge, 1890; edited by W. D. Niven), p. 713, from the item {A("scientificpapers02maxwuoft")}, leaf 745: "XCIV. On Boltzmann's Theorem on the average distribution of energy in a system of material points", marked "[From the Cambridge Philosophical Society's Transactions, Vol. XII.]", and the first sentence, which names Boltzmann's "Studien über das Gleichgewicht der lebendigen Kraft zwischen bewegten materiellen Punkten" with "[Sitzb. d. k. Akad. Wien, Bd. LVIII., 8 Oct. 1868]". Maxwell (died 1879); book of 1890 (type R: a print of a paper; status NOT_IN_COPYRIGHT; the item has no licence field; public domain by age: the maker died before 1956). Caveats: the page number 713 is read from the next leaf (leaf 746 prints 714 in its running head); "VOL. II. 90" at the foot is a signature mark, not a page number. Section 24.8 reads the same page in (24.424)."""),
 ("img-bude", "BEFORE:### Work@24.3", ["boltzmann-bude-commons.jpg"],
  """Ludwig Boltzmann. A carte de visite of the studio of Leopold Bude (1840 to 1907), Graz, half length, with glasses and a beard; the card reads "LEOP. BUDE" and "GRAZ". Wikimedia Commons file "Ludwig Boltzmann by Leopold Bude (Kunstbibliothek Berlin).jpg" (API read 2026-12-19: licence "Public domain", Copyrighted False; credit "Staatliche Museen zu Berlin, Digitale Sammlungen 1817303"); public domain by age (rule A: the maker died before 1956). Caveat: the Commons page gives a range of dates, "1870 to 1885", and the exact year of the sitting is not stated, so the picture is not tied to the year 1871 of this section."""),
 ("img-wien-397", "AFTER:24.122", ["wienber-63-1871-p397-head-p2.jpg"],
  f"""The head of the first paper of 1871. L. Boltzmann, "Über das Wärmegleichgewicht zwischen mehratomigen Gasmolekülen. Von Ludwig Boltzmann in Graz." (translation by this book: "On the heat equilibrium between gas molecules of several atoms"), <em>Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften, mathematisch-naturwissenschaftliche Classe</em> 63 (II), p. 397, from the item {A("sbaww_63_2_0397-0418")}, leaf 0. The page names Maxwell for the probability of the states of a molecule that is one material point ("hat Maxwell die Wahrscheinlichkeit der verschiedenen Zustände bestimmt (phil. mag. march. 1868)"; translation by this book: "Maxwell has determined the probability of the different states"). No "Vorgelegt" line stands on the page. Boltzmann (died 1906); print of 1871 (the item has no licence field; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: {ACAD}."""),
 ("img-wien-414", "AFTER:24.126", ["wienber-63-1871-p414-trial-form.jpg"],
  f"""The trial form. Same item, p. 414, leaf 17: "Setzen wir daher: f = Ae^(-hφ) und entsprechend f* = A*e^(-hφ*)" (translation by this book: "Let us therefore set") and the result (21). Boltzmann, 1871, same rights reading as [[img-wien-397]]. Caveat: the banner of the Academy (see [[img-wien-397]]) overprints the running head "Boltzmann"."""),
 ("img-wien-418", "AFTER:24.129", ["wienber-63-1871-p418-specific-heats.jpg"],
  f"""The specific heats. Same item, p. 418, leaf 21: the ratio 1·33 for molecules of two atoms, 1·41 for atmospheric air, the words "wie Clausius zuerst nachwies" (translation by this book: "as Clausius first showed") and the factors 1·63 and 0·81. Boltzmann, 1871, same rights reading as [[img-wien-397]]. Caveat: the banner of the Academy (see [[img-wien-397]])."""),
 ("img-wien-679", "AFTER:24.130", ["wienber-63-1871-p679-head-p3.jpg"],
  f"""The head of the second paper. L. Boltzmann, "Einige allgemeine Sätze über Wärmegleichgewicht. Von Ludwig Boltzmann in Graz. (Vorgelegt in der Sitzung am 13. April 1871.)" (translation by this book: "Some general theorems on heat equilibrium. By Ludwig Boltzmann in Graz. (Laid before the session of 13 April 1871.)"), <em>Sitzungsberichte</em> 63 (II), p. 679, from the item {A("sbaww_63_2_0679-0711")}, leaf 0; the first section links the theorems on molecules of several atoms with "Jacobi's Princip des letzten Multiplicators". Boltzmann (died 1906); print of 1871 (the item has no licence field; public domain by age: rules A and B). Caveat: {ACAD}."""),
 ("img-wien-707", "AFTER:24.135", ["wienber-63-1871-p707-hypothesis.jpg"],
  f"""The hypothesis. Same item, p. 707, leaf 28: equation (27) and the heading of section 3, "Ableitung des Wärmegleichgewichts zwischen Gasmolekülen aus dem zwischen einer endlichen Zahl materieller Punkte unter einer Hypothese" (translation by this book: "Derivation of the heat equilibrium between gas molecules from that between a finite number of material points, under a hypothesis"). Boltzmann, 1871, same rights reading as [[img-wien-679]]. Caveat: the banner of the Academy (see [[img-wien-679]])."""),
 ("img-wien-711", "AFTER:24.139", ["wienber-63-1871-p711-not-yet.jpg"],
  f"""The last page of the second paper. Same item, p. 711, leaf 32: "Da jedoch der Beweis, dass die im gegenwärtigen Abschnitte gemachte Hypothese bei warmen Körpern erfüllt, ja dass sie überhaupt erfüllbar ist, noch nicht geliefert ist, so habe ich in jener Abhandlung den weitläufigeren, aber von jeder Hypothese unabhängigen Weg eingeschlagen" (translation by this book: "Since the proof that the hypothesis made in the present section is fulfilled for warm bodies, indeed that it can be fulfilled at all, has not yet been given, I took in that paper the longer way, which is independent of every hypothesis"). Boltzmann, 1871, same rights reading as [[img-wien-679]]. Caveat: the banner of the Academy (see [[img-wien-679]]); the sentence of the page is the one that says the proof is "noch nicht geliefert"."""),
 ("img-clausius", "BEFORE:### Work@24.4", ["clausius-portrait-eth-c1886.jpg"],
  """Rudolf Clausius. A carte de visite with the studio mark "J. SCHAFGANS, BONN a/Rh., MALER u. PHOTOGRAPH"; Wikimedia Commons file "ETH-BIB-Clausius, Rudolf Immanuel (1822-1888)-Portrait-Portr 16191-017-AL-FL.tif" (ETH-Bibliothek), the same copy as in chapter 20; photographer Johannes Schafgans, date "circa 1886" by the ETH record (the Commons page reads "Public domain"; the basis is the Commons tag from ETH-Bibliothek, and the photographer's death date was not read). Caveats: the card carries no date and no printed name of the sitter, and the identity and the date come from the ETH record; the picture is of about 1886, about 15 years after the exchange of 1871 that this section reads."""),
 ("img-annalen-211", "AFTER:24.182", ["annalen-143-1871-p211-priority-head.jpg"],
  f"""The claim. L. Boltzmann, "Zur Priorität der Auffindung der Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und dem Principe der kleinsten Wirkung" (translation by this book: "On the priority of the finding of the relation between the second law of the mechanical theory of heat and the principle of least action"), <em>Annalen der Physik und Chemie</em> 143 (1871), p. 211, from the item {A("sim_annalen-der-physik_1871_143_6")}, leaf 50; the first sentence names "Hr. Clausius" and his paper of 7 November 1870. Boltzmann (died 1906); print of 1871 (the item has no licence field; public domain by age: rules A and B). Caveat: cropped with Pillow from the double-page scan (the removed parts are the neighbouring page at the left edge and the dark edges); the printed text is complete."""),
 ("img-annalen-265", "AFTER:24.183", ["annalen-144-1871-p265-clausius-head.jpg"],
  f"""The answer. R. Clausius, "Bemerkungen zu der Prioritätsreclamation des Hrn. Boltzmann" (translation by this book: "Remarks on the claim of priority of Mr. Boltzmann"), <em>Annalen der Physik und Chemie</em> 144 (1871), p. 265, from the item {A("sim_annalen-der-physik_1871_144_10")}, leaf 104: the first sentence refers to p. 211 of the sixth issue, and the paragraph that follows grants the priority in the points where the two papers agree. Clausius (died 1888); print of 1871 (the item has no licence field; public domain by age: rules A and B). Caveat: cropped with Pillow (the neighbouring page at the left edge and the dark edges removed); the printed text is complete."""),
 ("img-annalen-271", "AFTER:24.185", ["annalen-144-1871-p271-boltzmann-letter.jpg"],
  f"""The fragment of the letter. Same item as [[img-annalen-265]], p. 271, leaf 110: "Hierüber schreibt er mir: »Das Glied μ(V̄ − V₁) fehlt meinen Gleichungen allerdings ...«" (translation by this book: "About this he writes to me: 'The term μ(V̄ − V₁) is indeed missing from my equations ...'"). The passage in quotation marks is Boltzmann's; the paragraph is by Clausius. Print of 1871 (Boltzmann died 1906, Clausius 1888; same rights reading as [[img-annalen-265]]). Caveat: cropped with Pillow (the neighbouring page and the dark edges removed); the printed text is complete."""),
 ("draw-threelevels", "AFTER:24.305", ["f24-threelevels-24305.png"],
  """The three-level case, drawn by this book from the numbers of (24.305). Above: the numbers f<sub>1</sub>, f<sub>2</sub>, f<sub>3</sub> of the three energies 1, 2, 3 against the time, from the start (0.7, 0.05, 0.25) with K = 1, by the fourth-order Runge-Kutta method with step size 0.01 and 4000 steps; the end is (0.58469, 0.28062, 0.13469). Below: E<sub>3</sub> = Σ f log f along the same run, which falls from -0.74603 to -0.94041 and never rises. Axes: time in arbitrary units (K = 1 fixes the rate), f in arbitrary units of number (the sum f<sub>1</sub>+f<sub>2</sub>+f<sub>3</sub> is kept at 1), E<sub>3</sub> in the same arbitrary units."""),
 ("draw-device", "AFTER:24.367", ["f24-device-error-24367.png"],
  """The device of discrete energies, drawn by this book from the numbers of (24.367). The error |E<sub>1</sub>(ε) - E<sub>1</sub>(0)| of the sum E<sub>1</sub> against its limit -1.710490 (C = 1.7, h = 0.9) for ε = 0.4, 0.2, 0.1, 0.05 and 0.025: 0.0409, 0.0157, 0.0057, 0.0021 and 0.0007. Both axes are logarithmic. The dashed line has the slope 3/2 (error proportional to ε<sup>3/2</sup>) and is drawn through the last point only for comparison; (24.381) gives the ratios of successive errors, 2.61, 2.73, 2.78 and 2.81, against 2<sup>3/2</sup> = 2.83. Axes: ε in arbitrary units of energy, the error in the same arbitrary units as E<sub>1</sub>."""),
 ("img-stefan", "AFTER:24.368", ["stefan-1893-commons.jpg"],
  """Josef Stefan, whom the print names on p. 309. A close photographic copy of an engraved portrait, "originally published in Almanach der Wiener Academie in 1893" (credit of the Digital Library of Slovenia); Wikimedia Commons file "Jožef Stefan.jpg" (API read 2026-12-19: licence short name "Public domain", Copyrighted False; tags PD-1923 and PD-Austria; public domain by the date of the print), the same copy as in chapter 23. Caveat: the maker is unknown, and the plate of the Almanach itself was not found on archive.org. A second, cleaner copy of the same engraving (engraver K. Schönbauer, Smithsonian Libraries record, which asks for personal, research and study use) shows the same sitter and is not used."""),
 ("img-maxwell", "BEFORE:### Work@24.8", ["maxwell-frontispiece-life-1882.jpg"],
  f"""James Clerk Maxwell, as the frontispiece of the book of 1882 that prints his letters: a steel engraving, "Engraved by G. J. Stodart from a Photograph by Fergus of Greenock"; the same file as in chapter 22; from the item {A("lifeofjamesclerk00campuoft")}, leaf 10. Print of 1882 (status NOT_IN_COPYRIGHT; public domain by the date of the print, before 1900). Caveats: the identity rests on the engraved name and on the plate list (p. xv); the death years of the engraver and of the photographer were not found, and the date of the photograph is not printed."""),
 ("img-knott-p114", "AFTER:24.422", ["knott-1911-p114-unable-to-understand.jpg"],
  f"""The letter of August 1873, as Knott prints it. C. G. Knott, <em>Life and Scientific Work of Peter Guthrie Tait</em> (1911), p. 114, leaf 135, same item as [[img-knott-1911]]: paragraph (5) of Maxwell's letter, "By the study of Boltzmann I have been unable to understand him. He could not understand me on account of my shortness, and his length was and is an equal stumbling-block to me.", and Knott's words "as early as August 1873". Maxwell (died 1879), Knott (died 1922); print of 1911 (type R; same rights reading as [[img-knott-1911]]). Caveat: Knott dates the letter only as "as early as August 1873"; the letter of "Dec. 1, 1873", printed next on the same page, is not the source of this sentence."""),
 ("img-nature-8-p438", "AFTER:24.423", ["nature-8-1873-p438-claim.jpg"],
  f"""The sentence of 25 September 1873. <em>Nature</em> 8, p. 438, headed "Sept. 25, 1873", from the item {A("paper-doi-10_1038_008437a0")}, leaf 1: "The proof of this dynamical theorem, in which I claim the priority, has recently been greatly developed and improved by Dr. Ludwig Boltzmann." Maxwell (died 1879); issue of 25 September 1873 (Public Domain Mark 1.0 on the item; public domain by age: the maker died before 1956 and the print is before 1900). Caveat: the scan carries the line "(c) 1873 Nature Publishing Group" at the foot of the page; the page is not cropped."""),
]

assert len(FIGS) == 23 and len({f[0] for f in FIGS}) == 23


def num(fid):
    return 1 + [f[0] for f in FIGS].index(fid)


def block(fid, files, cap, n):
    cap = re.sub(r"\[\[([a-z0-9-]+)\]\]", lambda m: f"Fig. 24.{num(m.group(1))}", cap)
    assert "\n" not in cap and "$" not in cap and "[[" not in cap
    from PIL import Image
    if files[0].endswith(".png"):
        f = files[0]
        w, h = Image.open(FIG / f).size
        tag = f'<img alt="{DRAWN[f]}" src="fig/{f}">'   # alt first: xref_check counts the images of ch24/img by the pattern <img src=
        return f'<figure id="{fid}" class="fig drawn">\n{tag}\n<figcaption><strong>Fig. 24.{n}.</strong> {cap}</figcaption>\n</figure>\n'
    tags = ""
    for f in files:
        w, h = Image.open(IMG / f).size
        tags += f'<img src="img/{f}" alt="{ALT[f]}" style="flex:{w / h:.3f}">'
    return f'<figure id="{fid}" class="fig gallery">\n{tags}\n<figcaption><strong>Fig. 24.{n}.</strong> {cap}</figcaption>\n</figure>\n'


# ----------------------------------------------------------------------------------------------- the three drawn figures
def draw():
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from math import comb
    FIG.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.grid": True, "grid.alpha": 0.3, "figure.dpi": 150, "savefig.dpi": 150,
                         "axes.spines.top": False, "axes.spines.right": False})
    SAVE = dict(dpi=150, metadata={"Software": None}, bbox_inches="tight")

    # (a) the three energies 1, 2, 3 (formulas of code/ch24/ep246_threelevels.py: n = K(f1 f3 - f2^2), df = (-n, 2n, -n), E3 = sum f log f; RK4)
    def rhs(v):
        n_ = v[0] * v[2] - v[1] ** 2
        return [-n_, 2 * n_, -n_]

    def rk4(v, h):
        k1 = rhs(v); k2 = rhs([p + h / 2 * q for p, q in zip(v, k1)]); k3 = rhs([p + h / 2 * q for p, q in zip(v, k2)]); k4 = rhs([p + h * q for p, q in zip(v, k3)])
        return [p + h / 6 * (q1 + 2 * q2 + 2 * q3 + q4) for p, q1, q2, q3, q4 in zip(v, k1, k2, k3, k4)]
    v = [0.7, 0.05, 0.25]
    traj = [v]; Es = [sum(p * math.log(p) for p in v)]
    for _ in range(4000):
        v = rk4(v, 0.01); traj.append(v); Es.append(sum(p * math.log(p) for p in v))
    traj = np.array(traj); Es = np.array(Es); t = 0.01 * np.arange(len(Es))
    assert abs(Es[0] - (-0.74603)) < 1e-4 and abs(Es[4000 - 1] - (-0.94041)) < 1e-4 and abs(Es[-1] - (-0.94041)) < 1e-4
    assert all(q <= p + 1e-12 for p, q in zip(Es, Es[1:]))
    assert [round(x, 5) for x in traj[-1]] == [0.58469, 0.28062, 0.13469], traj[-1]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.2, 6.4), sharex=True, gridspec_kw={"height_ratios": [3, 2]})
    for k, c in enumerate(("#1f77b4", "#d95f02", "#2a9d3f")):
        a1.plot(t, traj[:, k], color=c, lw=2, label=f"$f_{k + 1}$ (energy {k + 1})")
    a1.set_ylabel("number $f_k$ (arbitrary units)"); a1.set_ylim(0, 1.0); a1.legend(loc="upper right")
    a1.set_title("Three energies 1, 2, 3 with one collision type: $f_1,f_2,f_3$ and $E_3$ against time\n(start (0.7, 0.05, 0.25), $K=1$, RK4, step 0.01, 4000 steps)", fontsize=11)
    a2.plot(t, Es, color="#222222", lw=2)
    a2.annotate("start: $E_3=-0.74603$", (0, Es[0]), xytext=(3, Es[0] - 0.01), fontsize=10)
    a2.annotate("end: $E_3=-0.94041$", (t[-1], Es[-1]), xytext=(t[-1] * 0.55, Es[-1] + 0.03), fontsize=10)
    a2.set_ylabel("$E_3=\\sum f\\,\\log f$ (arbitrary units)"); a2.set_xlabel("time $t$ (arbitrary units; $K=1$)")
    fig.tight_layout(); fig.savefig(FIG / "f24-threelevels-24305.png", **SAVE); plt.close(fig)

    # (b) the marginal on the energy shell (formulas of code/ch24/ep242_shell.py), kappa = 1
    form = lambda n, k, kap=1.0: (n - 1) * (n * kap - k) ** (n - 2) / (n * kap) ** (n - 1)
    cnt = lambda total, parts: comb(total + parts - 1, parts - 1)
    dens = lambda n, p, j, kap=1.0: cnt(p - j, n - 1) / cnt(p, n) / (n * kap / p)
    assert abs(dens(3, 600, 200) - 0.44334) < 5e-6 and abs(form(3, 1.0) - 4 / 9) < 1e-12
    k = np.linspace(0, 4, 801)
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    for n, c in ((2, "#1f77b4"), (3, "#d95f02"), (4, "#2a9d3f"), (10, "#7b3fa0")):
        y = np.where(k < n, form(n, np.minimum(k, n)), 0.0)
        ax.plot(k, y, color=c, lw=2, label=f"$n={n}$")
    ax.plot(k, np.exp(-k), "k--", lw=1.6, label="limit $e^{-k}$")
    js = np.arange(0, 601, 10)
    ax.plot(3 * js / 600, [dens(3, 600, int(j)) for j in js], "o", color="#d95f02", mfc="white", mec="black", mew=0.8, ms=4, label="count, $n=3$, $p=600$")
    ax.set_xlim(0, 4); ax.set_ylim(0, 1.05)
    ax.set_xlabel("vis viva $k$ of one point (units of $\\kappa$; arbitrary)")
    ax.set_ylabel("density (units of $1/\\kappa$; arbitrary)")
    ax.set_title("Density of the vis viva of one point on the energy shell, $\\kappa=1$", fontsize=11)
    ax.legend(loc="upper right")
    fig.tight_layout(); fig.savefig(FIG / "f24-shell-marginal-2474.png", **SAVE); plt.close(fig)

    # (c) the device of discrete energies (formulas of code/ch24/ep247_device.py section 7)
    C, h = 1.7, 0.9
    a_ex = 0.5 * math.sqrt(math.pi / h ** 3) * C
    b_ex = 3 * a_ex / (2 * h)
    limit = a_ex * math.log(C) - b_ex * h
    assert abs(limit - (-1.710490)) < 5e-7
    eps_l = (0.4, 0.2, 0.1, 0.05, 0.025); errs = []
    for eps in eps_l:
        P_ = int(40 / (h * eps)); S = 0.0
        for kk in range(1, P_ + 1):
            uk = eps ** 1.5 * C * math.exp(-h * kk * eps)
            S += math.sqrt(kk) * uk * math.log(uk / eps ** 1.5)
        errs.append(abs(S - limit))
    assert [round(e, 4) for e in errs] == [0.0409, 0.0157, 0.0057, 0.0021, 0.0007], errs
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.loglog(eps_l, errs, "o-", color="#1f77b4", lw=2, ms=7, label="error of $E_1$ against the limit")
    ref = [errs[-1] * (e / eps_l[-1]) ** 1.5 for e in eps_l]
    ax.loglog(eps_l, ref, "k--", lw=1.4, label="slope 3/2 (drawn through the last point)")
    for e, r in zip(eps_l, errs):
        ax.annotate(f"{r:.4f}", (e, r), xytext=(8, -16), textcoords="offset points", fontsize=10)
    ax.set_xlabel("$\\varepsilon$ (energy step; arbitrary units)")
    ax.set_ylabel("$|E_1(\\varepsilon)-E_1(0)|$ (arbitrary units)")
    ax.set_title("Device of discrete energies: the error of $E_1$ ($C=1.7$, $h=0.9$, limit $-1.710490$)", fontsize=11)
    ax.set_xlim(0.02, 0.55); ax.set_ylim(5e-4, 6e-2); ax.grid(True, which="both", alpha=0.25); ax.legend(loc="upper left")
    fig.tight_layout(); fig.savefig(FIG / "f24-device-error-24367.png", **SAVE); plt.close(fig)
    return [round(e, 4) for e in errs]


def main():
    errs = draw()
    text = P.read_bytes().decode("utf-8")
    lines = text.split("\n")
    onfolder = sorted(p.name for p in IMG.glob("*.jpg"))
    names = [f for _, _, fs, _ in FIGS for f in fs if f.endswith(".jpg")]
    assert sorted(names) == onfolder and len(names) == len(set(names)) == 21, ("each image once", sorted(set(names) ^ set(onfolder)))
    drawn = [f for _, _, fs, _ in FIGS for f in fs if f.endswith(".png")]
    assert sorted(drawn) == sorted(DRAWN) and sorted(p.name for p in FIG.glob("*.png")) == sorted(DRAWN)
    ins = []
    for n, (fid, anchor, files, cap) in enumerate(FIGS, 1):
        if f'<figure id="{fid}"' in text:
            continue
        kind, what = anchor.split(":", 1)
        if kind == "BEFORE":
            h, sec = what.split("@")
            sec_at = next(i for i, l in enumerate(lines) if l.startswith(f"## {sec} "))
            at = next(i for i in range(sec_at, len(lines)) if lines[i] == h)
        else:
            a = next(i for i, l in enumerate(lines) if l.startswith(f"**({what})"))
            at = next(i for i in range(a + 1, len(lines)) if re.match(r"\*\*\(24\.|#{1,4} |<figure|\[\^", lines[i]))
        ins.append((at, n, block(fid, files, cap, n)))
    for at, n, b in sorted(ins, reverse=True):
        lines[at:at] = b.rstrip("\n").split("\n") + [""]
    new = "\n".join(lines)
    # the text without the figure blocks is the text before, byte for byte
    strip = lambda s: re.sub(r'<figure id="[a-z0-9-]+" class="fig [a-z]+">.*?</figure>\n\n', "", s, flags=re.S)
    assert strip(new) == strip(text), "a word of the text changed"
    P.write_bytes(new.encode("utf-8"))
    # the figures stand in the order of the text, each once
    ids = re.findall(r'<figure id="([a-z0-9-]+)"', new)
    assert ids == [f[0] for f in FIGS], ("figures out of order or missing", ids)
    nums = [int(x) for x in re.findall(r"<figcaption><strong>Fig\. 24\.(\d+)\.</strong>", new)]
    assert nums == list(range(1, 24)), nums
    srcs = re.findall(r'<img [^>]*?src="(?:img|fig)/([^"]+)"', new)
    imgs = [s for s in srcs if s.endswith(".jpg")]
    assert sorted(imgs) == onfolder and len(imgs) == len(set(imgs)) == 21, "every file of ch24/img appears exactly once"
    assert sorted(s for s in srcs if s.endswith(".png")) == sorted(DRAWN)
    print(f"{len(ins)} figure blocks inserted; {len(FIGS)} in all: {len(imgs)} image files of ch24/img in {len(FIGS) - len(drawn)} blocks, {len(drawn)} drawn figures")
    print(f"every file of ch24/img appears exactly once: {len(imgs)} of {len(onfolder)}; errors of (c): {errs}")
    print("PASS")


if __name__ == "__main__":
    main()
