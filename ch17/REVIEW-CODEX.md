# Independent review of chapter 17

Reviewed 10 December 2026. **Verdict: FAIL acceptance check 3.12.**

Scope: the assembled `ch17/chapter17.md`, the local design/specification/brief/plan, relevant passages of `EVIDENCE.md` and `LEDGER.md`, and Python checks. No internet or original page images were accessed. Historical comparison means comparison against supplied source transcriptions, not fresh authentication of scans. Chapter line numbers refer to the reviewed 3,172-line file, SHA-256 `5a094e961b0b2939b84cab81f9a597772464ea822cffc4434af3d2caeb5636f5` (75,885 whitespace-delimited tokens including mathematics and notes).

Only this report was written. Scripts ran with bytecode writing disabled. No chapter, source, or script was changed.

## 1. Derive first

These derivations were made before opening the chapter's proofs. Here heat is received, work is delivered, U is measured in heat units, and A=1/J. T=a+t>0 is the stipulated gas-thermometer coordinate, without a later temperature definition.

### 1(a). First law, state function, and heat capacities

Assume a fixed mass of a simple compressible body, quasistatic work p dv, a heat differential form with state-dependent coefficients, and cycle equivalence for every admissible closed path:

\[
\oint(\delta Q-Ap\,dv)=0.
\]

Fix reference z0 and define

\[
U(z)-U(z_0)=\int_{z_0}^{z}(\delta Q-Ap\,dv).
\]

Two paths have equal integrals: follow one and the reverse of the other to obtain a closed path. Hence U is a state function and

\[
\boxed{\delta Q=dU+Ap\,dv=dU+AR(a+t)dv/v}
\]

for pv=RT. The gas law alone does not imply U=U(T). In general,

\[
c_v=U_T,\quad c_p=U_T+(U_v+Ap)(dv/dT)_p,
\quad (dv/dT)_p=R/p,
\]

so c_p-c_v=AR+(R/p)U_v. With the **additional assumption** U_v=0, equivalently isothermal heat equal to A times isothermal work,

\[
\boxed{c_p-c_v=AR.}
\]

Constancy of c_v in temperature is unnecessary.

**Comparison:** (17.20), lines 453-459; (17.24)-(17.25), 564-596; Nebenannahme (17.31), 691-699; (17.33), 705-711. The chapter constructs U on a rectangle, verifies both derivatives and additive-constant uniqueness, and explicitly separates the extra assumption. These steps agree. **No wrong step (d) in these final results.** Subsidiary geometry at line 472 contains a wrong exact equality; see section 6.

### 1(b). Coexistence equation and saturated-vapour specific heat

Assume reversible infinitesimal cycles, Carnot universality, mu=J/T, smooth liquid-vapour coexistence away from the critical endpoint, latent heat r>0, and D=s-sigma>0. Evaporating mass dm across temperature interval dt gives, to leading order,

\[
Q_1=r\,dm+O(\nu^2),\quad W=Dp'(t)dm\,dt+O(\nu^3),
\]

with dm,dt proportional to nu. Therefore

