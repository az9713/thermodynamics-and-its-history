# ponytail: one-shot copy of the chapter 16 step 6 reports into EVIDENCE.md (Part 21), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch15/ch15_copy_step6.py. Run once; a second run prints "already copied". `--dry` builds everything and writes nothing.
# Differences from chapter 15: (1) the ledger rows are of three shapes: blocks `### L-S16-n` (scale, 12) and `### L-F16-n` (freezing, 15), a table `| A16-n |` (account, 22; the ids have no "L-"), a table `| L-V16-n |` (lives, 30);
# (2) no line of an earlier part of EVIDENCE.md is changed: the file is only appended to (the correction of the peerage date of chapter 17 is a mark in LEDGER.md and a line in CH16-PLAN.md).
import re, pathlib, datetime, sys
from fractions import Fraction as F
DRY = "--dry" in sys.argv
R = pathlib.Path(".ignore/step6/ch16")

# --- checks by the S6c agent (weekday by Python datetime; printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1848, 6, 5), "Mon"), ((1849, 1, 2), "Tue"), ((1849, 1, 12), "Fri"), ((1849, 4, 30), "Mon"), ((1850, 1, 21), "Mon"), ((1851, 3, 17), "Mon"),
      ((1850, 1, 10), "Thu"), ((1850, 1, 14), "Mon"), ((1850, 1, 31), "Thu"), ((1848, 12, 9), "Sat"), ((1846, 9, 11), "Fri"), ((1846, 10, 13), "Tue"),
      ((1846, 5, 11), "Mon"), ((1846, 5, 10), "Sun"), ((1846, 7, 1), "Wed"), ((1846, 7, 6), "Mon"), ((1847, 2, 1), "Mon"), ((1847, 2, 5), "Fri"),
      ((1847, 6, 11), "Fri"), ((1847, 6, 23), "Wed"), ((1847, 7, 12), "Mon"), ((1847, 8, 29), "Sun"), ((1848, 6, 27), "Tue"), ((1849, 6, 21), "Thu"),
      ((1850, 8, 14), "Wed"), ((1850, 8, 15), "Thu"), ((1850, 9, 14), "Sat"), ((1850, 10, 15), "Tue"), ((1851, 6, 6), "Fri"), ((1866, 11, 10), "Sat"),
      ((1907, 12, 17), "Tue"), ((1907, 12, 23), "Mon"), ((1881, 11, 5), "Sat"), ((1881, 11, 4), "Fri"), ((1845, 1, 17), "Fri"), ((1845, 1, 31), "Fri"),
      ((1845, 3, 15), "Sat"), ((1845, 5, 7), "Wed"), ((1840, 5, 1), "Fri"), ((1841, 4, 6), "Tue"), ((1819, 8, 13), "Fri"), ((1819, 8, 18), "Wed"),
      ((1822, 2, 16), "Sat"), ((1848, 10, 1), "Sun"), ((1849, 7, 25), "Wed"), ((1849, 10, 1), "Mon"), ((1849, 10, 15), "Mon"), ((1847, 4, 12), "Mon"),
      ((1878, 11, 30), "Sat"), ((1892, 2, 23), "Tue"), ((1892, 2, 25), "Thu"),
      ((1846, 5, 26), "Tue"), ((1846, 6, 20), "Sat"), ((1849, 3, 19), "Mon"), ((1851, 3, 15), "Sat"), ((1847, 7, 24), "Sat"), ((1850, 2, 18), "Mon")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
