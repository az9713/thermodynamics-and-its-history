r"""Insert the figures of chapter 1 into ch01/chapter01.md, each after a fixed anchor line (adapted from code/ch17/add_figures.py).
Usage: python code/ch01/add_figures.py   (idempotent: a figure whose id is in the file is skipped; numbers are reset each run)
Each entry: (id, text at the start of the line after which the block goes, lead sentence, file(s), alt(s), caption).
Drawn figures come from code/ch01/figures.py. Photographs and scans come from ch01/img/MANIFEST.md; each caption keeps the
caveat of its manifest entry (identification by one record, wrong Commons credit, stitched scan, date of the picture).
No image is presented as the face of Robert Hooke: none exists (list Not found, item 47).
"""
import pathlib, re
from PIL import Image
P = pathlib.Path(__file__).resolve().parents[2] / "ch01" / "chapter01.md"
C = "https://commons.wikimedia.org/wiki/File:"
IA = "https://archive.org/details/"
EEB = IA + "bim_early-english-books-1641-1700_"
FIGS = [
 ("fig-timeline", "The chapter follows one object in all these documents",
  "Fig. 1.{n} shows the dated events of the chapter in time order.",
  "img/fig-timeline.svg", "Timeline from 1654 to 1681 with 21 dated events of Boyle, Hooke, Power, Linus, Mariotte and Papin",
  "**Fig. 1.{n}.** The events of the chapter, 1654 to 1681. A dot is an event with a day; a bar is an event known only by its year or month. Each date is from the section named in brackets; the order of Mariotte's essay and the meeting of 22 May 1679 inside 1679 is not known (list Not found, item 35). Drawn by this book from the dates of the sections named."),
 ("fig-boyle", "The first document of the chapter is a letter that became a book.",
  "Fig. 1.{n} shows Robert Boyle in two pictures, and a painting identified as his father.",
  ["img/boyle-kerseboom.jpg", "img/boyle-vertue-1739.jpg", "img/cork-1630.jpg"],
  ["Robert Boyle, seated, in a dark gown, one hand on an open book", "Robert Boyle in an oval frame, engraving, with a globe and a glass vessel below", "Richard Boyle, 1st Earl of Cork, in a lace ruff, with a shield of arms"],
  "**Fig. 1.{n}.** Left: Robert Boyle, in a portrait by Johann Kerseboom of about 1689; the Royal Society holds the painting, and the name is painted on the canvas ([Wikimedia Commons](" + C + "Johann_Kerseboom_(d.1708)_-_Robert_Boyle_(1627%E2%80%931691)_-_RS.9546_-_Royal_Society.jpg), public domain). Centre: Boyle in an engraving by George Vertue of 1739, after Kerseboom. The sheet reads \"Geo. Vertue del. & Sculp. 1739\"; the Commons file credits it to Jacobus Houbraken, and this caption follows the sheet ([Wikimedia Commons](" + C + "Jacobus_Houbraken_Robert_Boyle.jpg), public domain). Right: Richard Boyle, 1st Earl of Cork, Boyle's father, in a painting that Commons dates 1630; National Gallery of Ireland. The identification rests on one record only, the Commons title and the gallery's link ([Wikimedia Commons](" + C + "Richard_Boyle,_1st_Earl_of_Cork_.PNG); painting public domain by age; credit: National Gallery of Ireland)."),
 ("fig-boyle-places", "**Boyle before Oxford.**",
  "Fig. 1.{n} shows three places of Boyle's early life in views of the 17th and 18th centuries.",
  ["img/lismore-wheatley-1783.jpg", "img/eton-loggan-1690.jpg", "img/geneva-zeiller-1654.jpg"],
  ["A ruined castle on a rock above a river, with a stone bridge", "Bird's-eye view of Eton College with its chapel", "View of Geneva from the south, with the lake and the walls"],
  "**Fig. 1.{n}.** Left: Lismore Castle in Ireland, seen from the river in a drawing by Francis Wheatley of 1783, 156 years after Boyle's birth there; the place is named by the museum record only ([Wikimedia Commons](" + C + "Francis_Wheatley_-_Lismore_Castle,_Ireland_-_Google_Art_Project.jpg), public domain). Centre: Eton College in David Loggan's view of 1690, the right-hand page of a two-page view, so the left edge is cut ([Wikimedia Commons](" + C + "Eton_College_by_Loggan_1690_-_R_-_slpl_ste02048_merge.jpeg), public domain). Right: Geneva in a view printed in 1654 ([Wikimedia Commons](" + C + "Topographia_Helvetiae,_Rhaetiae_et_Valesiae_1654_(1127074).jpg), public domain)."),
 ("fig-boyle-brothers", "Boyle was seventeen in the middle of 1644.",
  "Fig. 1.{n} shows two men of the Boyle family; the caption states how far each is identified.",
  ["img/boyle-brother-orrery.jpg", "img/boyle-brother-cork-2nd-earl.jpg"],
  ["Roger Boyle, Lord Broghill, in armour, sepia print", "Richard Boyle, later 2nd Earl of Cork, head and shoulders, with a lace collar"],
  "**Fig. 1.{n}.** Left: Roger Boyle, Lord Broghill, later 1st Earl of Orrery; a photogravure of 1903 after a painting lettered 1660. The print is lettered \"younger son of the 1st Earl of Cork\", and so he was a brother of Robert Boyle ([Wikimedia Commons](" + C + "Roger_Boyle,_1st_Earl_of_Orrery_1571466001.jpg), public domain; British Museum 1912,0323.3). Right: Richard Boyle, later 2nd Earl of Cork, in a portrait after Van Dyck, National Portrait Gallery, London, no. 893. The identification rests on one record only (the Commons title and the gallery number), and the record of this chapter does not state his relation to Robert Boyle ([Wikimedia Commons](" + C + "Richard_Boyle,_1st_Earl_of_Burlington_and_2nd_Earl_of_Cork_by_Sir_Anthony_Van_Dyck.jpg), public domain)."),
 ("fig-univ-college", "**Stalbridge, Ireland and Oxford.**",
  "Fig. 1.{n} shows University College, Oxford, in David Loggan's view of 1675.",
  ["img/univ-college-loggan-1675.jpg"], ["Bird's-eye view of University College, Oxford, with its quadrangle and gardens"],
  "**Fig. 1.{n}.** University College, Oxford, in David Loggan's view of 1675 (*Oxonia Illustrata*). Boyle lodged with Mr Crosse on the High Street from 1654; this print does not show that house, and no period view of it was found. The plate runs over two pages of the book; this book joined the two scans, and a seam shows near the banner ([Internet Archive](" + IA + "gri_33125008536811), leaves 63 and 64, not in copyright)."),
 ("fig-pump", "[historical claim] The event: Boyle set two men to contrive a pump",
  "Fig. 1.{n} shows the book of 1660 and two plates of the pump.",
  ["img/boyle-1660-title.jpg", "img/boyle-1660-airpump-plate.jpg", "img/boyle-airpump-1669-loc.jpg"],
  ["Title page of New Experiments Physico-Mechanicall, Oxford, 1660", "Engraved plate of Boyle's air pump: a glass globe on a stand, with loose parts", "Engraved plate of a second air pump, with a small animal in a glass vessel"],
  "**Fig. 1.{n}.** Left: the title page of Boyle's *New Experiments Physico-Mechanicall*, Oxford, 1660 ([Internet Archive](" + IA + "chepfl-lipr-AXA74), leaf 9). Centre: the plate of the pump in the same copy: the glass globe on its stand, with the loose parts (leaf 39; the scan has a dark edge). Right: a plate of a second pump with a small animal in the vessel, headed \"The I. Plate\"; the date 1669 and the name of Boyle are from the Library of Congress record only, and the plate does not name its book ([Wikimedia Commons](" + C + "Air_pump_and_glass_receptacle_demonstrating_that_a_small_animal_will_die_in_a_vacuum_LCCN2006690483.tif), public domain)."),
 ("fig-power-book", "Boyle's book of 1660 (§1.1) was read by Henry Power.",
  "Fig. 1.{n} shows Power's book and the hill of his trials.",
  ["img/power-1664-title.jpg", "img/pendle-hill.jpg"],
  ["Title page of Power's Experimental Philosophy, London, 1664", "Pendle Hill, a long flat-topped hill, behind fields"],
  "**Fig. 1.{n}.** Left: the title page of Henry Power's *Experimental Philosophy, in Three Books*, London, 1664 ([Internet Archive](" + IA + "b30331171_0002), leaf 11, Wellcome Library scan). Right: Pendle Hill in Lancashire, in a photograph of 2015 by Immanuel Giel ([Wikimedia Commons](" + C + "Pendle_Hill.jpg), CC0); the name is from the Commons record only. No portrait of Power was found."),
 ("fig-towneley", "**Towneley.** Richard Towneley was born in 1629",
  "Fig. 1.{n} shows a wall of Towneley Hall and Towneley's bookplate.",
  ["img/towneley-hall.jpg", "img/towneley-bookplate.jpg"],
  ["A stone wall of a large house with several windows", "A printed bookplate with a helmet, a crest and a shield"],
  "**Fig. 1.{n}.** Left: a wall of Towneley Hall, near Burnley, in a photograph of 2010 by Tony Grist; it shows part of one wall, not the building, and the name is from the Commons record only ([Wikimedia Commons](" + C + "Towneley_Hall,_Burnley.jpg), public domain). Right: the bookplate of Richard Towneley of Towneley, printed with the year 1702 and his age, 73; it is not a portrait, and no portrait of him was found ([Wikimedia Commons](" + C + "Kepler_1625_6_Richard_Towneley_bookplate.jpg), public domain)."),
 ("fig-linus", "His treatise came from a London press in 1661:",
  "Fig. 1.{n} shows Linus's book and Liège, where he taught.",
  ["img/linus-1661-title.jpg", "img/liege-blaeu-1649.jpg", "img/liege-english-jesuit-college.jpg"],
  ["Title page of Linus's Tractatus de Corporum Inseparabilitate, London, 1661", "Bird's-eye plan of Liège with the river Meuse", "Plan and elevation of the English Jesuit college and garden at Liège"],
  "**Fig. 1.{n}.** Left: the title page of the *Tractatus de Corporum Inseparabilitate* of Franciscus Linus, London, 1661, from a microfilm; the scan is dark and one line is partly lost ([Internet Archive](" + EEB + "tractatus-de-corporum-in_hall-francis_1661), leaf 0). Centre: Liège in the plan of Blaeu, engraved 1627 and published 1649 ([Wikimedia Commons](" + C + "Liege-Blaeu-00.jpg), public domain). Right: the college of the English Jesuits at Liège, in an engraving of 1740 by Remacle Le Loup, 65 years after Linus's death; the record does not show that Linus lived in this building ([Wikimedia Commons](" + C + "Jesuite-anglais-Lg.jpg), public domain). No portrait of Linus was found."),
 ("fig-apparatus", "and under the strict reading of (F3), $p = h$.",
  "Fig. 1.{n} draws the two tubes of the dispute side by side.",
  "img/fig-apparatus.svg", "Two schematic tubes: Torricelli's tube with a cord above the mercury, and Boyle's J-tube with shut-in air",
  "**Fig. 1.{n}.** Left: Torricelli's tube in Linus's account. The cord, (F2), pulls on the top of the hanging column, and $h = q + \\varphi$; under the strict reading $q = 0$, $h = \\varphi$. Right: Boyle's J-tube. No column hangs, so no cord acts, and the shut-in air carries $p = q + h \\ge h$, (1.35). A schematic by this book, not to scale."),
 ("fig-defence", "Linus had examined the experiments of Boyle's book of 1660",
  "Fig. 1.{n} shows the book in which Boyle printed his two tables.",
  ["img/boyle-defence-1662-title.jpg"], ["Title page of Boyle's Defence of the Doctrine touching the Spring and Weight of the Air, 1662"],
  "**Fig. 1.{n}.** The title page of Boyle's *A Defence of the Doctrine touching the Spring and Weight Of the Air*, against Franciscus Linus, London, 1662; a microfilm copy with dark edges ([Internet Archive](" + EEB + "a-defence-of-the-doctrin_boyle-robert_1662), leaf 0)."),
 ("fig-boyle-condensation", "For the condensation table, (1.46) with $V_0 = 12$ in gives",
  "Fig. 1.{n} draws the table of p. 60 and the residuals with their bounds.",
  "img/fig-boyle-condensation.svg", "Two plots: pressure against one over volume on a straight line; 25 residuals inside their error bars",
  "**Fig. 1.{n}.** Boyle's condensation table, *Defence*, p. 60, (1.43). Left: the printed D against $1/V$, with the line $\\hat p = p_0V_0/V$. Right: the residual $r = p - \\hat p$ of each row with its bound (1.46) ($\\delta h = \\delta V = \\delta V_0 = \\tfrac18$ in, $\\delta p_0 = \\tfrac1{32}$ in); all 25 residuals lie inside, and the largest $|r|/b$ is 0.433, at AA = 34. Pink: the three rows with a fault, (1.44). Drawn by this book."),
 ("fig-boyle-rarefaction", "**(1.53)** The residual lies outside its bound at A = 28",
  "Fig. 1.{n} draws the table of p. 64 in the same way.",
  "img/fig-boyle-rarefaction.svg", "Two plots: pressure against one over volume for the rarefaction table; residuals with error bars, two outside",
  "**Fig. 1.{n}.** Boyle's rarefaction table, *Defence*, p. 64, (1.51): the 17 rows with a printed D ($p_0 = 29\\tfrac34$ in, $V_0 = 1$ in). Right: residuals with the bound (1.46) ($\\delta = \\tfrac1{16}$ in, $\\delta p_0 = \\tfrac18$ in). Pink: A = 28 and A = 32, outside the bound, (1.53). Grey: A = 16, where B is not resolved and the printed D = 2 is used. Drawn by this book."),
 ("fig-brouncker", "William Brouncker enters the chapter here.",
  "Fig. 1.{n} shows Brouncker and the Society of which he was the first president.",
  ["img/brouncker-lely-1674.jpg", "img/sprat-frontispiece-1667.jpg"],
  ["William, Viscount Brouncker, seated, one hand on a large sheet of paper", "Engraved frontispiece: a bust of Charles II between two seated men, with instruments"],
  "**Fig. 1.{n}.** Left: William, Viscount Brouncker, the first president of the Royal Society; the painted inscription names him. Commons credits the painting to Peter Lely and dates it 1674 ([Wikimedia Commons](" + C + "Peter_Lely_(1618-1680)_-_William_Brouncker_(1620%E2%80%931684),_2nd_Viscount_Brouncker_of_Lyons_-_RS.9721_-_Royal_Society.jpg), public domain). Right: the frontispiece of Thomas Sprat's *History of the Royal Society*, engraved by Wenceslaus Hollar in 1667 after John Evelyn: the bust of Charles II, a man labelled \"Societati Praeses\" (president of the Society) at left, and Francis Bacon, labelled \"Artium Instaurator\", at right. The label does not name the president; one caption names him as Brouncker ([Wikimedia Commons](" + C + "The_Royal_Society,_frontispiece_to_Thomas_Sprat,_%22The_History_of_the_Royal_Society_of_London.%22_MET_DP823157.jpg), CC0)."),
 ("fig-micrographia", "In 1665 Hooke's *Micrographia* came out in London",
  "Fig. 1.{n} shows Hooke's book. No portrait of Hooke exists, so the chapter shows his pages.",
  ["img/hooke-micrographia-title-1665.jpg", "img/hooke-micrographia-cork.jpg", "img/hooke-micrographia-flea.jpg", "img/hooke-micrographia-louse.jpg"],
  ["Title page of Micrographia, London, 1665", "Plate of two cuts of cork with rows of small cells", "Large engraving of a flea, side view", "Engraving of a louse holding a hair"],
  "**Fig. 1.{n}.** Hooke's *Micrographia*, London, 1665. From left: the title page, with the arms of the Royal Society ([Wikimedia Commons](" + C + "Micrographia_title_page.gif), public domain); Scheme XI, cork cells and a twig of the sensitive plant ([Wikimedia Commons](" + C + "Cork_Micrographia_Hooke.png)); the flea, Scheme XXXIV by the Commons description only, as the number is not on this copy, which is toned brown ([Wikimedia Commons](" + C + "HookeFlea01.jpg)); the louse holding a hair, Scheme XXXV ([Wikimedia Commons](" + C + "Louse_diagram,_Micrographia,_Robert_Hooke,_1667.jpg)). All public domain."),
 ("fig-hooke-tables", "[comparison by this book] <!-- code: code/ch01/ep15_numbers.py, sections A, B --> The first line of each pair",
  "Fig. 1.{n} draws the residuals of Hooke's two tables with both bounds of (1.76).",
  "img/fig-hooke-tables.svg", "Two plots of residuals against volume ratio for Hooke's tables of p. 224 and p. 226, with error bars",
  "**Fig. 1.{n}.** Hooke's tables, *Micrographia* pp. 224 and 226, (1.71) and (1.72). Each dot is a residual $r = p - \\hat p$; the thin bar is the full bound and the thick bar the bound with $V_0$ taken as exact, (1.76). Every residual lies inside its full bound. Pink: the two rows of p. 224 outside the bound with $V_0$ exact, h = 26¾ and 27. The bar of the row h = 0 of p. 224 (30.5 in) runs off the plot. Drawn by this book."),
 ("fig-hooke-atmosphere", "The theorem says which quantity is unbounded.",
  "Fig. 1.{n} draws Hooke's slices against the continuous column.",
  "img/fig-hooke-atmosphere.svg", "Pressure fraction against height on a log scale: Hooke's 999 slices as dots and the exponential curve as a line",
  "**Fig. 1.{n}.** Hooke's model of the air (1.81) with $H_0 = 35000$ ft and $N = 1000$: the top of slice $n$ at height $Z_n$, (1.85), with the pressure $(N - n)/N$ of $p_0$. The line is the continuous column $p/p_0 = e^{-z/H_0}$, (1.84). At $n = 500$ the two differ by 17.5 ft (24277.7 against 24260.2 ft); at $n = 999$ the slices reach 261956 ft, while the column has $p_0/1000$ at 241771 ft, (1.86). Drawn by this book."),
 ("fig-fire-flame", "The record of this chapter has no document between Hooke's book of 1665",
  "Fig. 1.{n} shows the book of 1673.",
  ["img/boyle-fire-flame-1673-title.jpg"], ["Title page of Boyle's New Experiments to make the Parts of Fire and Flame Stable and Ponderable, 1673"],
  "**Fig. 1.{n}.** The title page of Boyle's *New Experiments, to make the Parts of Fire and Flame Stable and Ponderable*, London, 1673; the scan cuts the left edge of the first letters ([Internet Archive](" + IA + "boyleeffluviums/page/n206), Public Domain Mark)."),
 ("fig-academy", "The facts of Mariotte's life in the record of this chapter come from secondary sources",
  "Fig. 1.{n} shows Mariotte's essay and two pictures of the Paris Academy of Sciences. No portrait of Mariotte was found.",
  ["img/mariotte-1679-nature-de-lair-title.jpg", "img/academy-leclerc-1671.jpg", "img/academy-testelin-1667-full.jpg"],
  ["Title page of Mariotte's Second Essay, De la nature de l'air, Paris, 1679", "Engraving of Louis XIV in a hall full of instruments and skeletons", "Painting of Colbert presenting the members of the Academy to Louis XIV"],
  "**Fig. 1.{n}.** Left: the title page of Mariotte's second essay, *De la nature de l'air*, Paris, 1679 ([e-rara](https://doi.org/10.3931/e-rara-15393), Public Domain Mark). Centre: Sébastien Leclerc's engraving of 1671 of Louis XIV with the Academy of Sciences: an arranged picture, not a record of one meeting ([Wikimedia Commons](" + C + "S%C3%A9bastien_Leclerc_I,_Louis_XIV_Visiting_the_Royal_Academy_of_Sciences,_1671.jpg), CC0). Right: Henri Testelin's painting of Colbert presenting the members of the Academy to Louis XIV; the title gives 1667, and the museum record dates the painting about 1675 to 1680. Which of the men is Mariotte is not known ([Wikimedia Commons](" + C + "Colbert_Presenting_the_Members_of_the_Royal_Academy_of_Sciences_to_Louis_XIV_in_1667FXD.jpg), public domain)."),
 ("fig-mariotte", "By (1.116), the four pairs $(h, V) = (14, 8), (28, 6), (56, 4), (84, 3)$",
  "Fig. 1.{n} draws the bent tube and the four cases.",
  "img/fig-mariotte.svg", "Schematic of a bent tube with shut-in air, and a curve of V against h with four marked cases",
  "**Fig. 1.{n}.** Left: Mariotte's bent tube, a schematic by this book, not to scale. Right: the rule (1.116), $V = 336/(28 + h)$, with his four cases $(h, V) = (14, 8), (28, 6), (56, 4), (84, 3)$. The cases are computed from the rule, pp. 29 to 33; they are not readings. Drawn by this book."),
 ("fig-papin", "(\"Mons.\" is Monsieur; Birch prints the s of \"Mons.\" as a long s, given here as s.)",
  "Fig. 1.{n} shows Papin.",
  ["img/papin-engelhard-portrait.jpg"], ["Denis Papin, half length, in a wig, holding a sheet with two cylinders"],
  "**Fig. 1.{n}.** Denis Papin, in a painting by Johann Peter Engelhard; the painting carries the date 1689 and the name \"Papin\". The photograph is by Ludwig Bickell, between 1869 and 1900, Foto Marburg ([Wikimedia Commons](" + C + "Bildnis_des_Denis_Papin_fm811699c.jpg), public domain)."),
 ("fig-gresham", "From the introduction to the Council of 30 September, 131 days passed.",
  "Fig. 1.{n} shows Gresham College, where the Council of 30 September 1679 met.",
  ["img/gresham-college-vertue-1828.jpg", "img/gresham-college-vertue-1740.jpg"],
  ["Bird's-eye view of the courtyard and street front of Gresham College", "Small engraving of Gresham College from above, with a courtyard"],
  "**Fig. 1.{n}.** Gresham College, London. Left: a print of 1828 after George Vertue, lettered \"Gresham College, about 1740\" ([Wikimedia Commons](" + C + "Gresham_College,_London_a_bird%27s_eye_view,_with_two_men_at_the_entrance._Engraving,_1828,_after_G._Vertue.jpg), public domain). Right: George Vertue's view published in 1740; the name is from the Commons record only, and the file is small, 361 by 279 pixels ([Wikimedia Commons](" + C + "Gresham_College,_1740.jpg), public domain). Both show the building about 60 years after 1679."),
 ("fig-digester", "Papin's own book of 1681, *A New Digester or Engine for Softning Bones*",
  "Fig. 1.{n} shows Papin's book and its plate.",
  ["img/papin-1681-title.jpg", "img/papin-1681-digester-plate.jpg"],
  ["Title page of Papin's A New Digester or Engine for Softning Bones, 1681", "Engraved plate with six figures of the closed vessel, its lever and weight"],
  "**Fig. 1.{n}.** Left: the title page of Denis Papin's *A New Digester or Engine for Softning Bones*, London, 1681. Right: the plate of the same book: the closed cylinder, with a valve held down by a weight on a lever ([Internet Archive](" + IA + "b30330245), leaves 13 and 20, Wellcome Library scan, Public Domain Mark)."),
 ("fig-power", "The size of the bound differs between the two tubes.",
  "Fig. 1.{n} draws the five runs and the other reading of Exp. 10 with their bounds.",
  "img/fig-power.svg", "Dot chart of six residuals with error bars; one, Exp. 10 Barlow new air, lies outside",
  "**Fig. 1.{n}.** Power's runs, (1.15), with the residual $r = (p_r - h) - p_sV_0/V$ and its bound, (1.19) when the barometer is read at one place and (1.20) at two ($\\delta V = \\delta V_0 = \\tfrac12$ division, $\\delta h = 0.005$, $\\delta p = 0.05$ in). Only Exp. 10 at Barlow with new air lies outside (−0.376 against 0.296), (1.18). The hollow dot is the other reading of the same run, with the air of the hilltop (+0.223 against 0.346); the page does not decide between the two (list Not found, item 10). Drawn by this book."),
]

