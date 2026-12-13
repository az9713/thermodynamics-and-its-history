# ponytail: one-shot copy of the chapter 18 step 6 reports into EVIDENCE.md (Part 22), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch16/ch16_copy_step6.py. Run once; a second run prints "already copied". `--dry` builds everything and writes nothing.
# Differences from chapter 16: (1) all four ledgers are blocks `### L-<prefix>-n`: C18 (cycle, 19), S18 (entropy, 16), P18 (plug, 14), V18 (lives, 8); the blocks stand inside sections of the reports, so the section copies strip them (the rows are copied once, by block_rows);
# (2) no line of an earlier part of EVIDENCE.md is changed: the file is only appended to.
import re, pathlib, datetime, sys
DRY = "--dry" in sys.argv
R = pathlib.Path(".ignore/step6/ch18")

# --- checks by the S6c agent (weekday by Python datetime; printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1850, 8, 15), "Thu"), ((1851, 12, 15), "Mon"), ((1852, 7, 13), "Tue"), ((1852, 9, 3), "Fri"), ((1852, 12, 11), "Sat"), ((1853, 6, 15), "Wed"),
      ((1853, 6, 16), "Thu"), ((1853, 10, 14), "Fri"), ((1853, 12, 29), "Thu"), ((1854, 6, 15), "Thu"), ((1854, 9, 14), "Thu"), ((1855, 7, 24), "Tue"),
      ((1855, 8, 6), "Mon"), ((1855, 9, 12), "Wed"), ((1856, 3, 20), "Thu"), ((1856, 5, 12), "Mon"), ((1856, 10, 20), "Mon"), ((1856, 11, 16), "Sun"),
      ((1860, 6, 21), "Thu"), ((1862, 6, 19), "Thu"), ((1862, 1, 27), "Mon"), ((1863, 8, 25), "Tue"), ((1865, 4, 24), "Mon"), ((1865, 8, 22), "Tue"),
      ((1865, 9, 4), "Mon"), ((1865, 11, 15), "Wed"), ((1851, 4, 21), "Mon"), ((1852, 4, 19), "Mon"), ((1853, 1, 14), "Fri"), ((1854, 5, 9), "Tue"),
      ((1854, 1, 19), "Thu"), ((1854, 5, 1), "Mon"),
      ((1853, 1, 5), "Wed"), ((1853, 1, 17), "Mon"), ((1852, 12, 24), "Fri"), ((1853, 12, 5), "Mon"), ((1862, 4, 28), "Mon"), ((1867, 9, 23), "Mon")]   # added at the plan stage (CH18-PLAN.md)
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
iv = lambda a, b: (D(*b) - D(*a)).days
assert iv((1856, 3, 20), (1856, 5, 12)) == 53 and iv((1856, 10, 20), (1856, 11, 16)) == 27          # Clausius and Thomson; Joule and Clausius (B1, B8)
assert iv((1851, 12, 15), (1854, 5, 1)) == 868 and iv((1854, 1, 19), (1854, 5, 1)) == 102            # Part V of Thomson to the paper of 1854; Rankine's reading to Thomson's
assert iv((1852, 12, 11), (1854, 1, 19)) == 404 and iv((1852, 12, 11), (1854, 5, 1)) == 506
assert iv((1852, 9, 3), (1852, 12, 11)) == 99 and iv((1854, 5, 9), (1854, 6, 15)) == 37 and iv((1852, 4, 19), (1852, 12, 11)) == 236
assert iv((1854, 6, 15), (1865, 4, 24)) == 3966
assert iv((1853, 12, 5), (1854, 1, 19)) == 45 and iv((1853, 6, 16), (1854, 6, 15)) == 364 and iv((1851, 12, 15), (1852, 4, 19)) == 126 and iv((1852, 4, 19), (1852, 9, 3)) == 137
assert iv((1854, 5, 1), (1854, 9, 27)) == 149 and iv((1862, 4, 28), (1862, 6, 19)) == 52 and iv((1865, 4, 24), (1865, 8, 22)) == 120 and iv((1854, 6, 15), (1862, 6, 19)) == 2926
assert iv((1862, 1, 27), (1862, 4, 28)) == 91 and iv((1862, 4, 28), (1863, 8, 25)) == 484 and iv((1863, 8, 25), (1865, 4, 24)) == 608 and iv((1865, 8, 22), (1865, 11, 15)) == 85 and iv((1851, 12, 15), (1852, 12, 11)) == 362
# the printed numbers of the plug paper (Part II, p. 349 table): the mean and the step to 0 C
m8 = [289.4, 289.3, 289.97, 290.065, 289.705, 289.59, 289.69, 289.73]
assert round(sum(m8) / 8, 2) == 289.68 and round(289.68 - 16, 2) == 273.68
assert round(1 / .003665, 3) == 272.851
assert round(.1079 / (20.969 - 14.624), 4) == .0170
# Thomson 1862, the age of the crust (p. 160): t = V^2/(pi kappa G^2)
import math
assert round(10000 ** 2 / (math.pi * 400 * (1 / 50) ** 2) / 1e6, 1) == 198.9 and round(7000 ** 2 / (math.pi * 400 * (1 / 50) ** 2) / 1e6, 1) == 97.5
assert round(200 / 98, 4) == 2.0408 and round((10000 / 7000) ** 2, 4) == 2.0408
print("dates, weekdays and arithmetic: asserted")

