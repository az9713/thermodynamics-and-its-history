# Chapter 29 review repairs, sections 29.5 to 29.8

The repairs are in ep295.md to ep298.md, END-MATTER.md and code/ch29/ep295_affinity.py. chapter29.md is not reassembled.

## Review A2 (proofs and numbers)

All 2 blocking and 9 non-blocking items were confirmed and repaired.

| Item | Decision | Repair |
|---|---|---|
| B1 | Confirmed on the image of *Études* p. 147. | §29.5 gives the net fall at 95.6 °C (2¾ mm in 105 minutes) and compares it with the rates at 95.1 and 96.1. The script asserts the new numbers. |
| B2 | Confirmed: the difference of the two differentials is $\sum\nu_j(\ln c_j-1)\,di_j$. | §29.8 and Solution 29.8 state this term. |
| N1 | Confirmed: (29.197) is proved for ideal gases. | §29.5 says so. |
| N2 | Confirmed: $AR$ cancels, and $W_1=2T$ assumes $i=1$. | §29.7 lists $i=1$ and drops $AR=2$. |
| N3 | Confirmed: the expansion delivers work. *Zeitschrift* p. 495 prints "Arbeitsaufwand" (page image read). | §29.7 says both. |
| N4 | Confirmed: the sentence did not parse. | §29.7 names the two numbers. |
| N5 | Confirmed: the first equation of (29.386) repeats (29.374). | Removed from the display. |
| N6 | Confirmed: the section's letter is $\sigma$, and $J$ was missing. | §29.7 writes $1/(1000\sigma)$ and $\ell_{\rm f}/J$. |
| N7 | Confirmed by the stroke list of §29.8. | "of the first set" added. |
| N8 | Confirmed: 2.06 was not stated at that place. | §29.8 states it. |
| N9 | Confirmed: (29.437) is in activities. | §29.8 writes "activities". |

## Review A1, items in §29.5 (passed on by the writer of §§29.1 to 29.4)

| Item | Decision | Repair |
|---|---|---|
| A6, repeated at ep295.md:35 | Confirmed: (29.197) gives the sign of a slope and no rate. | §29.5 says that thermodynamics favors the first trace and that (29.197) says nothing about the rate. |
| A9, repeated at §29.5.8 | Confirmed: coexistence at a given pressure is equality of $G$. $F_1=F_2$ needs equal volumes or the neglect of $p\,(V_1-V_2)$. | The derivation of (29.261) and (29.262) is now in $G$ with $q=H_2-H_1$; the $F$ form is stated with its premise. |

Checks after A2: ep295_affinity.py, ep296_wall.py, ep297_constant.py, ep298_factor.py and solutions.py pass. chapter_checks.py on a preview: equations, notes, solutions and working names pass; the symbol check fails only on §§29.1 to 29.4, which are under repair by the other writer (last run: {'29.2': ['D'], '29.4': ['g']}). No equation-width check was run. The preview is rebuilt after Review B2.

Last run, after the two A1 items: ep295_affinity.py and every chapter_checks.py item pass on a new preview, the symbol check included.

## Review B2 (history): §§29.5, 29.8 and image captions

No blocking items. All 18 non-blocking items were applied; five replacements (5b, 5c, 5f, 8a, C4) were adapted.

| Item | Decision | Repair |
|---|---|---|
| 5a | Confirmed on *Études* p. 206. | "In his symbols". |
| 5b | Confirmed on pp. 160 and 161. | The whole French sentence with translation; the friend is not named. |
| 5c | Confirmed on p. 197; a text search of the scan finds 2860 only there and no printed −85. | Adapted: p. 197 gives 2860 as the heat given out and does not say how it was found. |
| 5d, 5e | Confirmed (p. 207 cites Helmholtz). | As proposed. |
| 5f | Confirmed on Helmholtz p. 825. | The sentence now says that he named this as the case where such a test was possible first. |
| 8a | Confirmed on Stockholm pp. 24 and 26. | The sentence on 1.88 is added. |
| 8b, 8c | Confirmed on *Zeitschrift* 1, p. 631. | As proposed. |
| 8d, 8e, 8f, 8g | Confirmed. | As proposed. |
| C1, C2, C3 | Confirmed on the three images. | As proposed. |
| C4 | Confirmed that "constant-temperature water bath" is wrong (p. 22 image). The proposed "three manometers" is also wrong: p. 22 names one manometer and two thermometers. | Caption: "the glass vessel of liquid with the closed cell, its manometer and two thermometers." |
| C5 | Confirmed: no files. | The four lines are deleted. |

