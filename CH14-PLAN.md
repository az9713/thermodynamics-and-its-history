# Chapter 14, "Regnault: the numbers for steam" (1840 to 1878): plan from step 6

Status: written 2026-12-12, seventeenth session, by the S6c agent for the main agent. **It is a plan, not book text.** The user has not reviewed it.

Sources of this plan: the summaries, flags, tables, ledger rows, episode proposals, tie events, timeline and not-found lists of the four step 6 reports (`EVIDENCE.md` Part 19 from line 50149: REPORT 19.1 steam heading 50153, text from 50155; 19.2 air heading 50939, text from 50941; 19.3 gases heading 51964, text from 51966; 19.4 lives heading 52590, text from 52592; the briefs of the agents from 53086; the file ends at 53552). The reports are in `.ignore/step6/ch14/` (`ch14-steam.md`, `ch14-air.md`, `ch14-gases.md`, `ch14-lives.md`). All four start with `STATUS: COMPLETE`. The copy script is `code/ch14/ch14_copy_step6.py`; it asserts the dates, weekdays and the arithmetic of the prints that this plan uses (it prints PASS). **To find a line of a report in `EVIDENCE.md`: add 50154 (steam), 50940 (air), 51965 (gases) or 52591 (lives) to the line of the report file.** The reports have CRLF line ends; the copy in `EVIDENCE.md` has LF.

**The four reports have different shapes.** Steam: summary and flags F1 to F15; PART 1 (Introduction pp. 3 to 13 and the contents list pp. 749 to 768, rows S14-1 to 6), PART 2 (memoir 9, pp. 635 to 698: history, Watt's table of 1781 recomputed, apparatus, corrections, Table I), PART 3 (Tables II to IV, the laws of Watt and Southern, the formula), PART 4 (memoir 10: the specific heat of water), PART 5 (memoir 8: the history, the formulas, the table from -32 to 230 degrees), PART 6 (first printings, the order of the Minister, tome 2, source 7 not reached), PART 7 (tables 7.1 to 7.3, page map 7.4, episodes 7.5, not found 7.6, tools 7.7); 26 rows `### L-S14-n`, in each part. Air: summary; PART 1 and 1c (memoir 1: five series, adoption, other gases, conclusions), PART 3 (the litre of air), PART 2 (densities), PART 4 (thermometers), PART 5 (mercury), PART 6 (the Annales 1842 not reached; the Comptes rendus; Magnus and Rudberg; the priority verdict 6.7; earlier values 6.8; reuse 6.9), PART 7 (names, words, plates, dates, symbols, models, page map, inputs, chains 7.9, episodes 7.10), PART 8 (not found, tools, flags A1 to A28); 33 rows `### L-A14-n`. Gases: summary and flags; PART 1 (the Introduction of 1862), PART 2 (memoir 11), PART 3 (memoir 6, Mariotte's law; memoir 7 in OCR), PART 4 (the note of 18 Apr. 1853; tome 3 of 1870; source 6 not reached; source 7 not found; source 8 the table of c_p of air), PART 5 (rows), PART 6 (episodes, not found, not done); 26 rows `### L-G14-n`. Lives: summary; PART 2 (Regnault, R1 to R44, tests of the usual outline, four marks), PART 3 (Magnus M1 to M11; Gay-Lussac G1 to G6; Izarn, Legrand; Henri Regnault H1 to H7; other persons), PART 4 (timeline), PART 5 (ties T1 to T14 and "no tie found"), PART 6 (25 rows `### L-V14-n`), PART 7 (images), 8 (stories), 9 (not found), 10 (tools).

**Checked by the S6c agent on the page image (6 items; all agree with the reports; the full text is mark 1 of the ledger).** Scratch folder `~/AppData/Local/Temp/claude/s/ch14/s6c/`.
- **A number.** Tome XXI p. 73 (BHL `mmoiresdelacad21memo`, leaf 107 = page + 34): the five means of 1 + 100 alpha: 1,36623; 1,36633; 1,36679; 1,36650; 1,36706; "J'admettrai ... le nombre 0,003665" (series 1 to 4, constant volume) and "Le nombre 0,003670 donné par la cinquième série" (free expansion); Babinet's footnote 0,366666 = 11/30. 1/0,003665 = 272,851 and 1/0,003670 = 272,480 (asserted).
- **A number and a formula.** p. 726 (leaf 764 = page + 38): total heat of saturated steam 610 at 10 degrees, 625 at 63, 637 at 100, 666 at 195 degrees; "A = 606,5, B = 0,305; ... lambda = 606,5 + 0,305.T". 606,5 + 0,305 x 100 = 637,0; x 195 = 665,975 (asserted).
- **A quote.** p. 24 (leaf 58): the footnote with the three dates: Magnus at the Berlin Academy 25 Nov. 1841; Regnault at the Académie des sciences 13 Dec. 1841; "j'avais communiqué verbalement quelques résultats ... dans la séance du 12 avril 1841 (tome XII, page 661)"; Magnus in the Annales "troisième série, tome VI, page 330".
- **A date.** p. 635 (leaf 673): "Les huitième, neuvième et dixième mémoires ont été lus à l'Académie des sciences, dans sa séance du 15 décembre 1845" (Monday).
- **A tie quote (use of work).** Comptes rendus t. XVIII, 1844, p. 538 (IA `comptesrendusheb18acad`, leaf 552), Mon. 1 Apr. 1844: "j'ai reçu ces jours derniers un Mémoire imprimé de M. Magnus, de Berlin, qui renferme des recherches analogues ... Cette circonstance me détermine à faire connaître aujourd'hui la première partie de mes expériences". The page also promises the complete memoir "très-prochainement dans les Annales de Chimie et de Physique" and says the Minister granted "un crédit spécial" (new; see section 7).
- **A tie quote (thanks).** Tome XXI p. 13 (leaf 47): "ma reconnaissance à mon ami M. Izarn, pour le zèle et l'abnégation complète avec lesquels il m'a aidé ..."; new: the next sentence says that with his "active coopération" the work was finished "en beaucoup moins de temps".

**Modern values.** None is computed in this step beyond the arithmetic of the prints. Each modern value of the chapter (273.15 K, the boiling point at 760 mm, the heat capacity of water, the speed of sound) must come from one cited table, as in chapter 13 (`code/ch13/ch13_modern_values.py`; NIST SP 811 B.8 and B.9). Ledger mark 13.