# --- helpers (as chapter 16) ---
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
def nolr(t):
    """strip the ledger blocks `### L-X18-n` (they are copied once, by block_rows)"""
    L = t.splitlines(); out = []; k = 0
    while k < len(L):
        if re.match(r"### L-[A-Z]+18-\d+\s*$", L[k]):
            k += 1
            while k < len(L) and not heading_level(L[k]): k += 1
        else: out.append(L[k]); k += 1
    return "\n".join(out).strip("\n")
def S(rep, *pats):
    """sections of a report, rows stripped, joined for LEDGER.md"""
    out = []
    for p in pats: out += [nolr(sec(rep, p)), ""]
    return out

names = ("cycle", "entropy", "plug", "lives")
raw = {n: (R / f"ch18-{n}.md").read_bytes() for n in names}
rep = {n: raw[n].decode("utf-8-sig").replace("\r\n", "\n") for n in names}   # the reports may have CRLF line ends; the book files use LF
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
cy, en, pl, li = (rep[x] for x in names)
titles = {"cycle": "Thomson 1854 (Part V, thermo-electric currents, Trans. RSE 21 pp. 123 to 171), Rankine 1853 and 1854, Clausius 1854 (Annalen 93 No. 12, pp. 481 to 506): three functions and three divisors",
          "entropy": "Clausius 1865 (Annalen 125 No. 7, pp. 353 to 400: the name Entropie, the two statements on the Welt), Clausius 1862 (disgregation), Clausius 1863 (against Hirn), Thomson 1862 (secular cooling of the Earth), Hirn, the printings, Tait 1868",
          "plug": "Joule and Thomson, the porous plug (Phil. Trans. 143 and 144; Supplement of Dec. 1852; Parts III and IV), Thomson Part V of 1851 (Trans. RSE 20), the dissipation paper of 1852: the number 273.7",
          "lives": "new years 1852 to 1866 of Thomson, Joule, Clausius, Rankine, Helmholtz, Tait, Hirn; ties and disputes in print (Clausius and Thomson, Joule and Clausius, Rankine and Clausius, Clausius and Helmholtz, Rankine and Joule); timeline; images; stories tested"}
words = lambda x: len(x.split())
sum_words = {"cycle": words(sec(cy, r"0\. SUMMARY")), "entropy": words(sec(en, r"0\. Summary")), "plug": words(sec(pl, r"0\. Summary")), "lives": words(sec(li, r"0\. SUMMARY"))}