US spelling (vapor, sulfur, liter, meter, behavior, judgment and related forms) is applied to the text of ep295.md to ep298.md, add_figures.py and the parts of §§29.5 to 29.8 in END-MATTER.md, including this book's own translations. URLs, file names and German titles are unchanged.

Checks: the four section scripts and solutions.py pass; on a new preview add_figures.py places 21 source images and 7 drawn figures, and chapter_checks.py passes.

Outside my files: ch29/img/MANIFEST.md (row pfeffer-1877-fig5-p22.jpg) says "constant-temperature water bath with three manometers"; code/ch29/figures.py has British spellings in figure text or code; ep291.md to ep294.md have British spellings.

The heat sentence of §29.5 (the first law in the change at T) now states the neglect of p(V1 - V2), in agreement with §29.5.8. The script of §29.8 asserts the 1.88 divisor. Not done: §29.6 (not yet in REVIEW-B2.md) and §29.7 (REVIEW-B3.md).

## Review B3 (history, §29.7)

All 2 blocking and 12 non-blocking items were confirmed and applied with US spelling.

| Item | Checked on | Repair |
|---|---|---|
| B1 | Raoult Memorial Lecture p. 57; Cohen pp. 29-30 (images). | The opening paragraph states the ties to de Vries and Raoult; note 297-1 rewritten. |
| B2 | Stockholm p. 48; *Annales* pp. 88 and 91 (images); *Zeitschrift* p. 497. | "Who averaged" paragraph, note 297-28 and the sentence on the mean values rewritten. |
| N1 | *Annales* p. 86. | Applied. |
| N2, N3, N4 | Pfeffer p. 85; *Archives* p. 273; *Zeitschrift* p. 491. | Note markers and the Horstmann sentence added. |
| N5-N9 | Text; *Zeitschrift* p. 497 and Stockholm p. 48 footnotes. | Applied. N5: "disulfide" was already changed. |
| N10 | Stockholm p. 47. | The quotation is completed. |
| N11, N12 | Note [^296-12] form; evidence record for leaves n202 and n4. | Applied. |


Ties, cross-check: ep296.md and CH29-FRAME.md make no statement on ties with Raoult, de Vries or Pfeffer. The Chapter 29 block of LIVES.md (items 2.5, 2.6, 2.8) agrees with the new text of §29.7.

## Review B2, §29.6

The 1 blocking and 2 non-blocking items were confirmed and applied.

| Item | Checked on | Repair |
|---|---|---|
| B1 | The sentence held a working name and an instruction to the writer; Stockholm pp. 44-45 (images) use $P$ for the gas and $p$ for the solution. | "Its letters differ from those used elsewhere in this chapter", one declaration of P and p. |
| 6a | Stockholm p. 11 (image). | The memoir's judgment is added, with the mean 247 and 273 named so that the reference is clear. |
| 6b | Page image of leaf n532 (title page). | The title-page link now ends in n532. |

Last run: ep296_wall.py, solutions.py, add_figures.py and chapter_checks.py pass on a new preview.

## Review B2, items added after the first repair (applied by the team lead)

| Item | Decision | Repair |
|---|---|---|
| 6c | Not opened again; rests on the reviewer's image of Stockholm p. 11. | As proposed. |
| 6d | Confirmed on the image of *Zeitschrift* p. 488. | As proposed. |
| 7a | Confirmed on the image of *Zeitschrift* p. 497. | As proposed. |
| 7b | Confirmed. | As proposed. |
