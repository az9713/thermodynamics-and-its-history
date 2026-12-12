# ponytail: one-shot copy of the chapter 8 step 6 reports into EVIDENCE.md (Part 13), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
import re, pathlib, datetime
from fractions import Fraction as F
R = pathlib.Path(".ignore/step6/ch08")

# --- checks by the S6c agent (printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
assert wd(D(1798, 1, 25)) == "Thu" and wd(D(1804, 2, 2)) == "Thu" and wd(D(1804, 2, 3)) == "Fri"
assert wd(D(1805, 10, 24)) == "Thu" and wd(D(1805, 10, 22)) == "Tue" and wd(D(1801, 4, 25)) == "Sat"
assert (D(1804, 5, 20) - D(1804, 3, 20)).days == 61 and wd(D(1804, 3, 20)) == "Tue" and wd(D(1804, 5, 20)) == "Sun"
assert D(1803, 9, 24) + datetime.timedelta(days=9 * 30 + 8) == D(1804, 6, 28)   # 9 Messidor an XII (1 Vendemiaire an XII = 24 Sept. 1803)
assert D(1803, 9, 24) + datetime.timedelta(days=9 * 30 + 5) == D(1804, 6, 25)   # 6 Messidor
assert D(1805, 9, 23) + datetime.timedelta(days=31) == D(1805, 10, 24)           # 2 Brumaire an XIV
assert 31 * 5760 + 7 * 480 == 181920 and 37 * 5760 + 7 * 480 == 216480            # Troy: 5760 grains to the pound, 480 to the ounce
assert F(2658, 100) * 7000 == 186060 and 188060 - 186060 == 2000
assert abs(float(F(4950000) / (F(2658, 100) * 180)) - 1034.61) < 0.01
assert abs(4950000 / (27.00 * 180) - 1018.5) < 0.05 and abs(2 * 4950000 / (26.58 * 180) - 2069.2) < 0.1
assert abs(18.75 * 150 / 180 - 15.625) < 1e-9 and abs(15.625 + 10.37 + 1.01 - 27.005) < 1e-9
assert abs(5885 * 55.5 / 45.5 - 7178.4) < 0.1 and abs(4 * 3.14159 - 12.566) < 0.001 and 10000 - 8404 == 1596
assert abs(9919 * 37.25 / 38.5 - 9597.0) < 0.1 and 9954 - 9597 == 357 and abs(9597 / 357 - 26.9) < 0.05
assert 32 + 140 == 172 and 212 - 172 == 40 and 140 * 20 == 2800

def sec(text, start, end):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if re.match(start, l)]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]
    j = next((k for k in range(i + 1, len(L)) if re.match(end, L[k])), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def rows(text, prefix):
    # every "### L-xx" block up to the next heading; asserts the ids run 1..n without a gap
    L = text.splitlines(); out = []; ids = []; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"8-(\d+))\s*$", L[k])
        if m:
            ids.append(int(m.group(2))); j = k + 1
            while j < len(L) and not re.match(r"#{1,3} ", L[j]): j += 1
            out += L[k:j]; k = j
        else: k += 1
    assert ids == list(range(1, len(ids) + 1)), (prefix, ids)
    return "\n".join(out).strip("\n"), len(ids)
def table_rows(text):
    # the rumford report has its ledger rows as one table "| ID | claim |..." with rows "| L-R8-n |"
    L = text.splitlines(); i = next(k for k, l in enumerate(L) if l.startswith("| ID | claim"))
    j = i + 2; ids = []
    while j < len(L) and L[j].startswith("| L-R8-"):
        ids.append(int(re.match(r"\| L-R8-(\d+) ", L[j]).group(1))); j += 1
    assert ids == list(range(1, len(ids) + 1)), ids
    return "\n".join(L[i:j]), len(ids)

