# Chapter 29 review repairs, review A1 (head and §§29.1 to 29.4)

Each item was checked by derivation or computation before the text changed.

## §29.1

| Item | Decision | Repair |
|---|---|---|
| A2 | Confirmed: for $k_1=k_2=1$ the integral stops at 0.768 and the bracket at 1.536. | The limit is stated under $k_2c_A(0)\gg k_1$, for both vessels in the volume test. |
| A3 | Confirmed: order 1.05 stays inside the scatter. | "A second-order law does not do this", with $b=kC_0^{n-1}=0.0318$ min⁻¹ and the two quotients. Assert in `ep291_orders.py`. Symbol $b$ added to the §29.1 table. The second-order quotient at 2 minutes is 0.033, not the 0.032 of the old text. |
| B2 | Confirmed. | The condition is on the product $k_sA/V$. |
| B5 | Confirmed: 0.0838. | "about 0.08". |
| B11 | Confirmed. | The six phosphine readings are printed as a table. Assert added. The page image of *Études* p. 86 was read: the pressures and both printed columns agree with the script. At 9 hours the print has 0.024 and the readings give 0.023; the table says so. |
| B13, share | Confirmed: the stated constants give 0.18499. | "0.185, 0.33 and 0.43". The script now uses the stated constants. The predictions 0.00067, 0.00065 and 11.66 are unchanged. |

## §29.2

| Item | Decision | Repair |
|---|---|---|
| A7 | Confirmed: with only B present in A = B + C the only extent is zero. | The premise of a non-empty interval is stated, with that example. |
| B6 | Confirmed: rounded fractions give 0.1928, 0.7713, 24.65. | A sentence after the table says it uses the unrounded fractions; the same is said at the ratio 114.2 in §29.3. Asserts in `ep292_balance.py` and `ep293_heat.py`. |

## §29.3

| Item | Decision | Repair |
|---|---|---|
| A8 | Confirmed: the gas law of the same subsection uses $R_{\rm h}$ per molecular weight. | Definition replaced. |
| A10 | Confirmed. | The cylinders are idealized as having the reaction stopped. |
| B12 | Confirmed. | (29.153) is said to take 16.86 as the heat capacity at constant pressure. |
| B13, 56.45 | Confirmed: the printed $K_p$ give 56.44. | "taken before they are rounded". |

## §29.4

| Item | Decision | Repair |
|---|---|---|
| A1 | Confirmed: $q=c\theta$ gives $(c/2)\ln(T_1/T)$, which is unbounded. | "Why some condition is needed", with both examples. |
| A4 | Confirmed: 2.82, 2.53, 2.31. | Factors stated by fit. Asserts in `ep294_shift.py`. |
| A6 | Confirmed: (29.197) holds no rate. | Replacement sentence. |
| A9 | Confirmed. | Equality of $F+pV$, with the approximation that $p(V_1-V_2)$ is neglected. Equal molar volumes were not chosen: §29.5 uses a volume increase for sulphur. |
| B1 | Confirmed. | $g_j$ in the constant-pressure paragraph. |
| B8 | Confirmed. | "The principle can be misread". |
| B9 | Confirmed. | Limited to equal numbers of molecules. |
| B10 | Confirmed. | "on the two sides"; the rows of all three series are named. |
| B13, 40 °C | Confirmed: $4.2249\times10^{-5}$. | 0.0000422. |

## Problems, Solutions and chapter head

| Item | Decision | Repair |
|---|---|---|
| A5 | Confirmed: the old sentence contradicted the one after it. | End of Solution 29.4(d) replaced. |
| B3 | Confirmed. | Problem 29.1(c) asks for the explanation with (29.12). The solution names (29.12). |
| B4 | Confirmed. | "the same value of $K_c$ holds". Part (c) stands as practice. |
| B7 | Confirmed. | Sentence added to the $K$ row of the head table. |
| B13, 0.01870 | Confirmed: $K_c(325)=0.0186948$. | 0.01869. `solutions.py` already holds 0.018695 and is unchanged. |
| B13, 2612 | Confirmed: unrounded 3134.3 and 522.6. | "taken before rounding". |

No item of review A1 was rejected. Item A9 was adapted as stated in its row.

## Checks after A1

The scripts of §§29.1 to 29.4 and `solutions.py` pass. `chapter_checks.py` passes on a preview of 2,770 lines. The preview had the state of §§29.5 to 29.8 at the time of the run. The render check was not run. `chapter29.md` and `chapter29.html` are unchanged and are now behind the episode files.

# Review B1 (history: head and §§29.1 to 29.4)

The complete review has 3 blocking items (B1, B2, B3) and 11 non-blocking items. All 14 were confirmed and applied; 1d, 1f, 4b and B3 were adapted.

| Item | Checked against | Repair |
|---|---|---|
| H1 | *Études* p. 128 image. | p. 128 added to note [^290-2]. |
| 1a | The old sentence has no source. | Replacement first sentence in §29.1. |
| 1b | Scan text of Cohen's dedication. | Added to note [^291-2]. |
| 1c | Research record of the edition opened (*Memorial Lectures 1901–1913*, 1914). | Publication named in note [^291-2]. |
| 1d | Cohen pp. 14, 16 and 17, page images. | Note [^291-3]. Pages changed from the review's "12–14 and 23" to 14 (date of 5 September 1874) and 16 (May 1875); p. 17 added for Kolbe at Leipzig. The title page of *J. prakt. Chem.* (2) 15 was opened and added for Kolbe as editor. |
| 1e | *Études* p. 17 image. | Note marker after the quotation and a sentence in note [^291-6]. |
| 1f | *Études* pp. 83 and 118 images. | "the third part of the study of the course of change"; under the Arsine heading "his study", so that the phrase has an antecedent. |
| B1 (blocking) | Research record: a letter of 30 March 1887 is reported by a later study, seen as an extract only. | "Arrhenius's letter" entry of the "Not found" list replaced with the revised wording of the review. No date is given. |
| B2 (blocking) | *Études* list of abbreviations ("L. C. Schwab") and p. 113 ("M. Schwab") images. | "L. C. Schwab" in §29.4; the source of the initials added to note [^294-4]. |
| B3 (blocking) | *Études* p. 14 image ("Brandowski", "B. B. XII. 344"); publisher's record of the *Berichte* article (E. Bandrowski). | "Bandrowski (printed “Brandowski” in the *Études*)"; note [^291-7] extended with the article's title and year, in US spelling. |
| N1 | Research record of what was not read; the Raoult citations of §29.7. | The volumes are named. |
| 2a | *Études* p. 126 image. | "holds only at weak concentrations". |
| 4a | *Études* p. 127 image: "problable". | Quotation as printed. |
| 4b | *Études* pp. 115 to 118 and 127 images; Arrhenius p. 231 image. | Both replacements. |

## Checks after B1

The scripts of §§29.1 to 29.4 and `solutions.py` pass. `chapter_checks.py` passes on a preview of 2,770 lines. No script changed for B1. The part of review B1 on "Not found" arrived during the work and is included.