def block(fid, src, alt, cap):
    srcs, alts = (src, alt) if isinstance(src, list) else ([src], [alt])
    def flex(x):   # flex-grow = width/height, so the images of one row get one height
        if not x.endswith(".jpg"):
            return ""
        w, h = Image.open(P.parent / x).size
        return f' style="flex:{round(w / h, 3)}"'
    imgs = "".join(f'<img src="{x}" alt="{a}"{flex(x)}>' for x, a in zip(srcs, alts))   # one line: numbering needs it
    cap = re.sub(r"\[([^\]]+)\]\((https?://[^ ]+?\.(?:jpg|jpeg|png|tif|gif|PNG)|https?://[^ )]+)\)", r'<a href="\2">\1</a>', cap)
    cap = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", cap))
    cap = re.sub(r"`(.+?)`", r"<code>\1</code>", cap)
    cls = "fig gallery" if srcs[0].endswith(".jpg") else "fig"
    return f'<figure id="{fid}" class="{cls}">\n{imgs}\n<figcaption>{cap}</figcaption>\n</figure>'

def main():
    s = P.read_text(encoding="utf-8")
    lines = s.split("\n")
    n = 0
    for fid, anchor, lead, src, alt, cap in FIGS:
        if f'id="{fid}"' in s:
            continue
        hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(hits) == 1, (fid, len(hits))
        i = hits[0]
        lines[i + 1:i + 1] = ["", lead, "", block(fid, src, alt, cap)]
        s = "\n".join(lines); n += 1
    order = re.findall(r'<figure id="([^"]+)"', s)
    for k, fid in enumerate(order, 1):   # number by order of appearance; the lead sentence is the line 2 above the block
        s = re.sub(r'(Fig\. 1\.)(\{n\}|\d+)(?=[^\n]*\n\n<figure id="%s")' % re.escape(fid), r'\g<1>%d' % k, s)
        s = re.sub(r'(<figure id="%s"[^\n]*\n[^\n]*\n<figcaption><strong>Fig\. 1\.)(\{n\}|\d+)' % re.escape(fid), r'\g<1>%d' % k, s)
    P.write_text(s, encoding="utf-8")
    imgs = re.findall(r'<img src="img/([^"]+)"', s)
    jpgs = sorted(p.name for p in (P.parent / "img").glob("*.jpg"))
    assert "Fig. 1.{n}" not in s, "unnumbered figure"
    assert len(order) == len(set(order)) == len(FIGS), "figure ids"
    assert all((P.parent / "img" / x).exists() for x in imgs), "missing file"
    assert re.search(r"National Gallery of Ireland\)\.</figcaption>", s), "cork-1630 credit"
    nums = [int(x) for x in re.findall(r"<figcaption><strong>Fig\. 1\.(\d+)\.", s)]
    assert nums == list(range(1, len(order) + 1)), nums
    print(f"inserted {n}; figures {len(order)}; drawn {sum(x.startswith('fig-') for x in imgs)}; "
          f"photographs and scans {sum(x.endswith('.jpg') for x in imgs)} of {len(jpgs)}; unused {sorted(set(jpgs) - set(imgs))}")
    print("PASS")

if __name__ == "__main__":
    main()