Files that belong to this plan: `LEDGER.md` (chapter 14 from line 16813: marks of the S6c agent 16817; L-S14-1 to 26 steam from 16836; L-A14-1 to 33 air from 17098; L-G14-1 to 26 gases from 17428; L-V14-1 to 25 lives from 17690; tie events 17808; timeline 17870; usual stories 17921; lives not found 17938; then the tables of the reports from 17953 to the end at 18526: steam numbers, laws tested, symbols, page map, Watt's table, the formula, comparison with the older numbers, the history and the Roche passage, first printings, not found; air summary and coefficient table, the priority verdict (6.1 to 6.7), earlier values, names, words, plates, dates, symbols, models, page map, inputs, chains, episodes, not found, flags; gases summary, memoir 6, memoir 11, the note of 1853, tome 3, sources 6 to 8, episodes). Cite a row as `14:L-S14-1`, `14:L-A14-1`, `14:L-G14-1`, `14:L-V14-1`. `LIVES.md` (chapter 14 persons from line 3460: marks 3462; Regnault 3469 to 3590 (2.0 to 2.4); Magnus, Gay-Lussac, Izarn and Legrand, Henri Regnault, other persons 3578 to 3643; images 3644; end 3681). `code/ch14/step6-checks/` (air: `error_check.py`, `memoir2_check.py` to `memoir5_check.py`, `series1_check.py` to `series45_check.py`, `source345_check.py`, `rudberg_check.py`, `pressure_check.py`, `weekdays.py`; steam: `watt_check.py`, `table1_check.py`, `table23_check.py`, `table4_check.py`, `formula_check.py`, `memoir10_check.py`, `formula8_check.py`, `compare_check.py`, `intro_check.py`; gases: `mem6_check.py`, `resume_check.py`, `tome3_check.py`, `cpair_check.py`, `weekdays.py`; lives: `dates.py`; each prints PASS on the last line; the data modules and the download and crop helpers print nothing).

## 1. What step 6 changes in the chapter entry

The entry is in `CHAPTER-LIST.md`, "Chapter 14. Regnault: the numbers for steam". The same lines carry a "Corrected by step 6" note for each changed item.

| Item | `CHAPTER-LIST.md` or the brief said | Step 6 found (label of the agent) |
|---|---|---|
| years | 1840; 1842, 1845, 1847, 1853, 1862, 1870 | Keep 1840 (election **Mon. 6 July 1840**, 45 of 50 votes; the chair of Gay-Lussac, decision **Fri. 11 Dec. 1840**; OCR). 1841: **Mon. 12 Apr.** (announcement, no number), **Thu. 25 Nov.** (Magnus, Berlin), **Mon. 13 Dec.** (the note, "environ 0,3665"). 1842: the first printing in the Annales (**not reached**; Klassiker 44 stands in). 1843: the Commission, April; the order has no day. 1844: **Mon. 1 Apr.** (the first steam results, because Magnus's memoir arrived). 1845: Thomson in the laboratory (about 3 Mar. to about 7 May); **Mon. 15 Dec.** (memoirs 8, 9, 10; image). 1847: the volume (tome XXI, 767 pages; the reading was in 1845). 1853: **Mon. 18 Apr.** (the Introduction of tome 2 was first read; image). 1856: **Mon. 1 Sept.** (Biot presents the printed memoir; the accident of Aug. 1856). 1862 (tome 2), 1870 (tome 3). Add 1871 (Henri killed **Thu. 19 Jan.**) and 1878 (death **Sat. 19 Jan.**; funeral **Tue. 22 Jan.**; 2557 days after the son). 1881 (Dumas's Éloge, Mon. 14 Mar.). Of the entry's years, **1842 as the year of the Minister's order is not supported** (April 1843 for the Commission; the order has no day). |
| question | How exact are the gas laws and the steam tables that the engine calculations use? | Keep. Regnault's own purpose is "le calcul théorique des machines à vapeur" (p. 13, image); his test of exactness is stated in numbers: the table agrees with the three formulas to 0,03 mm at worst (S14-23); Mariotte's law fails for air by 0.68 per cent at 7,95 times the starting pressure (memoir 6, p. 420, image). |
| persons | core: Regnault. supporting: Gay-Lussac, Magnus. brief: Izarn. | Keep. Whole-life sheets in `LIVES.md` from line 3469: Regnault (R1 to R44), Magnus (M1 to M11), Henri Regnault (H1 to H7), Gay-Lussac (new rows G1 to G6). Named or ties only: Thomson, Rudberg, Dalton, Gilbert, Biot, Babinet, Pambour, Roche, August, de Wrede, Holtzmann, Dulong, Arago, Legrand, Descos, Dumas, Daubrée, Debray, Jamin, Laboulaye, Ebelmen, Pfaundler, Soret, Clausius, Rankine, Joule, Mayer, Carnot, Clapeyron, Delaroche and Bérard, Verdet. Mendeleev: no tie (ledger mark 7). |
| fields | physicist of heat, engine builder; cross-over: the measurements were ordered by the Minister of Public Works for the calculation of steam engines (title of the Relation des expériences) | Keep, with a correction: the title says "par ordre de Monsieur le ministre des travaux publics, et sur la proposition de la Commission centrale des machines à vapeur" (tome 1) or "sur la demande" (the Comptes rendus 1845 and tome 3): flag F14. The funds came from the Minister "sur la proposition de M. Legrand, sous-secrétaire d'État" (p. 4 to 5, image; S14-2). The order itself: no day found. Regnault is a member of the Commission from April 1843 (Daubrée, type R). |
| main result (1) | The coefficient of expansion of air, 0.003665 [measured finding] | Confirmed with conditions. **Two numbers**: 0,003665 (series 4, constant volume, the change of elastic force; Mariotte's law used) and 0,003670 (series 5, free expansion); five series, means 1,36623 to 1,36706 (image, p. 73). The tests: Rudberg's 0,3646 is 0.52 per cent below; Magnus gets 0,366508 (OCR); Gay-Lussac's 0,375 is 2.32 per cent above (A14-2, A14-6). Priority between Regnault and Magnus: not decided for the first number in print (ledger mark 4). |
| main result (2) | The pressure and the latent heat of steam, with the formula 606.5 + 0.305 T [measured finding; regularity with no derivation] | **Changed in wording.** lambda = 606,5 + 0,305 T is the **total heat** of 1 kg of saturated steam from water at 0 degrees (p. 726, image), fitted to two points (100 and 195 degrees) and called provisional; the latent heat at 100 degrees is **536,5** (= 637,0 - 100,5; p. 728 and memoir 10). The pressure table runs from -32 to 230 degrees and is the memoir 8 (formulas (E), (D), (H); 760,000 mm at 100 degrees; 20926,40 mm = 27,535 atm at 230 degrees; Regnault's run reached 28 atm). Watt's law and Southern's law both fail (+29 units and -66 units from 100 to 195 degrees). Memoir 10: Q(100) = 100,5 and Q(200) = 203,2 (c = 1,0130 at 100 and 1,0440 at 200 degrees). |
| main result (3) | The deviations from Boyle's law and the specific heats of gases (1853, 1862) [measured finding] | Confirmed with a correction of the pair of dates. Mariotte's law: **memoir 6 of tome 1 (1847)**: air, nitrogen and carbon dioxide are compressed more than the law gives (starting at 1 m of mercury: air -0.68 per cent at 7,95 m and -1.40 per cent at 19,72 m; nitrogen -0.45 and -0.88 per cent at 7,96 and 15,86 m; CO2 -0.85 per cent at 1,98 m and -12.96 per cent at 13,93 m), hydrogen the other way (+0.42 per cent at 8,03 m and +1.01 per cent at 16,16 m). Table in the gases report; the rows of p. 421 and p. 427 are OCR. The specific heat of air: **0,2377, 0,2379, 0,2376 in 1853** (Comptes rendus, image p. 685), **0,2375 in 1862** (p. 107; 0,23771, 0,23741, 0,23751 for the three intervals); 0,2377 again in 1870. Delaroche and Bérard's 0,2669 is 12.38 per cent above 0,2375. 1862 prints no k of its own; **tome 3 (1870) prints m = 1,3945 and E = 436 km 08** from the speed of sound. |
| main authors | Regnault | Keep. Magnus (the same question, 1841); Izarn and Descos (helpers; thanks printed); Rudberg (the starting point). |
| inputs, parallels, tests | the comparison of thermometers; the specific heat of water; the density of mercury | Keep, with page numbers: the air thermometer and the mercury thermometers (memoir 4, p. 239: crystal at 300 degrees = 294,61 air degrees; Dulong and Petit p. 192: 292,70 with 0,00375); the mercury dilatation (memoir 5, p. 328: delta 100 = 0,018153 = 1/5509); the litre of air 1,293187 g (memoir 3: 0,49 per cent below Biot and Arago's 1,299541); the density of mercury 13,59593 (13,59599, 13,59578, 13,59602 for three samples); the specific heat of water (memoir 10). Add: the comparison of Regnault's table with Dalton's, Watt's, Dulong and Arago's (steam 5.7: Dulong and Arago differ 3,2 or 3,9 per cent at their point no. 30), and Regnault's tests at altitude (Mont Pilat, Pyrenees by Izarn, Mont Blanc). |
| results | C:Regnault:R1-R14 | R1 to R5 are the air report (memoirs 1 to 5; chains 7.9); R6 and R7 the gases report (memoirs 6 and 7: memoir 7 OCR only); R8, R9, R10 the steam report; R11 (memoir 11) and R14 (tome 3) the gases report; **R12 and R13 (tome 2: the elastic forces of other vapours and their latent heats) are surveyed by the contents list only** (steam 6.3). |
| depends on | 1, 9, 11, 12 | Keep; **add 4** (Watt's table of 1781 and Southern's law, which memoir 9 recomputes) **and 13** (Regnault names Carnot and Clapeyron in 1853 and 1862 and Clapeyron in memoir 8; chapter 13's table of four vapours is the join). Chapter 1: memoir 6 restates Boyle's and Mariotte's statements. Chapter 9: Dalton's table and Gay-Lussac's 0,375. Chapter 11: 0,2669, k = 1,3748. Chapter 12: Dulong and Petit's thermometer table, the table of Arago and Dulong to 24 atmospheres (1830), k = 1,421. |
| visitor tie | Thomson works in Regnault's laboratory in Paris, 1845 (map, type H) | **Kept as a tie with a limit.** Thomson's letters (Thompson vol. 1 pp. 124 and 128; first printing 1910; chapter 17 event E1, compared with the image then): "On Monday Biot introduced me to Regnault" (Mon. 3 Mar. 1845), work with him from 15 Mar. to about 7 May ("has of late employed me in working, along with him, some of the formulas"). Regnault's side in his own words: **none** (the 1847 thanks, p. 13, do not name Thomson); in 1862 he names "MM. Joule, Thomson et Rankine" with no work; Dumas 1881 names Thomson among the foreign professors (type R). Second tie: June to Aug. 1851 Thomson visits and "writes out for Regnault an account of the dynamical theory of heat" (E18; the account not found). Ledger mark 6. |
| gives | the data for chapters 16, 17, 18 and 20 | Keep. Chapter 15: 1853 names Mayer and Joule; 1870 gives E = 436 km 08 (one line). Chapter 16: Thomson 1848 to 1851 uses the tables. Chapter 17: Clausius uses 0,003665 and a = 273 (p. 377), Regnault's total heat (p. 510); Rankine 1/0,00364166 (274,60; 0.64 per cent above 272,851) (`CH17-PLAN.md` line 38). Chapter 18: the passage of 1870 on Joule and Thomson's porous plug (no reply found). Chapter 20: the densities. Chapter 21: Regnault 1840 to 1841 and the law of Dulong and Petit (not reached). Chapter 25: Mendeleev (date only). |
| sources | IMG (tome 21, pp. 73 and 726). OCR for the tables. NO: the first prints of 1842 and 1853. | IMG now: tome XXI pp. 3, 5, 6 and 13; the tables of pp. 624 to 626, 694 to 697, 702 to 707, 710, 711, 726 to 728, 742 to 745, 748, 598, 635, 638; memoir 1 pp. 16, 24, 69, 73, 84, 100, 109, 115 to 117; memoir 3 pp. 153 to 162; memoir 4 pp. 192, 208, 209, 237, 239; memoir 5 pp. 272, 273, 301, 327, 328; memoir 6 pp. 329, 418, 420, 423, 425 and four others; tome XXVI Introduction pp. iii to x, pp. 100, 101, 105 to 108, 298, 303, 311, 313; **the first printing of 1853 now on the image** (Comptes rendus t. XXXVI pp. 679, 683, 685, 689); tome 3 pp. 574, 678, 679 (Google scan); the Comptes rendus of 1844 p. 538 and 1878 pp. 133, 134, 138 to 142; Dumas's Éloge pp. lvij and lxxj. OCR for the rest. **NO: the Annales of 1842 to 1845 (first printings of memoirs 1, 8, 9, 10); Regnault 1840 to 1841; the plates; Poggendorff's Annalen as image; the Annales t. VI of Magnus.** |

## 2. Results from earlier chapters that chapter 14 uses

Chapters 1 to 13 are integrated. The plan cites row ids, not raw reports. I read none of these earlier rows again on the page image; the chapter rows give the check status of each.

| Result | Chapter and row | Use in chapter 14 |
|---|---|---|
| Watt's experiments on steam and the law "total heat is constant"; Southern's law "latent heat is constant" | chapter 4: `4:L-S4-3`, `4:L-S4-4`, `4:L-S4-5`, `4:L-S4-17` | Memoir 9 recomputes Watt's table of 1781 (steam 2.4: the sums 1159,5 and 626,5 against the recomputed 1160,2) and tests both laws at 100 and 195 degrees (S14-11). |
| Gay-Lussac's memoir of 31 Jan. 1802 and the coefficient 0,375 | chapter 9: `9:L-E9-3` (the coefficient itself is in `ch09-essays.md`; not read again) | The starting number of memoir 1 (p. 15 to 16, image; A14-1, A14-2). Regnault names it; the memoir of 1802 was not opened in this step (air 7.8). |
| Dalton's table of vapour pressure and his coefficient 0,392 | chapter 9 | Compared with Regnault's 760,000 mm at 100 degrees (+2,0 mm, 0.26 per cent; steam 5.7); Dalton's 0,392 against 0,39125 and 0,3912 (ledger mark 10). |
| Delaroche and Bérard's c_p of air 0,2669 | chapter 11: `11:L-H11-14`, `11:L-H11-15` | Regnault 1853: "notablement plus faible" (G14-20). 0,2669 is 12.38 per cent above 0,2375 (asserted). |
| Gay-Lussac and Welter's 1,3748; Clément and Desormes's absolute zero 267.5 and 266.66 | chapter 11: `11:L-S11-26`, `11:L-S11-19` | Tome 3 prints m = 1,3945 (1870); 1,3945 - 1,3748 = 0,0197; the 1,421 of chapter 12 is 0,0265 above (asserted). |
| Dulong and Petit's table of mercury against air; their 0,00375; the dilatation of mercury | chapter 12: `12:L-C12-6` | Memoir 4 p. 192: mercury 300 against air 292,70 (7,30); with 0,003665 it would be 299,48 (air report 4.4). Memoir 5 p. 272 to 273 corrects 1/5550 to 1/5677, 1/5550, 1/5423 (air 7.10, episode 3). |
| Arago and Dulong's table of pressure of steam to 24 atmospheres (1830) | chapter 12 (the same commission of 1823) | Regnault's table against their point no. 30 (23,934 atm at 224,15 degrees): 3,24 or 3,94 per cent depending on the scale (S14-26; flag F13). |
| Carnot's 1824 book (fraction 1/20: 195 against 3920 units); Carnot's 0,267 and the 1,3748 | chapter 13: `13:L-T13-15` | Regnault 1853 p. 679: "pas le 1/20" for the best engine (G14-21): the same fraction for a different quantity. No document links the two uses (ledger mark 9). |
| Clapeyron 1834: p v = R (267 + t); the table of four vapours p. 183; Clapeyron's use of Arago and Dulong to 224 degrees | chapter 13: `13:L-K13-9`, `13:L-K13-13`, `13:L-K13-14` | 267 against Regnault's 272,851: -2.14 per cent (asserted; air 6.9). Regnault 1847 p. 585 names Clapeyron (S14-21); 1853 and 1862 name Clapeyron as the one who "a développé, par le calcul, l'hypothèse de Carnot" (G14-2). The table of four vapours is **not** compared with Regnault's table in any of the four reports (section 8). |
| The notices on Regnault in the Notice of H. Carnot, 1878 p. 79; Laboulaye, Mon. 19 Apr. 1858 | chapter 13: `13:L-V13-16`, `LEDGER.md` section 13.8 | Judgements and a use of work in print; no tie (ledger mark 9). |

Rows of **later** chapters that read chapter 14: chapter 15 (Mayer and Joule; E from the sound speed, G14-22), chapter 16 (Thomson's use of the tables), chapter 17 (Clausius and Rankine: `CH17-PLAN.md` lines 38 and 43; the ledger of chapter 17, event E1 and E18 for Thomson in Paris), chapter 18 (Regnault's note on the porous plug, G14-25 and G14-26), chapter 20 (densities), chapter 21 (Regnault 1840 to 1841), chapter 25 (Mendeleev).

## 3. Episodes

The chapter has eleven episodes. They are ideas for the book, not drafts. The main agent decides the order and the cuts. The order is by the date of the work, not by the volume.

**Join with chapter 13 (rule for the first episode).** Chapter 13 ends (section 13.9, last paragraph) with four statements: chapter 14 starts at 1840, 38 years before Carnot's letter of 1878; the record shows no personal tie between Regnault and Carnot or Clapeyron; two printed places set Regnault's work against theirs (H. Carnot's Notice of 1878, p. 79, and Laboulaye's note of Mon. 19 Apr. 1858); the pointer is the table of four vapours of Clapeyron on p. 183. **Episode 1 starts there**: it names the same two printed places, adds Regnault's own two judgements (Introduction of 1862, p. iv, and the Comptes rendus of Mon. 18 Apr. 1853, pp. 677 to 678; ledger mark 9), and goes back to Mon. 6 July 1840. The first sentence of the chapter must not repeat the last sentence of chapter 13; it states the first date.

| No. | Title (proposal) | Years | What it shows | Rows and parts | Label and type |
|---|---|---|---|---|---|
| 1 | "From the printed judgements of 1878 back to 1840" | 1810 to 1841 | Join with chapter 13; Regnault's election (Mon. 6 July 1840, 45 of 50 votes), the chair of Gay-Lussac (Fri. 11 Dec. 1840), the question of 1802 (0,375) and Rudberg's 0,3646. The life rows are recollections; the page says so for each one (orphan, Giessen, shop clerk: V14-1, type R). | V14-1 to 5, V14-16; A14-1, A14-2, A14-26; lives PART 2 | OCR (minutes of 1840), IMG (1847 p. 15 to 16); D and R |
| 2 | "Twelve April, twenty-fifth November, thirteenth December, 1841" | 1841 to 1847 | Five series of air; the two numbers 0,003665 and 0,003670; Babinet's 11/30; the three dates (227, 18 and 245 days); the verdict "direction supported, no number; the first number in print undecided". The reader checks 1/0,003665 = 272,851. | A14-3 to 10, A14-26 to 33; V14-17; air 6.1 to 6.7, 7.9 (1) | IMG p. 24 and p. 73; OCR for Magnus; D |
| 3 | "The litre of air, the mercury and the thermometers at 300 degrees" | 1842 to 1847 | 1,293187 g (0,49 per cent below Biot and Arago); the density of mercury; crystal 300 = 294,61 air degrees against Dulong and Petit's 292,70; the mercury dilatation delta 100 = 0,018153. The instrument is calibrated before the steam is measured. | A14-11 to 25; air 7.9 (2 to 4) | IMG for pp. 153 to 162, 192, 239, 328; D |
| 4 | "The Minister, the commission and the large apparatus" | 1843 to 1844 | The Commission (April 1843), Legrand and the funds, the 70 litre boiler, 28 atmospheres, the broken 25 mm bolt; the Comptes rendus of Mon. 1 Apr. 1844 (Magnus's printed memoir; "crédit spécial"); Izarn in the Pyrenees (22 July to 16 Aug. 1844). The order has no day. | S14-1, 2, 22 to 26; V14-6, 7, 18, 20, 21; lives T5, T11, T12 | IMG (p. 4 to 5, p. 13, C. R. p. 538); D and R |
| 5 | "Thomson in the laboratory, 1845" | 1845 | Introduced by Biot (3 Mar., computed from "On Monday" in a letter of Wed. 5 Mar.), working from 15 Mar. to about 7 May. Regnault's own side is silent in 1847; the tie rests on Thomson's letters. | V14-15, V14-16; lives T1, T2, T3; `CH17-PLAN.md` event E1 | D (letters, 1910 print), R (Dumas 1881) |
| 6 | "A Monday in December 1845" | 1845 | Memoirs 8, 9, 10 read Mon. 15 Dec. 1845. Watt's table recomputed; Watt's law (+29 units, 4.6 per cent) and Southern's law (-66 units) tested; lambda = 606,5 + 0,305 T from two points; the latent heat 536,5; the specific heat of water Q(100) = 100,5. | S14-3 to 19; steam 2.4, 3.5, 7.1, 7.2 | IMG for pp. 635, 638, 726 to 728, 742 to 745; D |
| 7 | "Eight authors, one formula" | 1847 | The pressure table from -32 to 230 degrees; the Roche formula; Regnault could not get Roche's memoir; Clapeyron, August, de Wrede and Holtzmann reached the same form by analysis; Regnault keeps it as interpolation. Clapeyron's 267 against 272,851. The join back to chapter 13. | S14-20 to 23; air 6.9; steam 5.2, 5.3 | IMG p. 585, 598; D |
| 8 | "Mariotte's law fails: memoir 6" | 1847 | Air, nitrogen and carbon dioxide compress more than the law; hydrogen less. The table of deviations; one true print error in the nitrogen table (16,942920 against 16,84292, G14-16). Memoir 7 is OCR only and stays out of any finding. | G14-15 to 17; gases memoir 6 | IMG (memoir 6 pp. 329, 418 to 425); D |
| 9 | "Monday 18 April 1853, and the Introduction of 1862" | 1853 to 1862 | Names Joule, Thomson, Rankine, Mayer, Clausius (G14-3, 18); the heat of steam 653, 637 and 619; the fraction 1/20 and 16 and 34 units; the three prints of c_p of air (0,2377, 0,2375, 0,2377); Delaroche and Bérard's 0,2669; the accident of Aug. 1856 and Biot's copy (Mon. 1 Sept. 1856). | G14-1 to 14, 19 to 21; lives T14 | IMG (1862 pp. iii to x, 100 to 108; C. R. 1853 pp. 679 to 689); D |
| 10 | "1870: the speed of sound and the equivalent" | 1870 | m = 1,3945 and E = 436 km 08 from the speed of sound; the check E = H alpha / (M c (1 - 1/m)) in this chapter's code; the note on Joule and Thomson, with no reply found. | G14-22 to 26; gases tome 3, source 7 | IMG (tome 3 pp. 574, 678, 679); D |
| 11 | "Buzenval and the 19th of January" | 1856 to 1881 | Henri killed Thu. 19 Jan. 1871; Regnault dies Sat. 19 Jan. 1878, 2557 days later; the stroke; the funeral Tue. 22 Jan.; Dumas, Mon. 14 Mar. 1881. The usual stories, each with its verdict. | V14-9 to 14, 23 to 25; lives PART 8 | IMG, OCR; R |

**Possible cuts** (main agent): merge 3 into 2 (the instruments), 5 into 6, and 11 into 9. The chapter then has eight episodes. **Possible additions:** none (tome 2 results R12 and R13 are surveyed by contents only).

## 4. Ties, and decisions that belong to the main agent

### 4.1 Ties found (class by the S6c rule; the whole text is in the lives report, part 5, at `LEDGER.md` line 17808)

| Id | Persons and act | Class | Status |
|---|---|---|---|
| T1 | Thomson works in Regnault's laboratory, 3 Mar. (computed) and 15 Mar. to about 7 May 1845 | tie | Thomson's letters (D, IMG in chapter 17); no word of Regnault |
| T2 | Dumas 1881 names Thomson among the foreign professors | judgement in print | R, IMG for the first lines |
| T3 | Thomson visits Regnault June to Aug. 1851; writes an account of the dynamical theory | tie | Thompson 1910 p. 226 (IMG, earlier session); the account not found |
| T4 | Regnault and Magnus on the expansion of gases, 1841 | judgements in print in both directions; **no tie, no dispute** | D; IMG p. 24; OCR for the German |
| T5 | Mon. 1 Apr. 1844: Regnault publishes early because Magnus's memoir arrived | use of work; not a tie | D; IMG p. 538 (compared by the S6c agent, mark 1e) |
| T6 | Regnault and Magnus: none | no tie found | searched in four sources (ledger) |
| T7 | Regnault répétiteur in Gay-Lussac's chair, 1836 | tie (employment) | R (Dumas 1881, OCR; Lapparent 1896, SEC); no document of the time |
| T8 | Succession to the chair, 1840 | tie of office; **no personal tie** | D, OCR; the sitting dates not read |
| T9 | Gay-Lussac, Pouillet, Regnault commissioners for Despretz, 1840 | tie (joint commission) | D, OCR |
| T10 | Gay-Lussac's work in Regnault's text | use of work; one direction | IMG |
| T11 | Izarn helps Regnault, 1844 to 1862 | tie (work together) | IMG for p. 13 (mark 1f); OCR for the rest |
| T12 | The Minister and Legrand order and fund the work, 1843 | tie (order of an authority) | no document of the order; April 1843 (Daubrée, R) |
| T13 | Mendeleev "studied under Regnault" | **no tie found** in a document of the time | secondary texts only |
| T14 | Biot presents Regnault's memoir, Mon. 1 Sept. 1856; Biot photographed by Regnault 1851 | tie | IMG (1862 p. x) |

### 4.2 Decisions for the main agent (each has the reason; the S6c agent marks the default in bold)

D1. **The wording "total heat" for lambda.** Default: **yes** (ledger mark 2). Reason: the print says "chaleur totale" on p. 726. The entry's "latent heat" wording is wrong for lambda and right only for 536,5.
D2. **Two coefficients, never one "Regnault coefficient".** Default: **yes** (mark 3).
D3. **Priority with Magnus.** Default: **the verdict of air 6.7 (direction supported, number undecided)** (mark 4). The chapter may add the 227, 18 and 245 days as a table, each interval asserted by script.
D4. **Year of the Minister's order.** Default: **write "April 1843 for the Commission; the order has no day"**; do not write 1842 (mark 5).
D5. **Thomson.** Default: **tie by Thomson's letters, with the limit** (mark 6).
D6. **Mendeleev.** Default: **no tie**; one line in the chapter or none (mark 7).
D7. **Images.** Default: **the nine portraits of the lives report (I1 to I9) after the W1b licence read**; no plate, institution, home or title page is available (mark 12). The BHL scans (CC BY-NC) stay text-only. If the main agent wants the apparatus plate of tome 1, the Atlas of HathiTrust 011616910 must be opened first (not done).
D8. **Memoir 7 (OCR only) and the tables in OCR.** Default: **give no finding from OCR-only numbers**; the chapter states the label OCR where a number is printed from OCR.
D9. **Section order.** Default: **by date of the work** (section 3). The alternative (by volume: tome 1, 2, 3) puts the 1841 note after the 1847 text; it was rejected because the reader meets the 12 April 1841 date after the 1847 footnote that cites it.
D10. **Modern values** (273.15 K; the boiling point at 760 mm; the speed of sound; kilocalorie): one table, as in chapter 13 (mark 13). **Not computed in step 6.**
D11. **Clausius and Rankine.** Default: **the chapter states only what the ledger of chapter 17 has**: Clausius 1850 p. 377 prints 0,003665 for "Regnault und Magnus" and a = 273; Rankine uses 1/0,00364166. The steam report did not open Clausius; the use of Regnault's steam table by Clausius is a line of `CH17-PLAN.md`, not a page image here.
D12. **The fraction 1/20.** Default: **state both uses, say they are different quantities, and say no document links them** (mark 9).
D13. **Tome 2 results R12 and R13** (other vapours): **survey only**; the chapter cites the contents list and says no number was checked.

## 5. Proofs and checks to add (W stage; each with the premises)

1. **The air coefficient from pressure at constant volume.** Premises: Mariotte's law at the filling pressure; the glass reservoir expands by the table of memoir 4. From p/p0 = 1 + alpha t, the mean 1,3665 of series 4 gives alpha = 0,003665. Show the effect of the five series (1,36623 to 1,36706; spread 0,00083) and of the choice of series 4 (the mean of five is 1,366582; of the first four, 1,3664625; script `series45_check.py`). The adopted number is **not** derived from the five means by the page; say so.
2. **Free expansion against constant volume.** Series 5 gives 0,003670; the difference 0,000005 is 0.14 per cent. State the two operations (pressure change at constant volume; volume change at constant pressure) in one definition each; the page gives the sentence of choice (p. 73, image).
3. **The thermometer comparison.** Define t_air and t_mercury; show crystal 300 = 294,61 (p. 239), and the 7,30 of Dulong and Petit with 0,00375; with 0,003665 the same data give 299,48. Premise: the mercury table of memoir 5.
4. **Watt's and Southern's laws as formulas.** Watt: lambda = A (total heat constant). Southern: lambda - T = constant (latent heat constant; the printed form is "total minus T"). Test at 100 and 195 degrees: 637 and 666 (+29 units; 4.6 per cent of 637); Southern's law gives a change of -66 (S14-11). Derive A and B from the two points: B = (666 - 637)/95 = 0,3053; A = 637 - 100 B = 606,5 (printed to 606,5 and 0,305). Check at 10 degrees (610) and 63 degrees (625 in the text; 625,2 in the column; 625,715 computed: flag S14-14).
5. **The latent heat.** 536,5 = 637,0 - 100,5 (p. 726 and memoir 10). Premise: Q(T) of memoir 10, Q = T + 0,00002 T^2 + 0,0000003 T^3 (S14-16): check that Q(100) = 100,5 and Q(200) = 203,2 (the two fitted points).
6. **The mechanical equivalent from the sound speed (1870).** Premises: Laplace's relation c^2 = m P / rho (state it, do not derive); Mayer's relation J = R / (c_p - c_v) with c_v = c_p / m (the first law: the pointer is chapter 17; relation 13.365 of chapter 13 uses the same premise). The print (tome 3 p. 574, image, read by the gases agent) gives 330m6 = 279m955 sqrt(m), so m = 1,3945, and H = 10333 kg, M = 1,293187 kg, c = 0,2377, alpha = 0,00367, E = H alpha / (M c (1 - 1/m)) = 436 km 08. Recomputed: (330,6/279,955)^2 = 1,39453 and E = 436,087 (copy script, tolerance 0,02). With c = 0,2375 (the mean of 1862) E = 436,45: the 1870 print uses 0,2377, the 1862 mean is 0,2375, and the difference moves E by 0,37 (0.08 per cent). Regnault names the walls of the 1m10 tubes and the viscosity of air as causes why his value may differ from the theoretical one (p. 574).
7. **Mariotte's deviations.** Define r/m = P1 V1 / (P0 V0) (G14-15); show the table of memoir 6 (starting pressure 1 m of mercury): air -0.11 per cent at 2,00 m, -0.68 at 7,95 m, -1.22 at 15,80 m, -1.40 at 19,72 m; nitrogen -0.45 and -0.88 per cent at 7,96 and 15,86 m; carbon dioxide -0.85, -6.01 and -12.96 per cent at 1,98, 7,52 and 13,93 m; hydrogen +0.42 and +1.01 per cent at 8,03 and 16,16 m. The rows of pp. 421 and 427 are OCR; recompute each percentage from the printed ratios before it is printed.
8. **The table of steam against the formulas.** Show 760,000 mm at 100 degrees, 18746,07 mm at 224, 19097,04 at 225, 20926,40 at 230 (27,535 atm), and the agreement of formula (H) with each to 0,03 mm at worst (S14-23). Premise: the three formulas (E), (D), (H) as printed; constants of (K) and (L) not checked (section 8).
9. **The ratio of the Dulong and Arago point to Regnault's table** (3,24 or 3,94 per cent; flag F13): state both and the reason for the sign change.
10. **Clapeyron's 267 against 272,851** (-2.14 per cent) and the 1/267 = 0,003745: one line, premise 266,67 = 1/0,00375 (`13:L-K13-13`).
11. **The three dates of 1841.** Intervals 227, 18, 245 days (asserted). Weekdays of all dates by script: the copy script holds the 39 checks.
12. **The seven years to the day:** 2557 days from 19 Jan. 1871 to 19 Jan. 1878 (asserted); Jamin's "jusqu'à hier" differs and stays in the record.

## 6. First printings

"First printing" means the first place where the text or number was printed, as far as the record shows. The book date of tome 1 is 1847, but the work was read in 1841 to 1845. Each row says which copy the step 6 agents read.

| Work | First printing found | Copy read by the agents | Status |
|---|---|---|---|
| Announcement of 12 Apr. 1841 (direction, no number) | Comptes rendus t. XII, p. 661 (séance of Mon. 12 Apr. 1841) | OCR of `comptesrendusheb12acad`; the heading is cited in the footnote of 1847 p. 24 (image) | OCR; no page image of t. XII |
| Note of 13 Dec. 1841 (four series, "environ 0,3665") | Comptes rendus t. XIII, pp. 1077 to 1079; also Poggendorff's Annalen Bd. 55 (1842) with Magnus's paper | OCR (`comptesrendusheb13sean`; the date of the séance read from the heading; the OCR prints "43 DÉCEMBRE 4841") | **page image not read** (known gap) |
| Memoir 1 to 5 (air, densities, thermometers) | Annales de chimie et de physique, 3e série t. 4 pp. 5 to 67; t. 5 pp. 52 to 83 (1842) | **not reached.** Klassiker 44 (Ostwald), the translation, stands in for the argument | not found |
| Magnus on the expansion of gases | Berlin Academy, Thu. 25 Nov. 1841; Poggendorff's Annalen Bd. 55 pp. 1 and 141 (1842) | OCR (`sim_annalen-der-physik_1842_55_1`, `_55_3`) | OCR; the Annales translation (t. IV p. 334 on p. 79, t. VI p. 330 on p. 24 of 1847) not opened; flag A25 |
| Steam table, first part (below 100 degrees) | Comptes rendus t. XVIII, pp. 537 to 538 (Mon. 1 Apr. 1844); Annales de chimie et de physique, 3e série t. XI (1844) pp. 273 to 334 | C. R. p. 538 on the page image (S6c mark 1e); the Annales t. XI **not opened** | partial |
| Izarn's boiling points in the Pyrenees | Comptes rendus t. XX p. 163 (Mon. 20 Jan. 1845) | index of t. XX and OCR text; Izarn's own note not read | OCR |
| Memoirs 8, 9, 10 (the full steam work, read Mon. 15 Dec. 1845) | no separate print found; Annales t. XIV and XV (1845); Poggendorff's Annalen Bd. 78 (1849) | **not opened**; the text of 1847 (image for the pages named in section 1) | first printing of memoirs 9 and 10 not found |
| Memoir 6 (Mariotte's law) and memoir 7 | tome XXI 1847 (no earlier print found) | image for pp. 329, 418, 420, 423, 425 and four others; memoir 7 OCR | memoir 7 OCR only |
| Introduction of tome 2, c_p of air | Comptes rendus t. XXXVI, pp. 676 to 689 (Mon. 18 Apr. 1853) | images of pp. 679, 683, 685, 689; the rest OCR | partial; the gas table of 1853 is OCR (flag) |
| Memoir 11 (specific heat of gases) | Mém. Acad. t. XXVI (1862), printed at the end of 1855 (Regnault); copy presented by Biot Mon. 1 Sept. 1856 | images for the Introduction (pp. iii to x) and pp. 100 to 108, 298, 303, 311, 313; OCR of tome 2 elsewhere | the first printing before 1862 of 0,2375: not found |
| Wave speed, E = 436 km 08 | tome 3 (1870), memoir "Sur la vitesse de propagation des ondes", p. 574 | Google scan `relationdesexpr00regngoog`; images of pp. 574, 678, 679 | partial |
| Thomson at Regnault's laboratory | Thompson, *Life of Lord Kelvin* (1910) vol. 1 pp. 124, 128, 226 | image in the session of chapter 17 (events E1 and E18) | first printing of the letters is the 1910 book |
| Dumas, Éloge of Regnault, read Mon. 14 Mar. 1881 | Mém. Acad. t. 42 | Académie PDF; images for the first lines of p. lvij and p. lxxj | R |

## 7. Not found

Each line says what was searched.

**Steam.**
- The date and the name of the Minister's order (not in the Introduction, nor in the titles of tome 1 or tome 2). No archive of the Commission centrale.
- Source 5 partial: the first printing in the Annales (1844, 1845) and Poggendorff 1849 not opened; Annales t. XI (1844) pp. 273 to 334 not opened.
- Source 7 not reached: who used Regnault's table in which year. Clausius not opened in the steam work; the lines of `CH17-PLAN.md` (Clausius pp. 390 and 510 to 517; Thomson p. 275 and 286; Rankine p. 174) are plan lines, not page images read for this chapter.
- Constants and residuals of the Roche forms (K) and (L); the constants of (F), (G), (I) by script; the pages 598 to 617.
- The tenths table; the table pp. 627 to 634 beyond the 133 transcribed rows; memoir 8 part 1 (pp. 476 to 512).
- The cause of the 13 weight differences in memoir 10 and of Table II experiment 72; the cause of the three values 2,05, 2,190 and 2,093 at -10 degrees.
- Tome 2 beyond the contents list, p. 881, p. 890.

**Air.**
- The text of the Annales of 1842 (see section 6): archive.org title and year search, BHL search (refused, 5 KB page with no list), Google Books and Gallica not tried.
- The right halves (columns 6 to 13) of the tables of pp. 303 to 315 in memoir 5: the reduction to each delta_T cannot be redone.
- The one-to-one assignment of plate numbers to the leaves 806 to 822 (plates read as images in the CC BY-NC scan are text-only).
- Comptes rendus t. XIII p. 1077: page image not read.
- Magnus's thermometer paper (Annales t. VI p. 353, p. 370); the Berlin Monatsberichte; the date of issue of Poggendorff's Annalen Bd. 55 no. 1.
- The originals of Gay-Lussac 1802, Dalton, Dulong and Petit, Biot and Arago (reuse).
- The "8 1/3" of Dulong and Petit (1815) in memoir 4; the words "loi de Gay-Lussac", "force expansive", "chaleur spécifique" in pp. 15 to 328 (none); the names Despretz, Bravais, Izarn, Bertrand, Lissajous, Silbermann, Bunten, Golaz, Schumacher in pp. 15 to 328 (none).

**Gases.**
- Source 6 not reached: Regnault 1840 to 1841 on specific heats (Annales t. LXXIII, 1840; 3e série t. I, 1841), the passage that names Avogadro, and the test of the law of Dulong and Petit.
- Source 7 not found: an answer by Joule or Thomson to the passage of 1870 (one search).
- Memoir 6, "Tableau général des expériences", pp. 375 to 401, not transcribed; memoir 7 OCR only; tome 3 only pp. 574, 678, 679 on images; the résumé of the "détente" memoir (tome 3, after p. 697) not read.
- The first printing of 0,2375 before 1862.

**Lives.**
- No image of an apparatus, an institution (Collège de France, Sèvres, École polytechnique, École des mines) or a home (Auteuil, Lassigneu). The Atlas of HathiTrust 011616910 not opened. The Commons category "Historical images of the Collège de France" (28 files) not opened file by file.
- Life dates in doubt: Regnault's birthday (Sat. 21 July 1810, one author for the day); Henri's birth (30 or 31 Oct. 1843); Magnus's death (4 or 5 Apr. 1870); Legrand's birth (20 or 22 Jan. 1791) and death (25 or 26 Aug. 1848); the decree for the Collège de France (21 Apr. 1841, one text); the stroke (1873 or end of 1874); Sèvres (1852 in three recollections; the entry's 1854 is not supported); Izarn's first name, post and dates.
- No document of the time for the orphan years, Giessen, the shop clerk, Lyon, the pillage of Sèvres in 1870 or the stroke.
- Mendeleev: no document of the time.
- Regnault's thanks to Thomson: none found.

## 8. Not done

By the step 6 agents (copied from their lists): in the four parts of section 7.
By the S6c agent:
1. No page image beyond the six items of the head of this file was read. The six comparisons agree with the reports.
2. The table of four vapours of Clapeyron (p. 183, `13:L-K13-13` and the following rows) was **not compared** with Regnault's table. The pointer of chapter 13 is therefore answered only by the figures 267 against 272,851 (-2.14 per cent) and by Regnault's naming of Clapeyron (memoir 8 p. 585; 1853; 1862). A comparison table (vapour, temperature, Clapeyron's pressure against Regnault's) is a task for the W stage and needs both tables on the page.
3. The Annales of 1842, 1844 and 1845 and Regnault 1840 to 1841 were not opened (section 7).
4. No modern value was computed (decision D10).
5. The copy script checks the arithmetic of the prints that the plan uses. It does not check the 133 rows of the steam tables; the step 6 scripts do (each prints PASS).
6. The ledger rows and the lives rows were copied word for word. The S6c agent did not edit one row.
7. `CHAPTER-LIST.md`: only the "Corrected by step 6" notes of the chapter 14 entry were added.
8. The 9 images of the lives report were not opened; the licence read is the work of W1b.

## 10. Continuity

**Terms and symbols to define at first use** (the definitions are in the earlier chapters; chapter 14 repeats the one sentence that it needs):
- 1 + 100 alpha, alpha, "coefficient de dilatation" (Gay-Lussac 1802, chapter 9); air thermometer at constant volume; "force élastique"; "chaleur totale" (lambda: heat to bring 1 kg of water from 0 degrees to T and to turn it into saturated steam at T), "chaleur latente" (lambda - Q(T)); Q(T), the heat taken by 1 kg of water from 0 degrees to T; the unit of heat of memoir 9 (the heat that warms 1 kg of liquid water from 0 to 1 degree); "m" for the ratio c_p / c_v (the print uses m in 1870; k in chapters 11 and 12; the chapter states the equality once).
- The "atmosphere" of 0,76 m of mercury (the table prints 760,000 mm at 100 degrees); the unit "km 08" in "436 km 08" (kilogramme-mètre, kilogramme force times metre; 436 km 08 = 436,08 kgf m per kilocalorie). The kilocalorie of the International Tables (NIST SP 811 B.8) when a modern number is given.
- Evidence labels IMG, OCR, SEC, REC and types D, R, H, as in `HANDOFF.md`.

**What chapter 14 hands forward.**
- To chapter 15: 436 km 08 (1870) against Mayer 365 and Joule 425 (from chapter 13's letter); 1853 names Mayer, Joule. The number 0,2377 and the three prints.
- To chapter 16: the table from -32 to 230 degrees; total heat and 606,5 + 0,305 T; the specific heat of water Q(T); Thomson's tie of 1845 and 1851.
- To chapter 17: 0,003665 and a = 273 (Clausius p. 377); Rankine 1/0,00364166; the pressure table; the total heat of steam; the passage "pas le 1/20".
- To chapter 18: Regnault's note on Joule and Thomson's expansion experiments (1870); deviations from Mariotte's law (memoir 6).
- To chapter 20: the densities (1,293187 g; the density of mercury; N2 and H2 from Dumas and Boussingault).
- To chapter 21: Regnault 1840 to 1841 and the law of Dulong and Petit (not reached).
- To chapter 25: Mendeleev (date only; no tie).

**Values that conflict** (none corrected silently; ledger mark 10): the printed mean 1,36623 against 1,366269; Rudberg 0,36457 against 0,364717; 0,3647 against 0,3646; Dalton 0,392 against 0,39125 and 0,3912; 625,2 against 625,715 against 625 (at 63 degrees); 612,00 against 612,05 (t. XXVI p. 890); CO2 volume c_p 0,3307 against 0,3297; Joule 0,2296 against 0,22973; 0,2377 (1853 and 1870) against 0,2375 (1862); 2,05, 2,190 and 2,093 at -10 degrees; the nitrogen print error 16,942920 against 16,84292 at m = 17; 28 atm as the stated top against 27,535 atm at 230 degrees; SO2 0,3902 (p. 117) against 0,3903 (p. 91); Verdet page 95 (image) against page 96 (OCR); Dulong and Arago point no. 30: 3,2 or 3,9 per cent. Dates in two forms: ledger mark 11.

**Rules that carry over from chapter 13.** The numbers of a print are shown beside the number that the inputs give; no print is called right by this chapter. A citation is not a relation. The words "second law", "cycle" and "reversible" are not used for the work of Regnault. The chapter does not write "Regnault proved"; it writes what the print gives.

## 9. Timeline

Weekdays are computed with Python `datetime` (asserted in the copy script for the dates that carry a weekday in this plan). Where the document gives only a year or a month the weekday cell is a dash. Type D = document of the time; R = later recollection; H = historian's argument. The row ids point to `LEDGER.md` (chapter 14, from line 16813) or to `LIVES.md` (from line 3460).

| Date | Weekday | Act | Source | Type | Label and row |
|---|---|---|---|---|---|
| 31 Jan. 1802 | Sun. | Gay-Lussac reads his memoir on the expansion of gases; coefficient 0,375 (reuse) | Gay-Lussac, Annales de chimie t. XLIII p. 137 (not opened here) | D | 9:L-E9-3; air 7.8 |
| 30 Nov. 1829 | Mon. | Dulong and Arago present their steam table (to 24 atm) to the Académie | Mém. Institut t. X p. 194 (Regnault 1847 p. 466 to 469, OCR) | D | OCR; steam 5.2 |
| 1 Nov. 1830 | Mon. | American commission constituted by the Franklin Institute | Regnault 1847 p. 468 (OCR) | D | OCR; steam 5.2 |
| 1838 | - | Rudberg's twelve experiments on air (printed mean 0,36457; the twelve values average 0,364717) | Poggendorff's Annalen t. XL(I) and XLIV, as cited on pp. 16 to 25 | D | OCR; air 6.6 |
| 6 July 1840 | Mon. | Regnault elected to the Académie, seat of Robiquet; 45 of 50 votes | Comptes rendus t. 11, OCR | D | OCR; lives R15 |
| 11 Dec. 1840 | Fri. | Minister of War names Regnault professor of chemistry at the Polytechnique (Gay-Lussac's chair) | Comptes rendus t. 11 (sitting dates not read) | D | OCR; lives R16, T8 |
| 12 Apr. 1841 | Mon. | Regnault tells the Académie his air coefficient is a little above Rudberg's; no number; Pambour's note the same day | Comptes rendus t. XII p. 661 (cited in 1847 p. 24, image) | D | OCR; IMG for the footnote |
| 21 Apr. 1841 | Wed. | Decree naming Regnault professor of physics at the Collège de France (one text) | Langevin 1910 | R | SEC; lives R17 |
| 25 Nov. 1841 | Thu. | Magnus reads his gas paper at the Berlin Academy; 0,366508 for air | Regnault 1847 p. 24 (IMG); Poggendorff Bd. 55 | D | IMG / OCR |
| 13 Dec. 1841 | Mon. | Regnault reads the note with four series; "environ 0,3665" | Comptes rendus t. XIII pp. 1077 to 1079; 1847 p. 24 (IMG) | D | OCR (note); IMG (footnote) |
| 1842 | - | First printing of memoirs 1 to 5 in the Annales (3e série t. 4 and 5): not reached | Annales de chimie et de physique | D | not found |
| Apr. 1843 | - | Regnault named member of the Commission centrale des machines à vapeur; the order of the Minister has no day | Daubrée 1878 pp. 139 to 140 (IMG) | R | IMG; lives T12 |
| 15 Dec. 1843 | Fri. | Legrand signs a circular as sous-secrétaire d'État | Annales des Mines 1844 (transcription) | D | OCR; lives T12 |
| 1 Apr. 1844 | Mon. | Regnault presents his first steam results because a printed memoir of Magnus has reached him | Comptes rendus t. XVIII p. 538 | D | IMG (S6c mark 1e) |
| 22 July 1844 | Mon. | Izarn's boiling-point series in the Pyrenees begins; ends Fri. 16 Aug. 1844 | Regnault 1847 pp. 530 to 535 (text of the Wikisource page); C. R. t. XX | D | OCR |
| 20 Jan. 1845 | Mon. | Regnault presents the notes of Bravais and Martins and of Izarn | Comptes rendus t. XX p. 163 | D | OCR |
| 3 Mar. 1845 | Mon. | Thomson introduced to Regnault by Biot (computed from "On Monday" in the letter of Wed. 5 Mar.) | Thompson 1910 vol. 1 p. 124 (via chapter 17 event E1) | D | IMG (earlier session) |
| 5 Mar. 1845 | Wed. | Thomson's letter to his father | Thompson 1910 | D | IMG (earlier session) |
| 15 Mar. 1845 | Sat. | Thomson begins to work with Regnault (to about 7 May 1845) | Thompson 1910 p. 128 | D | IMG (earlier session) |
| 15 Dec. 1845 | Mon. | Memoirs 8, 9 and 10 read to the Académie | Regnault 1847 p. 635 fn 1 | D | IMG (S6c mark 1d) |
| 1847 | - | Tome 1 printed (Mém. Acad. t. XXI, 767 pages); thanks to Izarn p. 13; Legrand and the funds pp. 4 to 5 | Regnault 1847 | D | IMG |
| 14 Sept. 1847 | Tue. | Moniteur: Regnault ingénieur en chef | quoted in a recollection | R | IMG; lives R21 |
| June 1851 | - | Thomson visits Regnault (June to Aug. 1851); Biot and Bernard photographed by Regnault 1851 | Thompson 1910 p. 226 | D / H | IMG; lives T3 |
| 1852 | - | Regnault director of Sèvres (three recollections; not 1854) | Daubrée; Lapparent; Debray | R | IMG; lives R28 |
| 18 Apr. 1853 | Mon. | The Introduction of tome 2 read to the Académie; names Joule, Thomson, Rankine, Mayer, Clausius | Comptes rendus t. XXXVI p. 676 to 689 | D | IMG for 4 pages, OCR for the rest |
| Aug. 1856 | - | Regnault's grave accident (his own words, 1862 p. x) | Regnault 1862 | D | IMG; lives R30 |
| 1 Sept. 1856 | Mon. | Biot presents a copy of the memoir on the specific heat of elastic fluids | Regnault 1862 p. x | D | IMG; lives T14 |
| 22 Mar. 1858 | Mon. | Clapeyron elected to the Académie (Regnault a member since 1840) | chapter 13 record, C19 | D | `13:L-V13-18` |
| 19 Apr. 1858 | Mon. | Laboulaye's note uses Regnault's specific heat of air | Comptes rendus p. 773 (chapter 13 section 13.8) | D | IMG (chapter 13) |
| 1862 | - | Tome 2 printed (Mém. Acad. t. XXVI) | Regnault 1862 | D | IMG |
| 28 Jan. 1864 | Thu. | Clapeyron dies | chapter 13 record, C21 | D | chapter 13 |
| 1866 | - | Regnault's wife dies; Henri wins the Prix de Rome | lives R33, H4 | R / SEC | IMG / SEC |
| 1870 | - | Tome 3 printed; E = 436 km 08 from the speed of sound; Sèvres occupied; laboratory destroyed (three recollections) | Regnault 1870 p. 574 | D / R | IMG; lives R35 |
| 4 Apr. 1870 | Mon. | Magnus dies (NDB: 5 Apr.) | NDB | SEC | lives M |
| 19 Jan. 1871 | Thu. | Henri Regnault killed at Buzenval | lives R36, H7 | R | IMG |
| 1873 | - | The stroke: 1873 (Laboulaye) or end of 1874 (Debray, Lapparent) | lives R38 | R | IMG / OCR |
| 24 Dec. 1877 | Mon. | Last sitting that Regnault attended (Lapparent) | lives R39 | R | OCR / SEC |
| 19 Jan. 1878 | Sat. | Regnault dies, 2557 days (7 years to the day) after his son | Académie announcement; Laboulaye | D | OCR; lives R40 |
| 21 Jan. 1878 | Mon. | The Académie announces the death | Comptes rendus | D | OCR; lives R41 |
| 22 Jan. 1878 | Tue. | Funeral; four speeches | Daubrée, Debray, Jamin, Laboulaye (1878) | R | IMG / OCR; lives R42 |
| 14 Mar. 1881 | Mon. | Dumas reads the Éloge | Mém. Acad. t. 42 | R | IMG; lives R43 |
