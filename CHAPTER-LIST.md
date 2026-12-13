# Chapter list (plan step 7)

Status: written 2026-12-09, sixth session. **Accepted by the user on 2026-12-09 ("accept but subject to future changes").** A change is permitted at each later step: edit the entry and run `python check_chapters.py`. The governing rules are in `BOOK-SPEC.md`. The design is `BOOK-DESIGN.md` Part 3.

This file is at chapter level. The episodes of a chapter are made in step 6, when its sources are opened.

## How to read a chapter entry

- `years`: the first number is the **order key** (the date of the work of the first main result). The other numbers are the dated results and events of the chapter. When work and first print differ, the entry gives the two dates.
- `persons`: `core` lists the core persons who act in the chapter. The home chapter of each core person is in the table at the end.
- `main results`: one to three results that answer the question of the chapter. The author of a main result is a core person (`BOOK-SPEC.md`, level rule). `main authors` lists these authors; the script compares that line with the table of core persons. A co-author who is not core is named in the result, with the reason.
- `inputs, parallels, tests`: results of other persons that the chapter proves in full because a main result uses them, repeats them, or is tested by them.
- `results`: the IDs of the step 5 inventory rows. Form: `REPORT:SECTION:ROW`. `python check_chapters.py --ids` prints each ID. A range `R1-R6` is 6 rows. A row is in one chapter only.
- `visitor tie`: a tie event in which a person with a different home chapter acts. `[quote]` = step 5 found a quote at the source. No mark = the map text or a step 5 event with no quote at the source. This is the state of the evidence, not a checked fact.
- `sources`: IMG = one or more pages of a main result were compared with the page image. OCR = scan opened, text read by machine only. REC = catalogue record only. NO = not opened.
- Each statement of science and history in this file is a plan. It comes from the step 5 reports (one agent each) and from general knowledge. Step 6 checks each item at the source.

## Part I. Air, fire and the degree of heat (1660 to 1804)

### Chapter 1. The spring of the air
- years: 1662; 1660, 1661, 1664, 1665, 1673, 1679
- question: Does the pressure of air follow a law of number?
- persons: core: Boyle. supporting: Hooke, Towneley, Power, Mariotte. brief: Linus, Brouncker.
- fields: physicist of heat, chemist; cross-over: none
- main results: (1) Boyle's two tables of 1662 and the reciprocal proportion [measured finding; the four items; uncertainty by method (b) or (d)].
- main authors: Boyle
- inputs, parallels, tests: Power and Towneley's experiments of 1661 (printed 1664); Hooke's table of 1665; Mariotte's statement of 1679; Boyle's sealed-retort calcination of 1673 (the experiment that Lavoisier repeats in chapter 5).
- results: A:T2:P1.R1, A:T2:P2.R1-R3, A:T2:P3.R1-R2, A:T2:P5.R1, A:T2:P6.R1-R2, A:Boyle:P1.R1, A:Boyle:P3.R1, A:Boyle:P5.R1
- depends on: none
- visitor tie: Papin works for Boyle on compression and uses his own pump, 1676 or earlier to 1681 (Papin to Huygens, 25 May 1679, OC8 p. 172, IMG: "plus de trois années" with Boyle; Boyle, Continuation, Latin 1680; Papin, A New Digester, 1681; type D). Corrected 2026-12-11 (user approved): the step 6 line of 2026-12-10, "the old 1676 to 1679 has no document", was wrong.
- gives: the vacuum under a piston, to chapter 2; the gas law, to chapters 3, 9, 11.
- sources: IMG (Boyle 1662, pp. 64 and 65). OCR for the other rows. "No table in the 1660 edition" and "Mariotte does not name Boyle" come from an OCR search only.

### Chapter 2. Fire and the weight of the atmosphere
- years: 1690; 1673, 1681, 1688, 1698, 1699, 1702, 1707, 1712, 1717, 1719, 1729, 1739, 1744, 1751, 1757, 1759
- question: How much load can fire lift with the weight of the atmosphere?
- persons: core: Papin. supporting: Huygens, Savery, Newcomen, Desaguliers, Beighton, Bélidor, Smeaton, Amontons. brief: Leibniz, Calley, Triewald, Switzer, Blake, Fitz-Gerald.
- fields: engine builder; cross-over: Papin goes from the air pump of Huygens and Boyle to the engine (his own papers of 1688 and 1690).
- main results: (1) Papin's steam piston of 1690 with its calculation of the load [model of the time, with a calculation].
- main authors: Papin
- inputs, parallels, tests: test: the performance and the fuel cost of Newcomen's engine [measured finding only for Beighton's steam experiment (in Desaguliers 1744) and the observed Fresnes items of Bélidor 1739; second-hand figures for Griff (Desaguliers 1744) and Dudley Castle (Barney 1719, a handwritten note; Triewald 1734); Newcomen printed nothing; corrected by step 6, 2026-12-11]; Papin's residual-air calculation (1688); Huygens's gunpowder cylinder (written 1673, printed 1693); Savery's rating by horses (1702); Amontons's fire-mill (1699; computed, never built); Papin's floating piston (1707); the rule "of Mr. Newcomen" and Beighton's steam volume in Desaguliers 1744; Bélidor's fuel figure for Fresnes (1739); Blake (1751) and Fitz-Gerald (1757); Smeaton's definition of power (1759). Plan: `CH02-PLAN.md`.
- results: A:T2:P7.R1-R2, A:T2:P8.R1, A:T2:P9.R1, A:T2:P10.R1-R2, A:T2:P12.R1, A:T2:P14.R1, A:T2:P15.R1, A:T2:P16.R1, A:T2:P21.R1, A:T2:P24.R1-R3, A:H:P14.R1, A:H:P15.R1, A:H:P16.R1, A:H:P18.R1, A:H:P19.R1, A:H:P20.R1-R2
- depends on: 1
- visitor tie: Papin and Boyle, 1676 or earlier to 1681 (letter of 25 May 1679; documents of 1680 and 1681; see chapter 1). Corrected by step 6 (2026-12-11; main-agent decision, `CH02-PLAN.md` section 4): Savery and Newcomen have documented ties to natural philosophers only after their engines were built: Savery with the Royal Society as a body (14 Jun. 1699), as a Fellow (1706, REC) and in Desaguliers's recollection (1744, R); Newcomen in a joint invention with Desaguliers (Phil. Trans. 34 p. 82, 1726, D). No document of the time shows Savery or Newcomen with a named Fellow before 1699 (Savery) or before 1712 (Newcomen). Savery–Newcomen: third-party statements only.
- gives: the engine and its fuel cost, to chapter 4; the definition of power, to chapters 4 and 13.
- sources: IMG (step 6, 2026-12-11): Papin 1681, 1688, 1690, 1695 (key pages), 1707 (in the 1914 reprint, some pages; corrected in step 8); Huygens 1693; Savery 1699 and 1702; Desaguliers 1744 Lecture XII and notes; Bélidor 1739 art. 1276 to 1323; Amontons 1699 (1732 reprint); Blake 1751; Fitz-Gerald 1757 and 1758; Smeaton 1759; Barney 1719 (Science Museum image, CC BY-NC-SA); Triewald 1734 pp. 1 to 5. NO: Beighton 1717 print, Ladies' Diary 1721, Savery's patent and Act, Amontons 1699 first printing. Newcomen printed nothing.

