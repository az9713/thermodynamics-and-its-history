# Chapter 22 - Stage V-A review (reviewer A)

Date: 2026-12-19. Scope: `ch22/chapter22.md` (1250 lines, about 60,000 words, 90 notes, 17 figure blocks), the end of `ch21/chapter21.md`, `code/ch22/`, `ch22/img/`. Axis: P (proofs) and the numbers.
Rule: review only. I did not edit `chapter22.md`. I wrote this file only.

**Verdict: PASS after 4 blocking fixes (B1 to B4).** All fixes are text edits. The main results stand: the law of speeds, the factor sqrt 2, mu = rho l v/3, the bound on the pressure exponent, the 8.1 to 8.6 per cent of the erratum, and the fifth power.
Counts: blocking 4; non-blocking 25; page images compared 34 (31 without a defect in the chapter's use, 3 with a blocking defect; some of the 31 led to non-blocking items).

## 0. Method

1. I read `chapter22.md` in full (lines 1 to 1250), the end of chapter 21, and `ch21/REVIEW-A.md` for the form.
2. I checked each derivation by hand. I recomputed the numbers in my own script, not in the chapter's programs.
3. I compared 34 page images with the chapter (section 5).
4. I ran the read-only scripts (section 4). I started no server and no subagent.

Line numbers are the lines of `chapter22.md` at commit 61ddb4d.

5. Items N16, N17 and N18 change a label to IMG. Those labels rest on my reading. The author must open the image before the label changes.

## 1. Results and proofs

| Check | Result |
|---|---|
| 22.8, reversal along the line of centres | PASS. The reason for the unchanged perpendicular components is not named: N25. |
| 22.9, 22.10, rebound equally likely | PASS. The meaning of phi is not exact: N5. |
| 22.14 to 22.22, functional equation, Gauss integral, moments | PASS. 22.17 names positivity and differentiability at the step. |
| 22.25 to 22.29a, equal living force | PASS. 22.29a names "one impact of every pair". |
| 22.31 to 22.37, path and pressure | PASS |
| 22.64, 22.64b, mean relative speed 4/3 and sqrt 2 | PASS. Numerical double integral 1.5957691 = sqrt 2 x 2/sqrt(pi); ratio 1.0607. |
| 22.122 to 22.122c, the impact as a reflection | PASS |
| 22.123b, final state | Premise not named: B4. The result stands. |
| 22.123d, 22.124, beta = 2, gamma = 4/3, 1.634, 1.630 | PASS |
| 22.182 to 22.188, friction | PASS. The sign reading of 22.184 is correct. |
| 22.189, numbers of p. 32 | PASS: 447,384; 18,060; 1.0141; 1484.07; 441,161 |
| 22.191, comparison with the letter | FAIL: B1 |
| 22.241c, 22.241d, 22.242a, 22.301 to 22.301f, 22.302, disk, edge, series | PASS. The c^4 coefficients -3, 30, -15 are confirmed numerically. |
| 22.303, 22.304, erratum and refit | PASS: 1220.83; 0.9115; 0.9143 (the chapter has 0.9144, N12); 0.9191 |
| 22.306a, bound on the pressure exponent | PASS for "about 0.007". One digit: N8. |
| 22.362, 22.363, 22.364a, Clausius | PASS for the algebra |
| 22.425 to 22.429, 22.431a, 22.432, new proof and exponent | PASS. One digit: N9. |
| 22.435 (a) to (g), conduction | PASS: 1172.07; 3459.8; 5/3 |
| 22.482 to 22.488a, the column of gas | PASS for the algebra: -9.97, -14.05, -22.90, +5.31, 0. The history around it: B2. |
| Labels | Each bold numbered claim opens with a bracket label. One false conflict marked "recomputed": B3. |
| Relations between persons | PASS. No tie is claimed from a citation. |
| Book rules: no qualitative science text; nothing invented | I recorded no breach in the full reading, apart from the unsupported statements in B1 to B3. No program checks this rule. |
| Join to chapter 21 | PASS. Chapter 21 ends with the spread of speeds and Maxwell in September 1859. |
| Head against sections | PASS except one date: N1. |

## 2. Blocking defects

### B1. The letter of 30 May 1859 HAS the factor 1/3. Page 9 of the letter was not used (lines 429, 435, 945, 211)

*Memoir*, vol. 2, p. 9 (image read twice) prints, in this order:
- "I find for the force on unit of area F = 1/3 MNlv du/dr";
- "Now you put F = mu du/dr, therefore mu = MNlv = rho l v" (the print has the three-dot sign for "therefore");
- "v = sqrt(8k/pi)", "sqrt k = 930 feet per second, v = 1505 feet per second";
- "sqrt(mu/rho) = .116 in inches & seconds";
- "l = 1/447000 of an inch", and the number of collisions per second "8,077,000,000, for each particle".

The foot of p. 9 and the top of p. 10 treat diffusion. Page 10 names Graham.

What is wrong:
- Line 429 says that the letter "has no factor 1/3", that it "does not say what mu is the coefficient of", and that "it prints no number of Stokes or of a path". The lines on p. 9 contradict all three.
- The printed 1/447000 follows from the form with 1/3 (1/447,384). It does not follow from mu = MNlv (1/1,342,152). So the factor is lost in one line only. The calculation uses it.
- Line 945 says that "the same page prints" 1/447000 and treats the letter as without the factor.
- Line 211 says that diffusion "is not in the pages of the letter read".
- Line 651 says that section 22.4 read .116 in the letter. Line 429 denies it.

**Replace line 429 (whole paragraph) with:**

> **(22.191) The factor $\tfrac13$ in the letter of 1859.** [comparison by this book; PRINTED, Stokes, *Memoir*, vol. 2, pp. 9 and 10, IMG; RECOMPUTED] The letter of 30 May 1859 has the result with its factor. On p. 9 it says "I find for the force on unit of area" $F = \tfrac13MN\ell v\,\dfrac{du}{dr}$. It continues "Now you put" $F = \mu\,\dfrac{du}{dr}$, and it then prints $\mu = MN\ell v = \rho\ell v$. The factor $\tfrac13$ is lost between these two lines. The formula of p. 10, "$\mu = MN\ell v = Mv/(\sqrt2\,\pi s^2)$", does not have it either. The numbers of p. 9 are $\sqrt k = 930$ and $v = 1505$ feet per second, "$\sqrt{\mu/\rho} = .116$ in inches & seconds", $\ell = 1/447000$ of an inch, and 8,077,000,000 collisions per second for each particle. With the factor, $\ell = 3\times0.013456/18\,060$ inch, so $1/\ell = 447\,384$. Without it, $\ell = 7.4508\times10^{-7}$ inch and $1/\ell = 1\,342\,152$. **The printed $1/447000$ is the value with the factor.** The line for $\mu$ is therefore a slip, and the calculation of the path does not contain it. Gap: the manuscript was not seen, so this book does not say whether the slip is in the letter or in the print of 1907. <!-- code: code/ch22/ep224_friction.py -->

**Line 435 (caption).** Replace "The formula on this page has no factor 1/3." with:

> The formula on this page has no factor 1/3; the force on p. 9 of the same letter has it (22.191).

**Line 945 (N3).** Replace the sentence from "The letter of 30 May 1859 prints" to "that the same page prints" with:

> The letter of 30 May 1859 prints the force with the factor, $F = \tfrac13MN\ell v\,du/dr$ (p. 9), and then $\mu = MN\ell v = \rho\ell v$ without it (pp. 9 and 10). Its path **1/447000** inch (p. 9) agrees with the form with the factor (**1/447 384**) and not with the form without it (**1/1 342 152**).

**Line 211 (22.38).** Replace the last sentence with:

> Result 4 of the abstract, the laws of diffusion, has a counterpart in the letter: the foot of p. 9 says that "The rate of diffusion of gases depends on more particles passing a given plane in one direction than another", and p. 10 names the experiments of Graham. The letter does not print the absolute rate of diffusion that the abstract says can be calculated.

Make these consistent edits with B1:
- Line 388: after "in the inch and the second", add: "The letter of 30 May 1859 prints the unit: '.116 in inches & seconds' (*Memoir*, vol. 2, p. 9)."
- Line 425: after the bold sentence, add: "The letter of 1859 prints this unit (22.191)."
- Line 61 (table): in the last cell, add "; the letter of 1859, p. 9, prints 'in inches & seconds'".
- Line 105 (22.5): add p. 9 to the label.
- Lines 1098 and 1188 (notes 221-10 and 224-6): add p. 9. By the sequence of the two links in note 221-10 it is leaf 25 (`page/n22`); open the link before you print it.

### B2. The printed pages 85 to 87 do not carry the withdrawn result (lines 819, 825, 895)

Page 86 prints the corrected (147). The Addition says that (147) "as sent to the Royal Society" contained the extra term. It then says "Equation (147), as now corrected". The abstract of May 1866 prints the older result (22.487a, line 881). The chapter itself says this in 22.483 and 22.487a. A reader of line 819 or 825 looks for a result that is not on those pages.

Line 895 also says that the Addition "withdraws two results". The Addition says that the first result (cooling faster than by expansion) was replaced by the second before the paper took the form that was sent. Only the second was in the paper as sent.

**Line 819.** Replace "The pages 85 to 87 carry a first result for the temperature of a column of gas under gravity, which an Addition of Monday 17 December 1866 withdraws." with:

> The paper as sent to the Royal Society also had a result for the temperature of a column of gas under gravity. The printed pages 85 to 87 have the corrected equation, and an Addition of Monday 17 December 1866 tells what was changed.

**Line 825.** Replace the first two sentences with:

> Section 22.8 ended on the pages 85 to 87 of the paper. The paper as sent to the Royal Society gave a column of gas under gravity a temperature that is greater above than below, and the abstract of May 1866 prints that result (22.487a). The printed pages have the corrected equation (147), with an Addition that the print dates "December 17, 1866".

**Line 895.** Replace "The Addition of Monday 17 December 1866 withdraws two results. The first," with:

> The Addition of Monday 17 December 1866 tells of two earlier results and withdraws the one that was in the paper as sent. The first, which Maxwell says that he replaced when he found one of his mistakes,

In the same line, replace "The second, that the column is warmer above, came" with:

> The second, that the column is warmer above, was in the paper as sent and in the abstract; it came

### B3. A false conflict of two numbers: .1588574 against .1589191 (lines 945, 478)

Line 945 lists "Mean decrement .1588574 printed against .1589191 recomputed". Line 478 shows that the print's own rule (least squares) gives 0.15885738, which is the printed value. The number .1589191 is the mean of the four differences, a different rule. N3 thus reports an error in the print that does not exist.

Line 478 also ends with "this is the reason of the difference that was found earlier in this section". No earlier passage of the section has that difference.

**Line 945.** Replace the sentence with:

> Mean decrement **.1588574**: the rule of p. 253 read with "second and fourth" gives **.15885738**, in agreement; read with the printed words "second and third" it gives **.14299**.

**Line 478.** Replace the last sentence with:

> The mean of the four printed decrements of the table is $0.1589191$. It is the result of a different rule, and it is not an error of the print.[^225-3]

### B4. Missing premise in the proof of the final state (line 344, 22.123b)

The proof takes the mean over all pairs with equal weight. Impacts of a geometry u are not equally frequent for all pairs: their rate is proportional to the speed of approach, and only approaching pairs strike. 22.29a names the same premise ("one impact of every pair"). 22.123b does not.

The result stands. I checked the weighted form by algebra and by a numerical mean over 10^6 pairs.

**Replace the opening "Premises (a) and (b)." with:**

> Premises (a) and (b), and a third one that the print does not name: (d) the mean is taken over one impact of every pair, with no weight for the speed of approach.

**Add at the end of line 346, before the sentence "The program checks":**

> Premise (d) is not necessary for the result. The rate of the impacts of the geometry $\mathbf u$ is proportional to $s = \mathbf u\cdot\mathbf q$ for $s > 0$ (the speed of approach) and is zero for $s \le 0$. Let $w(s)$ be this weight. For components with the law (22.19), $\langle w\,s\,q\rangle = \langle w\,s^2\rangle\,C\mathbf u/(\mathbf u^{\mathsf T}C\mathbf u)$. The weighted change of $\langle qq^{\mathsf T}\rangle$ is $-2\big(\mathbf u\langle wsq\rangle^{\mathsf T} + \langle wsq\rangle\mathbf u^{\mathsf T}\big) + 4\langle ws^2\rangle\mathbf u\mathbf u^{\mathsf T}$, and it vanishes only if $C\mathbf u$ is parallel to $\mathbf u$, the same condition.

The sign of u must be such that s > 0 is approach. Add that clause if the text needs it.

## 3. Non-blocking findings

**N1. Line 17 (head), date of the print.** "Clausius answers in print on 25 April 1860": this is the date of the letter. Replace with "Clausius answers in a letter dated 25 April 1860, printed in June 1860,".

**N2. Line 294.** "The first printed exchange of the chapter runs in one direction" does not agree with 22.65, which says that the pair is a judgement in print. Replace with "The first printed judgement of the chapter runs in one direction."

**N3. Line 655, the factor 2.46.** The explanation is incomplete: 2.8 divided by the ratio of the speeds (480 m/s against 458.7 m/s, 1.046) is 2.69, not 2.46. Meyer's footnote (p. 597, image) prints its inputs. Replace from "covers a factor of $2.46$" to "the ratio of the speeds." with:

> covers a factor of $2.46$. Meyer's inputs are $\eta = 0.0003$, $770\rho = 1$ and $u = 480$ m per second, so $\ell = 3\eta/(\rho u) = 0.000144$ mm, which he prints as $0.00014$. His $\eta/\rho$ is $2.66$ times the $\mu/\rho = (.116)^2$ square inch per second of Maxwell, his speed is $1.046$ times $1505$ feet per second, and $2.66/1.046 = 2.54$; the rounding to $0.00014$ brings it to $2.46$.

**N4. Line 655, form of the German.** The text writes "ae", "ue" for umlauts here, and section 22.7 keeps them. The quotation has "(1/447000 inch)"; the print has the inch sign (a double stroke). Use one form.

**N5. Lines 120 and 984, the angle phi.** The print says "the angle APa". It is measured from the reversed line of approach: a central impact (r = 0) gives phi = 0, and the ball turns back. Replace "the angle between the original direction and the direction after impact" with "the print's angle $APa$ between the original direction, drawn back from the point of impact, and the direction after impact (the path turns through $\pi - \phi$)". The result (1/2) sin phi does not change.

**N6. Line 396.** "the net transfer across the plane per path" must be "per pair of one path downward and one path upward". The reason is the count in 22.185: it takes only the paths from above to below. Their number through unit area in unit time is Nv/4, and with MB(z + z') for each the total is already the full MNlvB/3. A second transfer of the same amount for each upward path would give 2/3. The letter of 1859 (p. 9) also prints the assumption (b) that the Gap says the print does not state: "their mean velocity, that of their centre of gravity, is that of the layer from which they started". Add it.

**N7. Line 583.** The factor 1.0801 is correct with the erratum's 108 (1.08013). With the chapter's 108.03 it is 1.08015, so the fourth decimal is at a rounding edge. No change is necessary.

**N8. Line 637.** ln 1.0278 / ln 59.8 is 0.0067, not 0.0068. Experiments 80 and 65 have the pressures 0.56 and 25.58 inches, a ratio of 45.7, which gives 0.0072. Replace "a ratio $1.0278$ over a pressure ratio of $59.8$ is $s = 0.0068$" with "the ratio $1.0278$ over the pressure ratio $25.58/0.56 = 45.7$ is $|s| = 0.0072$". "About 0.007" stands. The tolerance .0003 of the program hides this.

**N9. Lines 807 and 1043.** ln 1.2624 / ln(646/512) is 1.0023, not 1.0025. With the rounded 1.2617 it is 1.0024. n stays 4.98. Write 1.0023 in both lines. The tolerance .001 of the program hides this.

**N10. Line 954.** "1.011 to 1.016" must be "1.011 to 1.017". The unrounded value is 1.0166, and line 649 has 1.017.

**N11. Line 953.** "with the assumptions (a) to (f) of the report" is a reference to a working file. The chapter has (a) to (c) (22.182 to 22.184). In the same line, "L differing by 0.77 per cent" is one pair only (experiments 75 and 77); say so.

**N12. Line 590.** The unweighted ratio is 0.91435 before rounding. The chapter has 0.9144, and the quotient of its two printed values is also 0.9144. No change is necessary.

**N13. Lines 577, 605 and 1020, the Q of case 2.** The chapter leaves .007398 open. The print's own table shows its effect. Keep the print's m, K1 and K2. Multiply the coefficients of rows 2 and 5 by (.006677/1.012)/.007398 = 0.8918. The differences then fall from -6.4 and -5.5 per cent to -0.3 and +0.2 per cent. So the two largest differences of Table III come from the printed Q of case 2. The refit ratios do not change (0.9144 and 0.9193). I recommend this sentence in line 605:

> If the coefficients of rows 2 and 5 are reduced in the ratio of the recomputed $Q$ of case 2 (on the uncorrected $I$) to the printed $.007398$, with the print's $m$, $K_1$ and $K_2$, the two differences become $-0.3$ and $+0.2$ per cent. [comparison by this book]

**N14. Line 577, the Note of 6 February.** The Note says that the coefficients of m "in Table IV." are "too large". The equations in m are in Table III. A too large I makes Q, and so the coefficients, too small (the chapter's own 0.988). A too small coefficient agrees with a too large mu. The chapter quotes the Note and does not say this. Add: "The Note does not agree with the tables in two words: the equations in $m$ are in Table III, and a moment of inertia that is too large makes their coefficients too small, not too large. The direction of the correction of $\mu$ is right."

**N15. Line 641, altered quotation.** The last sentence puts "we are warranted in concluding that the viscosity is really proportional" in quotation marks. The print has "warrants us in concluding that the viscosity is really proportional". The full quotation earlier in the line is correct. Use the words of the print.

**N16. Lines 719, 1021 and 1174, the number 4356.** I read p. 405 on the image. The print has "·4356, the ratio of the English pound to the kilogramme", "1400 times" and "about 7000 times". So 4356 is a transposition in the print of 1890, not a misreading by the machine. Replace the bold "Open" sentence of line 719 with:

> The image of p. 405 has .4356. Clausius prints 0,4536, which is the right value, so the note of 1890 has two digits in the wrong order.

In line 1021, delete only the clause after the semicolon; the constants r and r' stay. In line 1174, replace "machine text only; the fractions in that note are damaged in the machine text, and the numbers 4356, 1400 and 7000 are legible" with "IMG; the note has 5/12 in place of 1/2".

**N17. Line 440, the letter of 28 January 1862.** I read p. 332 on the image. The quoted sentences match. Three points:
- The date line has "Kensington, London, W."; the chapter omits "London,".
- "the *Life* has no more of the letter in the lines read" is misleading. The letter continues: "This seems rather a curious result, and an additional phenomenon, explained by the 'collision of particles' theory of gases. Still one phenomenon goes against that theory - the relation between specific heat at constant pressure and at constant volume, which is in air = 1.408, while it ought to be 1.333."
- This is a fourth wording by Maxwell of the result of 22.128, dated 1862. Add it there, with a pointer. Change "machine text" to IMG in line 440 and in note 224-7.

**N18. Line 723.** The image of p. 332 confirms that the name of Clausius is not on that page. Change "this book did not open them on the image" to "p. 332 was read on the image; p. 342 was not".

**N19. Lines 257 and 105, a private judgement on Clausius.** *Memoir*, vol. 2, p. 10 prints "Clausius' (or rather Herapath's) theory is wrong", with the footnote "i.e. inadequate". The chapter omits it. It is a judgement of Maxwell on Clausius in a letter of 1859. Add it to 22.5 or 22.65 with the label private letter, type R print.

**N20. Line 738.** "The next paper of Maxwell on gases" omits the Bakerian lecture, read on 8 February 1866. Write "The next paper of Maxwell on the dynamical theory of gases". Line 723 (last sentence) has the same wording; make the same edit.

**N21. Line 875.** "Two columns of those gases" is ambiguous, because three gases are named. Write "Two columns, one of air and one of the gas with $\beta = 1$,".

**N22. Line 1017.** "10,000,000 of the Report" must be "10,000,000 of Part III, p. 37". The image of p. 37 has the number; the chapter's quotation of the Report (line 101) does not have it.

**N23. Premise to name at the step.** 22.37: name "equal temperature means equal mean living force" as a premise.

**N24. Small items.** Line 1004 (N6): the text of 22.8 uses c for the positive constant that the table calls g. Line 1076: note 220-3 has no Type letter. Line 1082: the sentence "A search ... and found 0 hits" has no subject for "found". Line 645: the last quotation ends with a period after "absolute value of the viscosity". The print continues ", and is less liable to the objection" after "viscosity"; write "viscosity ..." there.

**N25. Line 118 (22.8), premise of the reversal.** The text states that the components perpendicular to the line of centres are unchanged, so the step has its immediate premise. It does not name the reason. Insert after "This book's derivation is by the conservation of momentum and of living force.":

> Premise: the spheres are smooth, so the force of the impact acts only along the line of centres. The components perpendicular to that line do not change, and their living force cancels.

## 4. Scripts (run from the project root, read-only)

| Script | Result |
|---|---|
| xref_check.py | PASS (180 anchors, 90 notes, 22 figure images; 22.39 and 22.362 are out of order) |
| symbol_scan.py | PASS |
| problems.py | PASS, 60 checks. It computes from formulas and dates and then compares with the text. |
| check_links.py | PASS (73 links, 91 targets) |
| ep221 to ep229 | PASS: 50, 37, 35, 31, 60, 105, 27, 284 and 33 checks |

These programs did not detect B1 to B4, because those defects are statements about pages or premises. N8 and N9 pass because of wide tolerances.

## 5. Page images compared

"Match" means that each quotation or number of the chapter from that page that I compared agrees letter by letter, apart from typography.

| No. | Page | Used in | Result |
|---|---|---|---|
| 1 | Phil. Mag. 19, p. 21 | 22.9 | match; "APa" omitted (N5) |
| 2 | Phil. Mag. 19, p. 22 | 22.12, 22.14 | match |
| 3 | Phil. Mag. 19, p. 28 | alpha = sqrt 2 pi s^2 N; the Note on 4/3 | match |
| 4 | Phil. Mag. 19, p. 31 | 22.184, (24) | match |
| 5 | Phil. Mag. 19, p. 32 | 22.187 to 22.189 | match |
| 6 | Phil. Mag. 19, p. 435 | 22.2, letter of Clausius | match |
| 7 | Phil. Mag. 19, p. 436 | 22.2, "This value is incorrect" | match |
| 8 | Phil. Mag. 20, p. 36 | 22.123, 22.125 | match |
| 9 | Phil. Mag. 20, p. 37 | 22.126 | match |
| 10 | Stokes *Memoir* 2, p. 9 | 22.191, 22.38, N3 | **defective (B1)** |
| 11 | Stokes *Memoir* 2, p. 10 | 22.5, 22.191a | quotations match; diffusion omitted **(B1)** |
| 12 | Stokes *Memoir* 2, p. 27 | 22.488 | match |
| 13 | Stokes 1850, p. [65] | 22.181a | match |
| 14 | Stokes 1850, p. [93] | line 412 | match |
| 15 | Phil. Trans. 156, p. 257 | 22.307 to 22.307b | match; one altered phrase (N15) |
| 16 | Phil. Trans. 156, p. 258 | 22.308a, 22.309 | match |
| 17 | Phil. Trans. 156, p. 260 | eq. (9), 22.301d | match |
| 18 | Phil. Trans. 156, p. 263 | 22.303, Q, I | match |
| 19 | Phil. Trans. 156, p. 264 | numbers of experiments, K1, K2, 0.36 | match |
| 20 | Phil. Trans. 156, p. 265 | 22.301h, 22.306 | match |
| 21 | Phil. Trans. 156, p. 266 | Tables II, III, IV | match, all rows |
| 22 | Phil. Trans. 156, p. 267 | Table V, Postscript | match |
| 23 | Phil. Trans. 156, p. 268 | 22.309 | match |
| 24 | Reprint 1890, vol. 2, errata | 22.303 | match |
| 25 | Reprint 1890, vol. 1, p. 405 | 22.126, 22.365 | match; settles 4356 (N16) |
| 26 | Phil. Trans. 157, p. 51 | 22.422 | match |
| 27 | Phil. Trans. 157, p. 61 | table, A1, A2 | match for rows 10 and 35 degrees, 2.6595, 1.3682 |
| 28 | Phil. Trans. 157, p. 62 | 22.424, 22.425 | match |
| 29 | Phil. Trans. 157, p. 86 | 22.482 to 22.485 | quotations match; lines 819, 825, 895 **defective (B2)** |
| 30 | Phil. Trans. 157, p. 87 | 22.435, 22.486, 22.487 | match |
| 31 | Phil. Trans. 157, p. 88 | 22.435 (f) | match |
| 32 | Poggendorff 115, p. 54 | 22.365 | match |
| 33 | Poggendorff 125, p. 597 | 22.309a | match; inch sign (N4), arithmetic (N3) |
| 34 | *Life*, p. 332 | 22.193 | match; "London," omitted and text continues (N17) |

## 6. Numbers recomputed and found correct

- Dates: 144 pairs of weekday and date, no error. 24 day counts, no error (348, 114, 558, 217, 131, 726, 2230, 200, 80, 1501, 63, 68, 102, 284, 974, 77, 63, 14, 431, 830, 198, 124, 231, 15).
- Part I: 1484.07; 1.0141; 441,161; 447,384; 8,072,820,000; 1,342,152.
- Lecture: edge numbers 446.13, 234.99, 292.80, 186.69, 86.12; Q .003861, .006677, .015294, .022721, .048233; radius 5.159; fits 1.5021e-5 to 1.3735e-5 and 1.5118e-5 to 1.3895e-5. The calculated column of Table III agrees within 0.07 per cent.
- Table IV: eleven differences; experiment 80 gives +298; m from 1.4944e-5 to 1.5360e-5; ratios 1.0278 and 1.0042.
- Series: c = 153.3 s; cn = 13.38; partial sum 1.2178; closed form 1.2204; 2.3 per cent.
- Comparison with the modern table: 1.106, 1.011, 1.017.
- Paper of 1867: rows 10 and 35 degrees (2.08695 degrees, .91452); A1 = 2.6511; A2 = 1.3703; 3.06e-5 and .0876; 1172.07; 3459.8; 1.0016 atmosphere.
- Column of gas: g/R = 34.35 degrees per kilometre; 9.97; 14.05; 22.90; 5.31.

## 7. What I did not do

- I did not read on an image: Phil. Mag. 19 pp. 19, 20, 23 to 27, 29, 30; Phil. Mag. 20 pp. 21 to 35; Phil. Trans. 156 pp. 249 to 256, 259, 261, 262; Phil. Trans. 157 pp. 49, 50, 52 to 60, 63 to 85; Poggendorff 115 except p. 54; Meyer except p. 597; the Report of 1859 and of 1860; the Proceedings abstracts; the *Life* except p. 332. The quotations from those pages stand on the chapter's own reading.
- I did not run the scripts that write files. I did not rebuild or open the HTML.
- I did not check the rights of the images. That is not on this axis.
