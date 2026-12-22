STATUS: COMPLETE

# Chapter 34, review B3 (history of 34.7-34.8, thread, page)

**Verdict: the sources of 34.7 and 34.8 hold in what was checked; one repair pass is enough. Blocking: 4. Non-blocking: 10.**

Line numbers: section file first, then chapter34.md. Nothing but this file was changed.

## Blocking

### B1. Fig. 34.42: the caption names numbers that the page does not show
Lines: ch34/img/MANIFEST.md:76 (proposed caption); chapter34.md:2182-2183 (alt text and caption).
Wrong: "The atomic numbers in the Annalen (p. 564)." The page is the first page of the paper. It shows the title, Boltzmann's relation and R = 8,31·10⁷. It shows no number of molecules, no mass of an atom and no charge; these are on pp. 565-566. "Atomic numbers" also means the ordinal number of an element.
Source: img/annalen-1901-p564-constants.jpg, viewed.
Replacement (caption and alt text):
> **Fig. 34.42.** The first page of Planck's paper on the elementary quanta in the *Annalen*, with Boltzmann's relation and the gas constant (p. 564).

### B2. 34.8: Drude did not measure silver
Lines: ep348.md:184; chapter34.md:2133.
Wrong: "2.6 percent below Drude's measured $4{,}42\cdot10^{-7}$".
Source: Drude, Ann. (4) 1, p. 577: the measurements on silver are those of Jaeger and Diesselhorst; Drude computes α/e = 4,42·10⁻⁷ from them.
Replacement:
> The quotient $\alpha/e$ needs no charge of Thomson's. Planck's numbers give $4.31\cdot10^{-7}$, 2.6 percent below the $4{,}42\cdot10^{-7}$ that Drude computes from the measurements of Jaeger and Diesselhorst on silver; Planck does not print this comparison.

(The rest of the paragraph stays.)

### B3. Chapter head: the order of January and of the numbers is wrong
Lines: CH34-FRAME.md:15; chapter34.md:13.
Wrong: after "In January 1901 the size of the parts follows from the displacement law" the head says "The two constants then get numbers". The numbers were given on 14 December 1900 (34.7, 34.8; end of 34.6: "and so did the talk of December"). The next sentences also say "So a measurement ... gives the mass of an atom", which leaves out the premise that 34.7 and 34.8 say is needed, and "that number" has no number before it.
Source: Verhandlungen 2, pp. 239, 241, 244.
Replacement:
> The two constants get numbers from two measurements on black bodies, already in the talk of December. One of them stands in the entropy of the resonators where the entropy of a gas has the gas constant for one molecule. If the two are one constant, a measurement of heat and wavelength gives the mass of an atom. The last section compares the number of molecules that follows, and the charge that follows from it, with the numbers that others had found.

### B4. Chapter head: in March 1900 Planck did not have the gap
Lines: CH34-FRAME.md:5; chapter34.md:3.
Wrong: "In March 1900 Max Planck had a relation, a rule and a gap. ... The gap is the entropy $S(U)$ itself." In March 1900 Planck had fixed the entropy with a premise on n resonators, and Wien's law stood on it. Planck put that premise in doubt on 19 October 1900.
Source: chapter33.md, Consequence of §33.9 (lines 2229-2239): "With it the entropy of a resonator was open again. ... That is the question of 19 October 1900".
Replacement:
> In October 1900 Max Planck had a relation, a rule and a gap. The relation gives the density of cavity radiation of one frequency from the mean energy $U$ of a small resonator of that frequency (33.421). The rule is the definition of temperature: $1/T$ is the slope $dS/dU$ of the entropy of the resonator. The gap is the entropy $S(U)$ itself. The second law asks that it be concave and does not say more. In March 1900 Planck had fixed it with a further premise on $n$ resonators, and on 19 October Planck put that premise in doubt (§33.9).

## Non-blocking

### N1. 34.8 comparison: Richarz is left out of the independent numbers
Lines: ep348.md:206; chapter34.md:2155.
Wrong: "the printed numbers are Meyer's from gas theory and Thomson's charge". Richarz's 1,29·10⁻¹⁰ also uses no k (the table above it: "an assumed 10²⁰ molecules per cm³").
Replacement:
> As determinations independent of Planck's $k$, the printed numbers are Meyer's from gas theory, Richarz's from an assumed number of molecules and Thomson's charge; the two of Drude inherit the latter.

### N2. 34.8: "had not been made" has no support
Lines: ep348.md:206; chapter34.md:2155.
Wrong: "The test by “more direct methods” that the print asks for had not been made." No source says so, and Thomson's charge, which Planck cites, is a measurement by another method.
Replacement:
> The print asks for a test by “more direct methods” and does not name them.

