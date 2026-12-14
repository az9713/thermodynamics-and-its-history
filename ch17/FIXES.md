# Repairs of chapter 17 after REVIEW-CODEX.md

Date: 10 December 2026. File repaired: `ch17/chapter17.md` only (the episode drafts `ep17*.md` are superseded and were not changed; `assemble.py` was not run). Review lines refer to the reviewed file (SHA-256 `5a094e96…`, 3172 lines). New lines refer to the repaired file (3190 lines). Each repair was derived again before the edit; no review item was accepted without that derivation.

Check script: `code/ch17/fix_checks.py` (PASS, 141 checks). For each item it asserts that the old printed text is absent, that the new printed text is present, and that the printed expression or number is right (SymPy, mpmath, or the numbers of the printed text).

## Blocking defects: 18 accepted, 0 rejected

| # | Review line | Verdict | What changed | New line | Check |
|---|---|---|---|---|---|
| 1 | 326 | Accepted. From $\ln s = \ln R + \ln T - \ln p$ and (29.), $\frac{T}{s}\frac{ds}{dT} = 1 - \frac{\beta'}{T} - \frac{2\gamma'}{T^2}$; the printed $+\frac{2\gamma'}{T^2}$ was wrong. | Sign corrected; the source of the step named. | 326 | item 1: the printed bracket, the old bracket fails, the first form of (17.14) from the printed $\delta T$ |
| 2 | 472 | Accepted. At the volume $v+dv$, $bk = R\,dt/(v+dv)$. | Exact height stated, expanded as $R\,dt/v + O(dv\,dt)$; the difference times the base is of the third order. | 474 | item 2: exact identity, area, third-order remainder ($-R/v^2$ times $\nu^3$) |
| 3 | 846 | Accepted. Typographical. | $A\,w$ to $A\,W_{\rm s}$. | 827 | item 3: (17.48) with $A\,W_{\rm s}$ |
| 4 | 882–891 | Accepted. (H6) gives $\zeta = dt/C + o(dt)$ only. | (17.51) now ends in $o(dt)$, with the exact identity $\frac{\zeta}{1-A\zeta} = \zeta + \frac{A\zeta^2}{1-A\zeta}$ and the bound $1 - A\zeta > \frac12$ written out; a sentence says that $dt^{3/2}$ is not excluded. | 893–894 | item 4: identity; with $\zeta = me + e^{3/2}$ the remainder is $o(e)$ and not $O(e^2)$ |
| 5 | 1173–1179 | Accepted. A continuous adiabat graph does not give a defined line integral $\int p\,dv$. | (H1): $p$ and $\partial p/\partial t$ continuous; (H3): adiabats $v_{\rm ad}$ continuously differentiable. Green's theorem replaced by a complete computation: $\mathcal H(b_1,b_2,\tau) = \int_{b_1}^{b_2}p\,dv$, chain rule, the four legs, the adiabat terms cancel, $W = \int_{t-dt}^t I(\tau)\,d\tau$. The region is shown to lie in $D$ for small $dt$. | 1175–1193 | item 5: the four legs equal $\int I\,d\tau$ for a non-polynomial $p$ and two curved $C^1$ adiabats (mpmath, 30 digits) |
| 6 | 1644–1659 | Accepted. The reviewer's $C^1$ counterexample holds (checked). | The $O_3$ lemma removed. New proof by limits only: for fixed $dv$, $\eta \to 0$ by (17.76) of §17.4; (Sc) makes the quotient independent of $dv$; then $dv \to 0$. Assumptions reduced to $p$, $\partial p/\partial t$, $l_v$ continuous, $l_v > 0$, $C^1$ adiabats. The counterexample is printed; `ep176_algebra.py` is called an example, not a proof. | 1652–1668 | item 6: counterexample satisfies (17.108), remainder $Je^{5/2}$, not $O(e^3)$; the $dv \to 0$ limit on an example |
| 7 | 1933 | Accepted. $d\varphi/dT = -g$ gives $\varphi(T_1)-\varphi(T_2) = -\int_{T_2}^{T_1} g\,dT$. | $\psi_R := \varphi_R(v_{\rm ad}(T_1),T_1) - \varphi_R(v_{\rm ad}(T_2),T_2) = -\int_{T_2}^{T_1} g_R\,dT$; the chain-rule step written out; a sentence says the sign does not enter (64.). | 1937–1951 | item 7: gas adiabat, $\psi_R = -\int g_R$, the old sign fails |
| 8 | 1919 | Accepted. $\int_\infty^v R/v'\,dv'$ diverges. | Finite reference volume $v_{\rm ref}$; $\varphi_R = \int_{v_{\rm ref}}^v (\partial p/\partial T)_v\,dv'$; (17.135) derived from (17.4) and (17.7) directly, with the term $-(T-\kappa)R\,\partial\mathcal U/\partial T(v_{\rm ref},T)$; $g_R = \frac{c_{\rm r}}{T-\kappa} - R\,\partial\mathcal U/\partial T(v_{\rm ref},T)$, which is Rankine's coefficient when $\mathcal U(v_{\rm ref},T) = \kappa/T$. Lemma 3 restated with $J\,\delta Q$, $g_R$, $G_R$. | 1925–1951, 2004–2006 | items 8 and 16: divergence; both coefficients of (17.135) from (17.4) for a model with $\mathcal U = \kappa/T + w_0T/v$; the (63.) term as $v_{\rm ref} \to \infty$; Lemma 3 cross derivatives |
| 9 | 1972–1974 | Accepted. Uniform state alone does not give extensive heat and work. | Lemma 2 adds (v) extensive simple compressible body, no surface or other non-scaling term, and (vi) the scaled copy can be run; status line names (i), (v), (vi); scale factor renamed $\Lambda$ ($\lambda$ is total heat). | 1988–1990 | item 9: text present; scaling identity |
| 10 | 2272–2279 | Accepted. D11.3 is a measurement on air. | New (A8): one interval of temperatures, $U$ of class $C^1$, $c_p = U_t + AR > 0$; the counterexample $U = -AR(a+t)$ printed. | 2295 | item 10: $U_v = 0$, $c_p = 0$, constant heat content; $d(\text{heat content})/dt = c_p$ |
| 11 | 375–399 | Accepted. | (17.16) split: for the fit (29.), $h<0$ on all of $[0°,200°]$, with a new interval proof ($X$ decreasing, $p$ increasing, $h \le 0{\cdot}305 - 451.6\,A$; $-0.677$ at $J = 460$, $-0.761$ at $J = 423.55$); for Regnault's central differences, $h<0$ at the points of the table only, the difference named as an approximation of the derivative. | 379, 382, 390–392 | item 11: all printed numbers recomputed; $X$ decreasing and $p$ increasing on a 0.1° grid; $h$ below the bound for the six values of $J$ |
| 12 | 1156 | Accepted. | $257 \times 1.698 = 436.39$ rounds to 436; with 257.17 it is 436.67, which rounds to 437; the $\sigma$ term (0.26) crosses the boundary 436.5 but is too small for the difference 1.1. | 1158 | item 12: both roundings, $s = 1.6946$, 435.5, 436.6, 1.1, 0.26 |
| 13 | 997 | Accepted. EVIDENCE 5614–5615 (Clausius p. 506–507) separate the inputs. | Clapeyron: experimental $dp/dt$, $s$, $r$ at four boiling points; Thomson: Regnault's $r$, $dp/dt$, and $s$ from the gas law, by his own words a provisional aid. Note 174-10 cites [Q506-a], p. 506–507. | 999, 2858 | item 13: new text present, old absent |
| 14 | 2289, 3164 | Accepted (quotes supplied, not deleted). | The two LEDGER E17 quotes (Clausius p. 389, Thomson p. 447), *Phil. Mag.* ser. 4 vol. 11, dates as in the ledger, outside the chapter. Note 178-24 says that the ledger does not tie each date to a document and that the place is not in the record. | 2305, 3182 | item 14: each quote is in LEDGER.md and in the chapter |
| 15 | 1430–1446 | Accepted; repaired with the English first printing (found). | See "Item 15" below. German blocks and back-translations removed; English quoted from the page images. | 1444–1458, notes 175-27 to 175-30, 176-2, 176-4; lines 1286, 1462, 1476, 2305, 2489 | item 15: German strings absent, five English strings present; 1252/1389.6 = 0.901, ⅞ = 0.875 |
| 16 | 2311, 2329, 1905 | Accepted. | N1 rule 3 and the N2 row of $\delta Q$ now give $J\,\delta Q = c_{\rm r}\,\delta T - \delta Q'$ and, over a cycle, $-\Delta Q'$. (17.135) keeps $J\,\delta Q$; "(A = 1)" removed. | 2327, 2345, 1932, 1911 | items 8 and 16 (as above); old strings absent, including "his $\delta Q'$ is heat given out" in the §17.7 Symbols paragraph |
| 17 | 2338, 2362, 2424, 2428, 2548 | Accepted. | $\mu$: kg·m per heat unit per °C; $B(t)$: heat unit per °C; $F$: kg·m per heat unit ($F/J$ no unit); $\nu$ no unit, $\alpha$ m³/kg, $\beta$ °C; Solution 17.4: ft·lb per thermal unit per °C. | 2354, 2378, 2441, 2445, 2566 | item 17: unit algebra for $\mu$ and $B$; table strings present |
| 18 | 1871–1895, 2413, 2438–2440 | Accepted. | Renames, each with one meaning (grep of the math segments): $K_\mu$ (Thomson's free constant), $z$, $\alpha_\mu$, $f_4$ (proof 4; dummy $y$ removed); $w_{\rm vort}$ (§17.1), $w_{\rm ad}$ (§17.2), $w$ kept for flow (§17.8); $\varphi_R$, $\psi_R$, $g_R$, $G_R$, $v_{\rm ref}$ (§17.7; Rankine's $\varphi$, $\psi$ kept in his copies); $\varphi_{\rm s}$ and $v_{\rm ad}$ (§17.2, was $\varphi$, $X$); $v_{{\rm ad},1}$, $v_{{\rm ad},2}$, $I$, $I_p$, $\mathcal H$ (§17.4, was $\varphi_1$, $\varphi_2$, $F(\tau)$); $\psi_{\rm at}$, $D_{\rm at}$ (§17.1); $F_{\rm sat}$ (§17.1, was $F$); $g_U$ (§17.2, was $g$); $K_{\rm r}$ (§17.6, was $K$); $\Lambda$ (§17.7). N5 rewritten: the sentence that allowed local meanings is replaced; the "copies only" claim corrected. Also changed: results list line 68, §17.6 line 1813, Problem and Solution 17.5. | 108–154, 351–357, 586–627, 1175–1193, 1628, 1813, 1877–1905, 1911–2006, 2429–2460, 2542, 2568 | item 18: old forms absent, new forms present; $k/J$ only in Thomson's copies and note 177-2; no plain $w$ before §17.8 |

### Item 15: the English first printing was found and compared

- Item: archive.org `londonedinburg3371850lond`, *The London, Edinburgh and Dublin Philosophical Magazine*, 3rd ser. vol. 37 (1850), Smithsonian Libraries scan. Found with the advanced search (query on title and `volume:37`). Search time about 10 minutes.
- Pages: article L, p. 386–389. Page images read: `/page/n399` to `/page/n402` (the image index is one less than `leafNum` of `page_numbers.json`). The quotes were transcribed from the images, not from the OCR text, which has errors ("resultisannounced", "Zths", "your bell").
- Number and month: the signature line on p. 385 reads "Phil. Mag. S. 3. Vol. 37. No. 251. Nov. 1850."; p. 387 carries "2 C 2". This agrees with Thomson's own footnote of 1851 ("Nov. 1850"); the chapter gives no cause for his other date, "December 1850".
- Comparison with the German translation (*Annalen* 81, p. 477–480): the content of the quoted passages agrees; the English adds Joule's covering letter, the friction explanation of p. 387–389 (which the German has on p. 478–479, read in OCR only), and the editor's footnote. Thomson's copy of Rankine's sentence has no comma after "liquefied"; Rankine's first printing (§17.1) has one. The chapter says so.
- Not changed: LEDGER.md E5 still records the first printing as "not opened" (the brief allows edits to `chapter17.md` only); note 175-27 says that the ledger entry is older than this reading.

## Non-blocking defects

| Review line | Done? | What changed (new line) |
|---|---|---|
| 898–908 time order | Not moved | The explicit dated statement of the return to May 1850 is kept, as the task allowed. A move of the posts and of the Holtzmann dispute to later episodes would change three episodes and the join tests; not simple. |
| 425–427 return link of 17.1 | Done | One sentence on Rankine's supplement of 2 December 1850, with its quoted list of corrected places, flagged "(§17.5 gives the supplement)", note 175-19 (427). No link to the Berlin report is implied. |
| 2259–2267 friction | Done | The conclusion is now conditional on the stated model of dissipative deceleration; the text says that an entropy balance and an exit arrangement would be needed for a general claim, that the real jet mixes, and that the hand sensation is not established (2283). |
| 1426 sign of $h$ and (C1) | Done | The two routes are separated: (17.15)–(17.16) use the gas law; (17.85) uses $C = A(a+t)$ and Regnault's $r$, no gas law for saturated steam (1440). |
| 2239 scope of the ideal-gas exit temperature | Done | A sentence says that the exit temperature is a separate comparison, that the script neglects $\sigma$ there, and that it does not combine Regnault's total heat with these assumptions (2255). |
| 2532 check count | Done | "39 checks" to "52 checks" (2550). |
| 2554 Solution 17.7 | Done | Root enumeration replaced by $P'(t) = 1 + 0{,}00004\,t + 0{,}0000009\,t^2 \ge 1$ for $t \ge 0$, $P(0) < 0$, intermediate value theorem; the script computes the root 484.44 (2572). Checked in `fix_checks.py`. |
| Source limitations | Not changed, except one | Not-found item 20 rewritten: the English first printing is now opened; p. 478–479 of the German translation stay OCR only (2489). The other limitations are unchanged; no historical fact from outside the record was added, except the page images of item 15. |

## Repairs after the final self-review

- §17.7 Symbols (1911): $\delta Q'$ is heat developed; $\delta Q' - \delta Q$ is the heat emitted in (63.), with Rankine's words (item 16).
- Note 176-1 now rests the date line and Joule's covering letter on the first printing (p. 386–387); the reprint of 1882 is named second.
- "other conclusion" corrected to Thomson's words "another conclusion"; note markers added to the footnote sentence (1448) and the summary of p. 387–389; note 175-28 states that inner double quotation marks are printed as single.
- Footnote asterisks in the quotes of p. 387 and p. 389 escaped (1446, 1448, 1456, 1458); before, the HTML set "published in Poggendorff's" in italics.
- §17.6: the history sentence "An earlier form of this proof claimed" replaced by a statement that the stronger claim is false under the assumptions; the unsourced example "as for water below 4°" deleted.
- §17.1 line 127: Rankine's $D$ named $D_{\rm at}$ in chapter form; N5 row adds $I_t$ of (A8); the question to chapter 18 (2315) now names $c_p > 0$ (A8).

## Left open

- Letters that still have more than one use, and why they were left: $\omega$ (§17.6) against $\omega_1$, $\omega_2$ (§17.3), and $\Phi$ (§17.6) against $\Phi_1$, $\Phi_2$ (§17.2) are different written symbols; $D$ is "a domain of states" in §17.2, §17.4 and §17.6 (one meaning); $P$ (§17.6) clashes only with Rankine's $P$ inside his copies (N1 rule 1); $\varepsilon_D$ (§17.4) and $\epsilon$ (base of logarithms) are different glyphs. The labels (H1), (A1), and so on name different assumptions in different proofs; N5 now says that each set is defined at the head of its proof. A systematic search for clashes beyond the N2/N5 letters (for example $q$, $u$, $\Delta$) was not made.
- `ep17*` check scripts still test the episode drafts, not the chapter (CHECKS.md says so).
- The chapter needs a second review; passing scripts do not prove that no printed error remains.

## Final repair pass (REVIEW-2A, REVIEW-2B, REVIEW-2-PARTIAL), 2026-12-10

Each item was verified before the edit: by derivation, by a computation in `code/ch17/fix_checks.py`, or by a grep of LEDGER.md and EVIDENCE.md lines 5080 to 9477. Line numbers are lines of `chapter17.md` after this pass. "fc" = `fix_checks.py`, block "final repair pass", with the item label; "scan" = `code/ch17/symbol_scan.py` (new). `assemble.py` was not run.

### REVIEW-2A, blocking

| Item | Verdict | Change | Line | Check |
|---|---|---|---|---|
| B1 $\lambda$ as scale factor | Accepted | (Sc) and the proof of (17.103) write $\Lambda$; N5 row of $\Lambda$ names both uses (§17.6 engine size, §17.7 mass) | 1546, 1556, N5 | fc 2A-B1; scan ($\lambda$ in §17.6 only on lines that name Thomson) |
| B2 $\tau$ with three meanings | Accepted | Lemma of §17.4: $\tau \to t'$, $\tau^* \to t^*$ (46 places); restatement in §17.6: $I(t')\,dt'$; proof of (17.155): body $\mathfrak M$, times $\vartheta_0$, $\vartheta_1$; N2 note on $\tau$ rewritten (copies, quotes, Gap (vi)); N5 rows updated | 1181–1193, 1660, 2223, 2381, N5 | fc 2A-B2, item 5 string updated; scan ($\tau$ has no own meaning; none in §17.4, §17.8) |
| B3 grid result as interval result | Accepted | Row 388 labelled "from Regnault's differences (row 2)"; 399: fit bound $J \ge 451.6/0.305 = 1480.7$ on the whole interval (3.2 times 460), grid minimum 1508 at 200° (3103 at 0°); Regnault's differences 1512 at the points of the table, 3.29 times 460 | 388, 399 | fc 2A-B3 (computes 1508.13, 3102.86, 1480.66 from the printed bracket and 1480.6 from the unrounded one; the five row values from the printed $h$ within the rounding of $h$) |
| B4 (17.153) five rows as interval | Accepted | Display states the five rows; next sentence: third column is Clausius's (17.70), so $-h>0$ on $[-20°, 230°]$ by (17.71); no claim between rows for the second column. 1438 (2A-N14) limited the same way | 2179, 2183, 1438 | fc 2A-B4 (parses the five rows; column 3 equals (17.70) within 0.001) |
| B5 wrong reason "by (Sc)" | Accepted | The reason is now the second part of (17.103) (same ratio for every reversible engine between the two reservoirs, whatever its substance and size); the duplicate clause was merged | 1662 | fc 2A-B5 |
| B6 "only when" | Accepted | "coincide under (C1) to (C4) ...; with the data of 1850 their second terms are equal only if $J = J^*$, (17.88), with $\sigma$ neglected" | 1458 | fc 2A-B6 |
| B7 $X$ with two meanings | Accepted | §17.1 writes $\Theta(T)$ (8 places) with the flag "($\Theta$ is defined in §17.5, (17.81))"; N5 row of $\Theta$ names §17.1 | 392, N5 | fc 2A-B7; scan ($X$ only in §17.6) |

