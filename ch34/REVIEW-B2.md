STATUS: COMPLETE

# Chapter 34, review B2. History and sources, sections 34.4 to 34.6, with notes, captions and images

**Verdict: not ready until B1 and B2 are corrected. Blocking: 2. Non-blocking: 14.**

Paths are relative to the book root. "Line" gives the section file first and `ch34/chapter34.md` second. "Image" means that I opened the page image in this review.

## 34.4 (ch34/ep344.md)

### Blocking

None.

### Non-blocking

**N1. c = 14,000 has no source and is called "a lower trial value".**
Line: ep344.md:231; chapter34.md:1000.
Evidence: neither print of Rubens and Kurlbaum (pages listed below) uses it in the comparison. Hettner's "etwa 14000" is a value of Wien's constant from short waves, not this trial.
Required replacement: "a lower trial value, $c=14{,}000$" becomes "a lower value chosen for this book, $c=14{,}000$".

Optional addition, for the main session to decide. The ranking of the two formulas depends on the constant. I ran the data of `code/ch34/ep344_five.py` over c in steps of 10: the median deviation of Planck's form is below the 3.0 percent of Lummer and Jahnke for c from 13,040 to 13,800. These values correspond to $\lambda_m T=c/4.965$ from about 2630 to 2780, against the 2940 that Lummer and Pringsheim measured, so the range does not show that Planck's formula fits better with the measured maximum. If the sentence is added after "about four or more.", add a check of the range to `ep344_five.py`:

> A constant between about 13,000 and 13,800 would put Planck's formula below 3.0 percent; it would place the maximum at $\lambda_mT$ of about 2630 to 2780, short of the measured 2940.

**N2. The quartz differences are given only as recomputed, not as printed.**
Line: ep344.md:198; chapter34.md:957.
Evidence: Annalen p. 665, Table III (image): at 800 observed 53,5 and Planck 50,3; at 1100 observed 102 and Planck 99,8. The printed differences are 3.2 and 2.2. The text gives 2.8 and 1.4.
Replacement for the last sentence of the paragraph:

> In the printed table the observed value exceeds Planck's by 3.2 units at 800 degrees absolute and by 2.2 at 1100; by this book's recomputation, by 2.8 and 1.4.[^344-21]

**N3. The figures that the reader sees are not the figures of the print whose reading is quoted.**
Line: ep344.md:186; chapter34.md:945. Figs. 34.17 and 34.19 are at chapter34.md:897 and :962.
Evidence: Sitzungsberichte p. 939 (image): Figs. 2 and 3 of 1900 draw Wien, Thiesen, Rayleigh and, in part, Lummer and Jahnke; Planck is not drawn, because it nearly coincides with the curve through the points. Annalen p. 663 (image): the figures of 1901 draw Wien, Thiesen, Rayleigh and Planck, and leave out Lummer and Jahnke for clarity.
Replacement for "The authors compare by the figures.":

> The authors compare by the figures. In the print of October the figures draw the formulas of Wien, Thiesen and Rayleigh and, in part, that of Lummer and Jahnke; Planck's is left out because it nearly coincides with the curve through the points. The figures shown here are from the print of 1901, which draws Planck's formula and leaves out that of Lummer and Jahnke.

**N4. Process wording in note 344-2.**
Line: ep344.md:240; chapter34.md:2436.
Replacement for "Read in extracts of a search, not as whole articles.":

> Only extracts of these entries were seen, not the whole articles.

## 34.5 (ch34/ep345.md)

### Blocking

**B1. The text says that the print would need an addition before one can speak of one resonator that holds n elements. The print itself writes the number of elements under each resonator.**
Line: ep345.md:289; chapter34.md:1324. Related: ep345.md:259; chapter34.md:1294.
Evidence: Verhandlungen p. 240 (image) puts under each resonator the number of energy elements that fall to it; the table gives 38 to resonator 2. Annalen p. 557 (image) says the same: "setzt unter jeden Resonator die Anzahl der ... auf ihn entfallenden Energieelemente". Whether this number is meant as the energy that the resonator has is the point on which historians disagree (§34.6, part 7). The sentence decides it.
Replacement for the last sentence at ep345.md:289:

> The step shows what is needed for a question that the prints do not ask: a probability for the number under one resonator. The talk writes such a number under each resonator (§3). Whether Planck meant it as the energy that the resonator has is a question on which historians disagree (§34.6, part 7).

Replacement for the second sentence at ep345.md:259:

> The count answers it if the figure under a resonator in the picture of §3, which the print calls the number of elements that fall to it, is taken as a property of that resonator, so that it makes sense to ask for the probability that it is $n$.

### Non-blocking