### N3. 34.8: the Nobel lecture is not named, and Planck's explanation about k is left out
Lines: ep348.md:210 and :218; chapter34.md:2169 and :2177.
Source: Physikalische Rundblicke, p. 148 (head: "Nobel-Vortrag ... am 2. Juni 1920") and p. 156. The quoted sentence on k goes on: "ein eigentümlicher Umstand, der wohl dadurch zu erklären ist, daß Boltzmann, wie aus gelegentlichen Äußerungen von ihm hervorzugehen scheint, gar nicht an die Ausführbarkeit einer genauen Messung der Konstante dachte."
Replacement 1 (first words of line 210):
> What is known of Boltzmann's view of the work comes from Planck. Twenty years later, in the Nobel lecture of 2 June 1920 on the origin of quantum theory, Planck recalled an answer to a paper that Planck had sent.

Replacement 2 (insert in line 218 after "in this book's translation).", before "And it says"):
> The sentence goes on to explain this, as probable: from occasional remarks, Boltzmann seems not to have thought that an exact measurement of the constant could be carried out.

### N4. 34.8 Consequence drops the condition on the Meyer finding
Lines: ep348.md:222; chapter34.md:2186.
Part 7 rests the finding on the English translation and on Kangro; the German p. 337 was not opened.
Replacement:
> On the evidence of the English translation of Meyer's book and of Kangro's note, the agreement claimed in the print rested on a number that had been misread.

### N5. 34.7: the other error sources that Kurlbaum examined are not told
Lines: ep347.md:95 (add after the paragraph at :99); chapter34.md:1710.
Source: Ann. 65, pp. 754-755: temperature difference inside a bolometer strip (below 1 percent of the difference to the surroundings), carbon dioxide of the room air (negligible), diffuse reflection at the diaphragms (tested by changing the distance; none perceptible). A reader can take "a doubt about the receiver" for the only source examined.
Replacement (added sentence):
> On pp. 754 and 755 the paper also examines the spread of temperature inside a strip of the bolometer, absorption by the carbon dioxide of the room air and diffuse reflection from the diaphragms, and finds each negligible or not perceptible.

### N6. "Not found": the line on 0,0731 reads as a denial of the correction of 1912
Lines: END-MATTER.md:114; chapter34.md:2303.
34.7 part 9 reports a printed correction of σ. The line means the arithmetic slip of part 3.
Replacement (first clause):
> No printed correction of the arithmetic behind Kurlbaum's 0,0731 was found (the correction of 1912 concerns the blackness of the bolometer, §34.7),

### N7. Thread: the question of 34.7 is asked twice in a row
Lines: ep346.md:233; chapter34.md:1610.
34.6 ends with "How do two measured numbers give $h$ and $k$, and how well?", and the Question box of 34.7 repeats it word for word.
Replacement (end of the paragraph):
> The argument gives them no numbers. The paper takes them from two measurements on black bodies, and so did the talk of December. The next section follows those two measurements.

Also in the head (CH34-FRAME.md:13; chapter34.md:11): "The answer comes in the opposite order" follows a question that asks first for the entropy and then for the count, and the answer keeps that order. Replace with "The answer comes with the formula first and the count after it." Replace "In December Planck finds a count" with "In December Planck presents a count" (the day of the finding is not shown).

### N8. Two captions say more or less than the picture
Fig. 34.36 (code/ch34/add_figures.py:145; FIGURES.md:114; chapter34.md:2054): the drawing shows "charge of a gram-ion, 9654 emu". Planck does not print this number (34.8 part 5). Replacement:
> Modern reconstruction. From the k of radiation to the constants of atoms, with the input that each step takes from outside radiation. The print does not give the charge of a gram-ion; 9654 is supplied in this book.

Fig. 34.27 (img/MANIFEST.md:56; chapter34.md:1354): "Planck's law in the Annalen". The page shown (p. 553) is the title and introduction; it prints no law. Replacement:
> The first page of Planck's paper on the law of distribution (*Annalen*, January 1901, p. 553).

### N9. Page at 390 px: eight formulas hide part of the formula itself
Measured with column width 352 px. 51 of 120 displays scroll, by 2 to 101 px. In 50 of them the equation number is partly or fully outside the column until the reader scrolls. In these 8, symbols of the formula are cut too:

| Formula | Body cut off (px) | What is cut | ep file line / chapter line |
|---|---|---|---|
| (34.245) | 4 | last bracket of (N+P−1) | ep345.md:94 / 1119 |
| (34.253) | 16 | right fraction (N+P)/(P+1) | ep345.md:250 / 1280 |
| (34.254) | 10 | right binomial | ep345.md:267 / 1302 |
| (34.304) | 18 | (N+P) at the end of line 1 | ep346.md:74 / 1426 |
| (34.311) | 8 | U/ν | ep346.md:218 / 1585 |
| (34.378) | 9 | last digit of 0.9509 | ep347.md:283 / 1904 |
| (34.421) | 16 | the result 6,175·10²³ | ep348.md:24 / 1948 |
| (34.424) | 8 | last ln 𝔓 | ep348.md:52 / 1976 |

Replacements (body between the $$ lines; each was typeset in the built page at 390 px, width 127 to 207 px, no MathJax error):

