# ponytail: one-shot copy of the chapter 9 step 6 reports into EVIDENCE.md (Part 14), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib, datetime
from fractions import Fraction as F
R = pathlib.Path(".ignore/step6/ch09")

# --- checks by the S6c agent (printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
# reading dates and weekdays
assert all(wd(D(1801, 10, d)) == "Fri" for d in (2, 16, 30))                      # Dalton's three evenings, p. 535
assert wd(D(1800, 6, 27)) == "Fri" and wd(D(1802, 11, 12)) == "Fri" and wd(D(1803, 10, 21)) == "Fri"
assert wd(D(1803, 1, 28)) == "Fri" and wd(D(1803, 1, 13)) == "Thu"                # diffusion paper: 28 Jan. (image), not 13 Jan.
assert wd(D(1802, 12, 8)) == "Wed" and wd(D(1802, 12, 23)) == "Thu"               # Henry: signed 8 Dec., read 23 Dec. 1802
assert D(1801, 9, 23) + datetime.timedelta(days=4 * 30 + 10) == D(1802, 1, 31)    # 11 pluviose an X (1 Vendemiaire an X = 23 Sept. 1801)
assert wd(D(1802, 1, 31)) == "Sun" and wd(D(1808, 12, 31)) == "Sat"               # the "Institut readings are Mondays" pattern fails here
assert D(1804, 9, 23) + datetime.timedelta(days=4 * 30) == D(1805, 1, 21) and wd(D(1805, 1, 21)) == "Mon"   # 1 pluviose an XIII
assert [wd(D(1813, 12, d)) for d in (6, 13, 20)] == ["Mon"] * 3 and wd(D(1813, 12, 11)) == "Sat" and wd(D(1813, 11, 29)) == "Mon"
assert (D(1802, 1, 31) - D(1801, 10, 30)).days == 93 and (D(1803, 1, 28) - D(1802, 11, 12)).days == 77
assert 1802 - 15 == 1787 and wd(D(1787, 3, 24)) == "Sat"                         # Charles "depuis 15 ans" counted back; Dalton's first journal entry
# the origin of the table
assert wd(D(1803, 9, 6)) == "Tue" and wd(D(1803, 12, 22)) == "Thu" and wd(D(1804, 1, 10)) == "Tue"
assert wd(D(1804, 8, 6)) == "Mon" and wd(D(1804, 8, 26)) == "Sun" and (D(1804, 8, 26) - D(1804, 8, 6)).days == 20
assert (D(1804, 8, 6) - D(1803, 10, 21)).days == 290 and (D(1805, 11, 6) - D(1803, 10, 21)).days == 747 and wd(D(1805, 11, 6)) == "Wed"
assert wd(D(1808, 1, 14)) == "Thu" and wd(D(1808, 1, 28)) == "Thu" and wd(D(1804, 1, 28)) == "Sat" and wd(D(1804, 2, 1)) == "Wed"
# lives
assert wd(D(1766, 9, 5)) == "Fri" and wd(D(1778, 9, 6)) == "Sun" and wd(D(1778, 12, 6)) == "Sun"
assert [wd(D(1822, 7, d)) for d in (6, 7, 8, 14, 15)] == ["Sat", "Sun", "Mon", "Sun", "Mon"]
assert wd(D(1783, 12, 1)) == "Mon" and wd(D(1804, 8, 24)) == "Fri" and wd(D(1804, 9, 16)) == "Sun"
assert wd(D(1809, 11, 13)) == "Mon" and wd(D(1809, 11, 15)) == "Wed" and wd(D(1809, 12, 26)) == "Tue" and wd(D(1818, 2, 12)) == "Thu"
assert wd(D(1837, 4, 18)) == "Tue" and wd(D(1844, 5, 20)) == "Mon" and wd(D(1844, 7, 27)) == "Sat" and wd(D(1850, 5, 9)) == "Thu"
# arithmetic of the papers
assert F(1, 10) * 180 / 50 == F(9, 25)                                              # Dalton 1800: 1/10 of the bulk per 50 degrees, over 32 to 212 F = 0.36
assert 157 * 10 - 23 == 1547 and 1570 - 55 == 1515 and 1515 + 32 == 1547            # Dalton 1801: the zero from the ratio 10:11
assert abs(157 / (1.325 ** (1 / 3) - 1) - 23 - 1573.4) < 0.05                       # the exact ratio gives 1573.4 below freezing
assert 1321 + 4 == 1325 and abs(1000 * 1.376 - 1376) < 1e-9
assert abs(80 / 213.33 - 0.375) < 1e-4 and abs(100 / 266.66 - 0.375) < 1e-4 and abs(37.5 / 100 - 0.375) < 1e-12   # Gay-Lussac: both fractions are 3/8
assert abs(80 / 113.33 - 0.375) > 0.3                                               # with a first digit 1 the two fractions would not agree
assert F(21, 57) == F(7, 19) and 2 * 36 == 72                                       # 1805: 36 and 72 of nitrous gas
assert abs(79 / 64 + 21 / 27 - 2.0122) < 1e-4 and abs(1.234 + 0.778 - 2.012) < 1e-9 # absorption of the mixed gases, per 100 of water
cube = {1: F(1), 2: F(1, 8), 3: F(1, 27), 4: F(1, 64), 5: F(1, 125)}
assert abs(float(cube[3]) * 100 - 3.7037) < 1e-3 and abs(float(cube[4]) * 100 - 1.5625) < 1e-4
assert abs(3.7 / 3.7037 - 1) < 0.002 and abs(1.53 / 1.5625 - 1 + 0.0208) < 0.001   # Henry: oxygen, azotic gas
assert abs(1.61 / 1.5625 - 1 - 0.0304) < 0.001 and abs(1.61 / 1.56 - 1 - 0.0321) < 0.001  # hydrogen: 3.0 to 3.2 per cent, not "within 3"
assert abs(5 / 3.7037 - 1 - 0.35) < 0.005 and abs(1.40 / 3.7037 - 1 + 0.62) < 0.005 and abs(2.01 / 1.5625 - 1 - 0.286) < 0.005
assert 41 + 24 + 17 + 8 + 8 + 4 + 1 == 103                                          # the 103 FLAGs of the vapours agent
# the sums of the 1805 table (the paper prints no composition; compositions are the notebook rule, binary and ternary)
H, N, C, O, S, P = 1.0, 4.2, 4.3, 5.5, 14.4, 7.2
def eq(a, b): return abs(a - b) < 0.051
assert eq(N + H, 5.2) and eq(O + H, 6.5) and eq(P + H, 8.2) and eq(S + H, 15.4) and eq(N + 2 * O, 15.2) and eq(C + O, 9.8)
assert eq(C + 2 * O, 15.3) and eq(S + O, 19.9) and eq(S + 2 * O, 25.4)             # nine sums that hold
assert not eq(N + O, 9.3) and eq(N + O, 9.7) and not eq(2 * N + O, 13.7) and eq(2 * N + O, 13.9)   # nitrous gas and nitrous oxide: the two that differ
assert eq(C + H, 5.3) and eq(C + 2 * H, 6.3)                                        # olefiant gas and carburetted hydrogen on the same rule
assert 9.7 - 9.3 > 0.39 and 13.9 - 13.7 > 0.19