**N5. "They say nothing on the energies that one vibrating resonator can have" stands without the fact that limits it, and without a pointer to the disagreement.**
Line: ep345.md:78; chapter34.md:1098.
Replacement for that sentence:

> They state no rule on the energies that one vibrating resonator can have, although the picture of a complexion writes a whole number of elements under each resonator. Historians read this differently (§34.6, part 7).

**N6. A hedge of the print is lost.**
Line: ep345.md:295; chapter34.md:1330.
Evidence: Verhandlungen p. 243 (image): "kommt ... wohl nur auf eine Definition".
Replacement: "it comes to no more than a definition" becomes "it probably comes to no more than a definition".

**N7. Wien's criticism is stated as a fact, but the source is Planck's footnote. The Paris report was not opened.**
Line: ep345.md:299; chapter34.md:1334.
Replacement for "whose report to the Paris congress of 1900 had found":

> whose report to the Paris congress of 1900, as the footnote gives it, had found

**N8. The sentence on Planck's conjecture is garbled and loses its content.**
Line: ep345.md:15–19; chapter34.md:1025–1029.
Evidence: Verhandlungen p. 238 (image): "so vermutete ich, dass sich diese Grösse durch Einführung von Wahrscheinlichkeitsbetrachtungen, deren Bedeutung für den zweiten Hauptsatz der Thermodynamik Hr. L. Boltzmann zuerst aufgedeckt hat, in die elektromagnetische Theorie der Strahlung würde berechnen lassen müssen." The conjecture is that the entropy of a resonator could be calculated in this way.
Replacement from "Planck says that this was the conjecture" to "(this book's translation).":

