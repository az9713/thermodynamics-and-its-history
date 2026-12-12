r"""Insert the figures of chapter 2 into ch02/chapter02.md, each after a fixed anchor line (adapted from code/ch01/add_figures.py).
Usage: python -X utf8 code/ch02/add_figures.py [path]   (default path: ch02/chapter02.md; idempotent: a figure whose id is in
the file is skipped; numbers are reset each run)
Each entry: (id, text at the start of the line after which the block goes, lead sentence, file(s), alt(s), caption).
Photographs and scans come from ch02/img/MANIFEST.md (the 64 *.jpg files of ch02/img, not the doubt/ folder); each caption keeps
the caveat of its manifest entry (late or invented scene, identification by one record, licence note of the scan). A fact in a
caption that comes from the chapter, not from the picture, names its section; a manifest fact that the chapter does not state
is left out (the Royal Society's move to Crane Court, the building dates of the Observatory, Leibniz at Hanover from 1676).
Commons titles are those of the manifest or of the Commons API record read by the image collector on 2026-12-11.
Drawn figures (ids "fig-...", files img/fig-*.svg) can be added to FIGS as single entries.
"""
import pathlib, re, sys
from urllib.parse import quote
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "ch02" / "chapter02.md"
IMGDIR = ROOT / "ch02" / "img"   # images are referenced as img/NAME from ch02/
IA = "https://archive.org/details/"

def C(title):   # Commons file page from the file title
    return "https://commons.wikimedia.org/wiki/File:" + quote(title.replace(" ", "_"), safe="_,-.")

def L(text, url):
    return f"[{text}]({url})"

NORIGHTS = "the record has no rights field; public domain by age"

