r"""Stage W4 of chapter 22: place the 22 images of ch22/img in ch22/chapter22.md as 17 figure blocks (Fig. 22.1 to 22.17).
Each block is a <figure> with its images and one caption that gives what the page shows, the source (archive.org item and leaf),
the maker and date, the rights reading and the caveat of ch22/img/MANIFEST.md. A block is inserted after the paragraph that
carries the bold label named in AFTER (and after the display equations that follow it, up to the next label or heading); the
block of Fig. 22.1 stands before the heading "### Work" of section 22.1. The script only inserts figures: it never changes a
word of the text. A second run inserts 0 (a figure whose id is in the file is skipped).
Usage: python -X utf8 code/ch22/w4_figures.py
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch22" / "chapter22.md"
IMG = pathlib.Path(__file__).resolve().parents[2] / "ch22" / "img"

# (file, width, height, alt text)
I = {
 "maxwell-frontispiece-life-1882.jpg": (2210, 3880, "Engraved portrait of a bearded man with the printed words of the engraver below"),
 "life-1882-titlepage.jpg": (2210, 3880, "Title page of a biography of 1882 with a library stamp"),
 "sci-papers-1-1890-p377-part1-head.jpg": (2519, 3793, "Printed first page of a paper in a reprint of 1890, with a footnote at the foot"),
 "stokes-memoir-1907-p8-maxwell-letter-head.jpg": (1962, 3281, "Printed page with the head of a letter dated Glenlair, 30 May 1859"),
 "sci-papers-1-1890-p380-prop4.jpg": (2478, 3778, "Printed page with the end of three propositions and the start of the fourth"),
 "phil-mag-20-1860-p21-part2-head.jpg": (2500, 3756, "Printed page with the head of a paper marked Part II in a magazine of July 1860"),
 "stokes-1850-pendulums-head.jpg": (2158, 2904, "Printed first page of a paper on the friction of fluids and pendulums, read in December 1850"),
 "stokes-memoir-1907-p10-friction-independent-of-pressure.jpg": (1962, 3281, "Printed page of a letter with a sentence on the friction of a gas and the density"),
 "phil-trans-156-1866-p249-bakerian-head.jpg": (2056, 2865, "Printed first page of a lecture of 1866 with the dates of receipt and reading"),
 "phil-trans-156-1866-p251-apparatus.jpg": (2008, 2865, "Printed page that describes an apparatus of glass disks on a wire"),
 "sci-papers-2-1890-plate-ix-apparatus.jpg": (2398, 3256, "Plate of ten line drawings of an apparatus, in a reprint of 1890"),
 "life-1882-p341-cay-letter-thomson-problem.jpg": (2378, 3952, "Printed page with a letter dated 5 January 1865 and small sketches of lines and disks"),
 "thomson-portrait-1852.jpg": (1251, 2037, "Half-length photograph of a man with a signature below"),
 "life-1882-p318-stoker.jpg": (2280, 3952, "Printed page of a biography that describes experiments in a garret"),
 "phil-trans-156-1866-p263-values.jpg": (2048, 2865, "Printed page with a table of five arrangements and two stated values"),
 "sci-papers-2-1890-errata-leahy.jpg": (2398, 3256, "Printed list of errata with a note on a number printed as 1112.8"),
 "phil-trans-156-1866-p266-tables.jpg": (2052, 2865, "Printed page with three tables of experiments"),
 "annalen-115-1862-p1-clausius-head.jpg": (1856, 2952, "Printed first page of a German paper of 1862 with black margins"),
 "clausius-1865.jpg": (600, 800, "Photograph of a standing man beside a column with a hand on a book"),
 "life-1882-p335-campbell-letter-head.jpg": (2378, 3952, "Printed page with the head of a letter dated 21 April 1862"),
 "life-1882-p336-clausius-sentence.jpg": (2378, 3952, "Printed page that continues the letter, with a sentence on a named physicist"),
 "phil-trans-157-1867-p49-head.jpg": (2036, 2865, "Printed first page of a paper of 1867 with the dates of receipt and reading and a note at the foot"),
}

# (figure id, anchor, images, caption)
FIGS = [
 ("img-life-1882", "BEFORE:### Work@22.1", ["maxwell-frontispiece-life-1882.jpg", "life-1882-titlepage.jpg"],
  "Maxwell as the frontispiece of the book of 1882 that prints his letters, and its title page. Campbell and Garnett, <em>The Life of James Clerk Maxwell</em> (London: Macmillan, 1882), from the archive.org item <code>lifeofjamesclerk00campuoft</code>, leaves 10 and 11. The engraved lines read \"Engraved by G. J. Stodart from a Photograph by Fergus of Greenock\"; the date of the photograph is not printed, and the death years of the two makers were not found. Sections 22.4, 22.5 and 22.7 read three letters from this book. Public domain by the date of the print (before 1900); the item has no licence field and its copyright status is stated as not in copyright. A library stamp and pencil numbers are on the title page."),
 ("img-sci-papers-1-p377", "AFTER:22.2", ["sci-papers-1-1890-p377-part1-head.jpg"],
  "The head of Part I, in the reprint of 1890. W. D. Niven (ed.), <em>The Scientific Papers of James Clerk Maxwell</em>, vol. 1 (Cambridge, 1890), p. 377 (printed \"48\" at the foot), from the item <code>scientificpapers01maxw</code>, leaf 425. The footnote reads \"Read at the Meeting of the British Association at Aberdeen, September 21, 1859\"; the first printing of January 1860 has the footnote \"Communicated by the Author, having been read ...\". The page is the reprint and not the first printing (images of the first printing are not public domain). Maxwell died in 1879 and the editor in 1917; public domain by the date of the print."),
 ("img-stokes-memoir-p8", "AFTER:22.5", ["stokes-memoir-1907-p8-maxwell-letter-head.jpg"],
  "The head of the letter of Monday 30 May 1859. Sir Joseph Larmor (ed.), <em>Memoir and Scientific Correspondence of the late Sir George Gabriel Stokes</em>, vol. 2 (Cambridge, 1907), p. 8, from the item <code>memoirscientific02stokuoft</code>, leaf 24. The page ends an earlier letter and gives the head \"Glenlair, Springholm, Dumfries, 30 May, 1859. Dear Stokes\" and the note \"I find 1/l = &radic;2 &pi; s<sup>2</sup> N\". This is a print of 1907 of a letter whose manuscript was not seen (type R for the print). Public domain by the death years of the writer (Maxwell, 1879), the editor (Larmor, 1942) and Stokes (1903), all before 1956; the print is after 1900."),
 ("img-sci-papers-1-p380", "AFTER:22.14", ["sci-papers-1-1890-p380-prop4.jpg"],
  "The sentence of independence in Prop. IV. <em>The Scientific Papers of James Clerk Maxwell</em>, vol. 1 (Cambridge, 1890), p. 380, from the item <code>scientificpapers01maxw</code>, leaf 428: the end of Props. I to III, and the start of Prop. IV with the sentence \"Now the existence of the velocity x does not in any way affect that of the velocities y or z, since these are all at right angles to each other and independent\". No figure is on the page. The page is the reprint and not the first printing. Public domain by the date of the print."),
 ("img-phil-mag-20-p21", "AFTER:22.66a", ["phil-mag-20-1860-p21-part2-head.jpg"],
  "The head of Part II in the number of July 1860. <em>The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science</em>, 4th series, vol. 20, p. 21, from the Google scan <code>bub_gb_UFRGAAAAcAAJ</code>, leaf 35; the foot of the preceding article stands above the head. The scan carries the mark \"Digitized by Google\" at the foot; the usage note of Google is a request and not a licence. The item has the Public Domain Mark 1.0, and the print is dated before 1900; the author died in 1879."),
 ("img-stokes-1850", "AFTER:22.187a", ["stokes-1850-pendulums-head.jpg"],
  "The first page of the paper of Stokes on the friction of fluids. G. G. Stokes, \"On the Effect of the Internal Friction of Fluids on the Motion of Pendulums\", <em>Transactions of the Cambridge Philosophical Society</em> 9, part 2, with the line \"[Read December 9, 1850.]\", from the item <code>transactionsofca09camb</code>, leaf 216. The volume was printed in parts from 1851 to 1856; the leaf is the first page of the paper. Stokes died in 1903; the item has no licence field; public domain by the death year and by the date of the print."),
 ("img-stokes-memoir-p10", "AFTER:22.191a", ["stokes-memoir-1907-p10-friction-independent-of-pressure.jpg"],
  "The sentences of the letter of 30 May 1859 on the friction. <em>Memoir and Scientific Correspondence of the late Sir George Gabriel Stokes</em>, vol. 2, p. 10, from the item <code>memoirscientific02stokuoft</code>, leaf 26. The page reads \"One curious result is that mu is independent of the density, for mu = M N l v = Mv/(&radic;2 &pi; s<sup>2</sup>) ... This is certainly very unexpected\", \"Have you the means of refuting this result of the hypothesis?\", \"Of course my particles have not all the same velocity ...\" and \"I have done so as an exercise in mechanics\". The formula on this page has no factor 1/3. A print of 1907 of a letter whose manuscript was not seen (type R for the print); same rights reading as Fig. 22.3."),
 ("img-phil-trans-156-apparatus", "AFTER:22.241", ["phil-trans-156-1866-p249-bakerian-head.jpg", "phil-trans-156-1866-p251-apparatus.jpg"],
  "The head of the lecture, and the page of the apparatus. J. Clerk Maxwell, \"The Bakerian Lecture. On the Viscosity or Internal Friction of Air and other Gases\", <em>Philosophical Transactions</em> 156 (1866), from the item <code>per_abstracts-of-the-papers-printed-in-the-philoso_1866_156</code>. (1) P. 249 (leaf 264): the head, with \"Received November 23, 1865.--Read February 8, 1866.\" (2) P. 251 (leaf 266): the description of the glass disks, the siphon barometer and the wire, with \"Each disk is 10.56 inches diameter and about .076 thick\". The figures of the apparatus are on the plate (Fig. 22.9), not on this page. The scans have black margins. The item has no licence field; public domain by the date of the print (before 1900); Maxwell died in 1879."),
 ("img-plate-ix", "AFTER:22.241a", ["sci-papers-2-1890-plate-ix-apparatus.jpg"],
  "The plate of the apparatus. <em>The Scientific Papers of James Clerk Maxwell</em>, vol. 2 (Cambridge, 1890), Plate IX (\"To face page 24\"), figures 1 to 10 of the apparatus of the Bakerian lecture, from the item <code>scientificpapers02maxwuoft</code>, leaf 35. This is the plate of the reprint; the first printing has the same figures on its Plate XXI, which was not opened for this book (the archive.org item of the first printing has no leaf for it). Public domain by the date of the print; the item has no licence field and states its copyright status as not in copyright."),
 ("img-life-p341", "AFTER:22.243", ["life-1882-p341-cay-letter-thomson-problem.jpg", "thomson-portrait-1852.jpg"],
  "The letter of 5 January 1865, and William Thomson. (1) Campbell and Garnett, <em>Life of James Clerk Maxwell</em>, p. 341, from the item <code>lifeofjamesclerk00campuoft</code>, leaf 381: the letter \"To C. H. Cay, Esq. Glenlair, 5th January 1865\" with \"I set Prof. W. Thomson a prop. ...\", the sketch of lines \"so that the ultimate reticulations shall all be squares\" and the start of a sketch of disks. The letter says that Maxwell set the problem and that Thomson solved it \"on Jan 3, in the railway from Largs\"; it does not say that the problem is the edge problem of the lecture. (2) William Thomson, a photograph signed \"Yours very truly William Thomson\" and dated \"[1852]\" (the date is in brackets and is not certain; 13 years before the letter), from S. P. Thompson, <em>The Life of William Thomson</em> (London, 1910), item <code>lifeofwillthom01thomrich</code>, leaf 267; the same file as in chapter 19. Public domain by age (Thomson died in 1907, the print is of 1910 and Thompson died in 1916)."),
 ("img-life-p318", "AFTER:22.244", ["life-1882-p318-stoker.jpg"],
  "The garret experiments in the account of 1882. <em>Life of James Clerk Maxwell</em>, p. 318, from the item <code>lifeofjamesclerk00campuoft</code>, leaf 358: the experiments on the viscosity of gases, with the words \"Mrs. Maxwell acted as stoker\". An account of 1882 and not a document of the time (type R); the page gives no month and no year for the experiments. Public domain by the date of the print."),
 ("img-phil-trans-156-values", "AFTER:22.303", ["phil-trans-156-1866-p263-values.jpg", "sci-papers-2-1890-errata-leahy.jpg"],
  "The value of (&pi;/2)r<sup>4</sup> in the lecture, and the erratum of 1890. (1) <em>Philosophical Transactions</em> 156, p. 263 (leaf 278), from the item <code>per_abstracts-of-the-papers-printed-in-the-philoso_1866_156</code>: \"The actual value of (&pi;/2) r<sup>4</sup> for each surface in inches=1112.8\", \"The value of I in inches and grains was 175337\" and the table of the five arrangements. (2) <em>The Scientific Papers</em>, vol. 2, the Errata, from the item <code>scientificpapers02maxwuoft</code>, leaf 10: the note of Mr Leahy of Pembroke College, that (&pi;/2)r<sup>4</sup> = 1112.8 \"should be 1220.8\" and that the values of A \"should therefore all be increased by 108\". The printed 1112.8 is 0.9115 of the 1220.83 that the printed diameter gives. The erratum is a page of the editor of 1890 (type R); the first printing of 1866 has no erratum. Public domain by the date of the prints."),
 ("img-phil-trans-156-tables", "AFTER:22.306", ["phil-trans-156-1866-p266-tables.jpg"],
  "The tables of the experiments. <em>Philosophical Transactions</em> 156, p. 266 (leaf 281), from the item <code>per_abstracts-of-the-papers-printed-in-the-philoso_1866_156</code>: Tables II, III and IV, the line \"Final result mu = .00001510 (461 + theta) with probable error 0.36 per cent\" and the twelve differences L - L' of Table IV. Table IV is the test of the density; the differences +167, -118, +279, ... stand in its last column. Public domain by the date of the print; the scan has no licence field."),
 ("img-annalen-115", "AFTER:22.361", ["annalen-115-1862-p1-clausius-head.jpg"],
  "The first page of the paper of Clausius. <em>Annalen der Physik und Chemie</em> 115, no. 1 (1862), p. 1, from the item <code>sim_annalen-der-physik_1862_115_1</code>, leaf 12: \"I. Ueber die Waermeleitung gasfoermiger Koerper; von R. Clausius.\" (translation by this book: \"I. On the conduction of heat of gaseous bodies; by R. Clausius.\"). The first paragraph names Jochmann. The scan has black margins and the show-through of the next page; it is not the Zenodo copy, which has a CC0 mark. Clausius died in 1888; public domain by the date of the print."),
 ("img-clausius-1865", "AFTER:22.361a", ["clausius-1865.jpg"],
  "Clausius, about 1865. A carte-de-visite photograph of Clausius standing beside a column with a hand on a book; Commons file with the ETH-Bibliothek record Portr 08873, photographer J. Keller as the library gives it, the same file as in chapters 17 and 18. The identity and the date are those of the library entry; the sitter is 43 years old in 1865, three years after the paper of 1862. Public domain tag of Commons, as used in chapters 17 and 18."),
 ("img-life-p335", "AFTER:22.367", ["life-1882-p335-campbell-letter-head.jpg", "life-1882-p336-clausius-sentence.jpg"],
  "The letter to Campbell of Monday 21 April 1862. <em>Life of James Clerk Maxwell</em>, from the item <code>lifeofjamesclerk00campuoft</code>. (1) P. 335 (leaf 375): the head \"To Rev. Lewis Campbell. 8 Palace Gardens Terrace, Kensington, W., 21st April 1862\". (2) P. 336 (leaf 376): \"Hr. Clausius of Zurich, one of the heat philosophers, has been working at the theory of gases ... has found some cases in which he and I don't tally, so I am working it out again.\" The same page holds the head of a letter to Fleming Jenkin of 27 August 1863, on another subject. A letter of Maxwell (died 1879) in a print of 1882; public domain by the date of the print."),
 ("img-phil-trans-157-head", "AFTER:22.421", ["phil-trans-157-1867-p49-head.jpg"],
  "The head of the paper of 1866. <em>Philosophical Transactions</em> 157 (1867), p. 49, from the item <code>per_abstracts-of-the-papers-printed-in-the-philoso_1867_157</code>, leaf 62: \"On the Dynamical Theory of Gases. By J. Clerk Maxwell, F.R.S. L. &amp; E.\" and \"Received May 16,--Read May 31, 1866\". The note of March 7, 1867 at the foot concerns the elasticity of glass (the experiments of Everett), not the theory of gases; section 22.9 reads it. The item has no licence field; public domain by the date of the print; Maxwell died in 1879."),
]


def block(fid, imgs, cap, n):
    tags = "".join(f'<img src="img/{f}" alt="{I[f][2]}" style="flex:{I[f][0] / I[f][1]:.3f}">' for f in imgs)
    return f'<figure id="{fid}" class="fig gallery">\n{tags}\n<figcaption><strong>Fig. 22.{n}.</strong> {cap}</figcaption>\n</figure>\n'


def main():
    text = P.read_bytes().decode("utf-8")
    lines = text.split("\n")
    placed = [f for f in I if (IMG / f).exists()]
    assert sorted(placed) == sorted(I), ("image list differs from the folder", sorted(set(I) ^ set(placed)))
    used = [f for _, _, ims, _ in FIGS for f in ims]
    assert sorted(used) == sorted(I) and len(used) == len(set(used)) == 22, "each image once"
    ins, order = [], []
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
            at = next(i for i in range(a + 1, len(lines)) if re.match(r"\*\*\(22\.|#{1,4} |<figure|\[\^", lines[i]))
        ins.append((at, n, block(fid, imgs, cap, n)))
    for at, n, b in sorted(ins, reverse=True):
        lines[at:at] = b.rstrip("\n").split("\n") + [""]
    P.write_bytes("\n".join(lines).encode("utf-8"))
    print(f"{len(ins)} figure blocks inserted; {len(FIGS)} in all")


if __name__ == "__main__":
    main()