> Planck says that this led to a conjecture: that the entropy of a resonator could be calculated by introducing into the electromagnetic theory of radiation those considerations of probability[^345-4]
>
> > “deren Bedeutung für den zweiten Hauptsatz der Thermodynamik Hr. L. Boltzmann zuerst aufgedeckt hat”,
>
> whose importance for the second law of thermodynamics Mr. L. Boltzmann had been the first to uncover (this book's translation).

**N9. "no one of the divided is named" is not clear English.**
Line: ep345.md:309; chapter34.md:1344.
Replacement: "Hettner names none of those who were divided."

## 34.6 (ch34/ep346.md)

### Blocking

**B2. The caption dates the printed law to January 1901. The issue was not out in January.**
Line: chapter34.md:1354 (Fig. 34.27); the caption text is in `ch34/img/MANIFEST.md:56`. Related: ep346.md:231; chapter34.md:1608.
Evidence: 7 January is the date of receipt (p. 563, image). The issue is No. 3 (image n2), and the editor's address on its contents leaf is Giessen (image n1). The same third issue of volume 4 (archive.org `sim_annalen-der-physik_1901_4_3`, machine text) ends with a note by E. Warburg signed "Berlin, im Februar 1901". So the issue appeared in February 1901 at the earliest. The wrapper (image n0) is too dark in this scan to show whether it prints a day of issue.
Replacement caption (also in MANIFEST.md):

> Planck's law in the Annalen (received 7 January 1901).

Replacement for the first sentence at ep346.md:231:

> The paper that the *Annalen* received on 7 January 1901, and printed in the third issue of that year's volume 4, set out the parts of the argument.

### Non-blocking

**N10. "The book starts from a theorem": the book lays the proposition down and does not prove it.**
Line: ep346.md:197; chapter34.md:1564.
Evidence: the book, p. 135 (image): "Einen allgemeinen strengen Beweis desselben zu liefern werden wir aber hier nicht versuchen."
Replacement for that sentence:

> The book puts at the head a proposition of which it says that it will not attempt a general proof: the entropy of a system in a given state depends only on the probability of that state, $S=f(W)$.

The heading "The logarithm is derived" then reads "The logarithm is derived from a proposition about entropy and probability."

**N11. "from the first line" is not exact.**
Line: ep346.md:54; chapter34.md:1406.
Evidence: the talk begins on p. 237 with the measurements; h enters with the count on pp. 239–240 (images).
Replacement: "In December the element had been $h\nu$ from the start of the count; here it has no value yet."

**N12. The heading pairs Berlin with the date of receipt. The paper was not received in Berlin.**
Line: ep346.md:1; chapter34.md:1348.
Evidence: p. 563 prints the date of receipt and no place; the editor of the *Annalen* was at Giessen.
Replacement: "## 34.6 Berlin, January 1901. The entropy of one resonator". The first sentence of the section gives the date of receipt.

**N13. "hold that the sources do not fix an answer" is not quite what Darrigol reports.**
Line: the paragraph "**Historians.**", ep346.md (part 7); chapter34.md:1553.
Evidence: Darrigol, pp. 7–8: Kangro, that Planck could not have been aware of the bearing of the assumption; Needell, that Planck left the behavior of one resonator undetermined; Galison, that the question was peripheral to Planck's concerns.
Replacement for "hold that the sources do not fix an answer, or that the question was not central for Planck":

> hold that Planck had not settled the point, or that it was not central to Planck's concerns

**N14. Two historians are named without forename or initials, the others with initials.**
Line: the same paragraph; chapter34.md:1553.
Replacement: at the first mention, "Thomas Kuhn" and "Allan Needell", as Darrigol and Gearhart print them.

## Seen, no change asked

- Annalen p. 553 says that the measurements of Rubens and Kurlbaum showed the failure of Wien's law "noch auffälliger" (more strikingly) and confirmed an earlier result of Beckmann; §34.6 leaves out both.
- Sitzungsberichte p. 935: the authors call the 10 percent of stray radiation at 600° a sufficient purity; §34.4 says that "the purification met a limit".

## The points of the task

1. **1900 and 1901 prints.** Tables I and II are the same in both (Sitzungsberichte pp. 940–941; Annalen p. 664). Table III (quartz) and its reservation are in 1901 only. The figures differ (N3). The wavelengths 24.0, 31.6 and the mean 51.2 micron are in the 1900 print, pp. 932–933.
2. **c = 14,000.** No source. It is this book's choice (N1).
3. **Five formulas and conclusion.** Wien, Thiesen, Rayleigh, Lummer and Jahnke, Planck. The conclusion of 1900, with "falls sie dasselbe leistet", is quoted exactly (p. 941). The 1901 sentence drops the condition, and the text says so correctly.
4. **14 December.** The quotations checked are exact. The exponents in the display on p. 242 stay unreadable between 3 and 8; note 345-15 says so correctly. I found no second scan.
5. **January 1901.** Receipt is correct. The date of print is wrong in the caption (B2). The new points against December (theorem withdrawn, definition, element left open, displacement law carried out) agree with the pages.
6. **Reality of the elements.** Part 7 gives the disagreement and takes no side. The positions agree with Darrigol's Table 1 (p. 6) and p. 19; the two quotations from Gearhart agree with pp. 173 and 207. One sentence in §34.5 decides the question without saying so (B1).
7. **Letter to Wood of 1931.** Not used in ep344 to ep346.

## Checked and found correct

- Sitzungsberichte 1900 (images, pp. 927, 929–942, 961): presentation by Kohlrausch; day of issue; quotations on pp. 931, 938 and 941; the five formulas and constants; wavelengths and weight; apparatus and stray-radiation numbers; every cell quoted from Tables I and II.
- Annalen (4) 4, pp. 649–666 (images of the pages cited): quotations on pp. 652 and 666; receipt 10 February 1901; notes on pp. 649 and 662.
- Verhandlungen 2, pp. 235 and 237–243 (images): the chair and the memorial words; all quotations in §34.5, including the essential point, the count, the core of the theory and the footnote on Wien; the table of 100 elements; the value of k.
- Boltzmann 1877, p. 391 (image): the binomial coefficient.
- Annalen planck paper, pp. 553–561 and 563 (images): title, the quotations, the premises, the receipt date.
- Book of 1906 (images, pp. 135–137, 152–157; the left half of p. 157 is faded and was read in the machine text): equations (201)–(203), the rows and the quotation on the individual resonator, the name of h, the ellipse construction and the quotation without the displacement law. The preface is dated "München, Ostern 1906" (machine text).
- Hettner, *Naturwissenschaften* 10 (machine text): the quotation and the remark on Beckmann.
- The recollection of 1943 in §34.4 agrees with the passage in the evidence report (machine text).
- Captions: the page numbers in Figs. 34.16, 34.20, 34.22, 34.23, 34.25, 34.29 and 34.32 agree with the pages read. The image files of Figs. 34.30 and 34.32 show the title page of 1906 and p. 154.

## Not checked

- Neue Deutsche Biographie (the site timed out) and the Catalogus Professorum: the dates on Rubens and Kurlbaum in §34.4.
- Not opened: the Paris reports of 1900, Beckmann's dissertation, Planck's paper of 1943, Rayleigh's footnote of 1902, the works of Klein, Kuhn, Needell, Galison and Kangro, and the letter to Wood.
- Boltzmann p. 373.
- The ledger rows and the evidence report were not compared row by row (only the passage of 1943 above).
- Image rights: I read `ch34/img/MANIFEST.md`, but did not test each license at its site and, apart from Figs. 34.30 and 34.32, did not open each image file against its caption.