iv = lambda a, b: (D(*b) - D(*a)).days
assert iv((1848, 6, 5), (1848, 10, 1)) == 118 and iv((1848, 6, 5), (1849, 1, 2)) == 211              # the meeting head to the reading of the Account
assert iv((1849, 1, 2), (1849, 1, 12)) == 10 and iv((1848, 12, 9), (1849, 1, 2)) == 24 and iv((1849, 1, 2), (1850, 1, 21)) == 384
assert iv((1850, 1, 21), (1851, 3, 17)) == 420 and iv((1847, 6, 11), (1851, 3, 17)) == 1375
assert iv((1848, 12, 9), (1850, 1, 21)) == 408 and iv((1849, 4, 30), (1849, 6, 21)) == 52           # Joule's letter to the freezing test; the Appendix to Joule's paper being read
assert iv((1878, 11, 30), (1881, 11, 5)) == 1071                                                      # H. Carnot's letter (chapter 15) to Thomson's note on Gordon's copy
assert iv((1846, 9, 11), (1849, 1, 2)) == 844
assert iv((1846, 9, 11), (1848, 6, 5)) == 633 and iv((1848, 6, 5), (1878, 11, 30)) == 11135    # episode 1 of the plan: the join with chapter 15
assert (D(1834, 10, 1) - D(1824, 6, 26)).days // 365.25 == 10 and round((D(1834, 10, 1) - D(1824, 6, 26)).days / 365.25, 2) == 10.26
assert (D(1849, 1, 12) - D(1786, 11, 13)).days // 365.25 == 62
# the Note of the scale paper, p. 317 (page image checked)
assert round(79 * 135.7, 1) == 10720.3 and round(10700 * 3.2808, 1) == 35104.6 and round(33000 / 35100, 3) == 0.940 and round(35100 / 33000, 3) == 1.064
assert round((10720.3 - 10700) / 10700 * 100, 2) == 0.19 and round(100 / 0.366, 2) == 273.22
assert round((132.95 - 135.7) / 135.7 * 100, 1) == -2.0 and round((132.58 - 135.7) / 135.7 * 100, 1) == -2.3
# James Thomson's ice engine and William Thomson's two readings
assert round(.087 / (4925 * 4.97) * 1e6, 3) == 3.554 and round(.087 / (4925 * 4.97) * 2120, 6) == .007535 and round(.0075 * 9 / 5, 6) == .0135
assert round(8.1 * .0135, 5) == .10935 and round(16.8 * .0135, 4) == .2268 and round(7.5 / 71, 5) == .10563 and round(16.5 / 71, 5) == .23239
assert round(.106 - .109, 3) == -.003 and round(.232 - .227, 3) == .005 and round(3 / 212, 5) == round(1 / 70.67, 5)
# the Account: the Fowey Consols engine, Table II, Clausius's four C
assert round(125089000 / 94 / 8.5, 1) == 156556.9 and round(156556 / 618, 1) == 253.3 and round(582.981 - 143.058, 3) == 439.923
assert round(253 / 440 * 100, 1) == 57.5 and round(57.5 * 440 / 377, 1) == 67.1 and round(283 / 439 * 100, 1) == 64.5
for mu, c in ((4.510, .728), (4.030, .814), (3.837, .855), (3.449, .952)):
    assert abs(3.2808 / mu - c) < 0.0009, (mu, c, 3.2808 / mu)
assert round(772 * 1.8, 1) == 1389.6 and round(.2713 * 1390, 1) == 377.1 and round(.1820 * 1390, 1) == 253.0
assert round(521.774 - 521.174, 3) == 0.6 and round(1.5 * 4.960 - .5 * 4.946, 3) == 4.967
assert round(253 / 1390, 5) == .18201 and round(377.1 / 1390, 5) == .27129
print("dates, weekdays and arithmetic: asserted")

# --- helpers (as chapter 15) ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return "\n".join(L[i + 1:j]).strip("\n")
def block_rows(text, prefix, n):
    L = text.splitlines(); blocks = {}; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"-(\d+))\s*$", L[k])
        if m:
            j = k + 1
            while j < len(L) and not heading_level(L[j]): j += 1
            body = L[k:j]
            while body and body[-1].strip() in ("", "---"): body.pop()
            assert int(m.group(2)) not in blocks; blocks[int(m.group(2))] = body; k = j
        else: k += 1
    assert sorted(blocks) == list(range(1, n + 1)), (prefix, sorted(blocks))
    return "\n\n".join("\n".join(blocks[i]) for i in sorted(blocks)), len(blocks)

names = ("scale", "account", "freezing", "lives")
raw = {n: (R / f"ch16-{n}.md").read_bytes() for n in names}
rep = {n: raw[n].decode("utf-8-sig").replace("\r\n", "\n") for n in names}   # the reports may have CRLF line ends; the book files use LF
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
sc, ac, fr, li = (rep[x] for x in names)
titles = {"scale": "Thomson 1848, \"On an Absolute Thermometric Scale\" (Phil. Mag. ser. 3 vol. 33, Oct. 1848, pp. 313 to 317; Proc. Camb. Phil. Soc. vol. 1, pp. 64 to 71; Math. and Phys. Papers vol. 1, 1882, Art. XXXIX)",
          "account": "Thomson, \"An Account of Carnot's Theory of the Motive Power of Heat\" (Trans. Roy. Soc. Edinburgh vol. 16, art. XXXVI, pp. 541 to 574, read Tue. 2 Jan. 1849): Tables I and II, the Fowey Consols engine, the reprint of 1882, the Proceedings",
          "freezing": "James Thomson 1849 (Trans. RSE 16, art. XXXVII, pp. 575 to 580) and William Thomson 1850 (Proc. RSE 2 pp. 267 to 271; Phil. Mag. ser. 3 vol. 37 pp. 123 to 127): the lowering of the freezing point by pressure",
          "lives": "lives of William Thomson (new rows T1 to T30, four marks), Stokes, James Thomson, Gordon and Forbes; other persons; timeline 1845 to 1851; tie events T-V1 to T-V17; public-domain images; the usual stories tested"}