FIGS = [
 ("img-blois-angers", "The record of this chapter for Papin's early life rests on historians",
  "Fig. 2.{n} shows Blois and Angers, the two towns of Papin's youth in the record.",
  ["img/blois-merian-1657.jpg", "img/angers-merian-1657.jpg"],
  ["Long engraved view of Blois on the Loire, with a bridge", "Long engraved view of Angers, with a bridge over the river"],
  "**Fig. 2.{n}.** Left: Blois on the Loire, titled \"Blois\" on the print; right: \"Andegavum Angers\". Both are engraved views by Matthäus Merian of about 1657 (" + L("Wikimedia Commons", C("Blois Merian 1657.jpg")) + "; " + L("Wikimedia Commons", C("Angers Merian 1657.jpg")) + "; both public domain). Papin was baptised at Blois on 22 August 1647; the Royal Society catalogue gives Chitenay near Blois as his place of birth; Gerland writes that he entered the University of Angers in 1661 or 1662 (§2.1)."),
 ("img-huygens", "Huygens is in the record of this chapter only from 1671 to 1694",
  "Fig. 2.{n} shows Christiaan Huygens in three portraits, and his father with five children.",
  ["img/huygens-netscher-1671.jpg", "img/huygens-vaillant-1686.jpg", "img/huygens-print-1687.jpg", "img/huygens-family-hanneman-1640.jpg"],
  ["Christiaan Huygens as a young man, three-quarter length, brown coat, lace cuff on a red cushion", "Huygens, head and shoulders, long hair and a white lace cravat, chalk or pastel", "Huygens seated, hand on a book, a garden terrace behind, engraving", "Constantijn Huygens in an oval, ringed by five oval portraits of children among carved fruit"],
  "**Fig. 2.{n}.** From left: Christiaan Huygens, painted by Caspar Netscher in 1671, the year in which he left The Hague for Paris (§2.1) (" + L("Wikimedia Commons", C("Caspar Netscher - Christiaan Huygens, the astronomer, 1671.jpg")) + ", public domain); Huygens in 1686, by Bernard Vaillant, the date and maker as Commons gives them (" + L("Wikimedia Commons", C("Christiaan-huygens4.jpg")) + ", public domain); Huygens in an engraving of 1687 or 1688, Rijksmuseum RP-P-BI-7524 (" + L("Wikimedia Commons", C("Portret van Christiaan Huygens, RP-P-BI-7524.jpg")) + ", CC0); Constantijn Huygens with his five children, painted by Adriaen Hanneman in 1640, Mauritshuis, The Hague, no. 241 (" + L("Wikimedia Commons", C("Adriaen Hanneman - Portrait of Constantijn Huygens (1596-1687) and his Five Children - 241 - Mauritshuis.jpg")) + ", public domain). Christiaan is one of the five children; which face is his was not identified. The names of the sitters of all four rest on one record only, the Commons or holder title."),
 ("img-horologium", "Huygens's papers of 1673 were read in the modern edition",
  "Fig. 2.{n} shows the book that Huygens printed in Paris in the year of his engine papers.",
  ["img/huygens-1673-horologium-title.jpg"], ["Title page of Huygens's Horologium oscillatorium, Paris, 1673, with the royal arms"],
  "**Fig. 2.{n}.** The title page of Huygens's *Horologium oscillatorium*, Paris, F. Muguet, 1673, \"cum privilegio regis\", with the royal arms. Copy of the Biblioteca Alessandrina, scanned by Google; this book cut the \"Digitized by Google\" mark from the foot (" + L("Internet Archive", IA + "bub_gb_e_VXcl87u6AC") + ", leaf 4, Public Domain Mark)."),
 ("img-colbert", "First, Papin's letter of 1688 (§2.3) describes his machine",
  "Fig. 2.{n} shows Colbert, before whom the powder machine was shown (§2.1, §2.3).",
  ["img/colbert-lefebvre-1666.jpg", "img/colbert-print-1664.jpg"],
  ["Colbert standing in a black robe and lace collar, a globe on a bronze group at right", "Engraved portrait of Colbert in a laurel oval, held up by a seated armed woman, with tools and coins below"],
  "**Fig. 2.{n}.** Left: Jean-Baptiste Colbert, painted by Claude Lefebvre about 1666; the Commons record does not name the holder, and the name of the sitter rests on its credit page, histoire-image.org (" + L("Wikimedia Commons", C("Colbert-5.jpg")) + ", public domain). Right: Colbert in an engraving dated February 1664 by Commons, in a laurel oval held up by a seated armed woman, with tools, a globe and coins; Rijksmuseum RP-P-OB-70.106. The name rests on the Rijksmuseum title only; the lettering is too small to read in this file (" + L("Wikimedia Commons", C("Portret van Jean-Baptiste Colbert, RP-P-OB-70.106.jpg")) + ", CC0)."),
 ("img-observatory", "So the record shows Papin, from about 1673 to 1675, in the royal library",
  "Fig. 2.{n} shows the Paris Observatory, the building of the Académie of which period views were found.",
  ["img/paris-observatoire-perelle-1.jpg", "img/paris-observatoire-perelle-2.jpg"],
  ["Etching of the Paris Observatory from the city side, with people and a long telescope on a pole", "Etching of the Paris Observatory from the country side"],
  "**Fig. 2.{n}.** The Paris Observatory, \"Veüe de l'Observatoire du costé de Paris\" (left) and \"du costé de la campagne\" (right), etchings by Adam Perelle with Israël Silvestre; Bibliothèque nationale de France, *Recueil d'architecture*, btv1b52511027z, views 229 and 231 of 467. The BnF date, about 1650, is a placeholder; the sheets carry no date (" + L("Wikimedia Commons", C("Recueil d'architecture. Vues et perspectives de châteaux, de palais, d'églises, de fontaines et de jardins de Paris - estampe - btv1b52511027z (229 of 467).jpg")) + "; " + L("Wikimedia Commons", C("Recueil d'architecture. Vues et perspectives de châteaux, de palais, d'églises, de fontaines et de jardins de Paris - estampe - btv1b52511027z (231 of 467).jpg")) + "; public domain). Papin worked with Huygens in the royal library (§2.1), not here; no view of that library was found."),
 ("img-venice", "The record of the years 1679 to 1687 has these other items.",
  "Fig. 2.{n} shows Venice, where Gerland sends Papin in 1681.",
  ["img/venice-sandrart-1686.jpg"], ["Bird's-eye panorama of Venice, lettered VENETIA"],
  "**Fig. 2.{n}.** Venice in a bird's-eye panorama lettered \"VENETIA\" and \"I. Sandrart Excudit\", by Jakob von Sandrart; Commons dates it 1687, and its file title gives 1686 (" + L("Wikimedia Commons", C("Venetia - Sandrart Jacob Von - 1686.jpg")) + ", public domain). The Venice years of Papin rest on a historian's statements; no document of them was opened (§2.2)."),
 ("img-digester-1681", "The work of this episode is the gauge of Papin's *A New Digester",
  "Fig. 2.{n} shows Papin's book of 1681 and its plate.",
  ["img/papin-1681-title.jpg", "img/papin-1681-digester-plate.jpg"],
  ["Title page of Papin's A New Digester or Engine for Softning Bones, 1681", "Engraved plate with six figures of the closed vessel, its lever and weight"],
  "**Fig. 2.{n}.** Left: the title page of Denis Papin's *A New Digester or Engine for Softning Bones*, London, 1681. Right: the plate of the same book: the closed vessel, with a valve held down by a weight on a lever (" + L("Internet Archive", IA + "b30330245") + ", leaves 13 and 20, Wellcome Library scan, Public Domain Mark)."),
 ("img-papin-1685", "The record of this chapter for the years 1684 to 1687 has one book of Papin.",
  "Fig. 2.{n} shows a paper of Papin of the same years in the *Philosophical Transactions*; this chapter does not treat it.",
  ["img/papin-1685-pt178-tab3-plate.jpg", "img/papin-1685-pt178-p1274-full-description.jpg"],
  ["Engraved plate: a hollow rock with a pump, pipes and a wheel, and six shells", "Printed page headed A Full Description of the new Contrivance for raising Water, by Dr Papin"],
  "**Fig. 2.{n}.** Left: *Philosophical Transactions* No. 178 (1685), Tab. 3, lettered \"Philosoph. Transact. Numb. 178\" and, at the foot, \"M Burgesses sculp.\": Fig. 1 is a hollow rock, Fig. 2 a set of cylinders with pipes and a wheel (the text on p. [1276] sends the reader to \"Tab. 3. Fig. 2\"), and Figs. 3 to 8 are shells. This book turned the page image, which came sideways. Right: p. [1274], \"A Full Description, with the Use, of the new Contrivance for raising Water, propounded in the Phil. Transf. No. 173; by Dr Papin, Fellow of the R. S.\" (" + L("Internet Archive", IA + "philtrans07386997") + " item `philtrans07386997`, page images 6 and 0; public domain by age, a work of 1685; the record carries the Public Domain Mark 1.0 and the page images carry no use notice)."),
 ("img-marburg", "The payment of 23 November 1687 (Old Style), with which §2.2 closes",
  "Fig. 2.{n} shows Marburg, the town of Papin's chair.",
  ["img/marburg-merian-1646.jpg", "img/marburg-view-anonymous-17c.jpg", "img/marburg-alte-universitaet-1880s.jpg"],
  ["Engraved view of Marburg on a hill under a castle, titled MARPVRG", "Coloured bird's-eye view of a walled town on a hill, lettered MARBURG IN HESSEN", "Photograph of the river bank at Marburg: houses, a stone bridge, university buildings and the castle above"],
  "**Fig. 2.{n}.** Left: \"MARPVRG\", Merian's view of 1646 (" + L("Wikimedia Commons", C("Marburg-1646-Merian.jpg")) + ", public domain). Centre: \"MARBURG IN HESSEN\", an anonymous coloured view that Commons dates 1651 to 1700; Bildindex der Kunst und Architektur, Foto Marburg (" + L("Wikimedia Commons", C("Ansicht der Stadt Marburg.jpg")) + ", public domain). Right: Marburg on the river Lahn, in a photograph by Ludwig Bickell of 1882 to 1886; the name rests on the Commons title only, and the university building in it is of the 1870s, not the university of Papin's years (" + L("Wikimedia Commons", C("Alte Universität Marburg fm812789.jpg")) + ", public domain). The minute of 23 November 1687 sends Papin to a professorship at Marburg (§2.3), and he wrote from Marburg in 1690 (§2.4)."),
 ("img-acta-1688", "Papin describes the machine on pp. 498 to 499, with a plate",
  "Fig. 2.{n} shows the plate of the *Acta Eruditorum* for p. 498 of 1688.",
  ["img/papin-1688-acta-tab10-p498.jpg"], ["Engraved plate headed TAB. X ad A. 1688 pag. 498: two cylinders with pulleys, cords and weights"],
  "**Fig. 2.{n}.** The plate \"TAB. X ad A. 1688, pag. 498\" of the *Acta Eruditorum*, Leipzig: Figs. 1 and 2, two cylinders with pulleys, cords and weights. The left edge of the plate is cut in the scan (" + L("Internet Archive", IA + "s1id13206540") + ", leaf 529, Wellcome Library copy, Public Domain Mark)."),
 ("img-acta-1690", "In August 1690 the *Acta Eruditorum* printed a second paper of Papin",
  "Fig. 2.{n} shows the first page and the plate of Papin's paper of 1690.",
  ["img/papin-1690-acta-p410-nova-methodus.jpg", "img/papin-1690-acta-tab10-p411.jpg"],
  ["Printed page 410 headed DION. PAPINI NOVA METHODUS", "Engraved plate TAB. X ad A. 1690 pag. 411: a cylinder with a rod, a lever and a handle"],
  "**Fig. 2.{n}.** Left: p. 410 of the *Acta Eruditorum* of 1690, \"DION. PAPINI NOVA METHODUS AD Vires Motrices validissimas levi pretio comparandas\". Right: the plate \"TAB. X ad A. 1690 pag. 411\", Fig. 1: a cylinder with a rod, a lever and a handle; Fig. 4, a geometric figure, belongs to another paper (\"ad A. 1690 pag. 235 emendatur\"). The plate is on toned paper, folded into the book (" + L("Internet Archive", IA + "s1id13206560") + ", leaves 436 and 437, Wellcome Library copy, Public Domain Mark)."),
 ("img-papin", "In 1695 Papin printed at Marburg a collection of his papers",
  "Fig. 2.{n} shows the likenesses of Papin; the three portraits copy one composition of 1689.",
  ["img/papin-engelhard-portrait.jpg", "img/papin-lithograph-1689-wellcome.jpg", "img/papin-blois-engelhard-copy.jpg", "img/papin-medal-borrel-1852.jpg"],
  ["Denis Papin, half length, in a wig, holding a book open at a page with two cylinders", "Lithograph of Papin in a large wig, with a book open at the two-cylinder figure", "Papin, half length, dark coat, white cravat, book open at the two-cylinder figure", "Bronze medal with the profile of Papin, lettered DENIS PAPIN"],
  "**Fig. 2.{n}.** From left: Denis Papin in a painting by Johann Peter Engelhard, lettered \"Papin, Math. Prof. ord., Anno 1689\"; Kunstmuseum Marburg; photograph by Ludwig Bickell, Foto Marburg (" + L("Wikimedia Commons", C("Bildnis des Denis Papin fm811699c.jpg")) + ", public domain). A lithograph of the 19th century by Schenck & McFarlane, Edinburgh, lettered \"From the original Portrait in the Aula of the University of Marburg\"; Wellcome Collection V0004446 (" + L("Wikimedia Commons", C("Denis Papin. Lithograph. Wellcome V0004446.jpg")) + ", public domain). A 19th-century copy of the same composition, not the painting of 1689; Commons credits Engelhard, and the Musée du château de Blois holds it (" + L("Wikimedia Commons", C("Denis Papin (1647-1712).jpg")) + ", public domain). A bronze medal signed \"BORREL 1852\", by Valentin Maurice Borrel, Musée Carnavalet ND 416; made 139 years after the burial of 1713 (§2.7), the face is an artist's idea (" + L("Wikimedia Commons", C("Denis Papin (1647-1712), physicien, mathématicien et inventeur français, 1852, ND416.jpg")) + ", CC0)."),
 ("img-kassel", "The record joins this episode to the next by two dates only.",
  "Fig. 2.{n} shows Kassel, where Papin worked from March 1695 by Gerland's account (§2.4).",
  ["img/kassel-merian-1646.jpg", "img/kassel-view-1652.jpg", "img/kassel-plan-karlsaue-1742.jpg"],
  ["Long view of Kassel across the river Fulda, ramparts and gardens in front", "Bird's-eye view of Kassel with star-shaped ramparts and a title panel", "Coloured plan of Kassel and the garden on the Aue, with a small town view at the foot"],
  "**Fig. 2.{n}.** Left: Kassel in 1646, from Merian's *Topographia Hassiae*, as the print is lettered (" + L("Wikimedia Commons", C("Ansicht Kassel (Merian) 1646.jpg")) + ", public domain). Centre: Kassel from the air in an engraving of 1652, \"Casletum vulgo Cassel olim Castellum minorum\"; Rijksmuseum RP-P-AO-18-138A; the name rests on the Rijksmuseum title only (" + L("Wikimedia Commons", C("Gezicht op Kassel Casletum vulgo Cassel olim Castellum minorum (titel op object), RP-P-AO-18-138A.jpg")) + ", CC0). Right: a plan of Kassel and the garden on the Aue, 1742, Bibliothèque nationale de France; it shows the garden later than the years of Papin at Kassel (" + L("Wikimedia Commons", C("Plan der Hochfürstl. Residenz- und Haubt-Stadt Cassel in Nieder-Hessen nebst dem Hochfürstl Lust-Garten auf der Aue - btv1b53040985d.jpg")) + ", public domain)."),
 ("img-savery-1699", "The *Philosophical Transactions*, volume 21, Numb. 253, p. 228",
  "Fig. 2.{n} shows the plate and the page of Numb. 253.",
  ["img/savery-1699-pt253-plate.jpg", "img/savery-1699-pt253-p228.jpg"],
  ["Engraved plate of Savery's engine: two vessels, a boiler, cocks, a forcing pipe and a suction pipe", "Printed page 228: An Account of Mr. Tho Savery's Engine for raising Water by the help of Fire"],
  "**Fig. 2.{n}.** Left: the plate headed \"Philos. Transact. N:253\": Fig. I shows the two vessels D with the cocks C and the valves E, the forcing pipe G and the suction pipe H; Fig. II shows the furnace A, the boiler B and a vessel D. The plate is bound about 40 leaves before p. 228 in this copy, and this book turned the page image, which came sideways. Right: p. 228, \"An Account of Mr. Tho Savery's Engine for raising Water by the help of Fire\", dated June 14, 1699, the day of the model at the Royal Society (§2.5) (" + L("Internet Archive", IA + "philosophicaltra2116roya") + " item `philosophicaltra2116roya`, *Philosophical Transactions* vol. 21 (1699), a copy of the Natural History Museum Library, London, leaves 210 and 250; the record states \"Public domain. The BHL considers that this work is no longer under copyright protection\" and carries no use notice; a library stamp is on the plate)."),
 ("img-miners-friend", "Savery printed *The Miners Friend* in 1702.",
  "Fig. 2.{n} shows Savery's book of 1702 and its plate.",
  ["img/savery-1702-miners-friend-title.jpg", "img/savery-1702-miners-friend-plate.jpg"],
  ["Title page of The Miners Friend; or, an Engine to raise Water by Fire, 1702", "Folded plate: The Engine for Raising Water by Fire, with the engine working in a mine at left"],
  "**Fig. 2.{n}.** Left: the title page of Thomas Savery's *The Miners Friend; or, an Engine to raise Water by Fire*, London, S. Crouch, 1702. Right: its folded plate, \"The Engine for Raising Water by Fire\", with \"The Engine working in a Mine\" at the left edge. Both from microfilm: dark edges, and the left strip of the plate is cut (" + L("Internet Archive", IA + "bim_eighteenth-century_the-miners-friend-or-a_savery-thomas_1702") + ", leaves 0 and 21; " + NORIGHTS + ")."),
 ("img-amontons", "The record of Amontons's life is Fontenelle's éloge",
  "Fig. 2.{n} shows how a book of the 19th century pictured Amontons; no portrait of him was found.",
  ["img/amontons-telegraph-figuier.jpg"], ["Engraving: a man in a wig points at a telescope on a table, with courtiers and a signal mast behind"],
  "**Fig. 2.{n}.** \"Guillaume Amontons demonstrates his optical telegraph\" (the Commons title), an engraving by Émile Deschamps for Louis Figuier's *Les Merveilles de la science*, between 1867 and 1891. The scene is invented, more than 160 years after Amontons's death in 1705 (§2.6); it shows how he was remembered, not an event (" + L("Wikimedia Commons", C("Guillaume Amontons demonstrates his optical telegraph.png")) + ", public domain)."),
 ("img-karl", "Papin was then at Kassel, in the service of Karl, Landgrave of Hesse-Kassel.",
  "Fig. 2.{n} shows Karl, Landgrave of Hesse-Kassel, in whose service Papin was at Kassel (§2.7).",
  ["img/karl-hessen-kassel-de-quiter-1725.jpg", "img/karl-hessen-kassel-schroeder-1726.jpg"],
  ["A standing man in armour with a baton and a broad sash, a column behind", "The same composition in a grey photograph of a painting"],
  "**Fig. 2.{n}.** Two portraits with one composition: a man in armour with a baton and a sash. Left: by Herman Hendrik de Quiter, 1725, Nationalmuseum, Stockholm, NMGrh 872 (" + L("Wikimedia Commons", C("Herman Hendrik de Quiter (II) - Portret van Karl landgraaf van Hessen-Kassel (1654-1730) - NMGrh 872 - Nationalmuseum.jpg")) + ", public domain). Right: by Georg Engelhard Schröder, 1726, Nationalmuseum, NMGrh 14777, a grey photograph of the painting (" + L("Wikimedia Commons", C("Karl, 1654-1730, lantgreve av Hessen-Kassel (Georg Engelhard Schröder) - Nationalmuseum - 14777.tif")) + ", public domain). The name rests on the Commons titles only. One may copy the other, or both an earlier likeness; the pictures give no age of the sitter."),
 ("img-leibniz", "Leibniz then sent news of Savery's book.",
  "Fig. 2.{n} shows Leibniz and Hanover, from where he answered Papin in 1705 (§2.7).",
  ["img/leibniz-francke-1695.jpg", "img/hannover-merian-1654.jpg"],
  ["Leibniz, half length, long dark wig, brown velvet cloak", "Long engraved view of Hanover with fortifications and a windmill"],
  "**Fig. 2.{n}.** Left: Gottfried Wilhelm Leibniz, painted by Christoph Bernhard Francke about 1695; Herzog Anton Ulrich Museum, Braunschweig. The name rests on the Commons title and the holder credit only (" + L("Wikimedia Commons", C("Christoph Bernhard Francke - Bildnis des Philosophen Leibniz (ca. 1695).jpg")) + ", public domain). Right: \"F.B.L. Residentz Statt Hannover\", Hanover in an engraving by Caspar Merian of 1654 (" + L("Wikimedia Commons", C("Hannover-1654-Merian-sw.jpg")) + ", public domain)."),
 ("img-muenden", "At Münden the boat was lost.",
  "Fig. 2.{n} shows Münden in three views, and a legend of the boat drawn 180 years later.",
  ["img/muenden-merian.jpg", "img/muenden-welfenschloss-merian-1653.jpg", "img/muenden-werra-fulda-weser-wolff-1925.jpg", "img/papin-legend-muenden-1887.jpg"],
  ["Double-page engraved view lettered Münden An der Werra", "Engraving of the castle and stone bridge of Münden with half-timbered houses", "Photograph of a wide river with a large tree on a spit and houses on the far bank", "Engraving of men with clubs and iron bars round a furnace and a vessel"],
  "**Fig. 2.{n}.** From left: \"Münden An der Werra\", an engraved view by Merian of the 17th century, scan of the Herzog August Bibliothek, Wolfenbüttel (" + L("Wikimedia Commons", C("Münden (Merian).jpg")) + ", public domain). The castle and bridge of Münden in an engraving of about 1653 (" + L("Wikimedia Commons", C("Welfenschloss Münden 1653 Merian.jpg")) + ", public domain). The meeting of the Werra and the Fulda into the Weser at Münden, in a photograph by Paul Wolff published before 1925; University of Kassel library. Wolff died in 1951, and the public-domain tag is the Commons editors' call (" + L("Wikimedia Commons", C("Das Werratal - Von Eisenach bis Münden - Paul Wolff - 00000065 - Bild 27 - Zusammenfluß der Werra und Fulda zur Weser.jpg")) + "). The names of the castle view and the photograph rest on the Commons titles only. Right: the boatmen of the Weser break Papin's boat, by U. Parent in *L'illustrazione popolare*, Milan, 1887 (the scene as the Commons title gives it). It is a picture of a legend, made 180 years after 1707, and not evidence of what happened at Münden (" + L("Wikimedia Commons", C("I battellieri di Weser mettono in pezzi il battello a vapore di Papin.jpg")) + ", public domain)."),
 ("img-newcomen", "P. 532, with the side note \"About the Year 1710.\"",
  "Fig. 2.{n} shows Dartmouth, the town of Newcomen and Calley, and the engine as Desaguliers printed it in 1744. No portrait of Newcomen is known.",
  ["img/dartmouth-cooke-1814.jpg", "img/desaguliers-1744-plate37-newcomen-engine.jpg"],
  ["Engraving of Dartmouth harbour with boats at the quay, a castle and houses on the hill", "Engraved plate of the Newcomen engine: cylinder, boiler, beam and pump rod"],
  "**Fig. 2.{n}.** Left: \"Dartmouth, Devon\", engraved by William Bernard Cooke after J. M. W. Turner, 1814; Yale Center for British Art, B1977.14.6610. It was made about 100 years after the engine and shows the place, not the engine (" + L("Wikimedia Commons", C("William Bernard Cooke - Dartmouth, Devon - B1977.14.6610 - Yale Center for British Art.jpg")) + ", CC0). Right: Plate XXXVII of Desaguliers's *A Course of Experimental Philosophy*, vol. II, 1744: the engine with its cylinder, boiler, beam and pump rod. The plate is of the edition of 1744; this book cropped the leaf to the plate (" + L("Internet Archive", IA + "courseofexperime00john_0") + ", leaf 608; " + NORIGHTS + ")."),
 ("img-triewald", "A second account, Swedish, is of 1734",
  "Fig. 2.{n} shows Mårten Triewald; no plate of his own engine was found.",
  ["img/triewald-schroeder-1740.jpg"], ["Triewald, half length, in a blue velvet coat, holding an air-pump bell jar with a small red bird inside"],
  "**Fig. 2.{n}.** Mårten Triewald, painted by Georg Engelhard Schröder in 1740, holding the glass bell of an air pump with a small bird inside; portrait collection of the Royal Swedish Academy of Sciences. The name rests on the Commons title and the holder only (" + L("Wikimedia Commons", C("Mårten Triewald x Georg Engelhard Schröder.jpg")) + ", public domain)."),
 ("img-desaguliers", "John Theophilus Desaguliers was born at La Rochelle",
  "Fig. 2.{n} shows Desaguliers in two engravings.",
  ["img/desaguliers-hysing-engraving.jpg", "img/desaguliers-print-1726.jpg"],
  ["Desaguliers, half length, in clerical bands and a wig, holding a lens", "Desaguliers in an oval, clerical bands and a wig, with lettering below"],
  "**Fig. 2.{n}.** Left: Desaguliers in an engraving after the portrait by Hans Hysing, 18th century. The lettering cannot be read in this file, which is 500 pixels wide, and the name rests on the Commons title only (" + L("Wikimedia Commons", C("John Theophilus Desaguliers.jpg")) + ", public domain). Right: Desaguliers in a French engraving of about 1726, lettered with his name and a verse; Rijksmuseum RP-P-1910-4905 (" + L("Wikimedia Commons", C("Portret van Jean-Théophile Desaguliers, RP-P-1910-4905.jpg")) + ", CC0)."),
 ("img-belidor", "The third person of the episode worked in France.",
  "Fig. 2.{n} shows Bélidor in three pictures.",
  ["img/belidor-blanchet-1752.jpg", "img/belidor-maleuvre-engraving.jpg", "img/belidor-frontispiece-1750.jpg"],
  ["A man in a red coat, hand at the chin, the other hand on a book whose spine reads BELIDOR TOM. II", "Bélidor in armour in an oval, engraving lettered BELIDOR", "Bélidor in armour in an oval, lettered BERNARD BELIDOR on the rim"],
  "**Fig. 2.{n}.** Left: Bernard Forest de Bélidor, painted by Louis-Gabriel Blanchet in 1752; the spine of the book reads \"BELIDOR TOM. II\"; credit Christie's (" + L("Wikimedia Commons", C("Bernard Forest de Bélidor, by Louis-Gabriel Blanchet.jpg")) + ", public domain). Centre: an engraving lettered \"BELIDOR\" by Pierre Maleuvre (1740 to 1803), date not known; KU Leuven library. Bélidor died in 1761 (chapter head), so the print may be posthumous (" + L("Wikimedia Commons", C("Belidor, PA08326.jpg")) + ", public domain). Right: the frontispiece of the second part of his *Architecture hydraulique*, tome I, 1750, lettered \"BERNARD BELIDOR\" (" + L("Wikimedia Commons", C("Bernard Forest de Bélidor.JPG")) + ", public domain)."),
 ("img-belidor-plates", "In 1739 Bélidor wrote:",
  "Fig. 2.{n} shows the four plates of Bélidor's fire engine of 1739.",
  ["img/belidor-1739-chap3-planche1.jpg", "img/belidor-1739-chap3-planche2.jpg", "img/belidor-1739-chap3-planche3.jpg", "img/belidor-1739-chap3-planche4.jpg"],
  ["Fold-out plate: general design of a machine that raises water by the action of fire", "Plate: cylinder, boiler and furnace in section", "Plate: furnace, floor plans and parts", "Plate: pumps and a building with a wheel"],
  "**Fig. 2.{n}.** Bélidor, *Architecture hydraulique*, tome II, 1739, livre IV, chapitre 3, planches 1 to 4. Planche 1 is headed \"Dessein général des principales parties d'une Machine qui élève l'eau par l'action du Feu\"; planche 2 shows the cylinder, the boiler and the furnace in section; planche 3 the furnace, floor plans and parts; planche 4 the pumps and a building with a wheel. The plates do not name the engine of Fresnes, and this book did not match them to it. Getty Research Institute copy; the archive gives the item the date 1737 of the first volume (" + L("Internet Archive", IA + "architecturehydr22beli") + ", leaves 429, 431, 433 and 435; " + NORIGHTS + ")."),
 ("img-desaguliers-plates", "On p. 482 Desaguliers gives the rule by which Newcomen judged",
  "Fig. 2.{n} shows three more plates of the fire engine in Desaguliers's book.",
  ["img/desaguliers-1744-plate36.jpg", "img/desaguliers-1744-plate38.jpg", "img/desaguliers-1744-plate39.jpg"],
  ["Plate XXXVI: an engine with a cylinder, a beam with arch heads and chains, and pump rods", "Plate XXXVIII: parts of the valve gear and fittings, Figs. I to VIII and 9 to 15", "Plate XXXIX: elevation and plan of an engine house, the cylinder, the boiler and pump pieces"],
  "**Fig. 2.{n}.** Plates XXXVI, XXXVIII and XXXIX of Desaguliers's *A Course of Experimental Philosophy*, vol. II, 1744, lettered to face p. 490. Left: an engine with its cylinder, its beam with arch heads and chains, and the pump rods. Centre: parts of the valve gear and other fittings. Right: the elevation and plan of an engine house, with the cylinder, the boiler and pump pieces, with scales in feet. The plates are of the edition of 1744, and this book cropped each leaf to the plate. The text of this chapter does not cite the plates by number (" + L("Internet Archive", IA + "courseofexperime00john_0") + ", leaves 605, 611 and 614; " + NORIGHTS + ")."),
 ("img-york", "§2.9 ended at York Buildings, by the Thames in London",
  "Fig. 2.{n} shows the Thames at Westminster about the years of the episode; no picture of the York Buildings engine was found.",
  ["img/york-water-gate-canaletto-1746.jpg"], ["Painting of the Thames at Westminster with boats and a tall tower at left"],
  "**Fig. 2.{n}.** \"The City of Westminster from the River Thames near the York Water Gate\" (the Commons title), painted by Canaletto in 1746; credit Sotheby's catalogue. The view rests on the title only; this book did not identify the tall tower at left and does not claim it as the waterworks of York Buildings (" + L("Wikimedia Commons", C("Canaletto - The City of Westminster from River Thames near the York Water Gate.jpg")) + ", public domain)."),
 ("img-smeaton", "**Smeaton.** The account of his life printed in 1812",
  "Fig. 2.{n} shows John Smeaton.",
  ["img/smeaton-mather-brown-1788.jpg"], ["John Smeaton, seated, half length, grey coat, a lighthouse behind at left"],
  "**Fig. 2.{n}.** John Smeaton, painted by Mather Brown in 1788, with a lighthouse behind him; Royal Society, RS.9720. The name rests on the Commons title and the holder number. The file is 500 pixels wide (" + L("Wikimedia Commons", C("Mather Brown (1761-1831) - John Smeaton (1724–1792) - RS.9720 - Royal Society.jpg")) + ", public domain)."),
 ("img-crane-court", "Smeaton's paper on mills was read on 3 and 10 May 1759.",
  "Fig. 2.{n} shows the house of the Royal Society in Crane Court in pictures of the 19th century.",
  ["img/crane-court-smith.jpg", "img/crane-court-hare-1878.jpg", "img/crane-court-meeting-1873.jpg"],
  ["Engraving of a narrow court between tall brick houses, with figures", "Wood engraving of the house of the Royal Society in Crane Court", "Engraving of men in 18th-century coats round a table, one standing with a paper"],
  "**Fig. 2.{n}.** Left: \"House occupied by the Royal Society, Crane Court, Fleet Street\", an engraving by Charles John Smith, undated (about 1830 to 1840 by its style); Yale Center for British Art, B1977.14.16667 (" + L("Wikimedia Commons", C("Charles John Smith - House Occupied by the Royal Society, Crane Court, Fleet Street - B1977.14.16667 - Yale Center for British Art.jpg")) + ", CC0). Centre: \"House of the Royal Society, Crane Court\", a wood engraving in Augustus Hare's *Walks in London*, 1878; Tufts Digital Library (" + L("Wikimedia Commons", C("House of the Royal Society, Crane Court - Walks in London, Augustus Hare, 1878.jpg")) + ", public domain). Right: \"A meeting of the Royal Society in Crane Court\", from *Old and New London*, 1873: a 19th-century picture, not a record of any meeting (" + L("Wikimedia Commons", C("ONL (1887) 1.103 - A meeting of the Royal Society in Crane Court.jpg")) + ", public domain)."),
 ("img-smeaton-1759", "Smeaton warned against models first:",
  "Fig. 2.{n} shows the first page and the plate of Smeaton's paper of 1759.",
  ["img/smeaton-1759-pt51-p100.jpg", "img/smeaton-1759-pt51-tab4.jpg"],
  ["Printed page 100: An Experimental Enquiry concerning the Natural Powers of Water and Wind to turn Mills", "Engraved plate: a model water wheel with a pulley, a scale pan and a trough"],
  "**Fig. 2.{n}.** Left: p. [100] of the *Philosophical Transactions*, vol. LI, the start of Smeaton's \"An Experimental Enquiry concerning the Natural Powers of Water and Wind to turn Mills\", \"Read May 3 & 10, 1759\" (§2.10). Right: the plate \"Philos. Trans. Vol. LI, Tab. IV, p. 101\": the model water wheel, with a pulley, a scale pan and a trough (" + L("Internet Archive", IA + "philtrans04492943") + " item `philtrans04492943`, page images 0 and 2; public domain by age, a work of 1759; the record carries the Public Domain Mark 1.0 and the page images carry no use notice)."),
 # drawn figures, made by code/ch02/figures.py
 ("fig-timeline", "The chapter follows one object in all these documents",
  "Fig. 2.{n} shows the dated events of the chapter in time order.",
  "img/fig-timeline.svg", "Timeline from 1673 to 1759 with 27 dated events of Huygens, Papin, Savery, Amontons, the Newcomen engine, Blake, Fitz-Gerald and Smeaton",
  "**Fig. 2.{n}.** The events of the chapter, 1673 to 1759. A dot is an event with a day; a bar is an event known only by its year or month. Each date is from the section named in brackets. English dates before 1752 are Old Style where the label says OS; the Paris, Leipzig and Marburg dates are New Style (chapter head, Units). Drawn by this book from the dates of the sections named."),
 ("fig-cycle-1690", "The vessel of §2.3 is kept; its gas is changed.",
  "Fig. 2.{n} draws the four states of Papin's cycle of 1690 in the one vessel AA.",
  "img/fig-cycle-1690.svg", "Four schematic tubes: piston at the bottom over a thin layer of water; piston raised by vapour over a fire; piston held up by the rod EE while the vapour condenses; piston pressed down by the air",
  "**Fig. 2.{n}.** Papin's cycle, *Acta Eruditorum*, August 1690, p. 411, with his letters: the tube AA, the piston BB, the handle DD with its hole H, the rod EE, the hole L closed by MM, the lid II. 1: water 3 or 4 lineae deep, the piston pushed to the bottom. 2: the fire turns the water into vapour, which lifts the piston until EE springs into H. 3: the fire is removed and the vapour turns back into water; Papin takes the pressure left as zero, (2.69) shows that it is not. 4: EE is turned out, and the weight of the atmosphere presses the piston down and lifts the load (60 libras in the trial tube of 2½ digiti, (2.61)). A schematic by this book, not to scale; the page gives no stroke and no height of the tube."),
 ("fig-residual-air", "and, in the second reading",
  "Fig. 2.{n} draws the work (2.45) for Papin's fifth and Huygens's sixth, and the best work as a function of the air left.",
  "img/fig-residual-air.svg", "Two plots: work against the fraction of the stroke for r = 1/5 and r = 1/6 with maxima 0.4781 and 0.5347; the best work kappa(r) falling from 1 to 0",
  "**Fig. 2.{n}.** Left: the work $W(s)/\\Lambda h = s + r\\ln(1 - s)$, (2.45), for $r = \\tfrac15$ (Papin 1688) and $r = \\tfrac16$ (Huygens 1673). The maxima are at $s^* = 1 - r$: 0.4781 at $s = 0.8$, (2.46), and 0.5347 at $s = \\tfrac56$, (2.47). The squares are the table of §2.3, 5; the dashed line is Papin's \"subduplum\", ½; 0.4781 lies 4.38 % below it, and ½ lies 4.58 % above 0.4781. Right: the best work $\\kappa(r) = 1 - r + r\\ln r$, (2.54), with $\\kappa = \\tfrac12$ at $r = 0.1867$ and the values 0.5654 and 0.4034 at $r = 0.15$ and $0.25$, (2.53). Under the assumptions (B1) to (B5). Drawn by this book."),
 ("fig-fire-mill", "The chain is therefore a design calculation",
  "Fig. 2.{n} draws the drum of the fire mill and the horses that each reading of the chain gives.",
  "img/fig-fire-mill.svg", "Cross-section of a drum with cells between radii 4 and 6, a quarter of the cells filled with water; bar chart of horses from 31.82 to 41.16",
  "**Fig. 2.{n}.** Amontons's fire mill, 1699, pp. 123 to 125. Left: the drum in section, cells between the radii 4 and 6 pieds, 12 pieds long, $240\\pi = 754\\tfrac27$ cubic pieds at $\\pi = 22/7$, (2.118); a quarter of the cells, $188\\tfrac47$ cubic pieds, holds water of 13 200 livres, of which 1200 livres are set aside for friction. The radii are to scale; the place of the wet quarter on the drum, the fire at BB and the cold water are drawn by this book after the description, not after the plate, which is not reproduced. Right: the horses of the chain, (2.121), with Amontons's factor 11/14 (39 2/7 horses) and with the factor 7/11 of water spread evenly in angle (31.82), (2.120); each also with the thick ring, factor 76/75, (2.129); and with the lieue de Paris of 12 000 pieds, an assumption for comparison only (41.16), (2.133). Drawn by this book."),
 ("fig-loads", "<!-- code: code/ch02/ep29_numbers.py, F; code/ch02/ep29_sympy.py, S5 --> Both ratios",
  "Fig. 2.{n} draws Newcomen's rule for the load, and the load that each author of §2.9 put on the piston as a fraction of the atmosphere.",
  "img/fig-loads.svg", "Two plots: pounds on a round inch against the diameter for hundreds of 100, 112 and 120 lb; bars of the load as a fraction of the atmosphere for Griff, Beighton and Bélidor",
  "**Fig. 2.{n}.** Left: Newcomen's rule (Desaguliers 1744, p. 482) as pounds on a round inch, $N(d)$, (2.181), for a long hundred of 112 lb, of 120 lb (the competing reading, (2.182)) and of 100 lb, with the printed band \"between 11 and 12\" and the modern load of 30 inches of mercury on a round inch, 11.573 lb [assumption]. At the Griff cylinder of 22 inches: 11.19 and 11.98 lb. Right: the load as a fraction of the load of the atmosphere on the piston: Griff, 32 of 48 hundred, (2.183); Beighton's \"little more than 8 ℔. to an Inch\" against his atmosphere of 14 lb 13 oz, 0.54, and his worked example, 7.86 lb on a square inch, (2.188); Bélidor's resistance against his 10 828 livres, with his printed total 9165 and with the sum of his own terms 9462, (2.193); the dashed line is his rule of 6 to 5, (2.194). Each figure is in its author's own units; no conversion is used. Drawn by this book."),
 ("fig-beighton", "The whole table passes or fails",
  "Fig. 2.{n} draws Beighton's steam ratio against its own data, and the hour column of his table against the minute column.",
  "img/fig-beighton.svg", "Bar chart of steam to water ratios 13 338, 2669.4 and 1671.8; dot plot of the percentage difference of the hour column for 15 bores",
  "**Fig. 2.{n}.** Left: the volume of steam to the volume of water. Printed, 13 338 (Desaguliers 1744, p. 534); on Beighton's own data, 2669.4, with the interval 2426.7 to 2966.0 for 4½ to 5½ pints, (2.185) and (2.185b); the modern value for saturated steam at 100 °C, about 1672 [assumption]. Right: Beighton's table of 1717 (p. 535): the hour cell, read as hogsheads and gallons, against 60 times the printed gallons a minute, for the 15 bores. Teal: within 0.5 %. The 11-inch cell is exactly 388 × 60 gallons, against the printed \"338.\" a minute; the 5-inch cell follows the misprinted minute cell \"1.7\". Drawn by this book."),
 ("fig-smeaton", "The last column is the method (d) bound for the whole row",
  "Fig. 2.{n} draws every row of Smeaton's Table I against its own products.",
  "img/fig-smeaton.svg", "Two dot plots of 27 rows: printed Power and printed Effect against their own products in percent, with error bars and a band of plus or minus 0.5 percent",
  "**Fig. 2.{n}.** Smeaton's Table I, *Phil. Trans.* 51 (1759), p. 115: for each of the 27 rows, the printed Power (top) and Effect (bottom) against the product of the other columns of the same row, $\\Pi_S$ = col. 8 × col. 4 and $E_S$ = col. 7 × col. 5 × 4½, in percent. The band is the criterion of (2.233), 0.5 %; the bar is the bound of all printed digits of the row (method (d)). Orange: the 13 rows outside 0.5 %; pink: the 6 of them outside their digit bound too (rows 4, 6, 7, 11, 19 and 20). The bars of the Effect at rows 9, 10, 16 and 17 run off the plot. Dotted lines separate the six sets of holes. Drawn by this book."),
]

