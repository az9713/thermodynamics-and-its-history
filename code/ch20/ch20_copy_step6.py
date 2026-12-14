# ponytail: one-shot copy of the chapter 20 step 6 reports into EVIDENCE.md (Part 24), ledger rows and ties into LEDGER.md, lives into LIVES.md, word for word. Run from the book root.
# Model: code/ch19/ch19_copy_step6.py. Run once; a second run prints "already copied". `--dry` builds everything and writes nothing.
# Differences from chapter 19: (1) the four ledgers are blocks `### L-<prefix>-n`: M20 (motion, 17; twelve headings carry a suffix such as `(R5)`), W20 (path, 17), F20 (forerunners, 19), V20 (lives, 16);
# block_rows and nolr accept a suffix after the id (the chapter 19 pattern ended with `\s*$` and the chapter 19 nolr had `19` in it);
# (2) the lives report has parts A (A1 to A7), B (B1 to B8), C, D, E, F, G, H, I, J, K and a section "Decisions made without asking"; each is taken by its own heading;
# A1 to A6 and D go to LIVES.md; A7 (the join), the decisions, B, C, E to J go to LEDGER.md; part A has no text before A1;
# (3) files are appended to in mode "ab" (no earlier byte is rewritten); each report is decoded with utf-8-sig and CR is removed, so the appended text has LF line ends and no BOM.
import re, pathlib, datetime, sys, math
from fractions import Fraction as Fr
DRY = "--dry" in sys.argv
R = pathlib.Path(".ignore/step6/ch20")

# --- checks by the S6c agent (weekday by Python datetime; day counts; printed value against computed value) ---
D = datetime.date
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
WK = [((1857, 1, 5), "Mon"), ((1858, 8, 14), "Sat"), ((1857, 3, 22), "Sun"), ((1856, 5, 30), "Fri"), ((1857, 9, 22), "Tue"), ((1858, 9, 18), "Sat"), ((1858, 9, 17), "Fri"),
      ((1848, 10, 3), "Tue"), ((1857, 8, 22), "Sat"), ((1845, 9, 1), "Mon"), ((1845, 12, 11), "Thu"), ((1846, 3, 5), "Thu"), ((1892, 3, 23), "Wed"), ((1857, 2, 12), "Thu"),
      ((1865, 4, 24), "Mon"), ((1859, 9, 22), "Thu"), ((1859, 11, 13), "Sun"), ((1855, 8, 29), "Wed"), ((1856, 3, 20), "Thu"), ((1856, 5, 12), "Mon"), ((1856, 10, 20), "Mon"),
      ((1856, 11, 16), "Sun"), ((1857, 7, 10), "Fri"), ((1857, 3, 20), "Fri"), ((1857, 9, 24), "Thu"), ((1858, 8, 28), "Sat"), ((1822, 9, 20), "Fri"), ((1879, 6, 5), "Thu"),
      ((1790, 5, 30), "Sun"), ((1820, 5, 24), "Wed"), ((1820, 11, 30), "Thu"), ((1868, 2, 24), "Mon"), ((1883, 6, 18), "Mon"), ((1817, 10, 10), "Fri"), ((1890, 2, 3), "Mon"),
      ((1857, 5, 8), "Fri")]
for (y, m, d), w in WK:
    assert wd(D(y, m, d)) == w, (y, m, d, wd(D(y, m, d)), w)
# the 17 session dates of the Berlin Physical Society on Fortschritte XI p. XIII (page image, S6c agent): every one is a Friday
SESS = [(1856, 5, 30), (1856, 7, 25), (1856, 10, 17), (1856, 10, 31), (1856, 11, 14), (1856, 11, 28), (1856, 12, 12), (1857, 1, 9), (1857, 1, 23), (1857, 2, 6), (1857, 2, 20),
        (1857, 3, 6), (1857, 3, 20), (1857, 4, 3), (1857, 4, 17), (1857, 5, 1), (1857, 5, 15)]
