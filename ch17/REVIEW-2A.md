# Second review, part A: the 18 repairs, episode 17.8, the three small defects, the scripts

Reviewer: independent model. File reviewed: `ch17/chapter17.md`, 3190 lines, after `ch17/FIXES.md`. Line numbers are lines of this file.
Method: for each item I read the current text, derived the point again, and computed each number again in Python (scratch scripts, not in the book folder). Only this file was written. `build_html.py` rewrote `chapter17.html` with the same bytes (`git status` shows no change except the two untracked review files).

## 1. The 18 blocking items of REVIEW-CODEX.md section 6

| # | Place now | Verdict | Evidence |
|---|---|---|---|
| 1 | 326 | Repaired correctly | `ln s = ln R + ln T - ln p` gives `d ln s = (1 - X) dT/T`, `X = beta'/T + 2 gamma'/T^2`. The printed `1 - beta'/T - 2 gamma'/T^2` is right. `dT = -(T/s) ds / (X - 1)` follows, and the first equation of (17.14) follows from it. |
| 2 | 474 | Repaired correctly | `bk = R dt/(v+dv) = R dt/v - R dv dt/(v(v+dv))`. The second term times the base `dv` is `-R dv^2 dt/(v(v+dv))`, third order. |
| 3 | 827 | Repaired correctly | `A W_s` stands in (H4) and in step 2. Step 3 and (17.48) use `A W_s`. |
| 4 | 893-896 | Repaired correctly | `zeta/(1 - A zeta) - zeta = A zeta^2/(1 - A zeta)`. With `zeta = dt/C + o(dt)` and `1 - A zeta > 1/2`, the remainder is `o(dt)`. The sentence that `dt^(3/2)` is not excluded is right. |
| 5 | 1175-1193 | Repaired correctly | I checked the chain: `H(b1,b2,tau)` is C^1 by (H1); `I_p' = p(v_ad2) v_ad2' - p(v_ad1) v_ad1' + I`; the four legs give `W = integral of I over [t-dt, t]` (adiabat terms cancel); mean value theorem; limit `I(t)`. (17.77) follows from (17.76) and (H5). The set (H1) to (H5) is enough. |
| 6 | 1652-1668 | Repaired; the repair introduced one small defect at 1662 | The limit proof is sound: for fixed `dv`, `F(t,t-eta)/eta` tends to the quotient of the two integrals; the left side does not depend on `dv`; then `dv -> 0`. The counterexample is right: `p = p0 + J(t + t|t|^(1/2))`, `l_v = 1 + t + t|t|^(1/2)`, `c_v = 0`; `p - J l_v` is constant, so (17.108) holds; adiabats are vertical; `W = e (p(0) - p(-e)) = J e^2 + J e^(5/2)`. The wrong reason "by (Sc)" at 1662 is defect B5 below. |
| 7 | 1937-1951 | Repaired correctly | `d phi_R/dT along the adiabat = -g_R` by the chain rule; `psi_R = -integral of g_R`. The sign does not enter (64.). |
| 8 | 1925-1951 | Repaired correctly | I derived (17.135) from (17.4) and (17.7): `J dQ = (T-kappa) p_T dv + {c_r - (T-kappa) R U_T(v_ref,T) + (T-kappa) phi_T} dT`. It equals minus Rankine's (63.) when `U(v_ref,T) = kappa/T`, with `R = 1/(C n M)`. The divergence of `integral from infinity of R/v dv` is real. Lemma 3 is correct (the cross derivatives agree because `g_R` does not depend on `v`). |
| 9 | 1988-1990 | Repaired correctly | (v) and (vi) are stated before use. The proof uses them. |
| 10 | 2295 | Repaired correctly | (A8) is stated. The counterexample `U = -A R (a+t)` gives `U_v = 0`, `c_p = 0`, constant heat content. The `only if` half needs no (A8). |
| 11 | 379-392 | Repaired; the repair introduced a symbol clash (`X`, B7) and line 399 was not updated (B3) | I recomputed `X(274.6) = 20.2304`, `X(474.6) = 9.9036`, `p(200 deg) = 158738.4`, bracket `451.60`; bound `0.305 - 451.6/J` is `-0.6767` at `J = 460` and `-0.7612` at `J = 423.55`. The interval proof is sound. Line 399 and the table row at 388 still mix the fit and the differences. The proof names `X(T) = (T/p) dp/dT`; `X` also names a machine in §17.6 (1593, N5 2454) and the same quantity is `Theta` in §17.5 (N5 2447). |
| 12 | 1158 | Repaired correctly | `257 x 1.698 = 436.386` rounds to 436; `257.17 x 1.698 = 436.67` rounds to 437. Both stated. |
| 13 | 999 | Repaired correctly | The two input sets are separate. The text agrees with the report of Clausius p. 506-507. |
| 14 | 2305, 3182 | Repaired correctly | Both quotes equal LEDGER.md E17 word for word. Note 178-24 says which facts the ledger does not give. |
| 15 | 1444-1458 | Repaired correctly | I read the English first printing (archive.org `londonedinburg3371850lond`, OCR text, p. 386 to 389). Every quoted English passage agrees with it (Joule's covering letter, "remarkable result is announced", "another conclusion", "about 7/8ths", "A translation of this paper will appear..."). The comma after "liquefied" is absent in Thomson's copy, as the chapter says. `1252/1389.6 = 0.9010`; `7/8 = 0.875`. |
| 16 | 1911, 1929-1932, 2327, 2345 | Repaired correctly | `J dQ = c_r dT - dQ'` is used in (17.135) and in N1 rule 3 and in the N2 row. (63.) is minus (17.135). N1 rule 3 says `oint c_r dT = 0` without the condition "`c_r` depends on `T` only" (see non-blocking N5). |
| 17 | 2354, 2378, 2441, 2445, 2566 | Repaired correctly | Units check: `r / ((s-sigma) dp/dt)` is heat unit per (kg m) times degree, so `mu = 1/C` is kg m per heat unit per degree. `F/J` has no unit. `nu` has no unit; `alpha` m^3/kg; `beta` degree. |
| 18 | many | Not completely repaired | `k`, `x`, `w`, `g`, `q`, `u`, `phi`, `psi` are now consistent (searched in all math segments with a script; `K` and the Greek letters other than `phi`, `psi`, `lambda`, `tau` were read, not searched). Two clashes remain: `lambda` (B1) and `tau` (B2). The text of N2 at 2381 and 2383 states two rules that the chapter breaks. |

Summary: 15 repaired correctly; 2 repaired with a residual defect (6: wrong reason at 1662; 11: clash `X` and line 399); 1 not completely repaired (18). Item 13 was also checked against EVIDENCE.md 5614-5615: Clapeyron used the boiling points of ether, alcohol, water and oil of turpentine; Thomson used Regnault's `dp/dt` and `r` and assumed the gas law for `s` as a provisional aid. The chapter agrees. No item is "not repaired" in its main point.

## 2. Episode 17.8, line 2085 to the end of Solutions (line 2572)

### 2.1 Proof steps, by gaps (a) to (g)

Layer 1 of Clausius (2121-2164) and of Thomson (2166-2198):

- Integration by parts, 2139-2140: `A p1 (s1-sigma)(1 - p2/p1)` follows; the outer terms are `A(s1-sigma)(p1-p2)`. The gap "sigma constant" is named. No gap left.
- Case III, 2155: the outer terms are `A sigma (p2 - p1)`; at `sigma = 0.001` and `1/A = 421` they are `-0.0982` and `-0.2209`. Agree with the print.
- 2132: "The steam does the work integral p ds ... and the work p2(s2-s1)" can be read as two works done on the outside. In Clausius's (2.) the first is the work inside the definition of `U`, the second is the work on the outside. Wording defect only (non-blocking N2).
- 2179 (17.153): five table rows give an interval claim. Defect B4.

Layer 2, proof 8 (2200-2295):

- (17.155), 2223: the control-volume argument is complete under (A1) to (A6). One condition is not stated: the pressure on the faces is the thermodynamic pressure (no viscous normal stress at a section). (A2) covers it only by implication. Gap (b), non-blocking N1.
- 2225: `d(U + A p v) = dQ + A v dp`. Correct.
- (17.158), 2236: path (i), (ii), the cancellation of `A p x (s - sigma)`, and `integral c dt + r = lambda` are correct. `sigma` constant is in the heading.
- (17.156), 2253: `E_x = 0.305 (t1 - t2) + A sigma (p1 - p2)`; every wet state at `p2` has `x < 1`, so less heat content; (A7) is stated. No gap.
- (17.159), 2257-2270: `r dx = -[(1-x) c_liq + x h] dt` agrees with `d[integral(c_liq/T) + x r/T] = 0` (checked by hand and by the entropy form). `x2 = 0.9091` (5 atm) and `0.8731` (10 atm); `A w2^2/2g = 64.80` and `92.82`; ratios to `|Q_III|` are `4.070` and `3.790`. All agree with the print.
- (17.157), 2272-2286: the six items follow from (17.155), (17.156), (17.159). Items 4 and 5 are left undecided with a reason. The conclusions are conditional on the stated model. No gap (e).
- (17.160), 2288-2295: both directions are proved; (A8) is used only where needed. The "if" half needs `c_p > 0` on one interval. Correct.
- Gap (c): none. The chapter does not send the reader to another book.

### 2.2 Numbers of 17.8, recomputed in Python from the printed inputs

| Printed | Computed |
|---|---|
| `Q_I` 52.1 and 74.9 (print) against this book's 51.97 and 74.70 | `51.969`, `74.700`; trapezoid `52.26`, `75.66`; midpoint `51.82`, `74.22`. The statement "trapezoid and midpoint do not reproduce the print" is right. |
| `A p1 (s1-sigma)` 44.298, 46.079 | `44.2977`, `46.0791` |
| `Q_II` 19.52, 16.98 | `19.517`, `16.980` |
| `Q_III` -15.92, -24.49 | `-15.921`, `-24.4915` |
| `E_x` 16.02, 24.71 (`1/A = 421`); 16.018 (`1/A = 424`) | `16.0192`, `24.7124`; `16.0185` |
| Thomson column 3: 1.916, 1.465, 1.133, 0.879, 0.676 | `1.9166`, `1.4649`, `1.1333`, `0.8789`, `0.6766` |
| 1.174 / 1.133 = 1.036; difference 0.041 | `1.0362`; `0.041` |
| 82 and 19 days | `82`, `19` (dates) |

### 2.3 Problems and Solutions 17.1 to 17.7, recomputed

All printed numbers agree: P1 `377.017`, `376.876`, `369.892`, `-618.30`, `+6.80` first order, `6.98` exact, `1.93 %`. P2 `0.26005`, `0.25907`, `0.73995`, `110.14`. P3 `0.11820`, `0.88180`, `0.16086`, `0.26005`; the general identity is correct. P4 `3.7265`, `0.026810`, `0.026453`, `0.027176`, ratio `0.98671` (`1.33 %`). P5 `0.26810`, `0.27943`, `0.25102`, `0.02841`, `f_4(1/2) = 0.03406`. P6 `16.019`, `16.018`, `499.20`, `0.03209`, `24.712`, `478.78`, `0.05162`. P7 `-1.91661`, `-1.13334`, `-0.67661`, numerator `464.3`, `P(0) = -523.235`, root `484.4356`; `P'(t) = 1 + 0.00004 t + 0.0000009 t^2 >= 1` is right, so `P` has exactly one root on `[0, infinity)`. The proofs in the solutions are correct. No problem carries a step of a main proof.

## 3. The three small defects of REVIEW-2-PARTIAL.md

- Line 1709: not a wrong step. The remainder of `log(1-y)` is `O(y^2)` with `y = F/J = O(Delta)` uniformly, so each remainder is `O(Delta^2) = o(Delta)`. The printed `n o(Delta)` can absorb it. One clause is unstated (non-blocking N12). My first reading, that a term is dropped, was too strict.
- Line 1662: real. (Sc) scales one engine; it does not relate cycles of different size `dv`. The reason is the second part of (17.103) (equality for all reversible engines between the same reservoirs). Defect B5.
- Line 1458: real. (17.80) proves sufficiency of (C1) to (C4). The word "only" claims necessity. Step 6 of the proof (1408-1411) shows only that, for the data of 1850, the two second terms are equal if and only if `J = J*`. Defect B6.

## 4. Scripts (run from `~\Downloads\my_history_book`)

| Script | Result |
|---|---|
| `python code/ch17/fix_checks.py` | PASS (141 checks) |
| `python code/ch17/xref_check.py` | PASS (124 tags, 108 cited numbers, 55 flags, 308 note definitions, 467 note uses) |
| `python code/ch17/problems.py` | PASS (52 checks) |
| `python code/ch17/units.py` | PASS (34 of 34 checks) |
| `python code/ch17/build_html.py` | PASS (`chapter17.html`, 584004 bytes, 3682 math items) |

A passing script does not remove B1 to B7: no script tests them. Three of the fixes below touch text that `fix_checks.py` asserts. B2 changes `I(\tau)` in the text asserted at `fix_checks.py` line 88 (item 5); change that string to `I(t')`. B3 adds the numbers 1480, 1508 and 3.2; `ep171_numbers.py` section 7 computes only the 1512 of Regnault's differences (line 159, labelled so), so add the fit minimum 1508.13 and the bound `451.6/0.305 = 1480.7` to item 11 of `fix_checks.py` (BRIEF rule 7). B1 and B7 change no asserted string.

## 5. Blocking defects

Each item gives line, defect, exact fix.

**B1. Lines 1546 and 1556 (and N5 row at 2458): `lambda` has two meanings.** Rule N1.1 says one symbol, one meaning. N2 line 2383 says "In the chapter, `lambda` is total heat only". (Sc) at 1546 uses `lambda` as a scale factor, and the proof of (17.103) at 1556 uses `lambda = Q_1'/Q_1`. The repair of item 18 renamed the scale factor of §17.7 only. Fix: at 1546 write "for each $\Lambda > 0$ there is an engine with $\Lambda Q_1$, $\Lambda Q_2$, $\Lambda W$ and the same ratio"; at 1556 write "by $\Lambda = Q_1'/Q_1$"; in the N5 row of $\Lambda$ (2458) change the meaning cell to "scale factor of the mass of a body (§17.7) or of the size of an engine (§17.6)" and the last cell to "(Sc) in §17.6; Lemma 2 of proof 5 in §17.7".

**B2. Lines 1181-1193, 1660, 2223, 2381, 2446: `tau` has three meanings and the note that denies it is false.** N2 line 2381 says the chapter does not use `tau` except in copies of Rankine's equations. The chapter uses `tau` as a temperature variable of integration in the Lemma of §17.4 (`H(b_1,b_2,tau)`, `I_p(tau)`, `I(tau)`; lines 1181, 1183, 1187, 1191, 1193 and N5 at 2446) and in its restatement at 1660 (`I(tau) dtau`), and as a time in the proof of (17.155) (`tau_0`, `tau_0 + Delta`; line 2223). Rankine's `tau` is a third meaning; Clausius's `tau` (lines 757-808) and Thomson's `tau` (line 1645) occur in quotes. Fix: (a) in 1181-1193, in 1660 and in the N5 row at 2446 replace `tau` by `t'` (N5 row 2442 already defines `t'` as a variable of integration; add "§17.4" to its place column); (b) at 2223 replace `tau_0` and `tau_0 + Delta` by `\vartheta_0` and `\vartheta_1` (two times), and add `\vartheta_0, \vartheta_1` (times) to N5; (c) rewrite line 2381 to: "The chapter uses $\tau$ only in copies of equations of Rankine and Clausius and in quotes of Rankine, Clausius and Thomson."

**B3. Line 399 and the table row at 388: grid result stated as interval result; the source of the row is not named.** The row "`J` at which `h` would be 0" (3241, 2541, 2071, 1759, 1512) belongs to the second row of the table (Regnault's differences): `(0.305 + 2.029) 423.55/0.305 = 3241`. For the fit (29.) the values are 3103 at 0 deg and 1508.13 at 200 deg (computed on a 0.1 deg grid; minimum at 200 deg). Line 399 says "From 0 deg to 200 deg the smallest value of this `J` is 1512 kg m, at 200 deg ... 3.29 times". This is not an interval result for either source. Fix: label the row "`J` at which `h` would be 0, from Regnault's differences (row 2)"; replace the first sentence of 399 by: "For the fit (29.), the proof above gives `J` at which `h = 0` not smaller than `451.6/0.305 = 1480` kg m on the whole interval 0 deg to 200 deg, that is 3.2 times the largest value of the record, 460 (the computed minimum is 1508 at 200 deg). With Regnault's differences the smallest value at the points of the table is 1512 at 200 deg, 3.29 times 460."

**B4. Line 2179, (17.153): five table rows give an interval statement.** The statement reads "-h > 0 from 0 deg to 200 deg in both columns". The table has five rows. For the second column (Table I of Thomson's Account) there is no formula in the record. Fix: write "-h > 0 at t = 0, 50, 100, 150, 200 in both columns of the table of §58; for the column of Clausius, -h > 0 on all of [0 deg, 230 deg] by (17.71)". Also change "from 0 deg to 200 deg" in the sentence at 2183 that refers to this table, if it repeats the claim.

**B5. Line 1662: wrong reason.** "by (Sc) it does not depend on the size of the cycle, so not on `dv`". (Sc) scales one engine. Two cycles with different `dv` are not scaled copies. Fix: replace the clause by "and, by the second part of (17.103), the ratio is the same for every reversible engine between these two reservoirs, whatever its size, so it does not depend on `dv`" and delete "by (Sc)".

**B6. Line 1458: the word "only" is not proved.** "coincide only when the gas law (C1) and the equivalence (C4) are added". (17.80) proves that the two formulas coincide under (C1) to (C4). It does not prove that they coincide only then. Fix: write "(17.80) shows that the formula of Clausius and the formula of Rankine coincide when the gas law (C1) and the equivalence (C4) are added to (C3); with the data of 1850 their second terms are equal only if `J = J*` (17.88)."

**B7. Line 392: `X` has two meanings and the same quantity has a second name.** The repair of item 11 names `X(T) = (T/p) dp/dT = beta'/T + 2 gamma'/T^2`. N5 row 2454 gives `X` the meaning "a machine" (§17.6, lines 1593-1595). N5 row 2447 names the same quantity `Theta`, defined in §17.5, (17.81). Fix: at 392 write `\Theta(T)` in place of `X(T)` (4 places: the definition, "X decreases", "X(474.6)", "X(274.6)") and add after the first use "(\Theta is defined in §17.5, (17.81))". The strings that `fix_checks.py` item 11 asserts do not contain `X`.

## 6. Non-blocking defects

- N1. Line 2204-2223: state in (A2) that the pressure on a face is the thermodynamic pressure (viscous normal stress at a section is neglected). Gap (b), one clause.
- N2. Line 2132: replace "The steam does the work integral p ds in its expansion and the work p2 (s2 - s1) against the constant outer pressure" by "The work `integral p ds` along the line of saturation enters the change of `U`; the work done on the outside is `p2 (s2 - s1)`".
- N3. Line 1155-1158: "The difference is 0.26 per cent" does not say which pair. The printed pair 437 and 435.5 differs by 0.34 per cent; 436.64 and 435.51 (`257 s` for `s = 1.699` and `1.6946`) differ by 0.26 per cent. Name the pair.
- N4. Line 2223: `B` names a body of steam; N2 line 2378 has `B(t)`. Line 2223 also uses `Delta` for a time; `Delta` is used at 1709 and `Delta_S`, `Delta_R` in §17.3. Rename the body to `\mathfrak M` and the time to `\vartheta_1 - \vartheta_0` (with B2).
- N5. N1 rule 3 (2327): "Over a cycle `oint c_r dT = 0`" needs "`c_r` depends on `T` only" (stated only at 1943). Add the condition.
- N6. Line 1988: the letter `m` (mass) is not in N5. Add one row, or write "a body of mass $m_0$".
- N7. Lines 1694-1709: the index `k` and `u_k` use `k`, which is also `c_p/c_v` (N2 2358). Use `j` for the index.
- N8. Lines 898-908 (time order): the chapter keeps the dated return to May 1850. FIXES.md says why. I accept this. It conflicts with CH17-PLAN section 10 rule 4 only if the plan is not amended.
- N9. Line 2093: Thomson's footnote date "December 1850" is quoted from p. 474 (EVIDENCE.md 15d, image leaf 496, labelled IMG, and note 178-2). LEDGER.md E11, last sentence, says that the "December 1850" of the first agent is "not re-read". The two files disagree on whether the page was re-read. Either re-read leaf 496 and make both files say so, or add "(read in EVIDENCE.md only)" to note 178-2. The chapter's text at 2305 already states both dates.
- N10. The Not found list (59 items) agrees with the places where the text says "not found". Item 20 is correct after the repair of item 15.
- N12. Line 1709: add the clause "the remainders `O(y_k^2) = O(Delta^2)` are `o(Delta)` per term, so they are inside `n o(Delta)`" (see section 3).
- N13. Line 2255: the claim "by (17.86) ... the heat content of the vapour is `c_p t` plus a constant" cites the wrong result. (17.86) is the slope of the total heat of saturated steam. The claim follows from (C1), (C2) and (17.33): `U = c_v t + const`, `p v = R (a+t)`, so `U + A p v = (c_v + A R) t + const = c_p t + const`. Replace "by (17.86) of §17.5" by "by (C1), (C2) and (17.33)".
- N14. Line 1438 ("All columns have `h < 0` from 0 deg to 200 deg") has the form of (17.153). At 1438 the phrase "All columns" refers to the five rows of the table, so the claim is limited; I rate it non-blocking. At 2179 the claim is a numbered display with a status label, so I rate it blocking (B4). The fix is the same.
- N15. Checks not done: I read from the notes only 178-2, 178-23 and 178-24 (and the quotes of 175-27 to 175-30 against the scan); I did not read lines 108-154 and 586-627 (renames of item 18) except through the symbol search of section 1; the letter `Y` (a second machine, lines 1597-1599) is not in N5.
- N11. `ep17*` check scripts still test the episode drafts (FIXES.md says so). `fix_checks.py` tests the chapter; it did not catch B1 to B7 because it checks only the repaired places.

## 7. Overall

Axis P: the proofs of 17.8 have no gap of types (a) to (f) that I found; B4 is a gap of type (b)/(d) in a statement of 17.8; B3, B5, B6 are in results of 17.1, 17.5 and 17.6. After B3 to B6 and N1 the chapter has `g = 0` for the results that I read. Axis O: B1, B2 and B7 must be repaired before N1.1 (one symbol, one meaning) holds.
