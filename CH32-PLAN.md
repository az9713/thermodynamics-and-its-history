# Chapter 32 plan. Argon

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 36 (REPORT 36.1 nitrogen, 36.2 argon, 36.3 companions, 36.4 lives), LEDGER.md entries L32-N, A, C, V, LIVES.md "Chapter 32 persons". Rules for writers: `ch32/BRIEF.md`. Chapter head, symbols and fixed tags: `ch32/CH32-FRAME.md`.

## 1. The question and the claim

**Question for the reader.** Why is nitrogen from the air heavier than nitrogen from ammonia?

**Answer that the chapter can support.** Because the "nitrogen" of the air holds about one part in a hundred of a heavier gas. The chapter gets there in five steps, and each step rests on its own kind of evidence.
- A weighing: with all the oxygen for burning ammonia taken from pure oxygen, the difference is about 1/2 per cent. For four other chemical sources it is 11 mg in 2.31 g.
- A separation: the residue is obtained by two chemical ways (sparks with oxygen, hot magnesium), and a physical way (atmolysis) makes atmospheric nitrogen heavier without any chemical change.
- A density: about 19·9 on the scale with oxygen 16.
- A sound measurement: the ratio of specific heats is near 5/3. Then the energy of heating goes to translation.
- An inference: if a molecule of two atoms would rotate, argon has one atom in the molecule. With the density this gives the atomic weight 40.

**What stays open in 1895.** Whether about 5 per cent of the molecules are pairs; why 40 stands beside potassium with 39·1; whether argon is one element or a mixture. The companions answer the last question for a small part of the gas. The order of argon and potassium stays without a reason in this chapter.

**Main results of the chapter entry and their sections.** (1) The two densities: 32.1 and 32.2. (2) Argon, separation, density, ratio: 32.3 to 32.6. (3) Helium, neon, krypton, xenon and the group: 32.7.

**Result ids and their sections.** B:Rayleigh:R1: 32.1. R2: 32.2. R3: 32.4. R4: 32.1 (absolute densities) and 32.8. R9: 32.8. B:Ramsay:R1: 32.5 and 32.6. R2: 32.4. R3 and R4: 32.7. R5 and R6: 32.8.

## 2. Story line

1. **Pick-up.** §6.8 tells Cavendish's bubble of 1785, "not more than 1/120 of the bulk of the phlogisticated air" (6.224), and says that the residue is a matter for this chapter. §25.8 ends with the question of which differences of property require a distinct element. §28.7 has the only gas measured at 5/3, mercury vapor, and the unexplained ratios of the common gases. §28.1 has the letters of 1870 between Maxwell and Strutt.
2. **32.1** opens with a letter dated Terling, 24 September 1892. A question about the exact density of gases gives a difference of one part in a thousand. The section goes back to 1871, 1873 and 1879 to say how a country house became a laboratory for weighing.
3. **32.2** makes the difference larger. If all the oxygen is pure, it is about 1/2 per cent (March 1893). By April 1894 four chemical sources agree and two atmospheric ways agree, 11 mg apart.
4. **32.3** has two laboratories and one gas: letters from 24 May to 7 August 1894, the announcement at Oxford on 13 August, and the old experiment of Cavendish. The mathematics says what the excess of weight alone can tell: one equation for two unknowns.
5. **32.4** supplies the second equation. The gas is separated and weighed.
6. **32.5** uses the dust tube of Kundt on the new gas. On 31 January 1895 the measured numbers and the word "monatomic" are discussed in one room.
7. **32.6** joins density and ratio to get 40, and finds no place for it. Mendeleev proposes N3 and later withdraws it.
8. **32.7** finds helium in a mineral (March 1895), predicts an element of weight 20 (August 1897), and takes three gases from liquid air (1898). One announced element, metargon, is retracted. The five gases make a group, on a condition.
9. **32.8** has two weighings at the limits of the method: densities carried to low pressure (1905) and a gas weighed in a bulb with a micro-balance (1911). Between them helium appears from radium (1903).
10. **Hand-over.** A gas whose heat of 3R/2 for each mole is all translation goes to Chapters 35 and 38. Chapter 33 does not depend on this chapter: the last paragraph of 32.8 must not claim a link to radiation.

**Why eight sections.** Each section has one dated act, one kind of evidence and one derivation. Three joins were considered.
- 32.1 with 32.2: refused. The first has the method of weighing, the second the comparison and its statistics. Together they hold more than 5,000 words.
- 32.3 with 32.4: possible, but refused. 32.3 has the smallest mathematics. It is kept because the letters of August 1894 and the mixture equation answer one question: what did each of the two have before the other wrote? It can be shorter than 5,000 words.
- 32.5 with 32.6: refused. A ratio of heats and an atomic weight are two results with different premises, and the usual account runs them together.

**Order.** 32.6 runs to 1902 and 32.7 begins in March 1895. 32.6 comes first because it is the consequence of 32.5. The first sentence of 32.7 must say that it goes back.