# --- the number of the new part: last book part by the pattern ---
ev_old = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
parts = [int(m.group(1)) for m in re.finditer(r"^# PART (\d+)\. Step 6 reports", ev_old, re.M)]
H22 = "# PART 22. Step 6 reports for chapter 18 (2026-12-13)"
assert parts[-1] == 21 or H22 in ev_old, parts[-3:]
ev = ["", H22, "",
      "Copied by `code/ch18/ch18_copy_step6.py`, word for word, from `.ignore/step6/ch18/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger ids are `L-C18-n` (cycle; 19 blocks headed `### L-C18-n`), `L-S18-n` (entropy; 16 blocks), `L-P18-n` (plug; 14 blocks) and `L-V18-n` (lives; 8 blocks). "
      f"Words in the summaries: cycle {sum_words['cycle']}, entropy {sum_words['entropy']}, plug {sum_words['plug']}, lives {sum_words['lives']}; they are copied as written. "
      "**Headings inside the reports.** The reports carry their own headings (`## 0. SUMMARY`, `## 1. SOURCE 1`, ...). Only the line `# PART 22. Step 6 reports for chapter 18` is a part of the book; find the last book part by the pattern `^# PART [0-9]+\\. Step 6 reports`. "
      "**Order of the sections.** The reports do not follow the order of the briefs: the plug report has sections 1, 2, 3, 6, 5, 4, 7, 8, 9 in that order, and the entropy report has 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 6A, 16, 17. "
      "Two items of the licence rule: the Phil. Mag. volumes 4 and 11 of archive.org are CC BY-NC (text source only; no image of them is used in the book); the `sim_*` scans of 19th-century prints with no rights field are public domain by age (decision of 2026-12-13, `HANDOFF.md`). "
      "Not reached by any agent: the day of issue of any number of the journals; Math. and Phys. Papers (1882) for the paper of 1854; the sitting of 1 May 1854; Abhandlungen II of Clausius; the Phil. Mag. of 1866 and the Geneva print of 1865; Hirn's replies; the Tables II to XII of Part II of the plug paper (rows) and Tables I to V of Part IV; portraits of Clausius, Helmholtz and Hirn.", ""]
for k_, n in enumerate(names, 1):
    ev += [f"## REPORT 22.{k_} {titles[n]} (file `ch18-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 18 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-cycle", "TASK-entropy", "TASK-plug", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_text(encoding="utf-8").replace("\r\n", "\n"), ""]
crows, nc = block_rows(cy, "C18", 19); erows, ne = block_rows(en, "S18", 16); prows, np_ = block_rows(pl, "P18", 14); vrows, nv = block_rows(li, "V18", 8)
assert (nc, ne, np_, nv) == (19, 16, 14, 8)

