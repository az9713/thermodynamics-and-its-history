# Chapter 1, "The spring of the air" (1660 to 1680): plan from step 6

Status: written 2026-12-10, eleventh session, by the main agent. **It is a plan, not book text.** The user has not reviewed it.

Sources of this plan: the summaries, the episode proposals, the chains and the input lists of the three step 6 reports (`EVIDENCE.md` Part 6, REPORT 6.1 to 6.3). The main agent did not read the page maps. It downloaded 4 page images and compared 4 items with them; 4 of 4 agree (list below). Each other statement here is a claim of an agent, with the label that the agent gave it. Step 8 writes the chapter from the page maps; it must open a page again only where this file says "open".

**Checked by the main agent on the page image (4 of 4 agree):** Boyle, Defence p. 63 (leaf 76): the Towneley sentence of tie event E3, word for word. Hooke, Micrographia p. 225 (leaf 355): "August the second 1661", "having lately heard of Mr. *Townly's Hypothesis*", the siphon "6 7/8 inches", "exactly nine and twenty inches". Power p. 122 (leaf 154): Boyle's book "excited and stirr'd up the noble Soul of my ever honoured Friend, Mr. *Townley*, together with me, to attempt these following Experiments". Boyle, Defence p. 60 (leaf 73, full-size image, crop): condensation row AA = 42: B = 04 6/16, E printed 33 1/7; 29 2/16 × 48/42 = 33 2/7, so the printed E is an error, as the agent says.

Files that belong to this plan: `LEDGER.md` (60 ledger rows L-B, L-P, L-V and 11 tie events of this chapter), `LIVES.md` (life sheets of Boyle and Hooke; short lives of Towneley, Power, Mariotte, Linus, Brouncker). Check scripts of the agents, copied to `code/ch01/step6-checks/` (main ones: `cond_check.py`, `rar_check.py`, `fire_gain.py`, `check_power_hooke.py`, `check_mariotte.py`, `age_check.py`). They read page files of a scratch folder that can be gone; the number checks are the part to keep.

## 1. What step 6 changes in the chapter entry

| Item | `CHAPTER-LIST.md` or step 5 said | Step 6 found (label of the agent) |
|---|---|---|
| Boyle's law | Boyle's two tables of 1662 and the reciprocal proportion | Both tables transcribed in full (IMG): condensation 25 rows, rarefaction 19 rows. Boyle states no law: he calls it "the *Hypothesis*, that supposes the pressures and expansions to be in reciprocal proportion" (p. 60), "Mr. *Townley*'s Theory" (p. 64), and "shall not venture to determine whether or no the intimated Theory will hold universally and precisely" (p. 62, not p. 63). |
| The table itself | no arithmetic test | Three faults in the condensation table: AA = 42 (E printed 33 1/7, computed 33 2/7; seen by the main agent); AA = 17 (D off by 1/16 in); AA = 16 (printed B 58 2/16 is likely 58 12/16). Six E cells rounded. Largest residual D − E: 1.0625 in (AA = 12); rarefaction relative residual −5.46 % to +34.45 %. |
| Boyle's own accuracy claim | — | p. 67: at four times the extent the column "differ'd not a quarter of an Inch" from theory; his table gives 5/16 in. |
| The air pump | "Hooke built the air pump" (usual story) | 1660 pp. (6) to (7) (IMG): Boyle "put both Mr. *G.* and *R. Hook*" to contrive it; "the last nam'd Person fitted me with a Pump". The name Greatorex is **not printed** (the lives report adds it in brackets: the text must not). |
| The unnamed observer of Defence p. 64 | usual reading: Hooke | Not named on the page. The text says "an observer whom Boyle does not name". |
| Power and Towneley | "Experiments 9 to 11, 3 tubes" | 2 glass tubes (Exp. 9 and 10 one tube; Exp. 11 "another Tube"). Dates: 27 April 1661 (Pendle Hill); licence 5 Aug 1663; title page 1664; preface 1 Aug 1661 (all IMG). Power's measured volume is 0.45 % to 2.33 % below the reciprocal law in all six runs. "four Proportionals": the four terms are not printed. |
| Hooke 1665 | Observ. LVIII, pp. 222 to 227, page not seen | Pages 222 to 228 read (IMG). Two series: first trials 1660 ("the year before"); second 2 August 1661 after he heard of Towneley's hypothesis. Tables p. 224 (19 rows, no hypothesis column) and p. 226 (15 rows, column 29·24/V). The atmosphere argument continues to p. 228. |
| Mariotte | 1679 (1676 not proved); does not cite Boyle (1717 OCR) | First printing read on e-rara images. No 1676 edition found in any page or record. His cases are values computed from the law, not tables of readings. "Boyle" not found in the pages read; the OCR is poor and 232 pages were not all read on images: **"Mariotte does not name Boyle" stays unproved.** His helper is "le Sieur Hubin" (1679), not "Aubin" (1717 reprint OCR). |
| Linus | brief person | Linus 1661 names "*Robertus Boylus*" (pp. 95 to 96, IMG) and proposes the funiculus (p. 24). Boyle 1662 answers by name (title page, IMG). No Linus reply after 1662 found. Linus is the Jesuit Francis Line, catalogued as "Hall, Francis". |
| Boyle 1673 | gain of weight in sealed retorts; no weighing before opening (recollection) | Confirmed for the trials read: no trial weighs the sealed vessel before it is opened. 11 gains recomputed: metals 0.233 % to 1.25 % (assumes 480 grains to the ounce; Boyle does not state it). Exper. V: "I heard the outward Fire rush in" (IMG; "Fire" as printed). |
| Papin with Boyle | "1676 to 1679" (map, type H) | **Not confirmed.** Documents: 22 May 1679 Hooke introduces Papin at the Royal Society (Birch, History vol. 3, p. 486, IMG); Boyle's Continuation, Latin 1680 (Papin's "Memorials", Papin's pump; OCR); Papin, A New Digester, 1681 ("making some Experiments about Compression for Mr. Boyle"; OCR). The map and `CHAPTER-LIST.md` must change "1676 to 1679" to "1679 to 1681". |