## 3. The eight sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 32.1 | (32.1)–(32.60) | 321-n | `ep321_weighing.py` | `ch32/ep321.md` |
| 32.2 | (32.61)–(32.120) | 322-n | `ep322_statistics.py` | `ch32/ep322.md` |
| 32.3 | (32.121)–(32.180) | 323-n | `ep323_mixture.py` | `ch32/ep323.md` |
| 32.4 | (32.181)–(32.240) | 324-n | `ep324_separation.py` | `ch32/ep324.md` |
| 32.5 | (32.241)–(32.300) | 325-n | `ep325_sound.py` | `ch32/ep325.md` |
| 32.6 | (32.301)–(32.360) | 326-n | `ep326_forty.py` | `ch32/ep326.md` |
| 32.7 | (32.361)–(32.420) | 327-n | `ep327_companions.py` | `ch32/ep327.md` |
| 32.8 | (32.421)–(32.480) | 328-n | `ep328_limits.py` | `ch32/ep328.md` |

Chapter head: notes 320-n. Scripts: `code/ch32/`.

**Rule for the numbers.** Only three tags are fixed: (32.1), (32.121) and (32.301). Each is the first numbered display of its section, so it cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words ("the bound of §32.5"), and the assembly puts in the number. The speed of sound (28.363)–(28.364), the dust-tube formula (28.365), its error (28.368), the count of energy terms (28.370) and (28.425), and the ratio of Clausius (20.370), are cited from the finished chapters and are not numbered again.

### 32.1 Terling, 24 September 1892. A part in a thousand

**Question.** How well can a gas be weighed, and what does a difference of one part in a thousand mean?

**Persons.** Rayleigh; Ramsay (suggests the ammonia method); Maxwell (letter of 1871); William Thomson (letter of 1879); Gordon (assistant); Vernon Harcourt, Regnault (named).

**Sources.** N92, *Nature* 46, 512–513. D93, Proc. R. Soc. 53, 134–149. H92, Proc. R. Soc. 50, 448–463 (p. 461 to 463 used). First print of the Royal Institution lecture, Proc. R. I. 14, 524–525. Strutt 1924, pp. 48–49 (1871), 99–100 (1879), 187–188. REPORT 36.1 and 36.4.

**Content.** The letter and its two methods. The road: the letters of February and March 1871 on the Cavendish chair (Maxwell took it; the recipient was John William Strutt, Lord Rayleigh from 1873); the chair in 1879; the laboratory at Terling. The weighing: a globe, a dummy globe, a pressure gauge, ice. The densities of 1893.

**Proofs and premises.**
- Weighing equation $m=w_e-w_f+\rho_a\,\Delta V$ (32.1). Premises: the dummy globe has the same external volume; the density of the outside air is the same for both; the balance is linear; the empty globe holds no gas; buoyancy of the weights neglected. Show that the outside buoyancy cancels and the shrinkage does not.
- Size of the shrinkage term: 0·00056 g (1893), 0·000533 g (H92). Compare with 2·31 g and with 11 mg.
- Density from weight: $\rho=0.99914\,m/1836.52$, with the meaning of the factor (pressure under the gravity of Paris).
- Share of the ammonia nitrogen, $f_{\rm am}=\tfrac23/(\tfrac23+3.773)=0.150$. Premises: $4\mathrm{NH_3}+3\mathrm{O_2}\to2\mathrm{N_2}+6\mathrm{H_2O}$ removes all oxygen; oxygen is 0.2095 of dry air (this book's input: give its source or use the paper's 0.21); all other gas counts as nitrogen.

**Numbers.** 1/1000; the globe weights 2·37661, 2·62704, 2·31026 g, each + 0·00056; 1·29327, 1·42952, 1·25718 g/l; 15·882 (from H92, not from D93); 1/7.

**Ends with.** The proposal of the letter: impurity, or a different state of nitrogen; the question goes to chemists.

**Do not claim.** That the letter prints a table or names a new gas. That the copper method was historically first: the lecture of 1895 puts ammonia first (type R), the letter only numbers the methods. That Gordon did a given weighing.

### 32.2 London, March 1893 to April 1894. Eleven milligrams

**Question.** Is the difference real, and does it depend on the chemical source?

**Persons.** Rayleigh; Thorpe (suggests urea); Lupton (a name only).

**Sources.** D93, p. 146. A94, Proc. R. Soc. 55, 340–344. RR95, Phil. Trans. A 186, 187–193. REPORT 36.1.

**Content.** All oxygen pure: the difference becomes about 1/2 per cent. The tables of 1894 and 1895. Three explanations tested: oxygen left in the heavy gas, hydrogen in the light gas, dissociated molecules (silent discharge, storage for eight months).

**Proofs and premises.**
- Oxygen needed to explain the excess: $y=\delta/(w_{O_2}/w_{N_2}-1)$ gives 1/27 of the gas; the print has 1/30 and "about one sixth" of the oxygen of the air.
- Dissociation: a fraction of free atoms lowers the density; how large it must be for 1/200; why storage and discharge speak against it (premise: free atoms would recombine or the discharge would change their number).
- Statistics of the two sets, labeled modern and this book's: 12 atmospheric runs, mean 2·31017 g, standard deviation 0.14 mg; 16 chemical runs, mean 2·29908 g, standard deviation 1.09 mg; difference 11.09 mg with standard error 0.28 mg. Premises: independent runs; common errors of globe, gauge and shrinkage cancel to first order in the difference; the unequal spreads need separate variances. Give also the means by method, because the chemical set is not one population (nitric oxide 2·30008, nitrous oxide 2·29904).

**Numbers.** All runs of A94, pp. 342–344 and RR95, pp. 187–189; 11 mg; 1/200; +0.0006 g; 1·2511 and 1·2572 g/l.