### Chapter 3. The degree and the quantity of heat
- years: 1756; 1701, 1702, 1703, 1723, 1724, 1727, 1732, 1738, 1739, 1740, 1750, 1757, 1762, 1764, 1770, 1772, 1780, 1803, 1805
- years, corrected: Corrected by step 6 (2026-12-11; `CH03-PLAN.md`): 1765 removed (Cavendish's notebook is "in or before 1764", Thorpe 1921 p. 326, type H; no year is printed in it); 1703 (Amontons's remarks on Newton's table), 1739 (Krafft), 1764 (the steam trial with Irvine, 9 Oct. 1764), 1772 (Wilcke), 1780 (the letters of March 1780), 1803 (Black's Lectures, ed. Robison) and 1805 (Irvine's Essays) added. The plan has 10 episodes.
- question: What does a thermometer measure, and is it the same thing as the quantity of heat?
- persons: core: Black. supporting: Fahrenheit, Boerhaave, Taylor, Martine, Richmann, D. Bernoulli, Cullen, Newton, Irvine, Robison, Wilcke. brief: Hales, Krafft, Réaumur, Celsius. Corrected by step 6 (2026-12-11): Watt is the visitor (tie only); Cavendish is a parallel (no tie to Black); De Lisle is named once (tie to Bernoulli, p. 214).
- fields: chemist, physicist of heat; cross-over: Black is the two fields in one person (magnesia paper of 1756; lectures).
- main results: (1) Fixed air by the balance, 1756 [measured finding]. (2) Latent heat of fusion and of steam; work about 1757 to 1764, date from the editor in 1803 (type R) and from Black's letter of 1780; first print 1770, not by Black [measured finding and derivation]. Corrected by step 6 (2026-12-11): the dates are five: winter 1757-58 or 1758-59 (Black, 1780), December 1761 (Robison), 23 April 1762 (club paper, Robison, "as appears by the registers"), "in the year 1762" (Black, Lectures p. 125), 4 Oct. 1762 (first steam trial) and 9 Oct. 1764 (Irvine); the values are not one: ice 139 or 140, 143, 144, 145, "upwards of 140", 130 (Wilke), about 170 (Cavendish); steam 726 to 833, 739 to 774, 825, 790, 982 and 960; each is shown with its source. (3) Capacity for heat [definition of the time].
- main authors: Black
- inputs, parallels, tests: Newton's scale and cooling rule (1701); Amontons's air thermometer (1702); Taylor's method of mixtures (1723); Fahrenheit's thermometer (1724) and the mercury and water mixture in Boerhaave (1732); Martine's heating rates (1740); Richmann's mixture formula (1750), which Black's result limits; Cullen's cold by evaporation (1756); Bernoulli's derivation of the gas law from moving particles (1738), placed here by its date; Cavendish's manuscript on heat (written in or before 1764, printed 1921). Corrected by step 6 (2026-12-11): "written about 1765" fails; Thorpe 1921 p. 326 gives "in or before 1764" (type H) and the printed pages have no year. Also added as inputs: Krafft's formula (1739), Wilcke's snow (German 1776), the Enquiry of 1770 (author not found), Irvine's zero (1805).
- results: A:T2:P17.R1-R2, A:T2:P18.R1, A:H:P1.R1, A:H:P2.R1, A:H:P3.R1, A:H:P4.R1, A:H:P5.R1-R2, A:H:P6.R1, A:H:P7.R1, A:H:P8.R1-R3, A:H:P9.R1, A:H:P10.R1-R2, A:H:P11.R1, A:H:P12.R1, A:Black:P2.R1-R2, A:Black:P3.R1, A:Black:P4.R1, A:Black:P5.R1-R5, A:Black:P6.R1, A:Cavendish:P6.R1-R2
- depends on: 1
- visitor tie: Black and Watt; letter of Black to Watt, 15 March 1780 [quote: "my present intention is to publish myself next summer, if my health allows me"; Muirhead 1854 vol. 2 p. 119, IMG]. Corrected by step 6 (2026-12-11; `CH03-PLAN.md` section 4 decision 7): "friends from about 1763" has no source in the four reports. The ties with a quote are T-W1 (Robison p. xliii, IMG: Watt applied "the theory of ebullition, which he had just learned from Dr. Black"), T-W2 (summer 1764, Watt's note p. 116, OCR), T-W5 (15 Feb. 1783, OCR) and T-W7 (OCR). Black's claim to have suggested Watt's improvements (Lectures p. 184) and Watt's denial of 1814 are two accounts, both type R; no choice is made.
- gives: latent heat, to chapter 4; fixed air and the balance, to chapter 5; capacity for heat, to chapter 7; Bernoulli's model, to chapter 20.
- sources: IMG (Black 1756 p. 176; Lectures 1803 vol. 1 pp. 122 and 123; the letter of 1780). OCR (Taylor, Fahrenheit, Boerhaave, Bernoulli pp. 200 to 204, Martine, Richmann, Cullen). NO: Réaumur 1730, Celsius 1742, Krafft 1750, Hales 1727, Wilcke 1772. FLAG: Black printed nothing on heat himself. Corrected by step 6 (2026-12-11): the narrow form is Ferguson p. 110 (IMG): latent heat "was never otherwise published than as a part of his academical course"; Black printed a paper on boiled water (Phil. Trans. 65, 1775, OCR). IMG now also: Black 1756 pp. 157 to 225 (selected), Enquiry 1770 pp. 40 to 49, Fahrenheit 1724 pp. 78 to 79, Boerhaave Leiden 1732 p. 269, Richmann 1750 p. 171, Cullen 1756 pp. 145, 155, 156, Newton 1701, Amontons 1703 pp. 52 to 53, Wilcke 1776 pp. 93 to 104, Cavendish MS pp. 327 to 349, Muirhead 1854 vol. 2 pp. 118 to 119, Ferguson p. 117 and Robison p. lxxiv. Other corrections: Black 1756 "lost 7/12" is the 1 oz experiment (the 2 dr experiment loses 17/30); Black's death is 26 Nov. 1799 (the "6 Dec." has no source); Black entered Glasgow in 1746 (Robison p. xx); Boerhaave's first printing is Leiden `b30414313_0001`; Celsius's paper is in the German translation of 1894 (original not found); Bernoulli's coldest air is 25 Dec. 1731 Old Style (p. 203); Fahrenheit's zero is as his paper of 1724 gives it (0, 32, 96), not the cold of 1708 to 1709; Richmann was killed on 26 July 1753 OS; the heat of steam promised by chapter 2 (lines 821, 833, 2364) is given in episode 3.8.

### Chapter 4. Watt: steam measured and the separate condenser
- years: 1765; 1764, 1769, 1782, 1783, 1784, 1796, 1803, 1818 Corrected by step 6 (2026-12-11; `CH04-PLAN.md`): 1765 as the year of the separate condenser has no document of the time before 29 Apr. 1765; 1773, 1775, 1777, 1781, 1789, 1793, 1814, 1819 and 1822 added (the printing read is the 1822 reprint, ed. Brewster; the print of 1818 was not found).
- question: Where does the fuel of Newcomen's engine go, and how much of it can be saved?
- persons: core: Watt. supporting: Black, Robison, Smeaton, Boulton, Southern, Hornblower. brief: Roebuck, Giddy. Corrected by step 6 (2026-12-11): Giddy is brief with no tie found (not named in Muirhead or Smiles); Roebuck brief; Small is one short life; Watt died 19 Aug. 1819 (Muirhead 1858 p. 521 and Smiles p. 507, IMG), not 25 Aug.
- fields: engine builder; cross-over: Black's latent heat and Watt's steam measurements (Black's letter of 1780; Watt's notes to Robison).
- main results: (1) Latent heat, pressure and volume of steam; work 1764 to 1765; the date is from Watt's own notes, written about 50 years after the work (type R); first print 1818 [measured finding]. (2) The separate condenser, patent of 1769 (type D) [model of the time; the heat account of one stroke]. (3) Expansive working (1782), the horse power of 33,000 and the duty [derivation from Boyle's law; definition; measured finding]. Corrected by step 6 (2026-12-11): (a) patent dates: 1769 Letters Patent 5 Jan., specification signed 25 Apr., enrolled 29 Apr.; 1782 grant 12 Mar., signed and acknowledged 3 July, enrolled 4 July (IMG). (b) Expansive working is in the 1782 patent (first improvement, cut-off at 1/4, Boyle's law, m(c) = c(1 + ln(1/c)) = 0.5966), not in the 1769 patent, whose Article 4 is steam pressure in place of air pressure. (c) No number of Watt's notes (945.3, 949.9, 1006.79, "above 1200", 1800 in the flask passage) is in any document before 1814; the first document with 1800 is Watt to Darwin, 24 Nov. 1789. (d) The 33,000 foot-pounds a minute is in a footnote signed "W." (p. 145, IMG); no document before 1814 gives it; the three stories of its origin have no document; Watt to Boulton, 27 Aug. 1784, gives 200 lb at 1 1/2 miles an hour (26,400). (e) "Duty" is this book's definition; the word in this sense is not found before Henwood 1830. (f) Kinneil 1765 is not supported (models at Glasgow in 1765; the Kinneil engine is of 1768 to 1770).
- main authors: Watt
- inputs, parallels, tests: Beighton's steam volume (about 14,000), which Watt's value (about 1,800) corrects; Southern's experiments of 1803; the indicator. Corrected by step 6 (2026-12-11): Beighton's 13,338 against 2,669 on his own data (factor 5); Southern's two sets of 1803 (928, 974, 961, then 942, 942, 950) and the two rules for latent heat (Watt L + T = C; Southern L = K); the indicator of the Appendix of 1822 is a spring gauge (no board, no pencil); "Southern 1796" as inventor of a drawing indicator: no document found; the earliest print found of a pencil-and-board indicator is Quarterly Journal of Science vol. 13 (1822) pp. 91 to 96.
- results: A:Watt:P1.R1, A:Watt:P3.R1, A:Watt:P4.R1-R6
- depends on: 1, 2, 3
- visitor tie: Black and Watt [quote]; Watt against Hornblower, patent suit of 1796 to 1799 (map, type H). Corrected by step 6 (2026-12-11): the suit of Bull is not a loss: tried 22 June 1793, verdict for Boulton and Watt, judges divided 2 to 2 on 16 May 1795, no judgment; Hornblower and Maberly: tried 16 Dec. 1796, King's Bench 25 Jan. 1799 judgment affirmed. The court held the patent good; it did not examine Hornblower's engine. Two Jonathan Hornblowers (the elder, 1717 to 1780; the patentee, 1753 to 1815) are merged in Smiles. Black-Watt letter of 13 Feb. 1783 (not 15 Feb.). 24 tie events T4-1 to T4-24 are in `LEDGER.md`.
- gives: the duty of an engine as a number, to chapter 13; steam tables, to chapters 9 and 14.
- sources: IMG (Watt in Robison 1822, vol. II p. 145). OCR for the other notes. REC: the first print of 1818. Soft flag: Watt's data are in notes printed 50 years after the work. Corrected by step 6 (2026-12-11): IMG now also: Muirhead 1854 vol. 3 pp. 13, 60 to 63, 86 to 87; Muirhead 1858 pp. 43, 60, 404, 406, 521; Robison 1822 pp. 5 to 10, 29, 67, 115, 156 to 157, 160 to 174; Desaguliers 1744 vol. 2 pp. 469, 533 to 534, 536; 2 H. Bl. 463 to 500; 8 TR 95; Quarterly Journal vol. 13 pp. 91 to 96. REC for the 1818 print: not found.

### Chapter 5. Airs weighed
- years: 1766; 1772, 1774, 1775, 1777 Corrected by step 6 (2026-12-12; `CH05-PLAN.md`): 1773 (commissioners' report on the Opuscules, 7 Dec.), 1778 (the memoir of 1774 and the second printing of the memoir of 1775 are printed in the Académie volumes of that year) and 1780 (the Histoire of the volume 1777 prints "air vital") added; 1774 covers the sealed retort (14 Feb. 1774), the Opuscules, Priestley's air (1 Aug.), the Paris visit (Oct.), Scheele's letter (30 Sept.) and the reading of 12 Nov.
- question: What goes into a metal when it is calcined, and is weight conserved?
- persons: core: Cavendish, Lavoisier. supporting: Priestley. brief: Bayen, Scheele. Corrected by step 6 (2026-12-12): the life sheets of Cavendish, Lavoisier, Priestley, Bayen and Scheele are in `LIVES.md`; Cavendish's stakes are not found as a document; Lavoisier 1778 to 1793 not read; Rey 1630 (reprint of 1777) and Lomonosov are inputs only (Lomonosov not found).
- fields: chemist; cross-over: none Corrected by step 6 (2026-12-12): consistent with the documents; Cavendish and Lavoisier did not meet and no letter between them was found for 1750 to 1780; the chain goes Cavendish-Priestley (step 5, 1772) and Priestley-Lavoisier (Paris, October 1774).
- main results: (1) Cavendish's densities of factitious airs, 1766 [measured finding]. (2) Lavoisier's sealed-vessel calcination of tin, read 1774 [measured finding and weight balance]. Corrected by step 6 (2026-12-12): (a) Cavendish's paper was received 12 May 1766 and read 29 May, 6 Nov. and 13 Nov. 1766 (p. 141, IMG); the word "hydrogen" does not occur; the iron value 8973 is printed against 9073 from the printed inputs. (b) Lavoisier's memoir was read on 12 Nov. 1774 (Rozier, Dec. 1774, p. 448, IMG), not 11 Nov.; first experiment 14 Feb. 1774; handed in 10 May 1777; printed 1778; sealed weight -0,27 gr (Exp. 1, p. 357, IMG) and -1,00 and +1,62 gr (Exp. 2); gain 3,13 and 10,06 gr on opening. (c) The "vingtième" sentence of the memoir is Lavoisier's summary of the Opuscules and holds there for lead over mercury only; no sealed retort is in the Opuscules (they predict it, p. 294); the sealed note of 1 Nov. 1772 has no sealed calcination. (d) The memoir of 1775 (Rozier, May 1775, pp. 429 to 433; second printing 1778 pp. 520 to 526) differs in 14 points between the two printings; the name "air éminemment respirable" is not in the first printing; "air vital" first appears in the Histoire of the volume 1777 (printed 1780); "oxygène" is in none of these sources.
- main authors: Cavendish, Lavoisier
- inputs, parallels, tests: Boyle's retort experiment (chapter 1); Black's fixed air (chapter 3); Priestley's new air of 1774; Lavoisier's memoir of 1775 and 1778 on the principle that combines with metals. Corrected by step 6 (2026-12-12): added as inputs the Opuscules physiques et chimiques of 1774, Darcet and Rouelle (announced), Beccaria's letter of 12 Nov. 1774, Bayen's papers of 1774 and 1775 (the same weights, 7 gros 18 grains, as Lavoisier's memoir of 1775; cause not found), Scheele's letter of 30 Sept. 1774 and book of 1777, Rey's Essays (reprint of 1777), Hawksbee and Macbride in Cavendish's paper.
- results: A:Cavendish:P1.R1, A:Lavoisier:P1.R1, A:Lavoisier:P2.R1, A:Lavoisier:P3.R1
- depends on: 1, 3
- visitor tie: Priestley meets Lavoisier in Paris, October 1774 (map, type D). Corrected by step 6 (2026-12-12): supported by Priestley's text of 1775/76 (type D, vol. 2 p. 36, IMG: he "frequently mentioned" his surprise at the air to Lavoisier, le Roy and others, "the October following" 1 Aug. 1774); the dinner ("the table of Mr. Lavoisier") is only in Priestley's text of 1800 (type R, IMG) and Cooper 1806 (R); no document of Lavoisier names the meeting. 13 tie events and the six items of this tie are in `LEDGER.md` (chapter 5).
- gives: oxygen and the weight balance, to chapter 6; the airs as separate substances, to chapter 9.
- sources: IMG (Cavendish 1766 p. 155). OCR (Lavoisier 1774). Priestley: not searched. Corrected by step 6 (2026-12-12): IMG now also: Cavendish 1766 pp. 141, 152, 155; Lavoisier Mém. 1774 pp. 351 to 366, Opuscules Ch. VI pp. 283 to 295, Rozier Dec. 1774 pp. 448 to 453, Oeuvres II p. 103; Lavoisier 1775 pp. 429 to 433 and Mém. 1775 pp. 520 to 526; Priestley vol. 2 (2nd ed. 1776) pp. 34, 36, 45, 48, 121, 320, Phil. Trans. 65 pp. 384 to 389, 1800 p. 88; Bayen Rozier V pp. 156, 159 and III p. 284; Scheele's letter p. 406; Wilson 1851 pp. 16, 18. REC: first printings of Priestley vol. 1 (1774) and vol. 2 (1775) not found; Royal Society Journal Book and Minutes of Council (the Copley Medal) not opened.

### Chapter 6. Water is not an element
- years: 1781; 1783, 1784, 1785, 1786, 1789 Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): 1782 (Blagden's first diary entry with Cavendish, 28 Nov. 1782; the entry of 23 Dec. 1782) and 1788 (Marie-Anne's register of 20 Mar. 1788; Lavoisier named FRS in April; the Traité set in print) added; 1786 is Watt and Boulton in Paris (type R, no month) and Blagden's letter in Crell.
- question: What is water made of, and who found it?
- persons: core: Cavendish, Lavoisier, Watt. supporting: Priestley, Blagden, Meusnier, Monge, Berthollet. Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): ties-only persons added: Laplace, De Luc, Kirwan, Banks, Warltire, Marie-Anne Paulze Lavoisier; the life sheets of Cavendish, Watt, Lavoisier, Priestley, Blagden, Meusnier, Monge, Berthollet, De Luc and Laplace are in `LIVES.md` (chapter 6 persons); no picture of Blagden or Meusnier found.
- fields: chemist, engine builder; cross-over: Watt, an engine builder, prints a theory of water in 1784 (Phil. Trans.). Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): consistent with the documents; Watt's own words: "the mechanic" against "the philosopher" (12 Apr. 1784); the paper is a letter to De Luc (Phil. Trans. 74, pp. 329 to 353; the Sequel pp. 354 to 357).
- main results: (1) Cavendish's volumes, 423 to 1000: work in the summer of 1781 by his own statement in the paper of 1784 (type R); read 15 January 1784 (type D) [measured finding]. (2) Lavoisier's synthesis of 24 June 1783 and the decomposition with Meusnier [measured finding; Meusnier is a co-author of the decomposition only and stays supporting]. (3) The conservation of matter in the Traité of 1789 [regularity stated as a principle]. Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): (1) read 15 Jan. 1784 (p. 119, IMG; Cavendish's letter of 22 Feb. 1785 confirms; the offprints say "Janvier 83"); note-book pages of 1781 are dated (June, Sept., Oct. 1781; the 135 grains "Sun. July", no year on the page); the percentage "20.83" and the ratio "2.03 volumes" are not printed; no weight balance of the water against the airs in 1784 or 1785. (2) the synthesis of 24 June 1783 weighed the water only ("un peu moins de 5 gros", 360 grains); the airs were not weighed; the proportion 0.86866273 : 0.13133727 is from later work with Meusnier; the memoir was read at Saint-Martin 1783; Meusnier's memoir was read on Wed. 21 April 1784, not 21 Feb.; 85 : 15 is first printed in the Traité, tome 1 p. 100, without weights. (3) "rien ne se crée" is on Traité tome 1 pp. 140 to 141; "rien ne se perd, rien ne se crée" is not in the sources opened; Lomonosov not found.
- main authors: Cavendish, Lavoisier
- inputs, parallels, tests: Watt's hypothesis of 1784; Cavendish's eudiometer (1783); Cavendish's bubble of 1785, "not more than 1/120" (it returns in chapter 32). Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): added: Warltire's letter of 18 Apr. 1781, Priestley's paper of 1783 (read 26 June 1783), Monge's weighed run (Mém. 1783 pp. 78 to 88), the Réflexions of 1783 ("principe oxygine"), the Traité Discours; Watt's sentence has three wordings (to Black 21 Apr. 1783; to Priestley 26 Apr. 1783, not seen as a whole; the print p. 333).
- results: A:Cavendish:P2.R1, A:Cavendish:P4.R1-R3, A:Cavendish:P5.R1, A:Lavoisier:P6.R1-R2, A:Lavoisier:P7.R1, A:Lavoisier:P8.R1, A:Watt:P2.R1
- depends on: 3, 4, 5
- visitor tie: Cavendish visits Watt at Birmingham, August 1785 (step 5, report 4.5). No tie between Cavendish and Watt in 1783 to 1784 was found. Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): the visit is supported on one side (Cavendish's journal in Wilson 1851 p. 162, IMG: topics steam and latent heat); no document puts water on the table; Watt dined at Cavendish's on 21 Oct. 1785 (pocket-book, IMG); lives report 8.3 to 8.5 and 8.19.
- gives: elements and compounds by weight, to chapter 9. Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): keep; "hydrogène" is on Traité p. 94 and "oxygène" on pp. 54 to 55; the Discours defines the simple body by the limit of analysis.
- sources: IMG (Cavendish 1784 p. 128; 1785 pp. 382 and 383; Lavoisier, volume for 1781, p. 472). OCR for the other rows. Corrected by step 6 (2026-12-12; `CH06-PLAN.md`): IMG now also: Cavendish 1783 pp. 106, 111 to 113, 130, 131; 1784 pp. 119, 127, 129, 131, 141, 153; 1785 pp. 372, 376, 379, 382; Harcourt pp. 43, 44, 65, 66 and the note-book leaves; Wilson pp. 128, 131, 143, 144, 146, 162; Watt PT 74 pp. 329 to 357; Priestley 1783 and 1781 (Warltire); Muirhead 1846 and 1858 pages named in the plan; Blagden in Crell 1786 pp. 58 to 61; Lavoisier Mém. 1781 pp. 468, 472, 473, 478, 483, 484; Grimaux p. 123. Not opened: Royal Society Journal Book, Académie registers, Meusnier p. 269.

### Chapter 7. Heat by the pound of ice
- years: 1783; 1777, 1779, 1781, 1784, 1789, 1794 Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): 1777 is two things: Lavoisier's memoir of the matter of fire (margin 5 Sept. 1777) and the unprinted joint memoir of Lavoisier and Laplace; 1780 (Magellan prints Kirwan's table; the volume of the Académie is "année 1780", printed 1784); 1782-83 (the winter of the experiments); 1787 (Méthode de nomenclature: "calorique", "Hidrogène"); 1788 (Crawford's second edition; Kirwan's Essai in French with notes); 1791 (Black's letter printed, Annales de chimie 8); 1792 (Kirwan to Berthollet); 1793 (the Académie suppressed; the arrest, 24 Nov.); 1794 is 8 May; deaths 1795, 1796, 1812, 1827 (the dates of Crawford and Kirwan: re-read before print).
- question: Can a quantity of heat be measured with no assumption on what heat is? Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): the memoir calls its method "indépendante de toute hypothèse" (p. 407); the text that is printed argues for the ice measure only through the rule "proportionnel à sa cause" (p. 360) and p. 365; the chapter shows what each page proves.
- persons: core: Lavoisier, Laplace. supporting: Crawford, Wilcke, Kirwan, Magellan, Cavendish. Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): ties-only persons added: Black, Watt, De Luc, Marie-Anne Paulze Lavoisier, de Morveau, Fourcroy, Berthollet, Lagrange, Delambre, Irvine, Robison (named in documents). Whole-life sheets (helpers, Sonnet) of Crawford, Wilcke, Kirwan and Magellan, and of Laplace in part, are in `LIVES.md` (chapter 7 persons); no picture of Crawford or Magellan found.
- fields: chemist, physicist of heat; cross-over: one memoir by a chemist and a mathematician (Mémoire sur la chaleur, read 18 June 1783). Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): the head reads "Par M.rs Lavoisier & de la Place" (p. 355, IMG); no document says who wrote which part; the first paragraph speaks as "M. de Lavoisier & moi" (by grammar the second author; the later printings differ).
- main results: (1) The ice calorimeter and the table of specific heats [measured finding]. (2) The two hypotheses on heat side by side, with the conservation of vis viva [model of the time]. (3) Heats of combustion and animal heat [measured finding]. Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): (1) the apparatus is "une de nos machines": "calorimètre" is not printed in pp. 355 to 408 and is first printed in the Traité tome 2 p. 68; the table is p. 374 (tôle 0,109985; mercury 0,029 = 1/34.5, not the 1/33 of p. 362); unit = a livre of ice = 60 degrees of an 80-part mercury scale, a rounded mean (59.857); two printed decimals do not agree with the weights (1,109795 against 1,1019965; 0,252219 against 0,252798). (2) the dictionary of p. 360 maps "chaleur dégagée" to an increase of vis viva; vis viva is used for simple mixing only. (3) no combustion of inflammable air in pp. 378 to 408; the charcoal result is one trial; the guinea pig gives 10.38 onces against 13 measured (reduced by a chosen 2.5 to 10.5); Crawford's 87 is reported and not judged (p. 394).
- main authors: Lavoisier, Laplace
- inputs, parallels, tests: Lavoisier's matter of fire (volume for 1777); Crawford's capacities (1779); Wilcke's latent heat (1772) and specific heats (1781); Cavendish 1783 on the freezing of mercury and on Black's term; the table of simple substances of 1789, with caloric in it [definition of the time]. The exit of Lavoisier (1794) is in this chapter. Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): Wilcke's source is the paper of 1781 (Nya Handlingar tom. 2, pp. 49 to 78; "Specifica-värme" p. 54; table p. 70); the print of 1772 was not read. Cavendish's 38 2/3 is on p. 321 of Phil. Trans. 73 (not pp. 313 to 314). Add: Magellan 1780 (p. 177: Kirwan's table, ice 0,900, air déphlogistiqué 87,000); Crawford 1788 (table, dephlogisticated air 4.7490; "considerable mistakes" of 1779; prints the reading date "28 Juin 1783"); the Méthode of 1787 (pp. 31, 33, de Morveau); the Traité (tome 1 pp. 5, 21, 192; tome 2 p. 68).
- results: A:Lavoisier:P4.R1, A:Lavoisier:P5.R1-R5, A:Lavoisier:P8.R2, A:Cavendish:P3.R1-R2 Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): verdicts in `CH07-PLAN.md` section 1: P4.R1 confirmed (read "no measure of the quantity of fire"); P5.R1 to R3 quotes confirmed with page and word corrections; P5.R4 differs on inflammable air and on "doubt"; P5.R5 confirmed; P8.R2 confirmed (33 entries); Cavendish P3.R1 at p. 321, P3.R2 confirmed.
- depends on: 3, 5, 6
- visitor tie: Lavoisier (home chapter 5) works with Laplace on the joint memoir, 1782 to 1784 (map, type D). Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): too short. The joint work starts in 1777 (Mém. Acad. 1780 pp. 335, 337, IMG: a memoir read in 1777, never printed); the winter of 1782-83 is the work of the printed memoir. The memoir was read on 18 June 1783 (the margin of p. 355, IMG); Crawford 1788 prints "28 Juin 1783": shown, not used. No document shows Laplace acting for or against Lavoisier in 1793 to 1794.
- gives: specific heat as a table, to chapters 11 and 12; the caloric model, to chapters 8, 11 and 13. Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): keep; "calorique" (Méthode p. 31, de Morveau, read 2 May 1787) and "calorimètre" (Traité tome 2 p. 68) are later than the memoir; caloric is entry 2 of 33 in the table of the Traité (tome 1 p. 192).
- sources: IMG (the memoir, pp. 373 and 390; Cavendish 1783 pp. 313 and 314). OCR for the other pages. NO: Wilcke 1772 and 1781. Corrected by step 6 (2026-12-12; `CH07-PLAN.md`): IMG now also: the memoir pp. 355 to 378, 380, 385, 393, 394, 408 and every page of pp. 378 to 408 in the heats report; 1777 volume pp. 420, 592; Traité tome 1 pp. 1 to 27, 192, tome 2 pp. 77 to 79; Méthode pp. 31, 33, 69; Cavendish 1783 pp. 311, 321; Crawford 1779 pp. 51 to 53 and 1788 pp. 332, 489 to 491; Wilcke 1781 pp. 49 to 54, 70, 74, 78; Magellan 1780 pp. 165, 177; Grimaux p. 124 and pp. 264, 266, 302, 306; Annales de chimie 8 pp. 225 to 226; Fourier's Éloge leaf 114. Not opened: the Académie registers, Wilcke 1772, Kirwan's original table and letter. The BHL scan of the volume 1780 carries CC BY-NC (does not meet the image rule).