def block(fid, src, alt, cap):
    srcs, alts = (src, alt) if isinstance(src, list) else ([src], [alt])
    def flex(x):   # flex-grow = width/height, so the images of one row get one height
        if not x.endswith(".jpg"):
            return ""
        w, h = Image.open(IMGDIR.parent / x).size
        return f' style="flex:{round(w / h, 3)}"'
    imgs = "".join(f'<img src="{x}" alt="{a}"{flex(x)}>' for x, a in zip(srcs, alts))   # one line: numbering needs it
    cap = re.sub(r"\[([^\]]+)\]\((https?://[^ ]+?\.(?:jpg|jpeg|png|tif|gif|PNG|JPG)|https?://[^ )]+)\)", r'<a href="\2">\1</a>', cap)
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
        s = re.sub(r'(Fig\. 2\.)(\{n\}|\d+)(?=[^\n]*\n\n<figure id="%s")' % re.escape(fid), r'\g<1>%d' % k, s)
        s = re.sub(r'(<figure id="%s"[^\n]*\n[^\n]*\n<figcaption><strong>Fig\. 2\.)(\{n\}|\d+)' % re.escape(fid), r'\g<1>%d' % k, s)
    P.write_text(s, encoding="utf-8")
    imgs = re.findall(r'<img src="img/([^"]+)"', s)
    jpgs = sorted(p.name for p in IMGDIR.glob("*.jpg"))
    used = [x for x in imgs if x.endswith(".jpg")]
    unused = sorted(set(jpgs) - set(used))
    assert "Fig. 2.{n}" not in s, "unnumbered figure"
    assert len(order) == len(set(order)) == len(FIGS), "figure ids"
    assert all((IMGDIR / x).exists() for x in imgs), "missing file"
    assert len(jpgs) == 64, len(jpgs)
    assert not any("doubt" in x for x in imgs), "doubt file used"
    assert len(used) == len(set(used)), "jpg used twice"
    assert unused == [], unused
    assert sum(x.startswith("fig-") for x in imgs) == 7, "7 drawn figures"
    nums = [int(x) for x in re.findall(r"<figcaption><strong>Fig\. 2\.(\d+)\.", s)]
    assert nums == list(range(1, len(order) + 1)), nums
    print(f"inserted {n}; figures {len(order)}; drawn {sum(x.startswith('fig-') for x in imgs)}; "
          f"photographs and scans {len(used)} of {len(jpgs)}; unused {unused}")
    print("PASS")

if __name__ == "__main__":
    main()