LH = '# Chapter 18, "Absolute temperature, dissipation and entropy" (1852 to 1865)'
MARKS = """## Marks of the S6c agent (chapter 18; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (4 items, and a fifth; all agree with the reports).** Scratch folder `~/AppData/Local/Temp/claude/s/ch18/s6c/`; images `https://archive.org/download/ID/page/leafN_w1500.jpg`. (a) **A number.** Thomson, Trans. RSE vol. 21 (`transactionsofro21royal`, leaf 149 = page + 24), p. 125: "the temperature of freezing water is 273\u00b77 on the absolute scale; that of the boiling point being consequently 373\u00b77"; the plan is named as that of Part IV of 1851. (b) **A quote.** Clausius, Annalen 125 (1865), p. 390 (`sim_annalen-der-physik_1865_125_7`, leaf 37 = page - 353): "(64) \u222bdQ/T = S \u2212 S\u2080"; "Verwandlungsinhalt"; "die *Entropie* des Körpers zu nennen. Das Wort *Entropie* habe ich absichtlich dem Worte *Energie* möglichst ähnlich gebildet". The Greek is "\u1f21 \u03c4\u03c1\u03bf\u03c0\u03ae" (the marks are small; the entropy report states the doubt on the accent). (c) **A date.** Rankine to Joule, Phil. Mag. S.4 vol. 5, p. 6 (`londonedinburghd05lond`, leaf 20): "59 St. Vincent Street, Glasgow, December 11, 1852" (a Saturday, asserted). (d) **A tie quote.** Clausius, Phil. Mag. S.4 vol. 12, p. 463 (`londonedinburghd12lond`, leaf 477): "by an inaccuracy of expression, have given rise to this misunderstanding"; "his beautiful investigations"; "Zurich, Nov. 16, 1856" (a Sunday, asserted; 27 days after Joule's note of 20 Oct. 1856, a Monday). (e) **A number (fifth item).** Joule and Thomson, Part II, Phil. Trans. 144 (`philosophicaltra1441roya`, leaf = page + 30), p. 352 (leaf 382): "probably about 273\u00b77"; the same page: "the reciprocal of Carnot's function, temperature". **Page 350 (leaf 380, opened by the S6c agent)** holds the second calculation with Rankine's formula: "the following values for J/\u03bc at the temperature 16\u00b0 Cent., 289\u00b7044, 289\u00b7008, 288\u00b7849, 289\u00b7112, 288\u00b7787, 288\u00b7722, 288\u00b7505, 288\u00b7559, the mean of which is 288\u00b782, giving a correction of only \u00b703 to be subtracted from the previous approximate estimate 1/E + t". **Page 349 (leaf 379, opened by the S6c agent) holds the table of eight experiments (the rows I to VIII and the mean 289.68 agree with the plug report), the sentence "we therefore deduce 273.68 as the value of J/mu at the freezing-point", "1/E + t = 272.85 + t ... an augmentation of .83" and Rankine's formula with C = 274.6. So the mean 289.68 (and 273.68) is on p. 349, not on p. 350.** The plug report's episode proposal 2 places "273.68 ... (p. 350)"; Part IV of 1862 cites "Philosophical Transactions, 1854, p. 350" and "p. 352" for the number. The chapter cites 273.68 to p. 349 and "about 273.7" to p. 352, and tells that the footnote of 1862 gives p. 350. Not compared on an image by the S6c agent: every other row (the step 6 agents' labels stand).
2. **Order of printing in 1854 (decision of the main agent).** The chapter writes "first in what I read", with the dates of reading: Rankine, read Thu. 19 Jan. 1854; Thomson, read Mon. 1 May 1854 (102 days later, asserted); the Annalen number of Clausius (No. 12, 1854; the reprint of 1864 says "Decemberheft") has no printed day of issue. No day of issue of any number was found. The priority is not decided by the print.
3. **Who stays in the chapter (decision of the main agent).** Tait and Hirn stay only where a documented act was found: Tait (first acquainted with Thomson in 1860; professor at Belfast Thu. 14 Sept. 1854; "entropy" of 1868 with the opposite sign) and Hirn (known through Clausius's footnotes of 1863 and Hirn's own book; **no tie of Hirn with Thomson, Joule or Rankine was found**).
4. **Clausius and Helmholtz (decision).** The documents of 1852 to 1854 show a dispute about the discharge potential, central forces and Holtzmann. It is **not** a priority dispute. The chapter does not use the words "priority dispute" for it.
5. **Licences (decision).** Phil. Mag. vols. 4 and 11 on archive.org are CC BY-NC: text sources only; no image of them goes into the book. `sim_*` scans of 19th-century prints with no rights field: public domain by age (decision of 2026-12-13). Two CC BY-NC items are excluded in the lives report, part D.
6. **Three numbers for the zero (kept, none chosen).** Rankine 1853: the point of absolute privation of heat at about 272\u00bd C below melting ice (kappa = 2.1 C above the zero of the air thermometer at 274.6; p. 584, IMG); Thomson 1854: 273\u00b77 (the freezing point on the scale of the reversible cycle; the print of Part V gives no formula or data for it); Clausius 1854: T = a + t with a about 273 (the inverse coefficient of expansion; the gas assumption). They are three definitions (cycle report, flag 1). The step to 0 C in Part II: 273.68 = 289.68 - 16 uses 1/E + t, which is what the experiment tests; the second route (Section V, eq. 30) gives 273.72 (OCR); the Rankine-formula variant gives 288.82 (that is 272.82 at 0 C; not printed as such).
7. **Flags that stay open (printed against recomputed; none corrected).** (i) Part II p. 349: the sum rule 1/E + 16 + col 6 - col 7 - col 8 reproduces rows I and II but not rows III to VIII (differences -0.63 to -0.28); the printed mean 289.68 rests on the column of J/\u03bc16, not on the printed correction columns. (ii) Part V of 1851, eq. (10): the integrand has no factor 1/J on the image; (12) follows only with it. (iii) Part IV p. 579: .0474 printed for carbonic acid at 91.52 C against .0479 recomputed. (iv) Thomson 1862: the limits 20 and 400 million years do not follow from one set of printed inputs (the notice of the same sitting prints 50 to 500 million); 1/141 at 400,000 feet against 1/137.7 recomputed; the print has no "most probable" for 98 million. (v) Clausius 1854: eq. (II) is on p. 500, not pp. 501 to 502 (step 5 correction); the Rankine leaf rule is +42, not +30; the leaf rule of Trans. RSE 20 is +36, not +30. (vi) The dissipation paper: the printed T of the solid-body case differs from the two-element test; Thomson's note of 14 Jan. 1853 says the formulae "require Corrections"; the reprint numbers the paper art. LIX and a note calls it "lviii".
8. **Row ids (decision).** Cite a row as `18:L-C18-1` (cycle), `18:L-S18-1` (entropy), `18:L-P18-1` (plug), `18:L-V18-1` (lives). The tie events of the lives report are in its part H; the sheets of the persons are the rows A1 to A7 and the ties B1 to B8 of the lives report (these are headings of the lives report, not ledger rows).
9. **Not done by the S6c agent.** Only the five page images of mark 1 were read. The ledger rows and the lives rows were copied word for word; the S6c agent edited none. `EVIDENCE.md` was only appended to (no earlier line changed). No modern value is computed in step 6 beyond the arithmetic of the prints; a modern comparison (the kelvin scale, the Joule-Thomson coefficient of air at 273 K, the age of the Earth) needs one cited table and a script that the W1a agent writes.
"""
led = ["", "---", "", LH, "", "Copied by script (`code/ch18/ch18_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 22). Cite a row of this chapter as `18:L-C18-1`, `18:L-S18-1`, `18:L-P18-1`, `18:L-V18-1`.", "",
       MARKS, "",
       "## Rows from the cycle report (prefix L-C18; 19 rows)", "", crows, "",
       "## Rows from the entropy report (prefix L-S18; 16 rows)", "", erows, "",
       "## Rows from the plug report (prefix L-P18; 14 rows)", "", prows, "",
       "## Rows from the lives report (prefix L-V18; 8 rows)", "", vrows, "",
       "## Ties and disputes in print (lives report, part B)", "", sec(li, r"B\. TIES"), "",
       "## Tie events (lives report, part H)", "", sec(li, r"H\. TIE"), "",
       "## Timeline 1850 to 1866 (lives report, part C)", "", sec(li, r"C\. TIMELINE"), "",
       "## Usual stories tested (lives report, part E)", "", sec(li, r"E\. THE USUAL"), "",
       "## Quote bank (lives report, part F)", "", sec(li, r"F\. QUOTE"), "",
       "## Not found (lives report, part J)", "", sec(li, r"J\. NOT FOUND"), "",
       "## Cycle: summary and flags, Thomson 1854, Proc. RSE 1851, the reprints (cycle report 0 to 3)", ""] + S(cy, r"0\. SUMMARY", r"1\. SOURCE 1", r"2\. SOURCE 2", r"3\. SOURCE 3") + [
       "## Cycle: Rankine 1853 and 1854 (cycle report 4)", ""] + S(cy, r"4\. SOURCE 4") + [
       "## Cycle: Clausius 1854, the order of printing, the three functions, later statements, inputs, episodes, not found (cycle report 5 to 11)", ""] + S(cy, r"5\. SOURCE 5", r"6\. SOURCE 6", r"7\. SOURCE 7", r"8\. SOURCE 8", r"9\. SOURCE 9", r"10\. EPISODE", r"11\. NOT FOUND") + [
       "## Entropy: summary, Clausius 1865 (entropy report 0 and 1)", ""] + S(en, r"0\. Summary", r"1\. SOURCE 1") + [
       "## Entropy: Clausius 1862 and 1863 (entropy report 3 and 4)", ""] + S(en, r"3\. Source 3", r"4\. Source 4") + [
       "## Entropy: Thomson 1862 on the secular cooling of the Earth (entropy report 5)", ""] + S(en, r"5\. Source 5") + [
       "## Entropy: the printings of 1865, Hirn, later statements, the statements on the world, the statement of the second law in each print, Mayer's letter (entropy report 6, 6A, 7 to 11, 17)", ""] + S(en, r"6\. Source 2", r"6A\.", r"7\. Source 6", r"8\. Source 8", r"9\. Source 7", r"10\. The statement", r"11\. The letter", r"17\. Searches") + [
       "## Entropy: episodes, not found, doubts, verdicts on step 5 rows (entropy report 13, 14, 16)", ""] + S(en, r"13\. Episode", r"14\. Not found", r"16\. Verdicts") + [
       "## Plug: summary, flags, step 5 rows tested (plug report 0, 0.1, 0.2)", ""] + S(pl, r"0\. Summary", r"0\.1 Flags", r"0\.2 Step 5") + [
       "## Plug: Part II of 1854, Part I of 1853, the Supplement of Dec. 1852 (plug report 1 to 3)", ""] + S(pl, r"1\. SOURCE 1", r"2\. SOURCE 2", r"3\. SOURCE 3") + [
       "## Plug: the dissipation paper of 1852, Part V of 1851, Parts III and IV (plug report 6, 5, 4)", ""] + S(pl, r"6\. SOURCE 6", r"5\. SOURCE 5", r"4\. SOURCE 4") + [
       "## Plug: later statements, inputs, the table of the numbers, dates, measurement model, episodes, not found (plug report 7, 8, 9)", ""] + S(pl, r"7\. SOURCE 7", r"8\. SOURCE 8", r"9\.1 Table", r"9\.2 Dates", r"9\.3 Measurement", r"9\.4 Episode", r"9\.5 Not found")