### Chapter 8. Rumford: heat without limit
- years: 1798; 1799, 1801, 1804 Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): add 1785 (Fordyce's one experiment, read 28 April), 1787 (the first weighings at Munich, winter), 1796 (12 July: the gift to the Royal Society), 1797 (the gunpowder paper that names Lavoisier); 1798 is the date of reading (25 Jan.), and the year of the Munich work is not printed; Davy's letter to Beddoes, April 1798; 1800 to 1802 (the Royal Institution; Rumford leaves England on 9 May 1802); 1803 (Geneva); the paper of 1804 was read on 2 Feb. 1804 (the print), not 3 Feb. (Rumford's later text); 1805 (the marriage, 24 Oct. by Rumford's letters, 22 Oct. by Guizot); 1809 (the separation); 1814 (Rumford's death); 1850 (Joule reads the data of 1798).
- question: Can a body give heat without end, and does heat have weight? Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): the question stays. The 1798 paper asks "What is heat?" and argues; "inexhaustible" rests on one run of 2 hours 30 minutes and on repeats of the first experiment that the paper does not count; the paper of 1799 writes "I cannot help entertaining doubts" of the substance and does not "conceive it to be sufficiently proved"; the null result of 1799 is a claim about the balance (1/700000 measured, "one millionth part" would "certainly" be found), with no scatter and no count of repeats printed.
- persons: core: Rumford. supporting: Davy. brief: Marie-Anne Lavoisier. Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): ties-only or named persons added: Banks, Blagden, Pictet, Saussure, Senebier, Leslie, Berthollet, Beddoes, Davies Giddy (Gilbert), Garnett, Young, Underwood, the Elector Karl Theodor, Fordyce, Crawford (use of work), Joule (reads the data in 1850), Sarah Thompson (daughter), Gregory Watt. Whole-life sheets of Rumford and Davy and the sheet of Marie-Anne Paulze Lavoisier (Madame de Rumford) 1796 to 1836 are in `LIVES.md` (chapter 8 persons). Public-domain portraits: Rumford (Gainsborough 1783, Bozio, Kellerhoven), Davy (Lawrence 1821, Pickersgill); none of Marie-Anne as Countess Rumford.
- fields: physicist of heat; cross-over: none Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): the entry stays. The tie with Davy is employment (letters and a minute); no shared paper or shared experiment was found.
- main results: (1) The boring experiment of 1798 [measured finding; no ratio of work to heat is printed]. (2) The weight of heat, 1799 [measured finding, null result]. Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): (1) read 25 Jan. 1798 (a Thursday); water 18.77 lb boils at 2 h 30 min; the heat count is 15.2 + 10.37 + 1.01 = 26.58 lb of ice-cold water through 180 degrees (the water row is 15.625 by computation, the total 27.00); dust 837 grains, "1/948" (946.1 computed); no loss of heat counted; no work, no ratio; the figure 1034 foot-pounds is Joule's computation of 1850 from Watt's 33,000 foot-pounds a minute (1034.61; 1018.5 with 27.00; Joule's own value 772). "37 lb. 7 oz. Troy = 181920 grains" (p. 93, image) is 31 lb 7 oz (37 lb 7 oz is 216480 grains); 188060 grains for 26.58 lb against 186060; 824 against 829. (2) read 2 May 1799; first run of winter 1787 gave a gain of 1/35904 (0.134 grain); final design with thermometers; "(32 + 140) 162" is 172 and "60 short of boiling" is 50 (40 with 172). (3) add: the paper of 1804 (the standard interval, the 10000-part budget, the conditional statement of what heat is, the argument against an exchange of caloric).
- main authors: Rumford
- inputs, parallels, tests: Davy's essay of 1799 (ice rubbed on ice; qualitative). Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): the ice story joins two experiments: Experiment II (p. 16) rubs ice on ice in air; Experiment III (pp. 18 to 20) is a clock-work wheel on a metal plate in an exhausted receiver and does not rub ice. Beddoes (p. 212, written by the editor) says Davy's letter of April 1798 and his answer, which told Davy of Rumford's paper; the Addenda (misprinted p. "179", unsigned) say the experiments were made "long before the publication" of Rumford's paper. No document dates the experiments, and the order of first printing between Rumford and Davy is not claimed (source 5 not reached). "Davy withdrew the essay" is a wish reported at third hand (John Davy 1836 p. 80). Add: Fordyce 1785 (one experiment; the words "latent heat" are Rumford's), Crawford's rule and p. 321 (not opened), Joule 1850 pp. 61 to 63, Leslie and the Edinburgh Review (July 1804), Lavoisier named in the paper of 1797.
- results: A:Rumford:P1.R1-R2, A:Rumford:P2.R1, A:Rumford:P3.R1 Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): P1.R1 confirmed on the images with the flags above; P1.R2 confirmed ("inexhaustible", "material substance", "MOTION" on p. 99), no number of work against heat; P2.R1 supported with a correction of wording (two figures, 1/700000 measured and "one millionth part", both about the balance); P3.R1 confirmed on the images (pp. 112 to 124), and the paper holds more than the entry says.
- depends on: 3, 7
- visitor tie: Rumford engages Davy for the Royal Institution, 1801 (map, type H). Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): the documents are type D (Rumford's letter and the minute of 16 Feb. 1801; Davy's letters of 31 Jan. and 8 Mar. 1801), printed in Bence Jones 1871 (H) and John Davy 1836 (R); the originals were not opened. Davy came on 11 March 1801; his first lecture was on 25 April 1801 (a Saturday; Bence Jones prints "Tuesday"). The usual story that Beddoes or Giddy recommended Davy to Rumford is not supported by a document. A second tie for the chapter: Rumford and Marie-Anne Lavoisier (marriage 24 Oct. 1805; the separation of 30 June 1809 rests on one source; no document says "divorced").
- gives: the question "heat or motion", to chapters 13 and 15. Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): keep. The chapter joins chapter 7 at the Traité of 1789 (caloric, with Lavoisier's own warning that "simple" is provisional) and at Marie-Anne, who is the translator and engraver there. To chapter 15: the figure 1034 is Joule's, not Rumford's. To chapter 13: Rumford's "MOTION" of 1798 has no mechanism; the vibration of 1804 is a condition ("an hypothesis of ancient date"); Davy's "repulsive motion" of 1799 and his later books (1802, 1812) are the other statements.
- sources: OCR (Rumford 1798). NO: Rumford 1799 and 1804, Davy 1799. Corrected by step 6 (2026-12-12; `CH08-PLAN.md`): IMG now: Rumford 1798 pp. 80 to 102 and Tab. IV (all); Rumford 1799 pp. 179, 181, 182, 185 to 188, 193, 194 (9 of 16); Fordyce 1785 pp. 361 to 364; Joule 1850 pp. 61 to 64; Rumford 1804 pp. 77, 83, 93, 96, 97, 112, 122, 124, 139 to 141, 144, 145, 151, 155 to 157, 170, 175, 177; Davy's essay pp. 5, 12 to 22, 27, the Addenda (leaf 226) and pp. 211 to 212; the lives: Bence Jones pp. 317, 318, 320 to 322, John Davy pp. 69, 71, 72, 79, 80, 133, Ellis pp. 548, 560, 564, 566, Guizot p. 418, Grimaux pp. 333 to 334. Not opened: source 5 (Bibliothèque britannique, Nicholson's Journal, the Annales de chimie notice, Scherer: first printings and translations), the Moniteur, Crawford's Treatise 1788 p. 321, the originals of the letters of Davy and Rumford, the minutes of the Royal Institution, the civil act of the marriage.

## Part II. Atoms by weight and by volume (1800 to 1840)