assert len(SESS) == 17 and all(wd(D(*s)) == "Fri" for s in SESS)
iv = lambda a, b: (D(*b) - D(*a)).days
assert iv((1857, 1, 5), (1857, 3, 22)) == 76 and iv((1857, 1, 5), (1857, 2, 12)) == 38 and iv((1857, 2, 12), (1857, 3, 22)) == 38
assert iv((1856, 5, 30), (1857, 1, 5)) == 220 and iv((1856, 5, 30), (1856, 7, 1)) == 32 and iv((1856, 5, 30), (1856, 7, 31)) == 62
assert iv((1856, 7, 31), (1857, 1, 5)) == 158 and iv((1856, 7, 1), (1857, 1, 5)) == 188 and iv((1857, 1, 5), (1857, 3, 20)) == 74
assert iv((1857, 9, 22), (1858, 8, 14)) == 326 and iv((1858, 8, 14), (1858, 9, 18)) == 35 and iv((1857, 1, 5), (1857, 9, 22)) == 260
assert iv((1857, 9, 22), (1858, 2, 1)) == 132 and iv((1857, 9, 22), (1858, 2, 28)) == 159 and iv((1858, 2, 1), (1858, 8, 14)) == 194
assert iv((1857, 3, 22), (1857, 7, 10)) == 110 and iv((1857, 1, 5), (1857, 8, 22)) == 229 and iv((1857, 7, 10), (1857, 8, 22)) == 43 and iv((1857, 8, 22), (1857, 9, 22)) == 31
assert iv((1848, 10, 3), (1857, 8, 22)) == 3245 and iv((1858, 9, 18), (1859, 9, 22)) == 369 and iv((1859, 9, 22), (1859, 11, 13)) == 52 and iv((1859, 9, 22), (1865, 4, 24)) == 2041
assert iv((1855, 8, 29), (1856, 3, 20)) == 204 and iv((1856, 3, 20), (1856, 5, 12)) == 53 and iv((1856, 5, 12), (1856, 5, 30)) == 18 and iv((1856, 5, 30), (1856, 10, 20)) == 143
assert iv((1856, 10, 20), (1856, 11, 16)) == 27 and iv((1856, 11, 16), (1857, 1, 5)) == 50
assert iv((1845, 12, 11), (1846, 3, 5)) == 84 and round(iv((1846, 3, 5), (1892, 3, 23)) / 365.25, 2) == 46.05
# the printed numbers that the plan uses (Clausius 1857 pp. 376 to 380; Clausius 1858 pp. 250 to 251)
assert round(3 * 9.80896 * 10333 * 0.7733, 2) == 235135.75                                   # print's own inputs; the print has 235130 (p. 376): FLAG of the motion report
assert round(3 * 9.80896 * 10333 * (1 / 1.293187), 0) == 235131                              # unrounded v0 gives about 235130.7
assert round(485 / math.sqrt(1.1056)) == 461 and round(485 / math.sqrt(0.9713)) == 492 and round(485 / math.sqrt(0.0692)) == 1844
assert Fr(3, 2) * Fr(421, 1000) == Fr(6315, 10000)                                            # K/H = 3/2 (c'/c - 1) = 0.6315 for c'/c = 1.421
lam = (4 / 3 * math.pi * 1000) ** (1 / 3)
assert round(lam, 2) == 16.12 and round(1000 / 16.12, 2) == 62.03 and round(1000 / lam, 2) == 62.04 and round(4000 / 3 / 16.12) == 83 and round(1000 / 16.12) == 62 != 61
assert round(3 / 4 * 83, 2) == 62.25 and round(4000 / 3 / 16.12, 1) == 82.7        # l = (3/4) l' ; l' = 1333 rho = 82.7 lambda
assert round(math.exp(-1), 4) == .3679 and round(1 - math.exp(-1), 4) == .6321
print("dates, weekdays and arithmetic: asserted")

# --- helpers (as chapter 19, with the two changes named at the head) ---
def heading_level(line):
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0
def sec(text, start):
    L = text.splitlines(); hits = [k for k, l in enumerate(L) if heading_level(l) and re.match(start, l.lstrip("#").lstrip())]
    assert len(hits) == 1, (start, len(hits)); i = hits[0]; lv = heading_level(L[i])
    j = next((k for k in range(i + 1, len(L)) if 0 < heading_level(L[k]) <= lv), len(L))
    return L[i].lstrip("#").strip(), "\n".join(L[i + 1:j]).strip("\n")
def block_rows(text, prefix, n):
    L = text.splitlines(); blocks = {}; k = 0
    while k < len(L):
        m = re.match(r"### (L-" + prefix + r"-(\d+))(?:\s.*)?$", L[k])      # a suffix such as " (R5)" is allowed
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
    """strip the ledger blocks `### L-X20-n` with or without a suffix (they are copied once, by block_rows)"""
    L = t.splitlines(); out = []; k = 0
    while k < len(L):
        if re.match(r"### L-[A-Z]+20-\d+(?:\s.*)?$", L[k]):
            k += 1
            while k < len(L) and not heading_level(L[k]): k += 1
        else: out.append(L[k]); k += 1
    return "\n".join(out).strip("\n")
