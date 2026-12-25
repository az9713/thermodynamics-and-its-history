> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`fddae7f`](https://github.com/az9713/thermodynamics-and-its-history/blob/fddae7f/ch26/chapter26.md). See the [repaired rewrite at `244dee8`](https://github.com/az9713/thermodynamics-and-its-history/blob/244dee8/ch26/chapter26.md) before acting on these findings.

STATUS: COMPLETE
Verdict: not ready. Two blocking items (7: equation (26.426) is van der Waals's, not this book's; 9: Onnes's b = 0.0007 is the isotherm value, not the liquid value). Fix both, then the text of 26.5 to 26.8 is sound on the sources checked.
Blocking: 2. Non-blocking: 15.

# Chapter 26, Sections 26.5 to 26.8, head and "Not found": review B2 (history and sources)

## Section 26.5

Checked against page images: thesis pp. 57, 59, 75, 77, 78, 80 to 82, 84, 86, 88, 89, 92, 96, 108, 110, 111, 121; Nobel lecture (English) pp. 256 to 258; Les Prix Nobel 1910 p. 6 (German). The quotations, table values and the priority statement of p. 80 agree. The print fault on p. 82 (stray a^2 under the root) is described correctly. The p. 96 figure a/(3b)^2 = 80 recomputes.

**1. Non-blocking.** ep265.md:285; chapter26.md:2040 (with notes 265-29, 265-30: ep265.md:487, 489; chapter26.md:3804, 3806).
Wrong: "he gave (3/√2)b_g; the print shows 2.125 b_g". The cited English edition p. 258 prints "(3/2) b_g = 2.125 b_g". The German print (Les Prix Nobel en 1910, p. 6) prints (3/√2) b_g = 2,125 b_g. A reader who opens the cited page does not find what the text says.
Replacement: "In the same lecture he gave $(3/\sqrt2)\,b_g=2.125\,b_g$ (so the German print; the English edition misprints the fraction as $3/2$), where $3/\sqrt2=2.121$."
Add to note 265-30: "The German text, J. D. van der Waals, “Die Zustandsgleichung der Gase und Flüssigkeiten”, *Les Prix Nobel en 1910*, p. 6, prints the root."

**2. Non-blocking.** ep265.md:119; chapter26.md:1869.
Wrong: "on that page he used the measured critical temperature instead of his own" states a choice. p. 84 says only that 31 degrees is what Andrews called the critical temperature.
Replacement: "on that page he named Andrews's critical temperature of 31 degrees, not the value that his constants give.[^265-6]"

Not checked: the Joule and Thomson papers of note p. 108 (the text reports the thesis faithfully).

## Section 26.6

Checked against page images: Thomson letters of 1874 (Larmor, Collected Papers pp. lxxi to lxxiii); Maxwell, Nature 10 pp. 478 to 480; Horstmann p. 199; Berichte 7 p. 1455; Nature 15 pp. 455, 456, 499, 500; Andrews 1875 p. 392; Maxwell to Andrews, Memoir pp. liv, lv; Andrews 1886, Scientific Papers pp. 461 to 471; Maxwell, Nature 11 p. 359. All quotations and table values agree. The nitrogen test numbers (3 : 4 mixture, 283.9 atm, 7.6 degrees, 1/378, Table II, 13.9 percent) agree.

**3. Non-blocking.** ep266.md:5; chapter26.md:2193.
Wrong: "to his natural philosophy class". The letter has "to the Nat. Phil. Class"; the class was not Bottomley's.
Replacement: "He was glad that the experiments had succeeded and that Bottomley had been able to show the liquefaction of carbonic acid to the natural philosophy class."

**4. Non-blocking.** ep266.md:232; chapter26.md:2440.
Wrong: "He closes by saying". The review does not close there; a paragraph on capillarity and on Bosscha's observation of tobacco smoke follows (p. 480).
Replacement: "Near the end he says that to van der Waals alone “are due the suggestions which led me to examine the theory of virial more carefully”."

**5. Non-blocking.** ep266.md:287; chapter26.md:2505.
Missing restriction: Andrews states the first conclusion for mixtures of nitrogen and carbonic acid.
Replacement: "Andrews drew four conclusions. The first two are: in mixtures of nitrogen and carbonic acid the law of mixtures “as enunciated by Dalton” is widely departed from at high pressures, and is probably strictly true only for perfect gases; and “the critical point of temperature is lowered by admixture with a permanent gas.”"

Not checked: BA report of 1874 (machine text only), Mendeleev's §20 table, Goloushkin, the Russian transcription.

## Section 26.7

Checked against page images: thesis pp. 82, 83, 121 to 124; Theory of Heat 1871 p. 125, 1875 pp. 125, 126 (the third edition in machine text only); Maxwell, Nature 11 pp. 357 to 359; Clausius pp. 337, 348, 354 to 357; Roth 1881 pp. 92, 125; Andrews 1875 pp. 384 to 386; Lekner p. 161. The quotations, dates and the priority statements (Maxwell 1875 first, Clausius 1879) agree.

**6. Non-blocking.** ep267.md:31; chapter26.md:2545.
Wrong: "The reason that he gives is a fact about surfaces" presents it as the only reason. p. 122 has "Vooral sedert", especially since.
Replacement: "The reason that he stresses is a fact about surfaces."

Not checked: second edition of Theory of Heat, pp. 183 to 188 of the first edition, Clausius p. 353, Lekner's equations (7) and (11) to (14), Regnault's own page.

## Section 26.8

Checked against page images: Physical Memoirs 1, pp. 452 to 462. The quotations, data, worked examples and ratios of the 1880 tests agree with the print.

**7. Blocking.** ep268.md:284 (note 268-10), text at ep268.md:99; chapter26.md:3942, text at 3114.
Wrong: "The equation (26.426) and the relation for the vapor pressure are this book's." Van der Waals printed equation (26.426). p. 456 puts p = εp₁, T = mT₁, v = n(v₁+β) − β and gets (ε + 3/(mn²))(3n − 1) = 8m, which is (26.426) with n = w_r. The equal areas for it follow at the foot of p. 456, and the reduced propositions on p. 457. A reader would credit van der Waals's result to this book.
The same note says "The page does not say with what the curves fail to coincide." p. 457 says it: "the reduced border-curves for all bodies are similar, though not coincident". The curves of all bodies coincide in n; in the volume as a multiple of b + β they differ by a shift that depends on β.
Replacement of note 268-10 after the page link: "Equation (26.426) is printed on p. 456 with n for w_r. On p. 457 the curves of all bodies are called similar, not coincident, when the volume is a multiple of b + β; they coincide in n, and differ in v/(b+β) by a shift that depends on β (this book's explanation). The relation for the vapor pressure in terms of π is this book's."
Replacement in the text, "In the translation he concludes that ...": "In the translation he prints (26.426) and concludes that the reduced boundary curves of all bodies under Clausius's equation are “similar, though not coincident, when the volume is expressed as a multiple of $b+\beta$”, his $b$ being Clausius's $\alpha$.[^268-10]"

**8. Non-blocking.** ep268.md:19; chapter26.md:3034.
Incomplete premise: p. 453 has "bodies which are not subject to peculiar conditions, such as dissociation, and the molecules of which therefore may be supposed to move independently".
Replacement: "For bodies that are not subject to dissociation and the like, and whose molecules may therefore be supposed to move independently, the boundary curve “must have the same equation for all bodies, but with different constants for different bodies. And these constants could only be those we denote by $a$ and $b$.”[^268-5]"

**9. Blocking.** ep268.md:190, 207, 209 to 218; chapter26.md:3220, 3237, 3239 to 3248.
Wrong: the text gives Onnes's b = 0.0007 as the value from the liquid. p. 184 reads: the low density "gives also a considerably higher value of b than can be derived from the isotherms at — 252°.72 and — 258°.82 now that the points mentioned in § 1 have been determined, viz. about 0.0007 provisionally. The value of b which follows from the liquid state is about double the value of b which was expected [viz. 0,0005], and was assumed in the calculations ...".
The first sentence is ambiguous alone: "viz. about 0.0007" can name the liquid value or the isotherm value. Two checks favor the isotherm value. (1) 0.0007 is 1.4 times 0.0005, which is not "about double". (2) p. 184 says that "from the high value of b" follows p_c = 2 or 3 atm. By (26.427), with T_c of 5 to 6 K, b = 0.001 gives 2.3 to 2.7 atm; b = 0.0007 gives 3.3 to 3.9 atm. 2 to 3 atm needs b of 0.0008 to 0.0014. So the "high value" is about 0.001, not 0.0007. The ratio 1.4, "close to his 0.0007" and "no single pair of constants reproduces all" rest on the other reading. With a = 0.00005, b = 0.0008 gives T_c = 5.1 K and p_c = 2.9 atm, inside his statements.
The replacements below give this book's reading and say so. Onnes prints no figure 0.001.
Replacement, table row: "| $b$ from the isotherms | inferred | about 0.0007 | “provisionally” |" and a new row "| $b$ from the liquid | inferred | “about double” the expected 0.0005, that is about 0.001 (this book) | none printed |".
Replacement, density paragraph, from "so that": "so that $b=0.00072$. With $4.3/5.2$ the result is $0.00074$. He does not print this calculation. His own value from the liquid is higher: “about double” the expected $0.0005$, which this book reads as about $0.001$; the $0.0007$ that he prints is read here as the value from the isotherms." (The last sentence of the paragraph on the ratio 5.7 stays.)
Replacement, the paragraph "The two states do not agree" with (26.429):
"**The two states do not agree.** He notes that the liquid gives a considerably higher $b$ than the isotherms of $-252.72$ and $-258.82$ °C give. This book reads his figure of about $0.0007$, “provisionally”, as the isotherm value, and the liquid value, “about double” the expected $0.0005$, as about $0.001$.[^268-33] With $a=0.00005$, the formulas $T_c=8a\cdot273/(27b)$ and $p_c=a/(27b^2)$ give
$$\begin{gathered}T_c=5.8\ \text{K},\ p_c=3.8\ \text{atm for }b=0.0007,\\T_c=4.0\ \text{K},\ p_c=1.9\ \text{atm for }b=0.001.\end{gathered}\tag{26.429}$$
His critical temperature, not much above 5 K, and his pressure of 2 or 3 atm lie between the two. The paper itself says that these quantities must be measured further before definite conclusions may be drawn.[^268-33] The unit of $a$ and $b$ is not restated on the page, and this book has taken it to be the normal volume with pressure in atmospheres."
Note 268-33 stays.

**10. Non-blocking (important).** ep268.md:105; chapter26.md:3120.
Missing fact that changes the reading: "Clausius's value of 6 and his own value of 3 are to be compared with that" lets the reader take Young's value as support for Clausius's form. On the same page (Les Prix Nobel en 1910, p. 6) van der Waals rejects that: the value does not follow from a change of a with temperature, but only from the change of b with volume.
Replacement: "Clausius's value of 6 and his own value of 3 are to be compared with that. Van der Waals added that, in his view, the value does not come from a change of $a$ with temperature, as in Clausius's form, but only from the change of $b$ with volume.[^268-11]"

**11. Non-blocking.** ep268.md:250; chapter26.md:3285.
Omitted: p. 1 of the 1913 lecture names "insbesondere durch das Gesetz der übereinstimmenden Zustände", which is the subject of this section.
Replacement: "Onnes said in his own Nobel lecture of 11 December 1913 that what gave the Leiden work its own character from the start was that he let himself be guided by the theories of van der Waals, in particular by the law of corresponding states."

Also checked in 26.8 and in agreement: Onnes Communication 108, pp. 168 to 185 (every quotation, the times of 10 July, the figures of the table except item 9); Nobel lectures 1910 (German pp. 4 to 6, English pp. 262 to 265) and 1913 (pp. 1, 17); Kox (machine text); thesis p. 92. Not checked: the three web pages that date the photograph, the Album Academicum, Snelders.

## Chapter head, "Not found", figures

Checked: the head (persons, places, years, question, the two tables, notation), "Not found", the captions of Figs. 26.25 to 26.45, and the rights entries of ch26/img/MANIFEST.md (read, not re-verified on the source pages). No working names and no British spelling found outside quotations in the reader text of 26.5 to the end.

**12. Non-blocking.** END-MATTER.md:136; chapter26.md:3439.
Wrong: "Pages 383–384, 386–387 and 389–391 of Andrews's *Scientific Papers* were not opened." Note 267-16 cites pp. 384 and 386 as page images, and both show what the note says (checked).
Replacement: "Pages 383, 387 and 389–391 of Andrews's *Scientific Papers* were not opened."

**13. Non-blocking.** ep268.md:180; chapter26.md:3210.
Wrong: "three archives date it". The sources in note 268-29 are one laboratory archive, a university history page and a library article.
Replacement: "three sources date it 1908, 1909 and 1911, so it cannot date anything."

**14. Non-blocking.** ep268.md:292; chapter26.md:3950.
Wrong: note 268-14 marks the Nobel lecture of 1910 on van der Waals's own earlier expectation as Type D. It is a recollection, and note 265-29 marks the same passage as Type R.
Replacement: "[^268-14]: Type R." followed by the rest of the note unchanged.

**15. Non-blocking.** ep268.md:160; chapter26.md:3180.
Wrong: "The evening before". p. 179 says only "on July 9th".
Replacement: "On 9 July the stock of liquid air had been raised to $75$ liters and the apparatus checked, exhausted and filled."

**16. Non-blocking.** FIGURES.md:196; chapter26.md:3025.
The caption says "the university building" about 1875. The Athenaeum became the university in September 1877 (Kox, the source of note 268-2). The Stadsarchief record was not opened.
Replacement: "Fig. 26.40. Courtyard of the building at the Oudemanhuispoort, a building of the University of Amsterdam, photographed about 1875, before the university was founded in 1877. Photograph by A. T. Rooswinkel."

**17. Non-blocking.** CH26-FRAME.md:5 and 7; chapter26.md:3 and 5.
The head omits years and a place that the chapter uses: the Andrews paper of 1886, Onnes's lecture of 1913, and Edinburgh in the title of §26.3.
Replacement: "**Years.** 1822, 1861–1863, 1869–1877, 1879–1881, 1886, 1908, 1910 and 1913." and "**Places.** Belfast, Edinburgh, London, Bonn, Heidelberg, St Petersburg, Leiden and Amsterdam."

## Scope of this review

Also checked: thesis p. 96 (the page prints 24 atm for air, the constants give a/(3b)^2 = 80; the text states both numbers); thesis p. 86 (prints both 32°,5 and t = 30,9, as Fig. 26.27 says); Andrews's table of seven pressures against p. 385; the Maxwell quotation "by means of a model" (Nature 11 p. 359); US spelling in the reader text from §26.5 on, by a word list (British forms only inside quotations).
Sections 26.5 to 26.8 do not cite a paper of Andrews of 1876; the nitrogen test is cited from 1875 and 1886. The 1876 lecture belongs to §26.1, which is not mine.
Not checked: ep267.md parts 5 to 11 were read through a keyword filter only, apart from the items above; the computed tables and formulas are left to the science review. FIGURES.md captions were not compared (the captions in chapter26.md were). Image rights were read in MANIFEST.md, not re-verified at the sources. No page of dwc.knaw.nl was opened.

STATUS: COMPLETE