### Chapter 9. Dalton: gases, vapours and the weights of atoms
- years: 1801; 1800, 1802, 1803, 1805, 1808, 1809, 1810, 1834 Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): 1801 stays the first year (the three essays were read on 2, 16 and 30 Oct. 1801, all Fridays). Add 1794 (Dalton elected to the Manchester Society, 3 Oct.), 1804 (the notebook experiments of 6 Aug.; Thomson's visit of 26 Aug.), 1807 (Thomson's sketch), 1822 (Dalton and Gay-Lussac meet, 8, 14 and 15 July), 1837 (Joule's lessons end, 18 Apr.). Dates of reading: Gay-Lussac 31 Jan. 1802 (a Sunday); Dalton on the atmosphere 12 Nov. 1802; Henry 23 Dec. 1802; Dalton on diffusion 28 Jan. 1803 (image; not 13 Jan.); Dalton on absorption 21 Oct. 1803; Dalton's first lecture at the Royal Institution 22 Dec. 1803. 1805 is the year of printing of the papers of 1802 and 1803; the table of p. 287 cannot be the text read on 21 Oct. 1803 unchanged.
- question: Why do gases mix, and what do the mixing rules say about the particles? Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): the question stays. The four principles at the head of the paper of 1801 (pp. 536 to 537) say that the pressure on a particle comes only from particles of its own kind and put the cube hypothesis of the expansion in principle 4; the words "partial pressure" and "Dalton's law" are not on the pages read, and not in the OCR of Part I of 1808.
- persons: core: Dalton, Gay-Lussac. supporting: Henry, Davy, Charles. brief: Thomson (Thomas). Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): named or ties-only persons added: William Henry (17 rows) and Thomas Henry (proposer of Dalton, 3 Oct. 1794), Berthollet and Laplace (named by Gay-Lussac, p. 140), Biot and Humboldt (Gay-Lussac's ties), Arago (judgement of 1852), Priestley, Lambert (through Saussure and Pictet), Robison, Watt and Southern (the comparison with chapter 4), Gough, Joule (visitor tie). Whole-life sheets of Dalton (56 rows) and Gay-Lussac (29 rows) and the rows of the Henrys, Charles, Thomson and Davy are in `LIVES.md` (chapter 9 persons). Public-domain images: Dalton (Worthington after Allen), Gay-Lussac (Delpech), the print of Charles and Robert (1783); the Commons file `Jacques Charles.jpg` may show Amontons and is not used; no public-domain portrait of William or Thomas Henry was found.
- fields: chemist, physicist of heat; cross-over: the weights of atoms come out of measurements on gases and steam (Dalton's papers of 1802 and 1805). Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): the entry stays. The weights are not derived in the paper of 1805: it prints no composition, no derivation and no source for the 21 numbers.
- main results: (1) Partial pressures and the table of the force of steam, read 1801 [model of the time; measured finding]. (2) Equal expansion of gases by heat: Dalton, read October 1801; Gay-Lussac, read 31 January 1802 [measured finding]. (3) The first tables of relative weights, 1805 and 1808, with the rule of simplest combination [regularity with no derivation; definition of the time]. Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): (1) The four principles are at pp. 536 to 537; the table of the force of vapour is printed from -40 to 325 F and was measured from 32 to 212 F (pp. 555, 558); 103 differences between a printed number and its recomputation, none changes a verdict. (2) Dalton: 1000 parts at 55 degrees become 1325 at 212 degrees (1321 + 4 for glass); the intervals of p. 599 add to 155, not 157; the zero of heat is 1547 degrees below freezing from the rounded ratio 10:11 (1573.4 from the exact ratio); only air numbers are printed, the other gases were wet. Gay-Lussac: 100 become 137,50 (0.375); 80/213,33 and 100/266,66 are both 3/8 when the first digit is read as 2. The two papers do not name each other; Dalton 1808 names Gay-Lussac five times (OCR). Charles: one document, Gay-Lussac p. 157 ("depuis 15 ans"); 1787 is a count back, not printed. (3) The printed table (21 entries, p. 287) has no composition, no derivation and no "atom"; 1805 to 1808: oxygen 5.5 to 7, azote 4.2 to 5, sulphur 14.4 to 13 (the only fall); no sentence of Part I says why a weight changed; Plate IV has 17 of 17 sums equal. Add: the paper of 27 June 1800 (a thermometer shows 2.1 degrees; the 50 degrees is an unstated step).
- main authors: Dalton, Gay-Lussac
- inputs, parallels, tests: Henry's law of absorption (1803); multiple proportions (printed 1805); heating of air by compression (read 1800). Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): Henry's pressure law rests on at least 50 experiments, up to 3 atmospheres, none printed; Dalton p. 280 credits Henry ("before either he or I had formed any theory") and Henry p. 33 (image) writes "my friend Mr. Dalton suggested" the residues; Dalton's cube rule fits 3 of 6 of Henry's gases (about 3 per cent for oxygen, azotic gas, hydrogen) and misses nitrous gas (+35 per cent), carburetted hydrogen (-62 per cent) and carbonic oxide (+29 per cent). Two proportions of nitrous gas, 36 and 72 per 100 of air (p. 250), with the factor 2; the 1805 text does not use the words "multiple proportions". The notebook table of 6 Sept. 1803 (14 entries, oxygen 5.66) is the early table; Thomson's journal of 26 Aug. 1804 has oxygen 6.5; Thomson 1807 has oxygen 6.
- results: B:Dalton:R1-R10, B:Gay-Lussac:R1 Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): R4 confirmed with a change of range (printed -40 to 325 F, measured 32 to 212 F); R6 confirmed for the two proportions of p. 250, the words "first case of multiple proportions" not tested; R7 confirmed on the image (21 names, 21 numbers, the order); R8 confirmed as Dalton's text and partly refuted by Henry's numbers (3 of 6 gases); R9 and R10 confirmed on Part I of 1808 (seven rules, p. 214; Plate IV, 17 of 17 sums equal); the Henry row confirmed for the pressure law. R1 and R2 confirmed with the flags above (the figures 1325, 155 against 157, 1547 and 1573.4); R3 is stated on pp. 538 to 550 with no derivation of the pressure from the particle model.
- depends on: 1, 3, 4, 5, 6
- visitor tie: Joule has lessons from Dalton, 1834 to 1837 (map, type H). Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): Joule's lessons from Dalton lasted from 1834 to 18 Apr. 1837 (a Tuesday; Reynolds 1892 p. 27, from the diary of B. A. Joule; type H, OCR; two parties act); Reynolds writes that it would be "perhaps going too far to infer" that Joule took his method from Dalton, and Joule's own words were not found. Other ties found: Dalton and Davy (the rehearsal of the first lecture at the Royal Institution, 10 Jan. 1804, Dalton's letter, type D); Dalton and Gay-Lussac (8, 14 and 15 July 1822, Dalton's own journal, one party); Dalton and William Henry (each credits the other in print, 1803); Dalton and Thomson (the visit of 26 Aug. 1804, type R; letters of 1809).
- gives: atomic weights that are not fixed, to chapters 10, 12 and 21; steam pressures, to chapter 14. Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): keep. The weights are not fixed: oxygen 5.66 (notebook, 6 Sept. 1803), 6.5 (Thomson's journal, 26 Aug. 1804), 5.5 (1805), 6 (Thomson 1807), 7 (1808). To chapter 10: Gay-Lussac's combining volumes, read 31 Dec. 1808 (a Saturday), and Dalton 1808 (pp. 9, 11 to 12, 19, 127, 158) on Gay-Lussac's expansion. To chapter 14: a table of the force of steam that is measured over 32 to 212 F and printed over -40 to 325 F; it is 2.63 times Robison's at 40 F, within 4.1 per cent of Watt's Table IV from 213 to 268 F.
- sources: IMG (Dalton's table of 1805, p. 287; Gay-Lussac 1802, pp. 157 and 174 to 175). OCR for the other rows. No publication by Charles was found. Corrected by step 6 (2026-12-12; `CH09-PLAN.md`): IMG now: Dalton 1801 pp. 535 to 550, 571 to 574, 594 to 602; Dalton 1800 pp. 515 to 526; Gay-Lussac 1802 pp. 137 to 175 (every page); the Memoirs 2nd series vol. 1 (1805) pp. 259, 271, 272, 274, 275, 277, 279, 280, 286, 287; Henry 1803 pp. 33 and 36; Dalton 1808 Part I pp. 213 to 220 and Plate IV; Arago pp. 2 and 9. OCR for the other rows (Dalton 1808 on Gay-Lussac; Roscoe and Harden 1896; Thomson 1830, 1807, 1810; W. C. Henry 1854; Roscoe 1895; Reynolds 1892). Not opened: any text of Charles, the third edition of Thomson's System (1807), the managers' minutes of the Royal Institution, the register of the Friends, the civil record of Gay-Lussac, Davy 1812 and 1826, Higgins, Richter, Proust, the periodical notices of Dalton's papers.

### Chapter 10. Volumes and molecules
- years: 1808; 1811, 1814, 1819, 1821 Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): 1808 stays the first year: the memoir was read on Saturday 31 Dec. 1808 at the Société philomathique, not the Institut (page image of the first printing, Arcueil tome 2, p. 207). 1811: the essay is in the number of July 1811, no day printed. 1814: the second memoir was sent in Jan. and printed in Feb. 1814; Ampère's letter is in the volume dated 30 Apr. 1814 (a Saturday; the letter is undated). **1819 is not found as a date of Avogadro's paper**, which was read at Turin on Wednesday 14 Feb. 1821 (p. 1, image); 1819 is the date of the Dulong and Petit memoir (read Monday 12 Apr. 1819, chapter 12), of a memoir of Berzelius (May 1819), of an Avogadro paper at Pavia and of his pension (18 Sept. 1819); 14 Feb. 1821 is 674 days after 12 Apr. 1819. Add 1805 (Humboldt and Gay-Lussac, read Monday 21 Jan. 1805), 1809 (print of the memoir; list of members 7 June 1809; Berthollet's gift to Dalton; Thomson's letter 13 Nov.), 1810 (Dalton Part II; Berthollet to Berzelius 28 Sept.), 1812 (Davy's Elements), 1813 (Avogadro on Berzelius 30 Sept.; Wollaston 4 Nov.), 1822 (the decree of 24 July that suppresses Avogadro's chair), 1826 (Davy's discourse), 1911 (Guareschi, type H).
- question: Do equal volumes of gases hold equal numbers of particles? Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): the question stays. The memoir of 1808 does not state it: no sentence of the memoir (pp. 207 to 234) or of its abstract says that equal volumes hold equal numbers of molecules or atoms (none printed, in the pages read). Dalton states the inference only as a condition (Part II, p. 556). Avogadro states it in 1811 as "l'hypothèse qui se présente la première ... et qui paroît même la seule admissible" (p. 58) and calls it "notre hypothèse"; the essay does not use the words "atome" or "particule".
- persons: core: Gay-Lussac, Avogadro. supporting: Ampère, Berthollet, Berzelius, Humboldt. brief: Plana, Botto. Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): named or ties-only persons added: Dalton (reader and rejecter, 1810), Davy, Thomson (Thomas), Delamétherie (editor of the Journal de physique), Thénard, Biot, Arago, Dulong and Petit (date only; chapter 12), Wollaston, Cuvier (judgement), Mollet, Higgins (named by Wollaston), Faraday (journal, source only), Guareschi (type H). Whole-life sheet of Avogadro (31 events) and the rows of Ampère (19), Berthollet (new rows), Berzelius, Humboldt (11), Plana (6), Botto (6) and the new rows of Gay-Lussac are in `LIVES.md` (chapter 10 persons). Public-domain images: `ch10/img/MANIFEST.md` (13 files); the British Museum file of Gay-Lussac (CC BY-NC-SA) and the DPLA portrait of Avogadro (no date) are not used.
- fields: chemist, physicist of heat; cross-over: none Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): the entry stays.
- main results: (1) Gay-Lussac's law of combining volumes, read 31 December 1808 [regularity with no derivation]. (2) Avogadro's hypothesis and the molecular masses from gas densities, 1811 [model of the time; derivation]. Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): (1) Confirmed. The rule is stated at pp. 208 ("rapports très-simples"), 218 ("de 1 à 1, de 1 à 2, ou de 1 à 3") and 233 ("1 ou 2 ou au plus 3"); 16 pairs of volumes, about 12 printed as whole-number ratios and 6 with a deviation; no temperature, pressure or purity is printed. The paper of 1805 has the one ratio 100 : 199.89 and no general rule. (2) Labels by step: the hypothesis (p. 58) [model of the time; a plausibility argument, no equation]; the masses (pp. 59 to 60: 1.10359 / 0.07321 = 15.074; 0.96913 / 0.07321 = 13.238) [derivation with data of other persons]; the division of the molecule (pp. 60 to 62, not p. 76) [model of the time; no independent test]; the second memoir of 1814 [derivation with a hypothetical gas for each solid]. The printed masses are 3.9 to 5.0 per cent below the modern ratios for 7 bodies (script `code/ch10/ch10_modern_masses.py`, IUPAC table 2023) [comparison by this book]. Two printing errors: "13 + 5" (p. 64) and "92,02" for 95,02 (p. 65).
- main authors: Gay-Lussac, Avogadro
- inputs, parallels, tests: Ampère's letter to Berthollet (1814); Berzelius's tables of atomic weights; Dalton's rejection in print (1810). Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): Ampère's letter is undated and prints no weight and no density; a footnote of p. 47 names "Avogrado" and says Ampère learned of his work after he wrote his own. Berzelius's table of May 1814 (oxygen = 100) equals Avogadro's numbers rescaled within 0.03 to 3.1 per cent, phosphorus (26 per cent) excepted, and names neither man; the tables of 1818 and 1819 are not read. Dalton 1810 rejects the exactness of the rule, not the near simple ratios, and states the inference to atoms only as a condition; he prints 112 where the memoir prints 108.9 (111.54 and 112.00 recomputed) and "1.97" for hydrogen to oxygen. Add: Davy 1812, Wollaston 1814, Thomson 1810 and 1817, Davy 1826, Cuvier's report.
- results: B:Gay-Lussac:R3, B:Avogadro:R1-R4 Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): Gay-Lussac R3 confirmed with the flags above. Avogadro R1 confirmed at p. 58; R2 confirmed; R3 confirmed at pp. 60 to 62; R4 (1814) now read: no table in the memoir; arsenic is printed 89 where its data give 84.35.
- depends on: 9
- visitor tie: none found. Step 5 found no tie of Avogadro to a core person. Search in step 6: Gay-Lussac and Berthollet at Arcueil. Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): found, as a place. Gay-Lussac and Berthollet are on three printed lists of the Society of Arcueil (1807 and 1809, page images; 1817, OCR), and Berthollet wrote to Berzelius on 28 Sept. 1810 (a Friday) that the Society "se réunit chez moi à Arcueil" (page image). "Friends at Arcueil" is type R only (Arago 1852; Cuvier 1824). No letter between the two men was found. Also found: Berzelius thanks Berthollet, early 1811, for the Arcueil volumes and writes that Gay-Lussac's gas determinations "m'ont aidé considérablement"; Dalton had the same gift in autumn 1809. Avogadro: no tie found with Gay-Lussac, Dalton, Ampère, Berzelius or Berthollet; one judgement in print by Ampère (1814) names him.
- gives: two rival sets of atomic weights, to chapters 12 and 21. Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): keep, with a change: the later report tabulates nine sets in three standards (hydrogen = 1, oxygen = 100, oxygen = 10), not two. To chapter 12: Dalton and Berzelius, and the Dulong and Petit memoir of 12 Apr. 1819. To chapter 21: the later use of the numbers; Guareschi (1911) says the law was disregarded for 40 to 50 years and cited under Ampère's name (type H); Cuvier's report after 6 Nov. 1822 names Proust, Dalton, Wollaston and Gay-Lussac and not Avogadro.
- sources: OCR (Gay-Lussac 1809, Avogadro 1811). NO: Ampère 1814. Corrected by step 6 (2026-12-12; `CH10-PLAN.md`): IMG now: Gay-Lussac 1809 pp. 207 to 234 (every page) and pp. 252 to 253; the abstract in the Nouveau Bulletin (March 1809); Dalton Part II pp. 274 to 275, 556, 557, 559, 560; Avogadro 1811 pp. 58 to 76 (every page); Avogadro 1814 pp. 131, 133, 135, 136, 155, 156; Ampère 1814 (the page of the footnote, p. 47); Berzelius 1814 pp. 362 to 363; Avogadro 1821 pp. 1, 11, 12, 49, 51, 52, 53, 64, 78, 88, 95, 126, 135; the decree of 24 July 1822. OCR for the rest. Not opened: Gay-Lussac's reply to Dalton (not found), Annales de chimie tome 53 (1805), Berzelius's Essai of 1819 and his tables of 1818 and 1819, the later letters of Berthollet and Berzelius, Avogadro 1821 beyond p. 95, the civil record of Gay-Lussac.

### Chapter 11. Sound and the two specific heats of a gas
- years: 1816; 1802, 1807, 1812, 1813, 1819, 1821, 1823 Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): add 1687 and 1726 (Newton), 1738 (the Académie's measurement), 1806 (Gay-Lussac's paper read Mon. 15 Sept. 1806, printed 1807), 1811 (the prize question, Mon. 7 Jan. 1811), 1822 (the Bureau des longitudes experiment, Fri. 21 and Sat. 22 June 1822; Laplace's note); 1807 is the print of a paper read in 1806; 1812 has three dated acts (Gay-Lussac read Mon. 20 Jan. 1812; deposit claimed by Delaroche and Bérard 3 Feb. 1812; Clément and Desormes submitted Sept. 1812) and no date of the award (before the cahier dated 31 Jan. 1813, inference); 1819 is the month of a print (Nov. 1819); the chapter ends in April 1823.
- question: Why is sound faster than Newton's formula says? Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep; the numbers: Newton 968 ft/s (1687), 979 then 1088 and 1142 (1726); measured 173 toises = 1038 pieds = 337.18 m/s (1738) against Newton's 282.42; Laplace's theorem gives 345.35 printed (345.89 computed) in 1816 and a gap of 3.174 m in 1823.
- persons: core: Laplace, Gay-Lussac. supporting: Poisson, Biot, Delaroche, Bérard, Clément, Desormes, Welter. Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep core and supporting. Add as named or in ties: Newton, Cassini de Thury, Arago, Prony, Bouvard, Mathieu, Humboldt, Berthollet, Lavoisier, Crawford, Canton, Lagrange, Euler. Welter is named only in two prints that are not his (Laplace 1822, p. 268; Poisson 1823, p. 10). No portrait found of Desormes, Clément, Delaroche, Bérard or Welter.
- fields: physicist of heat; cross-over: none Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep.
- main results: (1) Laplace's theorem on the speed of sound, stated 1816, derived in Mécanique céleste, book XII, 1823 [exact theorem inside the caloric model; the adiabatic condition]. (2) Laplace's number for the speed of sound from the measured ratio of the two specific heats (1.354; 1.3748) [derivation with data of other persons]. Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep (1) and (2) with: "adiabatic" is not Laplace's word (the premise is that c + i and u stay constant in one vibration); 1,354 is Laplace's calculation from two readings of Clément and Desormes, whose print has no ratio; 1,3748 is the mean of four experiments of Gay-Lussac and Welter communicated to Laplace (Annales 20, p. 268); the sheet prints 1,3750 (p. 97) and 1,3748 (pp. 126 to 127); 1816 gives the ratios 1.5 and 1.4254.
- main authors: Laplace Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep; add Poisson 1823 (k = 1,3492; 331.97 against the observed 340.89 m/s) as a parallel derivation.
- inputs, parallels, tests: the ratio measured by Clément and Desormes (1819) and by Gay-Lussac and Welter; Gay-Lussac's expansion into an empty vessel (1807); specific heats of gases by Delaroche and Bérard (1813), 0.267 for air; Poisson's development; Laplace's caloric theory of gases (1821). Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): (a) no print gives the ratio of Clément and Desormes or of Gay-Lussac and Welter; (b) Gay-Lussac 1807 was read 1806; equal fall and rise in two 12-litre flasks; not a proof of no temperature change in a vacuum; (c) 0.2669 is the specific heat of air per weight against water, not a ratio; (d) Poisson: a fitted k = 0,4254 (read Mon. 17 Aug. 1807, printed 1808) and k = 1,3492 (1823); Biot 1802 k = 0,2869 (fructidor an X); (e) Laplace 1821 derives the laws of Mariotte and Gay-Lussac; sound is not named.
- results: A:Laplace:P2.R1-R3, A:Laplace:P3.R1, A:Laplace:P4.R1-R3, B:Gay-Lussac:R2, B:Gay-Lussac:R4
- depends on: 1, 7, 9
- visitor tie: none found. Search in step 6: Laplace and Berthollet; Gay-Lussac and Welter's experiment for Laplace. Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): none of the kind of chapter 12. Documented: Gay-Lussac with Laplace and Berthollet at Arcueil, 1806 (his print p. 184); Laplace and the Bureau's commission, 1822 (Arago p. 211; Laplace p. 268). Welter in no joint act.
- gives: the ratio of the specific heats and the value 0.267, to chapters 13, 15 and 17. Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): keep; the numbers handed on: 0.2669 per weight, the per-volume table (0.9033 to 1.5530), the ratio as printed by Laplace (1,3748; 1,3750; 1,354; 1.5; 1,4254) and Poisson (1,3492), the data of Clément and Desormes (28.40 litres, 766.5 mm, 13.81 mm, 3.611 mm).
- sources: IMG (Laplace 1816, pp. 239 and 240). OCR (Mécanique céleste, book XII, pp. 96 and 97; the derivation pages were not seen). NO: Delaroche and Bérard 1813, Clément and Desormes 1819, Poisson. Corrected by step 6 (2026-12-12; `CH11-PLAN.md`): all four reports read on page images (see `CH11-PLAN.md` section 1); the NO list is closed.