words = lambda x: len(x.split())
sum_words = {"scale": words(sec(sc, r"0\. SUMMARY")), "account": words(sec(ac, r"Summary")), "freezing": words(sec(fr, r"Summary \(at most")), "lives": words(sec(li, r"1\. SUMMARY"))}

# --- the number of the new part: last book part by the pattern, as in chapter 15 ---
ev_old = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
parts = [int(m.group(1)) for m in re.finditer(r"^# PART (\d+)\. Step 6 reports", ev_old, re.M)]
H21 = "# PART 21. Step 6 reports for chapter 16 (2026-12-13)"
assert parts[-1] == 20 or H21 in ev_old, parts[-3:]
ev = ["", H21, "",
      "Copied by `code/ch16/ch16_copy_step6.py`, word for word, from `.ignore/step6/ch16/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger ids are `L-S16-n` (scale; 12 blocks headed `### L-S16-n`), `A16-n` (account; 22 rows in a table; **the ids of this report have no \"L-\"**), `L-F16-n` (freezing; 15 blocks) and `L-V16-n` (lives; 30 rows in a table). "
      f"Words in the summaries: scale {sum_words['scale']}, account {sum_words['account']}, freezing {sum_words['freezing']}, lives {sum_words['lives']}; they are copied as written. "
      "**Headings inside the reports.** The reports carry their own headings (`## 0. SUMMARY`, `## 1. SOURCE 1`, ...). Only the line `# PART 21. Step 6 reports for chapter 16` is a part of the book; find the last book part by the pattern `^# PART [0-9]+\\. Step 6 reports`. "
      "All scans named here are archive.org items with no `licenseurl` and no `rights` field (works of 1848 to 1912); no MDZ or other non-commercial scan was used. "
      "Not reached by any agent: the day of issue of the Phil. Mag. number of Oct. 1848; the reader of the scale paper and the tables of Steele (not printed; the first table is in the Account, section 38); the Annales de chimie translation of 1852; the second copy of the reprint of 1882; Gordon's report of the Fowey Consols engine; the Fortnightly Review of March 1892 (the bookshop story); the report of the British Association of 1850; the reprint of 1882 for the freezing papers; Faraday's answers of Jan. 1850; any letter of Gordon or Stokes to Thomson on Carnot or heat; Thompson vol. 2 beyond pp. 913 and 1209; the frontispieces of the Life of Forbes, the Collected Papers of James Thomson and the Memoir of Gordon.", ""]