### REVIEW-2A, non-blocking

| Item | Verdict | Change | Line | Check |
|---|---|---|---|---|
| N1 pressure on a section | Accepted | (A2): the force on a section is the pressure of the state; normal viscous stress neglected | 2208 | fc 2A-N1 |
| N2 wording of Case II | Accepted (derived: $\int h\,dt - A\int p\,ds = \Delta U$ along saturation by (17.6)) | The outer work is $p_2(s_2-s_1)$; $\int p\,ds$ enters through the change of $U$ | 2132 | fc 2A-N2 |
| N3 which pair is 0.26 % | Accepted | 436.6 against 435.5 is 0.26 %; printed 437 against 435.5 is 0.34 % | 1158 | fc 2A-N3 |
| N4 $B$ and $\Delta$ in the proof of (17.155) | Accepted | Done with B2 ($\mathfrak M$, $\vartheta_0$, $\vartheta_1$); N5 row added | 2223, N5 | fc 2A-B2 |
| N5 $\oint c_{\rm r}\,dT = 0$ | Accepted | N1 rule 3 states the condition "$c_{\rm r}$ depends on $T$ only" | 2327 | fc 2A-N5 |
| N6 letter $m$ | Accepted | Lemma 2 writes $m_0$; N5 row; N2 row $x$ now gives Rankine's $m$ (weight still vapour) in his column | 1988–1990, N2, N5 | fc 2A-N6; scan ($m$ only in copies of Clausius and Rankine) |
| N7 index $k$ | Accepted | Index $j$ in the proof of (17.112); the step is $\Delta_n$; N5 row (it named "(17.115)"; the proof is of (17.112)) | 1694–1709, N5 | scan (no $k$ in that proof); fc 2A-N7 |
| N8 time order 898–910 | No change | The reviewer accepts the stated return to May 1850; FIXES.md (first pass) gives the reason | — | — |
| N9 "December 1850" not re-read | Accepted | Note 178-2 says the date is read in EVIDENCE.md (batch 15d) only, and quotes LEDGER E11 "a different note on p. 474, not re-read". Leaf 496 was not re-read in this pass | 3146 | fc 2A-N9 |
| N10 Not found list | No change | The reviewer found no defect | — | — |
| N11 `ep17*` scripts test drafts | No change | True; `fix_checks.py` and `symbol_scan.py` test the chapter text | — | CHECKS.md |
| N12 sum of the $O(y^2)$ remainders | Accepted | One clause: $y_j = O(\Delta_n)$ uniformly, each remainder $o(\Delta_n)$, the $n$ remainders inside $n\,o(\Delta_n)$ | 1709 | fc 2A-N12 |
| N13 wrong citation (17.86) | Accepted (derived: (C2) gives $U = c_v t + $ const, (C1) gives $Apv = AR(a+t)$) | Cites (C1), (C2) and (17.33) of §17.2, with the three steps | 2255 | fc 2A-N13 |
| N14 line 1438 | Accepted | Done with B4 | 1438 | fc 2A-N14 |
| N15 $Y$ not in N5 | Accepted | N5 row of §17.6 adds $Y$ and the closed path $\Gamma$ | N5 | scan ($Y$ only in §17.6) |