## 2. Results that the chapter takes from earlier chapters

None. Chapter 1 depends on no chapter. It uses three results of other persons, stated with the label "use of work": Torricelli's tube (Boyle 1660), Pascal's mountain trial (Defence p. 58; Power p. 131; Mariotte p. 192), Guericke's pump (1660 p. 5).

## 3. The episodes (plan)

Eight episodes, in the order of the dated work. Each has situation, work, consequence (design 3.4). Status labels in square brackets.

**1.1 Oxford, 1659 to 1660. The pump and the man who made it.**
- Situation. Entrance of Boyle: whole early life from `LIVES.md` (Lismore, Earl of Cork, Eton, the tour with Marcombes, the lost bills of 1642 and two years at Geneva, the father's death, Stalbridge, Oxford from 1654). Entrance of Hooke (Waller 1705; Birch: Hooke "lived with Mr. Boyle"; who paid him is not found: say so).
- Work. Guericke's pump needed "two strong men for divers hours"; Boyle sets "Mr. *G.*" and Hooke to the task; Hooke "fitted me with a Pump" (pp. (6) to (7)). Experiment 17: the Torricelli tube in the receiver; the mercury falls to "within an Inch"; Boyle cannot "reduce them into any *Hypothesis*" (p. 114) [measured finding, no rule]. The letter is dated "*Becon's-field* this 20th. of December, 1659" (style not known).
- Consequence. The book is read in Lancashire (1.2) and in Liège (1.3).

**1.2 Townley Hall and Pendle Hill, 1660 to 27 April 1661. Power and Towneley measure the spring.**
- Situation. Power: Boyle's book "excited and stirr'd up" him and Towneley (p. 122; seen by the main agent). Trials "at Townley-Hall, in the years 1660. and 1661." with Richard, John and Charles Townley and George Kemp (p. 121).
- Work. Exp. 9 to 11, table p. 129, definitions and "four Proportionals" p. 130 [measured finding: four items; Power's proportion is not stated: the book states it as AD : AE = BC : CD and computes each row, label "reconstruction by this book"]. Readings are decimals with a bar (28|4 = 28.4).
- Consequence. Towneley's "Hypothesis" reaches Boyle (Defence p. 63; tie E3; how is not stated: "was pleased to inform me", and "the great distance betwixt our places of residence") and Hooke ("having lately heard", 2 Aug 1661).

**1.3 Liège, 1661. A cord in the tube: Linus against Boyle.**
- Situation. Linus, Tractatus de corporum inseparabilitate (London 1661): praises Boyle and names him (pp. 95 to 96).
- Work. The funiculus (p. 24) as a model of the time, later rejected; what it predicts, and why the reciprocal proportion is a test of it [model of the time; derivation only as far as Linus states it]. Power and Linus: "confess'd to me himself" (Power p. 140): a meeting (**open p. 140 for the full sentence and the date**).
- Consequence. Boyle's Defence (1662) is written against Linus by name: the dispute is in two directions (see section 4).

**1.4 The stair and the mirror, 1661 to 1662. Boyle's two tables.**
- Situation. The Defence, Part II, chap. V; the funiculus shown "*needless*" (p. 57).
- Work. The J-tube on a pair of stairs, the first tube broken, paper scales in inches and quarters, the looking-glass (pp. 58 to 59). The condensation table (p. 60) and the rarefaction table (p. 64) in full [measured finding, four items]: (1) measurement equation p = B + C, p = C − B, E = C·A₀/A; (2) the data; (3) Boyle's inference in his words ("Hypothesis", "want of exactness", p. 62); (4) uncertainty by method (c) or (d) of design 3.6 rule 6 (one reading per row, so method (b) is not available; the scale is quarters of an inch for the air and sixteenths for the mercury: step 8 decides between (c) and (d) and names it). The three faults of the table and the p. 67 claim. Credit: Towneley (p. 63), an unnamed observer and Brouncker (p. 64).
- Consequence. 12 Nov 1662: the Royal Society takes Hooke as Curator of Experiments, with thanks to Boyle "for dispensing with him" (Birch, History vol. 1, p. 124; IMG; tie E6).

**1.5 London, 1662 to 1665. Hooke's two series and the height of the air.**
- Situation. Hooke's change: assistant at Oxford to Curator (12 Nov 1662) to curator for life with the Cutler salary (11 Jan 1664 OS = 1665 NS). Micrographia names Boyle "my particular Patron" (preface).
- Work. Tables p. 224 and p. 226; "the Elater of the Air is reciprocal to its extension, or at least very neer" (p. 227) [measured finding; rows with strength ≤ 6 in deviate by 8 % to 55 % with no comment]. The atmosphere as 1000 slices of 35 ft (pp. 227 to 228) [derivation: finite-difference model under constant gravity and constant temperature, not stated]. Layer 2: dp = −ρg dz with ρ ∝ p, the exponential profile, and the divergence of Hooke's discrete sum (the book proves it).
- Consequence. The rule is in print in three English books by 1665. Next dated act: Boyle's sealed retorts, 1673.

**1.6 London, 1673. Fire weighed in a sealed glass.**
- Situation. Boyle's late working life in London (from April 1668, at Lady Ranelagh's house in Pall Mall).
- Work. New Experiments to make Fire and Flame Ponderable: the weights before and after, the gains 0.233 % to 1.25 % [measured finding, four items; the weight system is not stated: state the 480-grain assumption]. Boyle weighs after the glass is opened; no trial weighs the sealed vessel first [gap named at the step].
- Consequence. Gives to chapter 5: Lavoisier repeats the trial with the weighing that Boyle did not make.

**1.7 Paris, 1679. Mariotte's "loy de la nature".**
- Situation. Mariotte at the Académie royale des sciences (entry 1666 or 1668: two values in the sources). No document ties him to Boyle or Hooke ("no tie found", with the list searched).
- Work. Two barometer-tube tests with "le Sieur Hubin" (pp. 22 to 25); the rule (p. 27); bent-tube cases; Problems I to III; the diving bell; the bottle under the pump (336 against 335 lignes) [the cases are computed from the law: label them so; the algebra follows]. Units: pouces and lignes (1 pouce = 12 lignes).
- Consequence. Two names for one rule. The book gives the documents and the dates, and makes no choice of priority.

**1.8 London, 22 May 1679. Papin enters (exit to chapter 2).**
- Situation. Hooke introduces Papin at the Royal Society (Birch, History vol. 3, p. 486, IMG; tie E10).
- Work. None proved here. Papin works for Boyle on compression and uses his own pump (Continuation 1680, OCR; New Digester 1681, OCR) [**open the preface page of the Continuation before a quote is used**].
- Consequence. Gives to chapter 2: the vacuum under a piston, and Papin.

## 4. The rules of the design, applied to this plan

- **Ties with a quote (lives report E1 to E11):** Boyle and Hooke (E1, E2, E5, E6, E9), Boyle and Towneley (E3), Moray, Boyle, Hooke and Brouncker (E5, E6), Power and Towneley (E7, OCR; the others report has p. 121 to 122 on the image), Hooke and Papin (E10), Boyle and Papin (E11, OCR). E9 (Boyle's letter of 18 Dec 1680): **the addressee is to be confirmed on the image.**
- **Decision of the main agent on Boyle and Linus (the user can change it): tie (dispute in print in two directions).** Linus 1661 writes against Boyle by name (IMG); Boyle 1662 answers by name (IMG). The rule of `BOOK-DESIGN.md` 3.8 asks for no further answer. The lives report hesitated because Linus did not answer again; the rule does not require that.
- **Boyle and Brouncker (E4):** judgement in print, not a tie.
- **No tie found:** Boyle and Mariotte; Hooke and Mariotte; Hooke and Towneley; Hooke and Power; Boyle and Power (Power judges Boyle in print only).
- **Lives (L).** Entrance of Boyle (whole life: early, working, late) and of Hooke. Four marks for Boyle: whole life, setback (1642 bills, debt, Geneva; IMG), change (1642 to 1644; IMG) filled; **stakes: not found** for the air work (offers of the Eton provostship and of the Royal Society presidency are documented but are not stakes of the work). Hooke: all four filled (stakes: patent share and "to be publickly owned the Author and Inventor", Waller p. v, IMG).
- **Measured finding (P).** Four in this chapter: Boyle's two tables, Power, Hooke, Boyle 1673. Mariotte's cases are not measurements.
- **Cross-over (S).** None, as the entry says. The pump is the engine of chapter 2.

## 5. Proofs and computations that step 8 must add

1. The four items of each measured finding (Boyle ×2, Power, Hooke, Boyle 1673), with the uncertainty method named, and the residuals computed by saved code.
2. Power's proportion stated and computed row by row (Power prints no computation).
3. Hooke: the discrete atmosphere model, the continuous model, and the divergence of the discrete sum.
4. Mariotte: Problems I to III and the diving bell, algebra in full.
5. Linus's funiculus: what it predicts for the J-tube, so the table is a test of it (only from what Linus states).
6. Numbers with two values: AA = 42 (33 1/7 printed, 33 2/7 computed); Boyle's "quarter of an Inch" against 5/16; Hooke 5 2/16 (text) against 5 3/16 (table); Power 14|2 (text) against 14|02 (table).

## 6. First printings against reprints

- Mariotte 1679 against the Oeuvres 1717: "Hubin" against "Aubin"; the 1717 OCR has "16" and "172" for "6" and "112". The book quotes 1679.
- Boyle: the book quotes the 1660 and 1662 first printings, not Birch's Works (1744, 1772).

## 7. Open before use, not found

- Open: Power p. 140 (Linus) and p. 147; Boyle 1673 Exper. III, IV, VI (OCR only); Papin's preface in the Continuation; the Clarendon quote on holy orders (L-V15, OCR); the addressee of the letter of 18 Dec 1680 (E9); Linus, Cap. XVIII and the table of contents; Boyle's Examen of Hobbes (no image found).
- Not legible: some fractions of the rarefaction table (A = 1½, 14; E numerators at A = 1½, 10, 12, 16, 18, 20, 24); 1660 p. 113 (3/8 or 5/8); Hooke p. 226 rows 768 and 960.
- Not found: the date of Boyle's chap. V trials; Towneley's "short Discourse"; the name behind "Mr. G."; a Linus reply after 1662; who paid Hooke at Oxford; any Boyle–Mariotte or Hooke–Mariotte document; the date of the Hubin tests; Mariotte's privilege leaf; portraits of Lady Ranelagh, Power, Towneley, Linus; an authenticated portrait of Hooke (none exists).

## 8. What step 6 did not do

- No reviewer derived a result (user's rule: one review per chapter, at its end).
- The main agent read no page map; it compared 4 items on 4 pages.
- The 26 image entries of the lives report (section 9) are not downloaded and not checked for reuse status.

## 10. Continuity: the 8 episodes are one story (design of chapter 17, section 10, applied)

1. **One question for the chapter:** does the pressure of air follow a law of number? Each episode says what it adds and what is still open. 1.4 gives the tables but Boyle refuses to call it a law; 1.5 says "or at least very neer"; 1.7 calls it "loy de la nature". The chapter ends with the question still in the form "how exact, and at what temperature?", which chapter 9 takes up.
2. **One physical object: a column of mercury that holds air in a glass tube.** It is in 1.1 (Torricelli's tube in the receiver), 1.2 (the tube on Pendle Hill), 1.3 (Linus's cord in the same tube), 1.4 (the J-tube on the stair), 1.5 (Hooke's siphon), 1.7 (Mariotte's tubes). 1.6 changes the glass to a sealed retort; 1.8 changes it to a cylinder and piston.
3. **The consequence of one episode is the situation of the next**, by a dated document: Boyle 1660 → Power p. 122 (the book is read); Power and Towneley → Defence p. 63 and Hooke p. 225 (the hypothesis travels); Linus 1661 → the Defence title (the answer by name); Defence 1662 → Birch, History p. 124 (Hooke released to the Society, 12 Nov 1662); Micrographia 1665 → 1673 (no documented cause: two dates only); 1673 → 1679 (no documented cause: two dates only); 22 May 1679 → chapter 2.
4. **Time goes forward**, except for the entrances of Boyle (1.1) and Hooke (1.1, 1.5), told in the same prose.
5. **One notation:** p (pressure, inches of mercury), V (volume, the author's spaces or divisions), and the author's own columns mapped to them in one table at the chapter head. One numbering of results for the chapter.
6. **The persons stay on stage:** Towneley (1.2, 1.4, 1.5), Hooke (1.1, 1.4 unnamed, 1.5, 1.8), Boyle in each episode but 1.7, where his absence from Mariotte's pages is the point.

**The check for step 8:** for each of the 7 joins, the last paragraph of one episode and the first of the next share a named person, a dated document, and the tube.

## 9. The chapter timeline, 1655 to 1680 (from the lives report, section 6, word for word)

| Date | Act | Source and page | Type | Label |
|---|---|---|---|---|
| 1653 | Power and Towneley repeat Pascal on Beacon Hill (Roddy) | Roddy 2020 article | H | SEC |
| June 1654 | Boyle goes to Oxford | Birch Life pp.110 to 111 | R | OCR |
| about 1655 | Oxford meetings; Hooke in the group | Waller | R | OCR |
| 1656 or 57 | Hooke's pendulum | Waller p. iv | R | IMG |
| 1658 or 9 | Hooke perfects the air pump for Boyle | Waller p. iii; Birch Life p.111 | R | IMG |
| 1660 | Boyle, New Experiments Physico-Mechanical, Oxford; Hooke named | Boyle 1660 p.(7) | D | IMG |
| 28 Nov 1660 | Brouncker at the Gresham meeting that founds the Society | MacTutor | H | SEC |
| 1660 | Patent agreement drafted (Brouncker, Boyle, Moray, Hooke); year after the Restoration, exact date not printed | Waller p. v | R | IMG |
| 1660 to 1661 | Power and Towneley experiments at Towneley Hall | Power 1664 Ch. VIII | D | OCR |
| 24 March 1661 | Power's letter read at the Royal Society | Birch vol 1 p.~81 | D | OCR |
| 27 April 1661 | Power and Towneley at Pendle Hill | Power 1664 | D | OCR |
| 1 Aug 1661 | Power's preface dated at New Hall | Power 1664 | D | OCR |
| 14 Sept 1661 | RS registrar writes to Towneley and Power | Roddy | H | SEC |
| 15 Oct 1661 | Power's weather-glass on Halifax Hill | Power 1664 | D | OCR |
| 1661 | Linus, Tractatus de Corporum Inseparabilitate | catalogue and leaf 2 | D | IMG (dedication only) |
| 1662 (before July; not printed) | Towneley informs Boyle; shows Boyle a draft | Defence p.63 | D | IMG |
| 14 July 1662 NS | Huygens writes to Moray with objections touching Boyle's Defence | Birch vol 1 (leaf 108) | D | OCR |
| 15 July 1662 | Charter: Brouncker first president; Boyle on council | Birch vol 1 p.88 | D | IMG |
| 1662 | Boyle, Defence against Linus (and Hobbes), in the second edition, London for Robinson, Oxford | Defence title (TCP text) | D | SEC for the title; IMG for pp.63, 64 |
| 5 Nov 1662 | Moray proposes a curator | Birch vol 1 p.123; Waller p. ix | D | IMG |
| 12 Nov 1662 | Hooke accepted, Boyle thanked; Brouncker moves experiment on velocity | Birch vol 1 p.124; Waller p. ix | D | IMG |
| 27 June 1664 | Hooke put to the scrutiny | Waller p. xi | R | IMG |
| 1664 | Power, Experimental Philosophy | RS record | H | SEC |
| 11 Jan "1664" OS | Hooke curator for life | Waller p. xi | R | IMG |
| 1665 | Hooke, Micrographia | Commons record | D | REC |
| 1665 | Boyle declines Eton | Birch Life pp.149 to 150 | R | OCR |
| 1665 | Plague; Society breaks up to 14 March "166½" | Waller p. xi | R | IMG |
| 1666 | Mariotte enters the Paris Academy (or 1668; sources differ) | DSB; BnF | H | SEC |
| 1668 | Mariotte's letter from Dijon on the blind spot | DSB | H | SEC |
| April 1668 | Boyle moves to Pall Mall, London | Birch Life pp.110 to 111 | R | OCR |
| 15 April 1672 | Towneley to Oldenburg on thermometers | Birch vol 3 (leaf 51) | D | OCR |
| 6 Oct 1674 | Linus letter on Newton's colours (Phil Trans ix p.217) | Wikipedia citing DNB | H | SEC |
| 1675 | Linus, rainbow paper, Phil Trans x (26 Sept per DNB) | archive.org metadata | D | REC |
| 15 Nov 1675 | Linus dies at Liege | DNB via Wikipedia | H | SEC |
| 1676 | Hooke's Heliscopes postscript on the patent treaty | Waller p. v | R | IMG |
| 1676 or 1679 | Mariotte's air essay (sources differ) | Larousse; DSB | H | SEC |
| 18 Oct 1677 | Hooke records Brouncker "in great passion" at the Society | MacTutor quoting Hooke's diary | D (diary) | SEC |
| Oct and Nov 1677 | Hooke Secretary; Williamson succeeds Brouncker as president | Waller; MacTutor | R/H | OCR/SEC |
| 22 May 1679 | Hooke introduces Papin to the Society | Birch vol 3 p.486 (minutes of 22 May read on p.487) | D | IMG |
| 29 May 1679 | Papin shows softened calves' feet and liquors | Birch vol 3 pp.486 to 487 | D | IMG |
| 1679 (later) | Council pays Papin 18 pence per letter; Hooke offers 20 pounds a year and lodging at Gresham College | Birch vol 3 (leaves 495, 508) | D | OCR |
| 1680 | Boyle, Continuation, Second Part (Latin); Papin helper | Boyle Continuation preface | D | OCR |
| 30 Nov 1680 | Boyle chosen president | Birch Life p.251 | R | IMG |
| 18 Dec 1680 | Boyle's letter declining, to Hooke | Birch Life p.251 | R | IMG |
| 1681 | Papin, A New Digester | Papin | D | OCR |

---