for k_, n in enumerate(names, 1):
    ev += [f"## REPORT 21.{k_} {titles[n]} (file `ch16-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 16 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-scale", "TASK-account", "TASK-freezing", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8").replace("\r\n", "\n"), ""]
srows, ns = block_rows(sc, "S16", 12); frows, nf = block_rows(fr, "F16", 15)
assert (ns, nf) == (12, 15)
atab = sec(ac, r"10\. Ledger")
aids = [int(m.group(1)) for m in re.finditer(r"^\| A16-(\d+) \|", atab, re.M)]
assert aids == list(range(1, 23)), aids
vtab = sec(li, r"6\. LEDGER ROWS")
vids = [int(m.group(1)) for m in re.finditer(r"^\| L-V16-(\d+) \|", vtab, re.M)]
assert vids == list(range(1, 31)), vids

LH = '# Chapter 16, "Thomson: an absolute scale and Carnot\'s theory in numbers" (1845 to 1851)'
MARKS = """## Marks of the S6c agent (chapter 16; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (4 items, and a fifth; all agree with the reports).** Scratch folder `~/AppData/Local/Temp/claude/s/ch16/s6c/`; images `https://archive.org/download/ID/page/leafN_w1600.jpg`. (a) **A number.** Thomson, Phil. Mag. ser. 3 vol. 33 no. 222 (Oct. 1848), p. 317 (`londonedinburghp33lond`, leaf 331 = page + 14): "Note.--If we add together the first hundred numbers given in the first table, we find 135\u00b77 for the amount of work due to a unit of heat descending from a body A at 100\u00b0 to B at 0\u00b0. Now 79 such units of heat would, according to Dr. Black (his result being very slightly corrected by Regnault), melt a kilogramme of ice." "... the amount of work to be obtained by the descent of a unit of heat from 100\u00b0 to 0\u00b0 is 79 \u00d7 135\u00b77, or 10,700 nearly. This is the same as 35,100 foot-pounds, which is a little more than the work of a one-horse-power engine (33,000 foot-pounds) in a minute"; "rather less than a pound of ice would be melted in a minute". The same page: "Mr. William Steele, lately of Glasgow College, now of St. Peter's College, Cambridge" and "His results in tabulated forms were laid before the Society, with a diagram". Asserted: 79 x 135.7 = 10,720.3 (printed 10,700 nearly); 10,700 x 3.2808 = 35,104.6 (printed 35,100); 33,000 / 35,100 = 0.940. No table is on the page. (b) **A quote.** The same item, p. 316 (leaf 330): "The characteristic property of the scale which I now propose is, that all degrees have the same value; that is, that a unit of heat descending from a body A at the temperature T\u00b0 of this scale, to a body B at the temperature (T\u20141)\u00b0, would give out the same mechanical effect, whatever be the number T. This may justly be termed an absolute scale, since its characteristic is quite independent of the physical properties of any specific substance." The foot of the page: "infinite cold must correspond to a finite number of degrees of the air-thermometer below zero ... which would be marked as \u2014273\u00b0 (\u2014100/\u00b7366, if \u00b7366 be the coefficient of expansion) of the scale; and therefore \u2014273\u00b0 of the air-thermometer is a point which cannot be reached at any finite temperature, however low." The print has no formula and no logarithm on pp. 316 and 317 (asserted by reading the two pages). (c) **A date.** Thompson, *Life of William Thomson* vol. 2, p. 913 (`lifeofwilliamtho02thomuoft`, leaf 359; the page head reads \"THE NEW PEER\"): \"On February 23 Sir William Thomson was gazetted as Baron Kelvin of Largs, in the county of Ayr. He took his seat in the House of Lords on February 25, being introduced, with the prescribed ceremonies, by Lord Rayleigh and Lord Sandford.\" **The page prints no year**; the year 1892 is that of the row of `LIVES.md` line 132 and of the lives report, not of the page. 23 Feb. 1892 is a Tuesday and 25 Feb. a Thursday (asserted). (d) **A tie quote.** Thompson vol. 1, p. 133 (`lifeofwilliamtho01thomuoft`, leaf 163): \"Not until the end of the year 1848 did he see the book, a copy of it being sent him by Professor Lewis Gordon. But of this more hereafter.\" and, above it, \"Years afterwards he narrated\u00b9 how in 1845, when in Paris, he sought in vain for this work.\" ... \"This is Thomson's own account of the matter:\u2014\" and the block quote \"I went to every book-shop I could think of ... but the *Puissance motrice du feu* was quite unknown.\" Footnote 1 reads \"The Fortnightly Review, March 1892, in an article 'On the Dissipation of Energy.'\" and its number stands on the word \"narrated\"; **the block quote has no source line of its own** (as the lives report says). (e) **A date (fifth item).** Thomson, Trans. RSE vol. 16 (`transactionsofro16roy`, leaf 583 = page + 42), p. 541: \"XXXVI.--An Account of Carnot's Theory of the Motive Power of Heat; with Numerical Results deduced from Regnault's Experiments on Steam. By William Thomson, Professor of Natural Philosophy in the University of Glasgow.\" and \"(Read January 2, 1849.)\"; foot: \"VOL. XVI. PART V.\" and the signature \"7 A\". 2 Jan. 1849 is a Tuesday (asserted). Not compared on an image by the S6c agent: the Tables I and II of the Account, the freezing papers, the Proceedings, the reprint of 1882, and every other row (the step 6 agents' labels stand).
2. **Correction of chapter 17: the peerage date (decision: recorded, no chapter 17 file edited).** `LIVES.md` line 132 (the Thomson sheet of chapter 17) reads \"peerage (1 Jan. 1892)\". The lives report (row L-V16-27, section 2.3) and the S6c agent on the page image (mark 1c) find **\"On February 23 Sir William Thomson was gazetted as Baron Kelvin of Largs\" (Thompson vol. 2, p. 913)**: the date to use is **Tue. 23 Feb. [1892], gazetted; he took his seat Thu. 25 Feb.** The source of \"1 Jan. 1892\" (Gray p. 300 in the row; it may be the New Year honours list) is not confirmed. `ch17/chapter17.md` does not state a peerage date (grep for \"peerage\" and \"1 Jan\" gives no hit), so no sentence of the chapter text needs correcting; `LIVES.md` line 132 does, at the next pass of the main agent. The same lives report: the death on 17 Dec. 1907 at 10.15 p.m. is supported (vol. 2 p. 1209, IMG; Gray's \"December 18\", p. 303, is not supported by Thompson); the knighthood on 10 Nov. 1866 is supported (vol. 1 p. 505, IMG); four rows change from OCR to IMG (Second Wrangler p. 97; election p. 184; Gordon's copy p. 133; the letter of 15 Oct. 1849 p. 220).
3. **Row ids (decision).** Cite a row as `16:L-S16-1` (scale), `16:A16-1` (account: this report's ids have no \"L-\"), `16:L-F16-1` (freezing), `16:L-V16-1` (lives). The tie events of the lives report are `T-V1` to `T-V17`; the rows of Thomson's life are `T1` to `T30` (`T14` removed), Stokes `S1` to `S9`, James Thomson `J1` to `J10`, Gordon `G1` to `G7`, Forbes `F1` to `F6` (these are row ids of the lives sheets, not of the ledger).
4. **The date of the scale paper (decision).** \"5 June 1848\" is a head of the Proceedings (p. 64, IMG) and of the reprint (p. 100, IMG); the Phil. Mag. prints no date under the paper (the head \"June 5.\" is over M'Coy's abstract on p. 311 only). A Monday. The Proceedings name no reader. The chapter writes: the head of the meeting of Mon. 5 June 1848 in the Proceedings; the number of the Phil. Mag. of Oct. 1848 (118 days after the meeting to 1 Oct., asserted; the day of issue not printed).
5. **\"Predicted\" (decision).** The word is William Thomson's (Proc. RSE 2 p. 267, 1850; reprint note) and Larmor's (1912); **James Thomson's print of 2 Jan. 1849 does not use \"predict\" and states that he made no experiment** (p. 577). The chapter writes \"James Thomson derived\" and \"William Thomson wrote in 1850 that the phenomenon had been predicted\"; it does not write that James \"predicted\" in 1849.
6. **Heat conserved (decision).** The paper of 1848 does not write \"conserved\"; it writes that conversion of heat into mechanical effect is \"probably impossible, certainly undiscovered\" (p. 315) and names \"Mr. Joule of Manchester\" in a footnote. The note of Nov. 1881 (reprint p. 106, type R) says the paper \"was wholly founded on Carnot's uncorrected theory\". The Account (1849, p. 543 and p. 547) keeps the doubt in a footnote; the reprint adds the notes of Nov. 1881 (James Thomson's and Maxwell's corrections). The chapter tells these as documents; \"Carnot or Joule\" is chapter 17's.
7. **Which scale (decision).** The scale of 1848 is not the scale of 1854. The formula that relates them (theta = 100 (log t - log 273) / (log 373 - log 273), reprint p. 106, IMG) is of Nov. 1881 and is **not in the paper of 1848**; the print of 1848 has no formula, no integral, no logarithm and no table. The chapter's derivation (the agent's, `scale_derivation.py`) is marked as the book's own and labelled [comparison by this book]; chapter 18 takes the scale of 1854.
8. **Table I and Table II (decision).** 231 rows each; the CSV files `table1.csv` and `table2.csv` are in `code/ch16/step6-checks/account/`. Table II has three misprints in the first printing (rows 123, 133, 146: 521.174, 558.051, 604.099 for 521.774, 558.011, 604.149), repeated in the reprint. The first printing misprints the cubic term of lambda (\"0.000000\" for 0.0000003). The five values of chapter 17 follow from Table I (difference 0.000 to 0.002). Clausius's four C \"nach Thomson\" equal 3.2808 / mu for the four mu values of the table of section 43 (p. 565), within 0.0008 (asserted: 0.728, 0.814, 0.855, 0.952), **not** values of Table I. The air entry of section 43 (4.377 and .383) is a probable misprint (4.577; .583) repeated in the reprint; the chapter shows print and computation side by side and does not correct the print.
9. **The Fowey Consols engine (decision).** Three numbers for one engine: 57\u00bd per cent (253/440; Account p. 571), 64\u00bd per cent (283/439; Proceedings of Mon. 30 Apr. 1849, p. 244) and 67 per cent (Thomson 1851 with duty 377; 57.5 x 440 / 377 = 67.1; reprint note of 15 Mar. 1851: 253 = .1820 x 1390 and 377.1 = .2713 x 1390; asserted). D16.2 of chapter 17 holds for the print only. The source of the engine's duty is Gordon (no report named).
10. **The freezing experiment (decision).** William Thomson's two readings: 8.1 atm gave 7\u00bd divisions (.106 against .109 by theory), 16.8 atm gave 16\u00bd divisions (.232 against .227); differences -.003 and +.005 degree F; his own words: \"I could not but attribute it in some degree to chance\" (Proc. RSE 2 p. 270). Two readings, the pressure \"estimated\", no gauge calibration printed (flags 4 and 6 of the report). The chapter states the equation under test, the two readings, the printed uncertainty and the gaps; it does not call the result a proof (the print says \"established\" and \"highly satisfactory\"). Flags of James Thomson's paper: the slip \"Process 2\" on p. 578 (kept in the reprint) and \"Processes 1 and 2\" for 1 and 3 on p. 579 (corrected in the reprint); the numbers 4925 and 1.087 have no source in print; 4.97 is from \"the tables deduced in the preceding paper\" (not a row of Table I; Table I extrapolated to 0 degrees gives 4.967).
11. **Gordon's copy of Carnot's book (decision: three layers, none chosen).** Print of 1848 (D): \"Having never met with the original work\". Thomson, note of Sat. 5 Nov. 1881 (R): \"A few months later through the kindness of my late colleague Prof. Lewis Gordon, I received a copy of Carnot's original work\". Thompson 1910 (H; page image, mark 1d): \"Not until the end of the year 1848\". The bookshop story of 1845 is Thomson's recollection of 47 years (R, via the Fortnightly Review of March 1892, not opened). No letter of Gordon or Thomson about the gift; Gordon's Memoir (1877) has no hit for Carnot.
12. **Numbers that conflict (none corrected silently).** 135.7 (printed sum of the first hundred entries of the first table; not recomputable from the print) against 132.95 (the agent's test with Regnault's data; -2.0 per cent; variant 132.58, -2.3 per cent); 10,700 nearly against 10,720.3; 4.960 (row 1 of Table I) against 5.12 (the abstract of 2 Jan. 1849 in the Proceedings; 1.0 to 3.2 per cent above Table I); 1/1693.5 (reprint note only) against 1/1696 (Rankine's, in the same note); 1.69076 (the note) against 1.6932 (computed from .036869 lb per cubic foot); Table III's coefficient below the formula for t >= 100 (up to 12.5 per cent at 230 degrees; unresolved); the row 160 degrees of section 51 (1489.2 against 1487.0); Tables A and B (111.3, 8.6, 130.7 or 130.8, 614 against 612.58); Regnault's \"trois mois\" (testimonial of 1 July 1846) against about seven weeks (15 Mar. to about 7 May 1845); \"about a quarter of a degree\" for about ten atmospheres (letter of 31 Jan. 1850) against .0075 degree C or .0135 degree F per atmosphere (3.3 or 1.9 times).
13. **Dates in two forms (kept, none chosen).** Forbes at Glasgow on Fri. 5 Feb. 1847 (James Thomson's letter) against Thomson at Edinburgh in Feb. 1847 (Thompson p. 199); Stokes born Fri. 13 Aug. 1819 (his own letter) against Wed. 18 Aug. 1819 (his daughter); Elizabeth Thomson born 1818 or 1819; the letter of 10 May [1846] (a Sunday) against Forbes's reply of Mon. 11 May 1846; William Thomson's marriage on 14 or 15 Sept. 1852 (chapter 17; not decided); the year of the Mathematical Journal editorship, 1845 (Thompson) against 1848 (Larmor); the date of issue of Trans. RSE 16 part V (after Mon. 19 Mar. 1849 by the order of articles); the Phil. Mag. footnote \"February 1850\" against the sitting of Mon. 21 Jan. 1850; the number of Thompson's page for \"Trans. R. Soc. Edinb. xvi ... Jan. 2, 1849\" (pp. 269 and 275, two printings, not decided: BRIEF-common).
14. **Images.** Rule (PIPELINE W1b): public domain only; no CC BY, BY-SA, BY-NC or CC0; no `jstor-*`; no Gallica or BnF file; no file that is PD in the US only. The lives report lists 9 rows (3 opened, no download): the facsimile of 26 May 1846 (`lifeofwilliamtho01thomuoft` leaf 197, printed turned 90 degrees); the portrait of Thomson of 1852 (leaf 269; the photographer is not named; \"Emery Walker Ph.sc.\" is the process engraver); the quadrangle of the Old College (leaf 37; photographer not named); the head of the Account (leaf 583, p. 541: opened by the S6c agent, mark 1e); the head of the scale paper (leaf 327); the reprint p. 100; a portrait of Stokes (Smithsonian Flickr Commons file, licence field \"No restrictions\", **to verify on the file page**). Excluded: three Commons files of Stokes under CC BY-SA 2.0. **No portrait of James Thomson, Gordon or Forbes was found**; the frontispieces of the Life of Forbes (1873), the Collected Papers (1912) and the Memoir of Gordon (1877) are not opened. W1b reads each licence.
15. **Modern values (decision).** None is computed in step 6 beyond the arithmetic of the prints. A modern comparison (for example the kelvin scale, or the lowering of the melting point of ice per atmosphere) needs one cited table and a script `code/ch16/ch16_modern_values.py` that the W1a agent writes; the S6c agent states no modern value.
16. **Reuse of earlier rows (chapters 13, 14, 15, 17).** Carnot's 1.395 (p. 82) and Clapeyron's 1/C = 1.41, with the table of four vapours, are chapter 13 (`13:L-K13-13`, `13:L-K13-14`); Regnault's data (memoirs 8, 9, 10; Mem. Acad. t. XXI, 1847) are chapter 14 (the agents used `ch14-steam.md` and its scripts read only); Joule's 838, 798, 772 and 772.692 in Thomson's units are chapter 15 (`15:L-J15-2`, `15:L-J15-12`; the table of units D8 of `CH15-PLAN.md`; chapter 16 must cite it and not redo the conversion); Thomson 1851, Clausius 1850 p. 507, the Joule and Thomson letters of 8 July 1847, 9 Dec. 1848 and 15 Oct. 1850, Rankine and the events E1 to E19 are chapter 17 (`LEDGER.md` L-T1 to L-T20 and the events). The rows of this chapter's lives report that repeat nothing of chapter 17 are listed in the lives report section 2.
17. **Not done by the S6c agent.** Only the five page images of mark 1 were read. Not opened: the Tables I and II as images; the Proceedings RSE; the freezing papers; the reprint of 1882; the Thompson pages other than vol. 1 p. 133 and vol. 2 p. 913. The ledger rows and the lives rows were copied word for word; the S6c agent edited none. `EVIDENCE.md` was only appended to (no earlier line changed).
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch16/ch16_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 21). Cite a row of this chapter as `16:L-S16-1`, `16:A16-1`, `16:L-F16-1`, `16:L-V16-1`.", "",
       MARKS, "",
       "## Rows from the scale report (prefix L-S16; 12 rows)", "", srows, "",
       "## Rows from the account report (prefix A16, no \"L-\"; 22 rows, one table)", "", atab, "",
       "## Rows from the freezing report (prefix L-F16; 15 rows)", "", frows, "",
       "## Rows from the lives report (prefix L-V16; 30 rows, one table)", "", vtab, "",
       "## Tie events (lives report, part 5)", "", sec(li, r"5\. TIES"), "",
       "## Timeline 1845 to 1851 (lives report, part 4; the order of the report is kept: the plan has the sorted table)", "", sec(li, r"4\. TIMELINE"), "",
       "## Usual stories tested (lives report, part 8)", "", sec(li, r"8\. THE USUAL STORIES"), "",
       "## Not found (lives report, part 9)", "", sec(li, r"9\. NOT FOUND"), "",
       "## Scale: summary, flags and sequence (scale report 0 and 0.1)", "", sec(sc, r"0\. SUMMARY"), "", sec(sc, r"0\.1 Flags"), "",
       "## Scale: head, symbols and the definition in symbols (scale report 1.1 to 1.3, 1.5)", "", sec(sc, r"1\.1 Head"), "", sec(sc, r"1\.2 The date"), "", sec(sc, r"1\.3 Symbols"), "", sec(sc, r"1\.5 The definition"), "",
       "## Scale: the Proceedings and the reprint, differences between the printings (scale report 2.4, 3.2 to 3.4)", "", sec(sc, r"2\.4 Differences"), "", sec(sc, r"3\.2 Differences"), "", sec(sc, r"3\.3 The sentence"), "", sec(sc, r"3\.4 What the reprint"), "",
       "## Scale: other documents, the data cited, the chain of R1, inputs, episodes, not found, the Note's numbers, words, priority, doubts (scale report 4 to 7, 9 to 15)", "", sec(sc, r"4\. SOURCE 4"), "", sec(sc, r"5\. SOURCE 5"), "", sec(sc, r"6\. CHAIN"), "", sec(sc, r"7\. INPUTS"), "", sec(sc, r"9\. EPISODE"), "", sec(sc, r"10\. NOT FOUND"), "", sec(sc, r"12\. THE NOTE"), "", sec(sc, r"13\. WORDS"), "", sec(sc, r"14\. PRIORITY"), "", sec(sc, r"15\. DOUBTS"), "",
       "## Account: summary and head (account report, summary and 1)", "", sec(ac, r"Summary"), "", sec(ac, r"1\. Head"), "",
       "## Account: the reprint of 1882 with every note of 1881, 1882 and 1851, and the Proceedings (account report 3 and 4)", "", sec(ac, r"3\. Source 2"), "", sec(ac, r"4\. Source 3"), "",
       "## Account: the tables, Table I against three sources, the measurement model, the chains of D16.1 and D16.2 (account report 5 to 8)", "", sec(ac, r"5\. The tables"), "", sec(ac, r"6\. Table I against"), "", sec(ac, r"7\. The measurement"), "", sec(ac, r"8\. The chains"), "",
       "## Account: inputs, episodes, not found, doubts (account report 9, 11 to 13)", "", sec(ac, r"9\. Inputs"), "", sec(ac, r"11\. Episode"), "", sec(ac, r"12\. Not found"), "", sec(ac, r"13\. Doubts"), "",
       "## Freezing: summary, head and symbols of James Thomson's paper, chain, inputs (freezing report summary, 1, 2, 4, 5)", "", sec(fr, r"Summary \(at most"), "", sec(fr, r"Summary of source 1"), "", sec(fr, r"1\. Source 1"), "", sec(fr, r"2\. Symbol"), "", sec(fr, r"4\. Chain"), "", sec(fr, r"5\. Inputs"), "",
       "## Freezing: William Thomson's paper: heads, symbols, the numbers, the measurement model, the differences between printings, the chain (freezing report 7, 8, 10 to 13)", "", sec(fr, r"7\. Source 2"), "", sec(fr, r"8\. Symbol"), "", sec(fr, r"10\. Table of the numbers"), "", sec(fr, r"11\. Measurement"), "", sec(fr, r"12\. Table of differences"), "", sec(fr, r"13\. Chain"), "",
       "## Freezing: Clausius's note, dates and printings, inputs, episodes, not found (freezing report 14 to 16, 18, 19)", "", sec(fr, r"14\. Source 3"), "", sec(fr, r"15\. Source 4"), "", sec(fr, r"16\. Inputs"), "", sec(fr, r"18\. Episode"), "", sec(fr, r"19\. Not found"), ""]
lv = ["", "---", "", "# Chapter 16 persons (from `EVIDENCE.md` REPORT 21.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 16)", "",
      "- Thomson: the sheet of chapter 17 (`LIVES.md` lines 97 to 141) is not repeated; this chapter adds the rows `T1` to `T30` (cradle to 1850) and re-labels four rows from OCR to IMG. **`LIVES.md` line 132 reads \"peerage (1 Jan. 1892)\"; the page image (Thompson vol. 2, p. 913) has \"On February 23 Sir William Thomson was gazetted as Baron Kelvin of Largs\" and \"He took his seat in the House of Lords on February 25\" (the year is not on the page; 23 Feb. 1892 is a Tuesday). The row of line 132 is not edited; the date to use is 23 Feb. [1892].** See `LEDGER.md` chapter 16, mark 2. Knighthood 10 Nov. 1866 (IMG), death Tue. 17 Dec. 1907 at 10.15 p.m. (IMG), funeral fixed for Mon. 23 Dec. 1907.",
      "- Ties: Thomson and Regnault (1845; testimonial of 1 July 1846); Forbes, Stokes and Regnault write testimonials for the chair (1846); Walter Crum signs the certificate of oaths (13 Oct. 1846); Faraday (conversation 11 June 1847; letters 10 and 14 Jan. 1850; answers not found); William Steele calculates the tables of the scale (March to June 1848); Gordon gives data and, in 1848, a copy of Carnot's book (three layers); James Thomson and William Thomson (the two papers of 2 Jan. 1849 and the test of 21 Jan. 1850); Forbes's suggestion in the Phil. Mag. footnote of Aug. 1850. Chapter 17's ties E1 to E19 are not repeated. No tie found: Stokes to Thomson letters (excluded from the Memoir by the editor), Gordon to Thomson, Maxwell and Thomson before 1851, Clapeyron and the Carnot family (no act of persons), Biot, Arago and Dumas (introductions only).",
      "- Images: see mark 14 of the chapter 16 ledger (9 rows; 3 opened, none downloaded).", "",
      sec(li, r"2\. WILLIAM THOMSON"), "",
      "## 2.5 George Gabriel STOKES (1819 to 1903)", "", sec(li, r"2\.5 George"), "",
      "## 2.6 James THOMSON (1822 to 1892)", "", sec(li, r"2\.6 James THOMSON"), "",
      "## 2.7 Lewis Dunbar Brodie GORDON (1815 to 1876)", "", sec(li, r"2\.7 Lewis"), "",
      "## 2.8 James David FORBES (1809 to 1868)", "", sec(li, r"2\.8 James David"), "",
      sec(li, r"3\. OTHER PERSONS"), "",
      "# Images, public domain only (lives report, part 7; see the marks above)", "", sec(li, r"7\. IMAGES"), ""]
# keep each appended text free of CR and of a stray heading collision
for x in ev + led + lv: assert "\r" not in x

LINES_BEFORE = ev_old.count("\n")
if DRY:
    print("DRY: EVIDENCE", len("\n".join(ev)), "LEDGER", len("\n".join(led)), "LIVES", len("\n".join(lv)), "summaries", sum_words, "last part", parts[-1], "lines", LINES_BEFORE); sys.exit(0)
f = pathlib.Path("EVIDENCE.md"); x = f.read_text(encoding="utf-8")
if H21 in x: print("EVIDENCE.md already copied")
else:
    f.write_bytes((x.rstrip("\n") + "\n" + "\n".join(ev) + "\n").encode("utf-8")); print("EVIDENCE.md appended", len("\n".join(ev)))
for fn, add, key in (("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 16 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_bytes((x.rstrip("\n") + "\n" + "\n".join(add) + "\n").encode("utf-8"))
    print(fn, "appended", len("\n".join(add)))
e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
assert sc in e and ac in e and fr in e and li in e
assert e.startswith(ev_old[:2000]) and e[:len(ev_old.rstrip("\n"))] == ev_old.rstrip("\n")     # no earlier byte changed
print("PART 21 holds the four reports word for word; bytes:", {n: len(raw[n]) for n in names})
print("PASS")