def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def rows(text, prefix):
    # every "### L-xx" block up to the next heading; asserts the ids run 1..n without a gap
    L = text.splitlines(); out = []; ids = []; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"9-(\d+))\s*$", L[k])
        if m:
            ids.append(int(m.group(2))); j = k + 1
            while j < len(L) and not re.match(r"#{1,3} ", L[j]): j += 1
            out += L[k:j]; k = j
        else: k += 1
    assert ids == list(range(1, len(ids) + 1)), (prefix, ids)
    return "\n".join(out).strip("\n"), len(ids)
def bullet_rows(text):
    # the vapours report has its ledger rows as bullet lines "- L-P9-n: ..." in section 8.7
    L = text.splitlines(); i = next(k for k, l in enumerate(L) if l.startswith("### 8.7 Ledger rows"))
    j = next(k for k in range(i + 1, len(L)) if L[k].startswith("### 8.8 "))
    out = [l for l in L[i + 1:j] if l.strip()]; ids = [int(re.match(r"- L-P9-(\d+):", l).group(1)) for l in out]
    assert ids == list(range(1, len(ids) + 1)), ids
    return "\n".join(out), len(ids)

names = ("essays", "vapours", "table", "lives")
rep = {n: (R / f"ch09-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
titles = {"essays": "Dalton, Experimental Essays (Manchester Memoirs vol. 5 part 2, read 2, 16 and 30 Oct. 1801) and the heat and cold of air (read 27 June 1800); Gay-Lussac, Annales de chimie 43 pp. 137-175 (read 31 Jan. 1802); Dalton 1808 on both (OCR)",
          "vapours": "Dalton, Essays II and III (the force of vapour, evaporation); the papers of 1805 (atmosphere, read 12 Nov. 1802; diffusion, read 28 Jan. 1803; absorption, read 21 Oct. 1803); W. Henry, Phil. Trans. 93 (1803) and its appendix; comparison with chapter 4",
          "table": "Dalton, the table of p. 287 (1805) and Part I of A New System (1808, rules and Plate IV); the origin and the date of the table (Roscoe and Harden 1896; Thomson 1830, 1807 and 1810; Thomson and Wollaston, Phil. Trans. 98); Davy 1800",
          "lives": "lives of Dalton and Gay-Lussac; W. Henry, Thomas Henry, Charles, Thomson; new Davy rows; timeline 1783 to 1850; 38 tie events; images; usual stories tested"}
H14 = "# PART 14. Step 6 reports for chapter 9 (seventeenth session, 2026-12-12)"
ev = ["", H14, "", "Copied by `code/ch09/ch09_copy_step6.py`, word for word, from `.ignore/step6/ch09/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger prefixes are L-E9 (essays; 13 rows), L-P9 (vapours; 19 rows, as bullet lines), L-T9 (table; 24 rows) and L-V9 (lives; 31 rows). The summaries of the essays, table and lives reports are longer than the 600 words that the brief allows (750, 652 and 617 words); they are copied as written. Not reached by any agent: the vapours source 6 (periodical notices of the papers); the table source 5 in part and source 6 (Davy 1812 and 1826, Higgins, Richter, Proust); the page images of Dalton 1808 for the essays task (OCR only); the third edition of Thomson's System (1807; no scan found); Charles's own text (none found).", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 14.{k} {titles[n]} (file `ch09-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 9 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-essays", "TASK-vapours", "TASK-table", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
e, p, t, v = (rep[x] for x in names)
erows, ne = rows(e, "E"); prows, npp = bullet_rows(p); trows, nt = rows(t, "T"); vrows, nv = rows(v, "V")
assert (ne, npp, nt, nv) == (13, 19, 24, 31), (ne, npp, nt, nv)
LH = '# Chapter 9, "Dalton: gases, vapours and the weights of atoms" (1800 to 1810)'
MARKS = """## Marks of the S6c agent (chapter 9; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (6 items; all agree with the reports).** Scratch folder `~/AppData/Local/Temp/claude/s/ch09/s6c/`. (a) A number: the whole table of p. 287 of the Memoirs 2nd series vol. 1 (`memoirsofliterar01lite`, leaf 313): the 21 names, the 21 numbers and the order agree with the table report 1.2 (L-T9-2). (b) A quote: the footnote of p. 286 (leaf 312): "* Subsequent experience renders this conjecture less probable." (L-T9-5). (c) A date: p. 259 (leaf 279): "Read Jan. 28, 1803." (the diffusion paper; the digit 2 is in the old form). (d) A tie quote: Henry, Phil. Trans. 93, p. 33 (`s3id13528410`, leaf 47; leaf = page + 14): "Of the cause of these variations I was not aware, till my friend Mr. Dalton suggested, that they probably depended on the variable amount of the residues" (L-P9-17). Two more: p. 535 of Dalton's essays (`bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_5`, leaf 575): "READ Oct. 2, 16 AND 30, 1801." (L-E9-1); Arago, Oeuvres tome 3, p. 2 (leaf 10): "naquit le 6 septembre 1778, à Saint-Léonard" (L-V9-16).
2. **The footnote of p. 286 reads "experience", not "experiments".** The table report read it on the image (1.3). The vapours report read "experiments" from the OCR (section 4 and L-P9-14). The image shows "experience". Use the image reading. The page is not headed "First" and the word "atom" is not on pp. 271 to 287. The last two entries (carburetted hydrogen from stag. water 6.3; olefiant gas 5.3) and the run 15.4, 15.3, 15.1 are not in the order of the numbers.
3. **Reading dates (decisions).** The diffusion paper was read on 28 Jan. 1803, a Friday (image, S6c; 13 Jan. 1803 was a Thursday; the date "13 Jan." is not on the page). The paper on the atmosphere was read on 12 Nov. 1802 (a Friday; image by the vapours agent; the printed text holds sentences of July 1804). The absorption paper was read on 21 Oct. 1803 (a Friday; image by the table agent). Dalton's three essays were read on 2, 16 and 30 Oct. 1801 (all Fridays; image, S6c); the page does not say which essay was read on which day (L-E9-1). The paper on compression of air was read on 27 June 1800 (a Friday). Henry signed on 8 Dec. 1802 (a Wednesday) and was read on 23 Dec. 1802 (a Thursday). Gay-Lussac read on 11 pluviôse an X = 31 Jan. 1802 (a Sunday; computed from 1 vendémiaire an X = 23 Sept. 1801). The volume of 1805 has an Advertisement of 6 Nov. 1805 (a Wednesday). From 30 Oct. 1801 to 31 Jan. 1802 is 93 days; from 12 Nov. 1802 to 28 Jan. 1803 is 77 days.
4. **The printed table of 1805 (p. 287) cannot be the text read on 21 Oct. 1803 unchanged.** The entry "carburetted hydrogen from stag. water 6.3" rests on experiments that began on 6 Aug. 1804 (a Monday; Roscoe and Harden p. 29, REC), 290 days after the reading; the print was finished 747 days after it (Advertisement of 6 Nov. 1805). The footnote of p. 286 is a change after the reading. **Whether the other 20 entries were read in 1803 is not decided by a document.** The usual "Dalton's table of 1803" is the notebook table of Tuesday 6 Sept. 1803 (14 entries; oxygen 5.66), not the printed one (L-T9-12, L-T9-13, L-T9-17). The table has no composition and no derivation (L-T9-2, L-T9-3). Five values of the weight of oxygen are printed or written from 1803 to 1808: 5.66, 6.5, 5.5, 6 and 7. The book does not write "Dalton's table of 1803 was printed in 1805".
5. **Sum test of the 1805 entries: two counts that differ, and why.** The 1805 paper prints no composition, so every sum test needs an assumed composition. (a) The table agent used the compositions of 1808 and found 7 of 12 sums equal and 5 different (nitrous gas, nitrous oxide, sulphuretted hydrogen, alcohol, sulphuric acid). (b) The vapours agent used the sulphur compounds on 1:1 and 1:2 (the notebook rule) and found 11 of 13 equal and 2 different. Both agree on the nitrous pair: nitrous gas 9.3 against azote + oxygen 4.2 + 5.5 = 9.7; nitrous oxide 13.7 against 2 azote + oxygen = 8.4 + 5.5 = 13.9. The copy script asserts nine sums that hold on the notebook rule (ammonia 5.2, water 6.5, phosphuretted hydrogen 8.2, sulphuretted hydrogen 15.4, nitric acid 15.2, gaseous oxide of carbone 9.8, carbonic acid 15.3, sulphureous acid 19.9, sulphuric acid 25.4) and the two that differ. The book states both counts and the composition that each one assumes.
6. **"Charles's law" (decision).** One document: Gay-Lussac, Annales de chimie 43, p. 157 (image, read by the essays agent and the lives agent): the citizen Charles "avait remarqué depuis 15 ans" the equal expansion, did not publish it, and showed Gay-Lussac his apparatus (L-E9-6 = L-V9-20). The year 1787 is a count back from 1802 (asserted by the script), not printed. No text of Charles was found. Gay-Lussac names Berthollet and Laplace (p. 140; L-E9-5) and does not name Dalton on pp. 137 to 175. Dalton 1801 does not name Gay-Lussac (the pages read). Dalton 1808 names Gay-Lussac at pp. 9, 11 to 12, 19, 127 and 158 (OCR) and writes that Gay-Lussac's experiments "immediately succeeded" his own (p. 9; L-E9-8). The words "Charles", "Dalton's law" and "partial pressure" are not in the OCR of Part I of 1808. Arago (1852) says that Gay-Lussac did not know Dalton's work (L-V9-23; a judgement of 1852, an inference from an absence). The book writes the sentence of Gay-Lussac as the one document and does not print "Charles's law" as a law that Charles published.
7. **The expansion numbers (printed against computed).** Dalton 1801 (Essay IV, pp. 595 to 602): 1000 parts at 55 degrees become 1325 at 212 degrees, which is 1321 + 4 for the glass; the intervals of p. 599 add to 155, not 157; the zero of heat is 1547 degrees below freezing from the rounded ratio 10:11 (157 x 10 - 23 = 1547), and the exact ratio 10:10.9834 gives 1573.4. Dalton gives up the cube conjecture in 1808 (p. 12; L-E9-9). Dalton 1800: 1/10 of the bulk for 50 degrees means 0.36 over 32 to 212 F. Gay-Lussac: 100 become 137,50 (0.375); 80/213,33 and 100/266,66 are both 3/8, and agree only when the first digit of each denominator is read as 2 (7 times zoom, essays agent; with a first digit 1 the ratio would be 0.706). Dalton 1808 takes 1000 at 32 degrees to 1376 at 212 "according to Gay Lussac's and my own experiments" (L-E9-10). Gay-Lussac's six trials differ by 0.21 on 37.5. How the gas itself was dried for air, hydrogen, oxygen and nitrogen is not printed.
8. **The steam table (decision).** The table of the force of vapour is printed from -40 to 325 F (pp. 559 to 563) and was measured only from 32 to 212 F (p. 555); the range beyond is a geometric extension with a diminishing ratio (p. 558). The book writes "printed from -40 to 325, measured from 32 to 212". The comparison with chapter 4 (Dalton 2.63 times Robison at 40 F, 1.50 at 60 F, 1.10 at 150 F, 1.007 at 210 F, 0.84 at 260 and 280 F; within 4.1 per cent of Watt's Table IV from 213 to 268 F; within 3 per cent of Southern from 72 to 182 F) uses numbers copied from `ch04-steam.md` (REC), not new page images. The vapours agent counts 103 FLAGs (41 + 24 + 17 + 8 + 8 + 4 + 1; asserted); none changes a verdict. The figures 6.18 and 23.36 inches in the paper of 1805 are not derived in the paper (NO).
9. **Henry and the cube rule (decision).** The cube rule gives 1/27 = 3.70 and 1/64 = 1.5625 per 100 of water. Henry's appendix at 60 F: oxygen 3.7 (0 per cent), azotic gas 1.53 (-2.1 per cent), hydrogen 1.61 (+3.0 per cent against 1.5625; +3.2 per cent against Dalton's printed 1.56) fit; nitrous gas 5 (+35 per cent against 1/27), carburetted hydrogen 1.40 (-62 per cent against 1/27) and carbonic oxide 2.01 (+29 per cent against 1/64) miss. The report says "within 3 per cent" for the three that fit; the hydrogen figure is 3.0 to 3.2 per cent, so the book writes "about 3 per cent". Three of six gases fit. Henry's law (the quantity absorbed is as the pressure) rests on at least 50 experiments, up to 3 atmospheres, **none printed** (L-P9-15). Both men credit the other: Dalton p. 280 "This was discovered by Mr. Wm. Henry, before either he or I had formed any theory on the subject" (L-P9-13) and "reciprocal communications" (p. 279; L-T9-4); Henry p. 33 "my friend Mr. Dalton suggested" the residues (L-P9-17, image, S6c) and, in the appendix p. 274 (undated), the mechanical theory "suggested to me" by Dalton (L-P9-16, L-P9-19). L-T9-4, L-P9-13 and L-P9-19 overlap. No document of the time states a priority between them.
10. **Births, honours, meetings (decisions).** Dalton was born on 5 Sept. 1766 (a Friday; W. C. Henry p. 1, OCR, type H; the register of the Friends was not opened; L-V9-1). Gay-Lussac: Arago prints 6 Sept. 1778 (image, S6c; L-V9-16); the usual date is 6 Dec. 1778 (fr.wikipedia, SEC, not tested); both days were Sundays; no civil record was found. The book writes "6 Sept. 1778 by Arago; 6 Dec. by later texts". William Henry received the Copley Medal in 1808 and was elected FRS in 1809 (Wikipedia list, SEC; L-V9-26); "Copley 1824" is not supported. Dalton and Gay-Lussac met three times, on 8, 14 and 15 July 1822 (Monday, Sunday, Monday), by Dalton's own journal (W. C. Henry pp. 164 to 166; Roscoe pp. 178 to 180; OCR; one party; L-V9-11); the DNB sentence "Gay-Lussac called on Dalton" is supported for 14 July only. Joule took lessons from Dalton from 1834 to 18 Apr. 1837 (a Tuesday; Reynolds 1892 p. 27, from the diary of B. A. Joule; L-V9-13); Reynolds does not say that Joule took his method from Dalton (the visitor tie of the chapter entry; type H).
11. **Weekdays.** The pattern "the Institut readings of the documents are Mondays" (6, 13, 20 Dec. 1813; 21 Jan. 1805; 8 July 1822) fails for 31 Jan. 1802 (a Sunday) and 31 Dec. 1808 (a Saturday). The two dates are not confirmed by a printed day in the reports (L-E9-3: "agent's conversion"). The book prints 31 Jan. 1802 as the conversion of 11 pluviôse an X and does not print the day of 31 Dec. 1808. Thomson's visit of 26 Aug. 1804 is a Sunday (20 days after 6 Aug. 1804; L-T9-18 = L-V9-8); the date is from Thomson's journal as he printed it in 1830 (type R); the weekday is flagged by the lives and table reports and is not explained by them. The "dinner of 26 Dec. 1809 with Davy and Wollaston" (a Tuesday) has no document.
12. **Chapter 10 boundary.** Gay-Lussac's law of combining volumes (read 31 Dec. 1808) is the first main result of chapter 10 (`CHAPTER-LIST.md`). This chapter uses Gay-Lussac only for the memoir of 1802 and for his life and ties. Thomson's letter to Dalton on the memoir (13 Nov. 1809, a Monday; L-V9 row D36) is named in one line (tie E14).
13. **Lengths of the summaries.** The summaries of the essays (750 words), table (652) and lives (617) reports exceed the 600 words of the briefs; the vapours summary has 593. The pipeline says to copy word for word, so none was shortened.
14. **Images (lives report Part G; copied into `LIVES.md`).** Public domain by the holder's statement: Dalton, the engraving by Worthington after Joseph Allen (Commons `Dalton John desk.jpg`; the PD tag is the US tag); Gay-Lussac, the lithograph by Delpech (Commons `Gaylussac.jpg`; SHI Public Domain Mark); the balloon plate of 1884 (SHI ldg0a5b; label it "later view": it is 60 to 80 years after the event); Charles and Robert, the print of 1783 (Library of Congress cph.3a03436; LoC says Marie-Noël Robert, Wikipedia says Nicolas-Louis Robert). Excluded: the Wellcome files (CC BY). **Do not list the Commons file `Jacques Charles.jpg` as Charles: its description names Guillaume Amontons.** No public-domain portrait of William Henry or Thomas Henry was found. Reused by reference: Davy (`ch08-lives.md` section 9), Berthollet (`ch06-lives.md` section 10), Laplace, Lavoisier, Marie-Anne (`ch05-lives.md` section 9, `ch07-lives.md` Part 9).
15. **Rows that repeat a row of this chapter, or an earlier chapter.** No row of chapter 9 repeats a row of chapters 3 to 8 by claim (the S6c agent scanned `LEDGER.md` for Dalton, Henry, Gay-Lussac, Charles, Thomson, Berthollet, Davy, Robison, Southern, Crawford, Irvine, Amontons and vapour). Reuse by reference, not by row: Davy's life, `8:L-V8-x` and `ch08-lives.md` section 5; the Davy-Rumford texts, chapter 8; Berthollet, `ch06-lives.md` section 10; Lavoisier, Laplace and Marie-Anne, `ch05` and `ch07` lives; the steam numbers of Robison, Watt and Southern, `ch04-steam.md` (Southern's own rows: `4:L-S4-5`, `4:L-S4-17`, `4:L-S4-18`); Black and Irvine on the zero of heat, `ch03-black.md` 5.4 and `ch07-inputs.md` 2.4 (Crawford 1779 `7:L-I7-7`); Amontons's air-spring rows, `2:L-T2` and `2:L-T8`. Inside chapter 9: L-E9-6 = L-V9-20 (Charles, p. 157); L-T9-18 = L-V9-8 (Thomson, 26 Aug. 1804); L-T9-4, L-P9-13 and L-P9-19 overlap (Henry's credit); L-E9-1 and the lives row D21 give the same reading dates; L-E9-5 and L-V9-17 (Berthollet, tie E26) are two accounts, one of 1802 by Gay-Lussac (D) and one of 1852 by Arago (R).
16. **Not done by the S6c agent.** No page image was read beyond the six items of mark 1; the other quotes are as the agents marked them (IMG or OCR). The leaf 291 of the 1805 volume (p. 271, "Read October 21, 1803.") was downloaded and not re-read. No new search for Charles, for the third edition of Thomson (1807), for Dalton's letter of invitation to the Royal Institution, for the managers' minutes, for the Friends' register or for the civil record of Gay-Lussac. Git Bash refused every command, as in chapter 8; PowerShell and Python were used. No result depends on the failure.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch09/ch09_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 14). Cite a row of this chapter as `9:L-E9-1`, `9:L-P9-1`, `9:L-T9-1`, `9:L-V9-1`.", "",
       MARKS, "",
       "## Rows from the essays report (prefix L-E9)", "", erows, "",
       "## Rows from the vapours report (prefix L-P9; bullet lines, section 8.7)", "", prows, "",
       "## Rows from the table report (prefix L-T9)", "", trows, "",
       "## Rows from the lives report (prefix L-V9)", "", vrows, "",
       "## Tie events (lives report, Part E)", "", sec(v, r"# PART E\.", r"# PART F\."), "",
       "## Timeline 1783 to 1850 (lives report, Part D)", "", sec(v, r"# PART D\.", r"# PART E\."), "",
       "## Dalton 1801, Essay IV: tables of experiments (essays report 1.7)", "", sec(e, r"### 1\.7 Tables of experiments", r"### 1\.8 "), "",
       "## The zero of heat side by side (essays report 1.9)", "", sec(e, r"### 1\.9 Zero of heat", r"### 1\.10 "), "",
       "## Dalton 1800: table of experiments (essays report 2.3)", "", sec(e, r"### 2\.3 Table of experiments", r"### 2\.4 "), "",
       "## Gay-Lussac 1802: table of every experiment (essays report 3.4)", "", sec(e, r"### 3\.4 Table of every experiment", r"### 3\.5 "), "",
       "## The two papers side by side (essays report 3.11)", "", sec(e, r"### 3\.11 The two papers", r"### 3\.12 "), "",
       "## Dates and the tests of the priority stories (essays report 3.12)", "", sec(e, r"### 3\.12 Dates", r"### 2\.6 "), "",
       "## Dalton 1800 against Black, Irvine, Crawford, Lavoisier and Laplace (essays report 2.6)", "", sec(e, r"### 2\.6 Source 2 against", r"## SOURCE 4\."), "",
       "## Verdicts on the step 5 rows (vapours report 8.8)", "", sec(p, r"### 8\.8 Verdicts", r"### 8\.9 "), "",
       "## Table of each experiment (vapours report 8.9)", "", sec(p, r"### 8\.9 Table of each experiment", r"### 8\.10 "), "",
       "## The theories of a vapour side by side (vapours report 8.10)", "", sec(p, r"### 8\.10 The theories", r"### 8\.11 "), "",
       "## Dates (vapours report 8.11)", "", sec(p, r"### 8\.11 Dates", r"### 8\.12 "), "",
       "## Recomputation of the 21 entries of the table of 1805 (table report 1.7)", "", sec(t, r"### 1\.7 Recomputation", r"### 1\.8 "), "",
       "## Compare 1805 with 1808, entry by entry (table report 2.4)", "", sec(t, r"### 2\.4 Compare 1805", r"### 2\.5 "), "",
       "## The three tables side by side: 1803, 1804, 1805 and Thomson 1807 (table report 3.8)", "", sec(t, r"### 3\.8 The three tables", r"### 3\.9 "), "",
       "## Table of dates, 1789 to 1827 (table report 3.9)", "", sec(t, r"### 3\.9 Table of dates", r"## 4\. Source 4"), "",
       "## The data behind each number (table report 7.1)", "", sec(t, r"### 7\.1 Table of the data", r"### 7\.2 "), ""]
lv = ["", "---", "", "# Chapter 9 persons (from `EVIDENCE.md` REPORT 14.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 9)", "",
      "- Birth of Dalton: 5 Sept. 1766 (W. C. Henry p. 1, OCR; the register of the Friends not opened). Birth of Gay-Lussac: 6 Sept. 1778 by Arago (p. 2, IMG, compared by the S6c agent); 6 Dec. 1778 is the usual date (SEC, not tested); no civil record found.",
      "- Dalton and Gay-Lussac met on 8, 14 and 15 July 1822 (Dalton's own journal; one party). Dalton rehearsed his first lecture at the Royal Institution with Davy on 10 Jan. 1804 (Dalton's letter; who invited him, and the fee: not found).",
      "- Charles: one document, Gay-Lussac 1802 p. 157 (\"depuis 15 ans\"; 1787 is a count back, not printed). The Commons file `Jacques Charles.jpg` may show Amontons: do not use it as Charles. William Henry, Copley Medal 1808. The visitor tie of the chapter entry (Joule's lessons, 1834 to 18 Apr. 1837) rests on Reynolds 1892 and the diary of B. A. Joule (type H).",
      "- Label weakness: only Arago pp. 2 and 9 and Gay-Lussac 1802 p. 157 are page images in the lives report; the other life rows are OCR or Wikipedia (SEC). Image-check rows L-V9-1, 2, 3, 6, 11, 12, 15, 18 and 25 before print.", "",
      "# Life sheet of Dalton (whole life; lives report Part A)", "", sec(v, r"# PART A\.", r"# PART B\."), "",
      "# Life sheet of Gay-Lussac (whole life; lives report Part B)", "", sec(v, r"# PART B\.", r"# PART C\."), "",
      "# William Henry, Thomas Henry, Charles, Thomson, Davy (lives report Part C)", "", sec(v, r"# PART C\.", r"# PART D\."), "",
      "# Images, public domain only (lives report Part G)", "", sec(v, r"# PART G\.", r"# PART H\."), ""]
for fn, add, key in (("EVIDENCE.md", ev, H14), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 9 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
print("PASS")