\[
\lim_{\nu\to0}\frac{W}{Q_1dt}=\frac{Dp'}r=\frac JT,
\qquad \boxed{r=AT(s-\sigma)\frac{dp}{dt}.}
\]

For h, take a unit-mass cycle: heat liquid along saturation from t to t+dt, evaporate, cool saturated vapour to t, condense. Define c and h as heat received per degree **along the saturation branches**, not generic constant-pressure capacities. Net heat is

\[
c\,dt+r(t+dt)-h\,dt-r(t)=(c+r'-h)dt+o(dt).
\]

Net work is Dp'dt+o(dt). The first law gives c+r'-h=ADp'=r/T, hence

\[
\boxed{h=r'+c-r/T.}
\]

**Comparison:** (17.28), lines 635-673; (17.62)-(17.64), 973-995; limit proof (17.76)-(17.78), 1173-1192; and (17.69)-(17.70), 1088-1112. The chapter obtains C=AT from (17.31), uses universality to transfer C to vapour, eliminates ADp', and substitutes the Regnault polynomial. The algebra agrees. **No wrong step (d) in (17.64) or (17.70).** The auxiliary limit proof needs better boundary regularity hypotheses.

### 1(c). Thomson's finite-range work

Assume constant J>0, continuous mu, reversible engines across subintervals, compatible scaling/composition, and no intermediate heat/work accumulation. Let q(t) be heat crossing level t, q(t_h)=H. An infinitesimal stage receiving q+dq and discharging q produces

\[
dW=Jdq=\mu qdt
\]

to first order. Thus q'/q=mu/J and

\[
\log\frac{H}{q(t_c)}=\frac1J\int_{t_c}^{t_h}\mu dt,
\qquad \boxed{W=JH[1-\exp(-J^{-1}\int_{t_c}^{t_h}\mu dt)]}.
\]

Finite-stage justification: discharge/intake is 1-F_k/J; multiply stage ratios and take logarithms. Uniform F_k=mu(u_k)Delta+o(Delta) makes the logarithm converge to -integral(mu/J). Using the same unconsumed H at all stages would give the wrong caloric expression.

**Comparison:** (17.111)-(17.115), lines 1668-1717. The chapter distinguishes q+dq from q, states uniform convergence, balances intermediate reservoirs, proves reversal of the cascade, and takes the logarithmic product limit. It agrees. **No wrong step (d) in (17.115).** Availability of reversible stages is understood as the premise introduced by `let` at line 1688; the two laws alone do not establish it.

Independent SymPy identity checks for these derivations passed. Additional reproducible checks are embedded in section 6.

## 2. Axis P: ten results and execution

An original-paper gap that the chapter repairs is not counted as an unresolved chapter gap. Counts below are local: one defect is not multiplied across every later dependent result. This is a sample, not exhaustive certification of all results.

| # | Episode / result | Derivation? | Unresolved rubric gaps | Count |
|---|---|---|---|---:|
| 1 | 17.1, condensation (17.14) | Yes, 309-326 | (d), 326: wrong sign in saturation-volume derivative | 1 |
| 2 | 17.2, state-function first law (17.25) | Yes, 564-596 | None in this derivation | 0 |
| 3 | 17.2, c_p-c_v=AR (17.33) | Yes, 691-711 | None; extra assumption explicit | 0 |
| 4 | 17.3, Carnot theorem (17.46) | Yes, 810-868 | (d), 846: friction heat A w instead of A W_s | 1 |
| 5 | 17.4, coexistence (17.64) | Yes, 973-995 | None in combination; auxiliary regularity issue listed separately | 0 |
| 6 | 17.4, saturated-steam h (17.70) | Yes, 1088-1112 | None in elimination/substitution | 0 |
| 7 | 17.5, conditional identity (17.80) | Yes, 1256-1270, 1358-1388 | None; sigma legitimately retained | 0 |
| 8 | 17.6, finite-range work (17.115) | Yes, 1684-1717 | None in cascade/product limit | 0 |
| 9 | 17.7, model efficiency (17.137) | Yes, 1927-1956 | (d), 1933: psi integral has wrong sign; common error cancels in ratio | 1 |
| 10 | 17.8, throttling equivalence (17.160) | Yes, 2272-2279 | (b), 2279: general positivity/injectivity imported from an air measurement | 1 |

**r=10/10=1; gaps=4; g=4/10=0.4; P=3/4, FAIL P4.** Categories: (a)0, (b)1, (c)0, (d)3, (e)0, (f)0, (g)0 in this sample. Additional defects outside this sample also prevent chapter-wide g=0.

### All required scripts

Pattern: `python -B code/ch17/<filename>`, with PYTHONDONTWRITEBYTECODE=1. **All 24 exited 0 and printed PASS.** No failure was repaired or suppressed.

| Script | Result |
|---|---|
| ep171_check_file.py | PASS |
| ep171_numbers.py | PASS, 65 checks |
| ep171_sympy.py | PASS, 28 identities |
| ep172_check.py | PASS |
| ep172_numbers.py | PASS |
| ep172_sympy.py | PASS, 31 checks |
| ep173_check.py | PASS |
| ep173_numbers.py | PASS |
| ep173_sympy.py | PASS, 9 checks |
| ep174_check.py | PASS |
| ep174_numbers.py | PASS, 77 checks |
| ep174_sympy.py | PASS, 22 checks |
| ep175_numbers.py | PASS |
| ep175_sympy.py | PASS |
| ep176_algebra.py | PASS, 27 checks |
| ep176_numbers.py | PASS, 33 checks |
| ep177_check.py | PASS |
| ep177_numbers.py | PASS, 40 checks |
| ep177_sympy.py | PASS, 32 checks |
| ep178_numbers.py | PASS |
| ep178_sympy.py | PASS |
| units.py | PASS, 34 checks |
| problems.py | PASS, 52 checks |
| xref_check.py | PASS: 124 tags, 108 cited numbers, 51 flags, 308 note definitions, 464 uses |

Episode file checkers mostly inspect ep17k.md, not the assembled chapter; xref_check.py does inspect the assembly. Numerical scripts usually assert constants inside scripts, not all printed prose. ep177_sympy.py checks cancellation with an abstract common psi but not the sign of its printed integral. ep171_sympy.py uses the correct saturation derivative, bypassing line 326's error. Passing execution does not certify the printed proofs.

### Five printed numbers reproduced

| Chapter line | Printed | Named script | Output |
|---:|---|---|---|
| 408 | 127.22 | ep171_numbers.py section 8 | 127.222222 |
| 1142 | 369.89 | ep174_numbers.py section 7 | 369.892089 |
| 1409 | J*=437.2 m | ep175_numbers.py | 437.16933 m |
| 1748 | 374.02 | ep176_numbers.py | 374.015895 |
| 2239 | 16.02 | ep178_numbers.py section 3 | 16.019176 |

All five reproduce to displayed precision. The separate rounding assertion at line 1156 is false.

## 3. Axis E: twenty claims and tie/motive audit

"Adjacent" means a sentence has a marker resolving to an identified source and location, as the brief requires. Type appears in the note. A contemporary letter/notebook printed later remains D for its contemporary content. The author's retrospective 1850 recollection of his 1842 research is counted R, following the chapter's explicit classification.

| # | Chapter line / sampled claim | Adjacent source and location? | Type shown | Contemporary document? |
|---|---|---|---|---|
| 1 | 86: Rankine born 5 July 1820 | Yes, 171-1; Tait p. xx | R | No |
| 2 | 88: Rankine dated research to 1842 | Yes, 171-7; Rankine 1850 p. 147 | R | No, retrospective claim |
| 3 | 98: Rankine elected 7 January 1850 | Yes, 171-12; Proc. RSE 2 pp. 258,261 | D | Yes |
| 4 | 437: Poggendorff reported Clausius's work | Yes, 172-2; Monatsbericht p. 42 | D | Yes |
| 5 | 439: Clausius could not obtain Carnot's book | Yes, 172-4; Annalen 79 p. 368 footnote | D | Yes |
| 6 | 441: reason for Clausius's tutor post | Yes, 172-10; Riecke p. 4 | R | No |
| 7 | 443: competing doctorate years | Yes, 172-13; Chronik p. 6 and obituaries | R | No |
| 8 | 745: No. 4 closed 3 May 1850 | Yes, 173-1; index p. IX | D | Yes |
| 9 | 902: Holtzmann's objection and dated letter | Yes, 173-15; Annalen 82 pp. 445,452 | D | Yes |
| 10 | 906: Clausius replied to Holtzmann | Yes, 173-17; Annalen 83 p. 118 | D | Yes |
| 11 | 997: Clapeyron AND Thomson used measured r,s,dp/dt | Yes, 174-10; Annalen 79 pp. 507,523 | D | Yes, but claim disagrees with source |
| 12 | 1149: printed density 0.6235, s=1.699, equivalent 437 | Yes, 174-21; pp. 522-523 | D | Yes |
| 13 | 1209: notebook records letter to Rankine | Yes, 174-23; Thompson vol. 1 p. 223 | D | Yes |
| 14 | 1232: Rankine's stated intention concerning rivalry | Yes, 175-3; Annalen 81 p. 172 | D | Yes |
| 15 | 1310: Rankine changed his judgement of Joule | Yes, 175-18; Annalen 81 p. 175 | D | Yes |
| 16 | 1470: Thomson and Joule's Oxford meeting | Yes, 176-8; Thompson pp. 264-265 | R | No |
| 17 | 1805: Rankine's March 27 letter reported in footnote | Yes, 176-53; first printing p. 280 | D | Yes |
| 18 | 1829: Thomson induced Rankine to investigate | Yes, 177-12; Rankine pp. 205-206 | D | Yes |
| 19 | 2079: Thomson called objections groundless | Yes, 178-2; Phil. Mag. p. 474 | D | Yes |
| 20 | 2287: Clausius said mechanical effect was accounted for | Yes, 178-22; Phil. Mag. p. 139 | D | Yes |

**f=20/20=1; p=15/20=0.75.** Numerical E4 thresholds are satisfied. Its substantive conditions are not. **E=3/4, FAIL E4.**

### Five source comparisons from the sample

1. **Claim 4, line 437:** the German Poggendorff report agrees with EVIDENCE 9196 and LEDGER 694. It correctly retains the Academy's wording rather than substituting the Annalen title. The date-heading inference is disclosed in note 172-2.
2. **Claim 11, line 997: FAIL.** EVIDENCE 5614-5615 distinguish Clapeyron's experimental inputs from Thomson's assumed steam volume. For Thomson, r and dp/dt have Regnault's experimental basis; s comes from the gas-law assumption. The combined "measured r,s,dp/dt" claim is false for Thomson. D14.5 and line 920 acknowledge that assumption elsewhere. A valid citation does not cure the mismatch.
3. **Claim 12, line 1149:** quoted words and numbers agree with EVIDENCE 5881-5883. The source's inconsistency is correctly reported, not silently repaired. The subsequent statement that 436.39 rounds to 437 is the chapter's error.
4. **Claim 14, line 1232:** the full paragraph agrees word for word with EVIDENCE 8117. Intention and feeling are Rankine's quoted claims, not independently established motives.
5. **Claim 17, line 1805:** the footnote agrees with EVIDENCE 6695 after mathematical-typesetting normalization. The first-printing comma after "essentially" and April 4 date are retained. Its erroneous exponent formula is quoted historically and separately tested.

### Every represented tie quotation

Comparison permits formatting, line-break, mathematical-typesetting and declared long-s normalization. Explicit ellipses permit omission, not replacement of words. Where a ledger entry cites a reprint but the source report supplies a first-printing transcription, the latter controls.

| Event | Chapter passage | Comparator | Word-level result / limitation |
|---|---|---|---|
| E2, Oxford meeting | 1470 | LEDGER 682; EVIDENCE 9273 | Excerpts agree; ellipsis marks omitted argument. R and conflicting Joule account appear in note 176-8. |
| Joule letter July 8,1847 (L-T8) | 1470 | EVIDENCE 6476,7246 | Excerpts agree; "I now fully admit" is Thomson's own later statement. |
| E4, Joule letter December 9,1848 | 1825 | EVIDENCE 6676,7216 | Agrees with first-printing "inversely at", rather than reprint "as". Letter itself not found. |
| E5, Thomson to Joule | 1432,1438,1444 | EVIDENCE 8165-8167,6156 | German agrees with contemporary German translation, not a checked English original. Missing English first printing is disclosed. See original-language limitation below. |
| E6, letter to Rankine | 1209; reference 1224 | LEDGER 690; EVIDENCE 8981,9064 | Agrees; inferred year and missing letter disclosed; no invented cause for September letter. |
| E7, Rankine-Poggendorff | 1232,1236 | EVIDENCE 8117,8120,8124 | Intention, offer, and editor's "Bisjetzt noch nicht" agree. Long-s normalization declared at EVIDENCE 8113. |
| E8, Poggendorff-Clausius | 437,445 | LEDGER 694; EVIDENCE 9196 | Agrees; editorial reporting is the act, not an inferred friendship. |
| E9, criticism of Rankine | 1827 | EVIDENCE 8302,8305 | Agrees with first printing, including no reprint comma after Thomson. Text/date of objections not found. |
| E10, letter and exchange of results | 1805,1829 | EVIDENCE 6695,8024,8665 | Both agree. Source-map page-break marker is not an original word. Missing letter and other exchange date disclosed. |
| E11, Clausius against Thomson | 2093,2097 | LEDGER 700; EVIDENCE 8991 | Agrees after long-s normalization; absent opening clause marked with ellipsis. |
| E11, Thomson against Clausius | 2075,2079 | EVIDENCE 9409 | Both agree with the full transcription; omitted intervening text disclosed. |
| E11, Clausius replies | 2287 | LEDGER 700; EVIDENCE 8991 | Both excerpts agree, including marked omission. Rest of reply not claimed read. |
| E11, Thomson's second note | 2289 | LEDGER 700; EVIDENCE 8991 | Excerpts agree, including contradictory issue-date information. |
| E12, Holtzmann-Clausius | 902,906 | EVIDENCE 6196,6206; LEDGER 702 | Both directions agree; Holtzmann's limitation to equations (32),(33) preserved. Footnote markers omitted, not words. |
| E13, Clausius's teachers | 441 | EVIDENCE 9183; LEDGER 704 | Teacher-list excerpt agrees; no invented Magnus patronage. |
| E14, Forbes and M'Neil | 86 | LEDGER 706; EVIDENCE 8840,9452 | "He continued..." and "became a pupil..." agree; competing Irish-work dates given. |
| E15, Locke/Errington employment | 86 | LEDGER 708; EVIDENCE 9248 | Employment excerpt agrees. |
| E16, Manchester experiments | 2291 | LEDGER 710; EVIDENCE 9455 | Agrees; visit dates remain inference from letter. |
| E18, Regnault visit/account | 2285 | LEDGER 714; EVIDENCE 9005 | Agrees and explicitly H, not transformed into a contemporary letter. |
| E17, 1856 priority dispute | 2289 | LEDGER 712; chapter note 178-24 at 3164 | **Citation but no supporting quotation in the chapter.** Remove this out-of-period tie claim or supply its directed documentary quotations. |

E1,E3,E19 are not narrated as tie events here and add no chapter tie quotations to compare.

Motive/feeling audit: family-pressure explanation at 86 is Gordon's attributed quotation; Clausius's tutor-post reason at 441 agrees with Riecke at EVIDENCE 9183; Rankine's intention/rivalry passage at 1232 and revised judgement at 1310 agree with EVIDENCE 8117,8145,8595; Thomson's recollected Oxford feeling at 1470 is explicitly R; Rankine's doubts and Thomson's inducement at 1829 are quoted. No invented private dialogue or unquoted private feeling was found in these passages. "Friendly" and "remarkable" occur as attributed documentary language. "Excited" at 2060 is explicitly the biographer's H description.

Disagreements are retained for doctorate year, Rankine's receipt/election dates, Clausius's family position and post dates, Oxford recollections, and November/December issue dates. The 59-item Not found list distinguishes missing documents, unread originals/passages, and undecided claims. This review made no outside search to resolve them.

No ordinary citation is counted as a personal tie. Clausius-Rankine, Clausius-Regnault, and Rankine-Joule before 1852 are separated from use/judgement of work. Reciprocal printed disputes qualify under the design's specific two-direction rule.

E5's German quotations are verifiable against a contemporary translation but do not meet the brief's English-original/first-printing requirement for Thomson's words. This limitation is disclosed, yet disclosure does not itself satisfy that stricter gate. No back-translation should be presented as his original English.

## 4. Axis W and seven joins

The unit is the **episode**, per BOOK-DESIGN 3.4, rather than each nested Situation/Work/Consequence or proof heading. All people words in the eight episodes are in mixed episodes; all their scientific results are in mixed episodes. Reference matter excluded, both shares are 1: **c=min(1,1)=1**. Using the nested headings as the denominator would conflict with the explicit episode convention.

Shared subject matter or consecutive dates alone are not a documented return link. An author's explicit application of a preceding result is allowed as a use-of-work link under design 3.4. The return can be a documented experimental proposal in the same paper; it need not allege undocumented personal influence.

| Episode | People? | Science? | Forward link with document? | Return link with document? |
|---|---|---|---|---|
| 17.1 | Yes | Yes | Yes: 1849-1850 papers and stated resumption after Regnault, 88-102 | **No explicit next dated act in Consequence**: 425-427 give open questions and independent Berlin report. Later December correction is available elsewhere but not made this episode's return. |
| 17.2 | Yes | Yes | Yes: February report and cited Carnot/Thomson treatment, 437-451 | Yes: continuation explicitly "in connection with the preceding", 733-735,745 |
| 17.3 | Yes | Yes | Yes: kept/rejected premises, 745-755 | Yes: same author's application of C relation on next page, 898,908-918; posts are not given an invented cause |
| 17.4 | Yes | Yes | Yes: same-paper application and Regnault inputs, 918-922 | Yes: notebook records writing about this paper, 1209; not falsely identified as reporting a particular formula |
| 17.5 | Yes | Yes | Yes: dated letter and quoted claims, 1224-1252 | Yes: Thomson's October letter explicitly judges steam proofs, 1430-1448 |
| 17.6 | Yes | Yes | Yes: propositions and previous judgements, 1466-1484 | Yes: March 27 letter and April 4 comparison, 1803-1811 |
| 17.7 | Yes | Yes | Yes: received results and stated doubts, 1823-1831 | Yes: derived orifice relation leads to explicit proposed experimental test, 2048-2054, art. XVI sections 12-14. May 10 date/topic juxtaposition alone would not suffice. |
| 17.8 | Yes | Yes | Yes: directed dispute documents, 2073-2097 | Yes: replies and June 26,1852 reconsideration explicitly revisit explanation, 2287-2291; Manchester work gives onward link |

**d=7/8=0.875; W=4/4, PASS numerical W gate.** The 17.1 absence is recorded; 0.8 does not require all eight links. Historical limitations remain those under E. This score does not establish causation between every chronological neighbour.

### CH17-PLAN section 10: actual paragraph-pair test

Ignore comments/headings. Each actual last/first running-prose paragraph pair must share a named person, dated document, and numbered result or steam.

| Join | Paragraph lines | Shared evidence | Result |
|---|---|---|---|
| 17.1 -> 17.2 | 427 / 437 | Rankine,Clausius; February 4 Edinburgh/February 18 Berlin records; (17.6),(17.25),(17.28),steam | PASS |
| 17.2 -> 17.3 | 735 / 745 | Clausius; No.4 closed May 3,1850,p.500; (17.20),(17.25),(17.28) | PASS |
| 17.3 -> 17.4 | 908 / 918 | Clausius; same No.4 and p.504; (17.43),application (17.60)/(17.62) | PASS |
| 17.4 -> 17.5 | 1211 / 1224 | Rankine,Clausius; **August 15,1850 notebook explicitly named in both**; (17.12),(17.70),steam | PASS |
| 17.5 -> 17.6 | 1452 / 1466 | Thomson; October 15,1850 letter and March 1851 paper; (17.70),(17.80),steam | PASS |
| 17.6 -> 17.7 | 1811 / 1823 | Rankine,Thomson; March 27 letter/April 4 footnote; (17.115) | PASS |
| 17.7 -> 17.8 | 2062 / 2073 | Thomson,Clausius; London May 10,1851 note; (17.145)/(17.146),orifice,steam | PASS |

**Seven passes; zero failed joins.** A provisional concern about join 4 does not survive the exact test. Separately, line 908's explicit June 1851 -> May 1850 return breaks the stronger plan rule that time goes forward except in the two entrances.

## 5. Axis O

Three scientific subsections were sampled in full, including introductions and local flags. Mapped original-author symbols inside copied equations are not unexplained new chapter symbols. PhD analysis vocabulary is within the stipulated start level.

| Sample | Lines | Unflagged forward uses | Evidence |
|---|---|---:|---|
| Early: 17.1(d), Saturated steam | 262-329 | 0 | h/units defined at 264; saturation derivative/constants introduced; x,chi defined before chapter-form use |
| Middle: 17.4(4), Specific heat | 1086-1131 | 0 | Earlier r,h,c_liq,a and numbered laws; numerical sign established here |
| Late: 17.8, Layer 2 proof 8 | 2184-2279 | 0 | w,g,U and heat-content combination introduced; K,E_x introduced with displays; A7 explicitly flagged before dry-state inference |

**u=(0+0+0)/3=0.** This is the requested sample, not an all-episode first-use register.

**Notation present: yes. Consistent under one symbol/one meaning: no.** This excludes O4:

- Lines 2311,2329 map external heat received to -Q' in Rankine. Equation (17.4),163-168, instead gives J delta Q=c_r dT-delta Q'. That Q' is internally developed heat, not all external heat; the mapping also omits units.
- Line 2338 gives mu units per degree, but mu has units work/(heat degree), as 1664 and 2409 correctly say. Solution 17.4,2548, repeats wrong units.
- Line 2428 calls F=W/Q1 dimensionless, although F has J's units; F/J is dimensionless. B(t),2362, multiplies dt in (17.61), so is a heat capacity, not heat.
- Line 2413 licenses multiple chapter meanings: k is c_p/c_v but also a dimensional free coefficient in chapter-form (17.132)-(17.134),1871-1895,2438. x is vapour fraction but also temperature ratio,1891,2439. w has three listed meanings, including a volume-width function,2418-2420. These uses are not confined to original-equation copies.
- Line 2440 says phi,psi occur in "Rankine's copies only", but the book uses them in chapter forms,1919,1930-1938,1990.

**Problems with complete solutions: yes.** Seven problems,2516-2528, have seven worked solutions,2534-2554. No selected main proof is delegated. Numerical script passes 52 checks. Solution 17.7 could replace numerical root enumeration by P'(t)>0 for t>=0; the main-text sign proof at 1128 already supplies an analytic interval argument.

**O=3/4, FAIL O4.** Zero sampled forward uses cannot override inconsistent notation.

## 6. Verdict and exact repairs

### Acceptance table

| Axis | Counts / conditions | Score 0-4 | Acceptance 3.12 |
|---|---|---:|---|
| P | 10/10 derived; 4 local gaps; r=1,g=0.4; additional defects outside sample | 3 | FAIL: requires g=0 |
| E | f=1,p=0.75; one of five checked claims fails; unquoted E17 tie claim; E5 original-language limit | 3 | FAIL: substantive E4 conditions |
| W | c=1,d=7/8=0.875; 7/7 joins pass | 4 | PASS |
| O | sampled u=0; notation present but inconsistent; solutions yes | 3 | FAIL: consistent notation required |
| T | Thomson(home 16) acts with Rankine in E6/E9/E10; Joule(home 15) in E5 | Not a chapter 0-4 score | PASS visitor rule |

Book-level T needs a,b across persons/chapters, which this review cannot establish; a fictitious chapter 4 would misapply the rubric. L exits and S are outside requested scoring. No core person's exit is narrated here.

### Blocking defects found

These are proposed repairs, not edits already made. The list includes defects beyond the ten-result sample. Re-score after repair; passing the same scripts unchanged cannot establish removal of printed errors.

1. **Line 326: wrong sign, gap (d).** Change `1-beta'/T+2 gamma'/T^2` to `1-beta'/T-2 gamma'/T^2` in delta s/s. It follows from log s=log R+log T-log p. The next substitution already uses the corrected sign. Test the printed expression, not just its corrected successor.

2. **Line 472: wrong exact height, gap (d).** At the specified volume v+dv, bk=R dt/(v+dv), not R dt/v. State the exact expression, expand as R dt/v+O(dv dt), and explain that multiplication by width only changes work at third order. Alternatively explicitly relocate the exact height to v. The current check substitutes v and misses the location error.

3. **Line 846: wrong heat in compound process, gap (d).** Replace `A w` by `A W_s`. Balances at 848-860 already use W_s. It is a typographical repair, but an incorrect heat in a printed proof is not gap-free.

4. **Lines 882-891: differentiability does not yield O(dt^2), gap (d)/(b).** H6 gives zeta=dt/C+o(dt), allowing dt^(3/2). In (17.51) retain the exact zeta/(1-A zeta) identity and change the final remainder to o(dt); or strengthen H6 to C2 with a local bound. Equal first-order C remains true.

5. **Lines 1173-1179: insufficient Green-theorem boundary hypotheses, gap (b).** H3 only gives continuous adiabat graphs. Reuse (17.26) under its C2 heat-form/nonzero-l_v conditions, or require unique C1 adiabats and pressure regularity around the compact cycle. Continuous endpoint functions alone do not license ordinary boundary line integrals.

6. **Lines 1644-1659: O3 exceeds stated regularity, gap (b)/(d).** Continuous slope alone does not imply beta-alpha=O(dv); C1 pressure does not make its first derivative locally Lipschitz. State C2 heat-form coefficients/pressure and l_v>0, then use proof 1's flow/variational estimates; or prove a weaker little-o limit sufficient for the result. Cubic pressure and straight adiabats in a symbolic test do not prove this general assertion.

7. **Line 1933: wrong psi sign, gap (d).** From d phi/dT=-g(T), `phi(T1)-phi(T2)=-integral(T2,T1,g dT)`. Define psi with the minus sign consistent with BOTH b,d at 1937-1938. The common quantity cancels in efficiency, but the printed intermediate derivation is wrong.

8. **Line 1919: infinite-volume primitive diverges for the gas example.** For p=RT/v, integral_infinity^v(partial p/partial T)dv=integral_infinity^v R/v dv diverges. Declaring convergence excludes the gas case. Use a finite reference v_* and retain the temperature-only integration function consistently in the dT coefficient; derive the adjusted g(T). Then derivatives/cancellation do not rely on a nonexistent primitive. State reference/domain before chapter-form use.

9. **Lines 1972-1974: uniformity does not prove extensivity, gap (b).** The lemma assumes totals equal mass times common specific quantities; (i) only gives uniform state and equation of state. Add an extensive simple-compressible-system assumption, excluding surface/other non-extensive contributions, and mechanical admissibility of scaled copies. State scaling conditional on those assumptions.

10. **Lines 2272-2279: missing monotonicity in (17.160), gap (b).** D11.3 is an air measurement, not universal c_p>0 on every gas interval. Add connected temperature/volume domains and c_p=U_T+AR>0, or directly assume injective heat content. Without it U=-AR T has U_v=0 and constant U+AR T, so conserved heat content cannot fix temperature.

11. **Lines 375-399: grid evidence is not an interval proof.** (17.16) claims all real t in [0,200]; the Regnault route samples and replaces dp/dt by differences. Restrict that conclusion to the tested grid and identify the derivative approximation. Separately prove an interval bound for the analytic fit if retaining an all-temperature theorem. The later analytic proof at 1128 is a separate route with stronger stated premises.

12. **Line 1156: false rounding.** 257*(1.699-0.001)=436.386 rounds to **436**, not 437. Replace the final clause with: "rounds to 436 using the rounded coefficient 257; the sigma correction is too small to explain the stated-density inconsistency, but crosses this rounding boundary." If using the unrounded coefficient instead, identify and recompute that choice.

13. **Line 997: measured-input claim contradicts source.** Replace by: "Clapeyron used experimental values at the boiling points of four liquids; Thomson used Regnault's r and dp/dt and estimated s by assuming the gas law for saturated steam." Cite Clausius pp.506-507, represented at EVIDENCE 5614-5615, alongside Table I. This repairs the failed comparison.

14. **Lines 2289,3164: unquoted 1856 tie claim.** Delete the sentence about the later priority dispute, or supply LEDGER E17's directed excerpts: Clausius p.389 admitting statements "which have been published", and Thomson p.447 answering "the charge he makes against me". Give dates/locations/types and keep the outside-chapter boundary. Event IDs/pages alone are not the stipulated quotations.

15. **Lines 1430-1446: E5 lacks an English-original first-printing comparison.** German agrees with the contemporary translation, but is not Thomson's original language. Under the present record, replace extended quotation blocks with attributed paraphrases of that translation, explicitly saying English wording cannot be verified. To retain a fully compliant quoted E5 event, obtain/compare the English first printing before restoring quotation. This review cannot do that under the local-files-only restriction. Do not back-translate German into supposed original English. The existing disclosure is necessary but does not satisfy BRIEF rule 3.

16. **Lines 2311,2329,1905: wrong Rankine heat conversion.** Use `J delta Q_received=d mathcal Q-delta Q'_developed=c_r dT-delta Q'_developed`, as (17.4) does. Separately state the signed emitted/received relation for a complete cycle. Retain `J delta Q` rather than equating chapter heat to work in chapter-form (17.135), or use a distinct explicitly work-measured heat symbol throughout. This removes both meaning conflict and missing conversion.

17. **Lines 2338,2362,2424,2428,2548: dimensional errors.** Give mu units work/(heat degree); B heat/degree for the stipulated unit mass; F work/heat. If nu is dimensionless, alpha,beta in dv=nu alpha,dt=nu beta have specific-volume and temperature units, not dashes. Propagate mu units to Solution 17.4.

18. **Lines 1871-1895,2413,2438-2440: multiple chapter meanings.** Reserve k for c_p/c_v and x for vapour fraction. Rename free coefficient k_* or K_mu, temperature ratio z, and exponent alpha_* in chapter formulas; retain original k in copied source equations only. Rename adiabat width w_ad and vortex speed w_vort, retaining w for flow. Give clashing proof functions distinct subscripted names and correct the "copies only" claim for phi/psi. A local-exception declaration cannot override the unqualified project rule.

This list records every acceptance-relevant defect found in this review. It does not claim exhaustive discovery of every possible defect in 75,885 tokens.

### Non-blocking defects and source limitations

- **898-908:** advance to June 1851 then return explicitly to May 1850 conflicts with CH17-PLAN section 10 rule 4. Move later posts/dispute to their dated later episodes, or explicitly amend the plan. All seven join tests still pass.
- **425-427:** episode 17.1 lacks the return in Consequence, though W exceeds 0.8. A brief flagged preview of Rankine's dated December supplement and quoted correction of the equivalent could provide one; leave detail to 17.5. Do not imply the independent Berlin report resulted from Rankine's paper.
- **2259-2267:** reversible-jet example and end-state energy balance alone do not prove fluid friction is the uniquely necessary recovery mechanism in a real jet. Keep the conclusion conditional on the stipulated dissipative-deceleration model. General irreversibility needs an entropy balance and specified exit arrangement. Air mixing is excluded and later acknowledged; actual hand-in-jet sensation is not established.
- **1426:** "The sign ... does not depend on (C1)" immediately cites a route using s from the gas law. Separate the first-law/gas-volume route from the two-law/latent-heat route; only the latter removes the saturated-steam gas-law assumption.
- **2239:** distinguish the independent ideal-gas comparison from simultaneous adoption of all empirical saturation inputs. The numerical script explicitly neglects sigma for its ideal-gas exit-temperature example; make that scope explicit in prose.
- **2532:** comment says 39 checks; script reports 52.
- **2554:** replace numerical root enumeration as the reason for no earlier positive root by P'(t)=1+0.00004 t+0.0000009 t^2>0 for t>=0, together with P(0)<0 and computed crossing. Main text already gives an analytic interval argument.
- Source limitations retained: missing Rankine 1842 document/employer/receipt resolution and molecular integrations; Clausius doctorate/post dates; unread originals and incomplete replies; missing letters of August 1850, March 1851, December 1848; unknown curve values behind fit; missing Wicksteed inputs; no source determination of KLM speed; uncertain issue dates. They do not license invented motives/causes. No new historical facts were supplied from outside this folder.

### Reproducible independent checks

Executed during review; embedded here to obey the single-output-file restriction.

```python
import sympy as s
T,v,dv,dt,R,b,c,A,m,e=s.symbols('T v dv dt R b c A m e', positive=True)
wrong=1-b/T+2*c/T**2
right=1-b/T-2*c/T**2
assert s.simplify(wrong-right)==4*c/T**2
assert s.factor(R*dt/(v+dv)-R*dt/v)==-R*dt*dv/(v*(v+dv))
assert round(257*(1.699-0.001))==436
zeta=m*e+e**s.Rational(3,2)
assert s.limit((zeta/(1-A*zeta)-m*e)/e**2,e,0,dir='+')==s.oo
T1,T2=s.symbols('T1 T2',positive=True)
phi=-c*s.log(T)  # along adiabat, kappa=0, c_r=c
psi_printed=s.integrate(c/T,(T,T2,T1))
assert s.simplify(phi.subs(T,T1)-phi.subs(T,T2)+psi_printed)==0
U=-A*R*T
assert s.diff(U,v)==0
assert s.simplify(U+A*R*T)==0
print('PASS')
```

A direct C1 counterexample to the O3 assertion is p(v,t)=p0+J[t+t|t|^(1/2)], l_v=1+t+t|t|^(1/2), c_v=0 near t=0, with vertical adiabats. It obeys the first-law curl identity and stated C1 conditions with nonzero l_v. Between -eta and 0, exact work is J dv[eta+eta^(3/2)]. For dv=eta=e, the remainder is J e^(5/2), not O(e^3). The stronger smoothness proposed in defect 6 excludes it.

**Acceptance remains refused pending repairs to printed mathematics, claim/source agreement, quotation gate, and notation, followed by review.**