lv = ["", "---", "", "# Chapter 18 persons (from `EVIDENCE.md` REPORT 22.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 18)", "",
      "- The rows of earlier chapters are not rewritten. This chapter adds **new years** for seven men (the lives report, part A: A1 Thomson, A2 Joule, A3 Clausius, A4 Rankine, A5 Helmholtz, A6 Tait, A7 Hirn). Tait and Hirn have a first sheet; they stay in the chapter only where a documented act was found (`LEDGER.md` chapter 18, mark 3).",
      "- Ties in print (both texts read on the image): Clausius and Thomson (20 Mar. and 12 May 1856); Joule and Clausius (20 Oct. and 16 Nov. 1856; new); Rankine and Clausius (1865 to 1866); Rankine to Joule (Sat. 11 Dec. 1852). Dispute on the discharge potential: Clausius and Helmholtz (1852 to 1854; not a priority dispute). Joint work: Thomson and Joule (1852 to 1862); the joint patent of 1854 (Thomson, Rankine, J. Thomson). No tie found: Rankine and Helmholtz; Helmholtz and Joule; Hirn and the three British men.",
      "- Images: see the lives report, part D (below): four portraits, the plates III and IV of the plug paper and the heads of Parts I to IV; two CC BY-NC items are excluded; no portrait of Clausius, Helmholtz or Hirn was found. W1b reads each licence.", "",
      "## A. New years, 1852 to 1866 (lives report, part A)", "", sec(li, r"A\. NEW YEARS"), "",
      "## D. Public-domain image candidates (lives report, part D)", "", sec(li, r"D\. PUBLIC"), ""]