**Ends with.** 19 April 1894, a paper that reports the anomaly and names no gas.

**Do not claim.** That a table of ammonia weights exists. That Rayleigh calculated a standard error. That the ratio 40 (difference to standard error) is a proof against errors common to one set.

### 32.3 London and Terling, 24 May to 13 August 1894. One gas, two laboratories

**Question.** What can the excess of weight alone say about an unknown gas?

**Persons.** Rayleigh, Ramsay; Dewar; Cavendish (1785, from §6.8); Madan (the name); Percy Williams; Roscoe.

**Sources.** Strutt 1924, pp. 201–205, 209, 212 (viewed on the image); pp. 189–190, 193–197, 213–216 (machine text only). Tilden 1918, pp. 129–130, 133. *Nature* 50, p. 410. RR95, pp. 191–195. REPORT 36.4 and 36.2.

**Content.** Who had what, and when: Ramsay with hot magnesium, Rayleigh with Cavendish's sparks. The disputed leave: Ramsay's letter of 24 May, no answer found, and the letter of 4 August ("I didn't want to trespass on your preserves and yet I feel that I have done so"). The proposal of 6 August and its acceptance on 7 August. Oxford, 13 August. The two accounts of who pointed to Cavendish (Dewar, in Rayleigh's lecture and Boys's letter; Ramsay's own claim of 1898).

**Proofs and premises.**
- Mixture law (32.121): $W'=(1-a)W_N+a\,W_x$. Premises: ideal gases; the same volume, temperature and pressure; no reaction; one added gas.
- One equation, two unknowns: the excess fixes only $a\,(D-1)=0.0049$, with $D$ the density of the unknown gas in units of chemical nitrogen. The paper's own examples: $D=2$ gives 1/2 per cent, $D=1.5$ gives 1 per cent (p. 192).
- What Cavendish's 1/120 allows as an upper bound, with the premise that the residue is the whole of the unknown gas.

**Numbers.** 0·49 and 0·98 per cent; 19·075 (letter) beside 19·086 (paper).

**Ends with.** A gas announced by voice at Oxford, with no density in print and no name in use.

**Do not claim.** That Ramsay had, or did not have, permission: give both documents. That Cavendish isolated argon: the paper calls it "not improbable". That Madan's name was adopted at once. A motive for Dewar.

**Precondition.** Quote a letter only from a page viewed on the image. The pages with machine text only are paraphrased, or viewed first (decision 3).

### 32.4 London and Terling, December 1894 to March 1895. A mixture taken apart

**Question.** Can the heavy part be separated, and what does it weigh?

**Persons.** Rayleigh, Ramsay; Dewar; Percy Williams (the first separation by magnesium, p. 202); Crookes, J. J. Thomson (alternator); Olszewski.

**Sources.** RR95, pp. 195–228 and 231–234, addendum p. 238. Proc. R. Soc. 57, 265–287 (Abstract). REPORT 36.2.

**Content.** Opening act: Dewar's question to Rayleigh of 4 December 1894 and the answer that the two work "in concert" (Strutt p. 212 on the image, pp. 213–215 machine text). Three ways, each with its apparatus: atmolysis through tobacco pipes, hot magnesium, sparks with oxygen over alkali. The checks with chemical nitrogen (pp. 208–210). The weighings. Solubility. The substances that did not combine.

**Proofs and premises.**
- Atmolysis: with an escape rate proportional to $M^{-1/2}$ (mean speeds at one temperature: Chapters 20 and 22), the gas that stays behind is enriched in the heavier part; derive the sign and the order of size. Premises: flow of single molecules through the pores; well-mixed gas; small fraction escaped, or the equation for a finite fraction. A pure gas would not change its weight: this is the logical force of the experiment.
- Density by difference, $d=D+(D'-D)/\alpha$, from (32.121): 20·6 as the first estimate. An error in $\alpha$ passes in the same proportion to $d-D$, so a loss of argon by solution makes $d$ too high.
- Density by weight: $\rho_0=(w/V)(760/p)(1+t/273)$, then the scale with oxygen 16.
- Correction for nitrogen left in the sample (15·4 per cent: 19·086 to 20·0).
- Share of argon from 19·9: 1.16 per cent of atmospheric nitrogen, 0.91 per cent of air (this book).

**Numbers.** +2·6 mg and +3·5 mg (mean); 921 cc from 93·4 l; 65 cc from 7925 cc of air; 75·0 from 7308 cc; 19·45, 19·7, 19·9; the six values of p. 238, mean 19·900.

**Ends with.** A gas of density 19·9 that combined with nothing tried.

**Do not claim.** That 20·6 is a result. That 19·88 is the mean of the three values: it is 19·85. That argon cannot combine at all. The dates of the pipe experiments, unless the paper gives them.

### 32.5 London, 31 January 1895. The sound of argon

**Question.** What does the speed of sound prove about a molecule?

**Persons.** Ramsay (determined the ratio, *Nature* 52, p. 163), Rayleigh; Kundt, Warburg, Clausius (earlier chapters); FitzGerald, Armstrong, Rücker, Lord Kelvin (discussion); Bevan.

**Sources.** RR95, pp. 228–231, 235, 238–240. *Nature* 51, p. 356. *Nature* 52, pp. 127–128, 163–164. Strutt 1924, pp. 216–218 (p. 218 on the image). REPORT 36.2.

**Content.** The tube of 2 mm and the tube of 8 mm; the controls with hydrogen and carbonic acid. "Practically 1·66". Rayleigh tones down the inference (son's account, type R). The discussion. The runs of February and March. Bevan's argument and Rayleigh's reply.

**Proofs and premises.**
- Start from (28.365); do not derive the speed of sound again. Say what cancels (the frequency) and what is assumed (air at 1·408; the same tube correction for both gases).
- Share of heat that goes to translation: cite (20.370), $K/H=\tfrac32(\gamma-1)$, written $\beta$ here. Premises: ideal gas; constant $c_v$. Then $\beta=1$ exactly at $\gamma=5/3$. Do not number it again.
- What 5/3 proves and what it does not. Proved: heating goes to translation. Not proved without a further premise: one atom. The premise, in the paper's words: the alternative is that the atoms have no relative motion, "even of rotation, a conclusion improbable in itself" (p. 235).
- Mixture of single atoms and rigid pairs: $x=(5-3\gamma)/(2\gamma-2)$. Premise: heat capacities add; pairs have five terms. Bevan averaged the ratios, which is not correct (1·653 against 1·645).
- Reading scatter of 19 March: standard error of $\gamma$ about 0.007 (this book); it is not the total error, as 1·644 against 1·61 shows.
- Constant $pv/T$ from −88° to +250°: what it excludes (a change of association in that range) and what it does not (a constant association).

**Numbers.** 1·644, 1·61; 1·641, 1·629, 1·659; mean of 1·644 and the three later values 1·643, or 1·648 without 1·629; $x$ from 1.7 to 13.9 per cent. For the Abstract: 1·65 and 1·61.

**Ends with.** The sentence of p. 240: "The question must therefore for the present remain open."

**Do not claim.** That a run by 31 January gave 1·66. That the ratio gives the atomic weight: that is §32.6. That the classical count explains why an atom does not rotate. One labeled sentence can say that the later answer is quantum theory (Chapter 38 treats heat capacities).

### 32.6 London, February 1895 to October 1902. Forty, and no place in the table

**Question.** What does the table of elements do with an atom of weight 40?

**Persons.** Rayleigh, Ramsay; Gladstone, Reynolds, Bevan; Mendeleev; Collie, Travers (named).

**Sources.** RR95, pp. 235–237, 240. *Nature* 51, pp. 389–390, 486–487, 543. *Nature* 52, pp. 127–128, 164. Mendeleev, *Principles* (reprint of 1901), pp. 496–497; *Chemical Conception of the Ether* (1904), p. 19. Tilden pp. 88–89 (machine text). REPORT 36.2 and 36.4.

**Content.** Two premises, one number. The three readings of density 20: one atom of 40; two atoms of 20; N3 with density 21. Gladstone and Reynolds prefer 20 because of the table. Mendeleev prefers N3. Rayleigh weighs N3 on 5 April. Ramsay's letter of 25 February. Mendeleev withdraws (text dated October 1902).

**Proofs and premises.**
- (32.301): $M=32\,\rho/\rho_{O_2}=2d$ and $A=M/z$, with $z$ atoms in the molecule. Premises: Avogadro's hypothesis; densities at the same temperature and pressure; low pressure (correction in §32.8).
- Table of consequences for $z=1,2$ and N3: weight, density, expected $\gamma$, place. State for each which measurement speaks against it.
- N3: the density 21 seen as 19·9 to 20 needs a mixture with nitrogen; the share needed is 14 per cent for 20 (print) and is computed for 19·9. Expected $\gamma$ of a rigid bent molecule 4/3, of a rigid straight one 7/5.
- Share of pairs that lowers the atomic weight to 38: 4·74 per cent (p. 240); compare with the bound of §32.5.
- Mixture of two elements, 37 and 82: 6·7 per cent of the heavier (pp. 236–237).

**Numbers.** 39·9 (paper), 39·8 (Abstract); potassium 39·1; 37·9 (Bevan).

**Ends with.** A place left open in print: the paper gives a "reason to doubt whether the periodic classification … is complete" (p. 236).

**Do not claim.** A public dispute of Mendeleev with Ramsay. That the paper says in words that argon outweighs potassium. That the order of weights was explained; Chapter 25 has the same reversal for tellurium and iodine. Ramsay's three statements of 1895 differ: doubt about the table (31 January), "a fresh proof of the periodic law" (letter of 25 February, as quoted by Mendeleev), no place for 40 (June, with Collie and Travers; not opened). Give them with their dates and do not smooth them. Do not print "received on the 29th" of February 1895 without the remark that the date is impossible.

### 32.7 London, March 1895 to 1901. Four companions

**Question.** Is argon alone, and what makes a group?

**Persons.** Ramsay, Travers; Crookes, Lockyer, Miers, Hillebrand, Collie, Hampson, Baly; Palmieri (named).

**Sources.** Helium: Proc. R. Soc. 58, 65–67 and 81–89; 59, 325–330. Toronto address, *Nature* 56, p. 380. Krypton: Proc. R. Soc. 63, 405–408. Neon and "metargon": 63, 437–440. Xenon: Report of the British Association, Bristol 1898, 828–830 (machine text). Memoir: Phil. Trans. A 197, 47–89. REPORT 36.3.

**Content.** A mineral, a yellow line, a tube to Crookes. The density and the sound of helium. An element predicted by differences: weight 20, density 10. Liquid air from Hampson. Krypton, neon, a false element, xenon. The table of 1901.

**Proofs and premises.**
- Density from a small bulb and its error: 0·2 mg makes 0·014 in the density (Ramsay's own statement, 1896).
- Sound in helium: apply (28.365); the printed 1·863 and 1·74 do not follow from the printed data (1.906 and 1.780). Ratios above 5/3 cannot come from more internal terms; so the experiment has an error.
- Prediction by differences: 16 above helium, 20 below argon. It is a regularity, not a derivation.
- Atomic weight from density for five gases by (32.301), with $z=1$ as a condition: "if it be granted that they are monatomic, they form a group by themselves" (p. 83).
- Neon as a residue: how a remaining share of argon shifts the density, by (32.121).

**Numbers.** 587·49; helium 2·114 to 2·181 (1896), 1·98 (1901); krypton 22·47 and 1·666, neon 14·67 (impure, 1898), 9·96 (1901); neon 1·655 (impure, Bristol); 40·78; 64·0; weights 4, 20, 40, 82, 128. Neon 1901: 9·99 and 9·94 printed, 10.19 and 10.14 recomputed; cause open.

**Ends with.** A column of five gases on a condition, and the sentence "the group ends here" (p. 83). The table of 1901 prints Ar 40 before K 39: the reversal of §32.6 stands in print without a reason.

**Do not claim.** That metargon was an element: retracted in 1901 (pp. 47–48). That Dewar supplied or refused liquid air: no document. That the ratio was measured on pure neon, pure krypton or xenon. That Hillebrand found helium: Hillebrand took the gas for nitrogen. That Ramsay held helium to be absent from the air for good: the statement of 1895 was reversed in 1898. Modern atomic weights, unless a source is opened.

### 32.8 London, July 1903 to January 1911. Weights at the limit

**Question.** How far can the weight of a molecule be trusted when the gas is not ideal, or when there is almost none of it?

**Persons.** Rayleigh; Gordon; Ramsay, Soddy, Whytlaw-Gray (printed "Whytlaw Gray"); Rutherford (lent 30 mg of radium bromide); Stas (named).

**Sources.** Ramsay and Soddy, Proc. R. Soc. 72, 204–207. C05, Phil. Trans. A 204, 351–372. Whytlaw Gray and Ramsay, Proc. R. Soc. A 84, 536–550 (pp. 536, 548, 550 on the image). REPORT 36.1, 36.3, 36.4.

**Content.** In date order: helium appears in a tube of emanation (17 to 21 July 1903); two Nobel prizes, 8 November 1904; Rayleigh's densities at half an atmosphere (1905); five weighings of the emanation (1910–11). The later lives in short, with the lithium claim of 1907 if decision 5 allows it.

**Proofs and premises.**
- Low-pressure limit: $M=\lim_{p\to0}\rho RT/p$, from the virial form; then $M_1/M_2=(\rho_1/\rho_2)(1+\alpha_1p)/(1+\alpha_2p)$. Premises: pure gas; one temperature; $\alpha p$ small. (The frame writes $\kappa_p$ for this $\alpha$ of the paper.) $\alpha=2(1-B)$ to first order, exact $2(1-B)/(2B-1)$.
- Nitrogen 14·008 against 14·05 of Stas: the correction, step by step.
- Weight of the emanation: $M=32(w/V)/1.429$ with $V$ at 0° and 760 mm. Premise: one atom in the molecule. A mean of five and its scatter; the choice of 222·4 comes from radium minus one helium, 226·4 − 4, and not from the five weighings alone.

**Numbers.** 28·005 to 28·016; 14·008; 44·268 to 44·014; 227, 226, 225, 220, 218, mean 223; 222·4. P. 550 prints 222·4 for radium: a misprint for 226·4.

**Ends with.** What the chapter gives: gases whose heat is all translation, for Chapters 35 and 38, and a method for molecular weights that states its limit.

**Do not claim.** That the paper of 1903 speaks of transmutation or gives a quantity of helium. That Soddy came to London in the autumn of 1903: the paper was received on 28 July. That 222·4 was the mean measured. A link to radiation (Chapter 33). An opinion on Ramsay's claim of 1907 without a source.

## 4. Dependencies and waves

| Section | Needs | Can start |
|---|---|---|
| 32.1 | §6.8, §28.1; (28.363) is not needed | wave 1 |
| 32.2 | (32.1) from the frame | wave 1 |
| 32.4 | (32.121) from the frame | wave 1 |
| 32.5 | (28.363)–(28.370), (28.425), (20.370) | wave 1 |
| 32.7 | (28.365), (20.370); (32.121), (32.301) from the frame | wave 1 |
| 32.3 | (32.121) is its own; text of 32.2 for the join; viewed letters (decision 3) | wave 2 |
| 32.6 | (20.370); (32.301) is its own; text of 32.5 (bound for pairs); §25.2–25.3 | wave 2 |
| 32.8 | (32.301); text of 32.1 (weighing) and 32.7 (join) | wave 2 |

Five writers can work at one time in wave 1, because the frame fixes the three shared tags.

**Boundary of 32.5 and 32.6.** 32.5 stops at the molecule: how the energy is shared, and the premise for one atom. 32.6 begins with the density and has the atomic weight, the pairs that would give 38, N3 and the table. Bevan's mixture ratio is in 32.5; Bevan's weight 37·9 is in 32.6.

## 5. Ties: what is proved

| Pair | Class | Document | Use |
|---|---|---|---|
| Rayleigh – Ramsay | **Tie** (letters both ways, joint paper) | Strutt pp. 201–205, 209; *Nature* 46, p. 512 | 32.1–32.6 |
| Maxwell – J. W. Strutt | **Tie** (14 February and 15 March 1871) | Strutt pp. 48–49 | 32.1 |
| W. Thomson (Kelvin) – Rayleigh | **Tie** (letter of 17 November 1879; meeting of 31 January 1895) | Strutt pp. 99–100; *Nature* 51, p. 356 | 32.1, 32.5 |
| W. Thomson – Ramsay | attended lectures and laboratory, about 1869–70 (type R) | Tilden pp. 29–31 | 32.5, brief |
| J. J. Thomson – Rayleigh | **Tie** (loan of the alternator) | paper p. 215 (D); Strutt p. 206 (R) | 32.4 |
| Rayleigh – Dewar | **Tie** (letters of 4 to 6 December 1894) | Strutt p. 212 (image), 213–215 (machine text) | 32.4 |
| Ramsay – Dewar | dispute on hydrogen, seen at second hand only | a paper of 1956 | leave out |
| Rayleigh – Bevan | **Tie** (letter and reply by name) | *Nature* 52, pp. 127–128 | 32.5, 32.6 |
| Rayleigh – FitzGerald | **Tie** (a communication read at the meeting) | *Nature* 51, p. 356 | 32.5 |
| Ramsay – Mendeleev | a dinner of 1884 (letter, machine text); a letter of 25 February 1895 known from the recipient's quotation; **judgement in print** by Mendeleev, withdrawn | *Principles* pp. 496–497; *Nature* 51, p. 543; ether book p. 19 | 32.6 |
| Rayleigh – Mendeleev | judgement in print: Rayleigh weighs N3 | *Nature* 52, p. 164 | 32.6 |
| Gladstone, Reynolds – the authors | judgement in print; no reply found | *Nature* 51 | 32.6 |
| Ramsay – Crookes; Ramsay – Lockyer | **Tie** (tubes sent, March 1895) | *Nature* 51, p. 543; Proc. R. Soc. 58 | 32.7 |
| Ramsay – Hillebrand | **Tie** (letter and mineral sent) | REPORT 36.3 | 32.7 |
| Ramsay – Travers | **Tie** (assistant, co-author) | helium paper; papers of 1898 and 1901 | 32.7 |
| Ramsay – Soddy; Ramsay – Whytlaw-Gray | **Tie** (co-authors) | papers of 1903 and 1911 | 32.8 |
| Ramsay – Rutherford | **Tie** (30 mg of radium bromide lent) | paper of 1903 | 32.8 |
| Kundt and Warburg; Clausius; Cavendish | use of work | paper pp. 193–195, 231, 235 | 32.3–32.5 |

## 6. Images

Rules: `PIPELINE.md` W1b. Candidates and marks: REPORT 36.4, section 5.

**Passed the licence check (five):** Rayleigh by Philip Burne-Jones; Ramsay by Leslie Ward (*Vanity Fair*, 2 December 1908); from Strutt 1924: Rayleigh with Richardson about 1865 (facing p. 10), self-portrait 1870 (facing p. 44), Kelvin and Rayleigh in the laboratory at Terling, July 1900 (by A. G. Webster). The three plates were not opened: view them before use. Chapter 28 already uses the portrait by Reid and a letter of 1870; do not repeat them.

**Pages and drawings to look for (prints of 1785 to 1911).** Check the terms of the scan for each one: the age of the print does not clear the terms of the scan.

| Image | Section | What the reader must see |
|---|---|---|
| *Nature* 46, p. 512, the letter | 32.1 | a question to chemists, with no table |
| the balance, globe and gauge: D93, pp. 135–138, if a figure is there | 32.1 | the dummy globe |
| A94, p. 343 and p. 344, the tables | 32.2 | two sets of numbers that do not overlap |
| Cavendish's plate of 1785 (Phil. Trans. 75) | 32.3 | the bent tube over mercury; check that Chapter 6 does not use it |
| argon paper: title page 187 | 32.4 | "Received and Read January 31, 1895" |
| argon paper: Figs. 1 to 8 (pp. 198, 200, 202–204, 212, 216, 218, 226) | 32.4 | sparks, magnesium train, pipes, large flask |
| argon paper: p. 229 or 230 and p. 239, the sound tables | 32.5 | measured 1·644, 1·641, 1·629, 1·659 |
| *Nature* 51, p. 356 | 32.5 | the discussion |
| *Principles*, p. 497, or ether book, p. 19 | 32.6 | N3 proposed; N3 withdrawn |
| Proc. R. Soc. 58, p. 83, woodcut | 32.7 | the apparatus for helium |
| *Nature* 56, p. 380 | 32.7 | the prediction of the weight 20 |
| **Hold** (co-author Travers, death year not checked): Phil. Trans. A 197, pp. 48 and 83, Figs. 1 to 4 and 8, Plate 3 | 32.7 | the retraction; the table of 1901; drawn spectra |
| **Hold** (co-author Whytlaw-Gray, death year not checked): Proc. R. Soc. A 84, p. 548 | 32.8 | five weights, 218 to 227 |

Alternative scan for the argon paper: Rayleigh, *Scientific Papers*, vol. 4 (1903), leaves about 149 to 156 and after.

**Not to use:** all images with HOLD or FAIL in REPORT 36.4; Travers's books of 1928 and 1956 (in copyright). Not found: the meeting of 31 January 1895; Terling Place with an allowed licence; the laboratories.

**Figures to draw:** a globe and its dummy with the forces (32.1); the two sets of weights on one line (32.2); the curve $a(D-1)=0.0049$ with the measured point (32.3); enrichment against the fraction left behind (32.4); $\gamma$ against the share of rigid pairs, with the measured values (32.5); atomic weights from chlorine to calcium with argon at 40 (32.6); weights of the five gases (32.7); $\rho RT/p$ against $p$ (32.8).

## 7. What must not be claimed

1. That the measured ratio of argon was 1·66. It is the theoretical value 5/3 and the printed conclusion.
2. That the ratio alone shows one atom, or alone gives 40.
3. That a table of ammonia weights is in print. The entry question compares air and ammonia; the tables compare air with other sources. Say this in 32.2.
4. That Rayleigh or Ramsay stated an uncertainty for the densities or for $\gamma$. The standard errors are this book's.
5. "First" for the ammonia method, the discovery of helium on Earth (Palmieri's claim of 1881 is in print; its original was not opened) or the group of inert gases.
6. That Ramsay took the subject without leave, or with leave. Two documents, no judgement.
7. A public disagreement of Mendeleev and Ramsay, 1895 to 1903.
8. That Dewar proposed N3 or attacked the argon paper in print in 1895: not found.
9. That metargon is argon-like in any real sense; that the helium of 1903 was measured in quantity.
10. A later fact without a source: modern atomic weights (krypton 83.80, xenon 131.29 and others), the critical temperature of nitrogen, isotopes as the reason for argon before potassium, the later judgement of the copper-to-lithium claim. The reports have them from memory or not at all.

## 8. Worked exercises, one for each section

1. 32.1: the shrinkage term is 0·00056 g. Take 1.20 g/l for the outside air and find the change of volume (0.47 cc, about 1 part in 3900 of 1836.52 cc).
2. 32.2: what fraction of nitrogen molecules, split into free atoms, makes the gas lighter by 11 mg in 2.31 g? (0.49 per cent.)
3. 32.3: take Cavendish's 1/120 as the whole share of the unknown gas and find its density from the excess of 1894 (1.58 times nitrogen, 22 on the scale with oxygen 16). Then use 19·9 and find the share.
4. 32.4: atmospheric nitrogen escapes through a pipe with rates in the ratio of the inverse square roots of the molecular weights. What fraction is left when the globe is 2·6 mg heavier? (About 0.28, with ideal separation and mixing.)
5. 32.5: compute $\beta$ for 1·408, 1·61, 1·644 and 1·659 (0.612, 0.915, 0.966, 0.989), and the share of rigid pairs that each value allows for argon.
6. 32.6: show that density 19·9 needs 15.7 per cent of nitrogen in a gas of N3, and compute the ratio of heats of this mixture for rigid straight and rigid bent N3.
7. 32.7: compute the ratio for krypton from the printed half waves and densities (1.669; the print has 1·666), and the change of density that an error of 0·2 mg makes in the helium bulb.
8. 32.8: from $\alpha$ of oxygen −0·00094 and of nitrogen −0·00056 at 0°, correct 28·005 to 28·016.

The numbers in exercises 1, 3, 4, 5, 6 and 7 were computed for this plan. The writers check them again in their scripts.

## 9. Gaps and decisions

**Not opened (the item exists; no agent of this chapter read it).** Ramsay on argon and helium, Proc. R. Soc. 1895 (item rspl_1895_0077); Ramsay, Collie and Travers, J. Chem. Soc. Trans. 67, 684 (extract only); Crookes and Ramsay in *Chemical News* 71, 151; prints of Vernon Harcourt and of Lupton; Palmieri 1881; Cleve; Langlet; Olszewski's paper; Steele and Grant on the micro-balance; the Russian text of Mendeleev; Ramsay and Dewar on hydrogen; the first two memoirs of Rayleigh on low pressures (1901, 1902); Travers 1956 (in copyright).

**Searched and not found.** A printed answer of Ramsay to Mendeleev on N3; a print of 1895 by Dewar against the argon paper (only *Nature* searched); a reply to Gladstone or Reynolds; an answer to Ramsay's letter of 24 May 1894; a document on liquid air from Dewar; the name of an assistant for the sound work; *Les Prix Nobel en 1904*.

**Weak access (machine text; look at the image before a quotation).** Strutt pp. 189–190, 193–197, 211, 213–216, 313–314; Tilden pp. 88–89, 127 and 140; Report of the British Association 1898, pp. 828–830; memoir of 1901, pp. 68–81, 84–86, 88–89; paper of 1911, pp. 537–547 and 549; Royal Institution lecture after p. 525 in the first print.

**No source at all.** Modern atomic weights; the later tests of the claim of 1907; the critical temperature of nitrogen; the oxygen share 0.2095.

**Other point.** The entries of Chapters 35 and 38 do not list 32 under "depends on", but this chapter's entry says that it gives them the gas of single atoms. The entries were not changed (text of other chapters).

**Decisions for the lead, with a recommendation.**
1. **Eight sections as in section 3.** Recommended: yes; 32.3 can be shorter. A join of 32.3 and 32.4 must be decided before wave 1, because 32.4 is in wave 1.
2. **A small source task before wave 2** (one sonnet agent): Ramsay, Collie and Travers 1895; rspl_1895_0077; a source for modern atomic weights and for the share of oxygen in air; one source on later tests of the claim of 1907. Recommended: yes. Without it the text omits these items.
3. **View the letters on the image** (same agent): Strutt pp. 189–190, 193–197, 213–216, 313–314 and Tilden pp. 88–89. Recommended: yes, before 32.3.
4. **Persons.** Read "Thomson" as Lord Kelvin, supporting. Add as brief: J. J. Thomson, FitzGerald, Armstrong, Rücker, Gladstone, Reynolds, Bevan, Percy Williams, Gordon, Hampson, Baly, Collie, Hillebrand, Vernon Harcourt. Recommended: yes, no life sheets.
5. **Ramsay's claim of 1907 (lithium from copper).** Recommended: one sentence with Ramsay's own words to Travers, and no judgement, unless task 2 finds a source.
6. **Page images from the Royal Society items on archive.org** ("philtrans…" and "paper-doi…"): the rule names `jstor-*` only; the terms of these two kinds were not checked. **Pages with co-authors** (1898, 1901, 1903, 1911): the death years of Travers, Soddy and Whytlaw-Gray were not checked, and the rule needs public domain by age. Recommended: the image agent reads the terms first and uses *Scientific Papers*, vol. 4, where they are not clear.
7. **Chapters 35 and 38**: add 32 to "depends on". Recommended: yes, by the lead.

**Decided by the lead, 2026-12-22 04:20:** all seven recommendations are accepted. 32.3 and 32.4 stay separate. The source task runs as `ch32-src` (report `.ignore/step6/ch32/ch32-late.md`). `CHAPTER-LIST.md` has 32 in "depends on" of 35 and 38.

## 10. Contradictions settled before the copy (2026-12-22)

The reports are in EVIDENCE.md PART 36 (REPORT 36.1 nitrogen, 36.2 argon, 36.3 companions, 36.4 lives). Changes were made in the reports before the copy:

| Report | Was | Is now | Ground |
|---|---|---|---|
| lives 2.4 | Kelvin spoke of "the ratio 1·65" | "exactly 1·66" and "rigorously the ratio 1·66" | *Nature* 51, p. 356, compared with the page image |
| lives 2.1 | Ramsay suggested the ammonia method before 20 Nov 1892 | before 24 Sept 1892; the row now stands before the letter of 20 Nov | the letter in *Nature* with that date names Ramsay |
| lives 2.5 and time line | the paper of 1911 on the emanation "not opened" | read by the companions task | REPORT 36.3, Part 50 |
| lives L32-V15 | the loan of the alternator, type R only | the argon paper states it also, type D | Phil. Trans. A 186, p. 215, compared with the page image |
| lives L32-V01 | density 19·075, no remark | the paper prints 19·086; difference not explained | Strutt p. 203; paper p. 206 |
| companions: summary (helium), new flag 14 and four items (krypton) | "monatomic" as a finding | the ratio is measured; one atom is an inference with a premise on rotation | argon paper, p. 235 |
| companions, flag 13 | stood under the page map | moved into the list of flags | order only |
| nitrogen, section 10 | the Royal Institution lecture, pp. 526 to 538, not read | same text; pp. 163 and 164 of the reprint in *Nature* 52 were read by the argon task | REPORT 36.2 |
| argon, inputs and open list | "The companions task owns" the paper on argon and helium (Proc. R. Soc. 1895, item rspl_1895_0077) | no task opened it: a gap, not a missing source | the scan folders and the two reports |

**Points compared, no change in the reports.**
- The ratio. The argon report already has measured and theoretical values apart. "Practically 1·66 : 1" is a printed sentence (p. 231), so the book can quote it as the conclusion of the paper.
- The mean 1·643 is of 1·644, 1·641, 1·629 and 1·659 (p. 239, compared with the image). The value 1·61 of the wide tube is not in it. 1·645 is the mean in the Abstract (p. 286).
- One atom, the weight 40, metargon and the origin of the ammonia method agree in the reports.
- Three statements of Ramsay in 1895 on the table do not agree with one another. They are statements of the time, not errors of the reports (§32.6).

**Four comparisons with the page image (2026-12-22).**

| Kind | Item | Page | Result |
|---|---|---|---|
| number | electrified nitrogen 2·31163, 2·30956, 2·30074, 2·30054; "about 11 mg., or about 1/200 part" | Proc. R. Soc. 55, p. 344 | agrees |
| quotation | Kelvin: "rigorously the ratio 1·66" | *Nature* 51, p. 356 | agrees with the argon report; the lives report had 1·65, corrected |
| date | letter of 7 August 1894; Oxford, 13 August | Strutt 1924, p. 205 | agrees |
| tie | "I think that joint publication would be the best course, and I am much obliged to you for suggesting it" | Strutt 1924, p. 205 | agrees |

**Older text that was not changed.** The briefs in PART 36, the step 5 rows of B:Rayleigh and B:Ramsay, and the original lines of the Chapter 32 entry in CHAPTER-LIST.md. The introduction of PART 36 and the dated notes in the entry give the corrections.