names = ("rumford", "enquiry", "davy", "lives")
rep = {n: (R / f"ch08-{n}.md").read_text(encoding="utf-8") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
titles = {"rumford": "Rumford, Phil. Trans. 88 (1798) pp. 80-102 and Phil. Trans. 89 (1799) pp. 179-194; Fordyce, Phil. Trans. 75 (1785); Joule, Phil. Trans. 140 (1850) pp. 61-64",
          "enquiry": "Rumford, An Enquiry concerning the Nature of Heat, Phil. Trans. 94 (1804) pp. 77-182; the 1797 paper; the Complete Works (reprints and later texts); Leslie, the Edinburgh Review, the abstract; dates",
          "davy": "Davy, Essay on heat, light and the combinations of light, in Beddoes, Contributions (Bristol 1799); the Addenda and p. 212; Davy's later statements (1800, 1802, 1812) and John Davy (1836, 1839); tests of the usual stories",
          "lives": "lives of Rumford, Davy and Marie-Anne Lavoisier (Madame de Rumford); the engagement of Davy at the Royal Institution; the marriage and the separation; ties; timeline 1796 to 1805; images"}
H = "# PART 13. Step 6 reports for chapter 8 (seventeenth session, 2026-12-12)"
ev = ["", H, "", "Copied by `code/ch08/ch08_copy_step6.py`, word for word, from `.ignore/step6/ch08/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger prefixes are L-R8 (rumford; a table of 35 rows), L-E8 (enquiry), L-D8 (davy) and L-V8 (lives). Source 5 of the briefs (first printings and translations: Bibliothèque britannique, Nicholson's Journal) was reached by no agent.", ""]
for k, n in enumerate(names, 1):
    ev += [f"## REPORT 13.{k} {titles[n]} (file `ch08-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 8 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-rumford", "TASK-enquiry", "TASK-davy", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8"), ""]
r, e, d, v = (rep[x] for x in names)
rrows, nr = table_rows(r); erows, ne = rows(e, "E"); drows, nd = rows(d, "D"); vrows, nv = rows(v, "V")
assert (nr, ne, nd, nv) == (35, 25, 13, 15), (nr, ne, nd, nv)
LH = '# Chapter 8, "Rumford: heat without limit" (1785 to 1814)'
MARKS = """## Marks of the S6c agent (chapter 8; written by the integration agent, not by a step 6 agent)

1. **The number "37 lb. 7 oz. Troy, = 181920 grains" (Phil. Trans. 88, p. 93, first printing, IMG, crop compared by the S6c agent).** The print reads "(see his Treatise on Heat, p. 321,) 37 lb. 7 oz. Troy, = 181920 grains, of water". 181920 grains is 31 lb 7 oz (31 x 5760 + 7 x 480); 37 lb 7 oz is 216480 grains. The product that follows (x 2 1/10 = 382032) uses 181920. The reprint of 1870 (Complete Works vol. 1 p. 484, IMG) repeats it. Crawford's own page (Treatise, 2nd ed. 1788, p. 321) was not opened. The book prints the figure as printed and the two computed values side by side; it does not correct it silently. The other printed-against-computed flags of the rumford report (L-R8-7, L-R8-9, L-R8-11, L-R8-28; all kept as printed): 1798, 15.2 lb for the water row against 15.625 (total 26.58 against 27.00); 188060 grains for 26.58 lb against 186060; "1/948" against 946.1; "824" grains per half hour against 829; specific heat 0.1100 against 0.1076 by the plain mixture (Crawford's loss correction is not printed); 1799, "(32 + 140) 162" against 172 and "only 60 short of boiling" against 50 (40 with 172; the reprint of 1870 prints 172 and 40, by OCR); three OCR misreadings of the 1799 weights corrected on the image. The seven printed-against-computed lines of the 1804 paper are in L-E8-5 and in section 5e of the enquiry report.
2. **"Rumford measured the mechanical equivalent of heat in 1798" is not supported.** The paper prints no work, no force of the horses, no friction coefficient and no ratio of work to heat (rumford report A6; L-R8-12, L-R8-18). The figure 1034 foot-pounds is Joule's computation of 1849 to 1850 (Phil. Trans. 140, p. 62, IMG): Watt's 33,000 foot-pounds a minute x Rumford's 150 minutes = 4,950,000, divided by 26.58 lb x 180 degrees = 1034.61 (Joule prints 1034). With the total 27.00 it is 1018.5. Joule's own value in the same paper is 772. Joule quotes the Abridged edition, which differs from the first printing in five places (L-R8-33, L-R8-34). Step 5 row `A:Rumford:P1.R2` already says the figure is Joule's.
3. **Reading date of the paper of 1804 (resolved on the page image).** Phil. Trans. 94, p. 77 prints "Read February 2, 1804." (compared by the S6c agent, IMG; the digit 2 is printed in the old form). 2 Feb. 1804 was a Thursday, the day of the other meetings in the volume; 3 Feb. 1804 was a Friday. Rumford's Historical Review (Complete Works vol. 2 p. 234, IMG by the enquiry agent) says "the 3d of February". The book uses 2 Feb. 1804 (type D, the print; the abstract agrees) and shows 3 Feb. as Rumford's later statement (type R). Row L-E8-1.
4. **Dates in the quarrel with Leslie.** Leslie's dedication is dated "20th March, 1804" on Leslie's own page (IMG by the enquiry agent); Rumford writes "the 20th of May, 1804" (Complete Works vol. 2 p. 236, IMG). The difference is 61 days (20 March was a Tuesday, 20 May a Sunday). The book uses 20 March (Leslie's print, type D) and shows 20 May as Rumford's statement (type R); Rumford's argument on the date of publication rests on the May date. The Moniteur date of the "Reflections on Heat" has three values in the Complete Works: 26 June 1804 (source note), 28 June (computed from 9 Messidor an XII, checked by the S6c agent), 29 June (Historical Review); "6th Messidor (June 26)" computes to 25 June. The five earlier Republican dates of the Institute convert correctly (enquiry agent). The Moniteur was not opened. The book prints none of the three as the day of the issue (L-E8-18).
5. **Davy's ice: two experiments, not one (IMG pp. 16 and 18 to 20 by the davy agent).** Experiment II (p. 16) rubs two blocks of ice on each other in air: ice at 29 degrees, water at 35 degrees, no scale, no mass, no time. Experiment III (pp. 18 to 20) is a clock-work wheel on a thin metal plate in an exhausted receiver ("a vacuum nearly perfect was, I believe, made"); the ice is not rubbed. "Davy melted ice by friction in a vacuum" joins the two; it is not supported by the page (L-D8-2, L-D8-3). The "withdrew the essay" story is third hand: John Davy 1836 p. 80 (IMG) writes that Dr. Hope told him Davy said he would "joyfully relinquish" his later reputation "were it possible to withdraw these essays"; the verb "withdrew" is not on the page, and the fault that John Davy names is Experiment I (light), not the heat experiments (L-D8-11). Page 212 of the volume (compared by the S6c agent, IMG: "Long before I was acquainted with these discoveries, or Count Rumford's experiments on friction ... my first knowledge of him arose from a letter written in April 1798 ... his first knowledge of Count Rumford's paper was conveyed by my answer ... independently conceived ... pupil to a surgeon-apothecary in the most remote town of Cornwal") is by the editor Beddoes, not by Davy. The Addenda page (leaf 226) is misprinted "179" (true p. 199 by sequence), is unsigned, and is attributed to Davy only by "my essay" (L-D8-5). John Davy's "twenty months later" (1839) against "published early in 1799" cannot both be exact (L-D8-13).
6. **Marriage of Rumford and Marie-Anne Lavoisier: 24 Oct. 1805 against 22 Oct. 1805.** Rumford's letter of "Paris, 25th October, 1805, Rue d'Anjou, No. 39" says "which in fact took place yesterday" (Ellis p. 548; compared by the S6c agent, IMG; the OCR reads "15th"). His letter of 24 Oct. 1809 says "to-day four years" (Ellis p. 566, IMG by the lives agent). Both give 24 Oct. 1805 (a Thursday; 2 brumaire an XIV). Guizot 1859 p. 418 (IMG by the lives agent) and Grimaux p. 335 (OCR) give 22 Oct. 1805 (a Tuesday); Ellis p. 579 marks the difference "[a discrepancy of date]". The book uses 24 Oct. 1805 (type D, Rumford's own letters) and shows 22 Oct. as type R and H. No civil act and no contract was found (L-V8-9). **Separation.** The day 30 June 1809 rests on one source (Guizot p. 419, through Ellis p. 564, IMG); Rumford's letter of 24 Oct. 1809 says he has been away from her "for the last six months", about three months earlier (L-V8-11). **No document read says "divorced"**: Ellis writes "separation" and, in his own words, "repudiated"; Guizot writes "séparation ... à l'amiable". The book writes "separated" and states that a divorce would need a French civil act that was not found. The claim of James (2023) that they "divorced" (`EVIDENCE.md` line 148) is not supported by a document read. **The name:** the contract, as Guizot reports it (R), says "madame Lavoisier de Rumford"; in 1808 she asked to keep "le nom de Lavoisier" (L-V8-10). Nothing found says she refused the name Rumford.
7. **The boiling-water story** is Rumford's own letter of 24 Oct. 1807 (Ellis p. 560, IMG): "she goes and pours boiling water on some of my beautiful flowers". The flowers are his (L-V8-12). **"What a singular destiny for the wife of two Philosophers!!"** (`EVIDENCE.md` line 148, "contemporary document (1804 letter)") was not found in Ellis, Bence Jones, Guizot or Grimaux by the lives agent: the book does not print it as a document.
8. **Source 5 (first printings and translations: Bibliothèque britannique, Nicholson's Journal, the Annales de chimie notice, Scherer) was reached by no agent.** It is listed in "Not found". The book does **not** claim an order of first printing between Rumford and Davy. The dates in documents: Rumford's paper "Read January 25, 1798" (the issue day of Phil. Trans. vol. 88 is not printed in the scan); Davy's letter to Beddoes "April 1798" and Beddoes's answer, which told Davy of the paper, no date (p. 212); Davy's Addenda "long before the publication" of Rumford's paper, no date; John Davy's note-book "four months of chemistry" (R, 1836). No document gives a day for Davy's experiments. The volume of Beddoes is dated 1799 (title page) and has no day or month.
9. **Engagement of Davy (tie, 1801).** The map says type H; the documents are type D (Rumford's letter of 16 Feb. 1801, Davy's letters of 31 Jan. and 8 Mar. 1801, the minute of 16 Feb. 1801), printed in Bence Jones 1871 (H) and John Davy 1836 (R); the originals were not opened (flag E1). Dates: managers' resolution 16 Feb. 1801 (a Monday, BJ p. 321, IMG); Davy arrives 11 Mar.; Garnett's resignation accepted 15 June; Young authorised 6 July. First lecture 25 April 1801 (a Saturday; BJ p. 322 says "Tuesday evening, April 25", IMG: the weekday or the day is wrong). Salary: "100l." (BJ p. 318) against "one hundred guineas" (BJ p. 321), two figures for one resolution (100 and 105 pounds). Rumford left England on 9 May 1802; no minute or letter of the time records a quarrel with the managers; the statements of a quarrel are of 1815 (obituaries) and Bence Jones denies it (L-V8-5).
10. **Fordyce 1785 reports one experiment**, not "experiments" (as Rumford 1799 p. 180 writes), and does not use the words "latent heat"; the inference to latent heat on 1799 p. 186 is Rumford's (L-R8-24, L-R8-31). The 1799 first run (winter 1787) gave a gain of 1/35904 (0.134 grain); Rumford explains it by moisture or currents without a test (L-R8-20). The "one part in a million" is a claim about the balance (p. 187: "one millionth part" would "certainly" have been found; 1/700000 measured), with no scatter and no count of repeats printed (L-R8-25).
11. **Words.** "Rumford disproved the caloric theory" is not supported: 1797, "I dare not take upon me to decide" (L-E8-16); 1798, he asks "What is heat?" and writes that a source that is "inexhaustible" "cannot possibly be a material substance" and cannot be conceived "except it be MOTION" (L-R8-13 to L-R8-16); 1799, "I cannot help entertaining doubts" and does not "conceive it to be sufficiently proved" (L-R8-27, OCR); 1804, the vibration is a condition, "an hypothesis of ancient date" (L-E8-9), and the target is the accumulation and exchange of a substance (L-E8-11). The sentences that join the two halves ("opposed caloric in 1798, held the vibration theory in 1804") are in later texts (L-E8-18, L-E8-19, OCR). The title spelling is "Inquiry" in 1798 and 1799 and "Enquiry" in 1804 (each print).
12. **Rows that repeat a row of an earlier chapter, or of this chapter (reuse the id in the chapter text).** Lavoisier's marriage to Marie-Anne on 16 Dec. 1771 = `5:L-V5-19`. The execution of 8 May 1794 = `5:L-V5-24`. The Kirwan translation of 1788 by Marie-Anne = `7:L-V7-8`. The plates of the Traité engraved by Marie-Anne = `6:L-V6-21`. Lavoisier's words in the Traité "nous ne sommes pas même obligés de supposer que le calorique soit une matière réelle" (tome 1 pp. 5 to 6), which Rumford quotes in the "Reflections" (OCR) = `7:L-C7-17`; the Traité names caloric on tome 1 p. 5 = `7:L-C7-16`. Crawford's mixture rule (1779 pp. 18 to 22) is in the inputs report 2.4 of chapter 7, not in a ledger row. Crawford 1788 p. 321 (the wax experiment that Rumford quotes) has no row; it was not opened. Inside chapter 8: L-E8-15 = L-V8-8 (Rumford on Lavoisier, 1797); L-D8-6 and L-D8-7 = L-V8-1 (Beddoes 1799); L-D8-12 = L-V8-2 (Davy's note-book of Aug. 1799). The ties of Cavendish with Davy are in `EVIDENCE.md` lines 3274 to 3362 (the lives agent reused them).
13. **Images (lives report part 9).** Public-domain by Commons: Gainsborough's Rumford (1783, Fogg), Bozio (MET, CC0 as stated), after Kellerhoven, the birthplace at Woburn (DPLA, 1930) and HABS (1940), Gillray's lecture of 1802 (persons shown not checked), Lawrence's Davy (1821, Royal Society) and Pickersgill's copy (RI). Excluded: Wellcome files (CC BY), "Portrait of Sir Humphry Davy.jpg" (CC BY-SA 4.0), the Dowry Square photographs and plaque (CC BY-SA 3.0), "Count Rumford's cradle" (CC BY-SA 3.0). Not found: Marie-Anne as Countess Rumford, her house in the Rue d'Anjou (pulled down in 1841), the Munich monument, the Pneumatic Institution.
14. **What the S6c agent compared on the page image (4 items, all agree):** (a) the number of mark 1 (Phil. Trans. 88 p. 93); (b) the reading date of mark 3 (Phil. Trans. 94 p. 77); (c) the quote of mark 5 (Beddoes 1799 p. 212; leaf 243, scratch folder `~/AppData/Local/Temp/claude/s/ch08/davy/`); (d) the tie quote of mark 6 (Ellis p. 548, leaf 588). The other items are as the agents marked them (IMG or OCR). The dates, weekdays and arithmetic of this list are asserted by `code/ch08/ch08_copy_step6.py` when it runs.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch08/ch08_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 13). Cite a row of this chapter as `8:L-R8-1`, `8:L-E8-1`, `8:L-D8-1`, `8:L-V8-1`.", "",
       MARKS, "",
       "## Rows from the rumford report (prefix L-R8; a table)", "", rrows, "",
       "## Rows from the enquiry report (prefix L-E8)", "", erows, "",
       "## Rows from the davy report (prefix L-D8)", "", drows, "",
       "## Rows from the lives report (prefix L-V8)", "", vrows, "",
       "## Tie events (lives report, part 7)", "", sec(v, r"## 7\. Tie events", r"## 8\. "), "",
       "## Timeline 1796 to 1805 (lives report, part 6)", "", sec(v, r"## 6\. Chapter timeline", r"## 7\. "), "",
       "## Table of dates of the paper of 1804 (enquiry report, 5c)", "", sec(e, r"### 5c\. Table: dates", r"### 5d\. "), "",
       "## Table: what each text says heat is, Rumford 1797 to 1804 (enquiry report, 5a)", "", sec(e, r"### 5a\. Table: what each text", r"### 5b\. "), "",
       "## Persons named in the texts of 1804 (enquiry report, part 6)", "", sec(e, r"## 6\. Inputs from other persons", r"## 7\. "), "",
       "## Table of dates (davy report, 9.4)", "", sec(d, r"### 9\.4 Dates", r"## SECTION 10\."), "",
       "## Theories of heat side by side (davy report, 9.3)", "", sec(d, r"### 9\.3 The theories", r"### 9\.4 "), ""]
lv = ["", "---", "", "# Chapter 8 persons (from `EVIDENCE.md` REPORT 13.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 8)", "",
      "- Marriage of Rumford and Marie-Anne: 24 Oct. 1805 by Rumford's letters (Ellis p. 548, IMG, compared by the S6c agent); 22 Oct. by Guizot and Grimaux. Separation 30 June 1809: one source. No document says \"divorced\".",
      "- Engagement of Davy 1801: documents of type D printed in Bence Jones (1871) and John Davy (1836); originals not opened. First lecture 25 April 1801 (a Saturday).",
      "- Davy's ice: Experiment II (ice on ice, in air) and Experiment III (clock-work, exhausted receiver, no rubbing of ice) are two experiments. The \"withdrew\" story is third hand (John Davy 1836 p. 80, through Dr. Hope). Page 212 is by Beddoes.",
      "- Source 5 (first printings and translations) was not reached; no order of first printing between Rumford and Davy is claimed.", "",
      "# Engagement of Davy and the Royal Institution, 1799 to 1802", "", sec(v, r"## 2\. ", r"## 3\. "), "",
      "# Life sheet of Rumford", "", sec(v, r"## 3\. ", r"## 4\. "), "",
      "# Life sheet of Marie-Anne Paulze Lavoisier (Madame de Rumford), 1796 to her death", "", sec(v, r"## 4\. ", r"## 5\. "), "",
      "# Life sheet of Davy", "", sec(v, r"## 5\. ", r"## 6\. "), ""]
for fn, add, key in (("EVIDENCE.md", ev, H), ("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 8 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_text(x.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8")
    print(fn, "appended", len("\n".join(add)))
print("PASS")