# keep each appended text free of CR
for x in ev + led + lv: assert "\r" not in x

LINES_BEFORE = ev_old.count("\n")
if DRY:
    print("DRY: EVIDENCE", len("\n".join(ev)), "LEDGER", len("\n".join(led)), "LIVES", len("\n".join(lv)), "summaries", sum_words, "last part", parts[-1], "lines", LINES_BEFORE); sys.exit(0)
f = pathlib.Path("EVIDENCE.md"); x = f.read_text(encoding="utf-8")
if H22 in x: print("EVIDENCE.md already copied")
else:
    f.write_bytes((x.rstrip("\n") + "\n" + "\n".join(ev) + "\n").encode("utf-8")); print("EVIDENCE.md appended", len("\n".join(ev)))
for fn, add, key in (("LEDGER.md", led, LH), ("LIVES.md", lv, "# Chapter 18 persons")):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); continue
    f.write_bytes((x.rstrip("\n") + "\n" + "\n".join(add) + "\n").encode("utf-8"))
    print(fn, "appended", len("\n".join(add)))
e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
assert cy in e and en in e and pl in e and li in e
assert e.startswith(ev_old[:2000]) and e[:len(ev_old.rstrip("\n"))] == ev_old.rstrip("\n")     # no earlier byte changed
print("PART 22 holds the four reports word for word; bytes:", {n: len(raw[n]) for n in names})
print("PASS")
