# Chapter 17, "Two laws" (1850 to 1851): plan from step 6

Status: written 2026-12-09, seventh session, by the main agent. **It is a plan, not book text.** The user accepted the 8 episodes on 2026-12-09 with one instruction: the episodes must not read as disjointed (section 10).

Sources of this plan: the summaries, the episode proposals and the input lists of the four step 6 reports (`EVIDENCE.md` Part 5, REPORT 5.1 to 5.4). The main agent did not read the page maps (about 2,700 lines). It downloaded 10 page images (2 were the wrong page) and compared 8 quotes with them (list in `LEDGER.md`); this tests the copy of the words, not the claim that an agent built on them. Each other statement here is a claim of an agent, with the label that the agent gave it. Step 8 writes the chapter from the page maps; it must open a page again only where this file says "open".

Files that belong to this plan: `LEDGER.md` (63 ledger rows and 19 tie events of this chapter), `LIVES.md` (life sheets of Clausius, Rankine, Thomson), `.ignore/step6/scripts/` (24 check scripts of the agents; move them to the chapter code folder in step 8).

## 1. What step 6 changes in the chapter entry

| Item | The entry of `CHAPTER-LIST.md` said | Step 6 found (label of the agent) |
|---|---|---|
| Reading of Clausius's paper | "read Berlin Academy, Feb. 1850" | Poggendorff gave a report on it on 18 February 1850; Clausius did not read it (Monatsbericht p. 42; IMG, seen by the main agent). |
| Issue of the paper | "March and April issues" (from the 1864 reprint) | Number 3 closed 12 April 1850, number 4 closed 3 May 1850 (index p. VIII and IX; p. IX seen by the main agent). The day of issue is not found. Thomson's "May" fits number 4. |
| Clausius's second principle | a statement on heat from cold to warm | Confirmed as a step of the argument (p. 503). The words "zweiten Grundsatz" occur once and name Carnot's assumption. "Hauptsatz" 0 times, "Energie" 0 times (IMG and OCR search). |
| Carnot's function C = A(a + t) | a result of the two principles | It also needs the "Nebenannahme" (a gas does no internal work), which Clausius states as an assumption (p. 392 ff.; IMG). |
| The number 437 | equivalent from steam data | The printed steam volume 1,699 fits the density 0,622. The stated density 0,6235 gives 435.5 (computed by the agent). |
| Rankine 1850 | first law from a molecular hypothesis; page not read | All 44 pages read (IMG). First law as eq. (8.); no second-law axiom; no Clapeyron equation; Clausius and Thomson are not named. The paper prints no value of the negative specific heat; it prints the amounts liquefied, ·14 and ·148 (p. 185). |
| Rankine's engine efficiency (1851) | (τ1 − τ0)/(τ1 − κ), from recollection | Found: eq. (66.), p. 208. κ is "unknown" and is neglected. The maximum is asserted ("it is obvious", p. 205; seen by the main agent), not proved. |
| Rankine 1849 | hypothesis of molecular vortices | The 1849 paper does not use these words. It says "a peculiar hypothesis respecting the molecular constitution of matter" (p. 28; IMG). |
| "October 1849" | the date Rankine handed in his paper | Only in his letter of 14 September 1850 (Annalen Bd. 81, p. 172; seen by the main agent). The Transactions do not print it. |
| Tie quote, Rankine's letter of 27 March 1851 | from the 1882 reprint, p. 200, §43 | In the first printing: Trans. RSE XX, p. 280, footnote to §42, dated "[April 4, 1851.]" (seen by the main agent). The reprint differs by one comma. |
| Tie quote, "friendly criticism" | from the 1881 reprint, p. 16 | First printing confirmed: Phil. Mag. 1851, Supplement, p. 509 (IMG). The paper was read 4 February 1850 and printed after June 1851. |
| Thomson 1851 | two propositions and the axiom | Confirmed (IMG, 38 pages). The paper has no absolute temperature and no energy function. Thomson states Clausius's axiom and asserts that the two axioms are equivalent; he gives no proof (§14). |
| The 1882 reprint of Thomson | not compared | It differs from 1851 in 4 places (list in section 6). The book quotes the 1851 printing. |
| Clausius and Thomson before 1856 | "nothing before 1856" (step 5) | A dispute in print in 1851, four documents, two directions (lives report E11; Thomson's note of 10 May 1851 seen by the main agent). Subject: steam from a high-pressure boiler. |
| Clausius and Holtzmann | Holtzmann a supporting person | Holtzmann's book of 1845 found (MDZ; IMG): a = 374, limits 343 and 429. Dispute in print in 1851, two directions (Annalen Bd. 82 p. 445; Bd. 83 p. 118; IMG). |
| Clausius 1851 | Crossref record only | Opened, 11 pages (IMG): three cases of expanding steam. |
| Rankine F.R.S.E. | 1849 (usual statement) | 7 January 1850 (Proc. RSE 2, p. 261; IMG). |

## 2. Results that the chapter takes from earlier chapters (not written yet)

Each line: the result, the place where chapter 17 uses it, the planned chapter. The chapter head lists them; step 8 states each one exactly, with the label "proved in chapter n".

| Result or datum | Used by (page) | Planned chapter |
|---|---|---|
| Boyle's law and the gas law pv = R(a + t) | Clausius p. 377; Rankine p. 151 | 1, 9, 14 |
| The expansion coefficient of gases (a = 273; Regnault's 0,003665; Rankine uses 1/0·00364166) | Clausius (I.); Rankine p. 151 | 9, 14 |
| The two specific heats of a gas; their ratio from the speed of sound (Laplace, Poisson, Dulong k = 1,421) | Clausius p. 395, 522; Rankine p. 157, 167 to 169 | 11 |
| The specific heat of air, 0,267 (Delaroche and Bérard) | Clausius p. 522; Rankine p. 169 | 11 |
| Carnot's cycle and Carnot's theorem inside the caloric model | Clausius p. 368, 500; Thomson §7 to §9, §14; Rankine p. 205 | 13 |
| Clapeyron's diagram, the function C(t), the relation for vapours | Clausius p. 368, 505 to 507; Thomson eq. (32) | 13 |
| Regnault: total heat of steam 606,5 + 0,305 t; specific heat of water; table of steam pressures; data on carbonic acid | Clausius p. 390, 510 to 517; Thomson p. 275, 286; Rankine p. 174 | 14 |
| The density of saturated steam from the gas laws (0,6235 or 0,622; 1/1693·5) | Clausius p. 518, 522; Thomson p. 286 | 14 (state the assumption) |
| Mayer's method for the equivalent (1842) | Clausius p. 370, 521 | 15 |
| Holtzmann 1845: a = 374, limits 343 and 429 | Clausius p. 370, 522 | 15 |
| Joule's values: 838 and "about 770" (1843); 460, 438, 425 kg·m as Clausius cites them; 772·692 ft·lb (1850) | Clausius p. 523; Thomson p. 274; Rankine p. 157, 191 | 15 |
| Joule's laws of heat in the galvanic circuit; his air experiments of 1845 | Thomson §15 to §18, Part IV | 15 |
| Thomson 1849: Carnot's coefficient μ, Table I and Table II; the Fowey Consols engine | Clausius p. 371, 506; Thomson p. 277 to 279 | 16 |
| James Thomson's lowering of the freezing point (1849) and the measurement (1850) | Thomson p. 286; Clausius, Annalen Bd. 81 p. 168 | 16 |
| Pambour's theory of the steam engine; the Cornish engine data (Wicksteed 1841) | Rankine p. 180 to 183, 198 to 209; Clausius p. 391 | 4 and 13 (not in the inventory: add) |

Not named in these papers: Helmholtz (0 hits in Clausius 1850), Rumford and Clapeyron by name in Thomson 1851. The chapter does not need chapter 15's result 3 (Helmholtz 1847).

## 3. The episodes (plan)

Eight episodes, in the order of the dated work. Each has situation, work, consequence (design 3.4). Step 8 can join two episodes if one becomes too short. Status labels of the results are in square brackets.

**17.1 Edinburgh, 4 February 1850. Rankine: heat from a model of atoms, and steam that turns to water.**
- Situation. Entrance of Rankine: early life from `LIVES.md` (Edinburgh, Forbes as teacher, M'Neil as master, railway work to 1848, the equations of 1842 "laid aside for nearly seven years"). July 1849: the vapour-pressure formula (Edinburgh New Philosophical Journal 47, p. 28 to 42). 7 January 1850: elected F.R.S.E. 4 February 1850: two papers read. His employer in 1849 to 1851 is not found: say so.
- Work. (a) The hypothesis as the paper states it [model of the time, later rejected]; actual heat Q, eq. (XII.). (b) The first law, eq. (6.) to (9.) [derivation inside the model]. (c) Specific heats, eq. (20.); the equivalent 1252 ft per °C from the speed of sound and Delaroche and Bérard [derivation with data of other persons; the input 7990 m has no source]. (d) The apparent specific heat of saturated steam, eq. (30.), is negative; liquefaction on expansion, art. 16 and eq. (43.) to (44.) [derivation]. Layer 2: the sign with no vortex hypothesis, from the first law, steam as a perfect gas, gas energy a function of temperature only, and Regnault's data (analysis of the agent, checked with SymPy; the chapter proves it in full).
- Consequence. 2 December 1850: the supplement takes Joule's 772 ft per °F (p. 191 to 193). Link to 17.5.

**17.2 Berlin, 18 February 1850. Clausius: the first principle and the function U.**
- Situation. The question comes from chapter 16: Thomson's account of Carnot (1849), which Clausius cites as his source for Carnot (he could not get Carnot's book, p. 368 footnote). Entrance of Clausius: early life from `LIVES.md` (Köslin, Stettin, Berlin 1840 to 1844, teachers, money in 1843, Gymnasium teacher in February 1850). 18 February 1850: Poggendorff reports the work to the Academy. The year of the doctorate is not decided: give the two accounts.
- Work. The "Grundsatz" of equivalence (p. 372 to 373) [axiom]. The small cycle for a gas; eq. (II.) and (IIa.) dQ = dU + AR (a + t)/v dv; U defined in words on p. 385, with no name [exact theorem with its conditions]. The Nebenannahme (p. 392) [assumption]; eq. (10a.) c′ = c + AR [derivation]. The two steps of the small cycles to the second order need a full proof in the text (the agents checked them with numbers only).
- Consequence. Number 3 of the Annalen closes on 12 April 1850. The second half follows in number 4. Link to 17.3.

**17.3 The second number, closed 3 May 1850. Carnot's theorem with heat not conserved.**
- Situation. Clausius divides Carnot's assumption into two parts (p. 500 to 501) and keeps the first.
- Work. The proof with two substances; the sentence on heat from a cold body to a warm body (p. 503; quote compared in step 5) [derivation from an axiom; the axiom is a step, not a stated law]. Layer 2: the modern proof with the axiom stated first, each assumption named (the two engines can be run in reverse; the cycles can be scaled).
- Consequence. Holtzmann's objection, dated Albbruch, 15 January 1851 (Annalen Bd. 82, p. 445), and Clausius's answer of June 1851 (Bd. 83, p. 118): tie event E12 with quotes. 25 September 1850: Clausius is invited to the Artillery and Engineering School; December 1850: Privatdocent (three dates in three sources). Link to 17.6: Thomson's proof from a different axiom.

**17.4 The same paper, pages 504 to 524. Vapours: the equation of Clapeyron and Clausius, wet steam, and the equivalent from steam.**
- Situation. Regnault's steam data of 1847 (chapter 14) are the test that Clausius had and Clapeyron had not.
- Work. Eq. (IV.), (V.); C = A(a + t) with the Nebenannahme; eq. (Va.) [derivation]. Test with Regnault's data, Tables II to V [derivation with data of other persons; the deviation of Table III at 215° and 225° has no known cause]. The specific heat h of saturated steam, eq. (32.), (33.), Table VI: −1,916 to −0,676 [derivation]. The equivalent: 370 from air, 437 and 421 from steam, "etwas über 400" [derivation with data of other persons; 437 against 435.5: state the two values]. A measured finding is not in this episode.
- Consequence. 15 August 1850: Thomson's notebook, "I have just written to Rankine telling him of Clausius' paper in Poggendorff" (the year is from the entry before it). Link to 17.5.

**17.5 Glasgow, 14 September 1850. Rankine writes to Poggendorff; two men, one result on steam.**
- Situation. Rankine's letter (Annalen Bd. 81, p. 172 to 176): "keineswegs die Absicht das Verdienst des Hrn. Clausius zu schmälern oder eine Eifersucht zwischen ihm und mir zu errichten". The editor's footnote: "Bisjetzt noch nicht. P." No document links the notebook entry of 15 August to this letter (30 days): give the two dates and no cause.
- Work. The two expressions for the specific heat of saturated steam, Rankine's eq. (30.) and Clausius's eq. (32.), are the same statement: a proof that the chapter adds [exact theorem with its conditions; not in either paper in this form: label it "comparison by this book"]. The supplement of 2 December 1850: the numbers with Joule's equivalent (liquefied amounts 0·123 and 0·131 by the agent's computation; the paper's values: open p. 191 to 193 in the page map).
- Consequence. 15 October 1850, Paris: Thomson's letter to Joule, first printed in the Phil. Mag., ser. 3, vol. 37, p. 387 (November or December 1850; **the first printing is not opened: open it**; the English text is IMG by the agent from the 1882 reprint, Math. and Phys. Papers vol. 1, p. 170; event E5) and in German in the Annalen (Bd. 81, p. 477 to 480): the "remarkable discovery (made independently by Messrs. Rankine and Clausius)" (these words: Phil. Mag. June 1851, p. 474, seen by the main agent). Clausius 1851, Bd. 82, p. 263: "ziemlich gleichzeitig von Hrn. Rankine und von mir". Statement for the text: no letter and no meeting of Clausius and Rankine was found. Link to 17.8.

**17.6 Edinburgh, 17 March 1851. Thomson: two propositions and an axiom.**
- Situation. Thomson is a visitor (home chapter 16). His change of view, with two dated documents: 1847, letter to his brother James, "I think at present that some great flaws must be found" (S. P. Thompson, vol. 1, p. 266; seen by the main agent; the letter has no printed date); 17 March 1851, "with implicit confidence, as a true law of nature" (Proc. RSE 3, p. 50; IMG by the agent). **Open before use:** the report cuts the start of this sentence ("…it is therefore adopted by the author"), so the thing that Thomson adopts is not in the record. The 1847 letter is about Joule's papers. The two quotes are a change of view only if "it" is the dynamical theory or Joule's principle. Joule's letter of 8 July 1847 (footnote, p. 267 to 268; seen by the main agent). 12 January 1849: death of his father.
- Work. Prop. I and Prop. II (§9); the axiom (§12, p. 265); the proof of Prop. II with a reversed engine (§13) [derivation from an axiom]. §14: the credit to Clausius, and Clausius's axiom in Thomson's words. Layer 2: the proof that the two axioms are equivalent (Thomson asserts it). Then eq. (1) to (4) and μ; the work through a finite range, eq. (5) to (9), W = JH{1 − ε^(−(1/J)∫μ dt)} [derivation; μ stays an empirical function]. J = 1390 = 772 2/9 × 9/5; the difference of the units of heat (32° to 33° F against 55° to 60° F) [derivation with data of other persons]. The two tables; the Fowey Consols engine.
- Consequence. 27 March 1851: Rankine's letter; 4 April 1851: Thomson's dated footnote; the constant k must be J (p. 280). Link to 17.7.

**17.7 21 April 1851. A civil engineer takes Carnot's law to the expansive engine (the cross-over).**
- Situation. Rankine, "Civil Engineer, F.R.S.E." in the head of the paper. "Having stated those doubts to Professor Thomson, I am indebted to him for having induced me to investigate the subject thoroughly" (p. 205; seen by the main agent). The date of this exchange is not printed. On the same day Thomson reads Part IV.
- Work. Rankine's cycle on Plate VIII; eq. (63.) to (66.): Π/H1 = (τ1 − τ0)/(τ1 − κ) [derivation inside the model; κ unknown and neglected; the maximum is asserted]. Layer 2: the proof of the maximum from Thomson's Prop. II. The example with Wicksteed's Cornish engine at Old Ford [derivation with data of other persons]. Thomson's number 0·2713 against Rankine's 0·2653, and the footnote μ = J/τ (p. 208). Joule's letter of 9 December 1848: μ "inversely at the temperatures from zero" (first printing; the reprint has "as"); eq. (11) to (13) as a hypothesis only. Thomson's Part IV: the flow through an orifice as a test of Mayer's hypothesis, eq. (e), (f), (III.), (7) [derivation; proposal of an experiment].
- Consequence. June to August 1851: Thomson in Paris writes an account of the theory for Regnault (E18). May 1852: Thomson and Joule make experiments at Manchester (E16). Gives to chapter 18: Carnot's function as a temperature, and the porous-plug experiment. Gives to chapter 19: the engine theory.

**17.8 1851. The steam from the safety valve: a dispute in print.**
- Situation. Thomson's letter to Joule of October 1850: a hand in the steam from a high-pressure boiler is not scalded; he finds the cause in fluid friction.
- Work. Clausius 1851 (Annalen Bd. 82, p. 263 to 273): three cases of expanding steam; Q1 = 52,1 and 74,9; Q2 = 19,5 and 17,0; Q3 = −15,9 and −24,5 units of heat [derivation; the agent's values agree to 0,2 or better]. Thomson §58 to §60 (p. 286 to 288): h < 0 from eq. (34); the issuing steam is dry. Layer 2: the steady flow through an orifice with the two laws, and which of the two men is right on which point (the book must derive this; the agents did not).
- Consequence. Thomson, "London, May 10, 1851": "M. Clausius's objections to my reasoning are groundless" (Phil. Mag. June 1851, p. 474; seen by the main agent). Clausius's reply (Phil. Mag. August 1851, p. 139) and Thomson's second note (p. 273): IMG by the agent. Thomson's note of 26 June 1852: "the rapidity of the current exercises a great influence on the sensation". The 1882 reprint drops the footnote of p. 287 against Clausius. Gives the question of chapter 18: what does a gas do when it expands with no work (the experiments of Joule and Thomson from 1852).

## 4. The rules of the design, applied to this plan

- **Visitor rule (T).** Thomson (chapter 16) acts in 17.4 to 17.8. Joule (chapter 15) acts through three letters (8 July 1847, 9 December 1848, October 1850). Each has a quote with the label IMG.
- **Ties with a quote in this chapter (1850 to 1851):** Thomson and Rankine: 3 events (E6, E9, E10). Thomson and Joule: E4, E5. Clausius and Thomson: E11. Clausius and Holtzmann: E12. Poggendorff with Clausius and with Rankine: E8, E7. **No tie found: Clausius and Rankine; Clausius and Joule; Clausius and Regnault; Rankine and Joule before 1852.** The chapter end lists these.
- **Effect on `a` with the quote gate (count by hand by the main agent from the event list, not by script and not from a full reading).** Before step 6: 8 of 37 = 0.22; Thomson and Joule were not in the 8, because the map text has no quote. Now Thomson has tie events with a quote with Rankine (E6, E9, E10), Joule (E2 to E5, E16), Clausius (E11, E17) and Regnault (E1, E18). Joule has them with Thomson, and with Rankine in 1852 (step 5). If the two are added: 10 of 37 = 0.27. Clausius, Rankine: no change of class (they were in the 8).
- **Cross-over (S).** Rankine, civil engineer: 17.1 (Pambour's engine theory in the 1850 paper) and 17.7 (the Cornish engine at Old Ford).
- **Links (W).** Each episode above has a dated act in its situation and in its consequence. Two links have no document for a cause and are written as two dates only: notebook 15 August to letter 14 September 1850; Rankine's doubts to the reading of 21 April 1851.
- **Lives (L).** Entrances of Clausius (17.2) and Rankine (17.1). No exit is in this chapter. The lives agent reports the four marks of each of the three persons as filled (`LIVES.md`). **Judgement of the main agent: the mark "stakes" is weak for each of the three.** The rubric asks for what the person could gain or lose by the work. The documents are: for Rankine a title line ("Civil Engineer, F.R.S.E.") and his own sentence on priority and "Eifersucht"; for Thomson his chair and a Fellowship of about £200 a year; for Clausius "im Interesse meiner Theorie", "grössere Musse", and one sentence on the salary of the post of 1850 that is OCR only. None states a gain or a loss from the papers of 1850 and 1851. Step 8 writes these facts with their dates and writes no stake that a document does not state. Thomson's mark "change" depends on the sentence of Proc. RSE 3, p. 50 (see 17.6).
- **Measured finding (P).** None in this chapter, as `BOOK-SPEC.md` section 9 says.

## 5. Proofs that step 8 must add (the original has a gap, or the agents did not prove the step)

1. Clausius: the two small-cycle steps to the second order (checked with 3 sets of numbers only).
2. Clausius: the modern proof of Carnot's theorem with the axiom stated first.
3. Thomson: the equivalence of his axiom and the axiom of Clausius (asserted in §14).
4. Thomson: the footnote formula with the exponent k/J (correct only for k = J).
5. Rankine: the maximum of the cycle of two isotherms and two adiabats ("it is obvious").
6. Rankine: the sign of the specific heat of saturated steam with no vortex hypothesis.
7. This book: Rankine's eq. (30.) and Clausius's eq. (32.) are the same statement.
8. This book: the steady flow of steam through an orifice (the dispute of 1851).
9. Numbers to state with two values: 437 against 435.5; 1390 against 1390·84; Rankine's 127·4 against 127·2; the constant 6·117662 against 6·117817.

## 6. The first printing against the reprints (the book quotes the first printing)

Thomson, Math. and Phys. Papers vol. 1 (1882), against Trans. RSE XX (1851): (1) "inversely as" for "inversely at"; (2) the footnote of p. 287 on Clausius's objection is dropped; (3) Part IV read "April 17" for 21 April 1851; (4) §45 "Rankine and Clausius" for "Carnot and Clausius". Misprints in the two printings: "equations (1) and (2)" for (6) and (8) (p. 280; seen by the main agent); "Col. III." for column IV (p. 279); the formula for L with no term −t (p. 287). Clausius, Abhandlungen (1864): the heading note "März- und Aprilheft" is not supported by the closing dates. Misprints of Clausius and of Rankine: lists in the summaries of REPORT 5.1 and 5.3.

## 7. Not found, not opened (for the chapter end and for a later search)

- The day of issue of numbers 3 and 4 of Annalen Bd. 79; the months of issue of Parts I and II of Trans. RSE vol. XX.
- The letters themselves: Joule to Thomson, 9 December 1848; Thomson to Rankine, 15 August 1850; Rankine to Thomson, 27 March 1851. Cambridge University Library, MS Add. 7342, R16 to R18, is named by Hutchison 1981 (article closed; record only).
- The date of Rankine's talk or letters with Thomson on Clausius's axiom.
- Rankine's employer in 1849 to 1851. Clausius's dissertation. Dated portraits.
- An answer of Clausius to Rankine by name; a second answer of Holtzmann.
- Not opened: the first printing of Thomson's letter to Joule of 15 October 1850 (Phil. Mag. ser. 3, vol. 37, p. 387; an archive.org search by the main agent found vol. 36 only); the full sentence of Proc. RSE 3, p. 50; Regnault, Mémoire I, p. 84 (0,003710 is OCR only); Phil. Mag. ser. 4, vol. 2 after p. 273, and vols. 3 and 4.
- The late life of Thomson is from OCR only (S. P. Thompson vol. 2; Gray).

## 8. What step 6 did not do

- No reviewer on a different model derived a result (gate 7 is open). The second agents ran on opus and sonnet and checked 6 or 7 items of the first agents each.
- The main agent read no page map. It compared 8 quotes on 8 pages. It did not check that each quote supports the claim of its row; it found two rows where that is in doubt (the stakes marks; Thomson's sentence of p. 50).
- The source and derivation of each result of chapters 13 to 16 in section 2 are not checked: those chapters have no step 6 yet.

## 10. Continuity: the 8 episodes are one story (instruction of the user, 2026-12-09)

The user accepted the plan on 2026-12-09 and wrote: "do not make the 8 episodes read like disjointed." This section is the main agent's design for that instruction. The user can change each item.

**What "disjointed" would be.** Eight separate reports, each with a new start: a new person, a new notation, a new date with no reason, and no mention of the episode before it.

**The design, six rules for step 8.**

1. **One question for the whole chapter, stated on its first page.** The question comes from chapter 16: Carnot's theorem was proved with heat conserved; Joule's experiments say that heat is not conserved; which of the two must go? Each episode answers one part of the question, and its last paragraph says which part is still open. The last episode ends with the question that chapter 18 takes up.
2. **One physical object through the chapter: saturated steam.** It is in 17.1 (Rankine: steam turns partly to water when it expands), 17.4 (Clausius: the same result from a different start), 17.5 (the two results are one), 17.6 (Thomson's tables for steam), 17.7 (the Cornish engine) and 17.8 (the steam from the boiler). The reader follows one object, not eight subjects.
3. **The consequence of one episode is the situation of the next.** The next episode starts from the dated act that ended the episode before it, with the same document. The links that the record has: 17.1 and 17.2 (two readings 14 days apart, Edinburgh and Berlin, on the same question, with no contact: say this once and use it as the tension that 17.5 resolves); 17.2 to 17.3 (number 3 closes 12 April, number 4 closes 3 May); 17.3 to 17.4 (the same paper, next page); 17.4 to 17.5 (Thomson's notebook, 15 August 1850); 17.5 to 17.6 (Thomson's letter to Joule, 15 October 1850); 17.6 to 17.7 (Rankine's letter of 27 March and Thomson's footnote of 4 April 1851); 17.7 to 17.8 (Thomson's note is dated London, 10 May 1851, 19 days after the two readings of 21 April). Where no document gives a cause, the text gives the two dates and says that no cause is documented.
4. **Time goes forward.** An episode goes back in time in one place only: the entrance of Clausius and of Rankine. The early life is part of the situation, in the same prose, not a separate box. 17.8 starts in May 1851; it refers to the letter of October 1850 as a thing that the reader saw in 17.5, and does not tell it again.
5. **One notation and one numbering for the mathematics.** The three authors use three sets of symbols (Clausius A and C; Thomson J and μ; Rankine τ and κ). The chapter fixes one set on its first pages, with a table that maps each author's symbols to it (the reports give the symbol lists in their section 3). Each original equation is shown once in the author's symbols and then in the chapter's symbols. Results have one number sequence for the chapter, and a later episode cites an earlier result by its number. Then the mathematics is one development: the first law (17.1, 17.2), Carnot's theorem (17.3, 17.6), the application to steam (17.4, 17.5, 17.8) and to the engine (17.7).
6. **The persons stay on stage.** A person who entered does not disappear: Rankine of 17.1 comes back in 17.5 and 17.7; Clausius of 17.2 to 17.4 comes back in 17.8; Thomson is the reader of the two others from 17.4 to the end. Each return names what the person did before, in one clause.

**The check for step 8 (one test, run by the reviewer).** For each of the 7 joins, read the last paragraph of one episode and the first paragraph of the next. The pair must share a named person, a dated document, and a numbered result or the steam. A join that fails is rewritten. The episode headings stay as navigation; the text must read correctly with the headings removed.

**Effect on the count of episodes.** If a join cannot be made without a restart, step 8 merges the two episodes (candidates: 17.3 with 17.4, which are one paper; 17.5 with 17.8, which share the letter of October 1850). The count of 8 is not fixed.

## 9. The chapter timeline, 1847 to 1852 (from the lives report, section 5, word for word)

Rows: date | act | source and page | type | label. "K" = the known row of the task, confirmed (C) or corrected (X).

| date | act | source and page | type | label |
|---|---|---|---|---|
| 21 Apr 1847 | Thomson: Stirling's engine, Glasgow Phil. Soc. | Thompson p. 266 | H | IMG |
| 23–29 Jun 1847 | British Association, Oxford; Joule's paper; Thomson meets Joule. K: C (type R accounts of 1882 and 1885; letters of 11 and 20 June 1847 give the dates) | Thompson pp. 202–203 OCR, 264–266 IMG | R / D | IMG |
| 15 Jul 1847 or 1848 | Clausius doctorate, Halle. NOT DECIDED | Chronik p. 6 IMG; Proc. R. S. p. i IMG; Riecke p. 4 IMG | R | IMG |
| 29 Aug 1847 | Thomson at Chamonix; meets Joule with a thermometer, Cascade de Sallenches | Thompson p. 206 OCR; p. 265 IMG | R | IMG |
| end 1848 | Thomson sees Carnot's book (copy from Gordon) | Thompson pp. 132–133 | H | OCR |
| 9 Dec 1848 | Joule to Thomson: Carnot's function. K: C that the date is right (Thomson's own printed statement); the letter is NOT printed in Thompson's Life (p. 274 reports it) | Thompson p. 274 IMG; Phil. Mag. 11 p. 447 IMG | H / D | IMG |
| 12 Jan 1849 | Thomson's father dies | Thompson p. 209 | D | IMG |
| 2 Jan 1849 | Thomson reads "Account of Carnot's Theory" to the Edinburgh Society (Thompson prints the same citation "Trans. R. Soc. Edinb. xvi. p. 541 … Jan. 2, 1849" also for the paper of James Thomson, p. 275: one of the two citations is wrong; not decided) | Thompson vol. 1 p. 269 and p. 275 | H | OCR |
| Jul 1849 | Rankine's first paper, Edinburgh New Phil. J. | Tait p. xxii | R | IMG |
| Oct 1849 | Rankine hands in the paper to the Edinburgh Society | Ann. 81 p. 172 | D | IMG |
| 15 Oct 1849 | Thomson's letter about the paper on "The Motive Power of Heat" | Thompson p. 220 | D / H | OCR |
| 7 Jan 1850 | Rankine elected F.R.S.E. (X: not 1849) | Proc. RSE 2 p. 261 | D | IMG |
| 4 Feb 1850 | Rankine's paper read, Edinburgh | Proc. RSE 2 pp. 275–276; Ann. 81 p. 172 | D | IMG |
| 18 Feb 1850 | Poggendorff reports Clausius's paper to the Berlin Academy (physical-mathematical class) | Berlin Bericht 1850 p. 42 | D | IMG |
| Apr–May 1850 | Clausius's paper in Ann. Phys. Chem. 79 | Math. Papers vol. 1 p. 173; Ann. 81 p. 172 | D | IMG |
| Jul–Aug 1850 | British Association, Edinburgh: Rankine reads "Elastic Solids"; Thomson meets Tyndall ("last Thursday and Friday week" on 14 Aug.) | Tait p. xxii IMG; Thompson p. 222 IMG | R / D | IMG |
| 14 Aug 1850 | Thomson's letter to Tyndall (the Maxwell mention IS in this entry) | Thompson p. 222 | D | IMG |
| 15 Aug 1850 | Thomson writes to Rankine about Clausius's paper. K: C (year 1850 from p. 222; Thursday computed) | Thompson p. 223 | D | IMG |
| 14 Sep 1850 | Rankine writes to Poggendorff from Glasgow | Ann. 81 pp. 172–176 | D | IMG |
| Sep 1850 | Clausius, Notiz on the freezing point (Thomson brothers) | Ann. 81 pp. 168–172 | D | IMG |
| 25 Sep 1850 | Clausius invited to the Artillery and Engineering School | Proc. R. S. 1890 p. i | R | IMG |
| 6 Oct 1850 | Thomson in Paris, Hotel Corneille | Thompson p. 223 | D | IMG |
| 15 Oct 1850 | Thomson to Joule (printed Phil. Mag. 37 p. 387, Nov. or Dec. 1850; Math. Papers header "Nov. 1850"; Thomson 1851 "December 1850") | Math. Papers vol. 1 p. 170; Phil. Mag. 1851 p. 474 | D | IMG |
| 18 / 27 / 28 Dec 1850 | Clausius Privatdocent (inaugural lecture 18 Dec.) | Proc. R. S. p. i; Chronik p. 6; ICE p. 308 | R | IMG / OCR |
| Feb 1851 (REC) | Clausius, "Ueber das Verhalten des Dampfes bei der Ausdehnung…", Ann. 82 Heft 2, pp. 263–274, against Thomson's letter | Ann. 82 pp. 263–264 | D | IMG |
| Mar 1851 | Holtzmann against Clausius, Ann. 82 pp. 445–451 | Ann. 82 p. 445 | D | IMG |
| 17 Mar 1851 | Thomson reads the Dynamical Theory | Proc. RSE 3 p. 45, p. 48 | D | IMG |
| 27 Mar 1851 | Rankine's letter to Thomson. K: C | Math. Papers vol. 1 p. 200 | D | IMG |
| 4 Apr 1851 | Thomson's footnote on that letter. K: C | Math. Papers vol. 1 p. 200 | D | IMG |
| 21 Apr 1851 | Rankine's fifth section read, Edinburgh | Misc. Papers p. 300 (footnote) | D | IMG |
| 29 Apr 1851 | Thomson excited by Joule's communication on steam from an orifice | Thompson p. 225 | H | IMG |
| 1850–51 | Thomson reads Rankine's centrifugal-theory paper and objects; Rankine changes sections 2 and 3. K: C, in Rankine's own words | Misc. Papers p. 16 IMG (reprint) | D | IMG |
| May 1851 | Clausius's article republished in the Phil. Mag. (May number); Clausius answers Holtzmann (Ann. 83 Heft 5, p. 118); Joule's footnote of May 1851 | Phil. Mag. 1851 p. 474 fn.; Ann. 83 p. 118; Joule, Sci. Papers p. 294 | D | IMG / OCR |
| 10 May 1851 | Thomson answers Clausius, Phil. Mag. June 1851 | Phil. Mag. S. 4, 1, p. 474 | D | IMG |
| Aug 1851 | Clausius, "Reply to a Note from Mr. W. Thomson", Phil. Mag. S. 4 vol. 2 p. 139 | Phil. Mag. S. 4 vol. 2 p. 139 | D | IMG |
| autumn 1851 (month not read) | Thomson, "Second Note on the Effect of Fluid Friction", vol. 2 p. 273 | Phil. Mag. S. 4 vol. 2 p. 273 | D | IMG |
| 6 Jun 1851 | Thomson elected FRS | Thompson p. 226 | H | IMG |
| 19 Jun 1851 | Joule reads "On the Air-Engine" | Joule, Sci. Papers p. 331 | D | REC (date not read on the page) |
| Jun–Aug 1851 | Thomson in Paris and Florence, writes for Regnault; back 11 Aug. | Thompson p. 226 | H | IMG |
| 1 Oct 1851 | Rankine to Stokes | Marsden thesis | H | OCR |
| 18 Dec 1851 | Rankine paper read, Edinburgh | Gordon, Proc. RSE 8 | R | OCR |
| 19 Apr 1852 | Thomson communicates the Dissipation paper | Thompson p. 230 | H | OCR |
| about 14–24 May 1852 (letter of 7 Jun 1852) | Thomson, ten days at Manchester with Joule | Thompson p. 231 | D | IMG |
| 13 Jul 1852 | Thomson engaged | Thompson p. 232 | D | OCR |
| 14 / 15 Sep 1852 | Thomson marries | Thompson p. 233 | H | OCR |
| 1852 | Loch Katrine scheme revived by Rankine and John Thomson | Tait p. xxii | R | IMG |

The two known rows of the task that are not confirmed: "Joule and Thomson met at Oxford in June 1847" has a type R quote (Thomson 1882, Joule 1885) and the contemporary letters of 11 and 20 June; no contemporary letter that tells of the meeting itself: the letter to James "after the meeting" (p. 266 IMG) has no date.