### REVIEW-2B, blocking

| Item | Verdict | Change | Line | Check |
|---|---|---|---|---|
| B1 Joule's account of Oxford 1847 | Accepted; found in the record | EVIDENCE.md 9272 (Thompson, *Life*, vol. 1, p. 264, IMG; Joule 1885; type R) and 9273 (p. 264–265, Thomson 1882, type R). The text gives Joule's words first, then Thomson's with the restored sentence "So instead of rising ... I waited till it was over ...", then: both type R, 38 and 35 years after (code comment to fix_checks.py), this book does not decide. Note 176-8 gives both sources and types | 1480, note 176-8 | fc 2B-B1 (both quotes word for word in EVIDENCE.md and in the chapter) |
| B2 "autumn of 1851" | Accepted | 2099 and 2305: "a later number of volume 2 (the month was not read)"; note 178-24 keeps the ledger phrase only as a quote with "month of the second note not read" | 2099, 2305, 3190 | fc 2B-B2 ("autumn" only in note 178-24) |
| B3 dated claims with no note | Accepted | 2074: [^177-29] after the Old Ford numbers, [^177-37][^177-36] after (17.146); 2313: the claim "the start of the measurement" (no document) replaced by what note 178-25 supports, with the note; 2315: "took up the question with experiments" (no document of their object) replaced by "Chapter 18 takes up this question" and the dated experiments with [^178-25]; Not found item 60 added for the object of the experiments of 1852 | 2074, 2313, 2315, 2536 | fc 2B-B3 |
| B4 $\lambda$ | Accepted | = 2A-B1 | 1546, 1556 | fc 2A-B1 |
| B5 $X$ three meanings | Accepted | = 2A-B7, and the bracket of (17.22) in §17.4 is $\Xi$ (N5 row, local) | 392, 942, 944, N5 | fc 2A-B7, 2B-B5 (SymPy: ratio $= R\,dt/(v\,l_v) + O(dt^2)$) |
| B6 $g$ for $g_U$ | Accepted | $\partial g_U/\partial t$ | 595 | fc 2B-B6; scan ($g$ only in §17.1, §17.8) |
| B7 corner labels | Accepted | All point labels of §17.2 upright ($\mathrm a$ to $\mathrm d$, $\mathrm{ab}$, $\mathrm{bk}$, $\mathrm{ef}$, $\mathrm{og} = \mathrm{oe} + \dots$; 21 patterns); N5 row. The chapter prints no figures (no image in the file), so no figure letters to match | 467–641, N5 | fc item 2 string and 2B-B7; scan (no italic corner label) |
| B8 15 notes without D/R/H | Accepted | Letter added to each, after checking the cited source: H for the 9 absence or classification notes; D (page map) for 171-37, 175-12, 175-25, 176-31; D (OCR only) for 176-17, 178-3. Also 175-5 ("only H") now ends "Type H" | notes | fc 2B-B8 (all 308 notes match "Type D/R/H") |
| B9 $\tau$ | Accepted | = 2A-B2 | — | fc 2A-B2 |
| B10 $F$ and $P$ | Accepted | 357: $F_{\rm sat}$; Solution 17.7: the polynomial is $f_7$ (as $f_4$ of Problem 17.5), N5 row | 357, 2580, N5 | fc 2B-B10, "sol 17.7" string updated |