### Chapter 12. Dulong and Petit: the heat of atoms
- years: 1817; 1815, 1818, 1819, 1829, 1830, 1838 Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): 1817 removed for the prize memoir (title page of tome 7 only; no document of 1817): first paper read Mon. 29 May 1815; report Mon. 2 Mar. 1818; prize Mon. 16 Mar. 1818; printed Feb. to Apr. 1818. Added: Berzelius in Paris from Mon. 24 Aug. 1818; letter Mon. 1 Mar. 1819; memoir of 12 Apr. 1819 (Mon.); Petit died Wed. 21 June 1820; Biot's notice Thu. 15 Feb. 1821; Dulong elected Mon. 27 Jan. 1823; ordinance 9 Oct. 1823; memoir of 1829 headed 18 May 1828 (a Sunday); funeral Fri. 20 July 1838; table of 1838 read Mon. 19 Nov. 1838. The plan has 9 episodes.
- question: Does each atom hold the same heat?
- persons: core: Dulong and Petit. supporting: Berzelius, Arago. Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): the lives report adds whole-life sheets for Dulong and Petit and new rows for Berzelius (1818 to 1819) and Arago. Named or ties only: Berthollet, Gay-Lussac, Thénard, Biot, Hachette, Magendie, Ampère, Fourier, Prony, Girard, Dalton, Hess, Laroche and Bérard. No image was searched.
- fields: physicist of heat, chemist; cross-over: a heat measurement corrects the chemists' atomic weights (the memoir of 12 April 1819). Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): the cross-over as worded is not supported: the memoir prints no correction of a named weight; 12 of its 13 weights equal the weights of Berzelius's Essai (1819) divided by 100 and multiplied by 1, 3/4, 1/2, 1/3 or 1/4 within 0.22 per cent (platinum does not fit). The chapter writes that a heat measurement chose among multiples of Berzelius's weights.
- main results: (1) The comparison of the mercury and air thermometers and the law of cooling, 1817 [measured finding]. (2) The table of 1819 and the law of atomic heats [measured finding; regularity with no derivation]. (3) Dulong's specific heats of gases, 1829 [measured finding]. Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): (1) year 1818, not 1817; mercury minus air at 300 degrees 8 1/3 (1815), 8.23 (1816), 7.30 (1818); the law in vacuum V = m a^θ (a^t - 1), a = 1.0077 (computed 1.007665); seven laws pp. 364 to 366 with printed errors. (2) one table of 13 simple bodies on p. 403 (platinum product 0,3740 against c x w = 0.350424); products mean 0.37528, spread 4.13 per cent; the law on p. 405 says "exactement"; no table at two temperatures, so "specific heats rise with temperature" is not in this memoir (it is in the prize memoir, iron p. 148). (3) k = 1,421 for air, 1,405 to 1,409 for hydrogen; the law of p. 156 is conditional; the memoir has 47 pages (113 to 159); the printed date 18 May 1828 is a Sunday.
- main authors: Dulong and Petit
- inputs, parallels, tests: Petit's use of vis viva for machines (1818); Arago and Dulong on steam to 24 atmospheres (1830). Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): Petit 1818 (Annales 8, pp. 287 to 305): 17 and 72.2 kg m (4.25 times); the report of 1830 (Annales 43, pp. 74 to 110) prints no author name; 23.934 atmospheres at 224.15 degrees. Added: Berzelius and Dulong on water (Annales 15, 1820), the Essai of Berzelius (1819), Dulong's note of 1838. Delaroche and Bérard and the ratio k come from chapter 11 (not yet integrated).
- results: B:Dulong:R1-R7
- depends on: 7, 9, 10, 11
- visitor tie: Berzelius and Dulong measure the composition of water together, 1819 (map, type D). Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): confirmed as a tie of type D, with limits: letter of Mon. 1 Mar. 1819 (Reseanteckningar p. 185, page image): "i sällskap med Dulong", "Detta gaf oss anledning"; place (Arcueil) and addressee (C. Palmstedt) are inferences; the water work does not enter any of the 13 weights of the table of 1819.
- gives: a rule that fixes atomic weights, to chapter 21; a product that is not constant, to chapters 28 and 38. Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): the memoir offers the law as a possible check on analysis (p. 406, a promise); "a product that is not constant" is not in the record of this chapter.
- sources: IMG (the table p. 403 and the law p. 405). OCR for the other rows. Corrected by step 6 (2026-12-12; `CH12-PLAN.md`): IMG now: Petit and Dulong 1819 pp. 395 to 413 and 429; the prize memoir (head, notices pp. 322 to 324, the seven laws, key pages); Dulong 1829 key pages; the report of 1830 pp. 74 to 75, 88 to 91, 108 to 109; Petit 1818 pp. 287, 293, 294; Berzelius and Dulong 1820; Arago's speech pp. 582 to 583; Biot's notice; Berzelius's letters pp. 169, 181, 185, 190. OCR only: the Comptes rendus of 1838 and most other pages.

## Part III. The motive power of heat (1824 to 1865)

### Chapter 13. Carnot and Clapeyron: the motive power of fire
- years: 1824; 1800, 1811, 1818, 1819, 1832, 1834, 1878 Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): 1824: on sale Sat. 12 June 1824, presented to the Académie Mon. 14 June, verbal account by Girard Mon. 26 July (minutes, page image; Hertz says 28 July). 1832: Carnot died Fri. 24 Aug.; Clapeyron's memoir was sent ("adresse") to the Académie on Mon. 31 Dec. 1832 (Procès-verbaux, page image; not "read"). 1834: the print, cahier XXIII (no year on any leaf of the scan). 1878: letter Sat. 30 Nov., presentation Mon. 16 Dec. Add 1801 to 1815 (Trevithick, Woolf), 1819 (Clément's memoir at the Académie, 16 and 23 Aug.), 1820 to 1831 (Clapeyron and Lamé in Russia), 1837 and 1843 (the translations), 1858 (Clapeyron elected Mon. 22 Mar.; Reech and Laboulaye). 1811 is the date of the Institut's prize question (chapter 11), not of a document of this chapter; the Cornish duty "1811 to 1824" has no source in the reports; 1800 is not found.
- question: Is there a largest quantity of work that a given heat can give?
- persons: core: Carnot, Clapeyron. supporting: Trevithick, Woolf, Clément, Lamé, Giddy. brief: Hippolyte Carnot. Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): keep. Named or ties only: Lazare Carnot, Poisson, Gay-Lussac, Welter, Delaroche, Bérard, Dalton, Dulong, Petit, Perkins, Watt, Girard, Navier, Reech, Laboulaye. Whole-life sheets for nine persons in `LIVES.md` from line 2572.
- fields: engine builder, physicist of heat; cross-over: Carnot's book starts from the engines of Watt, Trevithick and Woolf and names them (the book, introduction).
- main results: (1) Carnot's theorem: the motive power depends on the two temperatures only [derivation inside the caloric model; the gap is the conservation of heat]. (2) Clapeyron's equations of 1834: the cycle on the pressure–volume diagram, the function C(t), the relation for vapours [derivation]. (3) Carnot's numbers for the motive power of 1000 units of heat [derivation with data of other persons]. Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): (1) confirmed with flags: the proof rests on the impossibility of perpetual motion (pp. 20 to 22); the caloric model enters at pp. 9 to 10; the conservation of heat is named only in the footnote of p. 37; the print has no "cycle", "réversible" or "second law". (2) confirmed with flags: no equation with T and a latent heat L (1/C x (267 + t) varies 16 to 21 per cent); 267 has no source; 1,115 and 1,106 for water at 100 degrees; four misprints; "first indicator diagram" is not supported (the memoir names no indicator). (3) five numbers: 1,395, 1,112, 1,290, 1,230, 1,212; 1,395 recomputes to 1,3933; the best Cornish engine 195 against 3920 units per kg of coal (1/20).
- main authors: Carnot, Clapeyron
- inputs, parallels, tests: the duty of the Cornish engines, 1811 to 1824 (not in the inventory); Carnot's notes, written before 1832, printed 1878: 2.70 units of heat for one unit of motive power. Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): the Cornish figures (56 and 30 million) have no source in Carnot; the notes (Extrait, pp. 89 to 102 of 1878) carry no date ("after 1824, before 1832" is H. Carnot's statement); 2,70 and 7000 are in the note, **370 (1000 / 2,70 = 370,37) is only in H. Carnot's letter**. Add: Clément's memoir (abstract, Bulletin 1819), Perkins 1823 (35 atmospheres), Petit 1818, Dulong and Petit 1818, Reech and Laboulaye 1858.
- results: C:Carnot:R1-R6, C:Clapeyron:R1-R5
- depends on: 1, 4, 7, 9, 11
- note on depends on (corrected by step 6, `CH13-PLAN.md`): keep; add 12 (Dulong 1829, Arago and Dulong 1830, Petit 1818; the join is provisional). Chapters 11 and 12 are not yet integrated: the plan cites their raw reports.
- visitor tie: Carnot attends Clément's lectures and cites his memoir (map, type D). No tie between Carnot and Clapeyron was found (step 5). Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): changed. The citation is type D: the footnote of p. 98 of 1824 is an act of each man (Clément's unprinted memoir reached Carnot "à la complaisance de l'auteur") and a judgement in print, with no date. "Attends Clément's lectures" is **not decided** (the one document, Baudot MS145 p. 148r, was not opened). The friendship of 1828 is type R (Notice p. 77). No tie between Carnot and Clapeyron: confirmed; Reech and Laboulaye name them together in 1858 (judgements in print).
- gives: Carnot's function, to chapters 16 and 17; the conflict with chapter 15. Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): keep. The print does not call Clapeyron's C "Carnot's function". The undated notes of 1878 go to chapter 15 (the equivalent). Clausius (1850) says he knew Carnot only through Clapeyron and Thomson (chapter 17).
- sources: IMG (Carnot 1824 p. 38; Clapeyron 1834 pp. 173 and 185). OCR for the other rows. NO: the engine reports of Cornwall; step 6 makes this part of the inventory first. Corrected by step 6 (2026-12-12; `CH13-PLAN.md`): IMG now: Carnot 1824 pp. 6, 7, 16, 17, 19 to 22, 24 to 35, 37, 38, 40, 41, 43 to 47, 49, 51 to 54, 57 to 61, 67, 72, 77, 80 to 82, 84 to 88, 96, 98 to 101, 103, 105, 106, 114 to 117; Clapeyron 1834 every leaf (pp. 153 to 190 and the plate); the English and German translations at the places listed in the clapeyron report; the Notice of 1878 pages marked IMG; the Procès-verbaux of 26 July 1824 (p. 118) and 31 Dec. 1832 (p. 173). OCR for the rest. Not opened: Cornish engine reports (Lean, Farey), Baudot, Girard's report, the commissaires' report on Clapeyron, the plate of 1824.

### Chapter 14. Regnault: the numbers for steam
- years: 1840; 1842, 1845, 1847, 1853, 1862, 1870 Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep 1840 (election Mon. 6 July; Gay-Lussac's chair Fri. 11 Dec.); add 1841 (Mon. 12 Apr., Thu. 25 Nov., Mon. 13 Dec.), 1843 (the Commission, April), 1844 (Mon. 1 Apr.), 1851 (Thomson's visit), 1856 (Mon. 1 Sept.), 1871 (Thu. 19 Jan.) and 1878 (Sat. 19 Jan.). 1842 is the print of memoirs 1 to 5 in the Annales (not reached), **not** the year of the Minister's order (no day found; April 1843 for the Commission). 1845: Mon. 15 Dec. (memoirs 8, 9, 10 read; image). 1853: Mon. 18 Apr.
- question: How exact are the gas laws and the steam tables that the engine calculations use? Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep.
- persons: core: Regnault. supporting: Gay-Lussac, Magnus. brief: Izarn. Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep. Whole-life sheets in `LIVES.md` from line 3460: Regnault, Magnus, Henri Regnault, Gay-Lussac (new rows), Izarn and Legrand. Named or ties only: Thomson, Rudberg, Dalton, Biot, Babinet, Roche, Clapeyron, Dumas, Daubree, Debray, Clausius, Rankine, Joule, Mayer. Mendeleev: no tie in a document of the time.
- fields: physicist of heat, engine builder; cross-over: the measurements were ordered by the Minister of Public Works for the calculation of steam engines (title of the Relation des expériences). Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep; the title says "sur la proposition" (tome 1) or "sur la demande" (Comptes rendus 1845, tome 3) of the Commission centrale: no document tells which; the funds came on the proposal of Legrand (1847 pp. 4 to 5, image).
- main results: (1) The coefficient of expansion of air, 0.003665 [measured finding]. (2) The pressure and the latent heat of steam, with the formula 606.5 + 0.305 T [measured finding; regularity with no derivation]. (3) The deviations from Boyle's law and the specific heats of gases (1853, 1862) [measured finding]. Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): (1) confirmed with conditions: two numbers, 0,003665 (series 4, constant volume) and 0,003670 (series 5, free expansion); the five series give 1,36623 to 1,36706 on 1 + 100 alpha (image, p. 73). (2) changed in wording: lambda = 606,5 + 0,305 T is the **total heat** (p. 726, image), fitted to two points (637 at 100 degrees, 666 at 195); the latent heat at 100 degrees is 536,5. Watt's law fails by +29 units (4.6 per cent) and Southern's by -66. The pressure table runs from -32 to 230 degrees (27,535 atm at the top). (3) confirmed with a pair of dates: Mariotte's law in memoir 6 of tome 1 (1847); c_p of air 0,2377, 0,2379, 0,2376 (Mon. 18 Apr. 1853), 0,2375 (1862); tome 3 (1870) gives m = 1,3945 and E = 436 km 08.
- main authors: Regnault
- note on main authors (corrected by step 6, `CH14-PLAN.md`): keep; add Magnus, Izarn, Descos.
- inputs, parallels, tests: the comparison of thermometers; the specific heat of water; the density of mercury. Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep; with pages: crystal 300 = 294,61 air degrees (p. 239) against Dulong and Petit's 292,70 (p. 192); the litre of air 1,293187 g (0,49 per cent below Biot and Arago); the mercury dilatation (p. 328); Watt's table of 1781 recomputed; Dulong and Arago's point no. 30 against the table (3,2 or 3,9 per cent); Clapeyron's 267 against 272,851 (-2.14 per cent).
- results: C:Regnault:R1-R14
- note on results (corrected by step 6, `CH14-PLAN.md`): R1 to R5 air (memoirs 1 to 5), R6 and R7 Mariotte's law (memoir 7 OCR only), R8 to R10 steam, R11 and R14 gases; R12 and R13 (tome 2, other vapours) are surveyed by contents only.
- depends on: 1, 9, 11, 12
- note on depends on (corrected by step 6, `CH14-PLAN.md`): keep; add 4 (Watt's table, Southern's law) and 13 (Carnot and Clapeyron named in 1853, 1862 and memoir 8).
- visitor tie: Thomson works in Regnault's laboratory in Paris, 1845 (map, type H). Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): kept, with a limit: Thomson's letters (type D, 3 Mar. computed from "On Monday"; work from 15 Mar. to about 7 May 1845; visit June to Aug. 1851); no word of Regnault in 1847; Dumas 1881 names Thomson (type R). Not written as "Thomson studied under Regnault".
- gives: the data for chapters 16, 17, 18 and 20. Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): keep; add chapter 15 (E = 436 km 08 against Mayer 365 and Joule 425), 21 (Regnault 1840 to 1841, not reached) and 25 (Mendeleev, date only). Chapter 17 reads Clausius p. 377 (0,003665) and Rankine (1/0,00364166).
- sources: IMG (tome 21, pp. 73 and 726). OCR for the tables. NO: the first prints of 1842 and 1853. Corrected by step 6 (2026-12-12; `CH14-PLAN.md`): IMG now: tome XXI pp. 3, 5, 6, 13, 16, 24, 69, 73, 84, 100, 109, 115 to 117, 153 to 162, 192, 208, 209, 237, 239, 272, 273, 301, 327, 328, 329, 418 to 425, 598, 635, 638, 726 to 728, 742 to 745, 748; tome XXVI pp. iii to x, 100 to 108, 298, 303, 311, 313; the Comptes rendus of 1844 p. 538 and 1853 pp. 679, 683, 685, 689; tome 3 pp. 574, 678, 679. OCR for the rest. NO: the Annales of 1842, 1844 and 1845; Regnault 1840 to 1841; the plates (the BHL scans carry CC BY-NC: text only).