```
(34.245) \begin{gathered}\frac{N(N+1)\cdots(N+P-1)}{1\cdot2\cdots P}\\=\frac{(N+P-1)!}{(N-1)!\,P!}.\end{gathered}\tag{34.245}
(34.253) \begin{gathered}\ln\mathfrak R(P+1)-\ln\mathfrak R(P)\\=\ln\frac{N+P}{P+1}.\end{gathered}\tag{34.253}
(34.254) \begin{gathered}\Pr(n)=\\\frac{\dbinom{N+P-n-2}{N-2}}{\dbinom{N+P-1}{N-1}}.\end{gathered}\tag{34.254}
(34.304) \begin{gathered}S_N=k\ln\mathfrak R\\=k\bigl[(N+P)\ln(N+P)\\{}-N\ln N-P\ln P\bigr].\end{gathered}\tag{34.304}
(34.311) \begin{gathered}\pi\sqrt{\frac{2U}{K}}\cdot\sqrt{2UL}\\=2\pi U\sqrt{\frac LK}=\frac{U}{\nu}.\end{gathered}\tag{34.311}
(34.378) \begin{gathered}\frac hb=\frac1{\zeta(4)}\cdot\frac{(\Delta M)_{1900}}{(\Delta M)_{1899}}\cdot\Bigl(\frac ra\Bigr)^4\\=0.9239\cdot0.9896\cdot1.0400\\=0.9509.\end{gathered}\tag{34.378}
(34.421) \begin{gathered}\omega=\frac kR,\\\frac1\omega=\frac Rk=6{,}175\cdot10^{23}.\end{gathered}\tag{34.421}
(34.424) \begin{gathered}\int\frac{dQ}{T}=\frac32\,\omega R\cdot\frac23\ln\mathfrak P\\=\omega R\ln\mathfrak P.\end{gathered}\tag{34.424}
```

The other 43 cut only space or the equation number.

### N10. Images: three files of img/ are not placed
The three Guttstadt plans (p137, p146, p148) are not on the page; FIGURES.md:124-126 gives the reason. PIPELINE W4 says to use every image once. The main session decides: keep the exception. No text change proposed. Note also that 34.7 has no picture of the Reichsanstalt, the institution of its first measurement.

## Page: the other results

- code/ch34/render_check.py --shots passed: 120 of 120 displays, 0 MathJax errors, 42 images, 0 broken; no scroll regions at 1400 px.
- A separate search of the rendered page found 0 MathJax error elements, 0 red elements and no raw TeX or markdown in the text, at 1400 and 390 px.
- All 120 displays were viewed at both widths on contact sheets: no red code, no overlap. (34.123) is tight between its two lines and still readable.
- The 10 drawn figures: no label on a curve that hides data; text at 390 px is about 10 px high and readable.
- Tables at 390 px: 10 of 30 scroll, by 29 to 256 px (the largest: two tables of 34.4, +254 and +256; the two of 34.7, +104 and +141).
- No caption speaks of copyright. No ground for public domain in MANIFEST.md was found to be of a forbidden kind; the Thomson portrait and the Academy page of Fig. 34.20 each carry the main session's recorded decision.

## Checked and found correct

- Note numbers: 34.8 has 20 notes and 22 marks; each mark leads to the note that belongs to it (read one by one). 34.7 has 19 notes and 23 marks. chapter34.md has no mark without a note and no note without a mark.
- Kurlbaum 1898 (pp. 746, 751-755, 759, 760): date of receipt, quotations, areas, resistances, the eight readings and mean 1,277, voltage, "about 1 percent" blackness, σ = 5,32·10⁻¹², S₁₀₀−S₀ = 0,0731, table of observers. The text reports the disagreement of the two printed numbers correctly.
- Kurlbaum 1912 (p. 580): both quotations, date; the later values are marked as this book's.
- Lummer and Pringsheim, p. 176: 2940; 10,25 μ at 287 degrees.
- Planck, Verhandlungen pp. 242, 244, 245; Annalen pp. 562, 564, 565, 566: quotations word for word, numbers, footnotes, date of receipt 9 January 1901.
- Meyer, English translation, pp. 333 and 335; Kangro, note 45, p. 59; Drude, pp. 577-578; Richarz, p. 397; Thomson, p. 543. The text says that the German p. 337 was not opened.
- Boltzmann's answer: the quotation from the lecture is word for word. The edition of 1994, Part II, No. 570, was opened on its page image for this review: a bracketed summary with no text of the letter, inferred from Planck's words, placed by the editor at the beginning of 1901 in Leipzig. The note says that date and title are inferences.
- The minute of 3 May 1901: the two quoted entries and the date.
- "Boltzmann never introduced k": quoted word for word, and marked as Planck's later remark.
- Thread: each section starts where the one before ends (34.1-34.8), and the end of 34.8 is taken up by the head of Chapter 35. Apart from N7 no retelling that needs a change was seen.

## Not checked

- German p. 337 of Meyer's book; Annalen p. 563; Verhandlungen pp. 239-241 against the text of 34.7 and 34.8 (other sections); Kurlbaum pp. 747-750 and 756-758.
- The thread pass read heads, situations and consequences and searched for repeated facts; it was not a full second reading of 34.1-34.6.
- Sources of captions and figures of 34.1-34.6 beyond what the picture itself shows.
- Print view of the page, and browsers other than Chrome.