### REVIEW-2B, non-blocking

| Item | Verdict | Change | Line | Check |
|---|---|---|---|---|
| N-1 garbled last sentence of 17.5 | Accepted | Rewritten with Thomson's paper as subject | 1462 | fc 2B-N1 |
| N-2 return link of 17.7 | Accepted; document found | Rankine's footnote of 7 June 1851 (Phil. Mag. ser. 4, vol. 2, p. 65; EVIDENCE.md 8181), quoted: it prints $(\tau_1-\tau_0)/(\tau_1-\kappa)$, (17.137), and cites "vol. xx. part 2" for it and for the comparison with the Old Ford engine; note 178-20 | 2074 | fc 2B-N2 (quotes word for word) |
| N-3 time order | No change | Reviewer accepts | — | — |
| N-4 date of 18 Feb 1850 | Accepted | Caveat in the text: heading of p. 36, inference for p. 42, note 172-2 | 439 | fc 2B-N4 |
| N-5 small letters | Accepted | $e$ removed (counterexample written with $\eta$); "$\Delta = 80°$" removed; $\Delta$ of (17.112) is $\Delta_n$; $M \to M_{\log}$ in both places (N5); $\Gamma$ in N5; forward use of (17.118) flagged "(defined in §17.6, below)"; index $k \to j$; the bare $G$ of Green's theorem in §17.2 (a region; $G$ is the coefficient of $dt$ in §17.6) is now $G_\nu$ | 1668, 1061, 1709, 1041, 1065, 1581, 619, N5 | fc 2B-N5, item 6 string updated; scan ($G$ only in §17.6) |
| N-6 0.98671 | Rejected (the only rejection) | With the exact inputs, $(1-\epsilon^{-10/373})/(10/373) = 0.986714$, which rounds to the printed 0.98671; the reviewer's 0.986727 uses the rounded 0.026810 in the exponent | — | fc 2B-N6; problems.py P4 |
| N-7 note 178-27 | Accepted | Lists the notes of the events and of the absences | 3196 | fc 2B-N7 |
| N-8 "No personal contact" four times | Accepted | Kept in §17.1 (429) and §17.8 (2309); 1223 and 1250 now refer to §17.1 | 1223, 1250 | fc 2B-N8 |
| N-9 partial review items | Accepted | = 2A-B5, 2A-B6, 2A-N12 | — | — |
| 4.2 plain $c$ for $c_{\rm liq}$ | Accepted | 1803 and 2140 write $c_{\rm liq}$. The scan found more: the chapter-form equations of Thomson's steam in §17.6, (17.121) to (17.124) and the lines between, printed Thomson's $c$; now $c_{\rm liq}$ in 6 places. Copies of Clausius and Thomson keep $c$ (N2, row $c_{\rm liq}$) | 1765, 1772, 1785, 1789, 1791, 1798, 1803, 2140 | fc "c_liq"; scan ($c$ has no own meaning; only in copies) |