def level2(text):
    """[(heading, body)] for each level-2 section, in file order; the text before the first level-2 heading is returned under heading None"""
    L = text.splitlines(); idx = [k for k, l in enumerate(L) if heading_level(l) == 2]
    out = [(None, "\n".join(L[:idx[0]]).strip("\n"))]
    for a, b in zip(idx, idx[1:] + [len(L)]): out.append((L[a][3:].strip(), "\n".join(L[a + 1:b]).strip("\n")))
    return out
def paper_sections(rep, label):
    """every level-2 section of a paper report, ledger blocks stripped, under the heading `## <label>: <heading>`"""
    out = []
    for h, body in level2(rep):
        body = nolr(body)
        if h is None: h = "head of the report (marks)"; body = "\n".join(l for l in body.splitlines() if not l.startswith("STATUS:") and heading_level(l) != 1).strip("\n")
        if body.strip(): out += [f"## {label}: {h}", "", body, ""]
    return out

names = ("motion", "path", "forerunners", "lives")
raw = {n: (R / f"ch20-{n}.md").read_bytes() for n in names}
rep = {n: raw[n].decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "") for n in names}
for n, x in rep.items(): assert x.startswith("STATUS: COMPLETE"), n
mo, pa, fo, li = (rep[x] for x in names)
titles = {"motion": "Clausius 1857, Annalen 100 No. 3 (pp. 353 to 380), \"Ueber die Art der Bewegung, welche wir Waerme nennen\": pressure of a gas, speeds, K/H, equal numbers of molecules, the priority sentence; the printings of 1857 to 1891",
          "path": "Clausius 1858, Annalen 105 No. 10 (pp. 239 to 258), the mean length of path, the sphere of action, W = e^(-pi rho^2 x / lambda^3), the factor 3/4, the flag 61 or 62 lambda; Buijs-Ballot 1858, Annalen 103 pp. 240 to 259; the printings of 1859 to 1891",
          "forerunners": "Kroenig 1856 (Annalen 99 pp. 315 to 322), Joule 1848 (Memoirs of the Manchester Society vol. 9 pp. 107 to 114), Herapath 1821 (Annals of Philosophy n.s. 1), Waterston 1845 (printed 1892, Phil. Trans. 183 A), Bernoulli 1738 by reference; Rankine and Maxwell by reference",
          "lives": "first sheets of Kroenig, Waterston, Herapath, Buijs-Ballot; Clausius 1855 to 1859 and Joule 1848 to 1857 (new only); the join with chapter 19; ties, printed exchanges and documents (Clausius and Kroenig, Buijs-Ballot, Joule and others); timeline; images; stories tested"}

# --- the number of the new part: last book part by the pattern ---
ev_old = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
parts = [int(m.group(1)) for m in re.finditer(r"^# PART (\d+)\. Step 6 reports", ev_old, re.M)]
H24 = "# PART 24. Step 6 reports for chapter 20 (2026-12-14)"
assert parts[-1] == 23 or H24 in ev_old, parts[-3:]
ev = ["", H24, "",
      "Copied by `code/ch20/ch20_copy_step6.py`, word for word, from `.ignore/step6/ch20/`. Four agents wrote them, one for each file. All four start with `STATUS: COMPLETE`. The ledger ids are `L-M20-n` (motion; 17 blocks headed `### L-M20-n`, twelve of them with a suffix such as `(R5)`), `L-W20-n` (path; 17 blocks), `L-F20-n` (forerunners; 19 blocks) and `L-V20-n` (lives; 16 blocks). "
      "**Headings inside the reports.** The reports carry their own headings (`## 1. Summary`, `## 4.1 ...`, `### A2. ...`). Only the line `# PART 24. Step 6 reports for chapter 20` is a part of the book; find the last book part by the pattern `^# PART [0-9]+\\. Step 6 reports`. "
      "**Shapes of the reports.** The motion report has sections 1 to 20 (no section 6; the ledger is section 17). The path report has sections 1 to 11 with sub-sections numbered 4b, 5, 5 (continued), 5b, 5c, 6 to 11 (the ledger is section 8). The forerunners report has sections 4.1 to 18 (no sections 1 to 3; the ledger is section 14). The lives report has a head summary, the section \"Decisions made without asking\", an index, parts A (A1 to A7), B (B1 to B8), C to J and K (the ledger). "
      "**Quotes.** The German quotes of the paper reports are copied letter by letter from the page image (the print's spelling stays; a long s is written s). The lives report quotes the congress reports, the Fortschritte and the later books from OCR (label OCR in each row; the Bonn and Karlsruhe texts are CC BY-NC items used as text only). The S6c agent compared four items on the page image (`LEDGER.md` chapter 20, mark 1). Check each other quote on the image before an episode prints it. "
      "**Licence items.** The Annalen heads and the Fortschritte volumes are `sim_*` or Google scans of prints of 1856 to 1859 with no rights field: public domain by age (decision of 2026-12-13, `HANDOFF.md`). The Phil. Mag. volumes 12, 14, 16 and 17 and the congress reports (`amtlicherbericht33gese`) are CC BY-NC (text only). The portrait of Waterston (CC BY 4.0 label) is excluded. "
      "Not reached by any agent: the second Abtheilung of the Abhandlungen (1867) on archive.org (the lives report read Clausius's notes in it on e-rara.ch, OCR); Krönig's pamphlet of 1856 (Hayn, 8 pages); the Fortschritte der Physik for 1850 and 1851 (pp. 592 and 593: Joule and Waterston); the Royal Society's referee reports on Waterston (1846) and Herapath (1820); any letter of Clausius to or from Krönig, Joule, Buijs-Ballot, Waterston or Herapath; the text of Clausius's popular lecture of 12 Feb. 1857; the Zürich society's report for 1857; obituaries of Krönig, Waterston and Herapath; the French print of the paper of 1858 (Archives des sciences, 2nd series, vol. 4); Hoppe's paper (Annalen 104); Bernoulli's scan (by reference to chapter 3).", ""]