### Chapter 15. The equivalent of heat
- years: 1842; 1839, 1841, 1843, 1845, 1847, 1848, 1850, 1851, 1858, 1878 Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep all. Dates with weekday: Tue. 31 May 1842 (issue of Mayer's paper, image); Mon. 21 Aug. 1843 (Cork); before Wed. 17 Sept. 1845 (Mayer's pamphlet); Fri. 23 July 1847 (Helmholtz); Mon. 16 Oct. 1848, Mon. 22 Jan. 1849, Mon. 12 Nov. 1849 (Comptes rendus); Thu. 24 Jan. 1878 (Joule); Wed. 20 Mar. 1878 (Mayer's death). Add 1840 (Thu. 17 Dec., Joule's abstract), 1849 (Joule's paper read Thu. 21 June, Faraday), 1852 (Thomson on the pamphlet, Tue. 20 Jan.), 1855 (Joule's note, Mon. 5 Feb.), 1862 and 1863 (Clausius, Tyndall, Mayer) and 1866 (Tyndall's letter, Thu. 11 Jan.).
- question: Is heat made from work, and work from heat, in one fixed ratio? Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep. The three prints give three different answers: a number with no calculation (Mayer 1842, 365 m), a mean of thirteen experiments with a spread of 587 to 1040 (Joule 1843, 838), a theorem for central forces with five gaps in its proof (Helmholtz 1847).
- persons: core: Mayer, Joule, Helmholtz. supporting: Liebig, Séguin, Colding, Holtzmann, Tyndall. brief: Poggendorff, Faraday. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep. Whole-life sheets in `LIVES.md` from line 3695: Mayer, Joule, Helmholtz, Liebig, Séguin, Colding, Holtzmann, Poggendorff, Faraday; Tyndall for ties only. Named or ties only: Clausius, Thomson, Dalton, Reynolds, Koenigsberger, Weyrauch, Magnus, Humboldt, Reusch, Matteucci, H. Carnot.
- fields: physicist of heat; cross-over: none Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep. Mayer was a physician at Heilbronn, Helmholtz a military surgeon and physiologist, Joule a private researcher whose father owned the brewery (Joule was not a brewer: Reynolds p. 26).
- main results: (1) Mayer's equivalent from the two specific heats of air: 365 m stated in 1842, the calculation (367 m) printed in 1845 [derivation with data of other persons]. (2) Joule's measurements, 1843 to 1850: 838, 770, 823 to 760, 890, 781.5, 773.64 ft·lb [measured finding; the four items]. (3) Helmholtz's general statement of 1847 [exact theorem for central forces]. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): (1) confirmed with conditions: 1842 prints "circa 365m" with the ratio 1,421 "gesetzt" and no equation (image p. 240); the first edition of 1845 (p. 15, image) prints the inputs and 367 m; recomputed 366,612 m (-0,106 per cent). The reprint of 1893 uses 425 m: cite the first edition. (2) changed in wording: 838 is the mean of thirteen experiments (six single values from 587 to 1040, and the means 742 and 860; 10890/13 = 837,69); "about 770" has no data; 890 (Aug. 1845) has no data; 787.6 is first printed in 1850; 1850 gives 773.64 and 772.692 (water at 55 to 60 degrees F, in vacuo) and states "772"; 1878 gives 772.55. (3) confirmed with conditions: the principle is for central forces; the proof has five gaps; the words are "Kraft" and "Spannkräfte" (no "Energie"); the table of p. 37 prints 0,904 where the recomputation gives 0,9807.
- main authors: Mayer, Joule, Helmholtz
- note on main authors (corrected by step 6, `CH15-PLAN.md`): keep; add Holtzmann (374 with limits 343 and 429, 1845).
- inputs, parallels, tests: Joule's law of 1841; Séguin 1839; Colding 1851; Holtzmann 1845; Joule's value of 1878. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep, with limits: Joule 1841 (no statement of a refusal by the Royal Society); Séguin 1839 (a statement of identity, no value found); Colding (treatise sent Wed. 1 Nov. 1843, printed 1856; value not read); Holtzmann 1845 (374 with limits 343 and 429; Mayer not named on the pages read; 4 of 40 pages read); Joule 1878 (772.55; pp. 381 to 383 on the image).
- results: C:Mayer:R1-R2, C:Joule:R1-R7, C:Joule:R9
- note on results (corrected by step 6, `CH15-PLAN.md`): the Mayer rows cover the paper of 1842 and the pamphlet of 1845; the Joule rows cover 1841 to 1878; no Helmholtz row is listed: the Helmholtz results are ledger rows of the step 6 report.
- depends on: 7, 8, 11, 13
- note on depends on (corrected by step 6, `CH15-PLAN.md`): keep; add 12 (Dulong's ratio of the specific heats) and 14 (Regnault names Mayer and Joule; the number of 1870).
- visitor tie: Liebig prints Mayer's paper and writes to him, 1842 [quote]; Joule meets Thomson at Oxford, 1847 (map, type R); Mayer and Joule, dispute in print, 1848 to 1849 [quote]. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): kept with limits. Liebig's letter of May 1842 is lost; the dispute is three documents of the Comptes rendus and a note of 1855; Oxford and Chamonix are told in chapter 17. No tie found between Mayer and Poggendorff (1841), between Helmholtz and Joule, between Helmholtz and Mayer before 1858, or among Séguin, Colding, Holtzmann and the three.
- gives: the conflict between Joule and Carnot, to chapters 16 and 17. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): keep; add the obligations of chapter 17 (Mayer's method, Holtzmann's 374, Joule's values, Joule's principle) and the join with chapter 14 (436,08 against 425 and 365).
- sources: IMG (Joule 1843, pp. 441 and 442). OCR (Mayer in the collected edition; Helmholtz 1847, contents only). NO: the first prints of Mayer 1842 and 1845. Corrected by step 6 (2026-12-13; `CH15-PLAN.md`): IMG now: Joule 1843 pp. 435 to 443; 1845 p. 381; 1850 pp. 64 to 82; 1878 pp. 381 to 383; Mayer 1842 pp. 233 to 240 and 1845 pp. 11 to 16 (first printings; non-commercial scans, text only); Helmholtz 1847 pp. 26 to 33, 37, 39, 44 and the title page (a facsimile of 1966); Weyrauch pp. 100, 306, 343, 374, 375; Comptes rendus 40 pp. 310 to 312. OCR for the rest. NO now: Mayer 1851 and Colding as images; the plates of Joule's apparatus on a licence read; Phil. Mag. XXXV p. 534.

### Chapter 16. Thomson: an absolute scale and Carnot's theory in numbers
- years: 1848; 1845, 1847, 1849, 1850 Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep all. Dates with weekday: Mon. 5 June 1848 (head of the meeting in the Proceedings and the reprint; the Phil. Mag. prints no date); Oct. 1848 (Phil. Mag. no. 222); Tue. 2 Jan. 1849 (the Account and James Thomson's paper read); Mon. 30 Apr. 1849 (the Appendix read); Mon. 21 Jan. 1850 (William Thomson's test read). Add 1846 (the chair, Fri. 11 Sept.; testimonials of Regnault and Stokes in July), 1851 (Thomson reads the Dynamical Theory on Mon. 17 Mar.; the note with the duty 377) and 1881 (Thomson's notes of Fri. 4 and Sat. 5 Nov. in the reprint of 1882).
- question: Can temperature be defined with no thermometric substance? Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep. The print asks "Is there any principle on which an absolute thermometric scale can be founded?" (p. 314). The answer of 1848 is a definition (all degrees have the same value, p. 316); it rests on Carnot's theory with heat conserved, which the print doubts in a footnote (p. 315).
- persons: core: Thomson. supporting: James Thomson, Regnault, Stokes. Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep; add Gordon (a copy of Carnot's book; the data of the Fowey Consols engine), Forbes (a footnote of Aug. 1850), Steele (the tables of the scale), Faraday and Walter Crum (ties only), Clausius (his note of 1850, reuse). Whole-life rows in `LIVES.md` from line 4028: Thomson T1 to T30, Stokes S1 to S9, James Thomson J1 to J10, Gordon G1 to G7, Forbes F1 to F6. Regnault is a source of data and of a testimonial (1 July 1846), not a tie of 1848 to 1850.
- fields: physicist of heat; cross-over: none Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep. James Thomson built water turbines (rows J3 and J9); no field of the entry changes.
- main results: (1) The absolute scale of 1848 on Carnot's theory [definition of the time; it is not the scale of 1854]. (2) Carnot's coefficient computed from Regnault's tables, 1849 [derivation with numerical data]. Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): (1) confirmed with conditions: the definition is on p. 316 of the Phil. Mag.; the print has no formula, no integral, no logarithm and no table (Steele's tables were "laid before the Society"); the formula that relates the scale of 1848 to that of 1854 is in a note of Fri. 4 Nov. 1881 (type R); the Note of p. 317 gives 135.7, 79 x 135.7 (print 10,700 nearly; 10,720.3 computed) and 35,100 foot-pounds; a test of 135.7 with Regnault's data gives 132.95 (-2.0 per cent). (2) confirmed with conditions: mu = (1-sigma)(dp/dt)/k; Table I has 231 rows (4.960 to 3.134); Table II is the cumulative sum with three misprints (rows 123, 133, 146); the five values of chapter 17 follow from Table I; Clausius's four C "nach Thomson" equal 3.2808 / mu of the four values of the table of section 43 (p. 565), not rows of Table I; the Fowey Consols engine is 57½ per cent in the print (253/440), 64½ in the Proceedings of Mon. 30 Apr. 1849 and 67 in Thomson 1851.
- main authors: Thomson
- note on main authors (corrected by step 6, `CH16-PLAN.md`): keep; James Thomson is the author of the freezing derivation of 1849, William Thomson of the test of 1850.
- inputs, parallels, tests: James Thomson's prediction of the lowering of the freezing point (1849) and William Thomson's measurement (1850). Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep, with limits. James Thomson derived t = .0075 n degrees centigrade for n atmospheres from Carnot's principle with heat conserved; he made no experiment (p. 577) and his print does not use "predict": the word is William Thomson's (Proc. RSE 2 p. 267, 1850). William's test: 8.1 atm gave 7½ divisions (.106 degree F against .109, -.003) and 16.8 atm gave 16½ divisions (.232 against .227, +.005); two readings, the pressure "estimated", no gauge calibration printed; he wrote that he "could not but attribute it in some degree to chance". Clausius 1850 does not dispute James's priority.
- results: C:Thomson:R1-R2
- note on results (corrected by step 6, `CH16-PLAN.md`): R1 is the scale paper of 1848 and R2 the Account of 1849; the freezing papers have no result id (ledger rows L-F16-1 to 15).
- depends on: 13, 14, 15
- note on depends on (corrected by step 6, `CH16-PLAN.md`): keep; add 11 (Delaroche and Bérard through Carnot, Account p. 565) and 12 (Dulong, pp. 564 and 567).
- visitor tie: Thomson asks Maxwell to make specimens; Thomson's diary, 14 August 1850 [quote]. Joule and Thomson, Oxford 1847 (map, type R). Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): the tie with Maxwell is not confirmed: step 6 finds no document of Maxwell with Thomson in 1845 to 1851 (Maxwell is named in the notes of 1881 only). The diary entry is Thu. 15 Aug. 1850 ("I have just written to Rankine", Thompson p. 223; event E6 of chapter 17); 14 Aug. is the letter to Tyndall. Ties with a document: Thomson to Faraday on Thu. 10 and Mon. 14 Jan. 1850 (T-V9; answers not found); Forbes's suggestion in the Phil. Mag. of Aug. 1850 (T-V10, quoted); Stokes's testimonial of Mon. 6 July 1846 (T-V2, quoted). Oxford is told in chapter 17.
- gives: the question "Carnot or Joule", to chapter 17. Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): keep; add the obligations D16.1 to D16.3 of chapter 17 (Tables I and II and Clausius's four C; the Fowey Consols engine at 57½, 64½ and 67 per cent; James Thomson's .0075) and the join with chapter 15.
- sources: OCR (Thomson 1848 and 1849; James Thomson 1849). Corrected by step 6 (2026-12-13; `CH16-PLAN.md`): IMG now: Phil. Mag. 33 pp. 309, 311, 313 to 318; Proc. Camb. Phil. Soc. pp. 64, 66 to 71; the reprint of 1882 pp. 100, 103, 105, 106; Trans. RSE 16 pp. 541 to 574 and 575 to 580; Proc. RSE 2 (the sittings of 2 Jan. and 30 Apr. 1849, 21 Jan. 1850); Phil. Mag. 37 pp. 123 to 127; Camb. and Dublin Math. J. 5 pp. 248 to 255; Thompson vol. 1 pp. 97, 133, 162, 163, 176, 177, 184, 199, 202, 207, 209, 220, 221, 223, 226, 297, 299, 505 and vol. 2 pp. 913, 1209. OCR for the rest. NO: Steele's tables; Faraday's answers; any letter of Gordon; the Fortnightly Review of March 1892; the Annales de chimie translation.

### Chapter 17. Two laws
- years: 1850; 1849, 1851
- question: Can Carnot's theorem stay true if heat is not conserved?
- persons: core: Clausius, Rankine, Thomson. supporting: Joule, Holtzmann. brief: Poggendorff.
- fields: physicist of heat, engine builder; cross-over: Rankine, an engineer, gives the theory for expansive engines (title of his paper of 21 April 1851).
- main results: (1) Clausius 1850: the first law with the function U, and Carnot's theorem from the statement on heat that goes from cold to warm [derivation from an axiom; the statement is a step on p. 503, not a stated law]. (2) Thomson 1851: the two propositions and the axiom [derivation from an axiom]. (3) The saturated steam that condenses when it expands and does work: Rankine 1850 and Clausius 1850 [derivation].
- main authors: Clausius, Thomson, Rankine
- inputs, parallels, tests: the equation of Clapeyron and Clausius for vapours; the equivalent from steam data (421 and 437); Rankine's vapour-pressure formula (1849) and his engine efficiency (1851).
- results: C:Clausius:R1-R5, C:Rankine:R1-R4, C:Thomson:R3-R4
- depends on: 1, 4, 9, 11, 13, 14, 15, 16
- visitor tie: Thomson tells Rankine of Clausius's paper, 15 August 1850 [quote]; Thomson reads and criticises Rankine's paper [quote, first printing]; Rankine's letter of 27 March 1851 [quote, first printing, p. 280]; Joule's letters to Thomson of 8 July 1847 and 9 December 1848 [quote]; Clausius and Thomson, dispute in print on steam, 1851 [quote]; Clausius and Holtzmann, dispute in print, 1851 [quote]. No tie found: Clausius and Rankine (step 6).
- gives: Carnot's function as a temperature, to chapter 18; the engine theory, to chapter 19.
- sources: IMG, step 6 done 2026-12-09 (Clausius 1850, 55 pages; Clausius 1851; Thomson 1851, pp. 261 to 298; Rankine 1849, 1850, supplement, fifth section, letter in the Annalen; Holtzmann 1845 and 1851). Plan of the episodes and the changes to this entry: `CH17-PLAN.md`. Ledger: `LEDGER.md`. Lives: `LIVES.md`.

### Chapter 18. Absolute temperature, dissipation and entropy
- years: 1852; 1853, 1854, 1856, 1862, 1865
- question: What quantity does a cycle leave unchanged, and what changes when a process cannot be reversed?
- persons: core: Thomson, Joule, Clausius, Rankine. supporting: Helmholtz, Tait, Hirn.
- fields: physicist of heat; cross-over: none
- main results: (1) The porous-plug experiment and the absolute temperature of melting ice, 273.7 [measured finding and derivation]. (2) The sum of H/t for a reversible cycle (Thomson, read 1 May 1854) and Clausius's equivalence value (December 1854); Rankine's functions of 1853 and 1854 [derivation; the order of printing in 1854 is open]. (3) Clausius's entropy of 1865 and the two statements on the world [definition; the second statement is a regularity with no derivation].
- main authors: Joule, Thomson, Clausius, Rankine
- inputs, parallels, tests: Thomson on dissipation (1852); Clausius's disgregation (1862); the thermo-electric relations; the age of the Earth (1862).
- results: C:Thomson:R5-R10, C:Joule:R8, C:Rankine:R5-R7, C:Clausius:R6-R7, C:Clausius:R9-R12
- depends on: 14, 15, 16, 17
- visitor tie: Clausius and Thomson, dispute in print, 1856 [quote]; Clausius and Rankine, dispute in print, 1865 to 1866 [quote]; Joule and Thomson, joint papers, 1852 to 1862.
- gives: entropy, to chapters 24, 27 and 31; absolute temperature, to all later chapters.
- sources: IMG (Thomson 1854 p. 125; Clausius 1854 pp. 488, 494, 502, 506; Clausius 1865 pp. 390 and 400; Rankine pp. 569 and 126). OCR for the other rows.

### Chapter 19. The theory goes back to the engine
- years: 1856; 1854, 1859
- question: What does the new theory say about a real steam engine?
- persons: core: Rankine, Clausius. supporting: Hirn, Napier.
- fields: engine builder, physicist of heat; cross-over: Rankine's Manual of the Steam Engine (1859) and the joint patent of Rankine and Thomson (1854).
- main results: (1) Clausius's work of a steam engine with incomplete expansion, 1856 [derivation]. (2) Rankine's thermodynamic function and the adiabatic curve in the Manual, 1859 [definition and derivation].
- main authors: Clausius, Rankine
- inputs, parallels, tests: engine tests of the time (not in the inventory).
- results: C:Clausius:R8, C:Rankine:R8
- depends on: 4, 14, 17, 18
- visitor tie: Rankine and Thomson, joint patent No. 2547, 1854 (step 5, record only).
- gives: the last chapter of question 1. Question 1 then goes into chapter 20 as the theory of gases.
- sources: OCR (titles and contents). The pages of the two results were not read. The inventory of this chapter has 2 rows: step 6 extends it first.

## Part IV. Molecules in motion; the atoms ordered and counted (1856 to 1878)

### Chapter 20. The kind of motion we call heat
- years: 1857; 1821, 1845, 1848, 1856, 1858
- question: If heat is the motion of molecules, how fast do they move and how far?
- persons: core: Clausius. supporting: Krönig, Waterston, Herapath, Joule, Buijs-Ballot.
- fields: physicist of heat; cross-over: none
- main results: (1) The pressure of a gas and the speeds of molecules, 1857 [derivation]. (2) The ratio of the energy of translation to the total heat, K/H [derivation; it shows that molecules have inner motion]. (3) The mean length of path, 1858 [derivation].
- main authors: Clausius
- inputs, parallels, tests: Bernoulli 1738 (chapter 3); Herapath 1821; Waterston, written 1845, printed 1892; Joule's paper on the speed of gas particles (1848; no inventory row); Krönig 1856.
- results: D:Clausius:R1-R7
- depends on: 1, 3, 10, 11, 14, 17
- visitor tie: none found. Search in step 6: Clausius and Krönig; Clausius and Buijs-Ballot.
- gives: the mean path, to chapters 22 and 23; the specific heat problem, to chapters 22, 28 and 38.
- sources: IMG (Clausius 1857 p. 377). OCR for the other rows. NO: Krönig's text beyond the title; Waterston; Herapath.

### Chapter 21. Cannizzaro and the congress of Karlsruhe
- years: 1858; 1845, 1860, 1861, 1872
- question: Which of the atomic weights are correct?
- persons: core: Cannizzaro. supporting: Kekulé, Couper, Piria, L. Meyer, Wöhler, Liebig. brief: Wurtz, Dumas.
- fields: chemist; cross-over: Cannizzaro fixes the weights with gas densities and with the law of Dulong and Petit (the Sunto).
- main results: (1) The law of atoms: the quantities of an element in equal volumes are whole multiples of one quantity [derivation from Avogadro's hypothesis and vapour densities]. (2) The atomic weights of the metals from specific heats [derivation].
- main authors: Cannizzaro
- inputs, parallels, tests: valence and the carbon chain (Kekulé, Couper, 1858) [regularity with no derivation; stays as data].
- results: B:Cannizzaro:R1-R3
- depends on: 9, 10, 12
- visitor tie: none found with a person of a different chapter. Cannizzaro and Kekulé debate at Karlsruhe, September 1860 (same chapter; quote from a secondary page). Mendeleev and L. Meyer were present; that is not a tie.
- gives: one set of atomic weights, to chapter 25; molecules that are real numbers, to chapter 23.
- sources: OCR (English translation of the Sunto). NO: the Italian original of 1858; the letters of Cannizzaro (edition in copyright).

### Chapter 22. Maxwell: the law of speeds and the friction of gases
- years: 1859; 1860, 1862, 1866, 1867
- question: How are the speeds of the molecules distributed, and can a measurement test it?
- persons: core: Maxwell. supporting: Clausius, Stokes, O. E. Meyer, Graham. brief: Katherine Maxwell.
- fields: physicist of heat; cross-over: none
- main results: (1) The law of distribution of speeds, read 1859, and the new proof of 1867 [derivation; the first proof assumes independent components]. (2) Viscosity independent of density: prediction of 1860, measurement of 1866 [derivation; measured finding]. (3) The transport theory of 1867 for the fifth-power force [derivation].
- main authors: Maxwell
- inputs, parallels, tests: equal mean vis viva of two kinds of molecules; the ratio of specific heats that does not agree (1.408 against 1.333); Clausius's criticism of 1862.
- results: D:Maxwell:R1-R10, D:Clausius:R8
- depends on: 18, 20
- visitor tie: Clausius criticises Maxwell in print, 1862, and Maxwell answers, 1866 to 1867 [quote]; Thomson sets Maxwell a problem by letter, 1864 to 1865 [quote].
- gives: the mean path from viscosity, to chapter 23; the distribution, to chapter 24.
- sources: OCR (the reprint in the Scientific Papers). NO: the letters in Harman's edition (in copyright).

### Chapter 23. The size and the number of molecules
- years: 1865; 1868, 1870, 1873
- question: How large is a molecule, and how many are in a cubic centimetre?
- persons: core: Loschmidt, Maxwell. supporting: Stoney, Thomson, Kopp, Stefan, O. E. Meyer.
- fields: physicist of heat, chemist; cross-over: Loschmidt joins the chemists' volumes of liquids (Kopp) with the mean path of the gas theory (the paper of 12 October 1865).
- main results: (1) Loschmidt's diameter, s = 8 ε ℓ, 1865 [derivation; the paper prints a diameter and no number in a volume]. (2) Maxwell's number of 1873, 19 × 10^18 in a cubic centimetre [derivation with measured data]. (3) Loschmidt's diffusion measurements of 1870 [measured finding].
- main authors: Loschmidt, Maxwell
- inputs, parallels, tests: Stoney 1868; Thomson's upper limit of 1870.
- results: D:Loschmidt:R1-R4, D:Maxwell:R13-R15
- depends on: 10, 20, 21, 22
- visitor tie: Maxwell writes to Loschmidt (type R, the report quotes a letter) [quote].
- gives: the first count of atoms, to chapters 34 and 37.
- sources: OCR (English translation of Loschmidt 1865; Maxwell 1873). NO: the Vienna print of 1865.

### Chapter 24. Boltzmann: equilibrium and the H-theorem
- years: 1868; 1867, 1871, 1872
- question: Does a gas go to Maxwell's distribution from each start, and why?
- persons: core: Boltzmann, Maxwell. supporting: Stefan, Tait, Clausius.
- fields: physicist of heat; cross-over: none
- main results: (1) The factor e^(−h·energy) for molecules in a field of force, 1868 and 1871 [derivation]. (2) The transport equation and the theorem that E = ∫ f log f cannot increase, 1872 [derivation; the assumption on the number of collisions is the gap]. (3) The hypothesis that the system goes through all states of one energy, 1871 [model of the time].
- main authors: Boltzmann
- inputs, parallels, tests: Maxwell's "finite being" (letter of 1867; Theory of Heat, 1871); the device of discrete energies in 1872.
- results: D:Boltzmann:R1-R7, D:Maxwell:R11
- depends on: 18, 20, 22
- visitor tie: Clausius and Boltzmann, priority dispute in print and letters, 1871 [quote].
- gives: the H-theorem, to chapters 28 and 31; discrete energies, to chapter 34.
- sources: IMG (Boltzmann 1871, p. 707). OCR (1871). REC: the papers of 1868 and 1872; step 6 must open them.

### Chapter 25. Mendeleev: the periodic law
- years: 1869; 1862, 1864, 1865, 1870, 1871, 1875, 1879, 1886
- question: Do the atomic weights put the elements in one order?
- persons: core: Mendeleev. supporting: L. Meyer, Newlands, de Chancourtois, Odling. brief: Lecoq de Boisbaudran, Winkler, Nilson.
- fields: chemist; cross-over: none
- main results: (1) The table of 17 February 1869 and the eight conclusions [regularity with no derivation; stays as data]. (2) The predictions of 1871 for three elements [regularity used for a prediction].
- main authors: Mendeleev
- inputs, parallels, tests: the tests of the predictions in 1875, 1879 and 1886 (Lecoq de Boisbaudran, Nilson, Winkler) [measured findings of other persons]; de Chancourtois 1862; Odling 1864; Newlands 1863 to 1866; L. Meyer's curve of atomic volumes, 1870.
- results: B:Mendeleev:R1-R3
- depends on: 12, 21
- visitor tie: none found with a core person of a different chapter. Mendeleev and L. Meyer, dispute in print (same chapter). Mendeleev heard Cannizzaro at Karlsruhe; that is not a tie.
- gives: a place with no element, to chapter 32.
- sources: OCR (the German abstract of 1869, p. 405; the paper of 1871 in a reprint). NO: the sheet of 17 February 1869 and the Russian papers.

### Chapter 26. The continuity of gas and liquid
- years: 1870; 1861, 1869, 1871, 1873, 1874, 1875
- question: Are gas and liquid one state, and what do the forces between molecules do?
- persons: core: van der Waals, Clausius, Maxwell, Mendeleev. supporting: Andrews, James Thomson, Kamerlingh Onnes.
- fields: physicist of heat, chemist; cross-over: Mendeleev, a chemist, gives the "absolute boiling temperature" (1861) and the gas equation with one constant R (1874).
- main results: (1) Clausius's theorem of the virial, 1870 [exact theorem]. (2) Van der Waals's equation, 1873 [approximation; its range is stated]. (3) Maxwell's rule of equal areas, 1875 [derivation].
- main authors: Clausius, van der Waals, Maxwell
- inputs, parallels, tests: Andrews's isotherms of carbonic acid (1869); James Thomson's curve (1871); Mendeleev 1870 on Andrews.
- results: D:Clausius:R9-R10, D:Maxwell:R16, D:Maxwell:R18, B:Mendeleev:R4-R5
- depends on: 14, 18, 20, 22
- visitor tie: Maxwell and Andrews: talk at Belfast and a letter, 1874 [quote].
- gives: molecules with size and attraction, to chapters 31 and 37.
- sources: OCR (Clausius 1870, p. 125 and 126; Maxwell 1874 and 1875). NO: van der Waals's thesis; Andrews 1869; Mendeleev 1861 to 1877.

### Chapter 27. Gibbs: the equilibrium of heterogeneous substances
- years: 1873; 1869, 1871, 1876, 1878, 1882, 1892
- question: What decides the equilibrium of a system of many substances and phases?
- persons: core: Gibbs. supporting: Maxwell, Massieu, Helmholtz, Ostwald.
- fields: physicist of heat, chemist; cross-over: Ostwald, a chemist, prints the German edition in 1892 (map, type D).
- main results: (1) The fundamental equation and the surface of 1873 [definition; derivation]. (2) The potentials, the equation (97) and the rule of n + 2 − r phases, 1876 [derivation]. (3) The entropy of mixing of two gases [derivation; the paradox is stated].
- main authors: Gibbs
- inputs, parallels, tests: Maxwell's four relations (Theory of Heat, 1871); Massieu 1869; Helmholtz's free energy of 1882.
- results: D:Gibbs:R1-R8, D:Maxwell:R12
- depends on: 18, 26
- visitor tie: Maxwell sends Gibbs a cast of the surface (type R; the date does not agree with the letters of 1874 to 1875) [quote].
- gives: the potentials, to chapters 29, 30 and 38.
- sources: OCR (the Transactions of the Connecticut Academy). The date of the cast is open.

### Chapter 28. Reversal and probability
- years: 1874; 1873, 1875, 1876, 1877, 1879
- question: How can reversible motions give a law with one direction?
- persons: core: Thomson, Loschmidt, Boltzmann, Maxwell. supporting: Tait, Stefan, Kundt, Warburg, Watson.
- fields: physicist of heat; cross-over: none
- main results: (1) The reversal of all velocities: Thomson 1874, Loschmidt 1876 [exact statement of mechanics]. (2) Boltzmann's count of complexions and the measure Ω, 1877 [derivation; the formula S = k log W is not in this paper]. (3) The degrees of freedom and the ratio of the specific heats, 1875 to 1879 [derivation; it does not agree with the measurements].
- main authors: Thomson, Loschmidt, Boltzmann, Maxwell
- inputs, parallels, tests: Kundt and Warburg, mercury vapour, 1.67 (1876); Maxwell 1879 on Boltzmann's theorem.
- results: C:Thomson:R11, D:Loschmidt:R5-R6, D:Boltzmann:R8-R12, D:Maxwell:R17, D:Maxwell:R19-R20
- depends on: 18, 22, 24
- visitor tie: Maxwell writes to Rayleigh on the second law, 1870 [quote]; Loschmidt and Boltzmann, the objection and the reply, 1876 to 1877 (quote from a secondary page).
- gives: entropy as probability, to chapters 31, 34 and 35; the failure for specific heats, to chapters 34, 35 and 38.
- sources: OCR (Thomson 1874; Boltzmann 1876; Maxwell 1875 and 1879). REC: Boltzmann's two papers of 1877 and Loschmidt 1876; step 6 must open them.

## Part V. Chemistry by the laws of heat; new gases (1884 to 1898)

### Chapter 29. Van 't Hoff: chemical dynamics and osmotic pressure
- years: 1884; 1877, 1882, 1885, 1886, 1887
- question: Do the laws of heat fix the rate and the equilibrium of a chemical reaction?
- persons: core: van 't Hoff. supporting: Helmholtz, Pfeffer, Raoult, Ostwald. brief: Le Bel.
- fields: chemist; cross-over: van 't Hoff applies reversible cycles and the gas law to solutions (Études, 1884; the paper of 1887).
- main results: (1) The equation d ln k/dT for two opposite reactions and the principle of mobile equilibrium, 1884 [derivation from thermodynamics; the form A/T² + B is a regularity]. (2) The work of affinity [derivation]. (3) P V = R T for the osmotic pressure of a dilute solution, 1885 to 1887 [derivation with a semi-permeable wall; the factor i stays as data].
- main authors: van 't Hoff
- inputs, parallels, tests: Helmholtz's free energy (1882); Pfeffer's osmotic pressures (1877); Raoult's freezing points and vapour pressures.
- results: E:vantHoff:R1-R8
- depends on: 10, 18, 27
- visitor tie: Arrhenius works with van 't Hoff, 1888 (map, type H); a letter of Arrhenius gives the explanation of i (named in the paper of 1887).
- gives: the factor i, to chapter 30; the rate equation, to chapter 30.
- sources: IMG (Études 1884, pp. 114 and 115; the paper of 1887, pp. 481, 491, 508). OCR for the other pages. The year of the Archives néerlandaises paper (1885 or 1886) is open.

### Chapter 30. Ions
- years: 1884; 1887, 1888, 1889
- question: Why do salts count for more molecules than they contain?
- persons: core: Arrhenius, Nernst, Planck. supporting: Ostwald, Kohlrausch, Raoult, Hood. brief: Cleve.
- fields: chemist, physicist of heat; cross-over: Planck, a physicist of heat, derives the dissociation from the entropy principle in 1887; Nernst goes from Boltzmann's and Ostwald's laboratories to the theory of the cell.
- main results: (1) Arrhenius 1887: i = 1 + (k − 1) α, with the comparison of freezing-point and conductivity data [derivation; measured finding of other persons]. (2) Arrhenius 1889: the rate formula with the constant A [regularity, tested on 8 data sets; van 't Hoff printed the differential form in 1884]. (3) Nernst 1888 to 1889: the diffusion of an electrolyte and the electromotive force of a concentration cell [derivation; the paper has no E°].
- main authors: Arrhenius, Nernst
- inputs, parallels, tests: Arrhenius's thesis of 1884; Ostwald's dilution law (1888); Planck 1887 on dilute solutions.
- results: E:Arrhenius:R1-R6, E:Nernst:R1-R3, E:Planck:R2
- depends on: 27, 29
- visitor tie: Arrhenius works with Boltzmann in Graz, 1887 (map, type H); Ostwald goes to Uppsala to meet Arrhenius (map, type H).
- gives: free energy from electrical measurement, to chapter 38.
- sources: IMG (Arrhenius 1887, pp. 632 and 633; 1889, p. 227; Nernst 1888, pp. 615 and 637; 1889, p. 148). The thesis of 1884: title pages only. NO: Planck 1887.

### Chapter 31. The second law: a principle or a probability
- years: 1887; 1879, 1889, 1890, 1894, 1895, 1896, 1897, 1898
- question: Is the increase of entropy exact, or only very probable?
- persons: core: Planck, Boltzmann. supporting: Ostwald, Zermelo, Poincaré, Culverwell, Burbury, Helmholtz, Kirchhoff. brief: Helm, Schütz.
- fields: physicist of heat, chemist; cross-over: the dispute on energetics at Lübeck in 1895 puts a chemist (Ostwald) against two physicists of heat.
- main results: (1) Planck's statement of the second law and his entropy principle, 1879 to 1897 [definition; derivation]. (2) Boltzmann's answers of 1895 to 1897: the H-curve, the state that is "molecular-disordered", the improbable start of the world [model of the time; the assumptions are stated]. (3) The H-theorem of the Lectures on Gas Theory, 1896 and 1898 [derivation under a stated assumption].
- main authors: Planck, Boltzmann
- inputs, parallels, tests: Poincaré's recurrence theorem (1890) and Zermelo's objection (1896) [exact theorem; judgement in print with an answer]; the letters in Nature of 1894 and 1895; Clausius's last gas theory, edited by Planck.
- results: E:Planck:R1, D:Boltzmann:R14-R21, D:Clausius:R11
- depends on: 18, 24, 26, 28
- visitor tie: Planck and Boltzmann, dispute in print on Kirchhoff's proof, 1894 to 1895 [quote]; Planck and Ostwald on energetics, 1896 [quote]; Boltzmann and Ostwald at Lübeck, 1895 (map, type H).
- gives: Planck's wish for an exact second law, to chapter 33.
- sources: OCR (Boltzmann 1895 to 1897; Zermelo 1896; Gastheorie I pp. 20 to 43); report 4.7 lists the 14 pages that it compared with the image. NO: Planck's dissertation; Planck 1887; Poincaré 1890.

### Chapter 32. Argon
- years: 1892; 1785, 1876, 1893, 1894, 1895, 1898, 1903, 1911
- question: Why is nitrogen from the air heavier than nitrogen from ammonia?
- persons: core: Rayleigh, Ramsay. supporting: Travers, Soddy, Mendeleev, Thomson. brief: Dewar, Crookes, Whytlaw-Gray.
- fields: chemist, physicist of heat; cross-over: the ratio of specific heats, 1.66, from the theory of gases, shows that the new gas has one atom in the molecule (the argon paper, section 14).
- main results: (1) The two densities of nitrogen, 1892 to 1894 [measured finding; the four items; the tables are printed]. (2) Argon: the separation, the density and the ratio of specific heats, 1895 [measured finding and inference]. (3) Helium, neon, krypton, xenon and a new group of the periodic system, 1895 to 1901 [measured finding; Travers is a co-author from 1898; he was Ramsay's assistant and stays supporting].
- main authors: Rayleigh, Ramsay
- inputs, parallels, tests: Cavendish's bubble of 1785 (chapter 6); Kundt and Warburg 1876; helium from radium (1903); the density of the emanation (1911).
- results: B:Rayleigh:R1-R4, B:Rayleigh:R9, B:Ramsay:R1-R6
- depends on: 6, 20, 25, 28
- visitor tie: Mendeleev and Ramsay, letters and public disagreement on argon, 1895 to 1903 (map, type D); Maxwell's letters to Rayleigh on the Cavendish chair, 1871 [quote].
- gives: a gas of single atoms, to chapters 35 and 38.
- sources: OCR (the argon paper, sections 1, 9, 10, 14; the letter of 1892). The other papers: record only.

## Part VI. Where the joined theory fails (1893 to 1911)

### Chapter 33. Radiation and the second law
- years: 1893; 1860, 1879, 1884, 1894, 1896, 1897, 1899
- question: What do the two laws alone say about the radiation in a closed cavity?
- persons: core: Wien, Boltzmann, Planck. supporting: Kirchhoff, Stefan, Paschen, Lummer, Pringsheim, Bartoli.
- fields: physicist of heat; cross-over: none
- main results: (1) Wien's displacement law, 1893 [derivation]. (2) Wien's law of distribution, 1896 [model of the time; it fails at long waves]. (3) Planck's resonator, its entropy, and the two constants a and b of 18 May 1899, b = 6.885 × 10^−27 [derivation; definition].
- main authors: Wien, Planck
- inputs, parallels, tests: Kirchhoff's law (1860); Stefan's regularity (1879) and Boltzmann's derivation of it (1884); Paschen's curves (1896, 1897); Lummer and Pringsheim (1899).
- results: D:Boltzmann:R13, E:Planck:R3-R4
- depends on: 18, 24, 28, 31
- visitor tie: Planck and Boltzmann, dispute in the Berlin Academy on irreversible radiation, 1897 to 1898 [quote].
- gives: a law that fails at long waves, to chapter 34.
- sources: IMG (Planck 1899, pp. 479 and 480). OCR (Boltzmann 1884; Wien 1893). NO: Kirchhoff 1860; Stefan 1879; Lummer and Pringsheim; Verh. DPG vol. 1.

### Chapter 34. Planck 1900: the energy element and the count of atoms
- years: 1900; 1901
- question: Which entropy of a resonator gives the measured spectrum, and what does it count?
- persons: core: Planck, Rayleigh. supporting: Rubens, Kurlbaum, Lummer, Pringsheim, Boltzmann.
- fields: physicist of heat; cross-over: a radiation measurement gives the number of molecules in a gram-molecule (Planck's paper of 9 January 1901).
- main results: (1) The formula of 19 October 1900 [regularity; Planck gives an entropy expression with no reason]. (2) The energy elements, ε = hν, and S = k log W: 14 December 1900 and the paper of 1901, p. 556 [derivation; the combinatorial step is a definition of the time]. (3) The elementary quanta: 6.175 × 10^23 molecules in a gram-molecule and the charge of the electron, 1901 [derivation from measured constants].
- main authors: Planck
- inputs, parallels, tests: Rayleigh's law of June 1900; Rayleigh on the partition of energy (January 1900); the measurements of Rubens and Kurlbaum.
- results: E:Planck:R5-R9, B:Rayleigh:R5, B:Rayleigh:R8
- depends on: 23, 24, 28, 33
- visitor tie: Boltzmann's letter of agreement to Planck, about 1900 to 1901 (type R) [quote].
- gives: the quantum, to chapters 36 and 38; a second count of atoms, to chapter 37. The other book starts here (its chapter 1).
- sources: IMG (19 October 1900, pp. 202 to 204; 14 December 1900, pp. 237 to 245; the paper of 1901, pp. 553, 563, 564, 566; Lummer and Pringsheim 1900, 3 pages). Open: on the scan of p. 242 one exponent can be read as 3 or as 8. NO: Rubens and Kurlbaum 1900.

### Chapter 35. Statistical mechanics
- years: 1902; 1903, 1904
- question: Can the laws of heat be derived for any mechanical system, not only for a gas?
- persons: core: Gibbs, Einstein. supporting: Ehrenfest. brief: Besso, Grossmann.
- fields: physicist of heat; cross-over: none
- main results: (1) Gibbs 1902: the conservation of density-in-phase, the canonical and the microcanonical ensemble, generic phases [derivation; definition]. (2) Einstein 1902 to 1904: the same foundations, found independently, and the constant κ = R/2N [derivation]. (3) Einstein's energy fluctuation of 1904 [derivation].
- main authors: Gibbs, Einstein
- inputs, parallels, tests: Gibbs's statement on the specific heats ("an insecure foundation"); the critique of the Ehrenfests (1911).
- results: D:Gibbs:R9-R14, E:Einstein:R1-R2
- depends on: 24, 27, 28, 31
- visitor tie: none found. No tie between Gibbs and Einstein was found.
- gives: fluctuations, to chapters 36 and 37.
- sources: IMG (Einstein 1904, pp. 354, 359, 362). OCR (Gibbs 1902). NO: Einstein 1902 and 1903.

### Chapter 36. Light quanta and the failure of equipartition
- years: 1905; 1906, 1907, 1909
- question: What does the entropy of radiation say about light itself?
- persons: core: Einstein, Rayleigh, Planck. supporting: Jeans, Lorentz, Lenard. brief: Laub, Stark.
- fields: physicist of heat; cross-over: none
- main results: (1) Einstein, March 1905: equipartition gives an infinite energy; the entropy of radiation in the range of Wien's law depends on the volume as for a gas [derivation; "heuristic" in the title]. (2) The predictions for the photoelectric effect [derivation of predictions]. (3) The fluctuation formula of 1909 with its two terms [derivation].
- main authors: Einstein
- inputs, parallels, tests: Rayleigh's letters of 1905 and Jeans's correction of the factor 8; Einstein 1906 on Planck's derivation.
- results: E:Einstein:R3-R5, E:Einstein:R9, E:Einstein:R11, B:Rayleigh:R6-R7
- depends on: 33, 34, 35
- visitor tie: Planck writes to Einstein on light quanta, 1907 (step 5, quote from a secondary page).
- gives: quanta in matter, to chapter 38.
- sources: IMG (Einstein 1905, pp. 132, 143, 148; the formulas were not compared). OCR (Rayleigh 1905). NO: Einstein 1906 and 1909. The Einstein Papers site opened its start page only.

### Chapter 37. The atoms counted
- years: 1905; 1906, 1908, 1909, 1910, 1911
- question: Can the motion of a visible particle give the number of molecules?
- persons: core: Einstein, Perrin. supporting: Smoluchowski, Sutherland, Rutherford, Geiger, Millikan, Ostwald. brief: Hopf, Bancelin, Svedberg.
- fields: physicist of heat, chemist; cross-over: Perrin, a physical chemist, tests Einstein's formula on emulsions (Annales de chimie et de physique, 1909).
- main results: (1) Einstein's thesis of 1905: the size of molecules from viscosity and diffusion, with the correction of 1911 [derivation; measured data of other persons]. (2) The displacement law of the Brownian motion, May 1905 [derivation]. (3) Perrin's values of N, 1908 to 1909 [measured finding; the four items].
- main authors: Einstein, Perrin
- inputs, parallels, tests: the counts of Rutherford and Geiger (1908) and of Millikan (1911) [measured findings of other persons]; Sutherland 1905; Smoluchowski 1906, with the factor √(27/64); Einstein 1906 on rotation.
- results: E:Einstein:R6-R8
- depends on: 23, 29, 34, 35
- visitor tie: none found. Search in step 6: Einstein and Perrin, letters of 1909.
- gives: one number from many methods, to chapter 39.
- sources: IMG (Einstein 1905, pp. 549 and 560; 1906, pp. 289, 305, 306; 1911, pp. 591 and 592; Smoluchowski 1906, pp. 756, 772, 780). NO: Perrin 1909; Rutherford and Geiger 1908; Millikan 1911; Sutherland 1905.

### Chapter 38. Specific heats and the heat theorem
- years: 1906; 1875, 1907, 1910, 1911
- question: Why does the heat of an atom go to zero in the cold?
- persons: core: Nernst, Einstein. supporting: Haber, Lindemann, H. F. Weber, Eucken, Koref. brief: Debye.
- fields: chemist, physicist of heat; cross-over: Nernst, a chemist, measures specific heats to test a formula of Einstein, and goes to see him in 1910 (map, type D).
- main results: (1) Nernst's heat theorem of 1906 [a postulate, with numerical tests]. (2) Einstein's formula of 1907 for the atomic heat of a solid [derivation; comparison with Weber's data for diamond]. (3) The measurements of Nernst and his laboratory at low temperature, 1910 to 1911, and the formula of Nernst and Lindemann [measured finding; regularity with no derivation; Lindemann is a co-author; he was Nernst's doctoral student and stays supporting].
- main authors: Nernst, Einstein
- inputs, parallels, tests: Einstein 1911 on the frequency from the elastic constants; the dispute of Nernst and Haber on the ammonia figures, 1907.
- results: E:Nernst:R4-R8, E:Einstein:R10, E:Einstein:R12
- depends on: 12, 27, 30, 34, 35
- visitor tie: Nernst visits Einstein in Zürich, 1910 (map, type D); Nernst against Haber at a public meeting, May 1907 (map, type D).
- gives: the two failures as one problem, to chapter 39.
- sources: OCR (Nernst 1910 and 1911, section headings). REC: Nernst 1906. NO: the text of Einstein 1907 and of Einstein 1911.

### Chapter 39. Brussels, 1911
- years: 1911; 1910, 1912
- question: What do the chemists and the physicists of heat agree on, in one room, at the end of 1911?
- persons: core: Planck, Einstein, Nernst, Perrin, Rayleigh (by letter), Wien. supporting: Lorentz, Jeans, Poincaré, Solvay, Warburg, Rubens, Knudsen, Kamerlingh Onnes, Sommerfeld, Langevin. brief: Marie Curie, Rutherford, Brillouin, de Broglie (Maurice), Lindemann, Goldschmidt.
- fields: physicist of heat, chemist; cross-over: Nernst plans the meeting with Solvay, a maker of soda (step 5: Planck's letter to Nernst on the planned conference, 1910).
- main results: (1) Planck's second theory of 1911 with the term hν/2 [model of the time; derivation]. (2) Perrin's table of the counts of atoms, "Convergence des déterminations", p. 248 [measured findings side by side]. (3) The reports of Einstein and of Nernst on the specific heats [historical claim, with the pages of the reports].
- main authors: Planck, Perrin, Einstein, Nernst
- inputs, parallels, tests: the reports of Lorentz and of Jeans on the partition of energy; Poincaré's proof of 1912 that the quantum is necessary (after the meeting).
- results: E:Planck:R10
- depends on: 34, 35, 36, 37, 38
- visitor tie: Planck and Einstein, and Planck and Nernst, discussion in person at Brussels, 1911 [quote].
- gives: the end of the book. The other book continues with the atom of 1913.
- sources: IMG (title page and contents of the proceedings, pp. 457 to 461). The reports and the discussions were not read.

## Result rows that no chapter uses

- A:Boyle:P4.R1 — Boyle on cold, 1665. Not opened; no later result uses it.

Not in the ID list (rows with no number in the reports): the persons not on the map in reports A (section 4.2), B, C, D and E. The chapter entries name these persons. Missing from the inventory: Joule's paper on the speed of gas particles (1848, printed 1851; chapter 20). Thomson 1874 has a row (C:Thomson:R11); the handoff of the fifth session said that it had none.

## Persons and levels

Rule: `BOOK-SPEC.md`, section "Levels of persons". Home chapter of a core person = the chapter of the first main result.

**Core, 37 map points (38 persons).** The 32 of the earlier draft, and 5 more by the same rule.

| Home chapter | Core person |
|---|---|
| 1 | Boyle |
| 2 | Papin (new; was supporting) |
| 3 | Black |
| 4 | Watt |
| 5 | Cavendish, Lavoisier |
| 7 | Laplace |
| 8 | Rumford |
| 9 | Dalton, Gay-Lussac |
| 10 | Avogadro |
| 12 | Dulong and Petit |
| 13 | Carnot, Clapeyron |
| 14 | Regnault |
| 15 | Mayer, Joule, Helmholtz (new; not on the map) |
| 16 | Thomson |
| 17 | Clausius, Rankine |
| 21 | Cannizzaro |
| 22 | Maxwell |
| 23 | Loschmidt |
| 24 | Boltzmann |
| 25 | Mendeleev |
| 26 | van der Waals (new; not on the map) |
| 27 | Gibbs |
| 29 | van 't Hoff |
| 30 | Arrhenius, Nernst |
| 31 | Planck |
| 32 | Rayleigh, Ramsay |
| 33 | Wien (new; not on the map) |
| 35 | Einstein |
| 37 | Perrin (new; not on the map) |

**Border cases that stay supporting** (each one passes the science test; the reason is the class of the result): Kirchhoff (his law of 1860 is the question of chapter 33, an input), D. Bernoulli (earlier statement of the result of chapter 20), Krönig (earlier, less complete statement), L. Meyer (parallel statement), Smeaton (a definition that Watt and Carnot use), Poisson (development of Laplace's remark), Berzelius (weights used as data), Andrews (the measurement that chapter 26 explains), Stefan (regularity with no derivation), Fahrenheit (instrument), Richmann (formula that Black's result limits). A promotion adds one full life.

**Co-authors of a main result who stay supporting** (a judgement; the user can reverse each one): Meusnier (chapter 6), Travers (chapter 32), Lindemann (chapter 38). The reason is in the entry.

**Supporting persons of the map (16):** Huygens, Savery, Newcomen, Priestley, Berthollet, Davy, Trevithick, Berzelius, Liebig, Clément, Newlands, L. Meyer, Kekulé, Couper, Ostwald, Haber. **Brief persons of the map (5):** Hornblower, Giddy, Wöhler, Lecoq, Winkler. Hornblower and Giddy are supporting in one chapter each (4 and 13); the level is fixed in step 6.

**Field labels of the 5 new core persons** (from general knowledge; step 6 checks them): Papin: engine builder, physicist of heat. Helmholtz: physicist of heat. Van der Waals: physicist of heat. Wien: physicist of heat. Perrin: physicist of heat, chemist (his chair was in physical chemistry). The other 32 labels are in `HANDOFF.md` (step 5 result).

## Counts (script `check_chapters.py`, and counts by hand where stated)

See `HANDOFF.md`, section "Plan step 7 result", for the numbers of the last run.