### REVIEW-2-PARTIAL

| Item | Verdict | Where |
|---|---|---|
| 1709 remainders | Accepted | 2A-N12 |
| 1662 reason | Accepted | 2A-B5 |
| 1458 "only" | Accepted | 2A-B6 |

### Symbol scan (step 1 of the task)

`code/ch17/symbol_scan.py` lists 261 symbols (letter, alphabet, subscript) with their sections (`--list`), and checks: (a) 17 letters ($\lambda$, $\Lambda$, $\tau$, $X$, $Y$, $\Theta$, $\Xi$, $g$, $F$, $P$, $e$, $B$, $m$, $\Delta$, $G$, $c$, $k$) have their one meaning in the allowed sections, other uses only in copies or mentions of an author's letter (copy sections and line markers set by reading each place); (b) every symbol in the first column of an N5 row is used outside quotes only in the sections that its N5 rows name (37 rows, read mechanically from the rows; the sections of all rows that contain the symbol are merged, and a letter that N2 declares in any column is left to N2 and to rule (a)); (c) every bare letter outside quotes in §17.1 to §17.8, Problems and Solutions is declared, as an exact symbol, in N2/N5 (any column) or is an operator letter ($d$, $O$, $o$, $\pi$); (d) every symbol with a word or letter as subscript is declared in N2/N5 or defined in the text at first use (21 such, listed in the script with the place); (e) no italic corner label; (f) no index $k$ in the proof of (17.112). What it found and what was fixed in the text: $G$ as a region in §17.2 (619); $M$ for $M_{\log}$ left at 1065; Thomson's $c$ in the chapter-form equations of §17.6; $\xi$ (§17.2) and $\varpi$ (Thomson's copy, §17.7) not declared (N5 rows); Rankine's $m$ not in N2 (row $x$); $E_{\rm x}$ in Problem 17.6, $I(t')$ in §17.6, Rankine's $\nu$, $\alpha$, $\beta$ in §17.1 missing from their N5 rows (added). Read by hand because rule (b) passes them through the merge or the N2 exemption: $u$ is Rankine's radius fraction in §17.1 and Thomson's volume in his copies in §17.7 (N5 rows of $u$ and of $v_{\rm in}$); $D$ is a domain of states in §17.2, §17.4 and §17.6 (two N5 rows, one meaning) and Rankine's $D$ in his copy in §17.1; $\alpha$ of §17.1 is Rankine's; $K_\mu$ at line 68 is in the summary table of the head. The bare $c$ of §17.2 (641 to 715) is in Clausius's (6.), (III.), (IIb.) and (13), labelled as his, with "$c$ is $c_{\rm liq}$" at 655: no change. The $\lambda$ rule of §17.6 first accepted any line that names Thomson, so $\lambda$ in (Sc) at 1546 passed; it now accepts only lines that also print Thomson's $\gamma$ (1490, 1758, 1765, 1774, 1789). Mutations of the chapter, run on a copy: unchanged PASS; $\tau^*$ in §17.4, $\lambda$ at 1546, $\lambda$ at 1556, italic $bk$, $\iint_G$ at 619, $c$ in (17.124): each FAIL.

### Left open

- Leaf 496 (Thomson's footnote "December 1850") was not re-read; note 178-2 says so (2A-N9).
- The month of Thomson's second note (Phil. Mag. ser. 4, vol. 2, p. 273) is not in the record; the text says so.
- The letters that N2 declares for the whole chapter ($R$, $H$, $I$, $T$, $C$, $A$, $n$, $\sigma$, $\gamma$, $\mu$ and the others) are listed with their sections and checked for declaration, but not for one meaning: the scan does not decide, from the text, whether two uses in one section are the same meaning. Copies of an author's equation are recognised by section and by line markers set by reading each place, not by a parser of the copies.
- `ep17*` check scripts still test the episode drafts.

## Later corrections (2026-12-13)

Date: 13 December 2026. Files changed: `ch17/chapter17.md` (lines 2673, 2775, 2777, 2789, 3025, 3125; no other line), `ch17/chapter17.html` (rebuilt by `build_html.py`) and one row of `LIVES.md` (line 132). The episode drafts `ep17*.md` and `CH17-FRAME.md` were not changed (superseded). `assemble.py` was not run. Source of items 1 to 3: `ch13/FIXES.md`, item N9. Source of item 4: `ch15/chapter15.md` section 15.1 and note 151-7, and `EVIDENCE.md` Part 20 (REPORT 20.1, source 2). Source of item 5: `.ignore/step6/ch16/ch16-lives.md` and `EVIDENCE.md` Part 21.

| # | Line | Change | Evidence |
|---|---|---|---|
| 1 | 2775 (note 170-17) | The pages "p. 167, 173" are now named as the pages of the premises: p. 167 has Q = R(B - C log p), from which (IV.) follows; p. 173 has the relation for k from which (V.) follows. (IV.) is printed in Clapeyron only at p. 186 ("d'ou dQ = RC dv/v"); (V.) is not printed, and the step r = k/delta is made in chapter 13. | Page images of Clapeyron 1834 (XXIIIe cahier, print pp. 167, 173, 186) opened on 13 December 2026: p. 167 prints Q = R(B - C log p) and "dQ/dv ... CR"; p. 173 prints k = (1 - delta/rho)(dp/dt)C; p. 186 prints "Q = R(B - C log p), d'ou dQ = RC dv/v". No (V.) in the memoir. |
| 2 | 2777 (note 170-18) | The page to cite is p. 183, not p. 185. The first three values 1,365; 1,208; 1,115 have the inverses 0,733; 0,828; 0,897. The flag on the fourth value is kept and stated: 1/1,076 = 0,929, Clausius prints 0,930 (the inverse of 1,075), and 1,075 is printed nowhere (p. 183 has 1,076, p. 185 has 1,078). | Page images, p. 183: table of 1/C "1,365; 1,208; 1,115; 1,076". p. 185: "1,106" and "1,078" in the right column. 1/1,365 = 0,7326; 1/1,208 = 0,8278; 1/1,115 = 0,8969; 1/1,076 = 0,9294; 1/1,075 = 0,9302. |
| 3 | 3025 (note 174-10) | The flag on 1,106 against 1,115 is moved from the fourth value to the third (water at 100 degrees): p. 183 prints 1,115 (Clausius's ratio 1,22 fits it), p. 185 prints 1,106 (1/1,106 = 0,904, ratio 1,23). The flag on the fourth value is the one of note 170-18. The pointer to the frame item 13, which repeats the old wording, was removed. | Same page images as item 2; Clausius's ratios 1; 1,13; 1,22; 1,27 are those of the table in section 17.4 (line 1097). |
| 4 | 2673 (item 38 of "Not found") and 2789 (note 170-24) | The item now says that the first edition of Mayer 1845 was found and read: Bayerische Staatsbibliothek, Munich Digital Center, `bsb10134292`, printed page = image - 6, pp. 11 to 16 on the page images; p. 15 prints "367 m" from the inputs of pp. 13 to 14; the reprint of 1893 (pp. 55-56, machine-read) keeps the numbers of 1845 in a footnote and uses 425 m in its text. The month of issue is still not found. Note 170-24 cites the first edition, pp. 13-15, and names the reprint only as a second source. The licence of the scan is reading only, so no image is shown. | Chapter 15 section 15.1 (text before note 151-7, note 151-7, and the paragraph "The page that is read here is the first edition"); `EVIDENCE.md` lines 53738 to 53767 (REPORT 20.1, part 2: page map, inputs, result, reprint footnote). I did not open the Munich scan myself in this pass. |
| 5 | none in `chapter17.md`; `LIVES.md` line 132 | `chapter17.md` states no date of Thomson's peerage (searched for 1892, peerage, Baron, Largs, Jan.), so no change. The row of `LIVES.md` ("peerage (1 Jan. 1892)") was not rewritten; a sentence marked "Correction (2026-12-13, chapter 16 lives search)" was appended to its last cell: Thompson vol. 2 p. 913 prints "gazetted as Baron Kelvin of Largs" on February 23 and the seat in the House of Lords on February 25; 23 Feb. 1892 is a Tuesday and 25 Feb. 1892 a Thursday (computed). | `ch16-lives.md` (section 8, item 12; row L-V16-27): p. 913 read on the image (leaf 359). The year is not printed on that page. I did not reopen the page image in this pass. |
| 6 | 3125 (note 176-6) | Request of the coordinator: Thompson (1910) pp. 97, 133, 184 and 220 are read on page images in the chapter 16 lives search. `chapter17.md` cites none of pp. 97, 133 and 220 (searched in every line that names Thompson), so there is no mark to change for them. It cites p. 183-185 for the election and admission of Thomson, marked "OCR only". Changed in part: the minute and the printed words "Tuesday the 13th of October" on p. 184 are now marked as read on the page image; the date of the election on p. 183 and the certificate on p. 185 keep the mark "machine-read text only", because the lives report says p. 183 and p. 185 were used as OCR text. | `ch16-lives.md`, section 2.3 table rows "11 Sept. 1846; 13 Oct. 1846, chair" (OCR to IMG for p. 184: "the minute is word for word; 'Tuesday the 13th of October' printed; the date of the election, 'September 11, 1846', is on p. 183 (the page was downloaded; OCR text used)") and T22 ("IMG (p. 184); OCR (p. 185)"); `ch16/AGENT-REPORTS.md`, ep165+ep166 item 8 (names pp. 97, 133, 184, 220). The wording of the minute in the lives report agrees with the note. I did not reopen the page images in this pass. |

### Not changed, noted

- Item 5 of N9 (Clausius pp. 504-505 for (IV.) and (V.) in the text of D13.2 and in note 170-17) was not checked in chapter 13 either; it is unchanged.
- Item 50 of "Not found" (first printing of Joule 1850 in the Phil. Trans.), item 39 (Joule, Phil. Mag. XXVI p. 381) and the pages read in chapter 15 may also be out of date, because `EVIDENCE.md` REPORT 20.2 lists the first printing of Phil. Trans. 140 (1850) and Phil. Mag. 26 (1845) as read. The task named only item 38, so these were not touched.

### Scripts after the changes

`units.py`, `problems.py`, `symbol_scan.py`, `xref_check.py`, `fix_checks.py` (254 checks) and the 21 scripts `ep171_*` to `ep178_*` that write nothing: all PASS. Then `add_links.py` (0 added), `add_figures.py` (0 inserted), `break_wide.py` (0 wrapped), `build_html.py` (PASS) and `render_check.py 8817` (PASS: 0 overflow, 0 MathJax errors, 0 bad images, 19 images). The server `python -m http.server 8817` had PID 24480 (second run, after item 6; the first run used PID 47572, also stopped) and was stopped by that PID.

- 2026-12-13 (from ch19 S6c): item D4/13.1 is answered in ch19 (`.ignore/step6/ch19/ch19-engines.md`, EVIDENCE.md PART 23): Pambour's Equation A is on p. 103 of Pambour 1839 (image); Rankine's 6,277,560 is Pambour's calculated figure for a hypothetical Watt engine (p. 198); Pambour used Wicksteed's Old Ford data only in the Liege edition (pp. 321-324). The claim in `CH17-PLAN.md` line 51 and `ch17/ep177.md` note [^177-28] (working files) of a Cornish datum in Clausius, Annalen 79 p. 391, is not supported: p. 391 concerns locomotive exhaust steam. `ch17/chapter17.md` does not carry the claim (its note [^177-28] cites Rankine, Trans. RSE XX pp. 198, 200), so the chapter text needs no change. Chapter 19 states the answer.