for k_, n in enumerate(names, 1):
    ev += [f"## REPORT 24.{k_} {titles[n]} (file `ch20-{n}.md`)", "", rep[n], ""]
ev += ["## BRIEFS of the chapter 20 step 6 agents", ""]
for b in ("BRIEF-common", "BRIEF-paper", "TASK-motion", "TASK-path", "TASK-forerunners", "TASK-lives"):
    ev += [f"### {b}.md", "", (R / f"{b}.md").read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", ""), ""]
mrows, nm = block_rows(mo, "M20", 17); wrows, nw = block_rows(pa, "W20", 17); frows, nf = block_rows(fo, "F20", 19); vrows, nv = block_rows(li, "V20", 16)
assert (nm, nw, nf, nv) == (17, 17, 19, 16)
assert len(re.findall(r"^### L-[MWFV]20-\d+", "\n".join([mrows, wrows, frows, vrows]), re.M)) == 69       # 17 + 17 + 19 + 16

LH = '# Chapter 20, "The kind of motion we call heat" (1821 to 1858)'
MARKS = """## Marks of the S6c agent (chapter 20; written by the integration agent, not by a step 6 agent)

1. **What the S6c agent compared on the page image (4 items asked for; 6 page images; all agree with the reports; the two readings of one number are recorded as they stand).** Scratch folder `~/AppData/Local/Temp/claude/s/ch20/s6c/`; images `https://archive.org/download/ID/page/leafN_w2000.jpg`. (a) **A number.** Clausius 1858, Annalen 105 No. 10 (`sim_annalen-der-physik_1858_105_10`, leaf = page - 161). Leaf 89 = p. 250, running head "250": "(8) λ/ϱ = 16,12." then "(9) l' = 1333 ϱ = 83 λ." and "(10) l = 1000 ϱ = 61 λ." (the digit after 6 is a clear 1). Leaf 90 = p. 251, running head "251", the last lines of the text: "Demgemäss sind auch die vorher für l' und l gefundenen Werthe 83 λ und 62 λ noch als kleine Grössen zu betrachten." (the digit after 6 is a clear 2). **The print differs from itself: "61 λ" on p. 250 against "62 λ" on p. 251. Both readings are recorded; none is corrected.** The quotient is 1000/16,12 = 62,03 and 1000/16,1199 = 62,04 (asserted in the copy script); (3/4) 83 = 62,25 does not give 61 either. The plan gives "61 λ (p. 250, eq. 10) and 62 λ (p. 251)". (b) **A quote.** Clausius 1857, Annalen 100 No. 3 (`sim_annalen-der-physik_1857_100_3`, leaf = page - 353; leaf 0 = p. 353 with the head "1857. ANNALEN DER PHYSIK UND CHEMIE. No. 3. BAND C." and the title "I. Ueber die Art der Bewegung, welche wir Wärme nennen; von R. Clausius."). P. 353 ends: "In neuerer Zeit ist nun von Krönig eine Abhandlung unter dem Titel »Grundzüge einer Theorie der Gase«¹) veröffentlicht, in welcher ich einen Theil meiner eigenen Ansichten wiedergefunden habe. Ich bin weit davon entfernt, Krönig gegenüber, welcher auf diese Ansichten" and p. 354 (leaf 1) begins: "eben so selbstständig wie ich gekommen ist, und sie vor mir veröffentlicht hat, irgend ein Prioritätsrecht zu beanspruchen." Footnote 1 of p. 353: "Zuerst als besondere Schrift gedruckt in Berlin bei A. W. Hayn, und dann in diesen Annalen Bd. 99, S. 315." The same page 354 holds: "Ich beschränke mich dabei aber für jetzt auf die kurze Anführung einiger Hauptpunkte, indem ich mir eine vollständigere Auseinandersetzung für später vorbehalte¹)." (c) **A date.** Fortschritte der Physik im Jahre 1855, vol. XI (Berlin 1858; `diefortschritte72gesegoog`, leaf 18), the page headed "Nachrichten über die physikalische Gesellschaft" (the page number at the head is blurred in the scan and reads XIII): "1856. 30. Mai. R. HAGEN. Ueber allotrope Modificationen des Wasserstoffs. — Ueber Lactose." and on the next line, with no date of its own, "KRÖNIG. Grundzüge einer Theorie der Gase."; then "25. Juli. DU BOIS-REYMOND ..." and, under "1857.", "20. März. KRÖNIG. Ueber Schemata für chemische Processe und eine leichte Berechnungsweise stöchiometrischer Aufgaben." **The date "30. Mai." stands once for the group of Hagen and Krönig.** All 17 session dates of the page are Fridays (asserted in the copy script), so Krönig's reading is placed on Fri. 30 May 1856 by the layout of the list (the lives report doubt 1 stands): 220 days before the date of Clausius's paper (5 Jan. 1857), 32 to 62 days before the signature "Berlin, im Juli 1856" (asserted). (d) **A tie quote.** Buijs-Ballot, Annalen 103 No. 2 (`sim_annalen-der-physik_1858_103_2`, leaf = page - 177; leaf 63 = p. 240), article "IV. Ueber die Art von Bewegung, welche wir Wärme und Elektricität nennen; von Buijs-Ballot.", §1: "Da dieser Gegenstand erst neuerlich von Hrn. Krönig und besonders von Hrn. Clausius ausführlich bearbeitet worden ist, so würde ich es nicht gewagt haben, denselben abermals zu berühren, wenn nicht der Letztere selbst auf den Brief, worin ich ihm meine Ansichten entwickelte, mir freundlichst geantwortet hätte, dass er es bei der Schwierigkeit der Sache und bei dem Mangel an genügenden Argumenten, um in dieser oder jener Richtung fest zu entscheiden, für das Beste halte, dass Jeder seine Ansicht dem wissenschaftlichen Publikum vorlege und sich dessen Urtheil unterwerfe." The next paragraph: "... weil ich diese meine Meinung schon vor acht Jahren in holländischer Sprache drucken liess ...". **The print says "den Brief" (singular); the Bonn report (p. 164, OCR) says "meine Briefe" (plural).** (e) **A second tie sentence on the image.** Clausius 1857 p. 354, footnote 1: "Ich darf hier nicht unerwähnt lassen, dass ich schon vor längerer Zeit in einer Unterhaltung mit Hrn. William Siemens aus London, als dieser in Berlin zum Besuche war, erfahren habe, dass auch Hr. Joule in den Abhandlungen der Lit. and Phil. Soc. of Manchester ähnliche Ideen ausgesprochen hat. ... Die betreffende Abhandlung von Joule habe ich mir bis jetzt nicht verschaffen können, und weiss daher nicht, wie weit er die Sache verfolgt hat, und ob seine Ansichten mit den meinigen in allen Punkten übereinstimmen. Es wäre zu wünschen, dass Hr. Joule seine Abhandlung auch in einer mehr verbreiteten Zeitschrift bekannt machte." (the print has the long s in "dafs" and "weifs": written "ss"). Not compared on an image by the S6c agent: every other row (the step 6 agents' labels stand).
2. **Decisions of the main agent (2026-12-14; recorded in `CH20-PLAN.md` section 4.2).** (i) A printed paper or note that answers another person is a **printed exchange or dispute, not a personal tie**: Buijs-Ballot 1858 and Clausius 1858; Waterston 1858 on Krönig and Clausius. (ii) Buijs-Ballot's printed statement (Ann. 103 p. 240) that Clausius answered his letter is a **D-type report of a letter by one party; the letter is not found**. (iii) The portrait of Waterston (CC BY 4.0 on the file page) and the CC BY-NC volumes (the congress reports, the BHL volumes of the Phil. Mag.) are excluded from the images: text use only. (iv) "Hm." as Helmholtz stays an inference (H). (v) Secondary dates that conflict are given with both sources (Herapath's memoir: 23 May 1820 in the print, 24 May 1820 by Brush). (vi) The print's own date wins over a secondary one. (vii) Both readings "61 λ" (p. 250) and "62 λ" (p. 251) are recorded (mark 1a). (viii) `sim_*` and Google scans of prints of the 19th century with no rights field are public domain by age (decision of 2026-12-13). (ix) No priority verdict (rule D9 of chapter 19 carries over).
3. **Where one report answers what another report says it did not find.** (a) **Abhandlungen, second Abtheilung (1867).** The motion and path reports say that no archive.org item holds it. The lives report read Clausius's notes in it on e-rara.ch (ETH-Bibliothek, OCR): Abhandlung XIV (the paper of 1857) p. 230 with the footnote on Siemens and the bracket note of 1866 to 1867 on Joule's reprint; Abhandlung XV (the paper of 1858) p. 260 with the contents heading "Einwände von Buys-Ballot ..." and the bracket note on p. 272 (lives report B2 and B3, quote bank 6 and 7). The W stage can extend the tables of differences of the motion and path reports with it. (b) **Fortschritte der Physik for 1857 (Berlin).** The motion report says not found; the lives report read vol. XIII (printed 1859; `bub_gb_uHoEAAAAYAAJ`, OCR) pp. 282 to 286 (quote bank 9). The path report read the Berlin notice for 1858 (`diefortschritte66gesegoog`, pp. 319 to 325, IMG: "61 λ" twice). (c) **Month of the English print of 1858 (Phil. Mag. 17 pp. 81 to 91).** The path report gives Feb. 1859 (OCR); the lives report did not test it. (d) **Interval from Krönig to Clausius.** The forerunners report counts from the signature "Berlin, im Juli 1856": 158 to 188 days to 5 Jan. 1857 (asserted: 31 July and 1 July). The lives report counts from the reading on Fri. 30 May 1856: 220 days. Both are right; the starting acts differ. (e) **"Brief" and "Briefe"** (mark 1d). (f) **The objection is older than the Annalen number.** The motion and path reports place Buijs-Ballot's objection in Feb. 1858; the lives report found it spoken at Bonn on Tue. 22 Sept. 1857 (OCR, p. 164), 132 to 159 days before the February number (asserted).
4. **The classes of three rows, and the line "visitor tie" of the entry.** Rows `20:L-W20-3` (class "tie") and `20:L-V20-4` (class "tie (letters), attested by one party; letters not found") are limited by decision (ii) of mark 2: they are **a tie by letters known only from one party's printed statement; the letters are not found; a letter by itself is not a printed exchange**. Row `20:L-V20-15` (class "tie sentence (a reported conversation)") joins **Clausius and William Siemens**, not Clausius and Joule: the conversation is undated and the report is by one party; the footnote also says that Clausius had not read Joule (row `20:L-M20-4`). Rows `20:L-W20-4`, 11, 13 and `20:L-V20-14` are printed exchanges. **The line for the entry's visitor tie is neither "none found" nor an unqualified tie.** It reads: "Clausius and Buijs-Ballot: a letter of Buijs-Ballot to Clausius and Clausius's friendly answer, before Feb. 1858, known only from Buijs-Ballot's printed statement (Ann. 103 p. 240, IMG; 'Briefe' at Bonn on 22 Sept. 1857, OCR); the letters are not found; the printed exchange of Feb. and Aug. 1858 is not a tie. Clausius and Krönig: no tie found; Clausius's priority sentence is a judgement in print in one direction."
5. **The hand-forwards of chapter 19 are not used by the paper of 1857.** The motion report (section 10) finds 0 hits in the print for Hirn (432), the closed cycle of a gas (Kreisprocess, Kreislauf, Cyclus), Pambour and Rankine's -274 C; the print uses 273 as an assumption of the author ("wenn wir ... annehmen", pp. 357, 375, 376) and names Rankine once (p. 357, "welche Rankine die wahre specifische Wärme nennt"). **The join of chapter 20 does not say that this chapter uses 432, -274, art. 265 or Pambour.** It says that chapter 19 hands the gas on and that the paper of 1857 begins from the words "Schon bevor ich meine erste, im Jahre 1850 veröffentlichte Abhandlung über die Wärme schrieb ...".
6. **Flags that stay open (printed against recomputed; none corrected).** (i) "61 λ" (p. 250) against "62 λ" (p. 251) and 62,03 (mark 1a); the Berlin notice prints 61 twice (IMG), the English print 62 (OCR). (ii) Clausius 1857 p. 376: the print has 235130; its own inputs 3 . 9,80896 . 10333 . 0,7733 give 235135,75; the unrounded 1/1,293187 gives 235130,7 (asserted). (iii) 1844 m/s for hydrogen agrees with the density 0,0692, not with 0,06926; the print gives no density. (iv) c'/c = 1,421 has no source in the print (Dulong 1829 by the chapter 12 record); the book of 1889 to 1891 uses 1,410. (v) The German print has no section number 10 (9 on p. 364, then 11 on p. 367); the English print has "10.". (vi) Krönig 1856: the forerunners report finds a factor 1/6 left out in the print (against the 1/3 of step 5). (vii) Joule 1848: 1,5157 against 1,5057 in the abstract; the density datum of hydrogen is not cited. (viii) Herapath: heat as momentum (print), Rankine 1853 reads vis viva. (ix) Waterston 1892: 2244 ft/s against 1591 ft/s (ratio 1,410); Rayleigh: the proof of equal vis viva "can hardly be defended". (x) Buijs-Ballot: "vor acht Jahren" (p. 240) against the book of 1849 (nine years). (xi) Secondary conflicts (Krönig's retirement 1861 or 1864 and his editorship from 1852, 1853 or 1855; Waterston's death; Herapath's memoir 23 or 24 May 1820). (xii) "Hm." read as Helmholtz is an inference from two keys (volumes VIII and XI); the key of vol. XII was not found.
7. **Row ids (decision).** Cite a row as `20:L-M20-1` (motion), `20:L-W20-1` (path), `20:L-F20-1` (forerunners), `20:L-V20-1` (lives). The ties and printed exchanges of the lives report are its parts B1 to B8 (headings of the report, not ledger rows).
8. **Not done by the S6c agent.** Six page images were read (mark 1). The ledger rows and the lives rows were copied word for word; the S6c agent edited none. `EVIDENCE.md`, `LEDGER.md` and `LIVES.md` were only appended to. No modern value is computed in step 6 beyond the arithmetic of the prints and the scripts of the agents; a modern comparison (the root-mean-square speed of oxygen, hydrogen and nitrogen at 0 C, the mean free path of air at 1 atm in metres) needs one cited table and a script that the W1a agent writes.
"""
assert MARKS.startswith("## Marks of the S6c agent") and "﻿" not in MARKS
led = ["", "---", "", LH, "", "Copied by script (`code/ch20/ch20_copy_step6.py`), word for word, from the four step 6 reports (`EVIDENCE.md` Part 24). Cite a row of this chapter as `20:L-M20-1`, `20:L-W20-1`, `20:L-F20-1`, `20:L-V20-1`.", "",
       MARKS.strip("\n"), "",
       "## Rows from the motion report (prefix L-M20; 17 rows)", "", mrows, "",
       "## Rows from the path report (prefix L-W20; 17 rows)", "", wrows, "",
       "## Rows from the forerunners report (prefix L-F20; 19 rows)", "", frows, "",
       "## Rows from the lives report (prefix L-V20; 16 rows)", "", vrows, ""]
h, body = sec(li, r"Decisions made without asking"); led += [f"## Decisions of the lives report ({h})", "", body, ""]
h, body = sec(li, r"A7\. The join"); led += [f"## {h} (lives report, part A)", "", body, ""]
led += ["## Ties and printed exchanges (lives report, parts B1 to B8)", ""]
for p in (r"B1\. ", r"B2\. ", r"B3\. ", r"B4\. ", r"B5\. ", r"B6\. ", r"B7\. ", r"B8\. "):
    h, body = sec(li, p); led += [f"### {h}", "", body, ""]
for key, lab in ((r"C\. Timeline", "Timeline 1738 to 1860 (lives report, part C)"), (r"E\. Verdicts", "Usual stories tested (lives report, part E)"), (r"F\. Quote bank", "Quote bank (lives report, part F)"),
                 (r"G\. Episode", "Episode proposals (lives report, part G)"), (r"H\. Scripts", "Scripts of the lives report (part H)"), (r"I\. What the record", "Not found (lives report, part I)"), (r"J\. Doubts", "Doubts (lives report, part J)")):
    h, body = sec(li, key); led += [f"## {lab}", "", body, ""]
led += paper_sections(mo, "Motion report") + paper_sections(pa, "Path report") + paper_sections(fo, "Forerunners report")
# the lives report: parts A1 to A6 and D go to LIVES.md (A7 and the decisions are above, in LEDGER.md)
lv = ["", "---", "", "# Chapter 20 persons (from `EVIDENCE.md` REPORT 24.4, copied by script, word for word)", "",
      "## Marks of the S6c agent (chapter 20)", "",
      "- The rows of earlier chapters are not rewritten. This chapter adds a **first sheet** for Krönig (A2), Waterston (A3), Herapath (A4) and Buijs-Ballot (A5), and **new years** for Clausius 1855 to 1859 (A1) and Joule 1848 to 1857 (A6). The join with chapter 19 (A7) and the decisions of the report are in `LEDGER.md` (chapter 20).",
      "- Dates and facts of the new sheets rest on secondary extracts (Wikipedia, the Dictionary of Scientific Biography as printed on encyclopedia.com, MacTutor, the KNAW biography): label SEC. Conflicts that stay open: Krönig's retirement (1861 or 1864) and the year in which he became editor of the yearbook (1852, 1853 or 1855); Waterston's death on 18 June 1883 (body not recovered, or drowned in a canal); Herapath's memoir (dated 23 May 1820 in the print, submitted 24 May 1820 by Brush); the day of the number of Annalen 103 No. 2 (Feb. 1858).",
      "- Ties found (decisions of 2026-12-14; plan section 4): Buijs-Ballot's letter to Clausius and Clausius's friendly answer, before Feb. 1858: a **tie by letters attested by one party in print** (Ann. 103 p. 240, IMG, singular \"Brief\"; Bonn 22 Sept. 1857, p. 164, OCR, plural \"Briefe\"); **the letters are not found**. Clausius and William Siemens: one conversation in Berlin, undated, reported by Clausius (Ann. 100 p. 354 fn. 1, IMG). **No tie found:** Clausius and Krönig (judgement in print, one direction), Clausius and Joule (printed exchange, 1857), Clausius and Waterston, Clausius and Herapath. A printed paper that answers another person (Buijs-Ballot 1858 and Clausius 1858; Waterston 1858) is a printed exchange or dispute, not a personal tie.",
      "- Images: see the lives report, part D (below). Excluded: the portrait of Waterston (CC BY 4.0 label on the file page), three Rijksmuseum files (CC0), the Mulder portrait (Gallica). No portrait of Krönig was found. W1b reads each licence.", "",
      "## A. New years and first sheets, 1855 to 1859 (lives report, part A; sections A1 to A6)", ""]
for p in (r"A1\. Clausius", r"A2\. August", r"A3\. John James", r"A4\. John Herapath", r"A5\. Christophorus", r"A6\. Joule"):
    h, body = sec(li, p); lv += [f"### {h}", "", body, ""]
h, body = sec(li, r"D\. Public"); lv += ["## D. Public-domain image candidates (lives report, part D)", "", body, ""]
# keep each appended text free of CR and BOM
for x in ev + led + lv: assert "\r" not in x and "﻿" not in x

LINES_BEFORE = ev_old.count("\n")
if DRY:
    print("DRY: EVIDENCE", len("\n".join(ev)), "LEDGER", len("\n".join(led)), "LIVES", len("\n".join(lv)), "last part", parts[-1], "lines", LINES_BEFORE); sys.exit(0)
def append(fn, add, key):
    f = pathlib.Path(fn); x = f.read_text(encoding="utf-8")
    if key in x: print(fn, "already copied"); return False
    assert "\r" not in x[-5000:] and x.endswith("\n"), fn
    data = ("\n".join(add) + "\n").encode("utf-8")
    with open(f, "ab") as fh: fh.write(data)       # append only: no earlier byte is rewritten
    print(fn, "appended", len(data)); return True
append("EVIDENCE.md", ev, H24); append("LEDGER.md", led, LH); append("LIVES.md", lv, "# Chapter 20 persons")
e = pathlib.Path("EVIDENCE.md").read_text(encoding="utf-8")
assert mo in e and pa in e and fo in e and li in e
assert e[:len(ev_old.rstrip("\n"))] == ev_old.rstrip("\n") or H24 in ev_old     # no earlier byte changed
print("PART 24 holds the four reports word for word; bytes:", {n: len(raw[n]) for n in names})
print("PASS")
